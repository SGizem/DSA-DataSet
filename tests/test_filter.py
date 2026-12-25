"""04_filter ölçümlerinin ve eleme sırasının testleri."""
import importlib
import random

import pandas as pd

from scripts.utils.text_utils import tr_lower

f = importlib.import_module("scripts.04_filter")
CFG = {"filter": {"min_chars": {"prose": 500, "code": 150}, "allowed_languages": ["tr", "en"],
                  "max_noise_ratio": 0.15, "domain_score_threshold": 10.0, "language_samples": 5,
                  "language_sample_chars": 1000, "language_min_prose_chars": 200,
                  "out_of_scope_urls": {"https://x.org/wiki/T-tree": "veritabanı iç yapısı"},
                  "held_out_urls": {"https://x.org/wiki/Düğüm": "genel test metninde"},
                  "index_code_files": [["https://github.com/T/Rust/*/mod.rs", "modul listesi"]]}}


def row(source_type: str = "html", url: str = "https://x.org/wiki/Quicksort") -> pd.Series:
    return pd.Series({"document_id": "DOC_000001", "source_type": source_type, "url": url})


def metrics(**kw) -> dict:
    base = {"language": "en", "char_count": 5000, "word_count": 800, "noise_ratio": 0.0, "domain_score": 50.0}
    return {**base, **kw}


def test_turkish_lowercase():
    assert tr_lower("İKİLİ ARAMA AĞACI") == "ikili arama ağacı"
    assert tr_lower("ISIL") == "ısıl"


def test_math_symbols_are_not_noise_but_decorations_are():
    assert f.noise_ratio("O(n²) ≤ ∑ x_i → ∞, $O(n^2)$") == 0.0
    assert f.noise_ratio("▲♕") == 1.0


def test_exclusion_order_follows_plan():
    # Hem kısa hem yanlış dilde: ilk kural (too_short) yazılır.
    assert f.exclusion(row(), metrics(char_count=100, language="de"), CFG)[0] == "too_short"
    assert f.exclusion(row(), metrics(language="de"), CFG)[0] == "wrong_language"
    assert f.exclusion(row(), metrics(noise_ratio=0.2), CFG)[0] == "too_much_noise"
    assert f.exclusion(row(), metrics(domain_score=3.0), CFG)[0] == "out_of_domain"
    assert f.exclusion(row(), metrics(), CFG) is None


def test_code_has_its_own_length_limit_and_no_domain_score():
    assert f.exclusion(row("code"), metrics(char_count=200, language="code", domain_score=""), CFG) is None
    assert f.exclusion(row("code"), metrics(char_count=120, language="code"), CFG)[0] == "too_short"


def test_manually_reviewed_out_of_scope_page_is_excluded_with_its_reason():
    reason, detail = f.exclusion(row(url="https://x.org/wiki/T-tree"), metrics(), CFG)
    assert reason == "out_of_domain" and "veritabanı iç yapısı" in detail


def test_held_out_evaluation_page_is_excluded_before_every_other_rule():
    # Kısa olsa da önce held_out_eval yazılır: eleme gerekçesi değerlendirme metniyle çakışmadır.
    reason, detail = f.exclusion(row(url="https://x.org/wiki/Düğüm"), metrics(char_count=100), CFG)
    assert reason == "held_out_eval" and "genel test metninde" in detail


def test_module_index_code_files_are_excluded():
    url = "https://github.com/T/Rust/blob/abc/src/sorting/mod.rs"
    assert f.exclusion(row("code", url), metrics(language="code"), CFG) == ("out_of_domain", "içerik yok: modul listesi")
    other = "https://github.com/T/Rust/blob/abc/src/sorting/merge_sort.rs"
    assert f.exclusion(row("code", other), metrics(language="code"), CFG) is None


def test_domain_terms_match_word_starts_and_count_overlaps_once():
    pattern = f.term_pattern(["hash table", "hash", "algoritma"])
    assert len(pattern.findall("a hash table uses hashing")) == 2       # "hash table" bir kez, "hashing" bir kez
    assert len(pattern.findall("algoritmaları ve logaritma")) == 1      # "logaritma" kelime başında değil


def test_language_is_majority_vote_and_reproducible():
    text = ("Bu bir sıralama algoritmasıdır ve diziyi küçükten büyüğe doğru sıralar. " * 40)
    first = f.detect_language(text, random.Random("42:DOC_1"), 5, 1000)
    again = f.detect_language(text, random.Random("42:DOC_1"), 5, 1000)
    assert first == again == "tr"


def test_subtopic_prefers_title_and_breaks_title_ties_with_body():
    s = f.Scorer({"paths": {"domain_keywords": "config/domain_keywords.yaml", "subtopics": "config/subtopics.yaml"}})
    recursion_chapter = "recursion tree " * 3 + "tree " * 20
    assert s.subtopic(recursion_chapter, "en", "Recursion") == "ozyineleme_ve_dp"  # gövdede "tree" çok olsa da
    heapsort = "sıralama algoritması " * 10 + "yığın " * 3
    assert s.subtopic(heapsort, "tr", "Yığın sıralaması") == "siralama_ve_arama"   # başlık eşit: gövde karar verir
    assert s.subtopic("a b c", "en", "Something") == "genel"


def test_detect_language_text_slightly_longer_than_sample():
    # 1.002 karakter, 1.000'lik parça: yalnızca 3 başlangıç noktası var, 5 parça istenince çökmemeli
    text = ("This is an English sentence about sorting algorithms. " * 30)[:1002]
    assert f.detect_language(text, random.Random(0), 5, 1000) == "en"



SE_F = {"stackexchange_exclude_tags": ["image-processing"],
        "stackexchange_theory": {"tag": "complexity-theory",
                                 "pattern": r"(?<![\w-])(NP|BPP|PSPACE)(?![\w-])|NP-(hard|complete)|Turing machine"}}


def test_stackexchange_thread_with_out_of_scope_tag_is_excluded():
    thread = {"title": "Heatmap", "body": "<p>blur</p>", "tags": "|algorithms|image-processing|"}
    assert f.se_scope(thread, SE_F) == "kapsam dışı etiket: image-processing"


def test_complexity_theory_tag_is_excluded_only_when_question_names_a_class():
    theory = {"title": "Is BPP in P?", "body": "<p>...</p>", "tags": "|complexity-theory|"}
    runtime = {"title": "Time complexity of BFS", "body": "<p>Is it O(V+E)?</p>",
               "tags": "|complexity-theory|time-complexity|"}
    in_answer_only = {"title": "Loop cost", "body": "<p>How many steps?</p>", "tags": "|complexity-theory|",
                      "answers": [{"body": "This is NP-hard"}]}
    assert "BPP" in f.se_scope(theory, SE_F)
    assert f.se_scope(runtime, SE_F) is None and f.se_scope(in_answer_only, SE_F) is None
    # Etiket yoksa sınıf adı geçse de elenmez (sınıf adı algoritma sorularında da geçer).
    assert f.se_scope({"title": "Is BPP in P?", "body": "", "tags": "|algorithms|"}, SE_F) is None


def test_stackexchange_subtopic_comes_from_tags_in_mapping_order():
    mapping = {"agaclar": ["heaps"], "graflar": ["graphs"], "karmasiklik_analizi": ["time-complexity"]}
    assert f.se_subtopic({"tags": "|graphs|heaps|time-complexity|"}, mapping) == "agaclar"
    assert f.se_subtopic({"tags": "|time-complexity|"}, mapping) == "karmasiklik_analizi"
    assert f.se_subtopic({"tags": "|algorithms|"}, mapping) is None

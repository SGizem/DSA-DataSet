"""Final dönemi yerel scriptleri: sızıntı kontrolü (Adım 1), puanlama tablosu (Adım 8), sonuçlar (Adım 9)."""
from __future__ import annotations

import csv
import json

import pytest

import final.adim8_puanlama as adim8
import final.adim9_sonuclar as adim9
from final.ortak import leakage_findings, normalize_question, word_ngrams, write_jsonl


def test_normalize_question_turkish_lowercase_and_strip():
    assert normalize_question("  IŞIK İkili Ağaç ") == "ışık ikili ağaç"


def test_word_ngrams_needs_eight_words():
    assert word_ngrams("bir iki üç dört beş altı yedi") == set()
    assert len(word_ngrams("bir iki üç dört beş altı yedi sekiz dokuz")) == 2


def test_leakage_exact_and_eight_words():
    train = {"T1": "Yığıt nedir?", "T2": "Bu ikili arama fonksiyonu bazı değerleri bulamıyor hata nerede acaba"}
    found = leakage_findings({"E1": "  yığıt nedir?", "E2": "Şu ikili arama fonksiyonu bazı değerleri bulamıyor hata "
                                                             "nerede söyler misin", "E3": "Kuyruk nedir?"}, train)
    kinds = {(f["eval_id"], f["train_id"], f["tur"]) for f in found}
    assert ("E1", "T1", "birebir") in kinds
    assert ("E2", "T2", "8_kelime") in kinds
    assert not any(f["eval_id"] == "E3" for f in found)


def _fake_eval(tmp_path):
    sorular = [{"id": f"EV{i:03d}", "task_type": t, "origin": "elle_yazildi", "question": f"soru {i}",
                "reference_answer": f"referans {i}"}
               for i, t in enumerate(["kavram_aciklama"] * 6 + ["bilgi_yetersizligi"] * 4, 1)]
    write_jsonl(tmp_path / "eval_v1.0.jsonl", sorular)
    for sistem in ("S1", "S3"):
        write_jsonl(tmp_path / f"cevaplar_{sistem}.jsonl",
                    [{"id": s["id"], "sistem": sistem, "cevap": f"{sistem} cevabı {s['id']}"} for s in sorular])
    return sorular


def test_puanlama_table_is_blind_and_complete(tmp_path, monkeypatch):
    monkeypatch.setattr(adim8, "REPO_EVAL", tmp_path)
    sorular = _fake_eval(tmp_path)
    adim8.main()
    with open(tmp_path / "puanlama.csv", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    with open(tmp_path / "anahtar.csv", encoding="utf-8-sig") as f:
        key = list(csv.DictReader(f))
    assert len(rows) == len(key) == 2 * len(sorular)
    assert "sistem" not in rows[0]
    assert all("S1" not in r["kod"] and "S3" not in r["kod"] for r in rows)
    assert sum(r["dogru_ret_doldur"] == "evet" for r in rows) == 2 * 4
    assert {k["sistem"] for k in key} == {"S1", "S3"}
    order = [k["sistem"] for k in key]   # kodlar sıralı; sistemler karışık olmalı
    assert order != ["S1"] * len(sorular) + ["S3"] * len(sorular)


def test_bootstrap_interval_contains_mean():
    mean, lo, hi = adim9.bootstrap([1, 0, 2, -1, 1, 1, 0, 2, 1, 0])
    assert lo <= mean <= hi
    assert adim9.bootstrap([1, 0, 2, -1, 1]) == adim9.bootstrap([1, 0, 2, -1, 1])  # seed'li
    assert adim9.karar(0.2, 0.6).startswith("S3")
    assert adim9.karar(-0.1, 0.3).startswith("anlamlı")
    assert adim9.karar(-0.5, -0.1).startswith("S1")


def test_sonuclar_averages_exclude_bilgi_questions(tmp_path, monkeypatch):
    monkeypatch.setattr(adim8, "REPO_EVAL", tmp_path)
    monkeypatch.setattr(adim9, "REPO_EVAL", tmp_path)
    _fake_eval(tmp_path)
    adim8.main()
    with open(tmp_path / "puanlama.csv", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    with open(tmp_path / "anahtar.csv", encoding="utf-8-sig") as f:
        key = {k["kod"]: k for k in csv.DictReader(f)}
    for r in rows:  # S3: normal sorularda 4, bilgi sorularında 1 ve doğru ret; S1: normal 3, bilgi 5 ve ret yok
        s3 = key[r["kod"]]["sistem"] == "S3"
        bilgi = r["dogru_ret_doldur"] == "evet"
        r["dogruluk"] = r["kapsam"] = str((1 if s3 else 5) if bilgi else (4 if s3 else 3))
        r["uydurma"] = "hayır"
        r["dogru_ret"] = ("evet" if s3 else "hayır") if bilgi else ""
        r["puanlayan"] = "test"
    with open(tmp_path / "puanlama_dolu.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    (tmp_path / "sonuclar.json").write_text(json.dumps({"S0_alan_ppl": 9.8, "S2_alan_ppl": 6.4}), encoding="utf-8")
    adim9.main()
    ozet = json.loads((tmp_path / "sonuclar_ozet.json").read_text(encoding="utf-8"))
    assert ozet["sistemler"]["S3"]["dogruluk"] == pytest.approx(4.0)   # bilgi sorularının 1'i ortalamaya girmez
    assert ozet["sistemler"]["S1"]["dogruluk"] == pytest.approx(3.0)
    assert ozet["sistemler"]["S3"]["dogru_ret"] == pytest.approx(1.0)
    assert ozet["sistemler"]["S1"]["dogru_ret"] == pytest.approx(0.0)
    assert ozet["bootstrap"]["dogruluk"]["alt"] == pytest.approx(1.0)
    table = (tmp_path / "sonuc_tablosu.md").read_text(encoding="utf-8")
    assert "S3 daha iyi" in table and "9,80" in table
    assert ozet["soru_kaynagi"]["elle_yazildi"] == {"n": 6, "S1": 3.0, "S3": 4.0}
    assert "Soru kaynağına göre doğruluk" in table

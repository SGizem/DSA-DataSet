"""Final dönemi ortak ayarları ve yardımcıları (Final Rehberi).

Yerelde Drive'a yüklenecek klasör drive/bitirme/ altında, Rehber §4'teki düzenle hazırlanır:
    drive/bitirme/data/final/   vizeden gelen veri dosyaları ve CPT verisi
    drive/bitirme/eval/         değerlendirme seti, genel Türkçe test metni, cevaplar, puanlar, sonuçlar
    drive/bitirme/models/       Colab'da eğitim sırasında dolar
Bu klasör olduğu gibi Google Drive'ın köküne yüklenir. Depodaki eval/ klasörü teslim edilecek
değerlendirme dosyalarının kopyasını tutar.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Iterable

from scripts.utils.text_utils import tr_lower

ROOT = Path(__file__).resolve().parent.parent
VIZE_FINAL = ROOT / "data" / "final"
REGISTRY = ROOT / "data" / "registry.csv"
DRIVE = ROOT / "drive" / "bitirme"
DRIVE_DATA = DRIVE / "data" / "final"
DRIVE_EVAL = DRIVE / "eval"
REPO_EVAL = ROOT / "eval"

SEED = 42
SPLITS = ["train", "validation", "test"]

# Modeller (Rehber §3). Sürümler sabit: aynı kod bir ay sonra da aynı modeli indirsin.
S0_MODEL, S0_REVISION = "Qwen/Qwen3-1.7B-Base", "ea980cb0a6c2ae4b936e82123acc929f1cec04c1"
S1_MODEL, S1_REVISION = "Qwen/Qwen3-1.7B", "70d244cc86ccca08cf5af4e1e306ecf908b1ad5e"
DENEME_MODEL, DENEME_REVISION = "Qwen/Qwen3-0.6B-Base", "da87bfb608c14b7cf20ba1ce41287e8de496c0cd"

# Rehber Adım 2: S1 ve S3'e sorulan her soruya eklenen sabit sistem mesajı. Dönem boyunca değişmez.
SISTEM_MESAJI = ("Sen veri yapıları ve algoritmalar konusunda üniversite öğrencilerine Türkçe yardımcı olan "
                 "bir asistansın.")

# Instruction Dataset v1.0'ın görev türleri (INSTRUCTION_CARD.md).
TASK_TYPES = ["kavram_aciklama", "coktan_secmeli_soru_uretimi", "algoritma_izleme", "karsilastirma",
              "kod_okuma", "karmasiklik_analizi", "hata_bulma", "yanlis_cevap_aciklama",
              "bilgi_yetersizligi", "konu_ozeti_anlatim"]

WORD = re.compile(r"\w+")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_jsonl(path: Path, records: Iterable[dict[str, Any]]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            n += 1
    return n


def normalize_question(text: str) -> str:
    """Rehber Adım 1, birebir aynı soru kontrolü: küçük harf, baştaki ve sondaki boşluk silinir."""
    return tr_lower(text).strip()


def word_ngrams(text: str, n: int = 8) -> set[tuple[str, ...]]:
    """Rehber Adım 1, çok benzer soru kontrolü: art arda n kelime (küçük harfle)."""
    words = WORD.findall(tr_lower(text))
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


def leakage_findings(questions: dict[str, str], train_questions: dict[str, str], n: int = 8) -> list[dict[str, Any]]:
    """Her değerlendirme sorusunu eğitim sorularıyla karşılaştırır (Rehber Adım 1).

    Dönen her bulgu: eval_id, train_id, tur (birebir | 8_kelime), ortak (eşleşen kelime dizisi; birebirde boş).
    Bir eval sorusu için yalnızca ilk eşleşen eğitim sorusu değil, hepsi döner.
    """
    exact: dict[str, list[str]] = {}
    index: dict[tuple[str, ...], list[str]] = {}
    for train_id, text in train_questions.items():
        exact.setdefault(normalize_question(text), []).append(train_id)
        for gram in word_ngrams(text, n):
            index.setdefault(gram, []).append(train_id)
    findings = []
    for eval_id, text in questions.items():
        for train_id in exact.get(normalize_question(text), []):
            findings.append({"eval_id": eval_id, "train_id": train_id, "tur": "birebir", "ortak": ""})
        seen: dict[str, tuple[str, ...]] = {}
        for gram in sorted(word_ngrams(text, n)):
            for train_id in index.get(gram, []):
                seen.setdefault(train_id, gram)
        for train_id, gram in seen.items():
            findings.append({"eval_id": eval_id, "train_id": train_id, "tur": "8_kelime", "ortak": " ".join(gram)})
    return findings

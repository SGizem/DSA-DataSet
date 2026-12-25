"""Genel Türkçe metin: Hugging Face'teki Türkçe Vikipedi (wikimedia/wikipedia, 20231101.tr), akış modunda.

Rehber Adım 2 (genel Türkçe test metni) ve Adım 3 (CPT'ye karıştırılan genel metin, replay) aynı karıştırılmış
akışı ve aynı uygunluk ölçütünü kullanır:
- veri setinin tamamı indirilmez (streaming=True), akış seed'le karıştırılır;
- 1.000 karakterden kısa makaleler atlanır (Rehber Adım 2'nin ölçütü; Adım 3 bir ölçüt vermiyor, aynı dağılımdan
  alınsın diye aynısı kullanılır);
- corpus'taki Türkçe Vikipedi maddeleri atlanır (vikipedi_tr 69 madde ve corpus v2.0'da eklenen vikipedi_tr_ek
  24 madde, elenenler dahil). Alınsaydı corpus test dokümanları CPT eğitimine girebilirdi. Tek istisna: genel
  test metnine daha önce seçilmiş "Düğüm (matematik)" (corpus v2.0'da vikipedi_tr_ek'e de girdi). Bu madde
  corpus'tan held_out_eval olarak elenir (config.filter.held_out_urls) ve burada atlanmaz; böylece genel test
  metni corpus v2.0'dan önceki hâliyle aynı kalır.
Uygun makalelerin ilk 300'ü genel test metnidir; CPT bu 300'ü atlayıp sıradakileri alır. Böylece test makaleleri
hiçbir eğitimde kullanılmaz (Rehber Adım 3: "kesinlikle tekrar kullanmayın").
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterator
from urllib.parse import unquote, urlsplit

import pandas as pd

from final.ortak import REGISTRY, SEED
from scripts.utils.text_utils import tr_lower

WIKI_DATASET = "wikimedia/wikipedia"
WIKI_CONFIG = "20231101.tr"
# Karıştırma tamponu: akıştan bu kadar makale okunup aralarından rastgele seçilir. Büyük tampon, seçimi
# dökümün başındaki makalelerle sınırlı kalmaktan kurtarır.
BUFFER_SIZE = 50_000
MIN_CHARS = 1000
N_TEST = 300
TR_WIKI_SOURCES = ("vikipedi_tr", "vikipedi_tr_ek")


def title_key(title: str) -> str:
    return tr_lower(title.replace("_", " ")).strip()


def corpus_titles() -> set[str]:
    """Corpus'taki bütün Türkçe Vikipedi maddelerinin başlıkları (elenenler dahil), URL'den de okunarak.
    Değerlendirme metni için corpus'tan elenen maddeler (held_out_eval) dahil edilmez."""
    reg = pd.read_csv(REGISTRY)
    rows = reg[reg["source_name"].isin(TR_WIKI_SOURCES) & (reg["exclusion_reason"] != "held_out_eval")]
    keys = {title_key(t) for t in rows["title"].dropna()}
    keys |= {title_key(unquote(urlsplit(u).path.rsplit("/", 1)[-1])) for u in rows["url"].dropna()}
    return keys


@dataclass
class StreamStats:
    read: int = 0
    too_short: int = 0
    in_corpus: list[str] = field(default_factory=list)


def eligible_articles(stats: StreamStats) -> Iterator[dict[str, Any]]:
    """Karıştırılmış akıştan uygun makaleler, akış sırasıyla. stats okunan ve atlanan sayılarını toplar."""
    from datasets import load_dataset
    excluded = corpus_titles()
    ds = load_dataset(WIKI_DATASET, WIKI_CONFIG, split="train", streaming=True)
    for article in ds.shuffle(seed=SEED, buffer_size=BUFFER_SIZE):
        stats.read += 1
        if len(article["text"]) < MIN_CHARS:
            stats.too_short += 1
            continue
        if title_key(article["title"]) in excluded:
            stats.in_corpus.append(article["title"])
            continue
        yield {"id": article["id"], "url": article["url"], "title": article["title"], "text": article["text"]}


def stream_info(stats: StreamStats) -> dict[str, Any]:
    return {"veri_seti": WIKI_DATASET, "alt_kume": WIKI_CONFIG, "seed": SEED, "karistirma_tamponu": BUFFER_SIZE,
            "en_az_karakter": MIN_CHARS, "akistan_okunan": stats.read, "kisa_atlanan": stats.too_short,
            "corpusta_oldugu_icin_atlanan": stats.in_corpus}

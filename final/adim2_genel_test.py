"""Rehber Adım 2, ilk madde: genel Türkçe test metni (eval/genel_test.jsonl).

Çalıştırma (proje kökünden, venv-final etkin): python -m final.adim2_genel_test

Türkçe Vikipedi'nin karıştırılmış akışından rastgele 300 makale, 1.000 karakterden kısalar atlanarak
(final/vikipedi.py). Bu makaleler hiçbir eğitimde kullanılmaz; yalnızca S0 ve S2'nin genel Türkçe perplexity'sini
ölçmek için.
"""
from __future__ import annotations

import json

from final.ortak import DRIVE_EVAL, ROOT, write_jsonl
from final.vikipedi import N_TEST, StreamStats, eligible_articles, stream_info

OUT = DRIVE_EVAL / "genel_test.jsonl"
INFO = ROOT / "reports" / "final" / "genel_test_bilgi.json"


def main() -> None:
    stats = StreamStats()
    picked = []
    for article in eligible_articles(stats):
        picked.append(article)
        if len(picked) == N_TEST:
            break
    write_jsonl(OUT, picked)
    chars = sum(len(a["text"]) for a in picked)
    info = {**stream_info(stats), "secilen_makale": len(picked), "toplam_karakter": chars,
            "makale_idleri": [a["id"] for a in picked]}
    INFO.parent.mkdir(parents=True, exist_ok=True)
    INFO.write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{OUT}: {len(picked)} makale, {chars:,} karakter (akıştan okunan {stats.read}, kısa atlanan "
          f"{stats.too_short}, corpus'ta olduğu için atlanan {len(stats.in_corpus)})")


if __name__ == "__main__":
    main()

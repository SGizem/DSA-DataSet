"""Rehber Adım 3: CPT verisi (data/final/cpt_train.jsonl, data/final/cpt_validation.jsonl).

Çalıştırma (proje kökünden, venv-final etkin; önce final.adim2_genel_test): python -m final.adim3_cpt_verisi

- Alan metni: corpus'un eğitim kümesindeki her dokümanın yalnızca text alanı. Toplam 20 milyon token'ın çok
  altında olduğu için hepsi kullanılır (Rehber: "Corpus'unuz daha küçükse hepsini kullanın").
- Genel metin (replay, %10): alan token sayısının dokuzda biri kadar Türkçe Vikipedi. Makaleler tek tek alınıp
  token'ları toplanır, hedefe ulaşınca durulur. Adım 2'nin 300 test makalesi atlanır (final/vikipedi.py).
- İkisi birleştirilip seed'le karıştırılır. Token sayımı S0'ın tokenizer'ıyla (Qwen3-1.7B-Base, özel token
  eklenmeden); bu tokenizer vizedeki Qwen3-4B-Base'inkiyle aynı kuralları kullanıyor.
- Doğrulama: corpus'un doğrulama kümesinden 300 doküman. Corpus v2.0'da kümede 1.370 doküman var; dosyadaki
  sırayla ilk 300'ü alınır (Adım 2'deki "ilk 300 doküman" kuralıyla aynı). Corpus v1.0'da kümede 58 doküman
  vardı, hepsi alınmıştı.
"""
from __future__ import annotations

import json
import random

from final.ortak import (DRIVE_DATA, DRIVE_EVAL, ROOT, S0_MODEL, S0_REVISION, SEED, VIZE_FINAL, read_jsonl,
                         write_jsonl)
from final.vikipedi import N_TEST, StreamStats, eligible_articles, stream_info

MAX_DOMAIN_TOKENS = 20_000_000
GENERAL_SHARE = 0.10
N_VALIDATION = 300
INFO = ROOT / "reports" / "final" / "cpt_bilgi.json"


def main() -> None:
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(S0_MODEL, revision=S0_REVISION)
    count = lambda text: len(tok.encode(text, add_special_tokens=False))  # noqa: E731

    domain = [d["text"] for d in read_jsonl(VIZE_FINAL / "train.jsonl")]
    domain_tokens = sum(count(t) for t in domain)
    assert domain_tokens <= MAX_DOMAIN_TOKENS, "20 milyon token sınırı aşıldı: Rehber'e göre seçim gerekir"
    target = round(domain_tokens * GENERAL_SHARE / (1 - GENERAL_SHARE))  # dokuzda biri

    test_ids = [a["id"] for a in read_jsonl(DRIVE_EVAL / "genel_test.jsonl")]
    stats = StreamStats()
    stream = eligible_articles(stats)
    first = [next(stream)["id"] for _ in range(N_TEST)]
    assert first == test_ids, "akışın ilk 300 uygun makalesi genel test metniyle aynı değil: akış sırası değişmiş"
    general, general_tokens = [], 0
    for article in stream:
        general.append(article)
        general_tokens += count(article["text"])
        if general_tokens >= target:
            break
    assert not {a["id"] for a in general} & set(test_ids)

    texts = [{"text": t} for t in domain] + [{"text": a["text"]} for a in general]
    random.Random(SEED).shuffle(texts)
    write_jsonl(DRIVE_DATA / "cpt_train.jsonl", texts)

    validation = [{"text": d["text"]} for d in read_jsonl(VIZE_FINAL / "validation.jsonl")][:N_VALIDATION]
    write_jsonl(DRIVE_DATA / "cpt_validation.jsonl", validation)
    validation_tokens = sum(count(v["text"]) for v in validation)

    total = domain_tokens + general_tokens
    info = {"tokenizer": f"{S0_MODEL}@{S0_REVISION[:7]}",
            "alan_dokuman": len(domain), "alan_token": domain_tokens,
            "genel_makale": len(general), "genel_token": general_tokens, "genel_hedef_token": target,
            "toplam_token": total, "genel_pay": round(general_tokens / total, 4),
            "atlanan_genel_test_makalesi": len(first), **stream_info(stats),
            "dogrulama_dokuman": len(validation), "dogrulama_token": validation_tokens, "karistirma_seed": SEED,
            "genel_makale_idleri": [a["id"] for a in general]}
    INFO.parent.mkdir(parents=True, exist_ok=True)
    INFO.write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"cpt_train.jsonl: {len(texts)} metin = {len(domain)} alan dokümanı ({domain_tokens:,} token) + "
          f"{len(general)} Vikipedi makalesi ({general_tokens:,} token); genel pay %{100 * general_tokens / total:.1f}")
    print(f"cpt_validation.jsonl: {len(validation)} doküman ({validation_tokens:,} token)")


if __name__ == "__main__":
    main()

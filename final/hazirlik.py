"""Rehber §4 (Hazırlık): vizeden gelen altı veri dosyasını Drive'a yüklenecek klasöre hazırlar.

Çalıştırma (proje kökünden): python -m final.hazirlik

Rehberin istediği alanlar:
- train/validation/test.jsonl: her satırda text. Vizedeki corpus dosyaları olduğu gibi kopyalanır (text ve
  metadata zaten var).
- instruction_{train,validation,test}.jsonl: messages ya da instruction+response; ayrıca task_type. Vizedeki SFT
  dosyalarında yalnızca id ve messages var; task_type ve with_context, aynı id ile instruction_v1.0.jsonl'den
  eklenir. Ayrım vizedeki gibi kalır, yeniden ve rastgele yapılmaz (Rehber §4).
Vizedeki dosyalara dokunulmaz; çıktılar drive/bitirme/data/final/ altına yazılır.
"""
from __future__ import annotations

import shutil

from final.ortak import DRIVE_DATA, SPLITS, TASK_TYPES, VIZE_FINAL, read_jsonl, write_jsonl


def main() -> None:
    DRIVE_DATA.mkdir(parents=True, exist_ok=True)
    for split in SPLITS:
        src = VIZE_FINAL / f"{split}.jsonl"
        docs = read_jsonl(src)
        assert all(d.get("text") for d in docs), f"{src}: text alanı boş satır var"
        shutil.copy2(src, DRIVE_DATA / src.name)
        print(f"{src.name}: {len(docs)} doküman kopyalandı")

    full = {r["id"]: r for r in read_jsonl(VIZE_FINAL / "instruction_v1.0.jsonl")}
    for split in SPLITS:
        rows = read_jsonl(VIZE_FINAL / f"instruction_{split}.jsonl")
        out = []
        for row in rows:
            meta = full[row["id"]]
            assert meta["split"] == split, f"{row['id']}: ayrım uyuşmuyor"
            assert meta["task_type"] in TASK_TYPES, f"{row['id']}: bilinmeyen görev türü"
            roles = [m["role"] for m in row["messages"]]
            assert roles == ["user", "assistant"], f"{row['id']}: beklenmeyen roller {roles}"
            out.append({"id": row["id"], "task_type": meta["task_type"], "with_context": meta["with_context"],
                        "messages": row["messages"]})
        n = write_jsonl(DRIVE_DATA / f"instruction_{split}.jsonl", out)
        print(f"instruction_{split}.jsonl: {n} örnek (task_type ve with_context eklendi)")


if __name__ == "__main__":
    main()

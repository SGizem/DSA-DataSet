"""Rehber Adım 8: kör puanlama tablosu (eval/puanlama.csv) ve anahtar (eval/anahtar.csv).

Çalıştırma (proje kökünden, venv-final etkin): python -m final.adim8_puanlama [--seed N]

Girdi: eval/eval_v1.0.jsonl ve Drive'dan indirilip eval/ altına konan cevaplar_S1.jsonl, cevaplar_S3.jsonl.

- S1 ve S3'ün bütün cevapları tek listede toplanır, seed'le karıştırılır, her satıra C0001, C0002 ... kodu verilir.
  Varsayılan seed 42. Corpus v2.0 ile yeniden eğitilen S3'ün tablosunu --seed 2027 ile ürettim: aynı seed eski
  tablonun sırasını aynen verirdi ve eski anahtarı (eval/onceki_egitim/anahtar.csv) bilen, kodlardan sistemi
  çıkarabilirdi.
- puanlama.csv: kod, soru, referans cevap, modelin cevabı ve boş puan sütunları (dogruluk, kapsam, uydurma,
  dogru_ret, puanlayan, not). Sistem adı yoktur. dogru_ret yalnızca bilgi yetersizliği sorularında doldurulur;
  hangi satırların bu sorulardan olduğu dogru_ret_doldur sütununda yazar (görev türü bilgisi, hangi sistemin
  cevabı olduğunu açığa vurmaz).
- anahtar.csv: her kodun hangi soruya ve hangi sisteme ait olduğu. Puanlama bitene kadar açılmaz.
Dosyalar UTF-8 (BOM'lu) yazılır: Google Sheets'te de Excel'de de Türkçe karakterler bozulmaz.
"""
from __future__ import annotations

import argparse
import csv
import random

from final.ortak import REPO_EVAL, SEED, read_jsonl

SISTEMLER = ["S1", "S3"]
PUAN_SUTUNLARI = ["dogruluk", "kapsam", "uydurma", "dogru_ret", "puanlayan", "not"]


def main(seed: int = SEED) -> None:
    sorular = {s["id"]: s for s in read_jsonl(REPO_EVAL / "eval_v1.0.jsonl")}
    satirlar = []
    for sistem in SISTEMLER:
        cevaplar = {c["id"]: c for c in read_jsonl(REPO_EVAL / f"cevaplar_{sistem}.jsonl")}
        eksik = set(sorular) - set(cevaplar)
        assert not eksik, f"{sistem}: {len(eksik)} sorunun cevabı yok (ör. {sorted(eksik)[:3]})"
        for soru_id, s in sorular.items():
            satirlar.append({"soru_id": soru_id, "sistem": sistem, "soru": s["question"],
                             "referans_cevap": s["reference_answer"], "model_cevabi": cevaplar[soru_id]["cevap"],
                             "bilgi": s["task_type"] == "bilgi_yetersizligi"})
    random.Random(seed).shuffle(satirlar)
    for i, satir in enumerate(satirlar, 1):
        satir["kod"] = f"C{i:04d}"

    with open(REPO_EVAL / "puanlama.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kod", "soru", "referans_cevap", "model_cevabi", "dogru_ret_doldur", *PUAN_SUTUNLARI])
        for s in satirlar:
            w.writerow([s["kod"], s["soru"], s["referans_cevap"], s["model_cevabi"], "evet" if s["bilgi"] else "",
                        *[""] * len(PUAN_SUTUNLARI)])
    with open(REPO_EVAL / "anahtar.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kod", "soru_id", "sistem"])
        for s in satirlar:
            w.writerow([s["kod"], s["soru_id"], s["sistem"]])
    print(f"puanlama.csv: {len(satirlar)} satır ({len(sorular)} soru x {len(SISTEMLER)} sistem), "
          f"dogru_ret doldurulacak {sum(s['bilgi'] for s in satirlar)} satır")
    print("anahtar.csv yazıldı. Puanlama bitene kadar açmayın.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seed", type=int, default=SEED, help="karıştırma seed'i (varsayılan 42)")
    main(parser.parse_args().seed)

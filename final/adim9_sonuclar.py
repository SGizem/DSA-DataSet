"""Rehber Adım 9: bütün ölçümleri bir araya getirir.

Çalıştırma (proje kökünden, venv-final etkin): python -m final.adim9_sonuclar

Girdi (eval/): puanlama_dolu.csv (Google Sheets'ten indirilen), anahtar.csv, eval_v1.0.jsonl, sonuclar.json.
Çıktı (eval/): sonuc_tablosu.md, sonuclar_ozet.json, hata_analizi.csv.

- puanlama_dolu.csv ile anahtar.csv kod sütunu üzerinden birleştirilir.
- Her sistem için ortalama doğruluk, ortalama kapsam ve uydurma oranı; bilgi yetersizliği soruları bu hesapta
  ayrı tutulur, onlar için yalnızca doğru ret oranı hesaplanır (Rehber Adım 9).
- Doğruluk görev türüne göre ayrılır.
- Bootstrap (Rehber Adım 9): her soru için S3'ün doğruluk puanından S1'inki çıkarılır; bu farklardan geri koyarak
  soru sayısı kadar çekilip ortalama alınır; 1.000 kez tekrarlanır; 1.000 ortalama sıralanıp en küçük 25'i ve en
  büyük 25'i atılır; kalan en küçük ve en büyük değer %95 aralığıdır. Ortalamalarla tutarlı olsun diye bilgi
  yetersizliği soruları bu farkta yoktur; onlar için doğru ret farkına aynı yöntem ayrıca uygulanır.
- Hata analizi: S3'ün doğruluğu 1 ya da 2 olan cevapları hata_analizi.csv'ye yazılır; en az 30'u okunup
  hata_turu ve muhtemel_neden sütunları doldurulur.
"""
from __future__ import annotations

import csv
import json
from collections import defaultdict

import numpy as np

from final.ortak import REPO_EVAL, SEED, TASK_TYPES, read_jsonl

SISTEMLER = ["S0", "S1", "S2", "S3"]
N_BOOTSTRAP = 1000


def read_csv(path) -> list[dict[str, str]]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def evet(deger: str) -> bool:
    return deger.strip().lower() in {"evet", "e", "yes", "1", "true"}


def bootstrap(farklar: list[float]) -> tuple[float, float, float]:
    """Rehber Adım 9'daki yöntem: 1.000 yeniden örnekleme, en küçük 25 ve en büyük 25 atılır."""
    rng = np.random.default_rng(SEED)
    x = np.asarray(farklar, dtype=float)
    ortalamalar = np.sort([rng.choice(x, size=len(x), replace=True).mean() for _ in range(N_BOOTSTRAP)])
    return float(x.mean()), float(ortalamalar[25]), float(ortalamalar[-26])


def karar(alt: float, ust: float) -> str:
    if alt > 0:
        return "S3 daha iyi (aralığın tamamı sıfırdan büyük)"
    if ust < 0:
        return "S1 daha iyi (aralığın tamamı sıfırdan küçük)"
    return "anlamlı bir fark bulunamadı (aralık sıfırı içeriyor)"


def main() -> None:
    sorular = {s["id"]: s for s in read_jsonl(REPO_EVAL / "eval_v1.0.jsonl")}
    anahtar = {r["kod"]: r for r in read_csv(REPO_EVAL / "anahtar.csv")}
    puanlar = read_csv(REPO_EVAL / "puanlama_dolu.csv")
    sonuclar = json.loads((REPO_EVAL / "sonuclar.json").read_text(encoding="utf-8"))

    sorunlar, satirlar = [], []
    for p in puanlar:
        k = anahtar[p["kod"]]
        s = sorular[k["soru_id"]]
        bilgi = s["task_type"] == "bilgi_yetersizligi"
        try:
            d, ka = int(p["dogruluk"]), int(p["kapsam"])
            assert 1 <= d <= 5 and 1 <= ka <= 5
        except (ValueError, AssertionError):
            sorunlar.append(f"{p['kod']}: dogruluk/kapsam 1-5 arası değil ('{p['dogruluk']}', '{p['kapsam']}')")
            continue
        if p["uydurma"].strip().lower() not in {"evet", "hayır", "hayir"}:
            sorunlar.append(f"{p['kod']}: uydurma evet/hayır değil")
        if bilgi and p["dogru_ret"].strip().lower() not in {"evet", "hayır", "hayir"}:
            sorunlar.append(f"{p['kod']}: bilgi yetersizliği sorusunda dogru_ret boş")
        satirlar.append({"kod": p["kod"], "soru_id": k["soru_id"], "sistem": k["sistem"], "task_type": s["task_type"],
                         "origin": s["origin"], "bilgi": bilgi, "dogruluk": d, "kapsam": ka,
                         "uydurma": evet(p["uydurma"]), "dogru_ret": evet(p["dogru_ret"]) if bilgi else None,
                         "not": p.get("not", ""), "puanlayan": p.get("puanlayan", ""),
                         "soru": s["question"], "referans": s["reference_answer"]})
    if len(puanlar) != len(anahtar):
        sorunlar.append(f"puanlama_dolu.csv {len(puanlar)} satır, anahtar {len(anahtar)} satır")
    if sorunlar:
        print("\n".join(sorunlar))
        raise SystemExit("Puanlama eksik ya da hatalı; önce düzeltin.")

    cevaplar = {sistem: {c["id"]: c["cevap"] for c in read_jsonl(REPO_EVAL / f"cevaplar_{sistem}.jsonl")}
                for sistem in ("S1", "S3")}
    by_sys = defaultdict(list)
    for r in satirlar:
        by_sys[r["sistem"]].append(r)

    ozet = {}
    for sistem in ("S1", "S3"):
        normal = [r for r in by_sys[sistem] if not r["bilgi"]]
        bilgi = [r for r in by_sys[sistem] if r["bilgi"]]
        ozet[sistem] = {"dogruluk": float(np.mean([r["dogruluk"] for r in normal])),
                        "kapsam": float(np.mean([r["kapsam"] for r in normal])),
                        "uydurma": float(np.mean([r["uydurma"] for r in normal])),
                        "dogru_ret": float(np.mean([r["dogru_ret"] for r in bilgi])),
                        "n_soru": len(normal), "n_bilgi": len(bilgi)}

    # Bootstrap: soru başına S3 - S1
    puan = {(r["soru_id"], r["sistem"]): r for r in satirlar}
    normal_ids = sorted({r["soru_id"] for r in satirlar if not r["bilgi"]})
    bilgi_ids = sorted({r["soru_id"] for r in satirlar if r["bilgi"]})
    f_dog = [puan[(i, "S3")]["dogruluk"] - puan[(i, "S1")]["dogruluk"] for i in normal_ids]
    f_ret = [int(puan[(i, "S3")]["dogru_ret"]) - int(puan[(i, "S1")]["dogru_ret"]) for i in bilgi_ids]
    b_dog, b_ret = bootstrap(f_dog), bootstrap(f_ret)

    def sayi(key, fmt="{:.2f}"):
        return fmt.format(sonuclar[key]).replace(".", ",") if key in sonuclar else "–"

    def yuzde(x):
        return f"%{100 * x:.0f}"

    lines = ["# Sonuçlar (Rehber Adım 9)", "", "`python -m final.adim9_sonuclar` üretir.", "",
             "## Özet tablo", "",
             "| Sistem | Alan PPL | Genel PPL | TurkishMMLU | Doğruluk (1–5) | Kapsam (1–5) | Uydurma | Doğru ret |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    adlar = {"S0": "S0 Hazır base", "S1": "S1 Hazır instruct", "S2": "S2 Domain Base", "S3": "S3 Domain Assistant"}
    for sistem in SISTEMLER:
        o = ozet.get(sistem)
        lines.append(f"| {adlar[sistem]} | {sayi(f'{sistem}_alan_ppl')} | {sayi(f'{sistem}_genel_ppl')} | "
                     f"{sayi(f'{sistem}_turkishmmlu', '{:.1f}')} | "
                     + (f"{o['dogruluk']:.2f} | {o['kapsam']:.2f} | {yuzde(o['uydurma'])} | {yuzde(o['dogru_ret'])} |"
                        .replace(".", ",") if o else "– | – | – | – |"))
    lines += ["", f"Doğruluk, kapsam ve uydurma {ozet['S1']['n_soru']} soru üzerinden (bilgi yetersizliği soruları "
                  f"hariç); doğru ret {ozet['S1']['n_bilgi']} bilgi yetersizliği sorusu üzerinden.", "",
              "## Görev türüne göre doğruluk", "", "| Görev türü | Soru | S1 | S3 | Fark (S3 − S1) |",
              "| --- | --- | --- | --- | --- |"]
    tur_ozet = {}
    for t in TASK_TYPES:
        ids = sorted({r["soru_id"] for r in satirlar if r["task_type"] == t})
        if not ids:
            continue
        s1 = np.mean([puan[(i, "S1")]["dogruluk"] for i in ids])
        s3 = np.mean([puan[(i, "S3")]["dogruluk"] for i in ids])
        tur_ozet[t] = {"n": len(ids), "S1": float(s1), "S3": float(s3)}
        lines.append(f"| {t} | {len(ids)} | {s1:.2f} | {s3:.2f} | {s3 - s1:+.2f} |".replace(".", ","))
    lines += ["", "## Soru kaynağına göre doğruluk", "",
              "instruction_test sorularını S3'ün eğitim verisiyle aynı yoldan ürettim; elle yazılan soruları değil. "
              "Bilgi yetersizliği soruları hariç.", "",
              "| Kaynak | Soru | S1 | S3 | Fark (S3 − S1) |", "| --- | --- | --- | --- | --- |"]
    kaynak_ozet = {}
    for origin in ("instruction_test", "elle_yazildi"):
        ids = sorted({r["soru_id"] for r in satirlar if r["origin"] == origin and not r["bilgi"]})
        if not ids:
            continue
        s1 = np.mean([puan[(i, "S1")]["dogruluk"] for i in ids])
        s3 = np.mean([puan[(i, "S3")]["dogruluk"] for i in ids])
        kaynak_ozet[origin] = {"n": len(ids), "S1": float(s1), "S3": float(s3)}
        lines.append(f"| {origin} | {len(ids)} | {s1:.2f} | {s3:.2f} | {s3 - s1:+.2f} |".replace(".", ","))
    lines += ["", "## Fark gerçek mi? (bootstrap, 1.000 tekrar)", "",
              "| Ölçüt | Soru | Ortalama fark (S3 − S1) | %95 aralığı | Sonuç |", "| --- | --- | --- | --- | --- |",
              f"| Doğruluk | {len(f_dog)} | {b_dog[0]:+.3f} | [{b_dog[1]:+.3f}, {b_dog[2]:+.3f}] | {karar(b_dog[1], b_dog[2])} |",
              f"| Doğru ret | {len(f_ret)} | {b_ret[0]:+.3f} | [{b_ret[1]:+.3f}, {b_ret[2]:+.3f}] | {karar(b_ret[1], b_ret[2])} |",
              "", "Doğru ret farkı: soru başına S3'ün doğru reddi (1/0) eksi S1'inki."]
    (REPO_EVAL / "sonuc_tablosu.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    hatalar = sorted((r for r in satirlar if r["sistem"] == "S3" and r["dogruluk"] <= 2), key=lambda r: r["soru_id"])
    # Yeniden çalıştırınca elle doldurulmuş hata_turu / muhtemel_neden kaybolmasın.
    onceki = {}
    if (REPO_EVAL / "hata_analizi.csv").exists():
        onceki = {s["kod"]: s for s in read_csv(REPO_EVAL / "hata_analizi.csv")}
    with open(REPO_EVAL / "hata_analizi.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kod", "soru_id", "task_type", "origin", "dogruluk", "soru", "referans_cevap", "S3_cevabi",
                    "puanlama_notu", "hata_turu", "muhtemel_neden"])
        for r in hatalar:
            w.writerow([r["kod"], r["soru_id"], r["task_type"], r["origin"], r["dogruluk"], r["soru"], r["referans"],
                        cevaplar["S3"][r["soru_id"]], r["not"],
                        onceki.get(r["kod"], {}).get("hata_turu", ""), onceki.get(r["kod"], {}).get("muhtemel_neden", "")])

    (REPO_EVAL / "sonuclar_ozet.json").write_text(json.dumps(
        {"sistemler": ozet, "gorev_turu": tur_ozet, "soru_kaynagi": kaynak_ozet, "olcumler": sonuclar,
         "bootstrap": {"dogruluk": dict(zip(["ortalama", "alt", "ust"], b_dog)),
                       "dogru_ret": dict(zip(["ortalama", "alt", "ust"], b_ret)), "tekrar": N_BOOTSTRAP,
                       "seed": SEED}}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(lines))
    print(f"\nhata_analizi.csv: S3'ün doğruluğu 1-2 olan {len(hatalar)} cevap (en az 30'u okunacak).")


if __name__ == "__main__":
    main()

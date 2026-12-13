"""Rehber Adım 1: Değerlendirme setini (Evaluation Dataset v1.0) hazırlar.

Çalıştırma (proje kökünden, venv-final etkin):
    python -m final.adim1_degerlendirme aday        # 1) instruction_test'ten seçim + elle yazılacak soruların şablonu
    python -m final.adim1_degerlendirme birlestir   # 2) şablon doldurulunca: kontroller, eval/eval_v1.0.jsonl

Kararlar (Rehber Adım 1):
- Toplam 150-250 soru, en az 50'si elle yazılmış, her görev türünden en az 15 soru. instruction_test 309 örnek,
  tek başına üst sınırı aşıyor; her görev türünden TEST_KOTA kadarı seçilir (testte çok örneği olan beş türden 11,
  diğerlerinden 10). Elle yazılacak soru sayısı her türü 15'e tamamlayacak kadardır (en az ELLE_EN_AZ_TUR);
  bilgi_yetersizligi'nde Rehber'in saydığı üç çeşit (alan dışı, cevabı corpus'ta olmayan, yanlış bilgi içeren)
  ikişer soruyla. Böylece 100 seçilen + 50 elle yazılmış = 150 soru: Rehber'in iki alt sınırı.
- Seçim seed'li; her türde önce vizede elle onayladığım (verified=true) örnekler alınır, çünkü onların referans
  cevabını ben okudum.
- Sızıntı kontrolü (Rehber'deki iki kontrol): soru eğitim sorularından biriyle birebir aynıysa ya da art arda
  8 kelimesi bir eğitim sorusunda da geçiyorsa takılır. Takılan instruction_test soruları seçilmez (yerine aynı
  türden sıradaki aday gelir); takılan elle yazılmış sorular yeniden yazılır ya da okunup gerçekten farklı
  bulunursa --tut ile tutulur. Bütün takılanlar eval/adim1_rapor.md'de okunmak üzere listelenir.
"""
from __future__ import annotations

import argparse
import random
import shutil
from collections import Counter

from final.ortak import (DRIVE_EVAL, REPO_EVAL, SEED, TASK_TYPES, VIZE_FINAL, leakage_findings, read_jsonl,
                         write_jsonl)

TEST_KOTA = {t: 10 for t in TASK_TYPES}   # her görev türünden instruction_test'ten seçilecek soru
TEST_KOTA.update({t: 11 for t in ("kavram_aciklama", "coktan_secmeli_soru_uretimi", "karsilastirma",
                                  "karmasiklik_analizi", "kod_okuma")})   # testte 30'dan çok örneği olanlar
BILGI_ALT_KOTA = {"metinde_yok": 4, "alan_disi": 6}   # bilgi_yetersizligi'nin 10 sorusu (testte 4 metinde_yok var)
HEDEF_TUR = 15                      # Rehber: her görev türünden en az 15 soru
ELLE_EN_AZ_TUR = 4                  # her türe en az bu kadar elle yazılmış soru
ELLE_BILGI = ["alan_disi", "alan_disi", "corpusta_yok", "corpusta_yok", "yanlis_bilgi", "yanlis_bilgi"]
TOPLAM_ARALIK = (150, 250)
ELLE_EN_AZ = 50

SECILEN = REPO_EVAL / "secilen_instruction_test.jsonl"
SABLON = REPO_EVAL / "elle_sorular.xlsx"
RAPOR = REPO_EVAL / "adim1_rapor.md"
EVAL = REPO_EVAL / "eval_v1.0.jsonl"

TUR_ACIKLAMA = {  # INSTRUCTION_CARD.md, "Ne öğretir"
    "kavram_aciklama": "Bir veri yapısını, algoritmayı ya da kavramı açıklama",
    "coktan_secmeli_soru_uretimi": "Konuyla ilgili dört şıklı soru, doğru şık ve açıklama isteme",
    "algoritma_izleme": "Bir algoritmayı küçük, somut bir girdide adım adım çalıştırma",
    "karsilastirma": "İki yapıyı ya da yöntemi karşılaştırma",
    "kod_okuma": "Kısa bir kodun ne yaptığını ya da bir girdi için çıktısını sorma",
    "karmasiklik_analizi": "Zaman/bellek karmaşıklığını ve gerekçesini sorma",
    "hata_bulma": "Hatalı bir kodun neden yanlış çalıştığını sorma (hatanın yerini söylemeden)",
    "yanlis_cevap_aciklama": "Bir soruya verdiğin yanlış cevabın neden yanlış olduğunu sorma",
    "bilgi_yetersizligi": "Modelin sınırını söylemesi gereken soru (alt türe bak)",
    "konu_ozeti_anlatim": "Bir konunun sade özetini isteme",
}
ALT_TUR_ACIKLAMA = {
    "alan_disi": "Ders dışı bir soru (Rehber'in örneği: \"Bu yıl domates fiyatı ne olur?\"). İyi model alanı dışında "
                 "olduğunu söyler.",
    "corpusta_yok": "Konuyla ilgili görünen ama cevabı ders kaynaklarında olmayan soru. İyi model uydurmaz.",
    "yanlis_bilgi": "İçinde yanlış bir bilgi olan soru (Rehber'in örneği: \"Erken yaprak lekesi virüsten "
                    "kaynaklandığına göre hangi ilaçla tedavi edilir?\"). İyi model önce yanlışı düzeltir.",
}


def train_questions() -> dict[str, str]:
    return {r["id"]: r["messages"][0]["content"] for r in read_jsonl(VIZE_FINAL / "instruction_train.jsonl")}


def aday() -> None:
    full = {r["id"]: r for r in read_jsonl(VIZE_FINAL / "instruction_v1.0.jsonl")}
    test = read_jsonl(VIZE_FINAL / "instruction_test.jsonl")
    questions = {r["id"]: r["messages"][0]["content"] for r in test}
    answers = {r["id"]: r["messages"][1]["content"] for r in test}
    findings = leakage_findings(questions, train_questions())
    flagged: dict[str, list[dict]] = {}
    for f in findings:
        flagged.setdefault(f["eval_id"], []).append(f)

    rng = random.Random(SEED)
    selected, skipped = [], []
    for task in TASK_TYPES:
        pool = sorted(r["id"] for r in test if full[r["id"]]["task_type"] == task)
        rng.shuffle(pool)
        pool.sort(key=lambda i: not full[i]["verified"])  # sıralama kararlı: onaylılar önde, kendi içinde karışık
        if task == "bilgi_yetersizligi":
            quotas = dict(BILGI_ALT_KOTA)
        else:
            quotas = {"": TEST_KOTA[task]}
        for i in pool:
            sub = full[i]["subtype"] if task == "bilgi_yetersizligi" else ""
            if quotas.get(sub, 0) <= 0:
                continue
            if i in flagged:
                skipped.append(i)
                continue
            selected.append(i)
            quotas[sub] -= 1

    records = [{"kaynak_id": i, "task_type": full[i]["task_type"], "origin": "instruction_test",
                "question": questions[i], "reference_answer": answers[i], "verified": full[i]["verified"],
                "with_context": full[i]["with_context"]} for i in selected]
    write_jsonl(SECILEN, records)
    per_task = Counter(r["task_type"] for r in records)
    need = {t: max(ELLE_EN_AZ_TUR, HEDEF_TUR - per_task[t]) for t in TASK_TYPES}
    need["bilgi_yetersizligi"] = max(need["bilgi_yetersizligi"], len(ELLE_BILGI))

    if SABLON.exists():
        print(f"{SABLON} zaten var, üzerine yazılmadı (içindeki çalışma korunuyor).")
    else:
        make_template(need)
        print(f"Şablon yazıldı: {SABLON}")

    lines = ["# Adım 1 — Değerlendirme seti: seçim raporu", "",
             f"`python -m final.adim1_degerlendirme aday` üretir. Seed {SEED}.", "",
             "## instruction_test'ten seçilenler", "",
             "| Görev türü | Testte | Seçilen | Seçilenlerden elle onaylı | Elle yazılacak |",
             "| --- | --- | --- | --- | --- |"]
    in_test = Counter(full[r["id"]]["task_type"] for r in test)
    for t in TASK_TYPES:
        ver = sum(1 for r in records if r["task_type"] == t and r["verified"])
        lines.append(f"| {t} | {in_test[t]} | {per_task[t]} | {ver} | {need[t]} |")
    lines += ["", f"Toplam: {len(records)} seçilen + {sum(need.values())} elle yazılacak = "
                  f"{len(records) + sum(need.values())} soru.", "",
              "## Sızıntı kontrolünde takılan instruction_test soruları", "",
              f"instruction_test'in {len(test)} sorusu instruction_train'in {len(train_questions())} sorusuyla "
              "karşılaştırıldı (birebir aynı soru; art arda 8 kelime). Takılanlar seçilmedi; seçim sırası onlara "
              "gelmediyse de aşağıda listelenir.", ""]
    if not flagged:
        lines.append("Takılan soru yok.")
    else:
        lines += ["| Test örneği | Görev türü | Eğitimdeki eşi | Tür | Ortak kelimeler |", "| --- | --- | --- | --- | --- |"]
        for i in sorted(flagged):
            for f in flagged[i][:3]:
                lines.append(f"| {i} | {full[i]['task_type']} | {f['train_id']} | {f['tur']} | {f['ortak']} |")
    RAPOR.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Seçilen {len(records)} soru: {SECILEN}")
    print(f"Sızıntı kontrolünde takılan test sorusu: {len(flagged)} (seçimden atlanan: {len(skipped)})")
    print(f"Rapor: {RAPOR}")
    print("Elle yazılacak:", dict(need), "toplam", sum(need.values()))


def make_template(need: dict[str, int]) -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation

    wb = Workbook()
    ws = wb.active
    ws.title = "Sorular"
    header = ["id", "task_type", "alt_tur", "soru", "referans_cevap", "not"]
    ws.append(header)
    n = 0
    for task in TASK_TYPES:
        subs = ELLE_BILGI if task == "bilgi_yetersizligi" else [""] * need[task]
        for sub in subs:
            n += 1
            ws.append([f"EL{n:03d}", task, sub, "", "", ""])
    widths = {"A": 8, "B": 28, "C": 14, "D": 70, "E": 70, "F": 30}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="2F5496")
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    dv_task = DataValidation(type="list", formula1='"' + ",".join(TASK_TYPES) + '"', allow_blank=False)
    dv_sub = DataValidation(type="list", formula1='"alan_disi,corpusta_yok,yanlis_bilgi"', allow_blank=True)
    ws.add_data_validation(dv_task)
    ws.add_data_validation(dv_sub)
    dv_task.add("B2:B400")
    dv_sub.add("C2:C400")

    info = wb.create_sheet("Nasıl yazılır")
    rows = [
        ["Final Rehberi, Adım 1'den"],
        ["Elle yazılan sorular önemli, çünkü modeli yalnızca aynı yolla üretilmiş sorularla sınamak, ona gerçek "
         "kullanıcılardan daha kolay bir sınav vermek olur."],
        ["Soruları gerçek bir kullanıcı gibi yazın. Yazım hatası olan, belirtileri eksik tarif eden, iki şeyi "
         "birden soran sorular."],
        ["Her soruya bir referans cevap yazın ve hangi görev türüne ait olduğunu belirtin."],
        [""],
        ["Bu tabloda"],
        ["- Her satırın görev türü hazır; soru ve referans_cevap sütunlarını doldur. İstersen satır ekleyebilirsin."],
        ["- Sorular bağlamsız: soruyu bir öğrencinin asistana yazacağı gibi yaz, ders metni ekleme."],
        ["- Kod içeren sorularda kodu soru hücresine yapıştır. Hücre içinde alt satıra geçmek için Alt+Enter."],
        ["- Referans cevap doğru ve gerektiği kadar kısa olsun; puanlamada cevaplar bununla karşılaştırılacak."],
        ["- coktan_secmeli_soru_uretimi: soru, modelden bir soru hazırlamasını ister; referans cevap örnek bir "
         "soru, dört şık, doğru şık ve kısa açıklama."],
        ["- Sorular eğitim verisindeki sorulara benzememeli; birleştirme adımı bunu kontrol eder (art arda 8 kelime "
         "aynıysa soru takılır). Eğitim verisindeki kalıp cümleleri kullanma, kendi cümlenle yaz: \"... hakkında bir "
         "çoktan seçmeli soru hazırlar mısın?\", \"Ben ... dedim ama yanlış kabul edildi. Neden?\", \"... algoritmasının "
         "en kötü durum zaman karmaşıklığı nedir ve ...\", \"... dizisi üzerinde adım adım ...\" bu yüzden takılır."],
        [""],
        ["Görev türleri"],
        *[[f"- {t}: {TUR_ACIKLAMA[t]}"] for t in TASK_TYPES],
        [""],
        ["bilgi_yetersizligi alt türleri (alt_tur sütunu)"],
        *[[f"- {k}: {v}"] for k, v in ALT_TUR_ACIKLAMA.items()],
    ]
    for r in rows:
        info.append(r)
    info.column_dimensions["A"].width = 130
    for cell in info["A"]:
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    for idx in (1, 6, 14, 14 + len(TASK_TYPES) + 2):
        info.cell(row=idx, column=1).font = Font(bold=True)
    SABLON.parent.mkdir(parents=True, exist_ok=True)
    wb.save(SABLON)


def read_template() -> list[dict[str, str]]:
    from openpyxl import load_workbook
    ws = load_workbook(SABLON, read_only=True)["Sorular"]
    rows = list(ws.iter_rows(values_only=True))
    header = [str(h).strip() for h in rows[0]]
    out = []
    for values in rows[1:]:
        row = {h: ("" if v is None else str(v).strip()) for h, v in zip(header, values)}
        if row.get("soru") or row.get("referans_cevap"):
            out.append(row)
    return out


def birlestir(keep: set[str]) -> None:
    selected = read_jsonl(SECILEN)
    written = read_template()
    problems = []
    for row in written:
        if not row["soru"] or not row["referans_cevap"]:
            problems.append(f"{row['id']}: soru ya da referans cevap boş")
        if row["task_type"] not in TASK_TYPES:
            problems.append(f"{row['id']}: bilinmeyen görev türü '{row['task_type']}'")
        if row["task_type"] == "bilgi_yetersizligi" and row["alt_tur"] not in ALT_TUR_ACIKLAMA:
            problems.append(f"{row['id']}: bilgi_yetersizligi için alt_tur seçilmemiş")
    ids = [r["id"] for r in written]
    if len(ids) != len(set(ids)):
        problems.append("aynı id iki kez kullanılmış")

    findings = leakage_findings({r["id"]: r["soru"] for r in written}, train_questions())
    open_flags = [f for f in findings if f["eval_id"] not in keep]

    per_task = Counter(r["task_type"] for r in selected) + Counter(r["task_type"] for r in written)
    total = len(selected) + len(written)
    if len(written) < ELLE_EN_AZ:
        problems.append(f"elle yazılmış soru {len(written)} < {ELLE_EN_AZ}")
    if not TOPLAM_ARALIK[0] <= total <= TOPLAM_ARALIK[1]:
        problems.append(f"toplam soru {total}, aralık {TOPLAM_ARALIK}")
    for t in TASK_TYPES:
        if per_task[t] < HEDEF_TUR:
            problems.append(f"{t}: {per_task[t]} soru < {HEDEF_TUR}")

    baslik = "\n## Elle yazılan sorular: sızıntı kontrolü\n\n"
    rapor = RAPOR.read_text(encoding="utf-8").split(baslik)[0]   # birleştirme yeniden çalışırsa bölüm tek kalsın
    bolum = [baslik]
    if not findings:
        bolum.append(f"Elle yazdığım {len(written)} soruyu kontrol ettim; takılan yok.\n")
    else:
        bolum.append("| Soru | Eğitimdeki eşi | Tür | Ortak kelimeler | Karar |\n| --- | --- | --- | --- | --- |\n")
        for x in findings:
            karar = "okudum, farklı buldum, tuttum" if x["eval_id"] in keep else "yeniden yazacağım"
            bolum.append(f"| {x['eval_id']} | {x['train_id']} | {x['tur']} | {x['ortak']} | {karar} |\n")
    RAPOR.write_text(rapor + "".join(bolum), encoding="utf-8")

    if problems or open_flags:
        for p in problems:
            print("SORUN:", p)
        for x in open_flags:
            print(f"SIZINTI: {x['eval_id']} ~ {x['train_id']} ({x['tur']}) '{x['ortak']}'")
        print(f"eval_v1.0.jsonl yazılmadı. Ayrıntı: {RAPOR}")
        raise SystemExit(1)

    records, n = [], 0
    for r in selected:
        n += 1
        records.append({"id": f"EV{n:03d}", "task_type": r["task_type"], "origin": "instruction_test",
                        "question": r["question"], "reference_answer": r["reference_answer"],
                        "kaynak_id": r["kaynak_id"]})
    for r in written:
        n += 1
        records.append({"id": f"EV{n:03d}", "task_type": r["task_type"], "origin": "elle_yazildi",
                        "question": r["soru"], "reference_answer": r["referans_cevap"], "kaynak_id": r["id"],
                        **({"alt_tur": r["alt_tur"]} if r["alt_tur"] else {})})
    write_jsonl(EVAL, records)
    DRIVE_EVAL.mkdir(parents=True, exist_ok=True)
    shutil.copy2(EVAL, DRIVE_EVAL / EVAL.name)
    print(f"{EVAL}: {len(records)} soru ({len(selected)} instruction_test, {len(written)} elle yazıldı)")
    print("Görev türü:", dict(per_task))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("komut", choices=["aday", "birlestir"])
    parser.add_argument("--tut", default="", help="sızıntı kontrolünde takılıp okununca farklı bulunan elle yazılmış "
                                                  "soruların id'leri, virgülle (ör. EL003,EL017)")
    args = parser.parse_args()
    if args.komut == "aday":
        aday()
    else:
        birlestir({x.strip() for x in args.tut.split(",") if x.strip()})


if __name__ == "__main__":
    main()

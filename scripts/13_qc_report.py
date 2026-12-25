"""FAZ 9: Doldurulmuş manuel kontrol CSV'lerinden kalite kontrol raporunu üretir ve instruction setine uygular.

Çalıştırma (proje kökünden):
    python -m scripts.13_qc_report --reviewer-name "<ad>" [--config ...] [--allow-partial] [--no-rebuild]
    python -m scripts.13_qc_report --expansion

--expansion: corpus v2.0'ın yeni kaynaklarındaki örneklemin raporu (manual_qc.expansion): iki tur yan yana,
1. turdan sonra elenen dokümanlar ayrı tabloda -> manual_qc.expansion.quality_report. Instruction setine ve
reports/quality_report.md'ye dokunmaz.

1. reports/manual_qc_corpus.csv ve reports/manual_qc_instruction.csv okunur. Kontrol sütunları 1 ya da 0 olmalı;
   boş satır varsa script durur (--allow-partial ile yalnızca dolu satırlar sayılır).
2. Kontrol bazında başarı oranları, kaynak / görev türü bazında tamamen başarılı oranı ve başarısız kontrol
   sayıları (hata türleri) -> reports/quality_report.md (rehber §15: kalite kontrol raporu).
   manual_qc.corpus_round1_csv varsa (aynı dokümanların önceki sürümdeki incelemesi) iki tur yan yana yazılır.
3. Instruction: beş kontrolün hepsi 1 olan örnekler onaylanır (verified=true, verified_by="manual:<ad>");
   herhangi biri 0 olanlar manual_rejected sebebiyle elenir (reports/exclusions.csv, aşama manual_qc).
   Kararlar data/instruction/manual_review.jsonl'e yazılır; ardından 11_build_instruction_dataset ve
   08_statistics yeniden çalıştırılır (--no-rebuild ile çalıştırılmaz).
"""
from __future__ import annotations

import argparse
import importlib
import subprocess
import sys
from datetime import datetime, timezone
from typing import Any

import pandas as pd

from scripts.utils.config import PROJECT_ROOT, add_common_args, load_config, resolve_path
from scripts.utils.llm import write_jsonl
from scripts.utils.logging_utils import log_summary, setup_logger
from scripts.utils.registry import drop_exclusions, log_exclusion

qc = importlib.import_module("scripts.12_sample_for_manual_qc")
STAGE = "manual_qc"


def pct(part: int, whole: int) -> str:
    return f"%{100 * part / whole:.1f}".replace(".", ",") if whole else "—"


def table(headers: list[str], rows: list[list[Any]]) -> list[str]:
    return ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |",
            *("| " + " | ".join(str(c) for c in row) + " |" for row in rows), ""]


def load_filled(path, checks: list[str], allow_partial: bool) -> pd.DataFrame:
    if not path.exists():
        raise SystemExit(f"{path} yok: önce scripts.12_sample_for_manual_qc.")
    df = pd.read_csv(path, encoding="utf-8-sig", dtype=str, keep_default_na=False)
    for c in checks:
        df[c] = df[c].str.strip()
    invalid = df[~df[checks].isin(["0", "1", ""]).all(axis=1)]
    if len(invalid):
        raise SystemExit(f"{path.name}: kontrol sütunlarında 0/1 dışında değer var (satır {list(invalid.index[:5] + 2)}).")
    filled = df[checks].ne("").all(axis=1)
    partial = df[checks].ne("").any(axis=1) & ~filled
    if partial.any():
        raise SystemExit(f"{path.name}: bazı kontrolleri boş bırakılmış satırlar var (satır {list(df.index[partial][:5] + 2)}).")
    if not filled.all() and not allow_partial:
        raise SystemExit(f"{path.name}: {int((~filled).sum())}/{len(df)} satır doldurulmamış. Hepsini doldurun ya da "
                         "--allow-partial ile yalnızca dolu satırları sayın.")
    out = df[filled].copy()
    for c in checks:
        out[c] = out[c].astype(int)
    return out


def check_rows(df: pd.DataFrame, checks: list[str]) -> list[list[Any]]:
    rows = [[c, f"{int(df[c].sum())}/{len(df)}", pct(int(df[c].sum()), len(df))] for c in checks]
    all_ok = int(df[checks].all(axis=1).sum())
    return rows + [["**hepsi başarılı**", f"{all_ok}/{len(df)}", pct(all_ok, len(df))]]


def group_rows(df: pd.DataFrame, by: str, checks: list[str]) -> list[list[Any]]:
    rows = []
    for g, part in df.groupby(by):
        ok = int(part[checks].all(axis=1).sum())
        failed = {c: int((part[c] == 0).sum()) for c in checks if (part[c] == 0).any()}
        rows.append([g, len(part), f"{ok} ({pct(ok, len(part))})", ", ".join(f"{c} {n}" for c, n in failed.items()) or "—"])
    return rows


def failures(df: pd.DataFrame, id_col: str, checks: list[str], extra: str) -> list[list[Any]]:
    bad = df[~df[checks].all(axis=1)]
    return [[r[id_col], r[extra], ", ".join(c for c in checks if r[c] == 0), r.get("notes", "") or "—"]
            for _, r in bad.iterrows()]


def round_rows(before: pd.DataFrame, after: pd.DataFrame, checks: list[str]) -> list[list[Any]]:
    """Aynı dokümanların iki inceleme turu: kontrol başına başarılı sayısı ve oranı."""
    if set(before["document_id"]) != set(after["document_id"]):
        raise SystemExit("Corpus 1. tur ve 2. tur farklı dokümanları içeriyor; turlar karşılaştırılamaz.")
    rows = []
    for c in checks + ["hepsi"]:
        b = int(before[checks].all(axis=1).sum()) if c == "hepsi" else int(before[c].sum())
        a = int(after[checks].all(axis=1).sum()) if c == "hepsi" else int(after[c].sum())
        name = "**hepsi başarılı**" if c == "hepsi" else c
        rows.append([name, f"{b}/{len(before)} ({pct(b, len(before))})", f"{a}/{len(after)} ({pct(a, len(after))})"])
    return rows


def corpus_section(df: pd.DataFrame, round1: pd.DataFrame | None = None) -> list[str]:
    checks = qc.CORPUS_CHECKS
    lines = ["## Domain corpus", "", f"İncelenen doküman: {len(df)}", ""]
    if round1 is not None:
        lines += ["### İki inceleme turu", "",
                  "Aynı dokümanları önce corpus v0.9'da inceledim, bulduğum hataları pipeline'da düzelttim, sonra "
                  "v1.0'da yeniden inceledim. Aşağıdaki diğer tablolar 2. turun (v1.0) sonuçlarıdır.", ""]
        lines += table(["Kontrol", "1. tur (v0.9)", "2. tur (v1.0)"], round_rows(round1, df, checks))
    lines += ["### Kontrol bazında başarı", ""] + table(["Kontrol", "Başarılı", "Oran"], check_rows(df, checks))
    lines += ["### Kaynak bazında", ""] + table(["Kaynak", "İncelenen", "Hepsi başarılı", "Başarısız kontroller"],
                                                 group_rows(df, "source_name", checks))
    bad = failures(df, "document_id", checks, "source_name")
    lines += ["### Hatalı dokümanlar", ""]
    lines += table(["Doküman", "Kaynak", "Başarısız kontroller", "Not"], bad) if bad else ["Hatalı doküman yok.", ""]
    return lines


def instruction_section(df: pd.DataFrame) -> list[str]:
    checks = qc.INSTRUCTION_CHECKS
    lines = ["## Instruction dataset", "", f"İncelenen örnek: {len(df)}", ""]
    lines += ["### Kontrol bazında başarı", ""] + table(["Kontrol", "Başarılı", "Oran"], check_rows(df, checks))
    lines += ["### Görev türü bazında", ""] + table(["Görev türü", "İncelenen", "Hepsi başarılı", "Başarısız kontroller"],
                                                     group_rows(df, "task_type", checks))
    bad = failures(df, "key", checks, "task_type")
    lines += ["### Setten çıkarılan örnekler", ""]
    lines += table(["Örnek", "Görev türü", "Başarısız kontroller", "Not"], bad) if bad else ["Çıkarılan örnek yok.", ""]
    return lines


def apply_instruction_review(cfg: dict[str, Any], df: pd.DataFrame, reviewer: str) -> tuple[int, int]:
    checks = qc.INSTRUCTION_CHECKS
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    reviews, rejected = [], 0
    drop_exclusions(cfg, "instruction", set(df["key"]), STAGE)
    for _, r in df.sort_values("key").iterrows():
        approved = bool(r[checks].all())
        reviews.append({"key": r["key"], "approved": approved, "reviewer": reviewer, "timestamp": stamp})
        if not approved:
            failed = ", ".join(c for c in checks if r[c] == 0)
            note = f"; not: {r['notes']}" if r.get("notes") else ""
            log_exclusion(cfg, "instruction", r["key"], STAGE, "manual_rejected", f"başarısız: {failed}{note}"[:300])
            rejected += 1
    write_jsonl(resolve_path(cfg, "instruction_dir") / "manual_review.jsonl", reviews)
    return len(reviews) - rejected, rejected


def expansion_report(cfg: dict[str, Any], allow_partial: bool, logger) -> None:
    """Corpus v2.0 yeni kaynak örnekleminin iki turlu raporu. 2. tur 1. turun hâlâ final olan dokümanlarıdır."""
    from scripts.utils.registry import load_registry
    e, checks = cfg["manual_qc"]["expansion"], qc.CORPUS_CHECKS
    round1 = load_filled(PROJECT_ROOT / e["corpus_round1_csv"], checks, allow_partial)
    round2 = load_filled(PROJECT_ROOT / e["corpus_csv"], checks, allow_partial)
    if not set(round2["document_id"]) <= set(round1["document_id"]):
        raise SystemExit("2. turda 1. turda olmayan doküman var; turlar karşılaştırılamaz.")
    registry = load_registry(cfg).set_index("document_id")
    dropped = round1[~round1["document_id"].isin(round2["document_id"])]
    not_excluded = [d for d in dropped["document_id"] if registry.loc[d, "status"] != "excluded"]
    if not_excluded:
        raise SystemExit(f"2. turda olmayan ama elenmemiş dokümanlar: {not_excluded}")
    kept1 = round1[round1["document_id"].isin(round2["document_id"])]
    wrong = dropped[dropped["in_domain"] == 0]
    false_pos = sorted(dropped.loc[dropped["in_domain"] == 1, "document_id"])
    q = cfg["project"]["random_seed"]
    lines = ["# Kalite kontrol raporu: corpus v2.0 yeni kaynakları", "",
             f"`python -m scripts.13_qc_report --expansion` üretir. Tarih: {datetime.now().strftime('%d.%m.%Y')}. "
             f"Örneklemi `scripts/12_sample_for_manual_qc.py --expansion` seed {q} ile çekti: yalnızca corpus "
             "v2.0'da eklenen kaynakların dokümanları, kaynağa göre orantılı tabakalı, kaynak başına en az "
             f"{cfg['manual_qc']['min_per_source']}. Vize kaynaklarının dokümanları v1.0'da iki turda incelendi "
             "(`reports/quality_report.md`); metinleri değişmedi. Her kontrol 1 (başarılı) ya da 0 (başarısız).", "",
             "Kontrol tanımları: readable (metin okunabiliyor), in_domain (veri yapıları ve algoritmalar alanında, "
             "`DATASET_CARD.md` \"Kapsam\" kurallarına göre), extraction_ok (metin eksiksiz ve doğru sırada "
             "çıkarılmış), header_footer_clean (başlık/altbilgi, menü, gezinme kalıntısı yok), no_broken_chars (bozuk "
             "karakter yok), metadata_ok (başlık, kaynak, dil, yıl, alt konu doğru).", "",
             "## İki kontrol turu", "",
             f"1. turda {len(round1)} doküman kontrol edildi. Bulunan hatalar pipeline'da düzeltildi (`experiments.md`, "
             f"25.12.2026); kapsam dışı içerik için eklenen kurallar corpus'un tamamına uygulandı. Bu kurallarla "
             f"örneklemden {len(dropped)} doküman elendi: {len(wrong)} tanesi 1. turda kapsam dışı işaretlenmişti"
             + (f", {len(dropped) - len(wrong)} tanesi ({', '.join(false_pos)}) 1. turda kapsam içiydi (kuralın yanlış "
                "pozitifi)" if false_pos else "")
             + f". Kalan {len(round2)} doküman 2. turda güncel metinleriyle yeniden kontrol edildi.", ""]
    rows = []
    for c in checks + ["hepsi"]:
        def count(df):
            return int(df[checks].all(axis=1).sum()) if c == "hepsi" else int(df[c].sum())
        name = "**hepsi başarılı**" if c == "hepsi" else c
        rows.append([name, f"{count(round1)}/{len(round1)} ({pct(count(round1), len(round1))})",
                     f"{count(kept1)}/{len(kept1)} ({pct(count(kept1), len(kept1))})",
                     f"{count(round2)}/{len(round2)} ({pct(count(round2), len(round2))})"])
    lines += table(["Kontrol", "1. tur (hepsi)", "1. tur (2. turdakiler)", "2. tur"], rows)
    lines += ["### 1. turun bulguları", ""]
    lines += table(["Doküman", "Kaynak", "Başarısız kontroller", "Not"], failures(round1, "document_id", checks, "source_name"))
    lines += ["### 1. turdan sonra elenen dokümanlar", ""]
    lines += table(["Doküman", "Kaynak", "Başlık", "Eleme gerekçesi"],
                   [[d, registry.loc[d, "source_name"], registry.loc[d, "title"], registry.loc[d, "exclusion_detail"]]
                    for d in dropped["document_id"]])
    lines += ["## 2. tur", "", "### Kontrol bazında başarı", ""] + table(["Kontrol", "Başarılı", "Oran"],
                                                                         check_rows(round2, checks))
    lines += ["### Kaynak bazında", ""] + table(["Kaynak", "İncelenen", "Hepsi başarılı", "Başarısız kontroller"],
                                                 group_rows(round2, "source_name", checks))
    bad = failures(round2, "document_id", checks, "source_name")
    lines += ["### Hatalı dokümanlar", ""]
    lines += table(["Doküman", "Kaynak", "Başarısız kontroller", "Not"], bad) if bad else ["Hatalı doküman yok.", ""]
    out = PROJECT_ROOT / e["quality_report"]
    out.write_text("\n".join(lines), encoding="utf-8")
    logger.info("Kalite raporu (v2.0): %s | 1. tur %d doküman, hepsi başarılı %s | 2. tur %d doküman, %s | elenen %d",
                qc.rel(out), len(round1), pct(int(round1[checks].all(axis=1).sum()), len(round1)), len(round2),
                pct(int(round2[checks].all(axis=1).sum()), len(round2)), len(dropped))
    log_summary(logger, len(round1), len(round2), 0, len(dropped))


def main() -> None:
    parser = add_common_args(argparse.ArgumentParser(description=__doc__.splitlines()[0]))
    parser.add_argument("--reviewer-name", help="Manuel kontrolü yapan kişi (verified_by'a yazılır)")
    parser.add_argument("--expansion", action="store_true", help="Corpus v2.0 yeni kaynak örnekleminin raporu")
    parser.add_argument("--allow-partial", action="store_true", help="Doldurulmamış satırları sayma")
    parser.add_argument("--no-rebuild", action="store_true", help="11 ve 08'i yeniden çalıştırma")
    args = parser.parse_args()
    cfg = load_config(args.config)
    logger = setup_logger("13_qc_report", cfg)
    if args.expansion:
        expansion_report(cfg, args.allow_partial, logger)
        return
    if not args.reviewer_name:
        parser.error("--reviewer-name gerekli (instruction onayları verified_by alanına yazılır)")
    q = cfg["manual_qc"]
    corpus = load_filled(PROJECT_ROOT / q["corpus_csv"], qc.CORPUS_CHECKS, args.allow_partial)
    round1_path = PROJECT_ROOT / q["corpus_round1_csv"] if q.get("corpus_round1_csv") else None
    round1 = (load_filled(round1_path, qc.CORPUS_CHECKS, args.allow_partial)
              if round1_path is not None and round1_path.exists() else None)
    instruction = load_filled(PROJECT_ROOT / q["instruction_csv"], qc.INSTRUCTION_CHECKS, args.allow_partial)

    approved, rejected = apply_instruction_review(cfg, instruction, args.reviewer_name)
    lines = ["# Kalite kontrol raporu", "",
             f"`python -m scripts.13_qc_report` üretir. İnceleyen: {args.reviewer_name}. Tarih: "
             f"{datetime.now().strftime('%d.%m.%Y')}. Örneklemi `scripts/12_sample_for_manual_qc.py` seed "
             f"{cfg['project']['random_seed']} ile çekti: corpus kaynağa, instruction seti görev türüne göre orantılı "
             "tabakalı. Her kontrol 1 (başarılı) ya da 0 (başarısız).", "",
             "Kontrol tanımları:", "",
             "- Corpus: readable (metin okunabiliyor), in_domain (veri yapıları ve algoritmalar alanında), "
             "extraction_ok (metin eksiksiz ve doğru sırada çıkarılmış), header_footer_clean (başlık/altbilgi, sayfa "
             "numarası, menü kalıntısı yok), no_broken_chars (bozuk karakter yok), metadata_ok (başlık, kaynak, dil, "
             "yıl, alt konu doğru).",
             "- Instruction: instruction_clear (talimat anlaşılır), response_correct (cevap doğru), grounded_in_source "
             "(cevap kaynak metinle tutarlı), answers_instruction (cevap talimatı karşılıyor), task_type_ok (örnek "
             "görev türüne uyuyor).", ""]
    lines += corpus_section(corpus, round1) + instruction_section(instruction)
    lines += ["## Uygulanan işlem", "",
              f"Instruction setinde incelediğim {len(instruction)} örnekten {approved} tanesini onayladım "
              f"(verified=true, verified_by=manual:{args.reviewer_name}); {rejected} tanesini manual_rejected sebebiyle "
              "setten çıkardım (reports/exclusions.csv, aşama manual_qc). Corpus'taki inceleme yalnızca ölçüm içindi; "
              "hatalı dokümanların listesi yukarıda.", ""]
    report = PROJECT_ROOT / q["quality_report"]
    report.write_text("\n".join(lines), encoding="utf-8")
    logger.info("Kalite raporu: %s | corpus %d doküman, hepsi başarılı %s | instruction %d örnek, onay %d, ret %d",
                qc.rel(report), len(corpus), pct(int(corpus[qc.CORPUS_CHECKS].all(axis=1).sum()), len(corpus)),
                len(instruction), approved, rejected)

    if not args.no_rebuild:
        for script in ("scripts.11_build_instruction_dataset", "scripts.08_statistics"):
            logger.info("Çalıştırılıyor: %s", script)
            subprocess.run([sys.executable, "-m", script, "--config", args.config], check=True, cwd=PROJECT_ROOT)
    log_summary(logger, len(corpus) + len(instruction), len(corpus) + approved, 0, rejected)


if __name__ == "__main__":
    main()

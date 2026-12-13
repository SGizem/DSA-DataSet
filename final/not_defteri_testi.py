"""Colab not defterlerinin kodunu yerelde, CPU'da ve çok küçük boyutlarla baştan sona çalıştırır.

Çalıştırma (proje kökünden, venv-final etkin):
    python -m final.not_defteri_testi <çalışma klasörü>

Amaç Colab'a geçmeden kod hatalarını bulmak. Not defterleri hücre hücre, her biri yeni bir oturumdaymış gibi ayrı
bir ad alanında çalıştırılır; Colab'a özgü satırlar (! ile başlayan kurulum, % ile başlayan TensorBoard) atlanır.
Ayarlar hücresinden sonra yalnızca boyutlar küçültülür (sequence length, örnek sayıları, adım aralıkları);
kodun kendisi değişmez. DENEME = True olduğu için model Qwen3-0.6B'dir. fp16 ve GPU yolu burada denenemez;
onu Colab'daki küçük deneme dener.
"""
from __future__ import annotations

import json
import os
import sys
import time
import traceback
from pathlib import Path

from final.ortak import DRIVE, read_jsonl, write_jsonl

NOTEBOOKS = ["adim2_hazir_modeller.ipynb", "adim4_cpt.ipynb", "adim5_domain_base.ipynb", "adim6_sft.ipynb",
             "adim7_domain_assistant.ipynb", "sunum_demo.ipynb"]   # hf_yukleme token ve kart ister, burada denenmez
KUCULT = """
MAX_LEN = 256
MAX_YENI = 16
N_PPL = 2
N_SORU = 2
MMLU_LIMIT = 1
N_CPT, N_CPT_VAL = 6, 2
N_SFT, N_SFT_VAL = 8, 4
CPT_ADIM, CPT_LOG = 1, 1
SFT_ADIM, SFT_LOG = 1, 1
"""


def build_test_root(root: Path) -> None:
    """Drive klasörünün küçük bir kopyası: kısa metinler, kısa örnekler."""
    data, ev = root / "data" / "final", root / "eval"
    src_data, src_eval = DRIVE / "data" / "final", DRIVE / "eval"
    for name in ("test.jsonl", "cpt_train.jsonl", "cpt_validation.jsonl"):
        rows = read_jsonl(src_data / name)[:8]
        write_jsonl(data / name, [{**r, "text": r["text"][:1500]} for r in rows])
    write_jsonl(ev / "genel_test.jsonl", [{**r, "text": r["text"][:1500]} for r in read_jsonl(src_eval / "genel_test.jsonl")[:4]])
    for split, n in (("train", 12), ("validation", 6), ("test", 3)):
        rows = read_jsonl(src_data / f"instruction_{split}.jsonl")
        rows.sort(key=lambda r: len(r["messages"][0]["content"]) + len(r["messages"][1]["content"]))
        write_jsonl(data / f"instruction_{split}.jsonl", rows[:n])


def run_notebook(path: Path) -> bool:
    nb = json.loads(path.read_text(encoding="utf-8"))
    ns: dict = {"__name__": "__main__"}
    code_cells = [c for c in nb["cells"] if c["cell_type"] == "code"]
    for i, cell in enumerate(code_cells, 1):
        src = "".join(cell["source"])
        lines = [ln for ln in src.splitlines() if not ln.lstrip().startswith(("!", "%"))]
        code = "\n".join(lines)
        if not code.strip():
            continue
        t0 = time.time()
        try:
            exec(compile(code, f"{path.name}[{i}]", "exec"), ns)
            if "DENEME = True" in src:   # ayarlar hücresi: yalnızca boyutları küçült
                exec(KUCULT, ns)
        except Exception:
            print(f"!!! {path.name} hücre {i} HATA:")
            traceback.print_exc()
            return False
        print(f"--- {path.name} hücre {i}/{len(code_cells)} tamam ({time.time() - t0:.0f} sn)", flush=True)
    return True


def main() -> None:
    root = Path(sys.argv[1]).resolve()
    build_test_root(root)
    os.environ["BITIRME_KOK"] = str(root)
    os.environ.setdefault("MPLBACKEND", "Agg")
    only = sys.argv[2:] or NOTEBOOKS
    for name in only:
        print(f"===== {name} =====", flush=True)
        if not run_notebook(Path("notebooks") / name):
            raise SystemExit(1)
    print("Bütün not defterleri hatasız çalıştı.")
    print(json.dumps(json.loads((root / "deneme" / "eval" / "sonuclar.json").read_text(encoding="utf-8")), indent=1))


if __name__ == "__main__":
    main()

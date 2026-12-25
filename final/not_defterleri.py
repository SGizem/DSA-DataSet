"""Final dönemi Colab not defterlerini üretir (notebooks/ ve drive/bitirme/notebooks/).

Çalıştırma (proje kökünden): python -m final.not_defterleri

Her not defteri Rehber §4'teki gibi aynı hücrelerle başlar: kurulum, ayarlar (Drive, klasörler, modeller) ve
yardımcı fonksiyonlar. Bu hücreler burada tek yerde yazılır; not defterleri birbirinden kopmasın diye elle
düzenlenmez, bu script yeniden çalıştırılır.
"""
from __future__ import annotations

import json
import shutil
import textwrap

from final.ortak import (DENEME_MODEL, DENEME_REVISION, DRIVE, ROOT, S0_MODEL, S0_REVISION, S1_MODEL, S1_REVISION,
                         SISTEM_MESAJI)

DENEME_S1_MODEL, DENEME_S1_REVISION = "Qwen/Qwen3-0.6B", "c1899de289a04d12100db370d81485cdf75e47ca"
OUT = ROOT / "notebooks"


def md(text: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": textwrap.dedent(text).strip("\n").splitlines(True)}


def code(text: str) -> dict:
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
            "source": textwrap.dedent(text).strip("\n").splitlines(True)}


KURULUM = code('''
    # KURULUM — Rehber §3'teki sürümler. Sürüm belirtilmezse bir ay sonra aynı kod hata verebilir.
    !pip install -q "transformers==5.22.1" "trl==1.17.1" "peft==0.21.2" "datasets==5.1.0" "accelerate==1.15.0" "lm_eval==0.4.13"
    # Colab'da hazır gelen torchao 0.10 eski: PEFT 0.21.2 LoRA'yı bağlarken torchao'yu bulursa sürümüne bakıp
    # ImportError veriyor (0.16 ve üstünü istiyor). Biz torchao kullanmıyoruz; kaldırınca PEFT onu atlıyor.
    !pip uninstall -y -q torchao
''')

AYARLAR = code(f'''
    # AYARLAR — her oturumda çalıştırın.
    DENEME = True   # Rehber §4 "Önce küçük bir deneme": Qwen3-0.6B ve verinin küçük bir parçası. Asıl iş için False.

    import gc, json, math, os, time
    from pathlib import Path
    import torch

    if "BITIRME_KOK" in os.environ:            # yalnızca yerel kod testi (final/not_defteri_testi.py)
        KOK = Path(os.environ["BITIRME_KOK"])
    else:                                      # Colab: Drive'daki bitirme klasörü (Rehber §4)
        from google.colab import drive
        drive.mount("/content/drive")
        KOK = Path("/content/drive/MyDrive/bitirme")

    VERI = KOK / "data" / "final"              # girdi: vizeden gelen veri ve CPT verisi
    EVAL_GIRDI = KOK / "eval"                  # girdi: eval_v1.0.jsonl, genel_test.jsonl
    IS = KOK / "deneme" if DENEME else KOK     # çıktılar: küçük denemeninkiler asıl sonuçlara karışmasın
    EVAL = IS / "eval"                         # cevaplar, sonuclar.json, loss eğrileri
    MODELLER = IS / "models"                   # checkpoint'ler, adapter'lar, birleştirilmiş modeller
    for klasor in (EVAL, MODELLER):
        klasor.mkdir(parents=True, exist_ok=True)

    SEED = 42
    # Rehber Adım 2: S1 ve S3'e sorulan her sorunun başındaki sabit sistem mesajı. Dönem boyunca değişmez.
    SISTEM_MESAJI = {SISTEM_MESAJI!r}
    if DENEME:
        S0 = ("{DENEME_MODEL}", "{DENEME_REVISION}")
        S1 = ("{DENEME_S1_MODEL}", "{DENEME_S1_REVISION}")
    else:
        S0 = ("{S0_MODEL}", "{S0_REVISION}")   # hazır base model
        S1 = ("{S1_MODEL}", "{S1_REVISION}")        # hazır instruct model
    DOMAIN_BASE = MODELLER / "domain_base_v1.0"            # S2
    DOMAIN_ASSISTANT = MODELLER / "domain_assistant_v1.0"  # S3

    MAX_LEN = 1024        # sequence length (Rehber Adım 4 ve 6)
    MAX_YENI = 512        # cevap başına en fazla üretilen token (Rehber Adım 2)
    N_PPL = 20 if DENEME else 300        # perplexity metin sayısı (Rehber Adım 2: test kümesinin ilk 300 dokümanı)
    N_SORU = 10 if DENEME else None      # değerlendirme sorusu (None: hepsi)
    MMLU_LIMIT = 10 if DENEME else None  # TurkishMMLU'da ders başına soru (None: hepsi, 100)
    N_CPT, N_CPT_VAL = (50, 10) if DENEME else (None, None)    # CPT doküman sayısı (Rehber §4: örneğin 50 doküman)
    N_SFT, N_SFT_VAL = (300, 50) if DENEME else (None, None)   # SFT eğitim ve doğrulama örneği
    # Doğrulama ve kayıt aralığı (Rehber: CPT 200, SFT 50). Küçük denemede eğitim birkaç adım sürdüğü için daha sık.
    CPT_ADIM, CPT_LOG = (2, 1) if DENEME else (200, 5)
    SFT_ADIM, SFT_LOG = (10, 2) if DENEME else (50, 10)

    CIHAZ = "cuda" if torch.cuda.is_available() else "cpu"
    DTYPE = torch.float16 if CIHAZ == "cuda" else torch.float32   # Rehber: modeli 16 bit yükleyin
    FP16 = CIHAZ == "cuda"                                        # Rehber: fp16 açık, bf16 kapalı (T4 bf16 desteklemez)
    print("Kök:", KOK, "| çıktılar:", IS, "| S0:", S0[0], "| cihaz:",
          torch.cuda.get_device_name(0) if CIHAZ == "cuda" else "CPU")
''')

YARDIMCI = code('''
    # YARDIMCI FONKSİYONLAR
    from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig


    def read_jsonl(yol):
        with open(yol, encoding="utf-8") as f:
            return [json.loads(satir) for satir in f if satir.strip()]


    def append_jsonl(yol, kayit):
        with open(yol, "a", encoding="utf-8") as f:
            f.write(json.dumps(kayit, ensure_ascii=False) + "\\n")


    def sonuc_kaydet(**degerler):
        """eval/sonuclar.json'a sayı ekler ya da günceller (S0_alan_ppl, S2_turkishmmlu ...)."""
        yol = EVAL / "sonuclar.json"
        sonuclar = json.loads(yol.read_text(encoding="utf-8")) if yol.exists() else {}
        sonuclar.update(degerler)
        yol.write_text(json.dumps(sonuclar, ensure_ascii=False, indent=2), encoding="utf-8")
        print("sonuclar.json:", sonuclar)


    def model_yukle(yer, revision=None):
        tok = AutoTokenizer.from_pretrained(yer, revision=revision)
        model = AutoModelForCausalLM.from_pretrained(yer, revision=revision, dtype=DTYPE).to(CIHAZ)
        model.eval()
        return model, tok


    def bellegi_bosalt():
        gc.collect()
        if CIHAZ == "cuda":
            torch.cuda.empty_cache()


    @torch.no_grad()
    def perplexity(model, tok, metinler, parca=1024):
        """Rehber Adım 2: dokümanlar 1.024 token'lık parçalara bölünür; her parça modele hem girdi hem etiket
        (labels) olarak verilir ve model o parçanın loss'unu döndürür; bütün parçaların loss'unun ortalaması
        alınır; perplexity = e^(ortalama loss). Tek token'lık parçada tahmin edilecek token olmadığı için atlanır."""
        kayiplar = []
        for metin in metinler:
            ids = tok(metin, add_special_tokens=False)["input_ids"]
            for i in range(0, len(ids), parca):
                p = ids[i:i + parca]
                if len(p) < 2:
                    continue
                x = torch.tensor([p], device=CIHAZ)
                kayiplar.append(model(input_ids=x, labels=x).loss.item())
        ortalama = sum(kayiplar) / len(kayiplar)
        return math.exp(ortalama), ortalama, len(kayiplar)


    def ppl_olc(model, tok, etiket):
        """Alan (corpus test kümesi) ve genel Türkçe (Vikipedi) metinlerinde perplexity; sonuclar.json'a yazar."""
        alan = [d["text"] for d in read_jsonl(VERI / "test.jsonl")][:N_PPL]
        genel = [d["text"] for d in read_jsonl(EVAL_GIRDI / "genel_test.jsonl")][:N_PPL]
        sonuc = {}
        for ad, metinler in (("alan", alan), ("genel", genel)):
            t0 = time.time()
            ppl, ort, n = perplexity(model, tok, metinler)
            print(f"{etiket} {ad}: {len(metinler)} metin, {n} parça, ortalama loss {ort:.4f}, "
                  f"perplexity {ppl:.3f} ({time.time() - t0:.0f} sn)")
            sonuc[f"{etiket}_{ad}_ppl"] = round(ppl, 4)
        sonuc_kaydet(**sonuc)


    def sorulari_oku():
        yol = EVAL_GIRDI / "eval_v1.0.jsonl"
        if yol.exists():
            sorular = read_jsonl(yol)
        elif DENEME:   # küçük deneme Adım 1'den önce de yapılabilir: soru yerine instruction testi
            sorular = [{"id": r["id"], "task_type": r["task_type"], "question": r["messages"][0]["content"]}
                       for r in read_jsonl(VERI / "instruction_test.jsonl")]
        else:
            raise FileNotFoundError("eval/eval_v1.0.jsonl yok: Adım 1 bitmeden bu adıma geçmeyin.")
        if DENEME:     # küçük denemede her görev türünden bir soru
            secilen, turler = [], set()
            for s in sorular:
                if s["task_type"] not in turler:
                    turler.add(s["task_type"])
                    secilen.append(s)
            sorular = secilen
        return sorular[:N_SORU]


    @torch.no_grad()
    def cevap_uret(model, tok, soru):
        """Rehber Adım 2 kuralları: chat template + sabit sistem mesajı, düşünme modu kapalı, rastgelelik yok,
        en fazla 512 token, <|im_end|> üretilince dur."""
        mesajlar = [{"role": "system", "content": SISTEM_MESAJI}, {"role": "user", "content": soru}]
        girdi = tok.apply_chat_template(mesajlar, add_generation_prompt=True, enable_thinking=False,
                                        return_tensors="pt", return_dict=True).to(CIHAZ)
        im_end = tok.convert_tokens_to_ids("<|im_end|>")
        ayar = GenerationConfig(do_sample=False, max_new_tokens=MAX_YENI, eos_token_id=im_end,
                                pad_token_id=tok.pad_token_id if tok.pad_token_id is not None else im_end)
        cikti = model.generate(**girdi, generation_config=ayar)
        yeni = cikti[0, girdi["input_ids"].shape[1]:]
        return tok.decode(yeni, skip_special_tokens=True).strip(), len(yeni), bool((yeni == im_end).any())


    def cevaplari_uret(model, tok, sistem):
        """Her soruya cevap üretir, her cevabı üretildiği anda dosyaya yazar. Oturum kapanırsa yeniden
        çalıştırıldığında cevaplanmış soruları atlar (Rehber Adım 2)."""
        yol = EVAL / f"cevaplar_{sistem}.jsonl"
        bitti = {r["id"] for r in read_jsonl(yol)} if yol.exists() else set()
        sorular = sorulari_oku()
        for i, s in enumerate(sorular, 1):
            if s["id"] in bitti:
                continue
            t0 = time.time()
            cevap, n, durdu = cevap_uret(model, tok, s["question"])
            append_jsonl(yol, {"id": s["id"], "sistem": sistem, "cevap": cevap, "uretilen_token": n,
                               "im_end_ile_bitti": durdu, "sure_sn": round(time.time() - t0, 1)})
            print(f"[{i}/{len(sorular)}] {s['id']} {n} token, {'durdu' if durdu else 'SINIRA ULAŞTI'}, "
                  f"{time.time() - t0:.0f} sn")
        cevaplar = read_jsonl(yol)
        print(f"{yol.name}: {len(cevaplar)} cevap; 512 token sınırına ulaşan: "
              f"{sum(not c['im_end_ile_bitti'] for c in cevaplar)}")


    def turkishmmlu(model_yeri, etiket, revision=None):
        """Rehber Adım 2: lm-evaluation-harness ile TurkishMMLU, 5 örnek (num_fewshot), batch 4. Dokuz dersin
        doğruluk (acc) ortalaması yüzde olarak sonuclar.json'a yazılır; dersler eval/turkishmmlu_<etiket>.json'da."""
        import lm_eval
        args = f"pretrained={model_yeri},dtype={'float16' if CIHAZ == 'cuda' else 'float32'}"
        if revision:
            args += f",revision={revision}"
        t0 = time.time()
        sonuc = lm_eval.simple_evaluate(model="hf", model_args=args, tasks=["turkishmmlu"], num_fewshot=5,
                                        batch_size=4, device=CIHAZ, limit=MMLU_LIMIT, random_seed=SEED,
                                        numpy_random_seed=SEED, torch_random_seed=SEED, fewshot_random_seed=SEED)
        dersler = {k: v["acc,none"] for k, v in sonuc["results"].items() if k.startswith("turkishmmlu_")}
        assert len(dersler) == 9, f"9 ders bekleniyordu: {sorted(dersler)}"
        ortalama = 100 * sum(dersler.values()) / len(dersler)
        (EVAL / f"turkishmmlu_{etiket}.json").write_text(json.dumps(
            {"ortalama_yuzde": ortalama, "dersler_acc": dersler, "num_fewshot": 5, "limit": MMLU_LIMIT,
             "model": str(model_yeri), "sure_sn": round(time.time() - t0)}, ensure_ascii=False, indent=2),
            encoding="utf-8")
        for ders, acc in sorted(dersler.items()):
            print(f"  {ders:45} {100 * acc:5.1f}")
        print(f"{etiket} TurkishMMLU ortalaması: %{ortalama:.2f} ({time.time() - t0:.0f} sn)")
        sonuc_kaydet(**{f"{etiket}_turkishmmlu": round(ortalama, 2)})


    def loss_egrisi(log_history, baslik, dosya):
        """Eğitim (mavi) ve doğrulama (turuncu) loss'u; Rehber §9'daki şekillerle karşılaştırmak için."""
        import matplotlib.pyplot as plt
        egitim = [(h["step"], h["loss"]) for h in log_history if "loss" in h]
        dogrulama = [(h["step"], h["eval_loss"]) for h in log_history if "eval_loss" in h]
        plt.figure(figsize=(8, 4.5))
        if egitim:
            plt.plot(*zip(*egitim), color="tab:blue", label="eğitim (train)")
        if dogrulama:
            plt.plot(*zip(*dogrulama), color="tab:orange", marker="o", label="doğrulama (validation)")
        plt.xlabel("adım (step)")
        plt.ylabel("loss")
        plt.title(baslik)
        plt.grid(alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(dosya, dpi=150)
        plt.show()
        print("Kaydedildi:", dosya)


    def checkpoint_kontrol(klasor, devam):
        """Eğitimden önce: DEVAM ayarı klasördeki checkpoint'lerle uyuşuyor mu? Yanlışlıkla eski bir eğitimin
        üstüne yeni eğitim başlatmayı ya da checkpoint yokken devam etmeye çalışmayı önler."""
        eski = sorted(Path(klasor).glob("checkpoint-*")) if Path(klasor).exists() else []
        if devam and not eski:
            raise RuntimeError(f"DEVAM = True ama {klasor} içinde checkpoint yok. Baştan eğitmek için DEVAM = False yapın.")
        if not devam and eski:
            raise RuntimeError(f"{klasor} içinde önceki bir eğitimin checkpoint'leri var: {[p.name for p in eski]}. "
                               "Oturum yarıda kapandıysa DEVAM = True yapın; baştan eğitmek istiyorsanız bu "
                               "klasörü Drive'dan silin.")
        print("Checkpoint'ten devam:" if devam else "Baştan eğitim; klasör boş:", klasor)
''')


def header(title: str, body: str) -> dict:
    return md(f"""
        # {title}

        {textwrap.dedent(body).strip()}

        **Nasıl çalıştırılır:** Çalışma zamanı → Çalışma zamanı türünü değiştir → **T4 GPU**. Başlamadan önce
        Çalışma zamanı → **Oturumu yeniden başlat** (önceki adımdan bellekte kalan model yeni modelin GPU'ya
        sığmasını engeller). Sonra hücreleri yukarıdan aşağıya çalıştırın. Ayarlar hücresindeki `DENEME = True`
        küçük denemedir (Qwen3-0.6B, verinin küçük bir parçası; çıktılar `bitirme/deneme/` altına gider). Asıl iş
        için `DENEME = False` yapın.
    """)


def setup_cells() -> list[dict]:
    return [md("""
        ## Kurulum, ayarlar ve yardımcı fonksiyonlar (her oturumda)
        Kurulumdan sonra Colab "oturumu yeniden başlatın" uyarısı verirse yeniden başlatın ve kurulum hücresini
        atlayıp Ayarlar hücresinden devam edin (kurulan paketler oturum boyunca kalır). Drive bağlanırken izin
        penceresi açılır; grubun (sizin) Google hesabını seçin.
    """), KURULUM, AYARLAR, YARDIMCI]


def notebook(cells: list[dict]) -> dict:
    return {"nbformat": 4, "nbformat_minor": 0, "cells": cells,
            "metadata": {"accelerator": "GPU", "colab": {"gpuType": "T4", "provenance": []},
                         "kernelspec": {"name": "python3", "display_name": "Python 3"},
                         "language_info": {"name": "python"}}}


ADIM2 = [
    header("Adım 2 — Hazır modelleri ölçün (S0 ve S1)", """
        Amaç (Rehber Adım 2): Eğitime başlamadan önce S0'ın ve S1'in ne durumda olduğunu kaydetmek. Bu sayılar
        "ne kadar iyileştik?" sorusunun referans noktası olacak.

        Girdiler (Drive): `data/final/test.jsonl`, `eval/genel_test.jsonl`, `eval/eval_v1.0.jsonl`.
        Asıl işte Adım 1 bitmiş olmalı: `eval_v1.0.jsonl` yoksa soru hücresi durur.
    """),
    *setup_cells(),
    md("""
        ## 2.1 S0'ın perplexity'si
        Alan: corpus'un test kümesindeki (`test.jsonl`) ilk 300 doküman. Genel: Türkçe Vikipedi'den 300 makale
        (hiçbir eğitimde kullanılmıyor). Aynı fonksiyon Adım 5'te S2 için de kullanılıyor.
    """),
    code('''
        model, tok = model_yukle(*S0)
        ppl_olc(model, tok, "S0")
        del model
        bellegi_bosalt()
    '''),
    md("""
        ## 2.2 S0'ın TurkishMMLU puanı
        lm-evaluation-harness, `turkishmmlu` (Türk lise müfredatından dokuz ders), 5 örnek, batch 4. TurkishMMLU
        alanınızdaki başarıyı değil, genel Türkçe yetenekteki kaybı ölçer. Bellek hatası olursa batch'i 2'ye
        indirin (Rehber §15).
    """),
    code('''
        turkishmmlu(S0[0], "S0", revision=S0[1])
        bellegi_bosalt()
    '''),
    md("""
        ## 2.3 S1'in TurkishMMLU puanı
        Rehberin adımlarında istenmiyor, ama Adım 9'daki örnek sonuç tablosunda S1'in TurkishMMLU puanı da var.
        Tabloyu doldurmak için aynı ayarlarla ölçüyoruz.
    """),
    code('''
        turkishmmlu(S1[0], "S1", revision=S1[1])
        bellegi_bosalt()
    '''),
    md("""
        ## 2.4 S1'e değerlendirme sorularını sorun
        Rehber Adım 2'deki kurallar: chat template, sabit sistem mesajı, düşünme modu kapalı (`enable_thinking=False`),
        rastgelelik yok (`do_sample=False`), en fazla 512 token, `<|im_end|>`'de durma. Her cevap üretildiği anda
        `eval/cevaplar_S1.jsonl`'e yazılır; oturum kapanırsa hücreyi yeniden çalıştırın, cevaplanmış sorular atlanır.
    """),
    code('''
        model, tok = model_yukle(*S1)
        cevaplari_uret(model, tok, "S1")
    '''),
    md("""
        **Ne görmelisiniz?** S1'in cevapları akıcı ama genel olabilir; alana özgü ayrıntılarda hata yapması doğaldır.
        Aşağıdaki hücre birkaç cevabı gösteriyor; okuyun. Cevaplar yarıda kesiliyorsa ya da model kendi kendine yeni
        sorular yazmaya başlıyorsa durdurma ayarında bir sorun vardır.
    """),
    code('''
        sorular = {s["id"]: s for s in sorulari_oku()}
        for c in read_jsonl(EVAL / "cevaplar_S1.jsonl")[:3]:
            print("SORU:", sorular[c["id"]]["question"][:500])
            print("CEVAP:", c["cevap"][:1500])
            print("-" * 100)
    '''),
    md("""
        **Bu adım bitti mi?**
        - `sonuclar.json` dosyasında S0 için üç sayı var: `S0_alan_ppl`, `S0_genel_ppl`, `S0_turkishmmlu`.
        - `cevaplar_S1.jsonl` dosyasında değerlendirme setindeki her soru için bir cevap var.
    """),
]

ADIM4 = [
    header("Adım 4 — CPT eğitimi", """
        Amaç (Rehber Adım 4): S0'a alanın metinlerini okutmak. Sonunda bir LoRA adapter'ı elde edilir
        (`models/cpt_adapter`).

        Girdiler (Drive): `data/final/cpt_train.jsonl` (alan + %10 genel Türkçe), `data/final/cpt_validation.jsonl`.
    """),
    *setup_cells(),
    md("## 4.1 Veri ve model"),
    code('''
        from datasets import load_dataset
        from peft import LoraConfig
        from trl import SFTConfig, SFTTrainer

        cpt_train = load_dataset("json", data_files=str(VERI / "cpt_train.jsonl"), split="train")
        cpt_val = load_dataset("json", data_files=str(VERI / "cpt_validation.jsonl"), split="train")
        if N_CPT:
            cpt_train = cpt_train.select(range(N_CPT))
            cpt_val = cpt_val.select(range(N_CPT_VAL))
        print(cpt_train, cpt_val)

        tok = AutoTokenizer.from_pretrained(S0[0], revision=S0[1])
        model = AutoModelForCausalLM.from_pretrained(S0[0], revision=S0[1], dtype=DTYPE)
    '''),
    md("""
        ## 4.2 Eğitim ayarları (Rehber Adım 4 tablosu)
        Rehberin tablosundaki değerlerin hepsi aynen kullanılıyor; doğrulama ve kayıt her 200 adımda bir
        (`CPT_ADIM`). Tabloda olmayan dört ayar ekledim: `eval_strategy="steps"` (olmadan doğrulama hiç yapılmaz),
        `logging_steps` (varsayılanı 500; eğitim bundan kısa sürdüğü için eğitim loss'u neredeyse hiç
        yazılmazdı), `per_device_eval_batch_size=4` (eğitimle aynı; varsayılan 8, T4'ün belleğini zorlar) ve
        `eval_on_start=True` (eğitim başlamadan bir doğrulama ölçümü: loss eğrisindeki doğrulama çizgisi S0'ın
        değerinden başlar). Eğitimin son adımında doğrulama ve kayıt kütüphane tarafından kendiliğinden yapılır.
    """),
    code('''
        lora = LoraConfig(r=32, lora_alpha=32, target_modules="all-linear", task_type="CAUSAL_LM")
        ayar = SFTConfig(
            output_dir=str(MODELLER / "cpt_checkpoints"),
            dataset_text_field="text",
            max_length=MAX_LEN,
            packing=True, packing_strategy="wrapped",      # bloğa sığmayan kısım atılmasın
            per_device_train_batch_size=4, per_device_eval_batch_size=4,
            gradient_accumulation_steps=4,
            num_train_epochs=1,
            learning_rate=1e-4, lr_scheduler_type="cosine", warmup_steps=0.03,
            gradient_checkpointing=True,
            fp16=FP16, bf16=False,
            eval_strategy="steps", eval_steps=CPT_ADIM, save_steps=CPT_ADIM, save_total_limit=2,
            eval_on_start=True, logging_steps=CPT_LOG,
            report_to="tensorboard",
            seed=SEED,
        )
        trainer = SFTTrainer(model=model, args=ayar, train_dataset=cpt_train, eval_dataset=cpt_val,
                             processing_class=tok, peft_config=lora)
        trainer.model.print_trainable_parameters()   # birkaç on milyon olmalı; sıfırsa LoRA bağlanmamıştır
        print("LoRA parametrelerinin hassasiyeti:", {p.dtype for p in trainer.model.parameters() if p.requires_grad})
        # float32 olmalı: model 16 bit olsa da PEFT LoRA parçalarını 32 bit kurar, fp16 eğitim böyle kararlı çalışır
        n_blok = len(trainer.train_dataset)
        adim = math.ceil(n_blok / (ayar.per_device_train_batch_size * ayar.gradient_accumulation_steps))
        print(f"{n_blok} blok x {MAX_LEN} token = ~{n_blok * MAX_LEN:,} token; yaklaşık {adim} adım")
    '''),
    md("""
        ## 4.3 Loss eğrisi (TensorBoard) ve eğitim
        TensorBoard'u açın, sonra eğitimi başlatın. Birkaç dakika sonra ilerleme çubuğundaki tahmini kalan süreyi
        not edin (10 saati geçerse durdurun; Rehber Adım 4).

        **Oturum yarıda kapanırsa:** Ayarlar hücrelerini ve 4.1–4.2'yi yeniden çalıştırın, aşağıda `DEVAM = True`
        yapıp eğitimi başlatın: eğitim Drive'daki son checkpoint'ten devam eder. Küçük denemede bunu bir kez,
        oturumu bilerek kapatarak deneyin (Rehber §4).
    """),
    code('''
        %load_ext tensorboard
        %tensorboard --logdir "{MODELLER}/cpt_checkpoints"
    '''),
    code('''
        DEVAM = False   # oturum kapandıysa True
        checkpoint_kontrol(ayar.output_dir, DEVAM)
        t0 = time.time()
        trainer.train(resume_from_checkpoint=True if DEVAM else None)
        sure = time.time() - t0
    '''),
    md("## 4.4 Kaydet: adapter, loss eğrisi, özet"),
    code('''
        trainer.save_model(str(MODELLER / "cpt_adapter"))
        (MODELLER / "cpt_log_history.json").write_text(json.dumps(trainer.state.log_history, indent=1), encoding="utf-8")
        loss_egrisi(trainer.state.log_history, "CPT loss eğrisi", EVAL / "loss_egrisi_cpt.png")
        egitim_loss = [h["loss"] for h in trainer.state.log_history if "loss" in h]
        dogrulama_loss = [h["eval_loss"] for h in trainer.state.log_history if "eval_loss" in h]
        ozet = {"sure_dk": round(sure / 60, 1), "adim": trainer.state.global_step, "blok": n_blok,
                "token": n_blok * MAX_LEN, "ilk_egitim_loss": egitim_loss[0] if egitim_loss else None,
                "son_egitim_loss": egitim_loss[-1] if egitim_loss else None,
                "ilk_dogrulama_loss": dogrulama_loss[0] if dogrulama_loss else None,
                "son_dogrulama_loss": dogrulama_loss[-1] if dogrulama_loss else None}
        (EVAL / "cpt_ozet.json").write_text(json.dumps(ozet, indent=1), encoding="utf-8")
        print(ozet)
    '''),
    md("""
        **Ne görmelisiniz?** Eğri Rehber §9'daki Şekil 2'ye (sağlıklı eğitim) benzemeli: iki çizgi de önce hızla
        sonra yavaşça düşer, doğrulama çizgisi eğitimin biraz üstünde kalır. Loss `nan` olursa ya da birden
        yükselirse Şekil 5'e, hiç düşmezse Şekil 4'e bakın.

        **Bu adım bitti mi?** Adapter `models/cpt_adapter`'da; loss eğrisi `eval/loss_egrisi_cpt.png`'de; süre,
        token sayısı ve son loss değerlerini (`eval/cpt_ozet.json`) experiments.md'ye yazdım.
    """),
]

ADIM5 = [
    header("Adım 5 — Domain Base'i oluşturun ve ölçün (S2)", """
        Amaç (Rehber Adım 5): CPT adapter'ını S0 ile birleştirip (merge) S2'yi elde etmek ve CPT'nin işe yarayıp
        yaramadığını ölçmek.
    """),
    *setup_cells(),
    md("## 5.1 Merge: S0 + cpt_adapter → models/domain_base_v1.0"),
    code('''
        from peft import PeftModel

        tok = AutoTokenizer.from_pretrained(S0[0], revision=S0[1])
        taban = AutoModelForCausalLM.from_pretrained(S0[0], revision=S0[1], dtype=DTYPE)
        model = PeftModel.from_pretrained(taban, str(MODELLER / "cpt_adapter")).merge_and_unload()
        model.save_pretrained(str(DOMAIN_BASE))
        tok.save_pretrained(str(DOMAIN_BASE))
        print("Kaydedildi:", DOMAIN_BASE, sorted(p.name for p in DOMAIN_BASE.iterdir()))
        del model, taban
        bellegi_bosalt()
    '''),
    md("## 5.2 S2'nin perplexity'si (Adım 2'deki fonksiyon, aynı metinler)"),
    code('''
        model, tok = model_yukle(str(DOMAIN_BASE))
        ppl_olc(model, tok, "S2")
    '''),
    md("""
        ## 5.3 Cümle tamamlama: S0 ve S2
        Aynı cümle başlangıçlarını iki modele verip devam ettirin. Sunumda işe yarar, ama kanıt değildir; kanıt
        perplexity sayılarıdır (Rehber Adım 5).
    """),
    code('''
        BASLANGICLAR = [
            "İkili arama ağacından bir düğüm silinirken, düğümün iki çocuğu varsa",
            "Dijkstra algoritması negatif ağırlıklı kenarları olan graflarda",
            "In a hash table that uses linear probing, when a collision occurs",
            "The worst-case running time of quicksort is",
        ]

        @torch.no_grad()
        def tamamla(model, tok, metin, n=60):
            girdi = tok(metin, return_tensors="pt").to(CIHAZ)
            cikti = model.generate(**girdi, generation_config=GenerationConfig(do_sample=False, max_new_tokens=n,
                                   pad_token_id=tok.eos_token_id))
            return tok.decode(cikti[0, girdi["input_ids"].shape[1]:], skip_special_tokens=True)

        s2 = {b: tamamla(model, tok, b) for b in BASLANGICLAR}
        del model
        bellegi_bosalt()
        model, tok = model_yukle(*S0)
        s0 = {b: tamamla(model, tok, b) for b in BASLANGICLAR}
        del model
        bellegi_bosalt()
        kayit = []
        for b in BASLANGICLAR:
            print("GİRDİ:", b, "\\nS0:", s0[b], "\\nS2:", s2[b], "\\n" + "-" * 100)
            kayit.append({"girdi": b, "S0": s0[b], "S2": s2[b]})
        (EVAL / "cumle_tamamlama.json").write_text(json.dumps(kayit, ensure_ascii=False, indent=1), encoding="utf-8")
    '''),
    md("## 5.4 S2'nin TurkishMMLU puanı (Adım 2'deki ayarlar)"),
    code('''
        turkishmmlu(str(DOMAIN_BASE), "S2")
    '''),
    md("""
        **Ne görmelisiniz?** Alan perplexity'si S2'de S0'a göre belirgin biçimde düşmeli. Genel perplexity biraz
        artabilir; artışın az olması unutmanın küçük kaldığını gösterir. TurkishMMLU birkaç puan düşebilir; bu
        beklenen ve raporlanması gereken bir bedel. On puandan büyük düşüş eğitimde bir sorun olduğunu gösterir.
        Alan perplexity'si düşmediyse önce loss eğrisine bakın; eğri sağlıklıysa ölçülen modelin gerçekten
        birleştirilmiş S2 olduğundan emin olun.

        **Bu adım bitti mi?** `models/domain_base_v1.0` hazır; `sonuclar.json`'da `S2_alan_ppl`, `S2_genel_ppl`,
        `S2_turkishmmlu` var.
    """),
]

ADIM6 = [
    header("Adım 6 — SFT eğitimi", """
        Amaç (Rehber Adım 6): Domain Base v1.0'a (S2) sorulara cevap vermeyi öğretmek. Sonunda `models/sft_adapter`.

        Girdiler (Drive): `data/final/instruction_train.jsonl`, `data/final/instruction_validation.jsonl`,
        `models/domain_base_v1.0`.
    """),
    *setup_cells(),
    md("""
        ## 6.1 Tokenizer ve sohbet şablonu
        Bu sürümlerde TRL, `assistant_only_loss` için Qwen3'ün şablonunu birebir metin karşılaştırmasıyla tanıyor.
        Base modelin şablonu instruct modelinkinden yalnızca araç çağrısı (tool) satırlarında farklı olduğu için
        tanınmıyor ve eğitim "chat template is not training-compatible" hatasıyla başlamıyor. Bu yüzden
        tokenizer'ın şablonunu S1'inkiyle (Qwen3-1.7B) değiştiriyoruz. Bizim mesajlarımız için iki şablon aynı
        metni üretiyor; aşağıdaki `assert` bunu kontrol ediyor. Böylece S1 ve S3 de aynı şablonu kullanmış olur.
    """),
    code('''
        tok = AutoTokenizer.from_pretrained(str(DOMAIN_BASE))
        ornek = [{"role": "system", "content": SISTEM_MESAJI}, {"role": "user", "content": "Yığıt nedir?"},
                 {"role": "assistant", "content": "LIFO ilkesiyle çalışan bir veri yapısıdır."}]
        once = tok.apply_chat_template(ornek, tokenize=False, enable_thinking=False)
        tok.chat_template = AutoTokenizer.from_pretrained(S1[0], revision=S1[1]).chat_template
        assert tok.apply_chat_template(ornek, tokenize=False, enable_thinking=False) == once, "şablon metni değişti"
        print("Şablon değiştirildi; örnek metin aynı.")
    '''),
    md("""
        ## 6.2 Veri: sistem + kullanıcı + asistan mesajları
        Her örnek `messages` alanında sırasıyla üç mesaj içeriyor: sabit sistem mesajı (Adım 2'deki), kullanıcının
        sorusu ve asistanın cevabı. Chat template'le birlikte 1.024 token'ı aşan örnekler eğitimden çıkarılıyor:
        kesilseler cevabın sonu ve `<|im_end|>` kesilir, model durmayı öğrenemez. Çıkarılanlar
        `models/sft_cikarilan_ornekler.json`'a yazılıyor.
    """),
    code('''
        from datasets import load_dataset

        def mesajlar(ornek):
            return {"messages": [{"role": "system", "content": SISTEM_MESAJI}] + ornek["messages"]}

        def uzunluk(ornek):
            return {"n_token": len(tok.apply_chat_template(ornek["messages"], tokenize=True, return_dict=True,
                                                           enable_thinking=False)["input_ids"])}

        cikarilan = {}
        veri = {}
        for ad in ("train", "validation"):
            ds = load_dataset("json", data_files=str(VERI / f"instruction_{ad}.jsonl"), split="train")
            ds = ds.map(mesajlar).map(uzunluk)
            uzun = ds.filter(lambda o: o["n_token"] > MAX_LEN)
            cikarilan[ad] = [{"id": o["id"], "task_type": o["task_type"], "n_token": o["n_token"]} for o in uzun]
            ds = ds.filter(lambda o: o["n_token"] <= MAX_LEN)
            print(f"{ad}: {len(ds) + len(uzun)} örnek, {MAX_LEN} token'ı aşan {len(uzun)} çıkarıldı -> {len(ds)}")
            veri[ad] = ds
        (MODELLER / "sft_cikarilan_ornekler.json").write_text(json.dumps(cikarilan, ensure_ascii=False, indent=1),
                                                              encoding="utf-8")
        if N_SFT:
            veri["train"] = veri["train"].shuffle(seed=SEED).select(range(N_SFT))
            veri["validation"] = veri["validation"].shuffle(seed=SEED).select(range(N_SFT_VAL))
        sft_train = veri["train"].remove_columns(["id", "task_type", "with_context", "n_token"])
        sft_val = veri["validation"].remove_columns(["id", "task_type", "with_context", "n_token"])
        print(sft_train, sft_val)
    '''),
    md("""
        ## 6.3 Eğitim ayarları (Rehber Adım 6 tablosu; diğerleri Adım 4 ile aynı)
        `assistant_only_loss=True`: loss yalnızca cevaptaki token'lardan hesaplanır. `eos_token="<|im_end|>"`:
        model cevabını bitirince durmayı öğrenir. `load_best_model_at_end=True`: eğitim sonunda doğrulama loss'unun
        en düşük olduğu checkpoint seçilir.

        Rehber tablosuna eklediğim tek ayar `trainable_token_indices`: sohbet şablonunun dört özel işaretinin
        (`<|im_start|>`, `<|im_end|>`, `<think>`, `</think>`) embedding satırları da eğitilir (birkaç bin parametre).
        Base modelde bu satırlar neredeyse hiç eğitilmemiş; yalnızca LoRA ile model `<|im_end|>` üretmeyi öğrenemedi
        ve küçük denemede hiçbir cevap durmadı (ölçümler experiments.md'de).

        Bu ayarla TRL 1.17.1'in kendi loss hesabı uyumsuz: TRL loss'u hızlandırmak için çıkış katmanının ağırlığını
        doğrudan okuyor, böylece özel işaretlere yapılan değişikliği görmüyor ve hata veriyor. Bu yüzden `SFTEgitici`
        sınıfında loss'u modelin kendi standart hesabıyla aldırıyorum (yalnızca LoRA'yla iki yolun aynı loss'u verdiğini
        kontrol ettim). `prediction_loss_only=True`: doğrulamada yalnızca loss hesaplanır, bütün çıktılar bellekte
        biriktirilmez.

        Özel işaretlerin satırları LoRA'nın öğrenme hızıyla (1e-4) çok yavaş değişiyor: küçük denemede 38 adımdan sonra
        yine hiçbir cevap durmadı. Bu dört satıra 10 kat öğrenme hızı veriyorum (`OZEL_LR_KAT`); LoRA'nın öğrenme hızı
        Rehber'deki gibi 1e-4. Eğitim başlarken iki öğrenme hızı da yazdırılır.
    """),
    code('''
        from peft import LoraConfig
        from transformers import Trainer
        from trl import SFTConfig, SFTTrainer

        class SFTEgitici(SFTTrainer):
            # TRL'in hızlı loss'u lm_head.weight'i doğrudan okuyor ve özel işaretlerin eğitilen satırlarını atlıyor.
            # Loss'u modelin kendi hesabıyla alıyorum: etiketi -100 olmayan (cevap) token'ların ortalaması.
            def compute_loss(self, model, inputs, return_outputs=False, num_items_in_batch=None):
                inputs["use_cache"] = False
                return Trainer.compute_loss(self, model, inputs, return_outputs=return_outputs,
                                            num_items_in_batch=num_items_in_batch)

            # Özel işaretlerin satırlarını ayrı bir parametre grubuna alıp OZEL_LR_KAT kat öğrenme hızı veriyorum.
            # Kosinüs eğrisi her grubun kendi başlangıç hızına uygulanır.
            def create_optimizer(self, model=None):
                opt = super().create_optimizer(model)
                if not any(g.get("ozel_isaretler") for g in opt.param_groups):
                    ozel = {id(p) for n, p in self.model.named_parameters() if p.requires_grad and "trainable_tokens" in n}
                    ayrilan = [p for g in opt.param_groups for p in g["params"] if id(p) in ozel]
                    for g in opt.param_groups:
                        g["params"] = [p for p in g["params"] if id(p) not in ozel]
                    assert len(ayrilan) == len(ozel) > 0, (len(ayrilan), len(ozel))
                    opt.add_param_group({"params": ayrilan, "lr": self.args.learning_rate * OZEL_LR_KAT,
                                         "weight_decay": 0.0, "ozel_isaretler": True})
                    print("Öğrenme hızları: LoRA", self.args.learning_rate, "| özel işaretler",
                          self.args.learning_rate * OZEL_LR_KAT, "| parametre:", sum(p.numel() for p in ayrilan))
                return opt

        OZEL_LR_KAT = 10
        model = AutoModelForCausalLM.from_pretrained(str(DOMAIN_BASE), dtype=DTYPE)
        OZEL = tok.convert_tokens_to_ids(["<|im_start|>", "<|im_end|>", "<think>", "</think>"])
        assert tok.unk_token_id not in OZEL and len(set(OZEL)) == 4, OZEL
        lora = LoraConfig(r=16, lora_alpha=32, target_modules="all-linear", task_type="CAUSAL_LM",
                          trainable_token_indices=OZEL)
        ayar = SFTConfig(
            output_dir=str(MODELLER / "sft_checkpoints"),
            assistant_only_loss=True,
            eos_token="<|im_end|>",
            packing=False,
            max_length=MAX_LEN,
            per_device_train_batch_size=4, per_device_eval_batch_size=4,
            gradient_accumulation_steps=4,
            num_train_epochs=2,
            learning_rate=1e-4, lr_scheduler_type="cosine", warmup_steps=0.03,
            gradient_checkpointing=True,
            fp16=FP16, bf16=False,
            eval_strategy="steps", eval_steps=SFT_ADIM, save_steps=SFT_ADIM, save_total_limit=3,
            load_best_model_at_end=True,
            prediction_loss_only=True,
            logging_steps=SFT_LOG,
            report_to="tensorboard",
            seed=SEED,
        )
        trainer = SFTEgitici(model=model, args=ayar, train_dataset=sft_train, eval_dataset=sft_val,
                             processing_class=tok, peft_config=lora)
        trainer.model.print_trainable_parameters()
        print("LoRA parametrelerinin hassasiyeti:", {p.dtype for p in trainer.model.parameters() if p.requires_grad})
    '''),
    md("""
        ## 6.4 Gözle kontrol (Rehber Adım 6)
        Bir eğitim örneği: sistem mesajı, kullanıcının sorusu, asistan işareti, cevap ve cevabın sonunda `<|im_end|>`.
        Cevabın başındaki boş `<think></think>` normaldir (düşünme modu kapalı). İkinci çıktı loss'a giren kısımdır:
        yalnızca cevap (ve `<|im_end|>`) olmalı, soru olmamalı.
    """),
    code('''
        # TRL, assistant_only_loss'ta loss'a girmeyecek token'ların etiketini (labels) -100 yapar.
        ilk = trainer.train_dataset[0]
        print("MODELE GİDEN METİN:\\n" + tok.decode(ilk["input_ids"]))
        print("=" * 100)
        print("LOSS'A GİREN KISIM:\\n" + tok.decode([t for t, e in zip(ilk["input_ids"], ilk["labels"]) if e != -100]))
    '''),
    md("## 6.5 Eğitim (oturum kapanırsa `DEVAM = True`)"),
    code('''
        %load_ext tensorboard
        %tensorboard --logdir "{MODELLER}/sft_checkpoints"
    '''),
    code('''
        DEVAM = False   # oturum kapandıysa True
        checkpoint_kontrol(ayar.output_dir, DEVAM)
        t0 = time.time()
        trainer.train(resume_from_checkpoint=True if DEVAM else None)
        sure = time.time() - t0
    '''),
    md("## 6.6 Kaydet: adapter (en iyi checkpoint), loss eğrisi, özet"),
    code('''
        trainer.save_model(str(MODELLER / "sft_adapter"))
        (MODELLER / "sft_log_history.json").write_text(json.dumps(trainer.state.log_history, indent=1), encoding="utf-8")
        loss_egrisi(trainer.state.log_history, "SFT loss eğrisi", EVAL / "loss_egrisi_sft.png")
        ozet = {"sure_dk": round(sure / 60, 1), "adim": trainer.state.global_step,
                "egitim_ornegi": len(sft_train), "dogrulama_ornegi": len(sft_val),
                "secilen_checkpoint": trainer.state.best_model_checkpoint,
                "en_iyi_dogrulama_loss": trainer.state.best_metric}
        (EVAL / "sft_ozet.json").write_text(json.dumps(ozet, indent=1), encoding="utf-8")
        print(ozet)
    '''),
    md("""
        **Ne görmelisiniz?** SFT, CPT'den çok daha kısa sürer. Eğri büyük ihtimalle Şekil 2'ye benzer; ikinci
        epoch'ta doğrulama loss'u yükselmeye başlayabilir (Şekil 3). `load_best_model_at_end` açık olduğu için
        kaydedilen adapter en iyi checkpoint'tir; hangi adımın seçildiğini (`secilen_checkpoint`) not edin.

        **Bu adım bitti mi?** `models/sft_adapter` hazır; loss eğrisi `eval/loss_egrisi_sft.png`'de;
        `eval/sft_ozet.json`'u experiments.md'ye yazdım.
    """),
]

ADIM7 = [
    header("Adım 7 — Domain Assistant'ı oluşturun ve cevap ürettirin (S3)", """
        Amaç (Rehber Adım 7): SFT adapter'ını Domain Base ile birleştirip S3'ü elde etmek ve değerlendirme
        sorularını S3'e sormak.
    """),
    *setup_cells(),
    md("""
        ## 7.1 Merge: domain_base_v1.0 + sft_adapter → models/domain_assistant_v1.0
        Kaydetmeden önce modelin varsayılan bitiş işareti `<|im_end|>` yapılıyor (`generation_config.eos_token_id`);
        böylece model başka araçlarla kullanıldığında da doğru yerde durur. Tokenizer, SFT'deki şablonla (S1'inki)
        kaydediliyor.
    """),
    code('''
        from peft import PeftModel

        # 7.3 cevaplanmış soruları atladığı için önceki bir S3'ün cevap dosyası burada kalırsa yeni S3 hiç cevap
        # üretmez. Merge yalnızca yeni bir SFT'den sonra, bir kez çalıştırılır.
        if (EVAL / "cevaplar_S3.jsonl").exists():
            raise RuntimeError(f"{EVAL / 'cevaplar_S3.jsonl'} zaten var. Oturum 7.3 sırasında kapandıysa 7.1'i atlayıp "
                               "7.2'den devam edin. Yeni bir SFT'den sonraysa bu dosya önceki S3'ündür: Drive'da "
                               "başka bir klasöre taşıyın.")
        tok = AutoTokenizer.from_pretrained(str(DOMAIN_BASE))
        tok.chat_template = AutoTokenizer.from_pretrained(S1[0], revision=S1[1]).chat_template
        taban = AutoModelForCausalLM.from_pretrained(str(DOMAIN_BASE), dtype=DTYPE)
        model = PeftModel.from_pretrained(taban, str(MODELLER / "sft_adapter")).merge_and_unload()
        model.generation_config.eos_token_id = tok.convert_tokens_to_ids("<|im_end|>")
        model.save_pretrained(str(DOMAIN_ASSISTANT))
        tok.save_pretrained(str(DOMAIN_ASSISTANT))
        print("Kaydedildi:", DOMAIN_ASSISTANT, "| eos_token_id:", model.generation_config.eos_token_id)
        del model, taban
        bellegi_bosalt()
    '''),
    md("""
        ## 7.2 Duman testi
        Büyük işe başlamadan önce 3 soruyu S3'e sorup cevapları okuyun. Cevaplar düzgünse devam edin; durmuyorsa,
        kullanıcı yerine de konuşuyorsa ya da soru yerine yeni sorular yazıyorsa Rehber §15'teki tabloya bakın.
    """),
    code('''
        model, tok = model_yukle(str(DOMAIN_ASSISTANT))
        for s in sorulari_oku()[:3]:
            cevap, n, durdu = cevap_uret(model, tok, s["question"])
            print("SORU:", s["question"][:400])
            print(f"CEVAP ({n} token, {'durdu' if durdu else 'SINIRA ULAŞTI'}):", cevap[:1500])
            print("-" * 100)
    '''),
    md("""
        ## 7.3 Bütün değerlendirme soruları
        Adım 2'de S1 için kullanılan ayarların tamamı aynen: aynı sistem mesajı, düşünme modu kapalı, rastgelelik yok,
        en fazla 512 token, `<|im_end|>`'de durma (aynı `cevap_uret` fonksiyonu). Oturum kapanırsa yeniden
        çalıştırın; cevaplanmış sorular atlanır.
    """),
    code('''
        cevaplari_uret(model, tok, "S3")
        del model
        bellegi_bosalt()
    '''),
    md("## 7.4 S3'ün TurkishMMLU puanı"),
    code('''
        turkishmmlu(str(DOMAIN_ASSISTANT), "S3")
    '''),
    md("""
        **Bu adım bitti mi?** `models/domain_assistant_v1.0` hazır; `cevaplar_S3.jsonl`'de her soru için bir cevap
        var; `sonuclar.json`'da `S3_turkishmmlu` var.
    """),
]

HF_YUKLEME = [
    header("Hugging Face'e yükleme (Rehber §19)", """
        Domain Base v1.0 ve Domain Assistant v1.0 birleştirilmiş modelleri, tokenizer'ları ve Model Card'larıyla
        (deponun README.md'si) Hugging Face'e gizli (private) depo olarak yüklenir. Bu not defteri `DENEME = False`
        ile çalışır.

        Önce: Hugging Face'te Settings → Access Tokens'tan "write" yetkili bir token oluşturun ve Colab'da soldaki
        anahtar simgesinden (Secrets) `HF_TOKEN` adıyla ekleyin. Token bir şifre gibidir: hiçbir hücreye yazmayın,
        ekrana yazdırmayın, GitHub'a koymayın. Model Card'lar Drive'da `bitirme/kartlar/` altında olmalı.
    """),
    *setup_cells(),
    md("""
        ## Depo adları
        `YUKLE = False` iken hiçbir şey yüklenmez; yalnızca ne yükleneceği gösterilir. Kontrol edince `True` yapın.
        Gizli depoya danışmanın erişebilmesi için depoları bir Hugging Face organizasyonu altında açıp danışmanı
        organizasyona ekleyin (`HF_HESAP` = organizasyon adı).
    """),
    code('''
        assert not DENEME, "Yükleme asıl modellerle yapılır: Ayarlar hücresinde DENEME = False yapın."
        YUKLE = False
        HF_HESAP = ""   # Hugging Face kullanıcı ya da organizasyon adı
        DEPOLAR = {DOMAIN_BASE: f"{HF_HESAP}/dsa-domain-base-v1.0",
                   DOMAIN_ASSISTANT: f"{HF_HESAP}/dsa-domain-assistant-v1.0"}
        KARTLAR = {DOMAIN_BASE: KOK / "kartlar" / "MODEL_CARD_domain_base.md",
                   DOMAIN_ASSISTANT: KOK / "kartlar" / "MODEL_CARD_domain_assistant.md"}
    '''),
    code('''
        from huggingface_hub import HfApi

        assert HF_HESAP, "HF_HESAP boş"
        for klasor, depo in DEPOLAR.items():
            assert klasor.exists(), f"{klasor} yok"
            assert KARTLAR[klasor].exists(), f"{KARTLAR[klasor]} yok"
            # Karttaki HF_HESAP_ADI yer tutucusu (iki modelin birbirine bağlantısı) gerçek hesap adıyla değişir
            kart = KARTLAR[klasor].read_text(encoding="utf-8").replace("HF_HESAP_ADI", HF_HESAP)
            (klasor / "README.md").write_text(kart, encoding="utf-8")
            print(depo, "<-", klasor.name, sorted(p.name for p in klasor.iterdir()))
        if YUKLE:
            from google.colab import userdata
            api = HfApi(token=userdata.get("HF_TOKEN"))   # Secrets'tan okunur, ekrana yazdırılmaz
            for klasor, depo in DEPOLAR.items():
                api.create_repo(depo, private=True, exist_ok=True)
                # Aynı depoya ikinci yükleme yeni bir commit olur; önceki model deponun geçmişinde kalır.
                api.upload_folder(folder_path=str(klasor), repo_id=depo,
                                  commit_message="v1.0: Domain Corpus v2.0 ile eğitilmiş model")
                print("Yüklendi:", f"https://huggingface.co/{depo}",
                      "| dosyalar:", sorted(api.list_repo_files(depo)))
    '''),
]

SUNUM_DEMO = [
    header("Domain Assistant — canlı gösterim (Rehber §20)", """
        Final sunumunda Domain Assistant'a (S3) bir değerlendirme sorusunu ve o anda sorulacak yeni bir soruyu
        cevaplatmak için. Cevaplar değerlendirmedeki ayarlarla üretilir (aynı sistem mesajı, düşünme modu kapalı,
        rastgelelik yok). Sunumdan önce bir kez baştan sona çalıştırın: modelin yüklenmesi birkaç dakika sürer.
    """),
    *setup_cells(),
    code('''
        model, tok = model_yukle(str(DOMAIN_ASSISTANT))
    '''),
    md("## Değerlendirme setinden bir soru"),
    code('''
        SORU_ID = "EV131"   # göstermek istediğiniz sorunun id'si (eval/eval_v1.0.jsonl)
        s = next(x for x in read_jsonl(EVAL_GIRDI / "eval_v1.0.jsonl") if x["id"] == SORU_ID)   # bütün setten
        cevap, n, durdu = cevap_uret(model, tok, s["question"])
        print(f"SORU ({s['id']}, {s['task_type']}):", s["question"], "\\n\\nCEVAP:", cevap)
        print(f"\\n[{n} token, {'<|im_end|> ile bitti' if durdu else '512 token sınırında kesildi'}]")
        print("\\nREFERANS CEVAP:", s["reference_answer"])
    '''),
    md("## O anda sorulan yeni bir soru"),
    code('''
        SORU = "Hash tablosunda çakışma ne demek, nasıl çözülür?"   # sunumda sorulan soruyu buraya yazın
        cevap, n, durdu = cevap_uret(model, tok, SORU)
        print(cevap)
        print(f"\\n[{n} token, {'<|im_end|> ile bitti' if durdu else '512 token sınırında kesildi'}]")
    '''),
]

NOTEBOOKS = {"adim2_hazir_modeller.ipynb": ADIM2, "adim4_cpt.ipynb": ADIM4, "adim5_domain_base.ipynb": ADIM5,
             "adim6_sft.ipynb": ADIM6, "adim7_domain_assistant.ipynb": ADIM7, "hf_yukleme.ipynb": HF_YUKLEME,
             "sunum_demo.ipynb": SUNUM_DEMO}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    drive_nb = DRIVE / "notebooks"
    drive_nb.mkdir(parents=True, exist_ok=True)
    for name, cells in NOTEBOOKS.items():
        path = OUT / name
        path.write_text(json.dumps(notebook(cells), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        shutil.copy2(path, drive_nb / name)
        print(f"{path} ({sum(c['cell_type'] == 'code' for c in cells)} kod hücresi)")


if __name__ == "__main__":
    main()

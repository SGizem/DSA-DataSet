# DSA Domain Assistant: Veri Yapıları ve Algoritmalar için Türkçe dil modeli

Tasarım-I projem ("Ders Müfredatına Özel Fine-Tune Edilmiş SLM ve RAG Tabanlı Adaptif Sınav Hazırlama ve
Öğrenme Asistanı"; danışman Asım Sinan Yüksel, Süleyman Demirel Üniversitesi Bilgisayar Mühendisliği).
"Veri Yapıları ve Algoritmalar" dersini alan öğrencilerin sorularını Türkçe cevaplayan küçük bir dil modeli.

- **Vize dönemi:** iki eğitim veri seti (DSA Domain Corpus v1.0 ve DSA Instruction Dataset v1.0) ve bunları
  baştan sona yeniden üreten pipeline. Ayrıntılar aşağıda, "Vize dönemi" başlığından itibaren.
- **Final dönemi:** Qwen3-1.7B-Base'i önce Domain Corpus ile alana uyarladım (continued pretraining, CPT), sonra
  Instruction Dataset ile asistan hâline getirdim (supervised fine-tuning, SFT); iki modeli ölçtüm,
  hazır modellerle karşılaştırdım ve Hugging Face'e yükledim. Ayrıntılar hemen aşağıdaki "Final dönemi"
  bölümünde.

## Final dönemi: modeller ve sonuçlar

Final Rehberi'nin adımlarını sırayla izledim; her eğitimin ve ölçümün kaydı, ayarlardan saptığım yerler ve
gerekçeleri [`experiments.md`](experiments.md)'de. İlk eğitimi Domain Corpus v1.0 ile (1,2 milyon alan token'ı)
yaptım; danışmanımın önerisiyle corpus'u v2.0'a genişletip (8,6 milyon alan token'ı, aşağıda "Veri setleri")
bütün eğitimleri ve ölçümleri tekrarladım. Bu bölümdeki modeller ve sonuçlar Corpus v2.0 ile eğittiğim modellere
ait; ilk eğitimin sonuç dosyaları [`eval/onceki_egitim/`](eval/onceki_egitim/)'de. Karşılaştırdığım dört sistem:

| Sistem | Model | Nasıl elde edildi |
| --- | --- | --- |
| S0 | Qwen3-1.7B-Base | Hazır base model |
| S1 | Qwen3-1.7B | Hazır sohbet (instruct) modeli; yalnızca karşılaştırma için |
| S2 | **DSA Domain Base v1.0** | S0 + CPT (LoRA r = 32), merge |
| S3 | **DSA Domain Assistant v1.0** | S2 + SFT (LoRA r = 16), merge |

### Hugging Face'teki modeller

İki model de gizli (private) depoda; danışmanım okuma yetkisiyle `sgizem-dsa` organizasyonunun üyesi. Her
deponun sayfası o modelin Model Card'ı (kopyaları [`kartlar/`](kartlar/) klasöründe).

| Model | Bağlantı |
| --- | --- |
| DSA Domain Base v1.0 | https://huggingface.co/sgizem-dsa/dsa-domain-base-v1.0 |
| DSA Domain Assistant v1.0 | https://huggingface.co/sgizem-dsa/dsa-domain-assistant-v1.0 |

### Sonuç tablosu

| Sistem | Alan PPL | Genel PPL | TurkishMMLU | Doğruluk (1–5) | Kapsam (1–5) | Uydurma | Doğru ret |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S0 Qwen3-1.7B-Base | 6,49 | 9,69 | %47,2 | – | – | – | – |
| S1 Qwen3-1.7B | – | – | %44,7 | 2,64 | 2,10 | %67 | %0 |
| S2 DSA Domain Base v1.0 | 6,11 | 9,20 | %47,2 | – | – | – | – |
| S3 DSA Domain Assistant v1.0 | – | – | %45,4 | 2,62 | 3,05 | %65 | %47 |

- **Perplexity:** alan metni corpus test kümesinin ilk 300 dokümanı, genel metin eğitime girmeyen 300 Türkçe
  Vikipedi makalesi. **TurkishMMLU:** lm-evaluation-harness, dokuz ders, 5 örnekli.
- **Doğruluk, kapsam, uydurma, doğru ret:** 150 soruluk değerlendirme setinde ([`EVAL_CARD.md`](EVAL_CARD.md)) S1
  ve S3'ün 300 cevabını karıştırıp sistem adlarını gizleyerek kör puanladım. Doğruluk, kapsam ve uydurma 135 soru
  üzerinden (bilgi yetersizliği soruları hariç), doğru ret 15 bilgi yetersizliği sorusu üzerinden.
- **Fark anlamlı mı? (bootstrap, 1.000 tekrar):** doğrulukta S3 − S1 = −0,022, %95 aralığı [−0,24, +0,21]:
  anlamlı bir fark bulamadım. Doğru rette +0,47, aralık [+0,20, +0,73]: S3 daha iyi.
- **Kapsam farkı nasıl okunmalı?** Yarıda kesilen cevapta kapsam en fazla 2 olur kuralını uyguladım ve S1'in 135
  cevabının 124'ü 512 token sınırında kesildi (S3'te 5). Farkın büyük kısmı bundan geliyor: S1'in kendiliğinden biten
  11 cevabında kapsam ortalaması 3,82, S3'ün biten 130 cevabında 3,13.
- **Uydurma oranları** iki eğitim arasında doğrudan karşılaştırılmamalı: ikinci puanlamada uydurmayı daha sıkı
  uyguladım (S1'in aynı cevaplarında %44'ten %67'ye; ayrıntı EVAL_CARD'da). Aynı puanlama içinde S1 ile S3 yakın.
- Görev türüne ve soru kaynağına göre tablolar: [`eval/sonuc_tablosu.md`](eval/sonuc_tablosu.md).

**Özet.** CPT alan perplexity'sini %5,9 düşürdü (ilk eğitimde %3,0); genel Türkçede unutma olmadı, genel
perplexity de %5,1 düştü, TurkishMMLU değişmedi. SFT modele cevabı tamamlamayı (150 cevabın 143'ünü kendisi
bitiriyor; S1'de 13) ve alan dışı ya da kaynakta olmayan sorularda sınırını söylemeyi öğretti. Doğrulukta hazır
sohbet modeliyle arasında anlamlı bir fark bulamadım; corpus'u sekiz kat büyütmek bunu değiştirmedi. S1 ile S3
arasında hem CPT hem SFT olduğu için farkın ne kadarının hangisinden geldiğini ayıramıyorum; CPT'nin kendi etkisi
S0–S2 karşılaştırmasında.

### Loss eğrileri

| CPT | SFT |
| --- | --- |
| ![CPT loss eğrisi](eval/loss_egrisi_cpt.png) | ![SFT loss eğrisi](eval/loss_egrisi_sft.png) |

İki eğitimde de doğrulama loss'u her ölçümde düştü ve sonda düzleşti (CPT 1,7200 → 1,6673; SFT 1,2883 →
1,1853); ezberleme ya da öğrenmeme belirtisi yok. CPT'de doğrulama çizgisinin eğitim çizgisinin bandı içinde
kalmasının ve eğitim çizgisinin zikzaklı olmasının nedenleri `experiments.md`'de (25.12.2026, Adım 4).

### Hata analizi

S3'ün doğruluğu 1 ya da 2 olan 75 cevabın hepsini sınıflandırdım ([`eval/hata_analizi.md`](eval/hata_analizi.md)):
yanlış bilgi 21, koddaki hatayı bulamama 12, algoritma izleme hatası 10, bozuk çoktan seçmeli soru 7, tekrar 6,
bilgi sınırını tanımama 6, nadir konuda uydurma 5, eksik cevap 4, yanlış öncülü onaylama 3, gereksiz ret 1. Ortak
neden: model Instruction Dataset'teki kalıpları ("Hatalı satır …", "Doğru cevap …") kusursuz kuruyor, içini çoğu
zaman yanlış dolduruyor; ayrıca eğitimde sorudaki yanlış varsayımı düzelten örnek yok.

### Final dönemi dosyaları

| Dosya / klasör | Ne |
| --- | --- |
| [`final/`](final/) | Yerelde çalışan scriptler: Drive klasörünün hazırlanması (`hazirlik`), değerlendirme seti (`adim1_degerlendirme`), genel Türkçe test metni (`adim2_genel_test`), CPT verisi (`adim3_cpt_verisi`), kör puanlama tablosu (`adim8_puanlama`), sonuç tabloları ve bootstrap (`adim9_sonuclar`), Colab not defterlerinin üretimi (`not_defterleri`) ve yerel testi (`not_defteri_testi`) |
| [`notebooks/`](notebooks/) | Colab not defterleri: `adim2_hazir_modeller`, `adim4_cpt`, `adim5_domain_base`, `adim6_sft`, `adim7_domain_assistant`, `hf_yukleme`, `sunum_demo` |
| [`requirements-final.txt`](requirements-final.txt) | Final dönemi kütüphane sürümleri (transformers 5.22.1, trl 1.17.1, peft 0.21.2, datasets 5.1.0, accelerate 1.15.0, lm_eval 0.4.13) |
| [`EVAL_CARD.md`](EVAL_CARD.md) | Değerlendirme setinin kartı |
| `eval/eval_v1.0.jsonl` | Değerlendirme seti (150 soru ve referans cevaplar); `elle_sorular.xlsx` elle yazdığım 50 soru, `adim1_rapor.md` ve `secilen_instruction_test.jsonl` seçimin kaydı |
| `eval/cevaplar_S1.jsonl`, `eval/cevaplar_S3.jsonl` | İki sistemin 150'şer cevabı |
| `eval/puanlama.csv`, `eval/puanlama_dolu.csv`, `eval/anahtar.csv` | Boş ve doldurulmuş kör puanlama tablosu; kodların hangi soru ve sisteme ait olduğu |
| `eval/sonuclar.json` | Perplexity ve TurkishMMLU ölçümleri; `turkishmmlu_S0..S3.json` ders bazında sonuçlar |
| `eval/sonuc_tablosu.md`, `eval/sonuclar_ozet.json` | Özet tablo, görev türüne ve soru kaynağına göre tablo, bootstrap sonucu |
| `eval/hata_analizi.md`, `eval/hata_analizi.csv` | Hata analizi tablosu ve satır satır sınıflandırma |
| `eval/loss_egrisi_cpt.png`, `eval/loss_egrisi_sft.png` | Loss eğrileri; `cpt_ozet.json`, `sft_ozet.json` eğitim özetleri |
| `eval/cumle_tamamlama.json` | S0 ve S2'nin cümle tamamlama örnekleri (sunum için, kanıt değil) |
| [`eval/onceki_egitim/`](eval/onceki_egitim/) | Corpus v1.0 ile yaptığım ilk eğitimin sonuç dosyaları (cevaplar, puanlama, sonuç tabloları, hata analizi, loss eğrileri) |
| [`kartlar/`](kartlar/) | İki modelin Model Card'ı |
| [`experiments.md`](experiments.md) | Deney günlüğü (vize ve final) |

### Yeniden üretme

0. Final dönemi veri paketini (`DSA-DataSet-v2.0-data.zip`, bu deponun Releases sayfasında, sürüm `v2.0`) proje
   köküne açın. `data/final/` (Domain Corpus v2.0 ve Instruction Dataset v1.0), `data/instruction/` ve
   `drive/bitirme/` altında Colab'da kullandığım CPT verisi (`cpt_train.jsonl`, `cpt_validation.jsonl`) ile genel
   Türkçe test metni (`genel_test.jsonl`) oluşur; dosyalar zip'teki `SHA256SUMS.txt` ile doğrulanabilir. Ortamı
   kurun: `python -m venv venv-final`, sonra `requirements-final.txt`'in başındaki iki kurulum komutu.
1. Yerelde, `venv-final` ortamında: `python -m final.hazirlik` (corpus ve instruction dosyalarını
   `drive/bitirme/data/final/`'e hazırlar). Değerlendirme seti depoda hazır: `eval/eval_v1.0.jsonl`'u
   `drive/bitirme/eval/`'e kopyalayın; seti baştan üretmek için `python -m final.adim1_degerlendirme aday` (elle
   soruları `eval/elle_sorular.xlsx`'e yazdıktan sonra `... birlestir`). Zip'teki üç `drive/bitirme/` dosyası
   `python -m final.adim2_genel_test` ve `python -m final.adim3_cpt_verisi`'nin çıktısı; zip'i açtıysanız bu iki
   komutu çalıştırmanız gerekmez. `drive/bitirme/` klasörü Google Drive'ın köküne yüklenir.
2. Colab'da (T4), Ayarlar hücresinde `DENEME = False` ile sırayla: `adim2_hazir_modeller`, `adim4_cpt`,
   `adim5_domain_base`, `adim6_sft`, `adim7_domain_assistant`. Seed her yerde 42; üretim rastgelelik içermiyor
   (`do_sample=False`).
3. Cevaplar ve `sonuclar.json` depodaki `eval/`'e kopyalanınca: `python -m final.adim8_puanlama --seed 2027`
   (Corpus v2.0 eğitiminin kör tablosu bu seed'le üretildi; ilk eğitiminki seed 42 ile, bkz. EVAL_CARD),
   puanlama, `python -m final.adim9_sonuclar`.
4. `kartlar/` klasörünü Drive'da `bitirme/kartlar/` olarak yükleyin; `hf_yukleme` not defterinde `HF_HESAP`'a hesap
   ya da organizasyon adını yazıp modelleri Hugging Face'e yükleyin.

Model dosyalarını ve büyük veri dosyalarını depoya koymadım; modeller Hugging Face'te, Colab'daki ara çıktılar
(checkpoint'ler, adapter'lar) Google Drive'da.

# Vize dönemi

DSA Domain Corpus v1.0 + Instruction Dataset v1.0: "Veri Yapıları ve Algoritmalar" alanında Türkçe soru
cevaplayan bir dil modeli için iki eğitim veri seti ve bu iki seti baştan sona yeniden üreten pipeline. Vize
döneminde model eğitimi yoktu.

**Tasarım raporuyla ilişkisi.** Raporun "Veri Seti Oluşturma" adımını uyguluyor: açık kaynak ders
materyallerinden ham içerik, yalnızca veri hazırlamada kullanılan büyük bir dil modeliyle talimat-cevap
biçiminde sentetik veri (raporda dayanak gösterilen Self-Instruct'taki gibi talimatları bir model üretiyor;
farkı, her örneğin corpus'tan bir kaynak metne dayanması), format geçerliliği, şema uyumu ve kaynağa sadakat
(groundedness) kontrolleri, %80/%10/%10 ayrım. Format ve şema otomatik kontrollerde (çoktan seçmeli
cevaplar JSON şemasına göre), kaynağa sadakat yargıç modelde ve manuel kontrolde denetleniyor. Rapordan iki
fark: Vize Rehberi final döneminde fine-tuning'den önce continued pretraining de
istediği için instruction setinin yanına bir domain corpus hazırladım; token sayımında Rehber'in örneğindeki
Qwen3 tokenizer'ını kullandım (raporda aday model Qwen2.5-3B; model seçimi final döneminde). İki
tokenizer'ın kuralları ve sözlüğü aynı: Qwen2.5-3B tokenizer'ıyla da corpus 1.512.566, instruction seti
1.423.322 token çıkıyor (`experiments.md`, 26.10.2026), yani sayılar iki model için de geçerli. Takvim
farkı: raporda fine-tuning güz döneminin 5–9. haftalarındaydı; Vize Rehberi ilk yedi haftayı yalnızca veri
hazırlamaya ayırdığı için model eğitimi final dönemine kaydı. Instruction setinin görev türlerini raporun
sisteminden (konu anlatımı, kaynağa dayalı sınav soruları, yanlış cevap açıklaması, RAG için bağlamlı
örnekler) nasıl çıkardığım `INSTRUCTION_CARD.md` içinde ("Görev türlerinin gerekçesi").

**Vize sunumu:** [`sunum/DSA_Vize_Sunumu.pdf`](sunum/DSA_Vize_Sunumu.pdf) (18 slayt).

## Problem ve alan tanımı

**Problem.** Genel amaçlı dil modelleri veri yapıları ve algoritmalar sorularında Türkçe terimleri
karıştırabiliyor, bir algoritmayı somut bir girdi üzerinde adım adım izlerken hesap hatası yapabiliyor ve
bilmediği soruda cevap uydurabiliyor. Bunları kendi denemelerimde de gördüm: instruction pilotunda
kullandığım model heap için "yığıt" yazdı (stack'in karşılığı), doğrulamada izleme örneklerinde hesap
hatası çıktı (`experiments.md`, 19.10.2026). Amacım, bu dersi alan bir öğrencinin sorularını Türkçe, ders
kitabına dayanarak cevaplayan ve sınırını bilen bir model için veri hazırlamak.

**Hedef kullanıcı.** Lisans düzeyinde veri yapıları ve algoritmalar dersini alan öğrenci. Sorular ve
cevaplar Türkçe; kod, değişken adları ve matematiksel gösterim olduğu gibi (çoğunlukla İngilizce / Python).

**Kapsam içi:** diziler ve bağlı listeler, yığıt (stack) ve kuyruk, hash tabloları, ağaçlar (ikili arama
ağacı, AVL, kırmızı-siyah, yığın (heap), trie), graflar ve graf algoritmaları, sıralama ve arama,
karmaşıklık analizi, özyineleme ve dinamik programlama, algoritma paradigmaları (açgözlü, böl ve yönet,
geri izleme).

**Kapsam dışı:** işletim sistemleri, veritabanı iç yapısı, bilgisayar ağları, kriptografi, ileri
algoritma teorisi (NP-tamlık ispatları gibi), makine öğrenmesi. Instruction setinde bu konulardan
sorulara modelin nazikçe "alanım dışında" demesini öğreten örnekler var.

**Gereken bilgi türleri.** (1) Kavramların ders kitabı düzeyinde anlatımı ve karmaşıklık gerekçeleri,
(2) algoritmaların sözde kodu ve gerçek kod uygulamaları (kod okuma, hata bulma, izleme görevleri için),
(3) Türkçe terim karşılıkları.

**Neden çoğunlukla İngilizce metin?** Açık lisanslı, ders düzeyinde Türkçe veri yapıları kaynağı
bulamadım; Türkçe kaynak olarak yalnızca Türkçe Vikipedi'yi kullanabildim (corpus token'larının %3,8'i).
Ders kitapları ve İngilizce Vikipedi alan bilgisini taşıyor; modelin Türkçe cevap vermesini Instruction
Dataset sağlıyor (bütün talimat ve cevaplar Türkçe). Ayrıntılar ve diğer bilinen sınırlılıklar
`DATASET_CARD.md` içinde.

## Benzer açık veri setleri

Aramalarımda Türkçe, veri yapıları ve algoritmalara özel ve her örneği kaynak dokümana izlenebilen açık
bir veri seti bulamadım. En yakın bulduklarım (19.10.2026'da her birinin sayfasını açıp kontrol ettim):

| Veri seti | İçerik | Dil / lisans | Bu projeden farkı |
| --- | --- | --- | --- |
| [CLRS-Text](https://arxiv.org/abs/2406.04229) (Markeeva vd., 2024) | 30 klasik algoritma için metin biçiminde yürütme izi üreten araç | en / makale CC BY 4.0, kod [GitHub](https://github.com/google-deepmind/clrs/tree/master/clrs/_src/clrs_text) | Yalnızca sabit biçimli izler; açıklama, karşılaştırma ya da Türkçe yok. `algoritma_izleme` görevime en yakın çalışma |
| [CodeAlpaca-20k](https://huggingface.co/datasets/sahil2801/CodeAlpaca-20k) | 20.022 kod yazma talimatı | en / CC BY 4.0 | Genel programlama; kavram anlatımı az, kaynak dokümanı yok |
| [InstrucTurca](https://huggingface.co/datasets/turkish-nlp-suite/InstrucTurca) | ~2,58 milyon talimat, İngilizce setlerden makine çevirisi (kod talimatları dahil) | tr / CC BY-SA 4.0 | Genel amaçlı ve çeviri; alana özel değil, kaynağa izlenemiyor |
| [MMLU](https://huggingface.co/datasets/cais/mmlu) college_computer_science ve Türkçe çevirisi [mmlu-tr](https://huggingface.co/datasets/malhajar/mmlu-tr) | 116 / 113 çoktan seçmeli soru | en, tr / MIT, Apache-2.0 | Eğitim verisi değil, değerlendirme seti; final döneminde karşılaştırma için aday |

## Veri setleri

| | Domain Corpus | Instruction Dataset |
| --- | --- | --- |
| Kullanım | Continued pretraining (CPT) | Supervised fine-tuning (SFT) |
| Biçim | JSONL, satır başına bir doküman + metadata | JSONL; `messages` biçimi + metadata'lı tam dosya |
| Dosyalar | `data/final/{train,validation,test}.jsonl` | `data/final/instruction_v1.0.jsonl`, `data/final/instruction_{train,validation,test}.jsonl` |
| Ayrım | Doküman düzeyinde 80/10/10, kaynağa göre tabakalı | Her örnek kaynak dokümanının split'ini alır (sızıntı yok) |
| Kart | `DATASET_CARD.md` | `INSTRUCTION_CARD.md` |

Güncel sayılar `reports/statistics.md` içinde (pipeline her çalıştığında yeniden üretilir), manuel
kontrolün sonuçları `reports/quality_report.md` içinde. v1.0 özeti:

| | Domain Corpus v1.0 | Instruction Dataset v1.0 |
| --- | --- | --- |
| Boyut | 586 doküman (6 kaynaktan 609 ham), 1.512.566 token (Qwen3 tokenizer) | 3.212 örnek, 10 görev türü, 1.423.322 token |
| Ayrım | 470 / 58 / 58 doküman | 2.579 / 324 / 309 örnek |
| Manuel kontrol | 150 doküman, iki tur: hepsi başarılı %65,3 → %90,0 | 200 örnek: hepsi başarılı %75,5, cevap doğru %91,5; başarısız 49 örnek setten çıkarıldı |

Final döneminde corpus'u genişlettim. **Domain Corpus v2.0:** 17 kaynaktan 15.085 ham doküman, temizlik,
filtre ve tekilleştirmeden sonra 13.698 doküman, 10.732.812 token (train 10.958 doküman / 8.568.754 token,
validation 1.370 / 1.099.994, test 1.370 / 1.064.064). v1.0'ın 586 dokümanı aynı split'lerinde kaldı.
Yeni kaynakların 150 dokümanlık örneklemi iki turda kontrol edildi: hepsi başarılı %81,3 → %94,2
(`reports/quality_report_v2.md`). Instruction Dataset v1.0 değişmedi. Yeni kaynaklar, kapsam kuralları ve
kontroller `DATASET_CARD.md` ve `experiments.md` (25.12.2026) içinde.

## Kaynaklar

| Kaynak | Tür | Dil | Lisans |
| --- | --- | --- | --- |
| Open Data Structures (Pat Morin) | PDF | en | CC BY 2.5 CA |
| An Open Guide to Data Structures and Algorithms (PALNI) | HTML | en | CC BY 4.0 |
| Algorithms (Jeff Erickson) | PDF | en | CC BY 4.0 |
| TheAlgorithms/Python | Git (kod) | Python | MIT |
| Türkçe Vikipedi (elle seçilmiş maddeler) | HTML | tr | CC BY-SA 4.0 |
| İngilizce Vikipedi (elle seçilmiş maddeler) | HTML | en | CC BY-SA 4.0 |
| *v2.0'da eklenenler* | | | |
| Computer Science Stack Exchange (soru + cevaplar, veri arşivi) | Veri arşivi | en | CC BY-SA 3.0 / 4.0 |
| İngilizce ve Türkçe Vikipedi, genişletme (başlık başlık seçilmiş) | HTML | en, tr | CC BY-SA 4.0 |
| TheAlgorithms/Python (genişletme), Java, C-Plus-Plus, Go, Rust | Git (kod) | Python, Java, C++, Go, Rust | MIT |
| OpenDSA — CS3 Data Structures & Algorithms | HTML | en | MIT |
| cp-algorithms — Algorithms for Competitive Programming | HTML | en | CC BY-SA 4.0 |
| Wikibooks — Data Structures ve Algorithms | HTML | en | CC BY-SA 4.0 |

Kaynak başına ham ve final doküman sayıları `DATASET_CARD.md`'deki "Veri kaynakları" tablosunda.

Adresler, erişim tarihleri ve seçim gerekçeleri `config/sources.csv` içinde; indirilen her dosya
`config/download_manifest.csv` içinde.

## Pipeline

Her aşama ayrı bir script; yollar ve eşikler `config/config.yaml` içinde, rastgelelik sabit seed (42) ile.

| Script | Ne yapar |
| --- | --- |
| `01_download.py` | Manifest'teki dokümanları indirir (robots.txt, istekler arası bekleme), `data/registry.csv`'ye kaydeder |
| `02_extract.py` | PDF (PyMuPDF), HTML (trafilatura) ve kod dosyalarından metin çıkarır |
| `03_clean.py` | Temizleme kuralları (`reports/cleaning_rules.md`) |
| `04_filter.py` | Kısa, yanlış dilde, gürültülü ve alan dışı dokümanları eler (`--calibrate` ile eşik etiketleme) |
| `05_deduplicate.py` | Exact (SHA-256) ve near duplicate (MinHash + Jaccard ≥ 0,85) ayıklama |
| `06_split.py` | Doküman düzeyinde train/validation/test |
| `07_token_count.py` | Qwen3 tokenizer ile token sayımı |
| `08_statistics.py` | `reports/statistics.md` ve küçük örnek veri (`data/samples/`) |
| `09_generate_instructions.py` | Passage'lardan öğretmen modelle talimat-cevap üretimi |
| `10_verify_instructions.py` | Otomatik kontroller + yargıç model |
| `11_build_instruction_dataset.py` | Split mirası, id'ler, SFT biçimi; passage'ı corpus'tan silinmiş ve manuel kontrolde reddedilen örnekleri çıkarır |
| `12_sample_for_manual_qc.py` | Manuel kalite kontrolü örneklemi ve okuma dosyaları |
| `13_qc_report.py` | Doldurulmuş kontrol tablolarından kalite kontrol raporu (`reports/quality_report.md`; `--expansion` ile corpus v2.0 yeni kaynakları: `reports/quality_report_v2.md`); reddedilen instruction örneklerini setten çıkarır |
| `run_all.py` | 01→08 (ve `--with-instruction` ile 09→11) sırasıyla; `--check-deliverables` teslim denetimi |

Elenen her doküman ve örnek sebep koduyla `reports/exclusions.csv` içinde; denediklerim ve kararlarımın
gerekçeleri tarihli olarak `experiments.md` içinde.

## Kurulum ve çalıştırma

Python 3.13.14 (Windows 11) ile geliştirdim; kullandığım ortam `reports/environment.txt` içinde.

```bash
python -m venv venv
venv\Scripts\activate            # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env           # Linux/macOS: cp; CONTACT_EMAIL (indirme User-Agent'ı), GEMINI_API_KEY (instruction üretimi)
```

Script'ler proje kökünden modül olarak ve **sanal ortam etkinken** çalışır (sistem Python'unda kurulu
farklı `transformers` / `huggingface_hub` sürümleri tokenizer yüklenirken hata verir):

```bash
python -m scripts.run_all                      # corpus: 01 -> 08
python -m scripts.run_all --with-instruction   # ardından 09 -> 11 ve istatistikler
python -m scripts.run_all --check-deliverables # teslim dosyaları + bütünlük kontrolleri
python -m pytest -q                            # testler
```

Manuel kalite kontrolü (pipeline'ın dışında, elle):

```bash
python -m scripts.12_sample_for_manual_qc      # örneklem: reports/manual_qc_corpus.csv, manual_qc_instruction.csv
# CSV'lerdeki kontrol sütunlarını 1/0 ile doldur (okuma dosyaları: reports/manual_qc_view/, manual_qc_instruction_view.md)
python -m scripts.13_qc_report --reviewer-name "<ad soyad>"   # rapor + reddedilenleri çıkarıp 11 ve 08'i yeniden çalıştırır
```

Her script `--config` ve `--limit N` (hızlı deneme) alır; logları `reports/logs/` altına yazar.
Depo `data/registry.csv`'yi işlenmiş hâliyle taşıyor, ara dosyalar ise depoda yok; `run_all` bunu fark edip
02–04'ü baştan çalıştırır (elle zorlamak için `--redo`).

Teslim edilen instruction setini zip'teki ara dosyalardan, API anahtarı olmadan yeniden derlemek için
(`--with-instruction` önce 09'u, yani üretimi çalıştırır; bunun yerine):

```bash
python -m scripts.10_verify_instructions       # kayıtlı yargıç kararlarını okur, API'ye istek atmaz
python -m scripts.11_build_instruction_dataset # manuel inceleme kararları zip'teki manual_review.jsonl'den
python -m scripts.08_statistics
```

**Yeniden üretim testi (26.10.2026, 27.10.2026'da son kodla tekrar).** Depoyu boş bir klasöre klonladım,
yanına yalnızca ham veriyi ve Releases'teki zip'in `data/instruction/` klasörünü koydum, `.env`'de API anahtarı
yokken `run_all`'ı ve ardından 10, 11, 08'i çalıştırdım. Corpus'un 3 ve instruction setinin 4 teslim dosyası
Releases'teki dosyalarla bayt bayt aynı çıktı; `reports/statistics.md`, `statistics.json`, `quality_report.md`
ve `data/registry.csv` da aynı. `exclusions.csv` ve `extraction_report.csv` yalnızca satır sırasında ve zaman
sütunlarında farklı, içerikleri aynı. Hiçbir siteye ve API'ye istek gitmedi (`experiments.md`).
Instruction üretimi ücretsiz API katmanının günlük kotasıyla sınırlı: kota dolunca 09 ve 10 durur, ertesi
gün aynı komutla kaldıkları yerden devam eder.

## Büyük dosyalar ve verinin yeri

Vize Rehberi §13 gereği büyük veri dosyalarını depoya koymadım (`.gitignore`). Depoda yalnızca küçük
örnekler var: `data/samples/` (her corpus split'inden 3 doküman, her instruction görev türünden 1 örnek).

| Ne | Boyut | Nerede |
| --- | --- | --- |
| Final dönemi veri paketi: Domain Corpus v2.0 (`data/final/` train/validation/test), değişmeyen Instruction Dataset v1.0 ve ara dosyaları (`data/instruction/`), Colab'da kullandığım CPT verisi ve genel Türkçe test metni (`drive/bitirme/`) | 36 MB (zip) | Bu deponun **Releases** sayfasında, `v2.0` sürümüne eklenmiş `DSA-DataSet-v2.0-data.zip` |
| Vize teslimi: Domain Corpus v1.0 ve Instruction Dataset v1.0 (`data/final/`), instruction üretiminin ara dosyaları (`data/instruction/`: passage'lar, plan, ham üretim, yargıç kararları, manuel inceleme kararları) | 11 MB (zip) | Releases'te `v1.0` sürümüne eklenmiş `DSA-DataSet-v1.0-data.zip` |
| Ham dosyalar (`data/raw/`: PDF, HTML, kod, Stack Exchange arşivi) | 216,5 MB (15.077 dosya; v1.0'da 115 MB, 587 dosya) | Paylaşılmıyor. Adresler `config/download_manifest.csv` içinde; `python -m scripts.01_download` yeniden indirir. İndirmelerin boyut ve SHA-256 değerleri `reports/download_log.csv` içinde |
| `data/extracted/`, `data/cleaned/` | — | Ham veriden `python -m scripts.run_all` ile yeniden üretilir |

İki zip de proje köküne açılır; v2.0 paketi v1.0'ın yerine geçer (instruction dosyaları ikisinde bayt bayt
aynı, corpus dosyaları v2.0'ınki). İçlerindeki `SHA256SUMS.txt` ile dosyalar doğrulanabilir. Vikipedi maddeleri
indirdiğim günlerden (v1.0 kaynakları 13.10.2026, v2.0 genişletmesi 25.12.2026) sonra düzenlenmiş olabileceği için
ham veriyi yeniden indirmek birkaç dokümanda farklı metin verebilir.
Instruction örnekleri öğretmen modelle (temperature 0,7) üretildiği için 09 yeniden çalıştırılırsa birebir
aynı örnekler çıkmaz; teslim edilen set zip'teki dosyadır. 10 ve 11, zip'teki yargıç kararlarıyla API'ye
istek atmadan aynı seti yeniden derler.

## Değerlendirme planı (vize dönemindeki plan)

Bu bölüm vize dönemindeki plan; final döneminde yaptığım değerlendirme ve sonuçlar yukarıdaki "Final dönemi"
bölümünde ve `EVAL_CARD.md`'de. Değerlendirme seti vizede istenmiyordu (Vize Rehberi §11), ama ölçümün temelini
şimdiden ayırdım:

- **Ayrılmış test kümeleri.** Corpus testi 58 doküman, instruction testi 309 örnek. Ayrım doküman düzeyinde:
  bir test dokümanının ne metni ne de ondan üretilen bir örnek eğitim kümelerine giriyor
  (`run_all --check-deliverables` her çalıştırmada denetliyor). Test kümesi seed'li ve kararlı; corpus final
  döneminde büyüse de mevcut test dokümanları yerinde kalıyor.
- **Karşılaştırılacak sistemler (Rehber §20).** Hazır model, corpus'la alana uyarlanmış model ve üstüne
  instruction setiyle SFT yapılmış model. Tasarım raporundaki üç yapılandırma (temel model, fine-tune
  edilmiş model, fine-tune edilmiş + RAG) bununla uyumlu: Rehber, raporun fine-tune adımını CPT ve SFT
  olarak ikiye ayırıyor. RAG'li yapılandırma RAG altyapısı kurulunca (raporun takviminde güz 10–13. hafta)
  eklenecek; bağlamlı test örnekleri (ders metni + talimat) o karşılaştırmada da kullanılabilir.
- **Ölçütler.** Tasarım raporundaki metrikler: geçerli JSON oranı ve şema uyumu (çoktan seçmeli soru
  görevinde cevap JSON), kaynağa sadakat (bağlamlı test örneklerinde cevabın passage'a dayanması) ve kör insan
  değerlendirmesi. Ek olarak corpus test kümesinde dil modeli kaybı (perplexity): alan uyarlamasının etkisini
  doğrudan gösterir. Dış ölçüt adayı: MMLU college_computer_science ve Türkçe çevirisi (yukarıdaki tablo).
- **Sınırlılık.** Instruction test örneklerini de aynı öğretmen modelle ürettim; sonuçlar bu modelin üslubuna
  yakın çıkabilir. Bu yüzden insan değerlendirmesi ve dış set ölçümün parçası.

## Lisans notu

Corpus'taki metinler kaynaklarının lisansını taşır (yukarıdaki tablo). Vikipedi'den gelen kısım CC BY-SA
4.0 olduğundan bu kısmı içeren türetilmiş veri aynı lisansla paylaşılmalıdır. Instruction örneklerini bu
metinlerden öğretmen modelle ürettim; her örnekte kaynak dokümanın id'si saklanıyor.

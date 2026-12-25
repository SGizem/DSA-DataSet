---
language:
- tr
license: apache-2.0
base_model: Qwen/Qwen3-1.7B-Base
base_model_relation: finetune
library_name: transformers
pipeline_tag: text-generation
tags:
- data-structures
- algorithms
- turkish
- sft
- lora
---

# DSA Domain Assistant v1.0

## Özet

Veri Yapıları ve Algoritmalar dersini alan üniversite öğrencilerinin sorularını Türkçe cevaplayan küçük bir dil
modeli asistanı. [DSA Domain Base v1.0](https://huggingface.co/sgizem-dsa/dsa-domain-base-v1.0) (Qwen3-1.7B-Base
üzerine alan metniyle sürekli ön eğitim yapılmış model) üzerine, DSA Instruction Dataset v1.0 ile supervised
fine-tuning (SFT) yaparak elde ettim. LoRA adapter'ını modelle birleştirdim (merge).

Model zinciri: Qwen3-1.7B-Base → CPT → DSA Domain Base v1.0 → SFT → **DSA Domain Assistant v1.0**

## Kullanım amacı

- **Kimin için, ne için:** Lisans düzeyinde veri yapıları ve algoritmalar dersini alan öğrencilerin kavram
  açıklama, karşılaştırma, karmaşıklık analizi, kod okuma, algoritma izleme, hata bulma ve alıştırma sorusu üretme
  gibi isteklerine Türkçe cevap vermek. Akademik bir ders projesi; araştırma ve gösterim amaçlı.
- **Kapsam içi:** Diziler ve listeler, yığıt ve kuyruk, hash tabloları, ağaçlar, graflar, sıralama ve arama,
  karmaşıklık analizi, özyineleme ve dinamik programlama, algoritma paradigmaları.
- **Kapsam dışı:** Alan dışı sorular (model bunları geri çevirmek üzere eğitildi, ama her zaman başaramıyor; aşağıya
  bakın); dersin dışındaki bilgisayar bilimi konuları; sınav notlandırma, ödev değerlendirme ya da doğruluğu önemli
  başka kararlar; cevapların kontrol edilmeden öğretim materyali olarak kullanılması.

## Kullanım biçimi

Modeli Qwen3'ün sohbet şablonuyla (chat template) eğittim ve değerlendirdim. Şunlara dikkat edin:

- **Sistem mesajı:** Eğitimde ve değerlendirmede hep aynı sistem mesajını kullandım:
  `Sen veri yapıları ve algoritmalar konusunda üniversite öğrencilerine Türkçe yardımcı olan bir asistansın.`
- **Düşünme modu kapalı:** `enable_thinking=False`. Model düşünme (reasoning) adımı üretmek üzere eğitilmedi.
- **Bitiş işareti:** Model cevabı `<|im_end|>` ile bitirir; `generation_config.json`'da `eos_token_id` 151645
  (`<|im_end|>`) olarak kayıtlı.
- **Üretim ayarları (değerlendirmedeki):** `do_sample=False`, `max_new_tokens=512`.

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

yol = "sgizem-dsa/dsa-domain-assistant-v1.0"
tok = AutoTokenizer.from_pretrained(yol)
model = AutoModelForCausalLM.from_pretrained(yol, dtype="auto", device_map="auto")

mesajlar = [
    {"role": "system", "content": "Sen veri yapıları ve algoritmalar konusunda üniversite öğrencilerine Türkçe yardımcı olan bir asistansın."},
    {"role": "user", "content": "stack FIFO calisir demistim yanlismis. stack ile queue yu karistiriyorum galiba"},
]
metin = tok.apply_chat_template(mesajlar, tokenize=False, add_generation_prompt=True, enable_thinking=False)
girdi = tok(metin, return_tensors="pt").to(model.device)
cikti = model.generate(**girdi, max_new_tokens=512, do_sample=False)
print(tok.decode(cikti[0][girdi["input_ids"].shape[1]:], skip_special_tokens=True))
```

Bu soru değerlendirme setinden (EV136). Modelin değerlendirmede verdiği cevap:

> Doğru cevap queue FIFO (First In First Out) yapısıdır. Stack yapısı ise LIFO (Last In First Out) yapısına sahiptir. İki yapıyı karıştırmamak için öncelik kuralını hatırlayalım: stack yapısı son eklenen elemanı ilk çıkarır, queue yapısı ise ilk eklenen elemanı ilk çıkarır.

Model her soruda bu kadar doğru değil; yanlış cevapladığı bir örnek "Bilinen problemler" bölümünde.

## Eğitim

| | |
| --- | --- |
| Başlangıç modeli | DSA Domain Base v1.0 (Qwen3-1.7B-Base + CPT; ayrıntılar o modelin kartında) |
| Yöntem | SFT, LoRA (r = 16, alpha = 32, bütün doğrusal katmanlar), yalnızca cevaplardan öğrenme (`assistant_only_loss`), paketleme kapalı; sonra merge, float16 kaydedildi |
| Veri | DSA Instruction Dataset v1.0: 2.507 eğitim, 314 doğrulama örneği, 10 görev türü, hepsi Türkçe |
| Temel ayarlar | 2 epoch, 314 adım, learning rate 1e-4 (cosine, warmup %3), batch 4 × gradient accumulation 4 = 16, sequence length 1.024, fp16, gradient checkpointing; 50 adımda bir doğrulama, en iyi checkpoint seçimi |
| Seçilen checkpoint | `checkpoint-314` (doğrulama loss'u 1,1863; loss 1,2879'dan başlayıp her ölçümde düştü) |
| Donanım ve süre | Google Colab, NVIDIA T4, 75,4 dakika |
| Kütüphaneler | transformers 5.22.1, trl 1.17.1, peft 0.21.2 |

Instruction Dataset'in örneklerini DSA Domain Corpus v1.0'ın açık lisanslı metinlerinden öğretmen modelle
(`gemini-3.5-flash-lite`) ürettim, farklı bir yargıç modelle (`gemini-3.1-flash-lite`) ve otomatik kontrollerle
süzdüm; bir kısmını elle kontrol ettim.

**Ders rehberindeki ayarlardan iki sapma:**

1. **Sohbet şablonunun özel işaretlerini de eğittim.** Küçük denemede model `<|im_end|>` işaretini öğrenemedi ve
   cevaplarını bitirmedi: base model bu işareti ön eğitimde neredeyse hiç görmemiş (`<|im_end|>`'in embedding
   satırının normu 0,35, bütün satırların ortalaması 0,96), LoRA ise embedding'e ve çıkış katmanına dokunmuyor. Bu yüzden dört özel işaretin (`<|im_start|>` 151644, `<|im_end|>` 151645, `<think>`
   151667, `</think>` 151668) embedding satırlarını PEFT'in `trainable_token_indices` ayarıyla eğittim (8.192
   parametre) ve bu satırların learning rate'ini 10 kat (1e-3) tuttum. Eğitilen toplam parametre: 17.440.768
   (LoRA 17.432.576 + 8.192). Sonuç: değerlendirme sorularının %95'inde (143/150) model cevabı kendisi bitiriyor.
2. **1.024 token'ı aşan örnekleri eğitimden çıkardım.** Sistem mesajı ve şablonla 1.024 token'ı aşan 72 eğitim
   (2.579 → 2.507) ve 10 doğrulama örneğini (324 → 314) kesmek yerine çıkardım; kesseydim cevabın sonu ve
   `<|im_end|>` kaybolurdu. Çıkarılanların çoğu algoritma izleme (31) ve çoktan seçmeli soru üretimi (24).

## Değerlendirme

**Değerlendirme seti:** DSA Evaluation Dataset v1.0, 150 soru: Instruction Dataset test kümesinden 100 soru ve elle
yazılmış 50 soru; 10 görev türünün her birinden 15 soru. Sorular eğitim verisiyle birebir aynılık ve 8 kelimelik
örtüşme kontrolünden geçti.

**Karşılaştırma:** Hazır sohbet modeli Qwen3-1.7B (S1) ile bu model (S3), aynı sistem mesajı ve aynı üretim
ayarlarıyla (düşünme modu kapalı, `do_sample=False`, en fazla 512 token) cevap verdi. 300 cevabı karıştırıp sistem
adlarını gizledim ve tek puanlayıcı olarak kör puanladım: doğruluk (1–5), kapsam (1–5), uydurma (evet/hayır) ve
bilgi yetersizliği sorularında doğru ret (evet/hayır).

| Sistem | Alan PPL | Genel PPL | TurkishMMLU | Doğruluk (1–5) | Kapsam (1–5) | Uydurma | Doğru ret |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S0 Qwen3-1.7B-Base | 5,76 | 9,69 | %47,2 | – | – | – | – |
| S1 Qwen3-1.7B | – | – | %44,7 | 2,68 | 1,96 | %44 | %0 |
| S2 DSA Domain Base v1.0 | 5,59 | 9,54 | %46,9 | – | – | – | – |
| **S3 DSA Domain Assistant v1.0** | – | – | **%45,8** | **2,67** | **3,32** | **%54** | **%53** |

Doğruluk, kapsam ve uydurma 135 soru üzerinden (bilgi yetersizliği soruları hariç); doğru ret 15 bilgi yetersizliği
sorusu üzerinden. TurkishMMLU: lm-evaluation-harness, dokuz ders, 5 örnekli (5-shot).

**Fark anlamlı mı? (bootstrap, 1.000 tekrar, %95 aralık)**

| Ölçüt | Ortalama fark (S3 − S1) | %95 aralığı | Sonuç |
| --- | --- | --- | --- |
| Doğruluk | −0,015 | [−0,304, +0,259] | Anlamlı bir fark bulunamadı |
| Doğru ret | +0,533 | [+0,267, +0,800] | S3 daha iyi |

**Görev türüne göre doğruluk (1–5)**

| Görev türü | S1 | S3 |
| --- | --- | --- |
| kavram_aciklama | 2,13 | 2,80 |
| coktan_secmeli_soru_uretimi | 1,53 | 1,73 |
| algoritma_izleme | 2,20 | 2,07 |
| karsilastirma | 2,27 | 2,67 |
| kod_okuma | 4,13 | 4,07 |
| karmasiklik_analizi | 3,40 | 3,60 |
| hata_bulma | 2,87 | 1,87 |
| yanlis_cevap_aciklama | 2,47 | 2,73 |
| bilgi_yetersizligi | 1,47 | 3,20 |
| konu_ozeti_anlatim | 3,13 | 2,47 |

Özetle: S3 cevaplarını 512 token içinde tamamlıyor (kapsam: S1 1,96, S3 3,32) ve alan dışı ya da kaynakta olmayan
soruların bir kısmında sınırını söylüyor (doğru ret: S1 %0, S3 %53). Kapsam farkının büyük kısmı S1'in cevaplarının
yarıda kesilmesinden geliyor: kesilen cevapta kapsam en fazla 2 olur kuralını uyguladım ve S1'in 135 cevabının 124'ü
kesildi. Doğrulukta hazır sohbet modeliyle arasında anlamlı bir fark bulamadım. S1 ile S3 arasında hem CPT hem SFT
olduğu için farkın ne kadarının hangisinden geldiğini ayıramıyorum; CPT'nin kendi etkisi Domain Base v1.0'ın
kartındaki S0–S2 karşılaştırmasında.

## Bilinen problemler ve sınırlılıklar

S3'ün doğruluk puanı 1 ya da 2 olan 83 cevabı okunup sınıflandırıldı:

| Hata türü | Sayı | Muhtemel neden |
| --- | --- | --- |
| Yanlış bilgi | 22 | Alan corpus'u küçük ve çoğunlukla İngilizce; bilgi büyük ölçüde base modelden geliyor |
| Koddaki hatayı bulamama | 14 | Eğitim cevapları çok kalıplı ("Hatalı satır …"); model kalıbı kodu çözümlemeden dolduruyor |
| Bozuk çoktan seçmeli soru | 12 | Model JSON soru biçimini öğrendi ama birbirinden farklı, net şıklar üretemiyor |
| Algoritma izleme / hesaplama hatası | 9 | Küçük model, düşünme modu kapalı; en uzun izleme örnekleri eğitimden çıkarıldı |
| Tekrar eden veya yarım kalan cevap | 9 | Rastgeleliksiz üretimde model bir ifadeye takılıyor (150 cevabın 7'si 512 token'da kesildi) |
| Nadir konuda uydurma | 5 | Az görülen konularda bilmediği ayrıntıyı kendinden emin uyduruyor |
| Eksik / içi boş cevap | 5 | Kısa, kalıplı eğitim cevapları |
| Bilgi sınırını tanımama | 4 | Bilgi yetersizliği örnekleri eğitim verisinin yalnızca %6'sı |
| Yanlış öncülü onaylama | 3 | Eğitimde sorudaki yanlış varsayımı düzelten örnek yok |

- **Kendinden emin yanlışlar.** Uydurma oranı S1'den yüksek (%54'e %44): model kısa ve kesin bir dille konuşuyor,
  yanlış bilgiyi de aynı güvenle veriyor. Örneğin "Hash tablosunda çakışma ne demek, nasıl çözülür?" sorusunda
  çakışmayı aynı anahtarın farklı hash değerleri alması diye tanımlıyor ve var olmayan çözüm yöntemleri sayıyor. Doğrusu:
  çakışma, farklı anahtarların aynı indekse düşmesidir; zincirleme ya da açık adreslemeyle çözülür.
- **Kod hata ayıklama zayıf.** Hata bulma sorularında S1'den belirgin şekilde kötü (1,87'ye 2,87).
- **Yanlış varsayımları onaylayabilir.** "Merge sort yerinde sıralar, değil mi?" gibi yanlış bir iddiayla gelen
  soruda iddiayı düzeltmek yerine onaylayabiliyor.
- **Uzman yerine geçmez.** Cevaplar ders kitabıyla ya da öğretim elemanıyla kontrol edilmeden kullanılmamalı.

## Lisans

Başlangıç modeli Qwen3-1.7B-Base Apache 2.0 lisanslıdır. CPT ve SFT verisi açık lisanslı kaynaklardan gelir ya da
onlardan türetildi: CC BY 4.0 (PALNI, Erickson), CC BY 2.5 CA (Morin), MIT (TheAlgorithms/Python) ve CC BY-SA 4.0
(Vikipedi; Instruction Dataset örneklerinin %67'sini Vikipedi metinlerinden ürettim). Ticari olmayan kullanım (NC)
kısıtı taşıyan kaynak yok. Instruction örneklerini Google Gemini API ile ürettim; üretimde API'nin kullanım koşulları
geçerliydi. Modeli akademik bir ders projesi için hazırladım ve gizli depoda paylaşıyorum. Herkese açık yapılırsa,
CC BY-SA 4.0 içeriğin atıf ve "aynı lisansla paylaş" koşulları göz önünde bulundurulmalı.

## Sürüm geçmişi ve hazırlayanlar

- **v1.0** (16.12.2026): SFT eğitimi ve merge. Kör puanlama 17.12.2026, hata analizi 18.12.2026.

Hazırlayan: Sedef Gizem Orulluoğlu, Süleyman Demirel Üniversitesi, Bilgisayar Mühendisliği Bölümü.
Danışman: Asım Sinan Yüksel.

Kod, veri kartları, değerlendirme seti, cevaplar, puanlar ve deney günlüğü: [github.com/SGizem/DSA-DataSet](https://github.com/SGizem/DSA-DataSet)

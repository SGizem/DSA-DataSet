---
language:
- tr
- en
license: apache-2.0
base_model: Qwen/Qwen3-1.7B-Base
base_model_relation: finetune
library_name: transformers
pipeline_tag: text-generation
tags:
- data-structures
- algorithms
- continued-pretraining
- lora
---

# DSA Domain Base v1.0

## Özet

Veri Yapıları ve Algoritmalar alanına uyarlanmış bir base (temel) dil modeli. Qwen3-1.7B-Base üzerine, alanın ders
kitabı, Vikipedi ve kod metinleriyle sürekli ön eğitim (continued pretraining, CPT) yaparak elde ettim. LoRA
adapter'ını modelle birleştirdim (merge), bu depodaki model tek başına yüklenebilir. Bu model bir sohbet asistanı
değildir; soru cevaplayan sürümünü, [DSA Domain Assistant v1.0](https://huggingface.co/sgizem-dsa/dsa-domain-assistant-v1.0)
bu modelin üzerine eğittim.

## Kullanım amacı

- **Kimin için, ne için:** Veri yapıları ve algoritmalar alanında soru cevaplayan bir model geliştirmek
  isteyenler için başlangıç modeli. Supervised fine-tuning'e (SFT) başlangıç noktası olarak ya da alan metni
  üzerinde perplexity karşılaştırmaları için kullanılabilir.
- **Kapsam içi:** Lisans düzeyindeki veri yapıları ve algoritmalar konuları: diziler ve listeler, yığıt ve kuyruk,
  hash tabloları, ağaçlar, graflar, sıralama ve arama, karmaşıklık analizi, özyineleme ve dinamik programlama.
- **Kapsam dışı:** Soru cevaplama ve sohbet (model talimat izlemeyi öğrenmedi, metni devam ettirir); dersin
  dışındaki bilgisayar bilimi konuları ve alan dışı konular; doğruluğu önemli her türlü karar.

## Eğitim

| | |
| --- | --- |
| Başlangıç modeli | [Qwen/Qwen3-1.7B-Base](https://huggingface.co/Qwen/Qwen3-1.7B-Base) (revision `ea980cb`) |
| Yöntem | CPT, LoRA (r = 32, alpha = 32, bütün doğrusal katmanlar), sonra merge; float16 kaydedildi |
| Alan verisi | DSA Domain Corpus v1.0 eğitim kümesi: 470 doküman, 1.199.337 token (%89 İngilizce, %7 kod, %4 Türkçe) |
| Genel veri (replay) | Türkçe Vikipedi'den 61 makale, 133.811 token (toplamın %10'u); unutmayı önlemek için |
| Toplam | 1.024 token'lık 1.303 blok = 1.334.272 token, 1 epoch, 82 adım |
| Temel ayarlar | learning rate 1e-4 (cosine, warmup %3), batch 4 × gradient accumulation 4 = 16, sequence length 1.024, fp16, gradient checkpointing |
| Doğrulama | Corpus doğrulama kümesi (58 doküman, 177.085 token), 10 adımda bir |
| Donanım ve süre | Google Colab, NVIDIA T4, 30,5 dakika |
| Kütüphaneler | transformers 5.22.1, trl 1.17.1, peft 0.21.2 |

Alan verisi açık lisanslı kaynaklardan: Open Data Structures (Pat Morin), An Open Guide to Data Structures and
Algorithms (PALNI), Algorithms (Jeff Erickson), TheAlgorithms/Python ve elle seçilmiş İngilizce ve Türkçe Vikipedi
maddeleri. Değerlendirmede kullanılan corpus test dokümanları ve genel test makaleleri eğitime girmedi.

Doğrulama loss'u eğitim boyunca her ölçümde düştü (1,6345 → 1,6136) ve sonda düzleşti; ezberleme ya da öğrenmeme
belirtisi yok. Loss eğrisi ve ayrıntılar GitHub deposunda.

## Değerlendirme

Aynı metinlerle ve aynı ayarlarla, başlangıç modeliyle (S0) karşılaştırdım:

| Sistem | Alan perplexity | Genel perplexity | TurkishMMLU |
| --- | --- | --- | --- |
| S0 Qwen3-1.7B-Base | 5,76 | 9,69 | %47,2 |
| **S2 DSA Domain Base v1.0** | **5,59** | **9,54** | **%46,9** |

- **Alan perplexity'si:** DSA Domain Corpus v1.0 test kümesinde ölçtüm (model bu metinleri eğitimde görmedi). %3,0 düştü.
- **Genel perplexity:** Eğitime girmeyen 300 Türkçe Vikipedi makalesinde ölçtüm. Artmadı, %1,5 düştü; genel
  Türkçede unutma görmedim.
- **TurkishMMLU:** lm-evaluation-harness, Türk lise müfredatından dokuz ders, her dersten 100 soru, 5 örnekli
  (5-shot); dokuz dersin doğruluk ortalaması. 0,33 puan geriledi; bu, ölçüm gürültüsü içinde.

## Bilinen problemler ve sınırlılıklar

- **Kazanç küçük.** Alan corpus'u 1,2 milyon token; alan perplexity'si yalnızca %3 düştü. Modelin alan bilgisi
  büyük ölçüde Qwen3-1.7B-Base'den geliyor.
- **Corpus çoğunlukla İngilizce.** Açık lisanslı, ders düzeyinde Türkçe kaynak bulamadığım için alan metninin
  yalnızca %4'ü Türkçe. Türkçe alan terimlerinde zayıflık beklenmeli.
- **Base model.** Soruya cevap vermek yerine metni devam ettirir; cümle tamamlama denemelerinde aynı ifadeyi
  tekrarladığını ve hatalı ayrıntı ürettiğini gördüm.
- **Uzman yerine geçmez.** Ürettiği metin hatalı olabilir; ders kitabı ya da öğretim elemanının yerine kullanılmamalı.

## Lisans

Başlangıç modeli Qwen3-1.7B-Base Apache 2.0 lisanslıdır. Eğitim verisi açık lisanslı kaynaklardan gelir: CC BY 4.0
(PALNI, Erickson), CC BY 2.5 CA (Morin), MIT (TheAlgorithms/Python) ve CC BY-SA 4.0 (Vikipedi). Ticari olmayan
kullanım (NC) kısıtı taşıyan kaynak yok. Modeli akademik bir ders projesi için hazırladım ve gizli depoda paylaşıyorum.
Herkese açık yapılırsa, Vikipedi'den gelen CC BY-SA 4.0 içeriğin atıf ve "aynı lisansla paylaş" koşulları göz önünde
bulundurulmalı.

## Sürüm geçmişi ve hazırlayanlar

- **v1.0** (16.12.2026): CPT eğitimi ve merge. Değerlendirme 16.12.2026.

Hazırlayan: Sedef Gizem Orulluoğlu, Süleyman Demirel Üniversitesi, Bilgisayar Mühendisliği Bölümü.
Danışman: Asım Sinan Yüksel.

Kod, veri kartları, değerlendirme dosyaları ve deney günlüğü: [github.com/SGizem/DSA-DataSet](https://github.com/SGizem/DSA-DataSet)

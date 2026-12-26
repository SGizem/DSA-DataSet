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

Veri Yapıları ve Algoritmalar alanına uyarlanmış bir base (temel) dil modeli. Qwen3-1.7B-Base üzerine, alanın
soru-cevap forumu, ders kitabı, Vikipedi ve kod metinleriyle sürekli ön eğitim (continued pretraining, CPT) yaparak
elde ettim. LoRA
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
| Alan verisi | DSA Domain Corpus v2.0 eğitim kümesi: 10.958 doküman, 8.568.754 token (%86 İngilizce, %13 kod, %1 Türkçe) |
| Genel veri (replay) | Türkçe Vikipedi'den 471 makale, 954.097 token (toplamın %10'u); unutmayı önlemek için |
| Toplam | 1.024 token'lık 9.318 blok = 9.541.632 token, 1 epoch, 583 adım |
| Temel ayarlar | learning rate 1e-4 (cosine, warmup %3), batch 4 × gradient accumulation 4 = 16, sequence length 1.024, fp16, gradient checkpointing |
| Doğrulama | Corpus doğrulama kümesinin ilk 300 dokümanı (355.768 token); eğitimden önce ve 200 adımda bir |
| Donanım ve süre | Google Colab, NVIDIA T4, 155,2 dakika |
| Kütüphaneler | transformers 5.22.1, trl 1.17.1, peft 0.21.2 |

Alan verisi açık lisanslı kaynaklardan (token payı): Computer Science Stack Exchange soru ve cevapları (%67),
İngilizce ve Türkçe Vikipedi maddeleri (%12), TheAlgorithms depolarının Python, Java, C++, Go ve Rust kodu (%13), ders
kitapları (%8): Open Data Structures (Pat Morin), An Open Guide to Data Structures and Algorithms (PALNI), Algorithms
(Jeff Erickson), OpenDSA, cp-algorithms, Wikibooks. Değerlendirmede kullanılan corpus test dokümanları ve genel test
makaleleri eğitime girmedi.

Doğrulama loss'u eğitim boyunca her ölçümde düştü (1,7200 → 1,6673; perplexity 5,58 → 5,30) ve sonda düzleşti;
ezberleme ya da öğrenmeme belirtisi yok. Loss eğrisi ve ayrıntılar GitHub deposunda.

## Değerlendirme

Aynı metinlerle ve aynı ayarlarla, başlangıç modeliyle (S0) karşılaştırdım:

| Sistem | Alan perplexity | Genel perplexity | TurkishMMLU |
| --- | --- | --- | --- |
| S0 Qwen3-1.7B-Base | 6,49 | 9,69 | %47,2 |
| **S2 DSA Domain Base v1.0** | **6,11** | **9,20** | **%47,2** |

- **Alan perplexity'si:** DSA Domain Corpus v2.0 test kümesinin ilk 300 dokümanında ölçtüm (model bu metinleri
  eğitimde görmedi). %5,9 düştü.
- **Genel perplexity:** Eğitime girmeyen 300 Türkçe Vikipedi makalesinde ölçtüm. Artmadı, %5,1 düştü; genel
  Türkçede unutma görmedim.
- **TurkishMMLU:** lm-evaluation-harness, Türk lise müfredatından dokuz ders, her dersten 100 soru, 5 örnekli
  (5-shot); dokuz dersin doğruluk ortalaması. Değişmedi (iki model de 900 sorunun 425'i); derslere göre değişimler
  −2 ile +5 puan arasında.

## Bilinen problemler ve sınırlılıklar

- **Kazanç sınırlı.** Alan corpus'u 8,6 milyon token; alan perplexity'si %5,9 düştü (1,2 milyon token'lık ilk
  eğitimde %3,0). Test metinlerinin çoğu Stack Exchange başlıkları; Qwen3-1.7B-Base bu tür metni zaten iyi tahmin
  ediyor. Modelin alan bilgisi büyük ölçüde başlangıç modelinden geliyor.
- **Corpus çoğunlukla İngilizce.** Açık lisanslı, ders düzeyinde Türkçe kaynak bulamadığım için alan metninin
  yalnızca %0,8'i Türkçe. Türkçe alan terimlerinde zayıflık beklenmeli.
- **Base model.** Soruya cevap vermek yerine metni devam ettirir; cümle tamamlama denemelerinde aynı ifadeyi
  tekrarladığını ve hatalı ayrıntı ürettiğini gördüm.
- **Uzman yerine geçmez.** Ürettiği metin hatalı olabilir; ders kitabı ya da öğretim elemanının yerine kullanılmamalı.

## Lisans

Başlangıç modeli Qwen3-1.7B-Base Apache 2.0 lisanslıdır. Eğitim verisi açık lisanslı kaynaklardan gelir: CC BY 4.0
(PALNI, Erickson), CC BY 2.5 CA (Morin), MIT (TheAlgorithms, OpenDSA), CC BY-SA 4.0 (Vikipedi, Wikibooks,
cp-algorithms) ve CC BY-SA 3.0 / 4.0 (Stack Exchange, gönderi tarihine göre). Ticari olmayan kullanım (NC) kısıtı
taşıyan kaynak yok. Modeli akademik bir ders projesi için hazırladım ve gizli depoda paylaşıyorum. Herkese açık
yapılırsa, CC BY-SA içeriğin atıf ve "aynı lisansla paylaş" koşulları göz önünde bulundurulmalı.

## Sürüm geçmişi ve hazırlayanlar

- **v1.0** (16.12.2026): Domain Corpus v1.0 ile CPT eğitimi ve merge.
- **v1.0, Corpus v2.0 ile** (25.12.2026): Domain Corpus v2.0 ile CPT'yi aynı ayarlarla tekrarladım; değerlendirme
  25.12.2026. Bu sayfadaki bütün rakamlar bu eğitime ait; önceki model deponun commit geçmişinde.

Hazırlayan: Sedef Gizem Orulluoğlu, Süleyman Demirel Üniversitesi, Bilgisayar Mühendisliği Bölümü.
Danışman: Asım Sinan Yüksel.

Kod, veri kartları, değerlendirme dosyaları ve deney günlüğü: [github.com/SGizem/DSA-DataSet](https://github.com/SGizem/DSA-DataSet)

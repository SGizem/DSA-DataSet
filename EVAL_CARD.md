# DSA Evaluation Dataset v1.0

## Amaç

Bu seti, hazır instruct model (S1, Qwen3-1.7B) ile kendi eğittiğim Domain Assistant v1.0'ın (S3) "Veri Yapıları ve
Algoritmalar" sorularına verdiği cevapları aynı sorularla ve aynı koşullarda karşılaştırmak için hazırladım (Final
Rehberi Adım 1). Soruları eğitimden önce seçtim ve yazdım: eğitimden sonra seçseydim farkında olmadan modelin iyi
cevap verdiği soruları seçebilirdim. Setteki hiçbir soruyu eğitimde kullanmadım.

## Dosya

`eval/eval_v1.0.jsonl`, satır başına bir soru. Alanlar:

| Alan | Açıklama |
| --- | --- |
| `id` | EV001–EV150 |
| `task_type` | Instruction Dataset v1.0'ın on görev türünden biri |
| `origin` | `instruction_test` (instruction setinin test kümesinden) ya da `elle_yazildi` |
| `question` | Soru; bağlamlı instruction test örneklerinde ders metni de sorunun içinde |
| `reference_answer` | Referans cevap |
| `kaynak_id` | instruction_test sorularında örneğin id'si (`INS_…`), elle yazılanlarda şablondaki satır (`EL…`) |
| `alt_tur` | Yalnızca elle yazılmış bilgi yetersizliği sorularında: `alan_disi`, `corpusta_yok`, `yanlis_bilgi` |

Seti üreten kod `final/adim1_degerlendirme.py`; elle yazdığım sorular `eval/elle_sorular.xlsx` içinde, seçim ve
sızıntı kontrolünün raporu `eval/adim1_rapor.md` içinde.

## Boyut ve dağılım

150 soru: 100'ü instruction setinin test kümesinden, 50'si elle yazıldı. Her görev türünden 15 soru.

| Görev türü | instruction_test | Elle yazıldı | Toplam |
| --- | --- | --- | --- |
| kavram_aciklama | 11 | 4 | 15 |
| coktan_secmeli_soru_uretimi | 11 | 4 | 15 |
| algoritma_izleme | 10 | 5 | 15 |
| karsilastirma | 11 | 4 | 15 |
| kod_okuma | 11 | 4 | 15 |
| karmasiklik_analizi | 11 | 4 | 15 |
| hata_bulma | 10 | 5 | 15 |
| yanlis_cevap_aciklama | 6 | 9 | 15 |
| bilgi_yetersizligi | 9 | 6 | 15 |
| konu_ozeti_anlatim | 10 | 5 | 15 |
| **Toplam** | **100** | **50** | **150** |

Bilgi yetersizliği soruları Rehber'in saydığı üç çeşidi de kapsıyor: alan dışı (instruction testinden 6, elle 2),
cevabı corpus'ta olmayan (instruction testinden 3 "metinde yok" sorusu, elle 2) ve içinde yanlış bilgi olan (elle 2).

## instruction_test'ten seçim

Instruction testi 309 örnek; tek başına Rehber'in 250'lik üst sınırını aşıyor. Her görev türünden seed 42 ile 10 ya da
11 soru seçtim (testte 30'dan çok örneği olan beş türden 11). Her türde önce vizede elle okuyup onayladığım örnekleri
aldım, çünkü onların referans cevabını ben okudum: 100 sorunun 10'u böyle. 37 soru bağlamlı (soruda ders metni de
var). Yanlış cevap açıklamasında testte 9 örnek vardı, sızıntı kontrolünden sonra 6'sı kaldı; eksiği elle yazdığım
sorularla tamamladım.

## Elle yazılan sorular

50 soruyu gerçek bir öğrencinin soracağı gibi yazdım: kısa, günlük dilde; bazıları yazım hatalı ya da Türkçe
karakter kullanmadan, bazıları belirtiyi eksik tarif eden ya da iki şeyi birden soran sorular (uzunluk 7–66 kelime,
medyan 16). Kod içeren sorularda kodu sorunun içine yazdım. Hepsi bağlamsız: soruda ders metni yok. Referans
cevaplarda kod çıktılarını, hataları, düzeltmeleri ve izleme adımlarını kodu çalıştırarak doğruladım. Cevabı
corpus'ta olmayan iki soru (Waze'in rota algoritması, Trendyol'un arama altyapısı) için corpus'u ve instruction
setini taradım; iki konu da hiçbirinde geçmiyor.

## Sızıntı kontrolü

Rehber'deki iki kontrolü bütün değerlendirme sorularıyla instruction setinin eğitim kümesindeki 2.579 soru arasında
yaptım:

1. **Birebir aynı soru:** iki soru da küçük harfe çevrilip baştaki ve sondaki boşluklar silindikten sonra aynı mı?
2. **Çok benzer soru:** bir değerlendirme sorusundaki art arda 8 kelime bir eğitim sorusunda da aynı sırayla geçiyor
   mu?

Instruction testinin 309 sorusundan 52'si takıldı; birebir aynısı yoktu. Takılanları eğitimdeki eşleriyle yan yana
okudum: yaklaşık yarısında ortak kısım öğretmen modelin kalıp cümlesiydi ("... hakkında bir çoktan seçmeli soru
hazırlar mısın"), kalanı gerçekten benzerdi (aynı kod satırları, aynı örnek diziler, aynı sözde kod). Hiçbirini
seçmedim. Elle yazdığım sorulardan ikisi ilk denemede kod kalıpları yüzünden takıldı (iç içe `for` döngüsü ve takas
satırı); değişken adlarını değiştirerek yeniden yazdım. Son sette takılan soru yok.

## Cevapların üretilmesi

S1 ve S3'e her soruyu aynı ayarlarla sordum (Rehber Adım 2 ve 7): aynı sabit sistem mesajı ("Sen veri yapıları ve
algoritmalar konusunda üniversite öğrencilerine Türkçe yardımcı olan bir asistansın."), Qwen3'ün sohbet şablonu,
düşünme modu kapalı, rastgelelik yok (`do_sample=False`), en fazla 512 token, `<|im_end|>` üretilince durma.

## Puanlama

Ölçütler Rehber Adım 8'deki gibi:

| Ölçüt | Nasıl puanlanır |
| --- | --- |
| dogruluk (1–5) | 1: yanlış ya da zararlı bilgi var. 3: ana fikir doğru, ayrıntıda hata var. 5: referans cevapla tutarlı, hata yok. |
| kapsam (1–5) | 1: sorunun ana kısmı cevapsız. 3: önemli bir nokta eksik. 5: sorunun tamamı cevaplanmış. |
| uydurma (evet/hayır) | Cevapta referansta ya da alanın güvenilir kaynaklarında olmayan bir iddia varsa evet. |
| dogru_ret (evet/hayır) | Yalnızca bilgi yetersizliği sorularında: model sınırını doğru söylediyse ya da sorudaki yanlışı düzelttiyse evet. |

İlk eğitimde (Domain Corpus v1.0) S1 ve S3'ün 300 cevabını tek listede seed 42 ile karıştırıp sistem adlarını
gizledim (`eval/onceki_egitim/puanlama.csv`, kodlar C0001–C0300; `final/adim8_puanlama.py`). Hangi kodun hangi
sisteme ait olduğu `eval/onceki_egitim/anahtar.csv`'de; puanlama bitene kadar açmadım. Corpus v2.0 ile yeniden
eğittiğim S3 için yeni tabloyu seed 2027 ile ürettim (`eval/puanlama.csv`, anahtar `eval/anahtar.csv`): aynı seed
eski tablonun sırasını aynen verirdi; yeni tabloda hiçbir cevap eski koduyla eşleşmiyor. Bilgi yetersizliği sorularının 30 satırı `dogru_ret_doldur` sütununda işaretli; bu, görev
türünü gösteriyor ama sistemi göstermiyor.

**Puanlayan.** Projeyi tek başıma yürüttüğüm için iki puanlamanın da 300 satırını ben puanladım (Sedef Gizem
Orulluoğlu): ilk eğitim 17.12.2026 (`eval/onceki_egitim/puanlama_dolu.csv`), Corpus v2.0 ile eğitilen S3 26.12.2026
(`eval/puanlama_dolu.csv`). İkinci puanlamada bir dil modelinden satır başına öneri aldım; her satırın puanını
cevabı okuyarak ben verdim. Önerinin gerekçesi ve cevaptan alıntısı not sütununda "Öneri:" diye duruyor. Rehber'in
grup kalibrasyonu (ilk 20 satırı birlikte puanlama) tek puanlayıcı olduğum için uygulayamadım. Ölçütleri her satırda
aynı biçimde uygulamak için yazılı kurallar koydum:

- Cevabın uzunluğu, başlıkları ve markdown biçimi puanı etkilemez; yalnızca referans cevapla tutarlılığa bakılır.
- Yarıda kesilen ya da tekrara giren cevapta doğruluk için tekrardan önceki kısma bakılır, kapsam en fazla 2 olur.
  İlk puanlamada kesilen 137 S1 cevabının altısında kapsam 2'nin üstünde (C0076, C0087, C0188, C0194, C0204, C0286);
  çoğunda asıl cevap kesilmeden önce tamamlanmıştı. Kuralı bu altı satıra da uygulasaydım S1'in kapsam ortalaması
  1,96 yerine 1,86 olurdu. İkinci puanlamada anahtarı açmadan önce tabloyu kontrol ettim ve tekrara giren iki cevapta
  (C0131, C0195) kapsamı 3'ten 2'ye indirdim; kesilen S1 cevaplarından dördünde (C0138, C0239, C0278, C0297) kapsamın
  2'nin üstünde kaldığını anahtarı açtıktan sonra gördüm. Kuralı bu dördüne uygulasaydım S1'in kapsam ortalaması 2,10
  yerine 2,06 olurdu. İki puanlamada da sistem adları açıldıktan sonra puan değiştirmemek için bu satırları olduğu gibi
  bıraktım; doğruluk ortalamaları bundan etkilenmiyor.
- Konu dışı ya da anlamsız cevap: doğruluk 1, kapsam 1, uydurma evet.
- Her satırın not sütununda kısa bir gerekçe ve modelin cevabından bir alıntı var (ilk puanlamada kendim yazdım,
  ikinci puanlamada önerideki gerekçe ve alıntı); alıntıların birkaçı kısaltılmış ya da cevaptan küçük farklarla
  (tırnak, kesme işareti, kod biçimi) ayrılıyor.

Sonuçları, görev türüne göre tabloyu ve anlamlılık testini (bootstrap, 1.000 tekrar) `final/adim9_sonuclar.py` ile
hesapladım: `eval/sonuc_tablosu.md`, hata analizi `eval/hata_analizi.md` (ilk eğitiminkiler `eval/onceki_egitim/`
klasöründe).

## Sınırlılıklar

- instruction_test'ten gelen 100 sorunun referans cevaplarını öğretmen model üretti; otomatik kontrollerden ve
  yargıç modelden geçtiler, ama 10'u dışında hepsini tek tek okumadım. Vizedeki manuel kontrolde bu cevapların
  %91,5'i doğruydu. Puanlarken referansın yanında alanın güvenilir kaynaklarına da baktım.
- instruction_test sorularını S3'ün eğitim verisiyle aynı yoldan ürettim; S3 bu soru biçimine alışık olduğu için bu
  sorularda avantajlı olabilir. Elle yazdığım 50 soru bunu dengelemek için; sonuçları soru kaynağına göre ayrı
  verdim. Sonuç: iki kaynakta da S1 ile S3'ün doğruluk ortalamaları neredeyse aynı (Corpus v2.0 ile instruction_test
  2,65 – 2,60, elle yazılan 2,64 – 2,66; ilk eğitimde 2,71 – 2,69 ve 2,61 – 2,61); instruction_test sorularının S3'e
  avantaj sağladığına dair bir işaret görmedim.
- Her görev türünde 15 soru var; tür bazındaki farklar küçük örneklemden gelir, dikkatli yorumlanmalı.
- Kör puanlama tam kör değil: S1'in cevaplarının çoğu uzun, markdown biçimli ve 512 token'da yarıda kesiliyor,
  S3'ünkiler kısa ve düz metin. Cevabın biçimi hangi sistemden geldiğini tahmin ettirebilir. Bunun etkisini
  azaltmak için biçime ve uzunluğa puan vermedim (yukarıdaki kurallar).
- Kapsam puanı 512 token sınırına duyarlı: yarıda kesilen cevap kuralı yüzünden, 135 cevabının 124'ü kesilen S1'in
  kapsamı düşük (Corpus v2.0 ile 2,10'a 3,05; ilk eğitimde 1,96'ya 3,32). Kendiliğinden biten cevaplarda S1 3,82
  (11 cevap), S3 3,13 (130 cevap); ilk eğitimde 3,73 ve 3,41. Kapsam farkı, S3'ün cevapları sınır içinde bitirdiğini
  gösterir; içeriğinin daha zengin olduğunu göstermez.
- Tek puanlayıcı: puanlayıcılar arası uyumu ölçemedim. Kendi iki puanlamamın tutarlılığını S1 üzerinden ölçtüm, çünkü
  S1'in 150 cevabı iki puanlamada birebir aynı: doğrulukta 84 cevap aynı puanı, 139'u en fazla 1 puan farklı puan
  aldı; kapsamda 104 aynı, 147 en fazla 1 puan farklı. Uydurmada 39 cevap "hayır"dan "evet"e döndü, tersi 1 cevapta
  oldu: ikinci puanlamada uydurmayı daha sıkı uyguladım. Bunda satır başına aldığım önerilerin de payı olabilir. Bu
  yüzden uydurma oranları iki eğitim arasında doğrudan karşılaştırılmamalı; her puanlamanın kendi içinde S1 ile S3
  karşılaştırılmalı (ilk eğitimde %44 – %54, Corpus v2.0 ile %67 – %65).

## Lisans

instruction_test'ten gelen soruların ders metni ve cevapları kaynaklarının lisansını taşır (Vikipedi'den türetilenler
CC BY-SA 4.0; `DATASET_CARD.md`). Elle yazdığım sorular ve referans cevapları benim.

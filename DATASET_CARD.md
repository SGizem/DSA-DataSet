# DSA Domain Corpus v2.0

## Amaç

Bu veri setini, lisans düzeyindeki "Veri Yapıları ve Algoritmalar" dersi için Türkçe soru cevaplayan bir dil
modelinin continued pretraining (CPT) aşamasında kullanılmak üzere hazırladım. Genel amaçlı bir corpus
değildir. Modelin Türkçe cevap vermeyi öğrenmesi ayrı bir veri setiyle (Instruction Dataset v1.0,
`INSTRUCTION_CARD.md`) sağlanıyor; bu corpus alanın kavramlarını, algoritmalarını ve kodunu taşıyor.

v1.0 vize teslimiydi (586 doküman, 1,5 milyon token). Final döneminde danışmanım CPT için bu miktarın çok az
olduğunu söyledi; v2.0'da corpus'u aynı kapsam ve aynı pipeline ile yeni kaynaklardan genişlettim (13.698 doküman,
10,7 milyon token). v1.0'ın 586 dokümanı v2.0'da aynı kümelerde duruyor (ayrıntı: "Veri ayrımı").

## Kapsam

Kapsam içi: diziler ve bağlı listeler, yığıt (stack) ve kuyruk, hash tabloları, ağaçlar (ikili arama ağacı,
AVL, kırmızı-siyah, yığın (heap), trie), graflar ve graf algoritmaları, sıralama ve arama, karmaşıklık
analizi, özyineleme ve dinamik programlama, algoritma paradigmaları.

Kapsam dışı: işletim sistemleri, veritabanı iç yapısı, bilgisayar ağları, kriptografi, ileri algoritma
teorisi (NP-tamlık ispatları gibi), sayısal lineer cebir.

v1.0'da bu sınırı kaynak seçerken uyguladım; ders kitaplarının akış (max-flow) ve NP-zorluk bölümlerini almadım.
v2.0'daki kaynaklar çok daha büyük ve karışık olduğu için sınırı yazılı kurallara döktüm ve her kaynağa aynı
kuralları uyguladım. Kapsam dışı saydığım konular: yukarıdaki altı başlık; akış ve eşleştirme (vizede de
alınmadı); NP-tamlık, indirgeme, yaklaşım algoritmaları, hesaplanabilirlik, otomata ve biçimsel diller; paralel,
eşzamanlı ve dağıtık algoritmalar; hesaplamalı geometri ve bilgisayar grafiği; makine öğrenmesi ve yapay zekâ
planlama; derleyici ve programlama dili kuramı; sayı kuramı; metasezgisel optimizasyon; başka bilim dallarının
(biyoloji, finans, ekonomi) uygulamaları.

## Veri kaynakları

| Kaynak | Tür | Dil | Ham doküman | Final doküman | Lisans |
| --- | --- | --- | --- | --- | --- |
| İngilizce Vikipedi (elle seçilmiş maddeler) | HTML | en | 405 | 397 | CC BY-SA 4.0 |
| TheAlgorithms/Python | Kod (Git) | Python | 100 | 100 | MIT |
| Türkçe Vikipedi (elle seçilmiş maddeler) | HTML | tr | 69 | 54 | CC BY-SA 4.0 |
| Open Data Structures — Pat Morin (bölüm bölüm) | PDF | en | 14 | 14 | CC BY 2.5 CA |
| An Open Guide to Data Structures and Algorithms — PALNI | HTML | en | 11 | 11 | CC BY 4.0 |
| Algorithms — Jeff Erickson (bölüm bölüm) | PDF | en | 10 | 10 | CC BY 4.0 |
| *v2.0'da eklenenler* | | | | | |
| Computer Science Stack Exchange (soru + cevaplar) | Veri arşivi | en | 12.479 | 11.287 | CC BY-SA 3.0 / 4.0 |
| İngilizce Vikipedi, genişletme (başlık başlık seçilmiş) | HTML | en | 244 | 199 | CC BY-SA 4.0 |
| Türkçe Vikipedi, genişletme (başlık başlık seçilmiş) | HTML | tr | 24 | 20 | CC BY-SA 4.0 |
| TheAlgorithms/Python, genişletme | Kod (Git) | Python | 446 | 351 | MIT |
| TheAlgorithms/Java | Kod (Git) | Java | 450 | 450 | MIT |
| TheAlgorithms/C-Plus-Plus | Kod (Git) | C++ | 214 | 214 | MIT |
| TheAlgorithms/Go | Kod (Git) | Go | 231 | 220 | MIT |
| TheAlgorithms/Rust | Kod (Git) | Rust | 187 | 177 | MIT |
| OpenDSA — CS3 Data Structures & Algorithms (modül modül) | HTML | en | 103 | 99 | MIT |
| cp-algorithms — Algorithms for Competitive Programming | HTML | en | 78 | 76 | CC BY-SA 4.0 |
| Wikibooks — Data Structures ve Algorithms (bölüm bölüm) | HTML | en | 20 | 19 | CC BY-SA 4.0 |
| **Toplam** | | | **15.085** | **13.698** | |

Ders kitaplarını bölüm bölüm ayrı doküman olarak aldım: tek bir kitap tek doküman olsaydı split'te
tamamen bir kümeye düşerdi. v1.0'da Vikipedi maddelerini kategori sayfalarından aday çıkarıp tek tek açarak
seçtim (Türkçe: 121 adaydan 69). Kod dosyalarını beş dizinden seed'li rastgele 100 dosyayla sınırladım ki
corpus'un çoğunluğu kod olmasın. Seçim gerekçeleri `config/sources.csv` ve `experiments.md` içinde.

### v2.0 genişletmesinde kaynak seçimi

- **Computer Science Stack Exchange.** Sitenin herkese açık veri arşivini (archive.org, Nisan 2024) bir kez
  indirdim; ham arşiv `data/raw/` altında değişmeden duruyor. Bir soruyu, alanla ilgili 66 etiketten en az birini
  taşıyorsa ve kapsam dışı 56 etiketten (NP-tamlık, indirgeme, otomata, kriptografi, akış, eşleştirme, geometri,
  makine öğrenmesi ...) hiçbirini taşımıyorsa aldım (`config/config.yaml`, `stackexchange`). Kalite süzgeci olarak
  topluluk oyunu kullandım: puanı eksi olmayan soru; puanı en az 1 olan cevap ya da soranın kabul ettiği cevap; soru
  başına en çok 3 cevap (önce kabul edilen, sonra puana göre). Kapsam dışı etiket kuralı 3.883 başlığı eledi.
  Her doküman bir başlık: soru, ardından seçilen cevaplar. Seçilen 12.479 sorunun kimlikleri
  `data/raw/cs_stackexchange/_stackexchange_source.json` içinde, böylece aynı seçim yeniden üretilebilir.
  Manuel kontrolün 1. turunda Stack Exchange örnekleminin 87 başlığından 9'u hâlâ kapsam dışıydı (karmaşıklık
  sınıfları, NP-tamlık, kriptografi, görüntü işleme, geometri, metasezgisel). Seçim kayıtlı olduğu ve değişirse
  başlıklar yeniden numaralanacağı için iki ek kuralı filtre aşamasında uyguluyorum (`config/config.yaml`,
  `filter.stackexchange_exclude_tags` ve `filter.stackexchange_theory`): 20 kapsam dışı etiket daha (P-NP,
  devreler, etkileşimli ispat, kriptografi, görüntü/sinyal işleme, grafik, metasezgiseller, veri madenciliği,
  kümeleme, doğal dil işleme, veritabanı kuramı; 287 başlık) ve `complexity-theory` etiketli sorulardan sorusunda
  bir karmaşıklık sınıfı adı (NP, BPP, PSPACE ...) geçenler (235 başlık). Etiketin kendisi çok geniş: bu etiketi
  taşıyan rastgele 40 başlığın yarısı sıradan zaman karmaşıklığı sorusuydu, bu yüzden etiketin tamamını atmadım.
- **Vikipedi genişletmesi.** Veri yapısı ve algoritma kategori sayfalarından 695 aday çıktı (İngilizce 611,
  Türkçe 84; v1.0'daki maddeler hariç). Her başlık için kapsam tanımına göre karar verildi ve 268'i alındı. Her
  adayın kararı ve gerekçesi `config/wiki_ek_secim.csv` içinde; elenenlerin büyük kısmı araştırma düzeyinde graf
  kuramı (75), derleyici ve otomata (35), makine öğrenmesi (35), hesaplamalı geometri (35) ve ileri algoritma
  teorisi (31). Manuel kontrolün 1. turunda alınan maddelerden 25'inin de kapsam kurallarına uymadığı görüldü
  (eşzamanlı veri yapıları, veritabanı ve uzamsal indeksler, bilgisayar grafiği ve hesaplamalı geometri, PageRank,
  metasezgiseller, bir donanım ve bir olasılık maddesi). Bu maddeler gerekçesiyle filtre aşamasında eleniyor
  (`filter.out_of_scope_urls`); seçim kaydında da işaretli. Ayrıca genel Türkçe test metninde (Final Rehberi
  Adım 2) bulunan "Düğüm (matematik)" maddesi eğitimde görülmesin diye eleniyor (`filter.held_out_urls`).
- **TheAlgorithms (Python, Java, C++, Go, Rust).** MIT lisanslı depoların veri yapısı ve algoritma klasörlerinin
  tamamı. Bu klasörlerin içinde kalan kapsam dışı 74 dosya desenini (md5/sha, max-flow, eşleştirme, SAT, eşzamanlı
  sıralama, geometri, sayı kuramı ...) gerekçesiyle `config/config.yaml` (`code_exclude`) içinde dışladım. Algoritma
  içermeyen paket/modül dizin dosyaları (Rust `mod.rs`, Go `doc.go`; 11 dosya) filtre aşamasında eleniyor
  (`filter.index_code_files`). C ve JavaScript depolarını GPL-3 lisanslı oldukları için almadım.
- **OpenDSA, cp-algorithms, Wikibooks.** Ders kitabı niteliğinde üç açık kaynak. OpenDSA'nın 154 modülünden 103'ünü
  aldım; Java araç eğitimleri, disk ve dosya işleme, işletim sistemi bellek yönetimi ve veritabanı indeksleme
  modüllerini almadım (son ikisi v1.0'da da kapsam dışı elendi). cp-algorithms'in 169 makalesinden 78'ini aldım
  (veri yapıları, dinamik programlama, dizgi, graflar; akış, eşleştirme, geometri, cebir ve sayı kuramı hariç).
  Wikibooks'ta "Data Structures" ve "Algorithms" kitaplarının 20 bölümünü aldım ("Hill Climbing" bölümü Newton
  yöntemi ve ağ akışı anlattığı için filtrede eleniyor); "Algorithm Implementation" kitabını aynı algoritmanın
  onlarca dildeki kodundan oluştuğu için almadım.

**Neden Stack Exchange'in payı yüksek?** Final corpus'un token'larının %66,9'u Stack Exchange'ten geliyor; Vize
Rehberi tek kaynağa yaslanmanın gerekçelendirilmesini istiyor. Açık lisanslı, ders düzeyinde ve bu hacimde
(milyonlarca token) başka bir DSA metni bulamadım: açık ders kitaplarının tamamı (v1.0'daki üç kitap ve v2.0'daki
OpenDSA, cp-algorithms, Wikibooks) birlikte 0,8 milyon token; Vikipedi'nin kapsam içi maddeleri 1,3 milyon token.
Stack Exchange tek bir yazarın değil binlerce kullanıcının metni; sorular öğrencilerin gerçekten takıldığı
noktalardan (karmaşıklık hesabı, özyineleme, graf algoritmaları) geliyor, bu da Türkçe asistanın değerlendirme
setindeki soru türleriyle örtüşüyor. Stack Exchange'in yazım biçimine bağımlılığı azaltmak için ders kitaplarını,
Vikipedi'yi ve kodu ayrı kaynaklar olarak tuttum ve kaynağa göre tabakalı bölme yaptım (her kaynak her kümede var).

**Neden çoğunlukla İngilizce?** Açık lisanslı, ders düzeyinde Türkçe veri yapıları kaynağı bulamadım
(ticari olmayan lisanslı Türkçe ders notları ve lisansı belirsiz kaynaklar dışında). Türkçe içerik
yalnızca Türkçe Vikipedi'den geliyor ve token'ların %0,8'ini oluşturuyor (v1.0'da %3,8; Türkçe Vikipedi'nin kapsam
içi maddeleri az olduğu için genişletmede Türkçe payı düştü). İngilizce metni alan bilgisi için tutuyorum; hedef
dil olan Türkçeyi Instruction Dataset taşıyor. Türkçe Vikipedi ayrıca Türkçe terim karşılıklarının tek açık kaynağı.

## Veri toplama

v1.0'ın dokümanlarını 13 Ekim 2026'da, v2.0'da eklenenleri 25 Aralık 2026'da `scripts/01_download.py` ile
indirdim. HTML kaynaklarında robots.txt kurallarına uydum (Vikipedi ve Wikibooks'ta API yerine normal madde
sayfaları), istekler arasında 2 saniye bekledim, User-Agent'a iletişim bilgisi koydum. Git kaynaklarının commit'ini
ve seçilen dosyaları, Stack Exchange arşivinin SHA-256'sını ve seçilen soruları kaydettim; sonraki çalıştırmalar
aynı dokümanları görür. İndirilen dosyalar `data/raw/` altında değiştirilmeden saklanıyor; her dosyanın HTTP
durumu, boyutu ve SHA-256'sı `reports/download_log.csv` içinde.

## İşleme adımları

- **Extraction:** PDF için PyMuPDF. 24 PDF dokümanında pdfplumber'la karşılaştırdım: ikisi de 24/24
  başarılı; PyMuPDF 7,7 sn'de 12 çevrilemeyen karakter, pdfplumber 58,4 sn'de 590 çevrilemeyen karakter
  verdi ve bazı kelimeleri birbirine yapıştırdı (`reports/engine_comparison.csv`). Taranmış PDF yok, OCR
  gerekmedi. HTML için trafilatura, kod dosyaları olduğu gibi, Stack Exchange gönderilerinin HTML gövdeleri
  BeautifulSoup ile düz metne (kod blokları ayrı satırlarda, liste öğeleri "- " ile). Kitapların fontlarında Unicode
  karşılığı olmayan matematik glifleri ve ligatürleri çözdüm; Vikipedi formüllerini ve üs/indisleri TeX
  gösterimiyle (`2^n`, `log_2`) yazdım. Manuel kontrolde bulduğum hatalardan sonra Vikipedi çıkarımına
  şunları ekledim: kaynak işaretleri (`[1]`, `[citation needed]`) siliniyor; bağlantılı liste öğeleri
  düz metne çevriliyor (trafilatura bağlantı yoğun listeleri atıyordu); renklendirilmiş kod blokları ve
  içinde kod olan düzen tabloları düz metne açılıyor (kayıp ya da girintisi bozuk kod geri geldi); kök
  işareti korunuyor (`O(√n)`); boş telaffuz parantezleri siliniyor. v2.0'da yeni kaynaklarda gördüğüm üç kaybı
  düzelttim: Vikipedi'nin yeni sürümü formülleri yalnızca MathML olarak veriyor (TeX kaynağı yok), bu sayfalardaki
  formüller sessizce siliniyordu; MathML'i aynı TeX gösterimine çeviriyorum (`$O(n\log n)$`, `\frac{n}{2}`).
  cp-algorithms'te blok formüller ve başlıklardaki "¶" işareti, OpenDSA'da sayfa başlığı yerine kitap adı geliyordu.
  Manuel kontrolde iki kayıp daha çıktı: OpenDSA'nın blok formülleri (Sphinx `div.math`, ör. "A useful identity to
  know is:" cümlesinin ardındaki `\[2^{\log n} = n\]`) siliniyordu ve Wikibooks'un "Algorithms" kitabının 9
  sayfasında metnin ilk satırı bölüm gezinme listesiydi ("Top, Chapters: 1, 2, ..., A"); ikisini de düzelttim.
  Extraction'da 2 doküman 200 karakterden kısa çıktığı için elendi.
- **Cleaning:** Unicode NFC (NFKC değil: `O(n²)` bozulmasın), kontrol karakterleri, sayfa numaraları,
  sayfa başlığı/altbilgisi (bölüm numaralı sayfa üstü başlıklar dahil), site menüsü, Vikipedi, Wikibooks ve
  cp-algorithms'te kaynakça bölümleri ve dipnotları, PDF'te parçalanmış şekil hücreleri, satır sonu tireleri, fazla
  boşluk; v2.0'da e-posta adresleri (R10) ve yerel dosya yollarındaki kullanıcı adları (R11; "Kişisel veri" bölümü). Kısa satırları silmedim: `BFS`, `O(n²)`, sözde kod
  satırları bilginin kendisi. Kurallar ve etkiledikleri doküman sayıları `reports/cleaning_rules.md`, 20 önce/sonra
  örneği `reports/cleaning_examples/` içinde. Temizlenen 15.083 doküman 45.710.616 karakterden 43.966.497
  karaktere indi; silinen kısmın çoğu Vikipedi kaynakçaları.
- **Filtering:** 1.032 doküman alan dışı, 244 doküman kısa (500 karakterden, kodda 150 karakterden kısa), 4 doküman
  yanlış dil, 1 doküman bozuk karakter oranı (%15) yüzünden, 1 doküman değerlendirme metniyle çakıştığı için
  (`held_out_eval`) elendi. Alan dışı elemelerin dağılımı: alan skoru eşiği 468 (Stack Exchange 460), Stack
  Exchange'te kapsam dışı etiket 287 ve karmaşıklık sınıfı sorusu 235, kapsam dışı madde listesi 31, içerik içermeyen
  kod dosyası 11. Kısa elenenlerin 205'i Stack Exchange başlığı. Alan skoru eşiğini v1.0'da 50 dokümanı elle
  etiketleyerek kalibre ettim (`reports/calibration_domain_report.md`); v2.0'da aynı eşiği kullandım.
  500 karakter Rehber'deki örnek değer; v1.0'da elenen 17 dokümanı tek tek okuyarak kontrol ettim. Hepsi
  1–5 cümlelik taslak madde (12'si Türkçe Vikipedi, ör. "Kuyruk (veri yapısı)" 411, "Dizi (veri yapısı)" 477
  karakter); 16'sının konusu corpus'ta daha uzun bir dokümanda var (Queue, Array, Depth-first search ...),
  yalnızca "Kirkpatrick–Reisch sort" yok. Eşik keskin bir kalite sınırı değil: hemen üstünde kalan "Sabit
  zaman" (515) da kısa bir madde. Kodda eşiği 150 tuttum çünkü birkaç satırlık bir fonksiyon tam bir algoritma
  olabilir.
- **Deduplication:** Exact duplicate SHA-256 ile, near duplicate MinHash (128 permütasyon, 5 kelimelik
  shingle) + gerçek Jaccard ≥ 0,85 ile. Eşiği 50 çifti elle etiketleyerek ve kontrollü değişiklik deneyiyle (metne
  tek satır eklemek, %5 satır silmek 0,85'i aşıyor; %20 farklı metin aşmıyor) seçtim
  (`reports/calibration_dedup_report.md`). v1.0'da hiç tekrar yoktu. v2.0'da 99 exact ve 4 near duplicate
  elendi; çoğu TheAlgorithms/Python genişletmesinde v1.0'ın aldığı dosyaların kendisi (93). Kopyalardan hangisinin
  kalacağını kaynak önceliği belirliyor (`config/config.yaml`, `source_priority`): v1.0'ın kaynakları önde, böylece
  v1.0'ın dokümanları değişmedi.
- **Kümeler arası alıntı kontrolü (v2.0):** Doküman düzeyindeki tekrar ayıklama, başka bir dokümandan uzun alıntı
  yapan dokümanı yakalamaz (bir Stack Exchange cevabı Vikipedi'nin "Tree rotation" maddesini alıntılıyor). Bu yüzden
  her test ve doğrulama dokümanının 8 kelimelik dizilerinin ne kadarının tek bir train dokümanında geçtiğini ölçtüm:
  hiçbirinde %80'e ulaşmıyor; en yüksek değerler (%50–%78) aynı şablonu paylaşan kardeş kod dosyaları
  (`binary_search.rs` / `binary_search_recursive.rs`, `MinHeap.java` / `MaxHeap.java`). Bunlar ayrı algoritmalar
  olduğu için ayrı doküman olarak kaldı.

Elenen her doküman sebep koduyla `reports/exclusions.csv` içinde (toplam 1.387).

## Format

Dosyalar `data/final/train.jsonl`, `validation.jsonl` ve `test.jsonl`. v2.0, GitHub deposunun Releases sayfasında
`v2.0` sürümüne eklenmiş `DSA-DataSet-v2.0-data.zip` içinde; vizede teslim ettiğim v1.0 `v1.0` sürümündeki
`DSA-DataSet-v1.0-data.zip` içinde. İki zip'te de dosyalar `SHA256SUMS.txt` ile doğrulanabilir.

JSONL, satır başına bir doküman. Alanlar: `document_id`, `title`, `source`, `url`, `license`, `language`,
`document_type` (ders_kitabi / ansiklopedi / kod / soru_cevap), `publication_year`, `subtopic`, `split`,
`char_count`, `word_count`, `token_count`, `text`.

Alanları Rehber §9'daki örnekten aldım ve üç alan ekledim. `license`: Vikipedi ve Stack Exchange kısmının CC BY-SA
koşulu doküman düzeyinde izlenebilsin diye. `split`: dosyadan bağımsız da hangi kümede olduğu görülsün diye.
`word_count`: Rehber kelime sayısını da raporlamayı istiyor. `source`, `url` ve `document_id` her metni
kaynağına bağlıyor: instruction örnekleri `source_document` ile bu kimliğe dönüyor; Stack Exchange dokümanlarında
`url` sorunun sayfası (yazarların atfı orada); ileride RAG'de cevabın kaynağını göstermek için de bu alanlar
gerekiyor. `subtopic` alt konu dağılımını, `language` dil dağılımını çıkarmak için.

## İstatistikler

| Ölçüt | v1.0 | v2.0 |
| --- | --- | --- |
| Final doküman | 586 | 13.698 |
| Dosya boyutu: ham / final (3 JSONL, metadata dahil) | 114,6 MB / 6,6 MB | 216,5 MB / 47,6 MB |
| Toplam karakter | 6.223.372 | 40.888.458 |
| Toplam kelime | 1.028.018 | 6.739.898 |
| Toplam token (Qwen3 tokenizer, `Qwen/Qwen3-4B-Base`) | 1.512.566 | 10.732.812 |
| Train kümesindeki token | 1.199.337 | 8.568.754 |
| Doküman başına token: min / medyan / ortalama / p95 / max | 106 / 1.564 / 2.581,2 / 8.143,5 / 33.370 | 34 / 545,5 / 783,5 / 2.038,3 / 33.370 |
| İngilizce / kod / Türkçe (token) | %89,3 / %7,0 / %3,8 | %86,0 / %13,2 / %0,8 |

v2.0'ın alt konu dağılımı (token): graflar %20,6, karmaşıklık analizi %18,3, ağaçlar %15,9, sıralama ve arama
%13,6, diziler ve listeler %8,9, özyineleme ve DP %8,2, hash tabloları %4,7, algoritma paradigmaları %4,1, yığıt ve
kuyruk %3,5, genel %2,2. Alt konu, başlıktaki terimle (Türkçe ve İngilizce tamlamada asıl ad sonda
olduğu için başlıkta en sonda biten eşleşme), başlıkta yoksa metindeki terim sayımıyla, kod dosyalarında
klasör yoluyla atanıyor (`config/subtopics.yaml`). Stack Exchange başlıklarında alt konu sorunun etiketlerinden
geliyor (`filter.stackexchange_subtopic_tags`, özelden genele sıralı; eşleşen etiket yoksa başlık/gövde yöntemi):
manuel kontrolün 1. turunda başlık/gövde yöntemi 87 Stack Exchange başlığının 11'inde yanlış alt konu vermişti. Ayrıntılı tablolar: `reports/statistics.md`.

## Veri ayrımı

Doküman düzeyinde %80 train, %10 validation, %10 test (10.958 / 1.370 / 1.370 doküman), kaynağa göre tabakalı:
her kaynak, kitaplar dahil, validation ve testte en az bir dokümanla temsil ediliyor. Rehberdeki
%90/5/5 yerine 80/10/10 seçtim çünkü Türkçe doküman az: %5'lik test kümesinde 3 Türkçe madde kalırdı,
%10'lukta 5 kalıyor. Bölme `scripts/06_split.py` içinde seed 42 ile yapılıyor: her kaynakta dokümanlar
kimliklerinin seed'li özetine göre sıralanıyor, baştan test, sonra validation, kalanı train. Bir doküman
eklemek ya da çıkarmak yalnızca sınırdaki bir iki dokümanın kümesini değiştiriyor ve başka kaynakların atamasına
dokunmuyor. Bunu v2.0'da doğruladım: v1.0'ın 586 dokümanının hepsi v2.0'da aynı kümede (470 train, 58
validation, 58 test). Bir dokümanın bütün metni tek kümede; instruction örnekleri de kaynak dokümanının kümesini
alıyor.

v1.0'ın dokümanlarından üçünün (Erickson'un "Introduction" bölümü ve Open Data Structures'ın iki bölümü)
metninde küçük bir fark var: satır sonu tiresi kuralı (R6) bir kelimenin tireli mi tiresiz mi yazılacağına
corpus'taki sıklığa bakarak karar veriyor; corpus büyüyünce "Wellwritten" → "Well-written", "minwise" → "min-wise",
"subheap" → "sub-heap" oldu. Pipeline'ı v2.0'da baştan çalıştırdım (`03_clean --redo`), böylece veri, sıfırdan
yeniden üretmenin çıktısıyla aynı.

**Chunk'lar.** Corpus doküman olarak teslim ediliyor; CPT'de model bir seferde sınırlı sayıda token
(sequence length) gördüğü için uzun dokümanlar parçalara bölünüyor. Final döneminde Rehber'in ayarını
kullandım: dokümanlar uç uca eklenip 1.024 token'lık bloklara bölünüyor (paketleme, `wrapped`). Bölme doküman
düzeyinde yapıldığı ve bloklar ondan sonra oluşturulduğu için bir dokümanın parçaları farklı kümelere düşmüyor.

## Lisans ve kullanım

Bütün kaynaklar açık lisanslı; kaynak bazında lisanslar yukarıdaki tabloda ve her dokümanın `license` alanında.
Vikipedi, Wikibooks, cp-algorithms ve Stack Exchange'ten gelen kısım CC BY-SA olduğundan bu kısmı içeren türetilmiş
veri aynı lisansla paylaşılmalı. Stack Exchange gönderilerinin lisansı gönderi tarihine bağlı: 2 Mayıs 2018'den önce
yazılanlar CC BY-SA 3.0, sonrakiler CC BY-SA 4.0. Her dokümanın `license` alanı başlıktaki sorunun ve alınan
cevapların oluşturulma tarihlerinden yazılıyor: 5.475 başlık CC BY-SA 3.0, 5.558 başlık CC BY-SA 4.0, 254 başlık
iki dönemden gönderi taşıdığı için "CC BY-SA 3.0 + CC BY-SA 4.0" (sonradan yapılan düzenlemeler hesaba katılmadı).
Atıf için her dokümanın `url` alanı sorunun Stack Exchange sayfası. MIT lisanslı depoların lisans dosyalarını `data/raw/` altında kodla
birlikte sakladım; OpenDSA'nın lisans sayfası `config/sources.csv` içinde. Veri setini akademik amaçla hazırladım.

Kişisel veri: final corpus'u e-posta adresi ve telefon numarası için taradım. v1.0'da ikisi de yoktu. v2.0'da
3 gerçek kişisel e-posta adresi çıktı (iki kod dosyasının yazar adresi ve bir Stack Exchange kullanıcısının
cevabına yazdığı adres); bunları temizleme kuralı R10 ile `[email]` yaptım. Örnek için ayrılmış alan adları
(`example.com` gibi) e-posta doğrulama kodunun test verisi olduğu için kaldı. Manuel kontrolde bir Stack Exchange
gönderisinde kullanıcının kendi bilgisayarındaki dosya yolu çıktı (çalışan numarası ve kurum adı taşıyordu); yerel
yollardaki kullanıcı adını `[user]`, `file:///` adreslerini `[local-path]` yapan R11 kuralını ekledim (4 doküman;
`/home/...` biçimindeki açık web adresleri değişmiyor). Telefon numarasına benzeyen bütün eşleşmeler tek tek kontrol
edildi: hepsi örnek numara ("555-123-4567", "000-000-0000" biçimi) ya da sayı dizisi. Hassas kişisel
veri (sağlık, adres, kimlik) içeren bir kaynak kullanmadım. Geçen kişi adları kamuya açık bilgi: Vikipedi'de ve
kitaplarda algoritmaları bulan bilim insanları; kod dosyalarında dosyanın yazarı ("Author: …", GitHub kullanıcı
adı). Bu satırları açık kaynak katkısının atfı olduğu ve MIT lisanslı kodda atfın korunması beklendiği için
silmedim. Stack Exchange arşivinden gönderilerin yazar bilgisini almadım; dokümanlarda yalnızca gönderilerin metni
var.

## Kalite kontrolü

v1.0: kaynağa göre tabakalı 150 dokümanı (seed 42; Vikipedi EN 89, kod 26, Vikipedi TR 16, Open Data Structures 7,
Erickson 6, Open Guide 6) okudum; her dokümanda altı kontrolü (okunabilir, alan içi, extraction doğru,
başlık/altbilgi temiz, bozuk karakter yok, metadata doğru) işaretledim. İlk tur v0.9 üzerindeydi; bulduğum
hataları türlerine ayırıp corpus genelinde ölçtüm, pipeline'ı düzelttim ve aynı 150 dokümanı v1.0'da yeniden
okudum (`experiments.md`, 22.10.2026; `reports/quality_report.md`):

| Kontrol | 1. tur (v0.9) | 2. tur (v1.0) |
| --- | --- | --- |
| readable | 150 | 150 |
| in_domain | 150 | 150 |
| extraction_ok | 135 | 144 |
| header_footer_clean | 139 | 149 |
| no_broken_chars | 145 | 146 |
| metadata_ok | 123 | 146 |
| Hepsi başarılı | 98 (%65,3) | 135 (%90,0; %95 güven aralığı %84,2–%93,8) |

Kaynak bazında hepsi başarılı: kod 26/26, Open Guide 6/6, Vikipedi EN 83/89, Vikipedi TR 13/16, Open Data
Structures 5/7, Erickson 2/6. Kalan 15 hatanın listesi raporda.

v2.0: v1.0'ın dokümanlarının metni (yukarıdaki üç tire farkı dışında) değişmediği için yeni kaynakların
dokümanlarından aynı yöntemle ayrı bir örneklem çıkardım: kaynağa göre orantılı tabakalı 150 doküman, her kaynaktan
en az 5 (Stack Exchange 87, TheAlgorithms 34, Vikipedi genişletmesi 12, cp-algorithms 6, OpenDSA 6, Wikibooks 5;
`python -m scripts.12_sample_for_manual_qc --only corpus --expansion`). Örneklemden önce okuma dosyalarında iki
sistematik hata görmüş ve düzeltmiştim: Türkçe Vikipedi'nin kategori taramasında botanik "Ağaçlar" kategorisinden
gelen "Koru" maddesi (bunun üzerine bütün Vikipedi adayları için başlık başlık karar verildi) ve yeni Vikipedi
sayfalarında kaybolan formüller.

Örneklem v1.0'daki gibi iki turda, aynı altı kontrolle kontrol edildi. 1. turun bulguları pipeline'da düzeltildi:
Stack Exchange'te kapsam dışı etiket ve karmaşıklık sınıfı kuralları, kapsam dışı 26 Vikipedi/Wikibooks maddesi,
etiketlerden alt konu, OpenDSA blok formülleri, Wikibooks gezinme satırı, içerik içermeyen kod dosyaları ve R11.
Kapsam kuralları corpus'un tamamına uygulandı; örneklemden 12 doküman elendi (11'i 1. turda kapsam dışı
işaretlenmişti, biri kuralın yanlış pozitifi: unary gösterimle sözde-polinom süreyi soran bir başlık). Kalan 138
doküman 2. turda güncel metinleriyle yeniden kontrol edildi (`reports/manual_qc_corpus_v2_round1.csv`,
`reports/manual_qc_corpus_v2.csv`, rapor `reports/quality_report_v2.md`):

| Kontrol | 1. tur (150) | 2. tur (138) |
| --- | --- | --- |
| readable | 150 | 138 |
| in_domain | 136 | 135 |
| extraction_ok | 147 | 138 |
| header_footer_clean | 149 | 138 |
| no_broken_chars | 150 | 138 |
| metadata_ok | 135 | 132 |
| Hepsi başarılı | 122 (%81,3) | 130 (%94,2) |

2. turda kalan 8 hata: 3 Stack Exchange başlığı hâlâ kapsam dışı (benzetimli tavlama, çember yerleştirme
geometrisi ve `complexity-theory` etiketi olmayan bir NP-zorluk indirgemesi; etiketleri kuralların dışında kalıyor)
ve 6 dokümanda alt konu yanlış (yalnızca `algorithms` etiketi taşıyan iki soru, `heap-sort` etiketinden
sıralamaya giden bir yığın sorusu, bir kod dosyası, bir Vikipedi maddesi; biri hem kapsam dışı hem alt konusu
yanlış). Örneklemde 80 Stack Exchange başlığının 3'ü (%3,8) kapsam dışı; bu, corpus geneli için kaba bir tahmin (örneklem küçük).

## Bilinen problemler

- Kaynak dağılımı dengesiz: token'ların %66,9'u Stack Exchange'ten geliyor (istatistik raporu %50 sınırında uyarı
  veriyor; gerekçesi "Veri kaynakları" bölümünde). Stack Exchange cevapları topluluk oyuyla süzüldü ama oy doğruluk
  garantisi değil; az oylu cevaplarda hata ya da eksik açıklama olabilir. Gönderiler gayriresmî bir dille yazılmış.
  Kapsam kuralları etiketlere dayandığı için etiketi yanıltıcı başlıklar kalıyor (manuel kontrolün 2. turunda 80
  başlıktan 3'ü kapsam dışı), kural da az sayıda kapsam içi başlığı eliyor (örneklemde 1).
- Türkçe içerik az (%0,8).
- PDF kitaplarda şekil etiketleri ve sayıları metne dökülmüş olarak kalıyor (v1.0 örnekleminde 3 doküman; ör.
  bir şeklin harfleri sözde kodun ortasında). Erickson'un kitabında fontun glif kodlamasından gelen bozuk
  aksanlar ("M¯atr¯avr.tta") ve süs glifi kalıntısı var (örneklemde 2). Bu iki kitaptan gelen dokümanlar
  manuel kontrolde en düşük başarıyı aldı.
- `subtopic` genel konulu dokümanlarda ve yanıltıcı başlıklarda yanlış (v1.0 örnekleminde 4/150: "Introduction",
  "Algoritma" gibi giriş metinleri; v2.0 örnekleminin 2. turunda 6/138). v2.0'da 480 doküman (token'ların %2,2'si)
  "genel" alt konuda.
- Tablolar kapsam dışı: HTML dokümanlarındaki veri tabloları (ör. düzenleme mesafesi türleri, karmaşıklık
  karşılaştırma tabloları) metne alınmadı. v1.0'da 107 dokümanda 246 tablo vardı (İngilizce Vikipedi 95 doküman /
  225 tablo, Türkçe Vikipedi 7 / 10, Open Guide 5 / 11). İçinde kod olan düzen tabloları açılıyor. Taranmış (OCR
  gerektiren) PDF yok.
- Formül gösterimi kaynağa göre farklı: Vikipedi, Wikibooks, cp-algorithms ve Stack Exchange `$...$`, OpenDSA
  `\(...\)` kullanıyor. Wikibooks'ta ayrı satırdaki formüller liste işaretiyle ("- $$...$$") başlıyor.
- Vikipedi'de az sayıda kalıntı: dipnot metninin paragrafa karışması, kenar kutusu yazısı, bir telaffuz
  kalıntısı ("deque — // DEK)"), örnek değerlerin kaybolması, kaynak sayfada da bulunan anlamsız bir
  karakter ("dizisiǖ") (v1.0 örnekleminde birer doküman).
- Aynı şablondan türemiş kod dosyaları birbirine çok benziyor (`MinHeap` / `MaxHeap`, farklı dillerde aynı
  algoritma); farklı algoritmalar oldukları için tekrar sayılmadı.
- `publication_year`: Vikipedi ve Wikibooks'ta sayfanın son düzenlendiği yıl (ilk yazıldığı yıl değil); Stack
  Exchange'te sorunun yazıldığı yıl; kod dosyalarında ve cp-algorithms'te boş.
- PDF'ten çıkarılan formüllerde düzen kayıpları var (iki boyutlu formül satırlara bölünmüş).

## Sınırlılıklar

Lisans düzeyindeki giriş dersinin konularına odaklı; ileri algoritma teorisi, paralel ve dağıtık
algoritmalar ve sistem konuları için yetersiz. Corpus 10,7 milyon token; CPT'de büyük bir genel corpus'un yerine
değil, alan uyarlaması için tasarladım. Üzerinde eğitilen model bir ders kitabının ya da öğretim üyesinin yerine
geçmez.

## Sürüm geçmişi

- v0.5 (14.10.2026): Extraction ve temizleme.
- v0.9 (19.10.2026): Filtreleme, tekrar ayıklama, split ve token sayımı; extraction ve temizlemeye iki
  düzeltme (Vikipedi dipnotları, üs/indisler).
- v1.0 (22.10.2026): Manuel kalite kontrolü (150 doküman, iki tur) ve bulunan hatalara göre düzeltmeler:
  alt konu atama kuralı, sayfa üstü bölüm başlıkları, satır sonu tireleri, Vikipedi'de kayıp liste ve kod
  blokları, kök işareti, kaynak işaretleri, sondaki kaynakça kalıntıları; split'in kararlı sıralamaya
  geçmesi (kümeler bir kez yeniden dağıldı). Vize teslimi: 2.11.2026.
- v2.0 (25.12.2026): Final dönemi genişletmesi: Computer Science Stack Exchange, Vikipedi genişletmesi, TheAlgorithms
  (Python, Java, C++, Go, Rust), OpenDSA, cp-algorithms ve Wikibooks; yazılı kapsam kuralları
  (`config/wiki_ek_secim.csv`, `stackexchange.exclude_tags`, `code_exclude`); e-posta maskeleme (R10); MathML,
  blok formül ve sayfa başlığı çıkarımı. Manuel kalite kontrolü (150 doküman, iki tur) ve bulunan hatalara göre
  düzeltmeler: filtre aşamasında Stack Exchange kapsam kuralları, kapsam dışı madde listesi, içerik içermeyen kod
  dosyaları ve değerlendirme metniyle çakışan madde; etiketlerden alt konu; OpenDSA blok formülleri, Wikibooks
  gezinme satırı; yerel yol maskeleme (R11); Stack Exchange lisansının gönderi tarihinden yazılması. v1.0'ın
  dokümanları aynı kümelerde. Instruction Dataset v1.0 değişmedi.

## Hazırlayan

Sedef Gizem Orulluoğlu (2211012047) — Süleyman Demirel Üniversitesi, Mühendislik ve Doğa Bilimleri Fakültesi, Bilgisayar Mühendisliği Bölümü. Danışman: Asım Sinan Yüksel.

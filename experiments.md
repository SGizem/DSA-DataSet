# Çalışma Günlüğü

Ne denedim, ne sonuç aldım, ne karar verdim. Sayıların tamamını pipeline çıktılarından aldım.

## 12.10.2026 — Kaynak araştırması

Açık lisanslı DSA kaynakları aradım; her adayın lisansını kaynağın kendi sayfasından okudum.

- Uygun bulduklarım: Open Data Structures (CC BY 2.5 CA), An Open Guide to Data Structures and
  Algorithms (CC BY 4.0), Erickson — Algorithms (CC BY 4.0), TheAlgorithms/Python (MIT),
  Türkçe Vikipedi (CC BY-SA 4.0).
- Ticari olmayan lisanslı adaylar (bu turda almadım): pythonds kitabı, MIT OCW 6.006,
  Ankara Üniversitesi Açık Ders (üçü de CC BY-NC-SA 4.0).
- Lisansı belirsiz olduğu için elediklerim: OpenDSA (MIT lisans dosyası kitap metnini açıkça
  kapsamıyor), lisanssız Türkçe GitHub depoları, lisans bildirimi olmayan Türkçe ders notu PDF'leri.
- Türkçe Vikikitap'ta DSA kitabı yok.

Sonuç: Açık lisanslı Türkçe DSA metni çok az. Corpus ağırlıkla İngilizce olacak.

## 13.10.2026 — Kaynak seti

Karar: Beş kaynak aldım (yukarıdaki "uygun bulduklarım"). İngilizce Vikipedi ilk sette yoktu;
aynı gün sonradan ekledim (aşağıda "İngilizce Vikipedi eklendi" girdisi).

Türkçe Vikipedi madde seçimi: ilgili kategorilerdeki 121 maddenin her birini açıp içeriğine baktım,
69'unu aldım (6'sını "sınırda" olarak işaretledim). Elediklerim veritabanı, kriptografi, NP teorisi
ya da konu dışı maddeler. Örnek: "Ağaçlar (yapı)" kategorisindeki "Koru" maddesi veri yapısı değil,
ağaçlık alan. Kategorilerde olmayan 5 çekirdek maddeyi (Bağlı liste, Veri yapısı, Zaman karmaşıklığı,
Çizge teorisi, En kısa yol problemi) ayrıca ekledim.

Kod dosyaları: seçtiğim beş dizinde 331 dosya var; kod corpus'taki dokümanların çoğunluğu olmasın
diye 100 ile sınırladım (dizin başına 40/20/10/15/15, sabit seed ile rastgele seçim).

## 13.10.2026 — Open Data Structures: HTML yerine PDF

Kitabın HTML sürümünü denedim. Formüller, değişken adları ve sözde kod resim olarak gömülü
(bir alt bölüm sayfasında 172 resim); trafilatura çıktısında cümleler boşluklu ve anlamsız kaldı.
Site de HTML sürümünün eksik formül içerebileceğini, PDF'in daha güvenilir olduğunu yazıyor.

Karar: PDF kullanıyorum. Kitap tek doküman olmasın diye PDF'in kendi içindekiler ağacındaki
sayfa aralıklarıyla 14 bölüme ayırdım. Bunun için indirme listesine `pages` sütununu ekledim;
ham PDF bölünmüyor, aralığı metin çıkarma adımı okuyor.

## 13.10.2026 — Vikipedi ve robots.txt

Vikipedi'nin robots.txt dosyası `/w/` ve `/api/` yollarını (API dahil) kapatıyor,
`/wiki/` madde sayfalarına izin veriyor.

Karar: Maddeleri API ile değil, normal madde sayfası (HTML) olarak indirdim.

## 13.10.2026 — İndirme

204 doküman indirdim, hata yok: 104 adres + 100 kod dosyası.

Karşılaştığım sorunlar ve çözümleri:

- Windows'ta kayıt dosyası yazılırken anlık dosya kilidi hatası aldım. Yazma işlemine yeniden
  deneme ekledim.
- Git, kod dosyalarının satır sonlarını Windows biçimine çevirdi (deponun `.gitattributes`
  dosyası `* text=auto` diyor). `core.autocrlf=false` tek başına yetmedi; `core.eol=lf` de
  gerekti. Düzeltmeden sonra 100 dosyanın 100'ü depodaki içerikle bayt bayt aynı.
- Bir çalıştırmada Erickson sitesinin robots.txt isteği zaman aşımına uğradı. Bu durumu artık
  "robots engeli" değil `robots_unreachable` olarak kaydediyorum ve sonraki çalıştırmada
  yeniden deniyorum.
- Doküman numaraları indirme sırasına bağlı kalmasın diye her çalıştırmanın sonunda
  (kaynak adı, dosya yolu, sayfa) sırasına göre veriyorum.

Ham veriyi bu düzeltmelerden sonra temiz bir klasöre baştan indirdim.

## 13.10.2026 — Erickson: bölüm PDF'leri yerine tam kitap

Sitedeki ayrı bölüm PDF'lerini denedim. Çıkardığım metinde 4.026 adet U+FFFF ve 175 adet U+F8FF
karakteri vardı: bölüm numaraları, şekil numaraları ve küçük büyük harfle dizilmiş sayfa
başlıkları okunmuyordu. Font tablolarını inceledim: matematik fontlarının Unicode tablosu yok;
örneğin sol ok boşluk olarak, `∈` işareti `2` olarak çıkıyordu. Site bu dosyaların tam kitap
PDF'inden kesildiğini yazıyor.

Tam kitap PDF'ini (pdfTeX çıktısı) denedim: aynı yerler doğru çıkıyor.

Karar: Tam kitap PDF'ini tek dosya olarak indiriyorum, 10 bölümü içindekiler ağacındaki sayfa
aralıklarıyla ayırıyorum.

## 13.10.2026 — Unicode karşılığı olmayan matematik glifleri

Tam kitap PDF'lerinde de bazı glifler Unicode'a çevrilemiyor: Open Data Structures'ta 1.217,
Erickson'da 736 glif. Bunlar büyük toplam işareti, uzun parantez/köşeli/süslü parantez parçaları,
`≠`, kenar oku ve karekök. PyMuPDF bunları varsayılan ayarda ham font koduna çeviriyordu
(örneğin toplam işareti `X` harfi olarak çıkıyordu).

Çözüm: Glifin adı gömülü Type1 font programında yazılı (`summationdisplay`, `parenleftbig`,
`nequal`, `shortrightarrow` …). Bu adları okuyup küçük bir tabloyla metne çeviriyorum.
Çok parçalı uzun ayraçlarda üst parçayı ayracın kendisi sayıyorum, diğer parçaları atıyorum.
Tabloda olmayan glifi tahmin etmiyorum, U+FFFD olarak işaretleyip sayıyorum.

Doğrulama: Her glif türünün ilk geçtiği yeri sayfa görüntüsü olarak basıp adla karşılaştırdım.

| Kitap | Sorunlu glif | Çözülen | Çözülemeyen |
| --- | --- | --- | --- |
| Open Data Structures | 1.217 | 1.217 (`∑` 86, `≠` 82, parantezler; 872 iskele parçası atıldı) | 0 |
| Erickson | 736 | 724 (`→` 314, `∑` 54, `√` 19, parantezler) | 12 |

Çözülemeyen 12 glif: çıkarıcı uzun font adlarını kısalttığı için iki farklı fonta uyan adlar.
Temizleme adımında siliniyor.

Not: PyMuPDF'in hazır glif adı sözlüğünü (`glyph_name_to_unicode`) denedim; `A` gibi temel adları
bile çözmediği için kullanmadım.

## 13.10.2026 — Ligatürler ve kaybolan boşluklar

Çıkardığım kitap metinlerinde `ﬁ ﬀ ﬂ ﬃ ﬄ` ligatürleri tek karakter olarak kalıyordu
(Open Data Structures 875, Erickson 1.804). Asıl sorun: kelime sonundaki ligatürden sonraki
boşluk kayboluyordu ("trade-oﬀbetween", "oﬀthe"). Bu, temizleme adımında düzeltilemez; çünkü
"oﬀthe" ile "oﬀered" ayırt edilemez.

Deneme: PyMuPDF'in ligatür koruma bayrağını kapattım. İki kitabın 624 sayfasını eski ve yeni
ayarla karşılaştırdım: ligatürlerin harflere açılması dışındaki tek fark 37 boşluğun geri
gelmesi (Open Data Structures 8, Erickson 29). Başka hiçbir karakter değişmedi.

Karar: Ligatürleri metin çıkarma adımında açıyorum. Temizlemedeki ligatür kuralı (R1) HTML
kaynakları için yerinde kalıyor.

Not: Metin dosyalarında editörün "FF" kutusu olarak gösterdiği karakter sayfa ayırıcıdır
(form feed). Bilerek koyuyorum; temizleme adımı tekrar eden sayfa başlıklarını bununla buluyor
ve iş bitince siliyor.

## 13.10.2026 — Extraction aracı karşılaştırması

24 PDF dokümanı (iki kitabın 24 bölümü) üzerinde PyMuPDF ve pdfplumber'ı denedim.

| Araç | Başarılı | Süre | Çevrilemeyen karakter |
| --- | --- | --- | --- |
| PyMuPDF (glif çözümüyle) | 24 | 7,62 sn | 12 |
| pdfplumber | 24 | 70,80 sn | 590 |

pdfplumber ayrıca incelediğim sayfada kelimeleri birbirine yapıştırdı ("SimplifyandDelegate").

Karar: PyMuPDF kullanıyorum. Taranmış PDF yok; OCR gerekmedi.

## 13.10.2026 — Extraction sonucu

204 dokümanın 203'ünden metin çıkardım, 1'i elendi.

| Kaynak | Doküman | Karakter |
| --- | --- | --- |
| Erickson — Algorithms | 10 | 681.536 |
| Open Data Structures | 14 | 404.165 |
| TheAlgorithms/Python | 100 | 389.745 |
| An Open Guide to DSA | 11 | 333.510 |
| Türkçe Vikipedi | 68 | 205.727 |
| Toplam | 203 | 2.014.683 |

- Elenen: "Seçim problemi" Vikipedi maddesi, 176 karakter (alt sınır 200). Madde gerçekten
  bu kadar kısa; kural gereği sebep kodu `extraction_error`.
- Türkçe pay karakter bazında %10,2.
- 11 Vikipedi maddesi 500 karakterin altında; filtreleme adımında `too_short` adayı.

Açık konular: corpus küçük (yaklaşık 2 milyon karakter); kaynak genişletmeyi ilk tur sonunda
değerlendireceğim. Tokenizer'ın hangi model ailesinden olacağını hocama soracağım.

## 13.10.2026 — İngilizce Vikipedi eklendi

Sebep: İlk beş kaynakla corpus yaklaşık 2 milyon karakterde kaldı; ileride veri yetersizliği
sorunu çıkmasın diye İngilizce Vikipedi'yi de aldım.

Madde seçimi:

- 46 kategori sayfasını taradım (veri yapıları, ağaçlar, yığınlar, hash, sıralama, arama, çizge
  algoritmaları, dinamik programlama, açgözlü, böl-yönet, özyineleme, algoritma analizi vb.):
  1.369 benzersiz başlık.
- Başlıkları elle seçtim: 385 madde kategorilerden, 23 çekirdek madde ayrıca (Memoization,
  Edit distance, Space complexity, Graph theory …). Toplam 408 aday.
- Kapsam dışı bıraktıklarım: ağ akışı ve NP teorisi (kitaplarda da dışarıda bırakmıştım),
  kriptografik hash, veritabanı, ağ protokolleri, oyun ağacı/yapay zekâ araması, makine
  öğrenmesi, matematiksel asimptotik, paralel/dağıtık/kuantum algoritmalar, liste ve
  karşılaştırma sayfaları.
- 408 adayın her birini açtım: hepsi HTTP 200; 3'ü başka bir maddeye yönlendirme çıktı
  (Multiset → Set, (a,b)-tree → B-tree, Decrease-and-conquer → Divide-and-conquer algorithm),
  onları çıkardım. Anlam ayrımı sayfası yok.

Sonuç: 405 madde (43'ü "sınırda" işaretli). Hepsini indirip metnini çıkardım; şüpheli karakter 0.
Lisans notu (CC BY-SA 4.0) indirdiğim 405 sayfanın her birinde var.

| Kaynak | Doküman | Karakter | Pay |
| --- | --- | --- | --- |
| İngilizce Vikipedi | 405 | 5.097.619 | %71,7 |
| Erickson — Algorithms | 10 | 681.536 | %9,6 |
| Open Data Structures | 14 | 404.165 | %5,7 |
| TheAlgorithms/Python | 100 | 389.745 | %5,5 |
| An Open Guide to DSA | 11 | 333.510 | %4,7 |
| Türkçe Vikipedi | 68 | 205.727 | %2,9 |
| Toplam | 608 | 7.112.302 | |

- Corpus 2,0 milyon karakterden 7,1 milyon karaktere çıktı.
- Bedeli: corpus'un %71,7'si tek kaynaktan (İngilizce Vikipedi) geliyor; Türkçe pay %10,2'den
  %2,9'a düştü.
- 2 madde 500 karakterin altında (Algorithmic paradigm 307, Cascade merge sort 331);
  filtreleme adımında `too_short` adayı. Elle çıkarmadım, kararı pipeline verecek.
- Vikipedi başlıklarının sonunda " - Wikipedia" / " - Vikipedi" eki var (14.10.2026 denetiminde düzelttim).

Not: İndirme sırasında konsol, "ů" harfi içeren bir adresi (Borůvka's algorithm) log satırına
yazamadı. Dosya indi, kayıt dosyaları doğru; konsol çıktısını bu karakterlerde hata vermeyecek
şekilde düzelttim.

## 14.10.2026 — FAZ 1–2 denetimi (Vize Rehberi ve proje planına karşı)

FAZ 3'e geçmeden önce yaptıklarımın hepsini rehbere ve proje planıma karşı yeniden kontrol ettim.

Sorunsuz çıkanlar:

- Ham veri (rehber §5): 609 dosyanın 609'u indirme kaydındaki sha256 ile bayt bayt aynı.
  Kayıtta olmayan ham dosya yok (TheAlgorithms'in LICENSE.md ve kaynak bilgisi dosyası bilerek var).
- Kaynak tablosu (rehber §4): her kaynağın doküman sayısı kayıt dosyasıyla aynı; lisanslar dolu.
- Kişisel veri (rehber §4): çıkarılan metinlerde e-posta adresi yok.
- Taranmış PDF yok; OCR gerekmedi.

Bulduğum ve düzelttiğim sorunlar:

1. Vikipedi formülleri sessizce kayboluyordu (rehber §6'nın uyardığı "hata vermeden çöp").
   Örnek: "on average, the algorithm takes O(n log n) comparisons" cümlesi "takes comparisons"
   olarak çıkıyordu. 316 sayfada 12.144 formül öğesi var. Her formülü, Vikipedi'nin sayfada
   sakladığı TeX kaynağıyla değiştiriyorum (satır içi `$…$`, ayrı satırda `$$…$$`).
   Sonuç: 10.405 kelime metne geri geldi; eski metindeki hiçbir kelime kaybolmadı.
2. Vikipedi'nin içi boş "çapa" etiketleri (`<span class="anchor">`, 33 sayfada 90 adet)
   trafilatura'nın arkalarındaki paragrafı atmasına yol açıyordu. Örnek: Double hashing
   maddesinde "The secondary hash function … should have several characteristics" cümlesi.
   Etiketleri metin çıkarılmadan önce siliyorum (boş oldukları için metne dokunmuyor).
3. Open Guide sözde kodları resim olarak veriliyor; 7 bölümdeki 69 sözde kod metne hiç
   girmiyordu. Resmin açıklama metni (alt) kodun satır numaralı tam yazımı; satırlara ayırıp
   metne koyuyorum. Girinti açıklama metninde olmadığı için kayıp.
4. Başlıklar: 473 Vikipedi başlığının sonunda " - Wikipedia" / " - Vikipedi" eki vardı.
   Sayfanın kendi ana başlığıyla (h1) karşılaştırarak atıyorum; site adını koda yazmadım.
5. "Seçim problemi" maddesi `extraction_error` ile elenmişti; oysa metin doğru çıkıyor, madde
   gerçekten 176 karakter. Web sayfası için kısa metin artık `too_short`; kitap bölümünden
   200 karakterden az metin çıkması ise hâlâ `extraction_error` (orada çıkarım bozulmuş demektir).
6. Kapsam: 4 İngilizce Vikipedi maddesi kapsam tanımımın dışarıda bıraktığı konularda (T-tree ve
   Log-structured merge-tree: veritabanı iç yapısı; Free list: işletim sistemi bellek yönetimi;
   Extendible hashing: veritabanı/dosya sistemi indekslemesi). Ham veriyi silmedim;
   `config.filter.out_of_scope_urls` listesine yazdım, FAZ 4'te `out_of_domain` olarak eleniyor.
7. Kaynak tablosundaki İngilizce Vikipedi satırına "neden alındı" bilgisini ekledim (rehber §4).

Doğrulama: Değişiklik yapmadığım 286 dokümanın metni bayt bayt aynı kaldı. Değişen her
dokümanda eski metindeki kelimeleri tek tek saydım; kaybolan kelime yok. 12 birim testi geçiyor.

Bilinen sınırlılık: Tabloları metin dışında bırakıyorum (FAZ 2'de verdiğim karar). 107 HTML
dokümanında 246 tablo var (çoğu Vikipedi'deki karmaşıklık karşılaştırma tabloları).

Extraction başarısı (rehber §6): 609 dokümanın 608'ini çıkardım (%99,8). Bozuk çıkarım 0;
1 doküman gerçekten kısa olduğu için elendi.

| Kaynak | Doküman | Karakter | Pay |
| --- | --- | --- | --- |
| İngilizce Vikipedi | 405 | 5.278.122 | %72,2 |
| Erickson — Algorithms | 10 | 681.536 | %9,3 |
| Open Data Structures | 14 | 404.165 | %5,5 |
| TheAlgorithms/Python | 100 | 389.745 | %5,3 |
| An Open Guide to DSA | 11 | 347.233 | %4,8 |
| Türkçe Vikipedi | 68 | 208.991 | %2,9 |
| Toplam | 608 | 7.309.792 | |

## 14.10.2026 — Extraction'a iki ek düzeltme (FAZ 3 hazırlığında buldum)

- Vikipedi bölüm başlıkları metne hiç girmiyordu ("History", "References" …): trafilatura,
  başlığı saran kutuyu süs öğesi sayıp atıyordu. Kutuyu açıyorum; 4.566 başlık satırı geri geldi
  (Türkçe karakterli başlıklarda ayrıca boş bir kimlik etiketi metni yutuyordu, onu da siliyorum).
  Başlıklar hem kaynakça bölümünü ayırmak (R8) hem de bölüm sınırında parçalama için gerekli.
- Kitaplarda üsler düz metne karışıyordu: `O(n²)` → `O(n2)`; `2ⁿ` ile `2n` ayırt edilemiyordu.
  PDF'in üst simge işaretini okuyup TeX gösterimiyle yazıyorum: `O(n^2)`, `2^{n−1}`, `10^6`.
  Doğrulama: işaretleme kapalıyken yeni kod 24 bölümün 24'ünde eski çıktıyla bayt bayt aynı;
  açıkken değişen 876 satırın hepsinde fark yalnızca `^ { }` eklenmesi. Bir örnek sayfayı
  görüntüsüyle karşılaştırdım (Erickson s. 180: O(n²)).
  Sınırlılık: alt simge PDF'te işaretli değil, `F2n−1` gibi kalıyor; dipnot numaraları da `^1`
  olarak işaretleniyor.

## 14.10.2026 — FAZ 3: Temizleme

Kurallar `scripts/utils/text_utils.py` içinde; sayılar `reports/cleaning_rules.md` dosyasında.
Kuralları uygulamadan önce gerçek metin üzerinde ölçtüm. Planladığım üç kuralı ölçüm sonucunda
daralttım:

- R3 ve R4 yalnızca sayfanın ilk ve son 2 dolu satırına bakıyor. Ölçüm: kitaplarda 5+ sayfada
  tekrar eden satırların çoğu gövdede ve sayfa başlığı değil; sözde kod ("mark v", "for each
  edge v→w"), formül parçası ("∑", "∞") ve şekil etiketi. Gövdede tek başına duran sayılar
  da alt alta dizilmiş kesirlerin paydası ya da sözde kodun boş satır numarası.
  Gerçek sayfa başlıkları ve numaraları hep sayfa kenarında.
- R5 listesinden "Search"ü çıkardım (İngilizce Vikipedi'de 7 yerde gerçek bölüm başlığı);
  "Appearance" ve "Görünüm"ü ekledim (Vikipedi menüsünden sızan satır).
- R6: satır sonundaki 654 tireden 37'si gerçek tireli kelime ("B-tree", "two-dimensional",
  "divide-and-conquer"). Planladığım yalın kural bunları "Btree" yapardı. Kararı corpus'taki
  kelime sıklığıyla veriyorum; iz yoksa varsayılan kural (tire atılır).
- R8: "ilk kaynakça başlığından sonrasını sil" Segment tree maddesinde "Notes"tan sonra gelen
  "History" bölümünü silerdi. Kesim noktasından sonra düzyazı varsa kesmiyorum.

Sonuç: 608 dokümanı temizledim, 7.390.772 → 6.346.577 karakter. Silinenin büyük kısmı Vikipedi
kaynakçaları (R8: 409 madde, 1.026.266 karakter). Kitaplardan %0,8 – %1,8 silindi.

Doğrulama: R8'in kestiği 409 kuyrukta düzyazı satırı yok. Kitap metinlerinde sayfa geçişini
kontrol ettim ("162", "§3.4", "Linked Lists" silinmiş, cümle kesintisiz sürüyor).
29 birim testi geçiyor (planladığım 5 temel test dahil).

Bilinen sınırlılıklar:

- 8 Vikipedi maddesinde kaynakça sonda kaldı: kaynaklar liste biçiminde değil, düz satır olarak
  yazılmış; kural düzyazı gördüğü yerde kesmiyor.
- Kitaplarda sayfa altı dipnotları metnin arasında kalıyor.
- 5 sayfadan kısa bölümlerin sayfa üstü başlığı ("4.2. Scheduling Classes") silinmiyor.

Sürüm: v0.5.

## 14.10.2026 — Temizleme düzeltmesi: şekil hücreleri ve sayfa kenarındaki sayılar

Erickson'ın temiz metninde her satırda tek harf / sembol olan yerler gördüm (Recursion bölümü).
Kitap sayfası görüntüsüyle karşılaştırdım:

- Semboller kitapta gerçekten var: ▲ (Alıştırma 32'de yerel minimum işareti), ♕ ♛ (8 vezir
  şekli), ■ □ (Mors kodu örneği), ➜ (şekildeki oklar). ✠ ise Erickson'ın BFS algoritmasında
  kullandığı özel işaret (`Push(✠)`); sözde kodun parçası, doğru.
- Sorun 1: PDF çıkarımı aralıklı dizilmiş şekil hücrelerini ve parçalı formülleri her hücre
  ayrı satır olacak şekilde veriyor; şeklin satır yapısı kayboluyor. Kitaplarda 4+ satırlık
  358 böyle dizi var (Erickson 167, ODS 191). Yeni kural R9: PDF'ten gelen metinde art arda
  en az 4 kısa satırı (en çok 3 karakter, kod değil) tek satırda birleştiriyorum. Silme yok.
  HTML'de uygulamıyorum: orada kısa satırlar ASCII çizimi (Vikipedi'de ağaç şekli).
  Sonuç: "Recurse Right: / I N O R S T A E G L M P X / Merge: / A E G I L M N O P R S T X".
- Sorun 2 (kendi hatam): R3, sayfanın sondan ikinci satırındaki içerik sayısını da sayfa
  numarası sandı. Alıştırma 32'deki dizinin son elemanı "9" silinmişti. Ölçüm: gerçek
  sayfa numarası her zaman sayfanın son satırı ve kitap boyunca sabit bir farkla ilerliyor
  (PDF sayfası − basılı numara). R3 artık yalnızca bu numaralamaya uyan sayıları siliyor;
  önceki kural 13 içerik sayısını silmişti. Dizi şimdi tam: `9 ▲ 7 7 2 ▲ 1 3 7 5 ▲ 4 7 ▲ 3 ▲ 3 4 8 ▲ 6 9`.

Doğrulama: 31 birim testi geçiyor (iki yeni test bu iki durum için). Temiz corpus'ta boş
doküman, sayfa ayırıcı ve çözülemeyen karakter yok. Önce/sonra örneklerini yeniden ürettim:
`_before` dosyaları `data/extracted`, `_after` dosyaları `data/cleaned` ile bayt bayt aynı.

## 14.10.2026 — FAZ 4 öncesi son kontrol

- Extraction motor karşılaştırmasını güncel kodla (ligatür ve üst simge düzeltmelerinden sonra)
  yeniden çalıştırdım: PyMuPDF 24/24 başarılı, 7,72 sn, 12 çevrilemeyen karakter;
  pdfplumber 24/24, 58,39 sn, 590. Karar değişmedi: PyMuPDF.

## 14.10.2026 — FAZ 4: Filtreleme (kalibrasyon aşaması)

`scripts/04_filter.py`'yi yazdım. Her doküman için dil, gürültü oranı, alan skoru, alt konu,
karakter ve kelime sayısı hesaplanıyor. Eleme sırası planladığım gibi: too_short → wrong_language →
too_much_noise → out_of_domain. Elle bulduğum 4 kapsam dışı madde out_of_domain olarak, gerekçesiyle
eleniyor.

Registry'ye yazmadan önce bütün dokümanlarda kuru çalıştırma yaptım. Bulduğum ve düzelttiğim sorunlar:

1. 4 Türkçe Vikipedi maddesi İngilizce tespit edildi (A* arama algoritması, Sayarak sıralama,
   Saçma sıralama, Yığın sıralaması). Sebep: maddeler Türkçe ama İngilizce kod bloklarıyla dolu
   (A*'da 1.490 karakterin 1.057'si kod). Dili artık yalnızca düzyazı satırlarından tespit ediyorum.
   Sonuç: 68 Türkçe maddenin 68'i Türkçe; kaynak listesiyle çelişen doküman yok.
2. Alan skoru: İngilizce listede "sort" yoktu, "Cascade merge sort" gibi sıralama maddeleri 0 puan
   alıyordu. Listeye DSA'nın çekirdek terimlerini ekledim (sort, search, hash, node, vertex,
   complexity, arama, düğüm, O( gösterimi …). Türkçede "ağaç" kalıbı "ağacı"yı yakalamıyordu
   (ünsüz yumuşaması); "ağac" kökünü ekledim.
3. Alt konu: Yalnız gövde sayımı Erickson'ın Recursion, Backtracking, Dynamic Programming ve Greedy
   bölümlerini "agaclar" yapıyordu ("tree" her yerde geçiyor). Artık önce başlığa, sonra gövdeye
   bakıyorum. Açgözlü / geri izleme / böl-yönet için `algoritma_paradigmalari` alt konusunu ekledim;
   "spanning tree"yi graflar'a ekledim. 51 atama değişti, tek tek baktım; çoğu düzelme.
   Sınırlılık: kural tabanlı; "Topological sorting" sıralama, "Heap's algorithm" ağaçlar sayılıyor.

Kuru çalıştırma sonuçları (eşik yokken): 17 doküman too_short (12'si Türkçe Vikipedi taslağı),
4 doküman elle out_of_domain. Gürültü oranı her yerde %0,4'ün altında; %15 sınırı kimseyi elemiyor.

Kalibrasyon: `reports/calibration_domain.csv`, 487 aday içinden alan skoru çeyreklerine göre
tabakalı 50 doküman. Eşiği etiketlerden belirleyeceğim.

Kabul testinin ikinci yarısını geçici bir kopyada deneme eşiğiyle (30) çalıştırdım: --limit 50,
2 doküman out_of_domain olarak exclusions.csv'ye düştü; gerçek registry değişmedi. Not: deneme
eşiği Erickson'ın Introduction ve Greedy bölümlerini eledi; eşiğin etiketle belirlenmesi şart.

## 19.10.2026 — FAZ 4: Kalibrasyon ve filtreleme sonucu

Etiketleme: 50 kalibrasyon dokümanını etiketledim. Ölçüt README'deki kapsam tanımı: konusu lisans düzeyi Veri
Yapıları ve Algoritmalar mı (1) değil mi (0). İleri düzey ama konusu veri yapısı/algoritma olan
dokümanları alan içi saydım. Her etiketin gerekçesini `reports/calibration_domain.csv` dosyasının
`label_note` sütununa yazdım; belirsiz beş dokümanın tam metnini okudum.

Sonuç: 49 alan içi, 1 alan dışı (Pivot eleman: çoğunluğu Gauss eliminasyonu, yani sayısal
lineer cebir; hızlı sıralamaya tek paragraf).

Eşik tablosu (`reports/calibration_domain_report.md`): en iyi sonuç 49/50; 0 ile 9,9 arasındaki
her eşikte alınıyor. Alan dışı doküman (skor 25,6), alan içi dört dokümandan daha yüksek skorlu
(Lineer zaman 9,9; Charging argument 20,4; Multimap 20,8; List ADT 23,6). Onu skorla yakalamak
en az 4 alan içi dokümanı da eler. Örneklem dışındaki en düşük skorlu 12 dokümanı da okudum;
hepsi alan içi (en düşüğü Özyineleme, 2,71).

Karar: `domain_score_threshold: 2.5`. Bu corpus'ta skorla elenen doküman yok. Eşik, ileride
eklenebilecek alakasız metne karşı güvenlik ağı. Pivot eleman'ı kalibrasyon etiketine dayanarak
elle kapsam dışı listesine ekledim. Gerekçe (sunum için): kaynakları elle ve kapsam tanımına göre
seçtiğim için alan dışı içerik büyük ölçüde baştan engellendi; anahtar kelime skoru bu durumda
ayırt edici değil.

Filtreleme (önce `--limit 50`, sonra kalanlar; ikinci tekrar hiçbir şey işlemedi):

- 608 temiz dokümandan 586'sı geçti, 22'si elendi: 17 too_short (12'si Türkçe Vikipedi
  taslağı), 5 out_of_domain (hepsi elle incelediklerim: T-tree, Log-structured merge-tree, Free list,
  Extendible hashing, Pivot eleman). too_much_noise ve wrong_language: 0.
- Dil: 431 İngilizce, 55 Türkçe, 100 kod. Türkçe pay karakter bazında %2,8.

| Kaynak | Doküman | Karakter | Kelime | Pay |
| --- | --- | --- | --- | --- |
| İngilizce Vikipedi | 396 | 4.325.554 | 715.626 | %68,5 |
| Erickson — Algorithms | 10 | 676.941 | 119.641 | %10,7 |
| Open Data Structures | 14 | 397.483 | 72.872 | %6,3 |
| TheAlgorithms/Python | 100 | 389.291 | 45.541 | %6,2 |
| An Open Guide to DSA | 11 | 347.244 | 60.976 | %5,5 |
| Türkçe Vikipedi | 55 | 175.253 | 23.463 | %2,8 |
| Toplam | 586 | 6.311.766 | 1.038.119 | |

Alt konu dağılımı: ağaçlar 152, sıralama ve arama 121, graflar 88, diziler ve listeler 67,
yığın ve kuyruk 40, hash tabloları 40, özyineleme ve DP 26, karmaşıklık analizi 26,
algoritma paradigmaları 13, genel 13.

Erime (şimdiye kadar): 609 ham → 608 extraction → 608 temizleme → 586 filtreleme.

## 19.10.2026 — FAZ 5: Tekrar ayıklama (deduplication)

Yöntem (`scripts/05_deduplicate.py`):

- Exact: normalize metnin (küçük harf, Türkçede İ/I kuralıyla; boşluklar teke) SHA-256'sı.
- Near: kelime 5-gram shingle, MinHash (128 permütasyon) + LSH ile aday çift; adayları gerçek
  Jaccard ile doğruluyorum, eşiği geçenleri union-find ile kümeliyorum. Kodda shingle boşlukla
  bölünmüş token'dan.
- Kümede kalan: `source_priority` sırası, sonra uzun metin, sonra küçük `document_id`.

Neden MinHash + Jaccard: kopya tanımım "aynı metin" olduğu için kelime dizisi örtüşmesini ölçüyorum.
Embedding benzerliği aynı konudaki farklı maddeleri (ör. Binomial heap / Pairing heap) de benzer
bulurdu; rehber §8'in uyardığı yanlış silme bu. MinHash + LSH bütün çiftleri karşılaştırmadan aday
buluyor; corpus büyüdüğünde de çalışır.

Ölçüm: 586 dokümanın en az bir ortak shingle'ı olan bütün çiftlerini ters indeksle tek tek hesapladım
(tahmin değil, gerçek Jaccard). En yüksek değer 0,2607 (randomized_heap.py / skew_heap.py). Exact
grup 0, Jaccard ≥ 0,60 çift 0. LSH (aday eşiği 0,5) de 0 aday verdi; tam hesapla tutarlı.

Kalibrasyon: Planladığım 0,60–0,95 aralığında çift olmadığı için örneklemi aralığın altındaki
en benzer 50 gerçek çiftle doldurdum (`reports/calibration_dedup.csv`, `pool` sütunu). Her çiftte
başlığı, ilk 300 karakteri ve ortak shingle'ları okudum; 50'si de farklı içerik (0). Benzerliğin
kaynakları:

- TheAlgorithms dosyalarının ortak kalıbı (docstring, doctest, `__main__` girişi).
- Vikipedi'nin birden çok maddede tekrarlanan bölümleri (yığın türleri karmaşıklık tablosu, join
  tabanlı küme işlemleri bölümü).
- Ortak sözde kod (Kabarcık / Kokteyl sıralaması).
- Kokteyl sıralaması / Cocktail shaker sort: aynı konu, farklı dil. Ortak kısım yalnızca sözde kod
  (Jaccard 0,049).

Gerçek çiftlerde farklı içerikli hiçbir çift 0,30 ve üstü eşikte silinmiyor (0,20'de 1 yanlış silme).

Kontrollü değişiklik deneyi (`reports/calibration_dedup_report.md` §2): seed'li 20 düzyazı + 10 kod
dokümanının kopyasını bilinen biçimde değiştirdim. 0,85'te yakalananlar (düzyazı / kod):

| Değişiklik | Yakalanan |
| --- | --- |
| Sona kaynak satırı | 20/20, 10/10 |
| Başa ve sona site menüsü | 20/20, 8/10 |
| %5 satır silme | 18/20, 8/10 |
| %10 satır silme | 15/20, 1/10 |
| %20 satır silme | 1/20, 0/10 |
| %1 kelime değişikliği | 20/20, 9/10 |
| %3 kelime değişikliği | 0/20, 0/10 |

Karar: `jaccard_threshold: 0.85`'i korudum. 0,85 "aynı metnin küçük farklarla kopyası" tanımına
karşılık geliyor: eklenmiş kaynak/menü satırı ve ~%5 eksik satır yakalanıyor; %20 ve daha çok farklı
metin, yeni içerik taşıdığı için tutuluyor. Gerçek verideki en benzer farklı çiftle (0,26) arada geniş
pay var. Bu corpus'ta 0,27 ile 1 arasındaki her eşik aynı sonucu veriyor; eşik sonradan eklenecek
kaynaklar için.

`source_priority`: open_guide_dsa, erickson_algorithms, open_data_structures, vikipedi_tr,
wikipedia_en, thealgorithms_python. Önce ders kitapları: tek yazarlı, editörlü, ders düzeyinde
anlatım ve CC BY (CC BY-SA'nın "aynı lisansla paylaş" yükümlülüğü yok). Kitaplar arasında HTML olan
Open Guide önde (PDF çıkarım izi yok), sonra Erickson (CC BY 4.0), sonra ODS (CC BY 2.5 CA). Vikipedi'de
Türkçe önde, çünkü Türkçe pay az. Bu corpus'ta kopya olmadığı için sıra sonucu değiştirmedi.

Çalıştırma: `--limit 50` (50 deduped), sonra tamamı: 586 işlendi, 586 kaldı, 0 elendi. İkinci
çalıştırma registry'yi değiştirmedi (byte düzeyinde aynı). `data/raw`'a dokunulmadı (sha256 609/609).
Testler: 47 geçti (`tests/test_dedup.py` 8 test).

Bilinen sınırlılıklar (Dataset Card için):

- Doküman düzeyinde dedup paragraf düzeyindeki tekrarı silmiyor. Vikipedi'nin ortak bölümleri ve
  TheAlgorithms'in kalıp kodu birden çok dokümanda kalıyor.
- Diller arası çeviri (Türkçe madde, İngilizce maddenin çevirisi) kelime örtüşmesiyle bulunamaz.

Neden kopya çıkmadı: kaynakları elle seçtim. Her kaynakta başlıklar tekrarsız. Kitapları aynı
PDF'ten bölüm bölüm aldım ve sayfa aralıkları çakışmıyor (registry'de 22 tekrar eden URL bu
bölümler; URL + sayfa aralığı tekrarsız). TheAlgorithms'te her dosya ayrı bir algoritma.

Erime (şimdiye kadar): 609 ham → 608 extraction → 608 temizleme → 586 filtreleme → 586 exact dedup
→ 586 near dedup.

## 19.10.2026 — FAZ 6 öncesi denetim (Vize Rehberi'ne karşı)

FAZ 6'ya geçmeden önce yaptıklarımı rehberin bölümlerine karşı yeniden kontrol ettim. Üç sorun buldum ve
düzelttim:

1. `--redo` tutarsızdı. 02 ileri adımlara geçmiş dokümanları yeniden işliyordu, 03 ve 04 işlemiyordu
   (ör. dedup'tan sonra 04'ü yeniden çalıştırmak 586 dokümanı yeniden filtrelemezdi). Artık her adımın
   `--redo`'su, o adıma ulaşmış bütün dokümanları işliyor: ileri adımlara geçmiş olanlar ve o adımda ya
   da sonrasında elenmiş olanlar dahil. Kural tek yerde (`scripts/utils/registry.py`, `reached`), testi
   `tests/test_registry.py`'de.
2. R6'nın kelime sözlüğü "excluded" durumundaki bütün dokümanları dışarıda bırakıyordu. Temizlik ilk
   çalıştığında filtre henüz yoktu, yani o gün sözlükte 22 doküman daha vardı; temizliği yeniden
   çalıştırmak farklı sözlükle çalışmak olurdu. Artık yalnızca temizlikten önce elenenler dışarıda.
3. Metadata (rehber §9): `publication_year` Vikipedi ve kod dokümanlarında boştu (551 doküman).
   Vikipedi'de indirdiğim sürümün son düzenleme yılını ham sayfanın alt bilgisinden okuyorum ("This page
   was last edited on 10 August 2026", "Sayfa en son … 8 Mayıs 2024 tarihinde değiştirildi"); 473
   sayfanın 473'ünde var. Yıl dağılımı (final 451 madde): 2020: 1, 2021: 2, 2022: 2, 2023: 5, 2024: 32,
   2025: 76, 2026: 333. TheAlgorithms için dosya bazında tarih yok (yalnızca commit `3935d28` kayıtlı);
   bu 100 dokümanda yıl boş kalıyor, tahmin etmiyorum.

Yeniden üretim testi: 02 `--redo` → 03 → 04 → 05 baştan çalıştırdım. `data/extracted` ve `data/cleaned`
altındaki 1.218 dosyanın 1.218'i bayt bayt aynı; temizlik raporu, kurallar raporu, 40 önce/sonra örneği
ve near_duplicates aynı; extraction raporu (süre sütunu hariç) aynı. Registry'de değişen tek sütun
`publication_year`. Eleme kayıtları: 23 (1 extract too_short, 17 filter too_short, 5 out_of_domain).
Testler: 50 geçti.

## 19.10.2026 — FAZ 6: Train / validation / test ayrımı

Yöntem (`scripts/06_split.py`): ayrımı doküman düzeyinde yapıyorum (rehber §10): bir dokümanın bütün
metni tek kümeye düşüyor. Chunk'lama bu fazda yok; instruction tarafında, ayrımdan sonra yapılacak.
Dokümanları kaynağa göre grupluyorum, her kaynağı kendi seed'iyle (`42:<kaynak>`) karıştırıp oranlara
göre bölüyorum. Böylece her kaynak her kümede var ve bir kaynağa doküman eklemek diğerlerinin atamasını
değiştirmiyor. Validation ve test sayısı yukarı yuvarlanıyor; 10 bölümlük kitap da 8/1/1.

Neden 80/10/10 (rehber 90/5/5'i "yaygın" diye veriyor, oranların değişebileceğini söylüyor): corpus
küçük (586 doküman). 90/5/5 ile test 31 doküman olurdu, Türkçe test dokümanı 3; 80/10/10 ile test 59,
Türkçe 6. Final döneminde modeli ölçerken test kümesinin çok küçük olması sonucu güvenilmez yapar.
Teslim ettiğim proje önerisi de 80/10/10 diyor.

Sonuç:

| Kaynak | Train | Validation | Test |
| --- | --- | --- | --- |
| İngilizce Vikipedi | 316 | 40 | 40 |
| TheAlgorithms/Python | 80 | 10 | 10 |
| Türkçe Vikipedi | 43 | 6 | 6 |
| Open Data Structures | 12 | 1 | 1 |
| An Open Guide to DSA | 9 | 1 | 1 |
| Erickson — Algorithms | 8 | 1 | 1 |
| Toplam | 468 | 59 | 59 |

Karakter payı: train %81,2, validation %8,8, test %10,0. Validation'daki kitap bölümleri: Erickson
"Introduction", ODS "Heaps", Open Guide "Dynamic Programming"; test'tekiler: Erickson "Greedy
Algorithms", ODS "Scapegoat Trees", Open Guide "Recursion". 10 alt konunun 9'u üç kümede de var;
"genel" (13 doküman) testte yok.

Doğrulama: 586 kaydın 586'sı tek dosyada (sızıntı yok); her kaydın `split` alanı dosyasıyla ve
registry'yle aynı; her `text` alanı `data/cleaned` dosyasıyla birebir aynı; boş metin, eksik
kaynak/URL/lisans 0. Kümeler arası en benzer doküman çifti bile Jaccard 0,26'yı geçmiyor (FAZ 5 ölçümü
bütün corpus için). İkinci çalıştırma üç JSONL'i ve registry'yi bayt bayt aynı üretti. Testler: 55
geçti (`tests/test_split.py` 5 test).

`token_count` bu fazda boş (null); FAZ 7'de tokenizer ile doldurulacak.

Erime: 609 ham → 608 extraction → 608 temizleme → 586 filtreleme → 586 exact dedup → 586 near dedup
→ 586 final (468 / 59 / 59).

## 19.10.2026 — FAZ 7: Token sayımı ve istatistik raporu (Corpus v0.9)

Tokenizer: final döneminde CPT/SFT için Qwen3 ailesini seçtim; `Qwen/Qwen3-4B-Base` tokenizer'ı
(rehber §10'daki örnekle aynı). Sürümü config'te sabitledim (revision `906bfd4`), başka bilgisayarda
da aynı sayılar çıksın. Yalnızca tokenizer dosyaları indi, model ağırlıkları değil. Sayım özel token
eklenmeden (`add_special_tokens=False`).

Sonuç (`reports/token_stats.json`):

| Küme | Doküman | Toplam token | Medyan | Ortalama | P95 | Max |
| --- | --- | --- | --- | --- | --- | --- |
| Tümü | 586 | 1.553.153 | 1.612 | 2.650 | 8.770 | 33.500 |
| Train | 468 | 1.261.090 | 1.691 | 2.695 | 8.736 | 33.500 |
| Validation | 59 | 135.865 | 1.355 | 2.303 | 7.327 | 11.909 |
| Test | 59 | 156.198 | 1.347 | 2.647 | 9.430 | 16.071 |

- 80.000 token'dan uzun doküman yok; en uzunu 33.500 token (Erickson bölümü). Chunk'lama eğitimde
  sequence length'e göre yapılacak (rehber §10: vizede kesinleşmesi zorunlu değil).
- Dil (token): İngilizce %89,5, kod %6,8, Türkçe %3,7. Türkçe pay karakterde %2,8, token'da %3,7:
  tokenizer Türkçeyi daha çok parçaya bölüyor (karakter/token: İngilizce 4,13, Türkçe 3,05;
  token/kelime: İngilizce 1,43, Türkçe 2,45).
- Kaynak payı (token): İngilizce Vikipedi %65,7, Erickson %11,5, ODS %7,3, TheAlgorithms %6,8,
  Open Guide %4,9, Türkçe Vikipedi %3,7. İstatistik raporu %50 sınırını aşan kaynak için uyarı yazıyor;
  bu payın gerekçesi (kitapların kapsamadığı konu çeşitliliği ve corpus hacmi, açık lisanslı Türkçe DSA
  metninin azlığı) Dataset Card'da yer alacak.

İstatistik raporu (`scripts/08_statistics.py` → `reports/statistics.md` ve `.json`): rehber §12'nin
özet tablosu, erime tablosu, eleme sebepleri, kaynak / dil / alt konu / split dağılımları ve token
istatistikleri. Rapor yazılmadan önce sayılar çapraz kontrol ediliyor: registry'deki elemeler ile
`exclusions.csv` aynı mı, ham − elenen = final mi, JSONL'deki dokümanlar registry'deki final
dokümanlarla aynı mı, token toplamı `token_stats.json` ile aynı mı. Tutarsızlık olursa rapor yazılmıyor.
Instruction ve manuel kontrol satırları FAZ 8 ve 9'da dolacak.

Örnek veri (rehber §13): `data/samples/` altına her split'ten seed'li 3 kısa kayıt (en çok 8.000
karakter) yazdım; depoya bunlar girecek, büyük dosyalar girmeyecek. Kaynakların lisansları (CC BY,
CC BY-SA, MIT) atıfla yeniden dağıtıma izin veriyor; her kayıtta `url` ve `license` var.

Doğrulama: 07 ve 08 ikinci kez çalıştırıldığında JSONL'ler, registry, token_stats, statistics ve örnek
dosyaları bayt bayt aynı. Testler: 60 geçti (`tests/test_statistics.py` 5 test: erime sayımı, eksik
eleme kaydının ve JSONL'de olmayan dokümanın yakalanması).

Sürüm: v0.9.

## 19.10.2026 — FAZ 8 hazırlığı: öğretmen model erişimi

Gemini API anahtarımı (Google AI Studio, ücretsiz katman) `.env` dosyasına ekledim; `.env` `.gitignore`
içinde. Anahtarın gördüğü modelleri listeledim (generateContent destekleyen 46 model) ve beş adaya tek
cümlelik Türkçe bir deneme isteği gönderdim ("Bağlı liste nedir?"):

| Model | Sonuç |
| --- | --- |
| gemini-2.5-flash (config'teki) | 404: yeni kullanıcılara kapalı, API gemini-3.8-flash'ı öneriyor |
| gemini-2.5-flash-lite | 404: yeni kullanıcılara kapalı |
| gemini-2.5-pro | 404: yeni kullanıcılara kapalı |
| gemini-3.5-flash | çalışıyor, 4,0 sn, doğru ve akıcı Türkçe |
| gemini-3.8-flash | çalışıyor, 4,4 sn, doğru ve akıcı Türkçe |

İki çalışan model de cevaptan önce düşünme token'ı kullanıyor (bu kısa soruda 448–556).

Ücretsiz katman sınırları (AI Studio → Rate Limit sayfası, 19.10.2026):

| Model grubu | Dakikada istek | Günde istek |
| --- | --- | --- |
| Gemini 3 / 3.6 / 3.7 / 3.8 Flash | 5 | 20 |
| Gemini 3.1 Flash Lite, 3.5 Flash Lite | 15 | 500 |

Hesap: 3.000 örnek için yaklaşık 3.000 üretim + 3.000 yargıç isteği (elenecekler için fazladan üretim
de gerekecek). Flash modelleriyle günde 20 istek bu işe yetmez. Flash Lite modelleriyle iki ayrı kota
(2 × 500/gün) kullanılabiliyor.

İki Lite modeli de denedim ("İkili arama ağacında iki çocuklu düğüm nasıl silinir?"): ikisi de doğru
(halef / selef düğümle değiştirme) ve akıcı Türkçe cevap verdi, 1,3–1,5 sn, düşünme token'ı yok.

Karar: üretici `gemini-3.5-flash-lite`, yargıç `gemini-3.1-flash-lite`. Farklı modeller seçmemin iki
nedeni var: her birinin kendi günlük kotası var ve yargıç, kendi ürettiği cevabı değerlendirmiyor.
Dakikalık sınırı 12'de tuttum (sınır 15). Günlük kota dolunca üretim duruyor, ertesi gün kaldığı yerden
devam ediyor. Lite modeller daha küçük olduğu için kaliteyi 20 pilot örnekte ölçeceğim; yetersiz
çıkarsa hedef sayıyı gerekçesiyle düşürmeyi değerlendireceğim (rehber §11 gerekçeli daha az örneğe izin
veriyor). Faturalandırma açmıyorum; üretim ücretsiz katmanda kalacak.

## 19.10.2026 — Corpus düzeltmeleri (instruction pilotunda bulundu)

Pilot örneklerini kaynak passage'larla karşılaştırırken corpus'ta iki sorun buldum ve kökünden düzelttim:

1. Kaynakça satırları: 27 İngilizce ve 1 Türkçe Vikipedi maddesinde "- ↑ Landau, E. (1924) …" biçiminde
   363 dipnot satırı kalmıştı (corpus'un %0,85'i). FAZ 3'te "8 maddede kaynakça sonda kaldı" diye
   kaydetmiştim; asıl kalan bunlar: R8 kaynakça başlığından keserken başlıktan önceki ("Notes" altındaki)
   dipnotlara dokunmuyordu. Pilotta bu satırlardan "Landau'nun 1924 çalışması nedir?" gibi işe yaramaz
   sorular çıktı. R8'e ekledim: '↑' ile başlayan dipnot satırları silinir. '↑' corpus'ta yalnızca bu
   satırların başında geçiyor (363/363). Doğrulama: her değişen dokümanın eski hâlini yeniden ürettim ve
   satır satır karşılaştırdım; 33 dokümandan tam 363 '↑' satırı silindi, başka hiçbir satır değişmedi.
2. HTML üs ve indisleri: Vikipedi üsleri ve indisleri çoğu zaman formül olarak değil `<sup>`/`<sub>`
   etiketiyle yazıyor; trafilatura etiketi atınca "2ⁿ" → "2n", "x³" → "x3", "log₂" → "log2" oluyordu
   (pilotta "test sayısı 2n'e düşer" cümlesi). 271 sayfada 714 sınıfsız `<sup>` ve 2.370 sınıfsız `<sub>`
   var. PDF'te yaptığım gibi TeX gösterimiyle yazıyorum: "2^n", "log_2", "x_{i+1}". Dipnot ("[1]") ve
   şablon ("[citation needed]") işaretleri sınıflı etiketler; onlara dokunulmuyor. Doğrulama: 216 dosya
   değişti, 3.134 işaret eklendi; işaretler çıkarılınca 215'i eski metinle bayt bayt aynı. Kalan 1 dosyada
   (Pancake graph) fark bir kazanç: trafilatura'nın önceden attığı "The γ(P_n) genus of P_n is:"
   satırı artık geliyor. Open Guide (HTML) da düzeldi: "O(n^2)", "F_{n−1}".

Bu iki düzeltmeden sonra 02 → 08 baştan çalıştı. Elemeler, dedup ve split aynı kaldı (586 final,
468/59/59). Yeni toplamlar: 6.259.618 karakter, 1.029.967 kelime, 1.535.759 token (medyan 1.596, p95
8.321, max 33.500). İngilizce Vikipedi'nin token payı %65,3, Türkçe pay %3,7. Dedup kalibrasyon
CSV'sindeki 11 çiftin Jaccard değeri küçük ölçüde değişti (ortak dipnot satırları gitti); değerleri
güncelledim, etiketler aynı kaldı. Bütün çiftlerde en yüksek Jaccard hâlâ 0,2607; 0,85 kararı değişmedi.
Testler: 72 geçti.

## 19.10.2026 — FAZ 8a: Instruction üretim altyapısı ve pilot

Passage bölme (`scripts/utils/chunking.py`): 250–700 token, yalnızca satır sonlarından kesiliyor. HTML'de
her satır bir paragraf; PDF'te cümle sonları ve bölüm başlıkları; kodda boş satırlar (fonksiyon arası)
tercih ediliyor. Sonuç: 2.885 passage, medyan ~570 token. Parçalar birleştirilince metin aynen geri
geliyor; yalnızca 30 dokümanın sonundaki 125 token'dan kısa artıklar soru üretimine alınmıyor.

Planlayıcı (`scripts/09_generate_instructions.py`): 3.000 × 1,15 = 3.450 görev (doğrulamada elenecekler
için %15 fazla). Görev türü yalnızca uygun passage'a veriliyor: kod okuma ve hata bulma art arda en az 3
kod/sözde kod satırı olan passage'a (Vikipedi formül satırları kod sayılmıyor), karmaşıklık analizi
karmaşıklıktan söz edene, algoritma izleme adım adım anlatılan bir algoritma/işlem içerene. Kaynakça
ağırlıklı passage'lar planlanmıyor. Doküman başına en çok 40 görev; with_context oranı tam 0,40. Aynı
passage'ın görevleri tek istekte üretiliyor (en çok 3): 1.180 istek, günde 500 istekle yaklaşık 2,5 gün.
bilgi_yetersizligi'nin yarısı (104) alan dışı sorular (22 tohum konudan; işletim sistemi, veritabanı iç
yapısı ve NP-tamlık ispatları da var), yarısı passage'da cevabı olmayan sorular.

Prompt'lar (`config/prompts/`): ortak kurallar (`_common.md`) + 10 görev türü dosyası, her birinde
kurallar ve doğru bir örnek (rehber Hafta 5: her tür için örnek). Stack/heap karışmasın diye "yığıt
(stack)", "yığın (heap)" zorunlu.

Pilot dört turda olgunlaştı (her turda 20 örnek, toplam 40 istek):

| Tur | Bulgu | Düzeltme |
| --- | --- | --- |
| 1 | LaTeX'li passage'da model JSON'u bozdu (`\log` kaçışsız) | API'den şemaya bağlı yapılandırılmış çıktı istiyorum |
| 1 | Kaynakça listesinden "Landau kimdir?" soruları | Corpus'tan dipnot satırları silindi; kaynakça ağırlıklı passage planlanmıyor |
| 1 | İzleme görevi izleme değil; "yığıt (heap)" terim hatası; tanımı passage'da olmayan kavram | Prompt'lar sıkılaştırıldı |
| 2 | Sözde kod Python'a çevrilirken hata girdi (dilim kuralı) | Kod içerikteki dilinde kalıyor |
| 2 | "Metinde yok" sorusunun yarısı metinde vardı, cevap çelişkiliydi | Alt tür kuralları netleştirildi |
| 3 | Bir istek hatasız ama boş yanıt döndü | Boş yanıt geçici hata sayılıp yeniden deneniyor |
| 3 | `\text` JSON'da TAB+"ext" oldu (`\t` geçerli kaçış) | Matematik ters bölüsüz yazılıyor; kontrol karakteri içeren çıktı reddedilip yeniden üretiliyor |
| 4 | 17 iyi, 2 zayıf, 1 kötü (hata eklenmemiş hata bulma sorusu) | FAZ 8b doğrulamasına bırakıldı |

Son pilot (`reports/instruction_pilot.md`): 20 örnek, 9 görev türü + alan dışı alt türü; kontrol
karakteri ve ters bölü 0. İzlemeleri ve kod çıktılarını elle hesapladım (Gosper i=2 → T_0; IDA* yol
kontrolü hatası).

Kabul testleri (FAZ 8):
- API anahtarı yokken: "GEMINI_API_KEY bulunamadı …" mesajıyla duruyor, kayıt yazmıyor.
- `--limit 20`: 20 ham kayıt (`data/instruction/generated_raw.jsonl`, her istekten sonra append + fsync).
- Kesinti: süreç üretimin ortasında zorla öldürüldü (5 kayıt yazılmıştı); yeniden çalıştırınca yalnızca
  eksik 15 kayıt üretildi; üçüncü çalıştırma 0 istek. Yinelenen anahtar yok, yarım satır yok.

Kota: bugün 40/500 istek kullanıldı. Testler: 72 geçti.

## 19.10.2026 — FAZ 8b: Tam üretim başladı, doğrulama ve derleme

Pilotu ve prompt'ları onayladım, tam üretimi başlattım (`reports/logs/generation_day1.out`). Günlük 500
istekle üç günde biter; kota dolunca script duruyor, ertesi gün kaldığı yerden sürüyor.

Öğretmen ve yargıç modelin ortak istemcisini (kota, bekleme, yeniden deneme, istek günlüğü)
`scripts/utils/llm.py`'ye taşıdım; 09'un davranışı değişmedi.

`scripts/10_verify_instructions.py` — kontroller bu sırayla, ilk takılan sebep kodu yazılıyor:

| Aşama | Sebep kodu | Ne yakalar |
| --- | --- | --- |
| auto_check | schema_error | eksik alan, kaynaksız passage örneği, kaynaklı alan dışı örnek |
| auto_check | too_much_noise | U+FFFD / kontrol karakteri, gürültü oranı > 0,15 (corpus'la aynı ölçü) |
| auto_check | too_short / too_long | talimat 8–800, cevap 40–1.200 Qwen3 token dışında |
| auto_check | invalid_json_quiz | geçersiz JSON, A–D dışında ya da aynı şık, geçersiz doğru şık |
| auto_check | wrong_language | talimat ya da cevabın kod dışı kısmı Türkçe değil |
| auto_check | task_mismatch | bağlamsız talimat ders içeriğine atıf yapıyor; hata bulma talimatında kod yok ya da kod içeriğin birebir kopyası |
| auto_check | duplicate_instruction | talimat kelime kümesi Jaccard ≥ 0,90 (MinHash aday + gerçek Jaccard); bağlamlıda yalnızca aynı passage |
| judge | not_grounded / judge_rejected / task_mismatch | yargıç model kararı |

Uzunluk sınırlarını ilk 179 kayda bakarak koydum: cevaplar 59–520, talimatlar 12–231 token. Sınırlar
bilerek geniş; doğal uzunluk farkını değil, yarım kalmış ya da kontrolden çıkmış çıktıyı yakalamak için.
Planladığım listeye iki sebep kodu ekledim: too_much_noise (rehber §12: bozuk karakter oranı) ve
task_mismatch (örnek görev türünün biçimine uymuyor).

Otomatik kontrolleri ilk 294 kayıtta çalıştırıp elenenlerin hepsini tek tek okudum:
- "Metne atıf yapan bağlamsız talimat" 6 örnek, 6'sı gerçekten hatalı ("Ders içeriğinde verilen ağaç
  üzerinde…" — öğrenci içeriği görmüyor). "metin" kelimesini tek başına aramıyorum: dizgi eşleme
  konusunda "bir metinde deseni ara" geçerli bir soru.
- Hata bulma: ilk denemede "kodun bütün satırları içerikte var" kuralı 6 örneği eledi, 5'i yanlıştı. Hata
  satır silerek, iki satırın yerini değiştirerek ya da içerikte başka yerde geçen bir satırı yazarak
  konunca da bütün satırlar içerikte bulunuyor. Kuralı "kod, içerikteki bir bölümün satırı satırına
  kopyası" olarak değiştirdim; kalan tek örnek gerçekten hata konmamış örnekti. Kod bloğu olmayan iki
  "hata bulma" örneği de gerçekten kavram sorusuydu.
- Dil tespiti ilk hâliyle cevapların 120/328'ini hiç değerlendirmiyordu: Türkçe düzyazıdaki ";" satırı kod
  saydırıyordu. Artık yalnızca kod blokları, satır içi kod, girintili satırlar ve kod anahtar kelimesiyle
  başlayan satırlar çıkarılıyor. Bir Türkçe talimat "ca" (Katalanca) çıktı: parantez içindeki İngilizce
  terimler kısa metni yanıltıyordu. Parantez içi terimleri dil tespitinden çıkarıyorum ve Türkçe olasılığı
  en az 0,20 ise metni Türkçe sayıyorum. İngilizce bir cevap hâlâ "en" olarak yakalanıyor (testte var).
- Talimat tekrarı: 2 çift, ikisi de birebir aynı soru.

Yargıç: `gemini-3.1-flash-lite`, temperature 0, prompt `config/prompts/judge.md`. Her örnek için önce kısa
gerekçe, sonra supported / answers_instruction / task_type_ok / states_limit / answer_in_passage alanları.
Aynı passage'ın örnekleri tek istekte yargılanıyor; alan dışı örnekler 10'arlı gruplar hâlinde. Kararlar
`data/instruction/judge_results.jsonl`'de saklanıyor (model ve prompt özetiyle); script yeniden
çalışınca aynı karar için istek atmıyor.

Yargıcı önce elle değerlendirdiğim 20 pilot örnekte denedim: 19'unda kararı benimkiyle aynıydı (kötü #2 ve
tür uyumsuz #13 reddedildi, 17 iyi örnek kabul edildi). Kaçırdığı #17 somut girdisi olmayan bir
izlemeydi. Bütün izleme örneklerine (37) bakınca sorun yaygındı: üçte birinde somut girdi yok, biri
tıp stajyeri yerleştirmesinin tarihçesi hakkında. Yargıç prompt'unda izleme tanımını netleştirdim (somut
değerler + her adımda ara durum; sözde kod satırlarını sırayla anlatmak izleme değil). Sonra:
- Pilot: 20/20 benim kararımla aynı.
- Girdisi somut olmayan 15 izleme: 15'i reddedildi.
- Talimatı somut 22 izleme: 18'i kabul, 4'ü reddedildi. Dördünü okudum: biri gerçek hesap hatası
  (bubble sort'ta "5 ve 2 yer değiştirir", doğrusu 5 ve 1), biri izleme sayılmayacak kadar yüzeysel
  (clone), ikisi sınırda (splay ağacı ve Scheme izlemesi ara durumu göstermiyor). Yargıç sınırda
  örnekte reddetme yönünde; rehber §12'ye uygun ("kaynakla doğrulanamayanı çıkarın").

Üretim prompt'unu üretimin ortasında değiştirmedim; değiştirseydim setin içinde iki prompt sürümü
karışırdı. İzleme türünde elenme oranı yüksek olacak; bütün yargı bittikten sonra tür bazında açığı
ölçüp eksik türler için ek üretim planlayacağım.

Üretim sürerken yargıç kotasını boşa harcamamak için yargıcı `--judge-only` ile çalıştırıyorum: yalnızca
karar topluyor, `reports/exclusions.csv`'ye dokunmuyor (09 da o dosyaya yazıyor; iki script aynı anda
değiştirmesin). Eleme kayıtları üretim bittikten sonra tek çalıştırmada yazılacak.

`scripts/11_build_instruction_dataset.py`: her örnek kaynak dokümanının corpus split'ini alıyor (aynı
dokümandan gelenler tek kümede, corpus test dokümanından üretilen örnek train'e girmiyor); kaynağı olmayan
alan dışı örnekler 06'daki seed'li oran fonksiyonuyla dağıtılıyor. id'ler anahtar sırasıyla INS_00001'den.
Derleme sonunda sızıntı ve id kontrolü yapıyor, yargıç kararı bekleyen örnek varsa derlemeyi reddediyor.
`instruction_{train,validation,test}.jsonl` SFT biçiminde (messages); bağlamlı örnekte kullanıcı
mesajı "Ders içeriği:\n{passage}\n\n{talimat}".

`08_statistics.py`'ye instruction için erime tablosu (planlanan → üretilen → otomatik kontroller → yargıç
→ manuel kontrol → final), sebep kodları, tür bazında planlanan/elenen/final, token dağılımı ve
model/prompt özeti ekledim. Bütün zinciri (10 → 11 → 08 → 12 → 13) gerçek dosyalara dokunmadan bir kopya
üzerinde uçtan uca denedim. Bu denemeden önce 10'u iki kez gerçek dosyada çalıştırmıştım; o
çalıştırmaların `exclusions.csv`'de bıraktığı 12 eski satırı 08'in "aynı örnek iki kez elenmiş"
kontrolü yakaladı, sildim.

FAZ 9 araçlarını da hazırladım (12 örneklem, 13 kalite raporu, `run_all.py`). Rehber §12'deki sorulara
göre planladığım sütunlara iki sütun ekledim: corpus'a no_broken_chars ("bozuk karakter var mı"),
instruction'a answers_instruction ("cevap talimatı gerçekten karşılıyor mu"). 12, doldurulmaya başlanmış
CSV'nin üzerine yazmıyor.

Testler: 90 geçti.

## 19.10.2026 — Benzer açık veri setleri (rehber Hafta 1)

Kaynak araştırmasında (12.10) metin kaynaklarına bakmıştım, hazır veri setlerine bakmamıştım. Bu açığı
kapattım. Bulduklarımın sayfalarını açıp içerik ve lisansı kontrol ettim:
- CLRS-Text (arXiv 2406.04229, 2024): 30 klasik algoritma için yürütme izi üreten araç, İngilizce, hazır
  veri değil üretici kod. İzleme görevime en yakın çalışma ama yalnızca sabit biçimli iz.
- CodeAlpaca-20k: 20.022 İngilizce kod talimatı (CC BY 4.0), genel programlama.
- InstrucTurca: ~2,58 milyon Türkçe talimat, İngilizce setlerin makine çevirisi (CC BY-SA 4.0), genel amaçlı.
- MMLU college_computer_science (116 soru, MIT) ve Türkçe çevirisi mmlu-tr (113 soru, Apache-2.0):
  değerlendirme seti. TurkishMMLU'da bilgisayar bilimi konusu yok (9 lise dersi).

Sonuç: Türkçe, DSA'ya özel ve kaynağa izlenebilir açık bir instruction seti bulamadım; projenin
dolduracağı boşluk bu. MMLU college_computer_science / mmlu-tr, final dönemindeki "modelimiz başarılı mı?"
sorusu için kendi test kümelerimin yanında dış bir ölçüt olabilir (rehber §11). README'ye tablo olarak
ekledim.

## 20.10.2026 — Ara ölçüm ve ek üretim planı

Yargıç sabah 09:20–09:38 arasında 503 hatası almadan çalıştı (dün akşam 21:00 sonrasında, ABD'de iş
saatlerinde, 68 kez "model yoğun" hatası alıp yavaşlamıştı). Ana üretimin ilk 1.568 örneğinin yargısı
bitince her türün doğrulamadan geçme oranını ölçtüm (dosyaya yazmadan, bellekte):

| Tür | Geçme oranı | Bu oranla tahmini final | Hedef |
| --- | --- | --- | --- |
| algoritma_izleme | %48,5 | ~201 | 360 |
| hata_bulma | %80,4 | ~222 | 240 |
| karmasiklik_analizi | %88,2 | ~304 | 300 |
| diğer yedi tür | %93–98 | hedefin üstünde | |

Toplam tahmin ~3.050, yani hedefi tutuyor; ama izleme payı %12 yerine ~%6,6 kalıyordu. Geçme oranını
passage türüne göre ayırdım:

| Passage | İzleme | Hata bulma |
| --- | --- | --- |
| Kod dosyası (TheAlgorithms) | %76 | %100 |
| Kod bloklu metin | %43 | %73 |
| Düzyazı | %36 | — |

Karar: Ana plana dokunmadan ek plan (`config.instruction.top_up`): 280 izleme, 30 hata bulma. Ek görev,
ana planda o türü almamış passage'a veriliyor; önce kod dosyalarına, sonra kod bloklu metne. Gerçek
passage'larla deneme: ana plan birebir aynı (3.450 anahtar), 310 ek görev (izleme 113 kod dosyası + 167
kod bloklu metin, hata bulma 30 kod dosyası), 286 istek. Beklenen: izleme ~360'a, hata bulma ~250'ye
çıkar. Ek görevler ana planın arkasından üretiliyor. Testler: 91 geçti.

## 20.10.2026 — Ağ hataları örnek eletmesin

Yargıcın bugünkü çalışmasında 27 hata kaydı oluştu: 503 "model yoğun" (7), sunucunun bağlantıyı kesmesi (5),
DNS çözülememesi (5), bağlantı zaman aşımı (5), bağlantının sıfırlanması (3) ve benzerleri. Hepsi bağlantı
ya da sunucu kaynaklı. Betik bunları "yargıç geçerli karar vermedi" denemesi sayıyordu; aynı örnekte iki
kez olsaydı örnek, kendisinde kusur olmadığı hâlde judge_rejected ile elenecekti (8 örnek bir denemesini
böyle harcamıştı, elenen olmadı). Üretimde de aynı mantık vardı (oradaki 18 hatanın hepsi modelin bozuk
çıktısıydı, ağ hatası yoktu).

Düzeltme (`scripts/utils/llm.py`, 09, 10): ağ hataları da beklenip aynı çalıştırmada yeniden deneniyor;
yeniden denemelere rağmen kalan API/ağ hatası `kind: api_error` olarak kaydediliyor ama deneme sayılmıyor,
örnek sonraki çalıştırmada yeniden deneniyor. Eski kayıtlar sınıf adından ("ConnectError: ...") tanınıyor.
Kontrol: 27 yargıç hatasının 0'ı, 18 üretim hatasının 18'i deneme sayılıyor. Testler: 92 geçti.

## 22.10.2026 — Otomatik kontrollerin bütün sette gözden geçirilmesi

19.10'da otomatik kontrollerin elediklerini ilk 600 kayıtta okumuştum; üretim 3.730 kayda çıkınca hepsine
yeniden baktım. "Çok kısa" ile elenen 7 örneğin hepsi gerçekten hatalı: yarıda kesilmiş cevap ("…tüm",
"..."), hata bulma etiketli "Euler hangi yılda?" sorusu. "Yanlış dil" ile elenen 3 örnekten ikisi doğru,
biri yanlıştı: Türkçe bir Viterbi talimatı, içine gömülü Python sözlükleri (`{"Healthy": 0.6, ...}`)
yüzünden İngilizce sayılmıştı. Dil tespitinden önce tırnak içindeki dizgileri ve `[...]`, `{...}`
değerlerini çıkarıyorum.

Doğru elenen iki örnek başka bir sorunu gösterdi: Türkçe karakter kullanmadan yazılmış Türkçe
("Baslangicta dizi ... dongu calisir"). Dil tespiti bunu çoğunlukla Türkçe sayıyor. Bütün sette 15 cevap ve
16 talimat böyle, çoğu izleme örneği. Türkçe cevap verecek bir model için kötü örnek; model yanlış yazmayı
öğrenir. Kural: 60 harften uzun Türkçe düzyazıda hiç ç/ğ/ı/ö/ş/ü yoksa wrong_language. Yakaladığı 17
örneğin hepsini okudum, hepsi bu biçimde ("sutunlar", "dugum", "Yukaridaki metne gore"); ayrıca
"Yukaridaki" yazılışı metne atıf kontrolünü de atlatıyordu. Testler: 93 geçti.

## 22.10.2026 — FAZ 8b sonucu: Instruction Dataset derlendi

Üretim 4 günde bitti (19–22.10; ücretsiz katman, günde 500 istek): 3.760 görevden 3.757 örnek; 3 görev iki
denemede de geçersiz çıktı verdi (generation_error). Yargıç ABD iş saatlerinde sık sık 503 "model yoğun"
hatası aldı; Türkiye saatiyle sabah erken saatlerde hiç almadı. Oturum kapanınca arka plandaki işler
iki kez durdu; resume sayesinde kayıp olmadı.

Doğrulama (`10_verify_instructions`, tam çalıştırma): 3.757 → otomatik kontroller 128 eledi (task_mismatch
92, wrong_language 20, too_short 8, duplicate_instruction 8) → yargıç 366 eledi (task_mismatch 147,
judge_rejected 140, not_grounded 79) → 3.263 örnek.

Derleme (`11_build_instruction_dataset`): train 2.630 / validation 309 / test 324. Her örnek kaynak
dokümanının corpus split'inde; sızıntı kontrolü ve `run_all` bütünlük kontrolleri temiz. with_context
%40,7. Örnek başına token medyanı 300, en çok 1.293; toplam 1.447.785.

Tür dağılımı ek planla hedefe yaklaştı: algoritma_izleme %11,7 (hedef %12; ek plan olmasaydı ~%7),
hata_bulma %7,6 (hedef %8), kavram_aciklama %18,4 (hedef %18), bilgi_yetersizligi %6,2 (alan dışı 101,
metinde yok 100). Hedef 3.000'in üstünde.

Final setten rastgele 5 örneği okudum: bisect_left izlemesi elle doğruladım, alan dışı ret iyi; bir
karmaşıklık sorusu cevabı soruda veriyor (zayıf, yargıç geçirmiş), bir cevapta yazım hatası ("Tetratin").
Yargıcın kaçırdığı zayıf örneklerin oranını FAZ 9'daki 200 örneklik manuel kontrol ölçecek.
Testler: 93 geçti.

## 22.10.2026 — Corpus manuel kontrolü ve v1.0 düzeltmeleri

`scripts/12_sample_for_manual_qc.py` corpus'tan kaynağa göre tabakalı 150 doküman seçti (seed 42; Vikipedi
EN 89, kod 26, Vikipedi TR 16, ODS 7, Erickson 6, Open Guide 6). Her dokümanın okuma dosyasını (metadata,
metnin başı, ortası, sonu) okuyup altı kontrolü işaretledim; her 0 için nedenini not ettim. Bu ilk tur v0.9
metni üzerindeydi (`reports/manual_qc_corpus_round1.csv`):

| Kontrol | Başarılı |
| --- | --- |
| readable | 150/150 |
| in_domain | 150/150 |
| extraction_ok | 135/150 |
| header_footer_clean | 139/150 |
| no_broken_chars | 145/150 |
| metadata_ok | 123/150 |
| hepsi | 98/150 (%65,3) |

Hataları türlerine ayırıp her birinin corpus genelindeki büyüklüğünü ölçtüm, sonra pipeline'ı düzelttim:

| Bulgu (örneklemde) | Corpus genelinde ölçüm | Düzeltme |
| --- | --- | --- |
| Yanlış alt konu (27 doküman): "Yığın sıralaması" → yigin_ve_kuyruk, "Recurrence relation" → yigin_ve_kuyruk, "Knapsack problem" → diziler | Eski kural örneklemde 123/150 doğru | Başlıkta en sonda biten eşleşme kazanır (Türkçe ve İngilizce tamlamada asıl ad sondadır); parantezli açıklama atılır; kod dosyasında klasör yolu kullanılır ("sorts/", "dynamic_programming/"); genel kelimeler ("search", "list") yalnızca başlıkta sayılır; listelere alanın terimleri eklendi (`config/subtopics.yaml`). Örneklemde 146/150. Örneklem dışında alt konusu değişen 64 dokümanın hepsine baktım; "Heapsort" → sıralama, "Levenshtein distance" → DP, "Master theorem" → karmaşıklık gibi |
| PDF'te sayfa başlığı kalıntısı: pseudocode ortasında "DualArrayDeque: Building a Deque from Two Stacks", paragraf ortasında "8.7. Relax ALL the Edges: Bellman-Ford" | R4 eşiği (5 sayfa) birkaç sayfalık bölümlerin başlığını yakalamıyordu | R4'e iki kalıp: sayfa üstünde "§2.1" varsa yanındaki satır; sayfanın ilk satırı "8.3. Başlık" biçimindeyse (gerçek bölüm başlığı numarayı ayrı satıra yazıyor). 174 satır silindi; hepsini okudum, hepsi bölüm adı; gerçek başlıklar ("2.7 / Discussion and Exercises") korunuyor |
| Satır sonu tiresi birleşmemiş ("inte-\|gers", "op-\|erations") | PDF kitaplarında 100 yer | R6'nın kod koruması yalnızca yapısal kod işaretlerine bakıyor (girinti, kod anahtar kelimesi, ←, :=, ==); "{0,...,2^w −1}" ya da "remove()" içeren düzyazı artık kod sayılmıyor. 86 birleşmenin hepsi doğru; kalan 13 yer gerçek kod işareti içeriyor |
| Vikipedi'de kayıp listeler ("Examples of addressable heaps include:" sonrası boş) | ':' ile biten paragraftan sonraki listelerin 25/507'si kayıp | Liste öğelerindeki bağlantılar düz metne çevriliyor (trafilatura bağlantı yoğun blokları atıyordu). 10/507'ye indi |
| Vikipedi'de kayıp ya da girintisi bozuk kod (Batcher odd–even mergesort, Overlapping subproblems; İkili arama ağacı'nın Python kodu girintisiz) | Renklendirilmiş kod blokları ve kod içeren düzen tabloları (9 maddede 40 tablo) | Renklendirilmiş bloklar düz metne çevriliyor (satır numaraları atılıyor); içinde kod olan tablolar hücre hücre açılıyor. 14 maddede kod geri geldi ya da girintisi düzeldi, 9 maddede tablolardaki kod geldi (AVL tree, Binary search tree, Recursion, Trie ...); eklenen satırların hepsi kod |
| Formül parçası kayıp: "O(√)" | 22 sayfada {{radic}} şablonu, 34 boş kök | Kök altı ifade korunuyor ("√n", çok parçalıysa "√(n log n)"). 34 → 1 |
| Kaynak işaretleri ("örneğidir.[1]", "[4]:459", "[citation needed]") | Corpus'ta 6.505 işaret | Çıkarımda siliniyor (gösterdikleri kaynakça zaten R8'de kesiliyor). Kalan 280 "[n]" eşleşmesi dizi indisi (A[1], a[9]), içerik |
| Sonda kalan kaynakça/See also (6 doküman) | 17 maddede "See also", 44 ISBN satırı | R8: başlıktan sonra künyeye benzemeyen en çok 2 uzun satır varsa da kesiliyor; düzyazının önünde "History" gibi bir içerik başlığı varsa kesilmiyor (Segment tree korunuyor). Yeni kesilen 32 maddenin kesilen kısımlarını okudum, hepsi kaynakça/bağlantı/not |
| Telaffuz kalıntısı "trie (//, // ⓘ)" | 4 madde | Boş telaffuz parantezi ve "(//," kalıntısı siliniyor. Kalan 1: "deque — // DEK)"; genel bir kural koddaki "//" yorumlarını bozabileceği için dokunmadım |

Ayırmada bir kırılganlık da çıktı: liste düzeltmesinin bir ara aşamasında bir doküman ("Algorithmic paradigm")
eşiği geçip corpus'a girince İngilizce Vikipedi'nin 117 dokümanı küme değiştirdi; grup listesi seed'le
karıştırılıyordu. `06_split.py` artık her dokümanı kimliğinin seed'li özetine göre sıralıyor (baştan test,
sonra validation, kalanı train): bir doküman eklemek ya da çıkarmak yalnızca sınırdaki bir iki dokümanı
yer değiştirtir (testi var). Final dönemde corpus büyüse de test kümesi kararlı kalır. Bu değişiklik
kümeleri bir kez yeniden dağıttı.

Corpus v1.0 (02 → 08 baştan): 586 doküman (aynı sayı; "Algorithmic paradigm" listeleri gelince 500
karakteri geçti, "Derin öncelikli arama" kaynak işaretleri ve "Ayrıca bakınız" listesi gidince 480 karaktere
indi ve too_short ile elendi), 1.028.018 kelime, 1.512.566 token, 470/58/58. Türkçe doküman 55 → 54
olduğu için Türkçe test kümesi 6'dan 5'e indi. Bütün çiftlerde en yüksek Jaccard hâlâ 0,2607; dedup eşiği
kararı değişmedi (kalibrasyon CSV'si v0.9 metniyle, değerler yakın).

İkinci tur: aynı 150 dokümanı v1.0 metniyle yeniden okudum (12 `--refresh-corpus` aynı listeyi korur).
İlk turda 0 aldığım her kontrol için düzelip düzelmediğine baktım; metni değişen diğer dokümanlarda
kaynak işareti silinmesi dışındaki her farkı okudum:

| Kontrol | 1. tur (v0.9) | 2. tur (v1.0) |
| --- | --- | --- |
| extraction_ok | 135 | 144 |
| header_footer_clean | 139 | 149 |
| no_broken_chars | 145 | 146 |
| metadata_ok | 123 | 146 |
| hepsi | 98 (%65,3) | 135 (%90,0) |

Kalan 15 hata: PDF şekil etiketlerinin metne dökülmesi (3), Erickson'un glif kodlamasından bozuk aksan ve süs
glifi (2), alt konu (4: "Introduction", "Algoritma" gibi genel maddeler ve iki yanıltıcı başlık), veri tablosu
kaybı (1, tablolar kapsam dışı), örnek değer kaybı (1), dipnotun paragrafa karışması (1), kaynak sayfadaki
anlamsız karakter (1), kenar kutusu yazısı (1), telaffuz kalıntısı (1). Testler: 94 geçti.

## 22.10.2026 — Instruction manuel kontrolü

`scripts/12_sample_for_manual_qc.py` final setten görev türüne göre tabakalı 200 örnek seçti (seed 42; her türden
en az 5). Her örnekte talimatı, cevabı ve örneğin üretildiği passage'ı okudum; beş kontrolü işaretledim, her 0
için nedenini not ettim (`reports/manual_qc_instruction.csv`). İzleme ve hesap içeren cevapları elle yeniden
hesapladım (ör. sırt çantası tablosu, insertion sort ve cocktail sort adımları, master teoremi). Bir hata bulma
örneğinde "hatalı" ve "düzeltilmiş" kodu kendi yazdığım küçük bir testle 39 dizi × 210 değerde çalıştırdım:
sonuçlar aynıydı, yani konan değişiklik hata değildi.

| Kontrol | Başarılı |
| --- | --- |
| instruction_clear | 192/200 |
| response_correct | 186/200 |
| grounded_in_source | 189/200 |
| answers_instruction | 194/200 |
| task_type_ok | 184/200 |
| hepsi | 157/200 (%78,5; %95 güven aralığı %72,3–%83,6) |

Hata türleri (başarısız 43 örnek, her örnek ana hatasına göre bir kez sayıldı):

| Hata türü | Örnek | Not |
| --- | --- | --- |
| Cevap yanlış | 14 | 7 olgu hatası (ör. Bellman–Ford'un ulaşılamayan negatif döngüyü de bulduğu, WAVL'ın AVL koşuluyla tanımlanması), 4 hata bulma (biri hiç hata konmamış koda hata uyduruyor), 3 izleme (sonuç doğru ama adımlar yanlış, ya da bir eleman atlanmış) |
| Hata bulmada hatanın yeri talimatta | 6 | "heap1 boş olduğunda yanlış sonuç veriyor" gibi: öğrencinin bulacağı bir şey kalmıyor |
| Bağlamsız talimat görünmeyen metne dayanıyor | 6 | "bu veri yapısının", "verilen bilgilere göre"; metni görmeyen öğrenci cevaplayamaz |
| Görev türüne uymuyor | 6 | karşılaştırma etiketli kavram sorusu, soru isteyen talimata çoktan seçmeli soru üretilmesi |
| Kaynağa dayanmayan ek | 5 | 2'sinde talimattaki kod kaynaktan bozuk kopyalanmış (bir satırda "×" yerine "−", tekrarlanan "return") |
| Eksik ya da yüzeysel cevap | 3 | "neden" sorusuna totolojiyle cevap |
| Yanıltıcı talimat | 3 | yanlış önkabul ("neden uygundur"), yanlış belirti |

Cevabı yanlış örnek oranı %7 (14/200; %95 güven aralığı %4,2–%11,4): yargıç modelin geçirdiği hatalı cevap
oranının tahmini. Görev türlerinde en zayıf hata bulma (16 örnekten 5'i her kontrolden geçti): hatayı talimatta
söyleme ve var olmayan hata uydurma bu türde toplanıyor. bilgi_yetersizligi 14/14, kavram_aciklama 28/33.

Örnek 141'de bir şey daha fark ettim: passage'ta "iki skorlama matrisi ailesi var:" cümlesinden sonra liste yok,
oysa v1.0 corpus'ta liste (PAM, BLOSUM) geri geldi. Instruction örneklerini v0.9'un passage'larından ürettiğim
için v1.0 düzeltmeleri passage'lara yansımadı. Ölçtüm: 1.319 farklı passage'ın 613'ü v1.0 metninde birebir
(boşluk farkı hariç) geçiyor, 430'unun tek farkı silinen kaynak işaretleri, 262'si %90'dan fazla aynı. Biri
(DOC_000239'un kaynakça bölümü, "See also / Notes / References" listesi) v1.0'da tamamen silinmiş; buna dayanan
2 bağlamlı örnek (B-tree'nin kaynakçasından soru ve iki yayını "karşılaştırma") yayımlanan corpus'a dayanmıyor.
Kural: passage'ın 5 kelimelik dizilerinden kaynak dokümanın v1.0 metninde bulunanların oranı 0,25'in altındaysa
örnek not_grounded ile (aşama build) çıkar. En düşük iki değer 0,019 ve 0,487, arası boş; eşik yalnızca bu
passage'ı ayırıyor. Satır bazında ölçmeyi de denedim, olmadı: uzun paragrafta tek bir "√" düzelmesi bütün
satırı farklı sayıyor (0,26 çıkan passage'ın tek farkı buydu). Set 3.263 → 3.261.

Kod okuma örneklerinde talimattaki kodun passage'ın birebir kopyası olup olmadığını da ölçtüm: 335 örneğin
187'sinde değil. Okuduklarımın çoğu meşru: yorumlar atılmış, kod kısaltılmış, bağlamsız örnekte model kendi
kodunu yazmış. Bozuk kopyayı bunlardan ayıran basit bir kural bulamadım; Instruction Card'a bilinen problem
olarak yazdım.

`13_qc_report` corpus için iki turu (v0.9 ve v1.0) yan yana yazıyor. Raporu kendi adımla çalıştırınca
başarısız 43 örnek manual_rejected ile setten çıkacak, 157'si manuel onaylı olacak. Testler: 96 geçti.

## 22.10.2026 — Çoktan seçmeli sorularda doğru şık dengesi

Instruction Card için sayıları çıkarırken çoktan seçmeli soruların doğru şıklarını saydım: 403 sorunun 244'ünde
doğru şık B, 79'unda A, 68'inde C, yalnızca 12'sinde D. Bu setle eğitilen model "emin değilsen B" kalıbını
öğrenir. Öğretmen modelin prompt'unda şık dağılımı hakkında bir kural yoktu.

Düzeltme derlemede (`11_build_instruction_dataset`): her soru için hedef harf, anahtarın seed'li özetinden
seçiliyor (bir örnek eklemek ya da çıkarmak diğerlerinin hedefini değiştirmiyor). Doğru şık o harfteki şıkla
yer değiştiriyor, açıklamadaki şık atıflarında ("B şıkkı doğrudur", "A, C ve D şıkları") iki harf karşılıklı
değişiyor. Önce açıklamalarda harflerin nasıl geçtiğini saydım: çoğu "X şıkkı / X seçeneği", ama harf içerik
olarak da kullanılıyor ("A matrisi", "D böleni", "A[j]", "B-ağaçları", "minimum kesim C'den"). Soruda ya da
şıklarda tek başına harf geçen, ya da açıklamasında şık atfı olmayan bir harf bulunan sorulara dokunulmuyor
(29 soru). "ilk şık", "son seçenek" gibi sıra atfı hiç yok.

Sonuç: 281 soru taşındı, doğru şık A 89 / B 122 / C 104 / D 88. Taşınan her soruda yeni doğru şıkkın metninin
eski doğru şıkla aynı olduğunu ve şık kümesinin değişmediğini programla denetledim (281/281); altısını baştan
sona okudum, açıklamalar yeni harflerle tutarlı. Manuel kontrolde okuduğum örneklerin harfleri de bu yüzden
CSV'dekinden farklı olabilir; içerik aynı. Testler: 98 geçti.

## 22.10.2026 — Kalite raporu ve teslim hazırlığı

`13_qc_report`'u kendi adımla çalıştırdım: corpus 135/150, instruction 157/200 onay, 43 ret. İlk denemede
sanal ortamı etkinleştirmeyi unuttuğum için sistem Python'u kullanıldı; rapor yazıldı ama 11, sistemdeki
uyumsuz `transformers` / `huggingface_hub` sürümleri yüzünden tokenizer'ı yükleyemedi. 11 ve 08'i sanal
ortamda çalıştırdım: Instruction Dataset v1.0 3.218 örnek (2.584 / 325 / 309), `run_all --check-deliverables`
temiz. README'ye sanal ortam uyarısı ekledim.

Depoda veri dosyaları olmadığı için `data/samples/`'a her görev türünden bir instruction örneği ekledim
(08 yazıyor; seed'li, 400 token'dan kısa). On örneği okudum; hepsi doğru (izlemeyi elle kontrol ettim).

Veri paketi (Rehber §13: büyük veri depoya girmez, yeri README'de): `data/final/` ve `data/instruction/`
(17 dosya, 49 MB) tek zip'te, 10,6 MB, içinde SHA256SUMS.txt; GitHub Releases'e `v1.0` olarak yüklenecek.
Ham veri (111 MB) paylaşılmıyor; manifest ve indirme günlüğüyle yeniden indirilebiliyor.

## 22.10.2026 — Instruction etiketlerinin ikinci okuması

Sunumdan önce 200 örneği, özellikle onayladığım 157'sini baştan bir kez daha okudum; izleme ve kod çıktılarını
yeniden hesapladım. İki tür tutarsızlık buldum ve 6 etiketi değiştirdim (`reports/manual_qc_instruction.csv`,
notlarda "ikinci okumada düzelttim"):

- **Küçük kusur değil, yanlış bilgi (3):** ilk turda "küçük kusur" diye geçtiğim cümleler aslında yanlış bilgi
  veriyordu. Bağlı liste sorusunun açıklaması yanlış şıkları "bağlı listelerin avantajları" sayıyor
  (DOC_000146:0); Kirkpatrick–Reisch sorusunun açıklaması A şıkkını yanlış anlatıyor (DOC_000378:3); library sort
  izlemesi hiçbir elemanın kaymadığı örnekte "birkaç eleman kaydırılır" diyor (DOC_000415:0).
  Ölçüt: açıklamada ya da izlemede yanlış bir ifade varsa response_correct = 0; yalnızca terim, yazım ya da
  üslup kusuru varsa 1.
- **Hata bulmada aynı ölçüt (3):** ilk turda hatanın yerini talimatta veren örnekleri çıkarmıştım ("heap1 boş
  olduğunda", "minn ve maxx değerlerini yanlış atıyor"), ama aynı durumdaki üç örneği onaylamışım: "is_full()
  metodu yanlış sonuç veriyor" ve kod yalnızca o satır (DOC_000072:1), "boş liste kontrolünde beklenen sonuç
  yanlış ele alınıyor" (DOC_000059:0), "tablonun boyutunu ayarlarken" (DOC_000015:0). Üçünde de task_type_ok = 0.

Çıkardığım 43 örneğin sınırda olanlarını da yeniden okudum; hiçbirini geri almadım.

Yeni sonuç: hepsi başarılı 151/200 (%75,5; %95 güven aralığı %69,1–%80,9), cevap doğru 183/200, görev türüne
uygun 181/200; cevabı yanlış oranı %8,5 (17/200; %5,4–%13,2). Hata bulma 16 örnekten 2'si. 13'ü yeniden
çalıştırınca set 3.218 → 3.212 (2.579 / 324 / 309). Örnek id'leri anahtar sırasıyla verildiği için kaydı;
Instruction Card'daki format örneğinin id'sini (INS_01643) ve kartlardaki sayıları güncelledim. `data/samples/`
içindeki iki örnek değişti (çoktan seçmeli ve hata bulma); ikisini de passage'la karşılaştırdım, doğru.

## 26.10.2026 — Temiz kopyada yeniden üretim testi

Rehber §19'daki "pipeline baştan sona yeniden çalıştırılabilir mi?" sorusunu denemeden cevaplamak istemedim.
Depoyu GitHub'dan boş bir klasöre klonladım; yanına yalnızca depoda olmayan ham veriyi (`data/raw/`) ve
Releases'teki zip'in `data/instruction/` klasörünü koydum. Zip'in 17 dosyası SHA256SUMS ile doğrulandı.

İlk denemede sorun çıktı: depodaki `data/registry.csv` dokümanları işlenmiş (final) olarak gösteriyor, ara
dosyalar (`data/extracted/`, `data/cleaned/`) ise depoda yok. 02 "işlenecek doküman yok" deyip geçti, 03 var
olmayan ara dosyayı açmaya çalışıp durdu. `--redo` ile çalıştırınca sorun kalmadı. Düzeltme: `run_all`
çalışmadan önce registry'de işlenmiş görünen ama ara dosyası diskte olmayan doküman var mı diye bakıyor; varsa
02–04'ü kendiliğinden `--redo` ile çalıştırıyor (`missing_intermediates`, testi `tests/test_run_all.py`).

Sonuç (düzeltilmiş `run_all`, ardından API anahtarı olmadan 10, 11, 08):

| Dosya | Releases'teki dosyayla |
| --- | --- |
| `train.jsonl`, `validation.jsonl`, `test.jsonl` | bayt bayt aynı |
| `instruction_v1.0.jsonl`, `instruction_{train,validation,test}.jsonl` | bayt bayt aynı |
| `reports/statistics.md`, `statistics.json` | aynı |
| `reports/exclusions.csv`, `extraction_report.csv` | yalnızca zaman sütunlarında (timestamp, seconds) farklı |

Erime yine 609 → 608 → 586. Ham dosyalar diskte olduğu için 01 hiçbir siteye istek atmadı (indirme günlüğü
değişmedi), 10 yargıç kararlarını dosyadan okudu. 01 `.env`'de iletişim adresi olmadan çalışmıyor; bu bilinçli
(README'de yazıyor). Kurulu paketler `requirements.txt` ile aynı sürümde, `pip check` temiz.

Bir açık daha kapattım: `run_all --check-deliverables` manuel kontrol tablosunun dolu olup olmadığına
bakıyordu ama kararların veri setine yansıyıp yansımadığına bakmıyordu. 22.10'daki ikinci okumada 6 etiketi
değiştirdiğimde denetim yine "hepsi tamam" dedi, oysa o 6 örnek hâlâ setteydi. Şimdi onayladığım her örneğin
sette ve `verified_by=manual` olduğunu, reddedilen her örneğin sette olmadığını da denetliyor
(`manual_review_problems`); 13 yeniden çalıştırılmadan bu 6 örneği yakalıyor, 13'ten sonra temiz. Testler: 100 geçti.

Aynı gün README'ye "Değerlendirme planı" bölümünü ekledim: ayrılmış test kümeleri, karşılaştırılacak üç sistem
ve tasarım raporundaki ölçütler.

Sonra 13'ü ikinci okumanın etiketleriyle çalıştırdım. Set 3.218 → 3.212 (2.579 / 324 / 309), manuel onaylı 151,
manual_rejected 49; sayılar kartlara önceden yazdıklarımla aynı çıktı. `--check-deliverables` artık "hepsi
tamam" diyor, 100 test geçiyor. Instruction Card'daki kod okuma ölçümünü final sete göre yeniden yaptım: 332
örneğin 184'ünde talimattaki kod passage'ın birebir kopyası değil (22.10'daki 335/187, manuel kontrolden önceki
setti). Veri zip'ini yeni dosyalarla yeniden oluşturdum.

Tasarım raporunda aday model Qwen2.5-3B, token sayımını ise Qwen3 tokenizer'ıyla yaptım. Sayıların model
seçimine bağlı olup olmadığını ölçtüm: `Qwen/Qwen2.5-3B` (revision `3aab1f1`) tokenizer'ını indirdim
(yalnızca tokenizer dosyaları). İki `tokenizer.json`'ın normalizer, pre-tokenizer, BPE modeli (sözlük ve
birleştirmeler) ve decoder bölümleri birebir aynı. Sayım da aynı: corpus 586 dokümanın hepsinde aynı token
dizisi (toplam 1.512.566), instruction setinin 6.424 mesajında da aynı (toplam 1.423.322). Yani teslim
ettiğim token sayıları iki model için de geçerli; model seçimi final döneminde danışmanımla netleşecek.

## 26.10.2026 — Rehber ve tasarım raporuna göre son denetim

Vize Rehberi'ni ve Tasarım-I raporunu baştan okuyup her maddeyi depodaki karşılığıyla eşleştirdim. Eksik
bulduklarım ve yaptıklarım:

- **Karakter sayısı ve dosya boyutu** (Rehber §2: doküman, kelime, karakter, dosya boyutu ve token birlikte
  raporlanmalı). İstatistik raporunda karakter ve boyut yoktu. `08_statistics` artık özet tabloya ham dosya
  boyutunu (114,6 MB, 587 dosya; kitaplar tek PDF'ten bölüm bölüm alındığı için 609 dokümandan az),
  final JSONL boyutunu (6,6 MB) ve toplam karakteri (6.223.372) yazıyor; kaynak tablosuna karakter sütunu
  ekledim. README'deki ham veri boyutunu da bu ölçüme göre düzelttim (111 → 115 MB, ara dosyalar 33 → 34 MB).
- **500 karakter eşiğinin gerekçesi** (Rehber §16 bu soruyu örnek veriyor). Eşik Rehber'deki örnek değerdi,
  gerekçesini yazmamıştım. Elenen 17 dokümanı okudum: hepsi 1–5 cümlelik taslak madde (12'si Türkçe
  Vikipedi); 16'sının konusu corpus'ta daha uzun bir dokümanda var, yalnızca "Kirkpatrick–Reisch sort" yok.
  Sınırın iki yanı benzer ("Kuyruk" 411 karakterle elendi, "Sabit zaman" 515 ile kaldı), yani eşik keskin
  bir kalite sınırı değil. Bedeli Türkçe metnin %2,6'sı (4.566 / 173.918 karakter). Kod eşiği (150) hiçbir
  dosyayı elemedi; en kısa kod dosyası 585 karakter. Dataset Card'a yazdım.
- **Tablo içeren belgeler** (Rehber Hafta 3). Ham HTML'lerde saydım: final corpus'ta 107 dokümanda 246 veri
  tablosu metne alınmadı (İngilizce Vikipedi 95 / 225, Türkçe Vikipedi 7 / 10, Open Guide 5 / 11); FAZ 2'deki
  sayımla aynı. Dataset Card'daki bilinen problemlere sayıyla ekledim.
- **Metadata alanlarının gerekçesi** (Rehber §16). Dataset Card'a ekledim: §9'daki alanlar + `license`
  (CC BY-SA izlenebilsin), `split`, `word_count`; `document_id` / `source` / `url` her metni kaynağına bağlıyor.
- **Görev türlerinin tasarım raporuyla bağı.** Kartlarda raporun sistemine hiç atıf yoktu. Instruction
  Card'a "Görev türlerinin gerekçesi" bölümünü ekledim: konu anlatımı → kavram açıklama, özet, karşılaştırma;
  kaynağa dayalı sınav soruları → çoktan seçmeli (JSON); yanlış cevapta açıklama → yanlış cevap açıklama;
  kod içerikli materyal → kod okuma, hata bulma, izleme, karmaşıklık; halüsinasyon problemi → bilgi
  yetersizliği; RAG → %40 bağlamlı örnek.
- **`verified` alanı.** Yargıçtan geçen 3.061 örnekte `false`; okuyan "doğrulanmamış" sanabilir. Kartta
  anlamını açıkladım: `true` yalnızca insanın okuyup onayladığı 151 örnekte.
- **Raporla farklar.** README'ye takvim farkını (raporda fine-tuning güz 5–9. hafta, Rehber'de final
  dönemi) ve değerlendirmede raporun "fine-tune + RAG" yapılandırmasının yerini ekledim. Raporun adaptif
  zorluk mekanizması için sorularda zorluk etiketi yok; tahmini etiket koymadım, Instruction Card'ın
  sınırlılıklarına yazdım.

## 27.10.2026 — Bütün dosyaların son denetimi ve ikinci yeniden üretim testi

Depodaki 97 dosyayı (kod, config, raporlar, belgeler) tek tek taradım. Bulduklarım: yayımlanmayan çalışma
şartnamesine kalan üç atıf (bir test adı ve iki açıklama satırı) Rehber'e atıfla değiştirildi; `config.yaml`'daki
"final döneminde Qwen3 ailesini seçtim" yorumu düzeltildi (model seçimi final döneminde; iki tokenizer aynı sayıyı
veriyor). Eski sayılar (3.218, 468/59/59 ...) yalnızca bu günlüğün tarihli eski girdilerinde kalıyor; o günkü
durumu anlattıkları için değiştirmedim.

Yeniden üretim testini son kodla (08'in karakter ve boyut satırları dahil) tekrarladım: temiz klon + ham veri +
zip'in `data/instruction/` klasörü, API anahtarı yok. 7 teslim dosyası, `statistics.md`, `statistics.json`,
`quality_report.md` ve `data/registry.csv` bayt bayt aynı. `exclusions.csv` ve `extraction_report.csv` içerik
olarak aynı; yalnızca satır sırası ve zaman sütunları farklı (26.10 girdisinde ve README'de "yalnızca zaman
sütunları" yazmıştım, satır sırasını da ekledim). Örnek ve temizleme örneği dosyalarında yalnızca satır sonu
(LF/CRLF) farkı var.

## 30.10.2026 — Rehber §4 ve §11'in ölçülmemiş iki maddesi

Rehber'i ve tasarım raporunu yeniden okudum (iki belge de değişmemiş). Daha önce ölçmediğim iki madde buldum:

- **Cevap kaynağı kopyalıyor mu, uzunluk değişiyor mu (Rehber §11).** Kopya ölçüsü: cevabın (çoktan seçmelide
  soru + şıklar + açıklama) 8 kelimelik dizilerinden passage'ta birebir geçenlerin payı. Türkçe passage'tan
  üretilen 112 örneğin 65'inde 0, 106'sında ≤ %20, en yüksek %47; İngilizce passage'lardan 2.675 örneğin
  2.591'inde 0, en yüksek %30 (geçen diziler kod satırları ve terim adları). Uzunluk türe göre değişiyor:
  medyan bilgi yetersizliğinde 37, algoritma izlemede 101 kelime; en kısa 18, en uzun 249. Tablo Instruction
  Card'da.
- **Kişisel veri (Rehber §4).** Kartlarda "kişisel veri içermiyor" yazıyordu ama hiç taramamıştım. Final
  corpus'ta ve instruction setinde e-posta adresi yok; telefon desenine uyan iki eşleşme kitaptaki sayı dizileri.
  13 kod dosyasında yazar adı ya da GitHub kullanıcı adı var ("Author: …", "Created by: …"). Açık kaynak katkı
  atfı oldukları ve MIT lisanslı kodda atfın korunması beklendiği için silmedim; kartlardaki cümleyi bu
  değerlendirmeyle değiştirdim.

Ayrıca bütün git geçmişini taradım: API anahtarı deseni, `.env`, `.docx` ya da çalışma şartnamesi hiçbir
commit'te yok; 8 commit'in hepsinin yazarı ben, GitHub'da katkıda bulunan tek hesap benim.

## 13.12.2026 — Final dönemi: Final Rehberi'ne göre hazırlık, Adım 1–3 verileri

Final Rehberi'ni baştan sona okudum. Dönemin işi: S0 (Qwen3-1.7B-Base) → CPT → S2 (Domain Base v1.0) → SFT → S3
(Domain Assistant v1.0); S1 (Qwen3-1.7B) yalnızca karşılaştırma için. Rehber'in adımlarını sırasıyla izliyorum;
ayarlarını yalnızca aşağıda gerekçesini yazdığım yerlerde değiştirdim.

**Model ve kütüphaneler.** Rehber'in örnek seçimini kullanıyorum: Qwen3-1.7B-Base (revision `ea980cb`) ve
Qwen3-1.7B (`70d244c`), ikisi de Apache 2.0. Kütüphaneler Rehber'deki sürümler (transformers 5.22.1, trl 1.17.1,
peft 0.21.2, datasets 5.1.0, accelerate 1.15.0, lm_eval 0.4.13); hepsini PyPI'de kontrol ettim ve vize ortamını
bozmamak için yerelde ayrı bir ortama (`venv-final`) kurdum. Qwen3-1.7B-Base'in tokenizer kuralları ve sohbet şablonu
vizede token saydığım Qwen3-4B-Base'inkiyle aynı; corpus eğitim kümesini yeni tokenizer'la yeniden saydım, yine
1.199.337 token. Yani vizedeki token sayıları bu model için de geçerli.

**Hazırlık (Rehber §4).** Drive'a yüklenecek `bitirme/` klasörünü yerelde hazırladım (`python -m final.hazirlik`).
Rehber instruction dosyalarında `task_type` istiyor; vizedeki SFT dosyalarında yalnızca `id` ve `messages` vardı.
`task_type` ve `with_context`'i aynı id ile `instruction_v1.0.jsonl`'den ekledim. Ayrım vizedeki gibi; vize
dosyalarına dokunmadım.

**Adım 1 — değerlendirme seti (seçim).** Rehber 150–250 soru, en az 50'si elle yazılmış ve her görev türünden en az
15 soru istiyor; instruction testi tek başına 309 örnek. Her türden 10 soru seçtim (`python -m final.adim1_degerlendirme
aday`, seed 42); her türde önce vizede elle onayladığım örnekler alınıyor, çünkü onların referans cevabını ben
okudum. Sızıntı kontrolü Rehber'deki iki kontrol: birebir aynı soru ve art arda 8 kelime. 309 test sorusundan 52'si
takıldı; birebir aynısı yok. Takılanları eğitimdeki eşleriyle yan yana okudum. Yaklaşık 30'unda ortak kısım
öğretmen modelin kalıp cümlesi ("... hakkında bir çoktan seçmeli soru hazırlar mısın", "Ben O(n^2) dedim ama
yanlış kabul edildi. Neden?"), konular farklı. Yaklaşık 20'si gerçekten benzer: TheAlgorithms'in ikili arama
dosyalarında aynı docstring ve aynı `[0, 5, 7, 10, 15]` örneği, aynı bağlı liste `Node` sınıfı, aynı eklemeli
sıralama ve Floyd-Warshall sözde kodu; bir de Türkçe AVL maddesinden gelen test sorusu eğitimdeki İngilizce AVL
maddesiyle örtüşüyor. Rehber'in bu adım için bitiş ölçütü "sızıntı kontrolünde takılan soru kalmadı" olduğu için
takılanların hiçbirini seçmedim. Sonuç: 95 soru seçtim (yanlis_cevap_aciklama'da takılanlar çıkınca 6,
bilgi_yetersizligi'nde 9 soru kaldı). 55 soruyu elle yazacağım (her türden en az 5; yanlis_cevap_aciklama 9;
bilgi_yetersizligi'nde Rehber'in saydığı üç çeşitten ikişer: alan dışı, corpus'ta olmayan, yanlış bilgi içeren).
Şablon `eval/elle_sorular.xlsx`. Takılan cümle kalıplarını şablonun açıklamasına yazdım: kendi sorularımda
kullanırsam onlar da takılır.

**Adım 2 için genel Türkçe test metni.** `wikimedia/wikipedia` (20231101.tr), akış modunda, seed 42 ile
karıştırılmış (tampon 50.000); 1.000 karakterden kısa makaleleri atladım (`python -m final.adim2_genel_test`).
Okunan 598 makaleden 298'i kısaydı; 300 makale, 1.710.554 karakter. Konular alanla ilgisiz (seçimler, diziler,
kişiler). Ek kural koydum: corpus'taki 69 Türkçe Vikipedi maddesi bu dosyaya da CPT verisine de alınmıyor (5'i
corpus test kümesinde; CPT'ye girselerdi alan perplexity'si test dokümanlarını görmüş bir modelle ölçülürdü).
Rastgele akışta bu maddelerden hiçbiri çıkmadı.

**Adım 3 — CPT verisi.** Alan metni corpus eğitim kümesinin tamamı (470 doküman, 1.199.337 token; Rehber'in 20
milyon sınırının çok altında). Genel metin aynı akıştan, aynı ölçütle: uygun makalelerin ilk 300'ü genel test
metni olduğu için atladım, sonrakileri alan token'ının dokuzda biri dolana kadar aldım: 61 makale, 133.811 token.
Toplam 1.333.148 token, genel pay %10,0. Script, akışın ilk 300 uygun makalesinin genel test metniyle aynı
olduğunu kontrol ediyor; yani test makaleleri eğitime girmedi. Doğrulama dosyası corpus doğrulama kümesinin tamamı
(58 doküman, 177.085 token; Rehber 300 diyor, kümede 58 var).

**Rehber'in ayarlarıyla ilgili bulduğum iki uyumsuzluk ve kararlarım.**
- *SFT'de `assistant_only_loss`.* TRL 1.17.1, yalnızca cevaptan öğrenme için Qwen3'ün şablonunu birebir metin
  karşılaştırmasıyla tanıyıp kendi eğitim şablonuyla değiştiriyor. Base modelin şablonu instruct modelinkinden
  yalnızca araç çağrısı satırlarında farklı olduğu için tanınmıyor ve eğitim "chat template is not
  training-compatible" hatasıyla başlamıyor. Bu hatayı Colab'a geçmeden yerelde gerçek tokenizer'la denerken
  buldum. SFT'de tokenizer'ın şablonunu S1'inkiyle değiştiriyorum: bizim mesajlarımız için iki şablon aynı metni
  üretiyor (not defteri bunu `assert` ile kontrol ediyor). Bu değişiklikle loss'a yalnızca cevap ve `<|im_end|>`
  giriyor; cevap üretirken kullanılan kalıp eğitim metninin başıyla aynı. S1 ve S3 de böylece aynı şablonu
  kullanıyor.
- *CPT'de doğrulama aralığı.* CPT verisi yaklaşık 1,33 milyon token; 1.024'lük bloklarla ve 16'lık efektif batch'le
  bu yaklaşık 80 adım. Rehber'in `eval_steps = save_steps = 200` ayarıyla eğitim boyunca hiç doğrulama ve checkpoint
  olmazdı, loss eğrisinde doğrulama çizgisi çıkmazdı. Bu ikisini 10 yaptım; Rehber'in başka hiçbir CPT ayarını
  değiştirmedim. Rehber'in tablosunda olmayıp eklemem gerekenler: `eval_strategy="steps"` (olmadan doğrulama hiç
  yapılmıyor), `logging_steps` (varsayılanı 500; CPT'de 5, SFT'de 10) ve `per_device_eval_batch_size=4`
  (varsayılan 8 T4'ün belleğini zorlar).

**SFT'de uzun örnekler.** Sistem mesajı ve sohbet şablonuyla 1.024 token'ı aşan örnekleri saydım: eğitimde 73,
doğrulamada 10 (hepsi bağlamlı; çoğu algoritma izleme ve çoktan seçmeli). Kesilselerdi cevabın sonu ve `<|im_end|>`
kesilirdi ve model durmayı öğrenemezdi. SFT not defteri bunları eğitimden çıkarıp listesini kaydediyor.

**Sistem mesajı.** Rehber'in örneğinin kalıbıyla: "Sen veri yapıları ve algoritmalar konusunda üniversite
öğrencilerine Türkçe yardımcı olan bir asistansın." Dönem boyunca değişmeyecek.

**Not defterleri.** Adım 2, 4, 5, 6 ve 7 için beş Colab not defteri hazırladım (`python -m final.not_defterleri`);
hepsi Rehber'in önerdiği gibi kurulum, ayarlar ve yardımcı fonksiyon hücreleriyle başlıyor. `DENEME = True` Rehber
§4'teki küçük denemeyi aynı kodla çalıştırıyor (Qwen3-0.6B; 50 doküman, 300 eğitim örneği; çıktılar
`bitirme/deneme/` altına).

**Not defterlerinin yerel denemesi.** Colab'a geçmeden önce beş not defterini ve gösterim not defterini kendi
bilgisayarımda, CPU'da, Rehber'in kütüphane sürümleriyle baştan sona çalıştırdım (`python -m final.not_defteri_testi`):
Qwen3-0.6B, çok küçük veri ve kısaltılmış sequence length; kod Colab'dakiyle aynı. Hepsi hatasız bitti. Bulup
düzelttiğim iki hata: SFT'deki gözle kontrol hücresi TRL'in kaldırdığı `assistant_masks` sütununu okuyordu (TRL bu
maskeyi `labels`'a işliyor: loss'a girmeyen token'lar -100); CPT özet hücresi logda eğitim loss'u yoksa hata
veriyordu. Doğruladıklarım: LoRA parametreleri float32 (model 16 bit olsa da; fp16 eğitim için gerekli), CPT ve SFT
doğrulama yapıyor ve checkpoint kaydediyor, SFT sonunda en iyi checkpoint seçiliyor, TRL'in işlediği eğitim
örneğinde loss'a yalnızca cevap ve `<|im_end|>` giriyor (sistem mesajı ve soru girmiyor), Domain Assistant
`<|im_end|>` (151645) bitiş işaretiyle kaydediliyor, TurkishMMLU dokuz dersin her birini ayrı veriyor. fp16 ve GPU
yolunu ancak Colab'daki küçük deneme sınayabilir.

## 14.12.2026 — Değerlendirme setinde kota

Elle yazacağım soru sayısını Rehber'in alt sınırına indirdim: instruction testinde 30'dan çok örneği olan beş
türden (kavram açıklama, çoktan seçmeli, karşılaştırma, karmaşıklık analizi, kod okuma) 10 yerine 11 soru seçtim.
Seçilen 100 soru + elle yazılacak 50 soru = 150; her görev türü yine en az 15 soru (Rehber'in iki alt sınırı: 150
soru, en az 50'si elle yazılmış). Sızıntı kontrolünde takılanların hiçbirini seçmedim.

**Adım 1 bitti: Evaluation Dataset v1.0.** 50 soruyu gerçek bir öğrencinin soracağı gibi yazdım (kısa, günlük dilde;
bazıları yazım hatalı ya da Türkçe karaktersiz, bazıları belirtiyi eksik tarif eden ya da iki şeyi birden soran) ve
her birine referans cevap yazdım (`eval/elle_sorular.xlsx`). Bilgi yetersizliğinde Rehber'in üç çeşidinden ikişer
soru var; cevabı corpus'ta olmayan iki soru için (Waze'in rota algoritması, Trendyol'un arama altyapısı) corpus'u ve
instruction setini taradım, iki konu da hiç geçmiyor. Kod içeren ve izleme sorularının referans cevaplarını kodu
çalıştırarak doğruladım (20 kontrol, hepsi tuttu). Sızıntı kontrolünde ilk denemede iki sorum kod kalıpları yüzünden
takıldı: iç içe `for i in range(n)` döngüsü ve `a[j], a[j + 1] = a[j + 1], a[j]` takası eğitimdeki kodlarda da
geçiyor. Değişken adlarını değiştirip yeniden yazdım; son sette takılan soru yok. `python -m
final.adim1_degerlendirme birlestir` → `eval/eval_v1.0.jsonl`: 150 soru, her görev türünden 15. Rehber'in bitiş
ölçütleri: 150–250 soru, en az 50'si elle yazılmış, tür başına en az 15, takılan soru yok. Kartı `EVAL_CARD.md`.
Küçük denemede not defterleri bu setten her görev türünden bir soru alıyor.

## 14.12.2026 — Colab'da küçük deneme: Adım 2 geçti, Adım 4'te torchao hatası

Adım 2'nin küçük denemesini (Qwen3-0.6B, 20 metin, ders başına 10 TurkishMMLU sorusu, 10 soru) Colab'da T4'te
çalıştırdım; hatasız bitti: S0 alan perplexity 5,35, genel 17,01, TurkishMMLU %32,2; S1 TurkishMMLU %27,8;
`cevaplar_S1.jsonl`'da 10 cevap (5'i 512 token sınırına ulaştı; 0.6B modelin cevapları tutarsız ve tekrarlı, bu
deneme yalnızca kodun çalıştığını sınıyor). Adım 4'te `SFTTrainer` LoRA'yı bağlarken durdu: `ImportError: Found an
incompatible version of torchao. Found version 0.10.0, but only versions above 0.16.0 are supported`. Colab'da hazır
kurulu gelen torchao eski; PEFT 0.21.2 LoRA katmanlarını kurarken torchao'yu bulursa sürümüne bakıyor ve eskiyse
hata veriyor (yerel denemede torchao kurulu olmadığı için çıkmamıştı). torchao'yu kullanmıyorum; kurulum hücresine
`pip uninstall -y torchao` ekledim, PEFT onu bulamayınca atlıyor. Pip'in `cudf-cu13`/`pyarrow` uyarısı da Colab'ın
hazır paketinden geliyor, cudf'u kullanmadığım için etkisi yok.

Kurulum hücresini düzelttikten sonra Adım 4'ün küçük denemesi hatasız bitti: 50 doküman → 144 blok × 1.024 token
(147.456 token), 9 adım, 2,0 dakika; eğitilen parametre 20.185.088 (%3,3), LoRA parametreleri float32. Eğitim
loss'u 1,89 → 2,02 arasında iniş çıkış yaptı, doğrulama loss'u 1,5965 → 1,5936 (her ölçümde biraz düştü); adapter,
`checkpoint-8` ve `checkpoint-9` Drive'a kaydedildi. 9 adımlık eğitim eğrinin biçimi hakkında bir şey söylemiyor;
eğri yorumu asıl CPT'de (yaklaşık 81 adım). Eğitim loss'unun doğrulamanın üstünde kalmasının sebebini ölçtüm:
doğrulama kümesi yalnızca corpus'tan, eğitim kümesinde ise genel Türkçe Vikipedi de var (denemedeki 50 dokümanda 7
makale, token'ların %15,4'ü) ve S0'ın genel Türkçe metinde loss'u alan metninden çok daha yüksek (Adım 2: 2,83'e
karşı 1,68). Her adım 16 bloğun ortalaması olduğu için Vikipedi bloklarının hangi adıma düştüğüne göre eğitim loss'u
iniş çıkış yapıyor. Asıl CPT'de de eğitim eğrisinin doğrulamanın üstünde olmasını bekliyorum; bu bir aşırı öğrenme
(overfitting) ya da hata işareti değil, iki kümenin içeriği farklı.

Adım 5'in küçük denemesi de hatasız bitti. S0 → S2: alan perplexity 5,354 → 5,317, genel perplexity 17,014 → 16,903,
TurkishMMLU %32,2 → %30,0. 9 adımlık eğitimden büyük fark beklemiyordum; denemede baktığım şey birleştirmenin
(merge) gerçekten işlemesiydi: S2'nin sayıları ve cümle tamamlamaları S0'ınkinden farklı, yani ölçtüğüm model
adapter'ı içeriyor. Dört cümle başlangıcının ikisinde S2'nin devamı değişti ve ikisi de alana daha uygun: Dijkstra
cümlesini S0 "negatif ağırlıklı graflarda çalışır" diye, S2 "en kısa yol bulunamaz" diye tamamladı; linear probing
cümlesini S0 bir sayı dizisiyle, S2 bir sonraki boş yuvayı arayıp tablonun başına sarmayı anlatarak sürdürdü.
TurkishMMLU'daki 2,2 puanlık fark denemede gürültü: ders başına 10 soru var, 2 soruluk fark ortalamada 2,2 puan
ediyor. Asıl ölçümde ders başına 100 soru (toplam 900) kullanılacak.

Adım 6'nın küçük denemesi (300 eğitim, 50 doğrulama örneği, 2 epoch, 38 adım) hatasız bitti; Rehber §4'ün istediği
yarıda kesme denemesini burada yaptım. Eğitim 12. adımdayken Colab oturumunu bilerek sonlandırdım, `DEVAM = True`
ile yeniden çalıştırdım; eğitim `checkpoint-10`'dan devam etti (ilerleme çubuğu 12/38'den sürdü; log geçmişinde
1–10. adımlar checkpoint'ten geliyor, öğrenme hızı da kaldığı yerden devam ediyor: 10. adımda 9,10e-5, 12. adımda
8,54e-5, kosinüs eğrisiyle 38. adımda sıfıra yakın). Gözle kontrolde loss'a giren kısım yalnızca boş `<think>`
bloğu, cevap ve `<|im_end|>`; sistem mesajı ve soru girmiyor. Eğitilen parametre 10.092.544 (%1,7), LoRA float32.
Doğrulama loss'u 1,944 (10. adım) → 1,858 → 1,829 → 1,827 (38. adım); her ölçümde düştüğü için en iyi checkpoint
son adım (`checkpoint-38`). 3,4 dakika sürdü.

Düzeltme: 13.12.2026 kaydında 1.024 token'ı aşan eğitim örneği sayısını 73 yazmışım; not defterindeki sayım 72
çıktı. Yerelde iki yolla yeniden saydım (not defterinin yöntemi ve TRL'in eğitimde kullandığı şablon), ikisi de
eğitimde 72, doğrulamada 10. Doğrusu 72; eğitimde 2.507 örnek kalıyor.

## 15.12.2026 — Küçük denemede S3 cevaplarını bitirmedi: `<|im_end|>` öğrenilmemiş

Adım 7'nin küçük denemesi hatasız bitti (S3 TurkishMMLU %34,4) ama 10 sorunun 10'unda da cevap 512 token sınırına
kadar sürdü (`im_end_ile_bitti` hep False); duman testinde cevaptan sonra tekrar eden cümleler ve Arapça karakterler
geldi. Rehber'in sorun giderme tablosundaki "Model cevabı bitirmiyor" durumu. Eğitim ayarları doğruydu
(`eos_token="<|im_end|>"`, gözle kontrolde `<|im_end|>` loss'a giriyordu, S3'ün `generation_config`'inde bitiş
işareti `<|im_end|>`); sebebi aramak için yerelde ölçtüm.

- Base modelde (Qwen3-0.6B-Base) cevabın bittiği yerde bir sonraki token'ın `<|im_end|>` olma olasılığı yaklaşık
  10^-9,4; en olası token çoğu zaman `<|endoftext|>` (0,07–0,49). Instruct modelde (S1) aynı yerde 1,000.
- `<|im_end|>`'in embedding satırının büyüklüğü (norm) 0,35; bütün satırların ortalaması 0,96, `<|endoftext|>`
  1,10. Base model bu işareti ön eğitimde neredeyse hiç görmemiş. Qwen3-0.6B'de giriş embedding'i ile çıkış katmanı
  (lm_head) aynı matris; LoRA ikisine de dokunmuyor, yani yalnızca LoRA ile bu satır hiç değişmiyor.
- Yalnızca LoRA ile (r=16, öğrenme hızı 1e-4, 2'şer kısa örnek) 120 adım eğittim: olasılık 10^-9,4'ten 10^-4,5
  civarına çıkıp orada kaldı; 10 örnek cevabın hiçbirinin sonunda `<|im_end|>` en olası token olmadı (0/10). Bu
  arada `<|endoftext|>`'in olasılığı sıfıra indi, yani model eski durma işaretini bırakıp yenisini öğrenemedi;
  küçük denemedeki S3'te gördüğüm de buydu.
- Aynı denemeyi PEFT'in `trainable_token_indices` ayarıyla tekrarladım: LoRA'ya ek olarak dört özel işaretin
  (`<|im_start|>`, `<|im_end|>`, `<think>`, `</think>`) embedding satırları da eğitiliyor. 40. adımda 1/10, 50. adımda
  7/10, 60. adımda 8/10 örnekte `<|im_end|>` en olası token oldu (ortalama olasılık 10^-1,25).

Rehber'in Adım 6 tablosuna bu yüzden tek bir ayar ekledim: `trainable_token_indices` (0.6B'de 4 × 1.024 = 4.096,
1.7B'de 4 × 2.048 = 8.192 ek parametre). Bunu da yerelde denetledim: eğitilen satırlar fp16 modelde de float32
kalıyor, çıkış katmanı giriş katmanıyla aynı eğitilen satırları kullanıyor, birleştirip (merge) kaydedip yeniden
yüklediğimde çıktılar aynı kalıyor ve `<|im_end|>` satırı gerçekten değişmiş oluyor. Model Card'da bu sapmayı
yazacağım.

Bu ayar TRL 1.17.1 ile doğrudan çalışmadı: `SFTTrainer` loss'u hızlı hesaplamak için çıkış katmanının ağırlığını
doğrudan okuyor (`lm_head.weight`, `lm_head.bias`); PEFT'in sarmaladığı katmanda bu yol hem eğitilen satırları
atlıyor hem de `AttributeError: 'TrainableTokensWrapper' object has no attribute 'bias'` hatası veriyor. Adım 6'da
`SFTTrainer`'dan türettiğim `SFTEgitici` sınıfında loss'u modelin kendi standart hesabıyla alıyorum (etiketi -100
olmayan token'ların ortalaması). İki yolun aynı şeyi ölçtüğünü yalnızca LoRA'lı bir modelde aynı batch üzerinde
kontrol ettim: TRL'in loss'u 3,165471, standart loss 3,165447. Özel işaretlerle 4 adımlık denemede dört satırın da
değiştiğini gördüm. Doğrulamada yalnızca loss hesaplansın diye `prediction_loss_only=True` ekledim (yoksa bütün
çıktılar bellekte biriktiriliyor).

Ayrıca CPT ve SFT eğitim hücrelerine bir kontrol ekledim: `DEVAM = False` iken çıktı klasöründe eski checkpoint
varsa ya da `DEVAM = True` iken hiç checkpoint yoksa eğitim başlamadan açıklamalı bir hatayla duruyor. Yarıda kesme
denemesinden sonra not defterini `DEVAM = True` ile bırakmıştım; bu kontrol böyle bir karışıklığı eğitimden önce
yakalıyor.

Küçük denemedeki SFT çıktıları (`sft_checkpoints`, `sft_adapter`, `domain_assistant_v1.0`, `cevaplar_S3.jsonl`)
eski ayarla üretildiği için onları siliyorum ve Adım 6 ile 7'nin küçük denemesini yeni ayarla tekrarlıyorum.

Aynı gün Adım 6 ve 7'nin küçük denemesini yeni ayarla tekrarladım. Doğrulama loss'u 1,919 → 1,810 → 1,768 → 1,764
(dünkünden belirgin şekilde düşük) ama duman testindeki üç cevap yine durmadı; birinde model cevabı bitirip
`<|im_end|>` yerine ⚡ yazmaya başladı. Küçük denemenin öğrenme hızı eğrisini (38 adım, kosinüs, ısınma %3) yerelde
taklit ettim (0.6B-Base, 2'şer örnek, 10 ayrı örnekte ölçüm):

| 38 adım | özel işaretlerin öğrenme hızı 1e-4 | 1e-3 |
|---|---|---|
| cevabın sonunda `<|im_end|>` en olası token | 0/10 | 10/10 |
| ortalama log10 p(`<|im_end|>`) cevabın sonunda | −4,16 | −0,19 |
| `<|im_end|>` satırının normu (başta 0,350) | 0,348 | 0,402 |

1e-4'le Colab'daki sonucun aynısı çıktı: dört satır 38 adımda neredeyse hiç değişmiyor. Küçük deneme kısa olduğu
için durmayı göremiyorum, yani asıl eğitimden önce sınayamıyorum. Bu yüzden özel işaretlerin satırlarına ayrı bir
parametre grubunda 10 kat öğrenme hızı veriyorum (`OZEL_LR_KAT = 10`, `SFTEgitici.create_optimizer`); LoRA'nın
öğrenme hızı Rehber'deki gibi 1e-4, kosinüs eğrisi iki gruba da uygulanıyor (checkpoint'teki optimizer durumunda iki
hızın oranını kontrol ettim).

Yüksek öğrenme hızının riski modelin cevabın ortasında durması. Bunu asıl eğitimin uzunluğunda (314 adım) aynı
yöntemle ölçtüm. Her ölçümde 10 cevabın 9'unda ya da 10'unda model doğru yerde duruyor (son adımda 10/10,
ortalama olasılık 0,72); `<|im_end|>` satırının normu 0,35 → 0,47, büyük bir sıçrama yok. Cevapların içinde
`<|im_end|>`'in en olası olduğu yer sayısı 3, 4, 1, 1, 1, 2 (52 adımda bir). Son adımda iki yer kaldı, ikisi de bir
cümlenin bittiği yer ("... T(n) <= O(n log n) çıkardı." ve "... hiçbir sol çocuk kırmızı olamaz."); referans cevap
orada bir cümle daha sürüyor. Yani en kötü durumda bazı cevaplar bir açıklama cümlesi kısa kalabilir, cümle ortasında
kesilmiyor. Bu ölçüm 0.6B'de ve 220 token'ı aşmayan örneklerde; 1.7B'deki asıl eğitimde cevap uzunluklarına ve
`im_end_ile_bitti` oranına ayrıca bakacağım.

10 kat öğrenme hızıyla Adım 6 ve 7'nin küçük denemesini yeniden çalıştırdım. Doğrulama loss'u 1,763 → 1,681 → 1,658
→ 1,655 (aynı gün eski ayarla 1,919 → 1,764; farkın büyük kısmı `<|im_end|>`'in artık öğrenilmesi). S3'ün 10
cevabından 7'si `<|im_end|>`'de durdu (107–201 token); önceki iki denemede 0/10'du. Duramayan 3 cevabın üçü de
tekrar döngüsü: model bir cümleyi ya da kelimeyi ("boyutlu boyutlu ...") 512 token boyunca tekrarlıyor, cevabın sonuna
hiç varmıyor. Bu, durma işaretinin öğrenilmemesi değil; Rehber'in sorun tablosundaki "aynı cümleyi tekrar tekrar
yazıyor" durumu (yetersiz eğitim). Küçük denemede 0.6B model 300 örnekle 38 adım eğitildi; karşılaştırma için aynı
denemede Qwen'in kendi sohbet modeli S1 (Qwen3-0.6B) de 10 cevabın 5'inde 512 token sınırına ulaşmıştı. Rehber
cevap üretirken rastgelelik kullanmamayı (`do_sample=False`) ve S1 ile S3'te aynı ayarları istediği için tekrar
cezası gibi bir üretim ayarı eklemiyorum; asıl eğitimde tekrar eden cevapları hata analizinde "tekrar eden veya yarım
kalan cevap" olarak sayacağım. Küçük deneme amacına ulaştı: bütün not defterleri Colab'da hatasız çalışıyor, eğitim
yarıda kesilince kaldığı yerden devam ediyor, S3 Türkçe ve konuyla ilgili cevap veriyor ve cevabı bitirince duruyor.
Asıl eğitime (`DENEME = False`, Qwen3-1.7B-Base) geçiyorum.

## 15.12.2026 — Asıl çalışma, Adım 2: S0 ve S1'in ölçümleri

`DENEME = False` ile Adım 2'yi T4'te çalıştırdım (S0 = Qwen3-1.7B-Base, S1 = Qwen3-1.7B). Sonuçlar
`eval/sonuclar.json`'da:

| Ölçüm | S0 (Qwen3-1.7B-Base) | S1 (Qwen3-1.7B) |
|---|---|---|
| Alan perplexity (corpus test kümesi, 58 doküman) | 5,758 | — |
| Genel perplexity (Vikipedi, 300 makale) | 9,690 | — |
| TurkishMMLU (5 örnek, 9 ders, tamamı) | %47,22 | %44,67 |

TurkishMMLU'da en düşük dersler matematik (S0 %31) ve fizik (%38), en yüksek felsefe (%69). Sohbet modeli S1 base
modelden 2,6 puan düşük; bu, sohbet eğitiminin genel bilgiyi biraz azaltabildiğini gösteriyor ve Adım 6'dan sonra
S3'ü yorumlarken dikkate alacağım. Küçük denemedeki sayılar (0.6B, az doküman) bunlarla karşılaştırılamaz.

S1, 150 sorunun hepsine cevap verdi (58 dakika). 150 cevabın 13'ü `<|im_end|>`'de durdu (202–482 token), 137'si
512 token sınırına ulaştı. Rehber cevapların yarıda kesilmesini durdurma ayarı sorunu olarak gösterdiği için bunu
kontrol ettim: üretimde durma işareti `<|im_end|>`, model 13 cevapta cevabı bitirip doğru yerde duruyor, hiçbir
cevapta kendi kendine yeni soru ya da kullanıcı mesajı yazmıyor, düşünme etiketi yok. Yani durdurma ayarı çalışıyor;
cevapların kesilmesinin sebebi modelin kendisi. Qwen3-1.7B başlıklı, emojili, uzun markdown cevaplar yazıyor; duran
cevaplar bile 400 token civarında. Kesilen cevapların bir kısmı (150'de 16'sı, en az bir cümleyi üç kez yazan) tekrar
döngüsüne giriyor; örneğin EV012'de aynı iki çoktan seçmeli soruyu sırayla tekrar yazıyor, EV130'da aynı ifadeyi
cümle sonuna varmadan tekrarlıyor. Görev türlerine göre en çok duran kod okuma (15'te 4) ve karmaşıklık analizi
(15'te 3); kavram açıklama, karşılaştırma, konu özeti ve soru üretiminde hiç durmadı. Rehber 512 token sınırını ve
rastgelelik kullanmamayı sabit istediği için ayar değiştirmiyorum; bunlar S1'in gerçek zayıflıkları ve puanlamada
kapsam ve hata analizinde ("tekrar eden veya yarım kalan cevap") görünecek. S3 aynı ayarlarla cevap verecek.

## 16.12.2026 — Asıl çalışma, Adım 4: CPT eğitimi

Model: Qwen3-1.7B-Base (S0), LoRA r=32, alpha=32, bütün doğrusal katmanlar. Veri: Adım 3'teki `cpt_train.jsonl`
(1.199.337 alan token'ı + 133.811 genel Türkçe token, %10), 1.024 token'lık 1.303 blok = 1.334.272 token, 1 epoch.
Ayarlar Rehber'in CPT tablosundaki gibi; tek fark doğrulama/kayıt aralığı (200 yerine 10 adım, çünkü eğitimin
tamamı 82 adım). Donanım Colab T4, süre 30,5 dakika. Eğitilen adapter `models/cpt_adapter`'da, eğri
`eval/loss_egrisi_cpt.png`'de.

| Adım | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 82 |
|---|---|---|---|---|---|---|---|---|---|
| Doğrulama loss'u | 1,6345 | 1,6269 | 1,6221 | 1,6185 | 1,6155 | 1,6142 | 1,6137 | 1,6136 | 1,6136 |

Eğitim loss'u ilk kayıtta 1,782, sonda 1,710 (eğitim boyunca ortalama 1,725). Gradient normu 0,12–0,19 arasında,
`nan` ya da ani sıçrama yok. Eğriyi Rehber §9'daki şekillerle karşılaştırdım: doğrulama çizgisi her ölçümde biraz
düşüyor ve sona doğru düzleşiyor (Şekil 2, sağlıklı eğitim); yükselmediği için ezberleme yok (Şekil 3), düştüğü için
öğrenmeme de yok (Şekil 4). Şekil 2'den iki farkı var, ikisinin de sebebini biliyorum:

- Doğrulama çizgisi eğitim çizgisinin altında. Doğrulama dosyası yalnızca alan metni (corpus doğrulama kümesi;
  token'larının %92'si İngilizce, %6'sı kod, %2'si Türkçe), eğitim verisinin ise %10'u Türkçe Vikipedi. Qwen3
  İngilizce metni Türkçe metinden çok daha iyi tahmin ediyor (Adım 2'de S0'ın alan perplexity'si 5,76, Türkçe
  Vikipedi'deki genel perplexity'si 9,69). Eğitim verisindeki Türkçe Vikipedi payı eğitim loss'unu yukarı çekiyor.
- Eğitim çizgisi zikzaklı (1,63–1,82). Her nokta 5 adımın, yani yaklaşık 80 bloğun ortalaması; hangi
  dokümanların ve ne kadar Vikipedi metninin o 5 adıma düştüğüne göre değişiyor. Genel eğilim aşağı doğru.

Düşüş küçük (doğrulama loss'u 1,6345 → 1,6136, perplexity olarak yaklaşık 5,13 → 5,02). Corpus'um küçük (1,2 milyon
alan token'ı, Rehber'in örneğindeki 18 milyonun yaklaşık on beşte biri) ve tek epoch; ayrıca çoğunlukla İngilizce
ders kitabı metni, Qwen3'ün ön eğitimde en çok gördüğü türden. Bu yüzden büyük bir fark beklemiyorum.

Corpus'un dili (DATASET_CARD'daki "Neden çoğunlukla İngilizce?" bölümü): alan metninin %89'u İngilizce, %7'si kod,
%4'ü Türkçe; Instruction Dataset'teki 2.579 cevabın hepsi Türkçe, değerlendirme setinin 150 referans cevabı da
Türkçe. CPT modele alanın bilgisini veriyor, Türkçe cevap vermeyi SFT öğretiyor. CPT'nin bir riski, İngilizce
metinle eğitilen modelin genel Türkçesinin zayıflaması (unutma). Bunu Adım 5'te S2'nin Türkçe Vikipedi
perplexity'si ve TurkishMMLU puanıyla ölçeceğim. Genel perplexity belirgin şekilde artarsa Rehber'in sorun
tablosundaki çözümü uygulayacağım: genel Türkçe payını %10'dan %20'ye çıkarıp CPT'yi tekrarlamak (yaklaşık yarım
saatlik bir eğitim). CPT'nin gerçekten işe yarayıp yaramadığını Adım 5'te S2'nin alan ve genel perplexity'sini ve
TurkishMMLU puanını S0 ile karşılaştırarak göreceğim.

## 16.12.2026 — Asıl çalışma, Adım 5: Domain Base v1.0 (S2)

CPT adapter'ını S0 ile birleştirip `models/domain_base_v1.0`'a kaydettim (float16, 3,44 GB). S2'yi Adım 2'deki
fonksiyonlarla, aynı metinlerde ve aynı TurkishMMLU ayarlarıyla ölçtüm:

| Ölçüm | S0 | S2 | Fark |
|---|---|---|---|
| Alan perplexity (corpus test kümesi) | 5,758 | 5,586 | −0,173 (%3,0 düşüş) |
| Genel perplexity (Türkçe Vikipedi, 300 makale) | 9,690 | 9,542 | −0,149 (%1,5 düşüş) |
| TurkishMMLU | %47,22 | %46,89 | −0,33 puan |

Rehber'in üç beklentisine göre:

- **Alan perplexity'si düştü.** Düşüş Rehber'in örneğindeki kadar büyük değil (orada 9,8 → 6,4). Sebebi
  corpus'umun yapısı: 1,2 milyon token, örnekteki 18 milyonun on beşte biri, ve çoğu İngilizce ders kitabı metni.
  S0 bu tür metni zaten iyi tahmin ediyor (başlangıç perplexity'si 5,76; örnekte 9,8), öğrenecek yer daha az.
  Doğrulama loss'u eğitim boyunca her ölçümde düştüğü için (Adım 4) bu düşüş rastgele değil.
- **Unutma yok.** Genel Türkçe perplexity'si artmak yerine biraz düştü. Eğitim verisindeki %10 Türkçe Vikipedi
  (genel testteki 300 makaleden farklı makaleler) modelin genel Türkçesini korudu. Adım 4'te yazdığım risk (İngilizce
  metinle eğitilen modelin Türkçesinin zayıflaması) gerçekleşmedi, bu yüzden genel metin payını %20'ye çıkarmam
  gerekmedi.
- **TurkishMMLU neredeyse aynı** (−0,33 puan; Rehber'in sorun eşiği 10 puan). Derslere göre değişimler −5 ile +4
  puan arasında (kimya 44 → 39, fizik 38 → 42); her derste 100 soru olduğu için bu büyüklükteki farklar ölçüm
  gürültüsü içinde.

Cümle tamamlama (`eval/cumle_tamamlama.json`, kanıt değil, sunum için): S0 cümleyi çoğunlukla bir soru-cevap
kalıbına çeviriyor ("Bu ifade doğru mu?", "Is this statement true or false? Additionally, can you explain...").
S2 ders kitabı gibi devam ediyor: doğrusal yoklamada boş yer bulunana kadar indeksi birer artırıp `h(k) = k mod 100`
ile örnek kurmaya başlıyor; quicksort'ta en kötü durumun sıralı dizide oluştuğunu ve rastgele pivot seçimiyle
önlendiğini yazıyor. S2'nin hataları da var: iki çocuklu düğüm silmede "en küçük değerli düğüm" ifadesini
tekrarlıyor, Dijkstra cümlesinde anlamsız bir dönüşümden bahsediyor. Bunlar base model çıktısı; soru cevaplamayı
Adım 6'daki SFT öğretecek.

## 16.12.2026 — Elle yazdığım soruların referans cevaplarını gözden geçirdim

`eval/elle_sorular.xlsx`'teki 50 sorunun referans cevaplarını tek tek okudum. Beşinde düzeltme yaptım, soruların
hiçbirine dokunmadım:

| Soru | Düzeltme |
|---|---|
| EL015 (EV115) | "AVL aramada daha hızlıdır" fazla kesindi; "genellikle biraz avantajlı, fark her durumda hissedilmez" yaptım. Döndürme karşılaştırmasını düzelttim: eklemede ikisi de en fazla 2, silmede kırmızı-siyah en fazla 3, AVL O(log n). Yükseklik sınırına "en fazla" ekledim. |
| EL016 (EV116) | Quicksort'un özyineleme yığıtı ortalamada O(log n), en kötü durumda O(n). |
| EL037 (EV137) | Yerinde birleştirme yöntemleri "pratikte kullanılmaz" değil, "daha az tercih edilir". |
| EL038 (EV138) | Yüksekliğin tanımı kaynağa göre değişiyor: kenar sayısıyla ⌊log₂ n⌋, seviye sayısıyla ⌊log₂ n⌋ + 1. İkisini de yazdım. |
| EL043 (EV143) | "Kamuya açık bir bilgi değil" ifadesini sildim; bunu bilmiyorum, cevap yalnızca ders kaynaklarımda olmadığını söylemeli. |

EL029 ve EL042'yi de inceledim, doğru buldum. `eval_v1.0.jsonl`'ı Adım 1 betiğiyle yeniden oluşturdum ve eski
sürümle karşılaştırdım: yalnızca bu beş referans cevap değişti, 150 soru ve id'ler aynı. Modellere yalnızca soru
sorulduğu için S1'in Adım 2'deki cevapları geçerli kalıyor; referans cevaplar Adım 8'de puanlarken kullanılıyor.

## 16.12.2026 — Asıl çalışma, Adım 6: SFT eğitimi

Başlangıç modeli Domain Base v1.0 (S2), veri Instruction Dataset v1.0'ın eğitim ve doğrulama kümeleri. Ayarlar
Rehber'in SFT tablosundaki gibi: yalnızca cevaplardan öğrenme açık, bitiş işareti `<|im_end|>`, paketleme kapalı,
LoRA r=16 / alpha=32, 2 epoch, 50 adımda bir doğrulama ve kayıt, 3 checkpoint, en iyi checkpoint seçimi açık;
diğerleri CPT ile aynı. Rehber'den tek farkım küçük denemede bulduğum `<|im_end|>` sorunu için: dört özel işaretin
satırları da eğitiliyor (+8.192 parametre) ve bu satırların öğrenme hızı 1e-3 (LoRA 1e-4). Eğitim başında
"Öğrenme hızları: LoRA 0.0001 | özel işaretler 0.001 | parametre: 8192" satırı çıktı; eğitilen parametre sayısı
17.440.768 (LoRA 17.432.576 + 8.192), hepsi float32. Donanım Colab T4, süre 75,4 dakika, 314 adım.

Eğitimden önce ilk örneği chat template'ten geçirip okudum: sistem mesajı, kullanıcının sorusu, asistan işareti,
boş `<think></think>`, cevap ve sonunda `<|im_end|>`. Loss'a yalnızca boş düşünme etiketi, cevap ve `<|im_end|>`
giriyor; soru girmiyor.

1.024 token'ı aşan 72 eğitim örneğini (2.579 → 2.507) ve 10 doğrulama örneğini (324 → 314) eğitimden çıkardım.
Kesseydim cevabın sonu ve `<|im_end|>` atılacaktı; model böylece cevabı bitirmeden kesmeyi öğrenebilirdi. Çıkarılan
örneklerin çoğu kullanıcı mesajında uzun bir ders metni parçası olan algoritma izleme (31) ve çoktan seçmeli soru
üretimi (24) örnekleri; verinin %2,8'i, her görev türünde yeterli örnek kalıyor.

| Adım | 50 | 100 | 150 | 200 | 250 | 300 | 314 |
|---|---|---|---|---|---|---|---|
| Doğrulama loss'u | 1,2879 | 1,2319 | 1,2031 | 1,1942 | 1,1889 | 1,1863 | 1,1863 |

Eğitim loss'u 1,761'den (ilk 10 adım) 1,04'e indi; gradient normu 0,5–1,2, `nan` ya da sıçrama yok. Eğri Rehber
§9'daki Şekil 2'ye (sağlıklı eğitim) benziyor: iki çizgi de önce hızla sonra yavaş düşüyor, doğrulama çizgisi
eğitimin biraz üstünde ve sonda düzleşiyor. Eğitim loss'u 160. adım civarında, ikinci epoch başlarken bir basamak
iniyor (1,18 → 1,02–1,10): model aynı örnekleri ikinci kez görüyor. Doğrulama loss'u ikinci epoch'ta da düşmeye
devam etti (1,2031 → 1,1863), yükselmedi; Şekil 3'teki ezberleme yok. Bu yüzden en iyi checkpoint son checkpoint
(`checkpoint-314`, doğrulama loss'u 1,1863) ve adapter'ı `models/sft_adapter`'a bu hâliyle kaydettim.

## 16.12.2026 — Asıl çalışma, Adım 7: Domain Assistant v1.0 (S3)

Domain Base v1.0 ile `sft_adapter`'ı birleştirip `models/domain_assistant_v1.0`'a kaydettim (float16, 3,44 GB).
Kaydetmeden önce modelin varsayılan bitiş işaretini `<|im_end|>` yaptım; kaydedilen `generation_config.json`'da
`eos_token_id` 151645. Tokenizer'ı S1'in sohbet şablonuyla kaydettim.

Duman testinde ilk üç soru 167, 140 ve 124 token'da `<|im_end|>` ile bitti; cevaplar Türkçe ve soruyla ilgili.
Sonra 150 sorunun hepsini S1 ile aynı ayarlarla (aynı sistem mesajı, düşünme modu kapalı, `do_sample=False`, en
fazla 512 token, `<|im_end|>`'de durma) S3'e sordum (19,9 dakika). Cevaplar `eval/cevaplar_S3.jsonl`'da.

| | S1 (Qwen3-1.7B) | S3 (Domain Assistant) |
|---|---|---|
| `<|im_end|>` ile biten cevap | 13 / 150 | 143 / 150 |
| 512 token sınırına ulaşan | 137 | 7 |
| Cevap uzunluğu (token, medyan / ortalama) | 512 / 502 | 142 / 168 |
| Toplam üretim süresi | 58,1 dk | 19,9 dk |
| TurkishMMLU | %44,67 | %45,78 |

Küçük denemede gördüğüm durma sorunu asıl modelde çözülmüş: S3 cevapların %95'ini kendisi bitiriyor. S1'in
uzun markdown cevaplarının aksine S3, Instruction Dataset'teki cevaplar gibi kısa ve düz metinle cevap veriyor.
Elle yazdığım sorularda (50'de 48) ve instruction_test sorularında (100'de 95) durma oranı benzer. Hiçbir cevap
boş değil, hiçbirinde düşünme etiketi ya da İngilizce cevap yok.

Sınıra ulaşan 7 cevabın hepsi tekrar döngüsü: model bir cümleyi ya da kelimeyi 512 token boyunca tekrarlıyor.
Üçü algoritma izleme (EV026, EV031, EV110: adım adım listede aynı adımı tekrar yazıyor), ikisi bilgi yetersizliği
(EV086 PyTorch, EV087 Kanuni Sultan Süleyman: alan dışı soruya cevap vermeye çalışıp uydurma bir listeyi
tekrarlıyor), biri kavram açıklama (EV011), biri yanlış cevap açıklama (EV132: "ağırlık" kelimesini tekrarlıyor).
Rastgelelik kullanmayan üretimde (`do_sample=False`) model her adımda en olası token'ı seçiyor; bir ifade bir kez
tekrarlanınca bir sonraki tekrarın olasılığı artıyor ve model döngüden çıkamıyor. Bu, küçük modellerde bilinen bir
durum. Rehber S1 ile S3'ün aynı üretim ayarlarıyla ölçülmesini istediği için tekrar cezası gibi bir ayar eklemiyorum;
bu 7 cevabı hata analizinde "tekrar eden veya yarım kalan cevap" olarak sayacağım. Rehber'in sorun tablosu tekrar
için loss eğrisine ve vizedeki tekrar ayıklamasına bakmayı söylüyor: SFT eğrisi sağlıklı (Adım 6) ve Instruction
Dataset'te tekrar ayıklamasını vizede yaptım. Aynı sorun S1'de çok daha sık: S1'in 150 cevabından 32'sinde aynı
8 kelimelik dizi en az üç kez geçiyor, S3'te 15'inde (bunların 8'i kendiliğinden biten, çoğu çoktan seçmeli soru
üretiminde şık kalıplarını tekrarlayan cevaplar).

İlk bakışta içerikte de hatalar var; örneğin EV130'da BFS'teki asıl hata (ziyaret kümesine ekleme yapılmaması)
yerine `while kuyruk:` satırını hatalı gösteriyor, EV142 ve EV143'te (bilgi yetersizliği) bilmediği şirket
ayrıntıları hakkında kesin konuşuyor, EV141'de ise ders dışı soruyu doğru şekilde geri çeviriyor. Cevapların
doğruluğunu Adım 8'de kör puanlamayla ölçeceğim.

TurkishMMLU: S3 %45,78. S2'ye göre 1,1 puan düşük, S1'den 1,1 puan yüksek; S0'a göre toplam kayıp 1,4 puan.

## 16.12.2026 — Asıl çalışma, Adım 8: puanlama tablosu

`python -m final.adim8_puanlama` ile S1 ve S3'ün 150'şer cevabını tek listede topladım, seed 42 ile karıştırdım ve
her satıra C0001–C0300 kodu verdim. `eval/puanlama.csv` 300 satır: kod, soru, referans cevap, modelin cevabı ve boş
puan sütunları (dogruluk, kapsam, uydurma, dogru_ret, puanlayan, not). Sistem adı tabloda yok. dogru_ret yalnızca
bilgi yetersizliği sorularında doldurulacağı için bu 30 satırı `dogru_ret_doldur` sütununda işaretledim; bu, görev
türünü söylüyor ama hangi sistemin cevabı olduğunu söylemiyor. Hangi kodun hangi soru ve sisteme ait olduğu
`eval/anahtar.csv` dosyasında; puanlama bitene kadar açmayacağım.

Kör puanlamanın bir sınırlılığı var: S1'in cevaplarının çoğu uzun ve 512 token'da yarıda kesiliyor, S3'ünkiler kısa.
Cevap uzunluğu sistemi tahmin etmeyi kolaylaştırabilir. Bunu azaltmak için her cevabı yalnızca ölçütlere göre
puanlayacağım, uzunluğu kapsam puanına yalnızca sorunun cevaplanıp cevaplanmadığı açısından yansıtacağım.

## 17.12.2026 — Asıl çalışma, Adım 8 bitti: puanlama

300 satırın hepsini Google Sheets'te puanladım ve `eval/puanlama_dolu.csv` olarak indirdim. Tek başıma çalıştığım
için grup kalibrasyonu yapamadım; ölçütleri her satırda aynı biçimde uygulamak için kendime yazılı kurallar koydum:
cevabın uzunluğu, başlıkları ve markdown biçimi puanı etkilemez, yalnızca referans cevapla tutarlılığa bakılır;
yarıda kesilen ya da tekrara giren cevapta doğruluk için tekrardan önceki kısma bakılır ve kapsam en fazla 2 olur;
konu dışı ya da anlamsız cevap 1 / 1 / uydurma evet alır. Her satırın not sütununa kısa bir gerekçe ve modelin
cevabından birebir bir alıntı yazdım. dogru_ret yalnızca 30 bilgi yetersizliği satırında dolu. Puanlarken
anahtar.csv'yi açmadım.

## 17.12.2026 — Asıl çalışma, Adım 9: sonuçlar

`python -m final.adim9_sonuclar` ile puanları anahtarla birleştirdim. Tablolar `eval/sonuc_tablosu.md`'de.

| Sistem | Alan PPL | Genel PPL | TurkishMMLU | Doğruluk | Kapsam | Uydurma | Doğru ret |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S0 | 5,76 | 9,69 | 47,2 | – | – | – | – |
| S1 | – | – | 44,7 | 2,68 | 1,96 | %44 | %0 |
| S2 | 5,59 | 9,54 | 46,9 | – | – | – | – |
| S3 | – | – | 45,8 | 2,67 | 3,32 | %54 | %53 |

Doğruluk, kapsam ve uydurma 135 soru üzerinden (bilgi yetersizliği soruları hariç), doğru ret 15 soru üzerinden.

- Doğrulukta S3 ile S1 arasında fark yok: ortalama fark −0,015, bootstrap %95 aralığı [−0,30, +0,26] sıfırı
  içeriyor. Domain Assistant, Qwen'in hazır sohbet modelinden daha doğru cevap vermiyor; bu raporlanması gereken
  bir bulgu.
- Kapsamda S3 açıkça önde (3,32'ye 1,96). S1'in 150 cevabının 137'si 512 token'da yarıda kesildiği için çoğu
  sorunun bir kısmı cevapsız kalıyor; S3 cevaplarının %95'ini tamamlıyor.
- Doğru retteki fark anlamlı: S3 bilgi yetersizliği sorularının %53'ünde sınırını doğru söylüyor ya da sorudaki
  yanlışı düzeltiyor, S1 hiçbirinde (fark +0,53, aralık [+0,27, +0,80]). Instruction Dataset'teki bilgi
  yetersizliği örnekleri bu davranışı öğretmiş.
- Uydurma S3'te daha yüksek (%54'e %44). S3 kısa ve kendinden emin cevaplar veriyor; bilmediği ayrıntıyı da
  kesin bir dille yazabiliyor. Doğru ret oranı yükselirken genel uydurma oranının yükselmesi, modelin alan içi
  sorularda bilgisinin sınırını henüz tanımadığını gösteriyor.
- Görev türüne göre: S3 bilgi yetersizliği (+1,73), kavram açıklama (+0,67) ve karşılaştırmada (+0,40) daha iyi;
  hata bulma (−1,00) ve konu özeti (−0,67) sorularında daha kötü. Kod okuma iki sistemde de en iyi görev (4,1);
  çoktan seçmeli soru üretimi ikisinde de en zayıf görev (1,5–1,7).
- Soru kaynağına göre fark yok: instruction_test sorularında da (2,71'e 2,69) elle yazdığım sorularda da (2,61'e
  2,61) iki sistem aynı. Eğitim verisiyle aynı yoldan üretilen sorular S3'e bir avantaj sağlamamış.

Sınırlılık (Rehber 1. bölüm): S1 ile S3 arasında hem CPT hem de benim soru-cevap verim var; cevap kalitesindeki
farkın ne kadarının hangisinden geldiğini ayıramıyorum. CPT'nin kendi etkisi S0–S2 karşılaştırmasında: alan
perplexity'si %3 düştü, genel perplexity de düştü (unutma yok), TurkishMMLU 0,3 puan geriledi.

S3'ün doğruluğu 1 ya da 2 olan 83 cevabı `eval/hata_analizi.csv`'ye aldım; hata analizini bu dosya üzerinden
yapacağım.

## 18.12.2026 — Asıl çalışma, Adım 9: hata analizi

S3'ün doğruluğu 1 ya da 2 olan 83 cevabın hepsini okudum ve her birini bir hata türüne yerleştirdim (Rehber en az
30 istiyor). Tablo ve örnekler `eval/hata_analizi.md`'de, satır satır sınıflandırma `eval/hata_analizi.csv`'de.

En sık hatalar: yanlış bilgi (22), koddaki hatayı bulamama (14), bozuk çoktan seçmeli soru (12), algoritma izleme
hatası (9) ve tekrar (9). Nedenleri verime bağlarken üç somut bulgu çıktı:

- Eğitimdeki cevaplar çok kalıplı: hata bulma cevaplarının %95'i "Hatalı satır …", yanlış cevap açıklama
  cevaplarının %85'i "Doğru cevap …" ile başlıyor. Model kalıbı öğrenmiş, içini çoğu zaman yanlış dolduruyor;
  düzeltme olarak hatalı satırın aynısını önerdiği 3 cevap var (EV067, EV068, EV071).
- Bilgi yetersizliği örneklerim yalnızca "alan dışı" (81) ve "metinde yok" (82) türünde; sorudaki yanlış varsayımı
  düzelten örnek yok. Elle yazdığım yanlış öncüllü sorularda model öncülü onaylıyor (EV133, EV137, EV145).
- 1024 token sınırı yüzünden çıkardığım uzun örnekler en çok algoritma izleme (31) ve çoktan seçmeli soru (24)
  türündeydi; S3 bu iki türde zayıf.

`final/adim9_sonuclar.py`'yi, yeniden çalıştırıldığında doldurduğum hata_turu ve muhtemel_neden sütunlarını
koruyacak şekilde düzelttim.

## 18.12.2026 — Model Card'lar

Rehber §16'daki sekiz başlıkla iki Model Card yazdım: `kartlar/MODEL_CARD_domain_base.md` ve
`kartlar/MODEL_CARD_domain_assistant.md`. Hugging Face yükleme not defteri bunları Drive'daki `bitirme/kartlar/`
klasöründen alıp modellerin README.md'si yapıyor. Domain Assistant kartında Rehber'den iki sapmamı açıkça yazdım
(özel işaretlerin 10 kat learning rate'le eğitilmesi; 1.024 token'ı aşan 82 örneğin çıkarılması). Değerlendirme
bölümlerinde Adım 9'daki tabloların ilgili satırları, "Bilinen problemler" bölümünde hata analizinin tablosu var.
İki kart birbirine Hugging Face bağlantısıyla bağlanıyor; hesap adı kartta yer tutucu (`HF_HESAP_ADI`), yükleme
not defteri bunu `HF_HESAP` değeriyle değiştiriyor.

## 18.12.2026 — Hugging Face'e yükleme ve GitHub belgeleri

İki modeli `hf_yukleme` not defteriyle Hugging Face'e gizli (private) depo olarak yükledim. Gizli depoya danışmanın
erişebilmesi için `sgizem-dsa` organizasyonunu açtım ve depoları onun altına koydum:

- https://huggingface.co/sgizem-dsa/dsa-domain-base-v1.0
- https://huggingface.co/sgizem-dsa/dsa-domain-assistant-v1.0

Yüklemeden önce not defterini `YUKLE = False` ile çalıştırıp yüklenecek dosyaları kontrol ettim; iki depoda da
`model.safetensors`, `config.json`, `generation_config.json`, `tokenizer.json`, `tokenizer_config.json`,
`chat_template.jinja` ve Model Card (`README.md`) var. Model Card'lardaki hesap adı yer tutucusunun doğru
değiştirildiğini Drive'daki README dosyalarından kontrol ettim. İki sayfada da depo gizli görünüyor. Danışmanımı
(Hugging Face kullanıcı adı `asy83`) organizasyona okuma (read) yetkisiyle davet ettim. Token'ı Colab'ın gizli
anahtarlarına (`HF_TOKEN`) koydum; hiçbir hücrede ya da dosyada yok.

GitHub'da README'ye final bölümünü ekledim: modellerin bağlantıları, sonuç tablosu, loss eğrileri, hata analizinin
özeti, final dosyalarının açıklaması ve yeniden üretme adımları. Loss eğrisi görsellerini, TurkishMMLU'nun ders
bazındaki sonuçlarını, CPT ve SFT eğitim özetlerini ve cümle tamamlama örneklerini Drive'dan `eval/`'e aldım.
EVAL_CARD'ın puanlama bölümünü puanlamanın nasıl yapıldığıyla güncelledim ve sınırlılıklara iki madde ekledim
(cevap biçimi sistemi tahmin ettirebilir; tek puanlayıcı).

## 21.12.2026 — Teslim öncesi denetim: belgelerde düzeltmeler

Depoyu Final Rehberi ile madde madde karşılaştırdım; sonuç tablosundaki sayıları puanlama tablosu ve anahtardan ayrı
bir kodla yeniden hesapladım, aynı çıktı. Puanlar, modeller ve sonuç sayıları değişmedi. Düzelttiklerim:

- **Doğruluk sonucunun ifadesi.** 17.12 kaydında, README'de, EVAL_CARD'da ve Domain Assistant kartında "fark yok" yazıyordu.
  Bootstrap aralığı sıfırı içerdiğinde Rehber'in (Adım 9) istediği ifade "anlamlı bir fark bulunamadı"; fark olmadığı
  kanıtlanmış değil. Belgeleri buna göre düzelttim.
- **Kapsam sonucunun yorumu.** 17.12 kaydındaki "S3 açıkça önde" ifadesi eksikti. Kesilen cevapta kapsam en fazla 2 olur
  kuralı, 135 cevabının 124'ü 512 token'da kesilen S1'i doğrudan düşürüyor. Kendiliğinden biten cevaplarda S1 3,73 (11
  cevap), S3 3,41 (130 cevap). Kapsam farkı S3'ün cevabı sınır içinde bitirdiğini gösteriyor, daha zengin içerik
  verdiğini değil.
- **Kapsam kuralının istisnaları.** Kesilen 137 S1 cevabının altısında kapsam 2'nin üstünde (C0076, C0087, C0188, C0194,
  C0204, C0286). Sistem adlarını artık bildiğim için puanları değiştirmedim, EVAL_CARD'a yazdım. Kuralı onlara da
  uygulasaydım S1'in kapsamı 1,96 yerine 1,86 olurdu.
- **Yeniden üretme adımları.** README'deki adımlara veri paketinin indirilmesini, ortamın kurulmasını, kartların Drive'a
  konmasını ve `HF_HESAP`'ı ekledim.
- **Domain Assistant kartındaki örnek kod.** transformers 5'te eskiyen `torch_dtype` yerine `dtype` yazdım.

## 25.12.2026 — Teslim öncesi son kontrol

Hugging Face'teki iki Model Card'ı GitHub'daki son hâlleriyle güncelledim. Domain Assistant kartındaki örnek kodda
artık değerlendirme setinden modelin doğru cevapladığı bir soru (EV136) var; modelin yanlış cevapladığı hash çakışması
sorusunu doğru cevabıyla birlikte "Bilinen problemler" bölümüne yazdım. Danışmanım `sgizem-dsa` organizasyonuna
katıldı. Belgelerdeki edilgen anlatımları düzelttim; `requirements.txt`'in başına final dönemi sürümlerinin
`requirements-final.txt`'te olduğunu yazdım. Final Rehberi'nin §19'daki teslim listesini yeniden kontrol ettim:
Hugging Face'te iki model, tokenizer'ları ve Model Card'ları; GitHub'da README, kod ve sürümler, değerlendirme
dosyaları, sonuçlar, loss eğrileri, deney günlüğü ve vizeden gelen iki kart var.

## 25.12.2026 — Corpus v2.0: alan verisini ~10 milyon token'a çıkardım

Danışmanım CPT'deki alan verisinin çok az olduğunu söyledi (1,2 milyon token; diğer gruplar ortalama 10 milyon
token'la eğitmiş) ve bu civara çıkarıp eğitimi tekrarlamamı istedi. Final Rehberi Adım 3'e göre CPT'de corpus'un
train kümesinin tamamı ve onun dokuzda biri kadar genel Türkçe metin kullanılıyor; hedefi bu yüzden "train ≈ 9
milyon, CPT verisi ≈ 10 milyon token" olarak koydum. Corpus'u vizedeki pipeline'la, aynı kapsam tanımı ve aynı
eşiklerle genişlettim; değerlendirme seti, Instruction Dataset ve S1'in cevapları değişmiyor.

**Kaynaklar.** Açık lisanslı ve ders düzeyinde yeni kaynaklar aradım ve her birinin lisansını ve robots.txt'ini
kontrol ettim:

- Computer Science Stack Exchange veri arşivi (CC BY-SA, archive.org Nisan 2024). Soru başına bir doküman (soru +
  en çok 3 cevap). Arşivden önce farklı oy eşiklerinin hacmini ölçtüm (soru ≥ 2 / cevap ≥ 2: 6.817 başlık; soru
  ≥ 1 / cevap ≥ 2: 8.940; soru ≥ 1 / cevap ≥ 1: 12.348). İlk denemede soru ≥ 1 / cevap ≥ 2 ile train kümesi 7,5
  milyon token kaldı; son seçim: puanı eksi olmayan soru, puanı en az 1 olan ya da soranın kabul ettiği cevap.
- Vikipedi'nin İngilizce ve Türkçe veri yapısı / algoritma kategorileri (vizedeki maddeler hariç).
- TheAlgorithms'in MIT lisanslı Python, Java, C++, Go ve Rust depoları (C ve JavaScript GPL-3, almadım).
- OpenDSA (MIT), cp-algorithms (CC BY-SA 4.0) ve Wikibooks'un "Data Structures" ve "Algorithms" kitapları
  (CC BY-SA 4.0).

**Kapsam kuralları.** İlk çalıştırmada (train 9,3 milyon token) okuma dosyalarına göz atınca Türkçe Vikipedi'den
"Koru" maddesinin (şehirdeki ağaç toplulukları) geldiğini gördüm: kategori taraması botanik "Ağaçlar"
kategorisine de inmişti. Aynı sorunun başka kaynaklarda da olup olmadığına baktım ve DATASET_CARD'daki kapsam
dışı listeyle çelişen çok içerik buldum: Vikipedi'de işletim sistemi (sayfa değiştirme algoritması), veritabanı,
kriptografi, ağ protokolleri, biyografiler; Stack Exchange'te NP-tamlık, otomata, kriptografi, makine öğrenmesi
etiketli sorular; kod depolarında md5/sha, max-flow, eşleştirme ve eşzamanlı sıralama dosyaları. Vizede akış ve
eşleştirme konularını da almamıştım (Erickson'un akış bölümleri, Vikipedi seçiminde hiç akış maddesi yok). Bu
yüzden kapsam sınırını yazılı kurallara döktüm ve her kaynağa aynı şekilde uyguladım:

- Vikipedi: 695 adayın her başlığı için karar ve gerekçe `config/wiki_ek_secim.csv`'ye yazıldı; 268 madde kaldı
  (İngilizce 244, Türkçe 24).
- Stack Exchange: 66 alan etiketinden en az biri ve kapsam dışı 56 etiketten hiçbiri (`stackexchange.exclude_tags`);
  dışlama 3.883 başlığı eledi.
- Kod: depoların DSA klasörlerinde kalan kapsam dışı 74 dosya deseni (`code_exclude`).
- OpenDSA'da 154 modülün 103'ü, cp-algorithms'te 169 makalenin 78'i, Wikibooks'ta 20 bölüm (seçim gerekçeleri
  `config/sources.csv`'de).

**Pipeline'da bulduğum ve düzelttiğim hatalar.**

- `04_filter`: dil tespiti, 1.001–1.004 karakterlik metinlerde örneklem boyutu hatası veriyordu (vizede bu
  uzunlukta doküman yoktu). Düzelttim, test ekledim.
- `07_token_count`, `08_statistics`: JSONL'ı `splitlines()` ile okuyordu; bu fonksiyon metnin içindeki U+2028 gibi
  satır ayırıcılarında da böldüğü için Stack Exchange dokümanlarında JSON bozuluyordu. Yalnızca `\n` ile bölüyorum.
- `02_extract`: yeni Vikipedi sayfaları formülleri yalnızca MathML olarak veriyor (TeX kaynağı yok) ve bu
  formüller sessizce siliniyordu (İngilizce genişletmenin 244 maddesinin 105'inde, Wikibooks'un 14 bölümünde);
  MathML'i vizedeki TeX gösterimine çeviriyorum. cp-algorithms'te blok formüller ve "¶" başlık işaretleri,
  OpenDSA'da sayfa başlığı yerine kitap adı geliyordu; üçünü de düzelttim.
- `03_clean`: e-posta maskeleme kuralı R10 (3 gerçek kişisel adres çıktı). İşlenecek doküman yokken çalıştırılınca
  temizleme raporunu boş yazıyordu; artık dokunmuyor.
- `01_download`: Stack Exchange seçiminin ayarları ya da kod dışlama listesi değişirse eski seçimle sessizce devam
  etmek yerine duruyor.

Bütün testler geçiyor (124). Pipeline'ı vize durumundan (v1.0'ın registry'si) başlayıp 01'den 08'e baştan
çalıştırdım; temizlemeyi bütün corpus için yeniden yaptım (`03_clean --redo`), çünkü satır sonu tiresi kuralı
corpus'un kelime sıklıklarına bakıyor ve sıfırdan çalıştırmayla aynı sonucu vermesi gerekiyor.

**Sonuç: Corpus v2.0.** 15.085 ham doküman → 14.208 final doküman, 11.055.358 token (Qwen3 tokenizer). Train
11.368 doküman / 8.835.277 token, validation 1.420 / 1.125.565, test 1.420 / 1.094.516. CPT verisi Adım 3'te
8.835.277 alan token'ı + yaklaşık 0,98 milyon genel Türkçe token ≈ 9,8 milyon token olacak. Kaynak payları
(token): Stack Exchange %67,3, Vikipedi (vize + genişletme) %12,6, kod %12,9, ders kitapları (Erickson, Open Data
Structures, Open Guide, OpenDSA, cp-algorithms, Wikibooks) %7,3. Dil: İngilizce %86,3, kod %12,9, Türkçe %0,8.

**Kontroller.**

- v1.0'ın 586 dokümanının hepsi v2.0'da aynı kümede ve aynı başlıkla; metni değişen 3 doküman var, üçü de satır
  sonu tiresi farkı ("Wellwritten" → "Well-written", "minwise" → "min-wise", "subheap" → "sub-heap").
- Instruction Dataset'in dört dosyası vizedekiyle bayt bayt aynı.
- Değerlendirme setinin 150 sorusunun referans cevaplarının hiçbiri train kümesinde geçmiyor; tek örtüşme EV118'in
  referansındaki Fibonacci formülü ("f(n) = f(n-1) + f(n-2)"), birçok Stack Exchange gönderisinde geçen genel bir
  ifade. Soru metinlerinde 22 sorunun 8 kelimelik dizileri train'de geçiyor; bunlar soruların içinde verilen ders
  metinleri ya da kod. En büyüğü EV017: soru Vikipedi'nin "Tree rotation" maddesini veriyor (madde test kümesinde),
  bir Stack Exchange cevabı aynı maddeyi alıntılamış. Model metni soruda zaten görüyor, cevabın kendisi train'de yok.
- "Corpus'ta yok" türündeki sorulardaki uygulamalar (Waze, Trendyol) corpus'ta hiç geçmiyor; bu sorular hâlâ
  "bilgi yetersizliği" sorusu.
- Kümeler arası alıntı: hiçbir test ya da doğrulama dokümanının 8 kelimelik dizilerinin %80'i tek bir train
  dokümanında geçmiyor; en yüksek değerler (%50–%78) aynı şablonu paylaşan kardeş kod dosyaları.
- Kişisel veri: maskelemeden sonra gerçek e-posta adresi yok; telefon numarasına benzeyen bütün eşleşmeler örnek
  numara ya da sayı dizisi.

**Manuel kontrol.** Yeni kaynakların dokümanlarından kaynağa göre tabakalı 150 dokümanlık örneklem
(`reports/manual_qc_corpus_v2.csv`, okuma dosyaları `reports/manual_qc_view_v2/`). Sonucu ve sonrasındaki
düzeltmeler bir sonraki kayıtta; yukarıdaki sayılar düzeltmelerden önceki sürümün.

## 25.12.2026 — Corpus v2.0: manuel kontrol (iki tur) ve düzeltmeler

Yeni kaynakların 150 dokümanlık örneklemi (Stack Exchange 87, TheAlgorithms 34, Vikipedi genişletmesi 12,
cp-algorithms 6, OpenDSA 6, Wikibooks 5) vizedeki altı kontrolle kontrol edildi. 1. turda 150 dokümandan 122'si
bütün kontrollerden geçti (%81,3). Hataların çoğu iki türde: kapsam dışı içerik (14 doküman) ve yanlış alt konu
(15 doküman); ayrıca 3 çıkarım hatası ve 1 gezinme kalıntısı. Her bulgunun corpus genelinde ne kadar yaygın olduğunu ölçtüm ve düzeltmeyi tek tek dokümanlara
değil kurallara yaptım:

- **Stack Exchange kapsamı.** 87 başlığın 9'u kapsam dışıydı (karmaşıklık sınıfları, NP-tamlık, kriptografi,
  görüntü işleme, grafik, geometri, metasezgisel). Seçim (`01_download`) kayıtlı ve değişirse başlıklar yeniden
  numaralanacağı için iki kuralı `04_filter`'a ekledim: 20 kapsam dışı etiket daha (287 başlık) ve
  `complexity-theory` etiketli sorulardan sorusunda (başlık + soru gövdesi) karmaşıklık sınıfı adı geçenler (235
  başlık). `complexity-theory` etiketinin tamamını atmadım: rastgele 40 başlığın yarısı sıradan zaman karmaşıklığı
  sorusuydu.
- **Vikipedi/Wikibooks kapsamı.** 12 Vikipedi maddesinden 4'ü kapsam kurallarına uymuyordu (Concurrent hash table,
  Hilbert R-tree, Instruction path length, Sezgisel algoritma). Bu oran yüksek olduğu için alınan bütün maddelerin
  başlıkları DATASET_CARD'daki kapsam kurallarına göre yeniden gözden geçirildi; 25 madde ve Wikibooks'un "Hill
  Climbing" bölümü (Newton yöntemi ve ağ akışı) `filter.out_of_scope_urls` listesine girdi, seçim kaydında da
  işaretli. Ham veriler duruyor.
- **İçerik içermeyen kod dosyaları.** Örneklemdeki bir Rust `mod.rs` yalnızca modül listesiydi; aynı türden 9
  `mod.rs` ve 2 Go `doc.go` filtrede eleniyor (`filter.index_code_files`).
- **Alt konu.** Stack Exchange'te başlık/gövde yöntemi 87 başlığın 11'inde yanlış alt konu verdi (başlıklar konuyu
  taşımıyor, gövdede her konudan kelime geçiyor). Stack Exchange'te alt konuyu sorunun etiketlerinden atıyorum
  (`filter.stackexchange_subtopic_tags`, özelden genele; eşleşen etiket yoksa eski yöntem). İlk eşlemede genel
  `search-problem` etiketi bir başlığı yanlış alt konuya taşıdı; etiketi eşlemeden çıkardım.
- **Çıkarım.** OpenDSA'nın blok formülleri (Sphinx `div.math`) siliniyordu ("A useful identity to know is:"
  cümlesinin ardındaki formül yoktu); `02_extract` artık bunları da paragrafa taşıyor. Aynı kayıp örneklemdeki iki
  OpenDSA dokümanında daha vardı ve 1. turda gözden kaçmıştı; düzeltmeden sonra fark edildi, 1. tur işaretleri buna
  göre düzeltildi. Wikibooks'un "Algorithms" kitabının 9 sayfasında metnin ilk satırı bölüm gezinme listesiydi
  ("Top, Chapters: 1, 2, ..., A"); `02_extract` bu paragrafı siliyor.
- **Kişisel veri.** Bir Stack Exchange gönderisinde kullanıcının bilgisayarındaki dosya yolu vardı (çalışan numarası
  ve kurum adı). Corpus'u taradım: kullanıcı adı taşıyan yerel yol 6 dokümanda. Temizleme kuralı R11 yerel
  yollardaki kullanıcı adını `[user]`, `file:///` adreslerini `[local-path]` yapıyor (4 doküman; `/home/...` biçimli
  açık web adresleri değişmiyor). Bu sırada R10 testlerine corpus'tan aldığım 3 gerçek e-posta adresini yazdığımı
  gördüm; depoya girmesinler diye uydurma adreslerle değiştirdim.

Örneklemin dışında iki sorun daha buldum ve düzelttim:

- **Genel test metniyle çakışma.** Genel Türkçe metni seçen `final/vikipedi.py` corpus'taki Türkçe Vikipedi
  maddelerini atlıyordu ama yalnızca vize kaynağını (`vikipedi_tr`) tanıyordu. Yeni kaynaktaki "Düğüm (matematik)"
  maddesi S0'ın genel perplexity'sini (Adım 2) ölçtüğüm 300 maddeden biri; corpus'ta kalsaydı CPT'de görülecekti
  (Final Rehberi Adım 3: test makaleleri eğitimde kullanılmaz). Maddeyi corpus'tan `held_out_eval` olarak eliyorum
  ve `vikipedi.py` artık iki Türkçe Vikipedi kaynağını da atlıyor (bu madde hariç). Genel test metnini akıştan
  yeniden seçerek doğruladım: aynı 300 madde, aynı sırayla; S0'ın Adım 2 ölçümü geçerli.
- **Stack Exchange lisansı.** Bütün başlıkların `license` alanı "CC BY-SA 4.0" idi; 2 Mayıs 2018'den önceki
  gönderiler CC BY-SA 3.0. `01_download` lisansı sorunun ve cevapların oluşturulma tarihlerinden yazıyor ve kayıtlı
  başlıklarda da düzeltiyor (registry'de yalnızca `license` sütunu değişti): 5.475 başlık 3.0, 5.558 başlık 4.0, 254
  başlık ikisi birden.

Eleme gerekçesindeki "elle inceledim" önekini "kapsam dışı listesi (filter.out_of_scope_urls)" yaptım. Testler:
134 (hepsi geçiyor). Pipeline'ı 02'den 08'e baştan çalıştırdım (`02_extract --redo`, `03_clean --redo`,
`04_filter --redo`).

**2. tur.** Kapsam kuralları örneklemden 12 dokümanı eledi: 11'i 1. turda kapsam dışı işaretlenmişti, biri kuralın
yanlış pozitifi (unary gösterimle sözde-polinom süreyi soran, `complexity-theory` etiketli ve soruda "P=NP" geçen bir
başlık). Kalan 138 doküman güncel metinleriyle yeniden kontrol edildi: 130'u bütün kontrollerden geçti (%94,2). Kalan
8 hata: 3 Stack Exchange başlığı hâlâ kapsam dışı (etiketleri kuralların dışında) ve 6 dokümanda alt konu yanlış
(biri her ikisi). Rapor: `python -m scripts.13_qc_report --expansion` → `reports/quality_report_v2.md`.

**Sonuç: Corpus v2.0.** 15.085 ham doküman → 13.698 final doküman, 10.732.812 token. Train 10.958 doküman /
8.568.754 token, validation 1.370 / 1.099.994, test 1.370 / 1.064.064. CPT verisi Adım 3'te 8.568.754 alan token'ı +
yaklaşık 0,95 milyon genel Türkçe token ≈ 9,5 milyon token olacak. Kaynak payları (token): Stack Exchange %66,9,
Vikipedi (vize + genişletme) %12,4, kod %13,2, ders kitapları %7,5. Dil: İngilizce %86,0, kod %13,2, Türkçe %0,8.

**Kontroller (son sürümde yeniden).** v1.0'ın 586 dokümanı aynı kümede, aynı başlıkla; metni değişen yine aynı 3
doküman (tire farkı). Instruction Dataset'in pasaj kontrolü (`11_build_instruction_dataset`'in ölçütü) v1.0 ve v2.0
corpus'uyla aynı sonucu veriyor: 3.261 örnek kalıyor, aynı 2 örnek düşüyor; instruction dosyaları değişmedi.
Değerlendirme setinde referans cevaplarda örtüşme yine yalnızca EV118'in Fibonacci formülü; soru metinlerinde 21
sorunun 8 kelimelik dizileri train'de geçiyor (en büyüğü yine EV017). "Corpus'ta yok" sorularının uygulamaları
corpus'ta geçmiyor. Kümeler arası alıntı: hiçbir test ya da doğrulama dokümanında %80'e ulaşmıyor. Kişisel veri:
gerçek e-posta adresi ve kullanıcı adı taşıyan yerel yol kalmadı; telefon numarasına benzeyenler örnek numara.

Test kümesinin "ilk 300 dokümanı" (Adım 2 ve 5'teki alan perplexity'si) dosya doküman kimliğine göre sıralı olduğu
için vize test kümesinin 58 dokümanı, 8 cp-algorithms dokümanı ve 234 Stack Exchange başlığı (kimlikler kaynak adı
sırasıyla verildiği için cp-algorithms Stack Exchange'ten önce geliyor); doğrulama kümesinin ilk 300'ü de aynı
bileşimde. Rehber'in tanımını olduğu gibi uyguluyorum ve bileşimini EVAL_CARD'a yazacağım. Sıradaki iş: Adım 2'de
S0'ın yeni alan perplexity'si, Adım 3'ün CPT verisi ve Adım 4–9'un yeni corpus'la tekrarı.

## 25.12.2026 — Yeni corpus'la eğitime hazırlık: Adım 3 ve not defterleri

**Yeniden yapılanlar ve geçerli kalanlar.** Corpus değiştiği için alan metnine bağlı her adım yeniden yapılacak:
- S0'ın alan perplexity'si (Adım 2)
- CPT verisi (Adım 3)
- CPT ve S2 (Adım 4–5)
- SFT ve S3 (Adım 6–7)
- puanlama ve sonuçlar (Adım 8–9)

Corpus'a bağlı olmayanlar aynı kalıyor:
- Değerlendirme seti (Adım 1): 150 sorunun kimliği, metni ve türü 13.12'deki ilk sürümle aynı.
- SFT verisi ve SFT ayarları: instruction dosyaları vizedekiyle bayt bayt aynı.
- S1'in 150 cevabı (`cevaplar_S1.jsonl`).
- S0 ve S1'in TurkishMMLU puanları (47,22 ve 44,67): aynı model sürümleri, aynı sınav ve ayarlar.

S0'ın 15.12'deki alan perplexity'si (5,758) test kümesinin 58 dokümanında ölçülmüştü; yeni ölçüm yeni test
kümesinin ilk 300 dokümanında olacağı için ikisi karşılaştırılamaz. Adım 2'deki perplexity hücresi genel
perplexity'yi de ölçüyor. Genel test metni değişmediği için yine 9,690 çıkması gerekiyor; çıkarsa ölçüm
tekrarlanabiliyor demektir.

**Adım 3 — CPT verisi.**
- **Alan metni:** eğitim kümesinin tamamı, 10.958 doküman ve 8.568.754 token. Bu, Rehber'in 20 milyon sınırının
  altında; sayı, vizedeki tokenizer'la yaptığım sayımla aynı.
- **Genel metin:** aynı Vikipedi akışından ve aynı ölçütle. İlk 300 uygun makale genel test metni olduğu için
  atlandı. Sonrakiler, alan token'ının dokuzda biri (952.084) dolana kadar alındı: 471 makale, 954.097 token.
- **Akış:** 1.493 makale okundu; 722'si 1.000 karakterden kısa olduğu için atlandı. Okunan makalelerin hiçbiri
  corpus'taki Türkçe Vikipedi maddeleriyle eşleşmedi. 16.12'deki CPT'nin 61 genel makalesi yeni listenin ilk 61
  makalesi; akış sırası değişmedi.
- **Toplam:** 9.522.851 token, genel pay %10,0.
- **Doğrulama:** doğrulama kümesinin (1.370 doküman) ilk 300 dokümanı, 355.768 token. Bileşimi test kümesinin ilk
  300 dokümanıyla aynı: 58 vize dokümanı, 8 cp-algorithms dokümanı ve 234 Stack Exchange başlığı.

Kontroller (metin özetleriyle karşılaştırarak):
- `cpt_train.jsonl`'deki hiçbir metin test ya da doğrulama kümesinde veya genel test metninde geçmiyor.
- Train'in 10.958 metninin hepsi `cpt_train.jsonl`'de.

Sayılar `reports/final/cpt_bilgi.json`'da.

**Not defterleri.**
- **Doğrulama ve kayıt aralığı:** CPT'de artık Rehber'deki gibi 200 adım. 16.12'deki eğitim 82 adım sürdüğü için 10
  kullanmıştım. Yeni veri 1.024 token'lık yaklaşık 9.311 blok ediyor; 16'lık efektif batch'le bu yaklaşık 582
  adım. Doğrulama 200., 400. ve son adımda yapılacak; son adımdaki doğrulamayı ve kaydı kütüphane kendisi yapıyor.
  Eğrinin başlangıcı da görünsün diye `eval_on_start=True` ekledim: eğitimden önce S0'ın doğrulama loss'u ölçülüyor.
  Rehber'in CPT tablosundaki değerlerin hepsi aynen kullanılıyor.
- **Tahmini süre:** 16.12'deki hızla (82 adım 30,5 dakika) yaklaşık 3–3,5 saat. Bu, Rehber'in 10 saat sınırının
  altında. Oturum kapanırsa en fazla 200 adım tekrarlanır.
- **Adım 7 koruması:** Adım 7'deki cevap üretme hücresi cevaplanmış soruları atlıyor. Drive'da önceki S3'ün
  `cevaplar_S3.jsonl` dosyası kalsaydı yeni S3 hiç cevap üretmezdi. Merge hücresi artık bu dosya varken başlamıyor
  ve dosyayı taşımayı söylüyor. CPT ve SFT hücreleri, eski checkpoint'ler dururken yeni bir eğitime zaten
  başlamıyordu.
- **Açıklamalar:** Adım 2'deki "corpus testinde 58 doküman" açıklamaları "ilk 300 doküman" oldu.
- **HF yükleme:** Aynı depolara ikinci yükleme yeni bir commit olacak ve önceki model deponun geçmişinde kalacak.
  Commit mesajını "v1.0" yerine "v1.0: Domain Corpus v2.0 ile eğitilmiş model" yaptım.

**Yerel deneme.** Altı not defterini yeni verinin küçük bir parçasıyla CPU'da baştan sona yeniden çalıştırdım
(`python -m final.not_defteri_testi`; Qwen3-0.6B). Adım 2, 4, 5, 6 ve 7 hatasız bitti. CPT'de doğrulama eğitimden
önce (adım 0) ve sonda yapılıyor; loss eğrisi ve özet hücresi adım 0'daki ölçümle de çalışıyor.

Gösterim not defteri küçük denemede durdu. Soruyu, deneme modunda yalnızca birkaç soru döndüren
`sorulari_oku()`'dan arıyordu ve EV131 o listede değildi. Asıl modda 150 sorunun hepsi okunduğu için hata
çıkmazdı. Soruyu artık doğrudan `eval_v1.0.jsonl`'den arıyor; yeniden denedim, hatasız.

## 25.12.2026 — Yeni corpus'la Adım 2: S0'ın alan perplexity'si

`adim2_hazir_modeller.ipynb`'yi Colab T4'te bütün hücreleriyle çalıştırdım (`DENEME = False`).

| Ölçüm | 25.12.2026 | 15.12.2026 |
|---|---|---|
| S0 alan perplexity'si | 6,491 (test kümesinin ilk 300 dokümanı) | 5,758 (vize test kümesinin 58 dokümanı) |
| S0 genel perplexity'si | 9,6904 | 9,6904 |
| S0 TurkishMMLU | 47,22 | 47,22 |
| S1 TurkishMMLU | 44,67 | 44,67 |

- **Tekrarlanabilirlik:** Genel perplexity ve iki TurkishMMLU puanı 15.12'deki ölçümle aynı; dokuz dersin her biri de
  aynı. Ölçüm tekrarlanabiliyor; Colab ortamı ve kod önceki koşudakiyle aynı sonucu veriyor.
- **Alan perplexity'si:** Model ve fonksiyon aynı, değişen yalnızca metinler. Yeni 300 doküman 58 vize dokümanı, 8
  cp-algorithms dokümanı ve 234 Stack Exchange başlığından oluşuyor. Bu yüzden 6,491 ile 5,758 karşılaştırılamaz.
  Adım 5'te S2'nin alan perplexity'sini 6,491 ile karşılaştıracağım.
- **S1 cevapları:** 150 cevap zaten vardı; hücre hepsini atladı, dosya değişmedi.

## 25.12.2026 — Yeni corpus'la Adım 4: CPT eğitimi

`adim4_cpt.ipynb`'yi Colab T4'te bütün hücreleriyle çalıştırdım (`DENEME = False`). Model: Qwen3-1.7B-Base (S0),
LoRA r=32, alpha=32, bütün doğrusal katmanlar; eğitilen parametre 34.865.152 (adapter dosyası 139,5 MB, float32).
Veri: Adım 3'teki `cpt_train.jsonl` (8.568.754 alan token'ı + 954.097 genel Türkçe token, %10), 1.024 token'lık
9.318 blok = 9.541.632 token, 1 epoch, 583 adım. Ayarlar Rehber'in CPT tablosundaki gibi, doğrulama ve kayıt 200
adımda bir. Eğitim tek oturumda bitti, bağlantı kopmadı. Süre 155,2 dakika (2 saat 35 dakika); ilerleme çubuğu adım
385'te 1 saat 39 dakika geçtiğini ve 51 dakika kaldığını gösteriyordu. Adapter `models/cpt_adapter`'da, eğri
`eval/loss_egrisi_cpt.png`'de, özet `eval/cpt_ozet.json`'da.

| Adım | 0 (eğitimden önce) | 200 | 400 | 583 |
|---|---|---|---|---|
| Doğrulama loss'u | 1,7200 | 1,6722 | 1,6679 | 1,6673 |
| Doğrulama perplexity'si | 5,584 | 5,324 | 5,301 | 5,298 |
| Token doğruluğu | %59,9 | %60,5 | %60,6 | %60,6 |

Doğrulama loss'u %3,1, perplexity'si %5,1 düştü; düşüşün büyük kısmı ilk 200 adımda. Eğitim loss'unun 100 adımlık
ortalamaları 1,698, 1,658, 1,689, 1,670, 1,680, 1,687 (eğitim boyunca ortalama 1,680). Gradient normu 0,09–0,17
arasında, `nan` ya da ani sıçrama yok. Learning rate 20. adımda 1e-4'e çıktı, cosine ile sona doğru sıfıra indi.

Eğriyi Rehber §9'daki şekillerle karşılaştırdım: doğrulama çizgisi önce hızla düşüyor, sonra düzleşiyor (Şekil 2,
sağlıklı eğitim). Yükselmediği için ezberleme yok (Şekil 3); düştüğü ve eğitilen parametre sayısı sıfır olmadığı için
öğrenmeme yok (Şekil 4); loss birden yükselmediği ve `nan` olmadığı için learning rate sorunu da yok (Şekil 5).
Şekil 2'den iki farkı 16.12'deki eğitimdekiyle aynı:

- Doğrulama çizgisi eğitim çizgisinin üstünde değil, ortasında. Doğrulama dosyası yalnızca alan metni (corpus
  doğrulama kümesinin ilk 300 dokümanı), eğitim verisinin %10'u ise Türkçe Vikipedi. Qwen3 bu alan metnini Türkçe
  Vikipedi'den daha iyi tahmin ediyor (Adım 2'de S0'ın alan perplexity'si 6,49, genel perplexity'si 9,69); eğitim
  verisindeki Türkçe Vikipedi payı eğitim loss'unu yukarı çekiyor.
- Eğitim çizgisi zikzaklı (1,54–1,81) ve gözle bakınca düşüşü görünmüyor. Tek epoch olduğu için her nokta daha önce
  görülmemiş yaklaşık 80 bloğun (5 adım) ortalaması; hangi metinlerin o 5 adıma düştüğüne göre değişiyor. Doğrulama
  loss'undaki 0,05'lik düşüş bu dalgalanmanın içinde kalıyor; düşüş doğrulama kümesinde açıkça görünüyor.

16.12'deki eğitimde doğrulama loss'u 1,6345 → 1,6136'ydı (%1,3). Doğrulama kümeleri farklı olduğu için iki sayı
birebir karşılaştırılamaz. CPT'nin etkisini Adım 5'te S2'nin test kümesindeki alan perplexity'sini S0'ın 6,491'iyle,
genel perplexity'sini 9,690'la ve TurkishMMLU puanını 47,22'yle karşılaştırarak ölçeceğim. Genel perplexity belirgin
şekilde artarsa genel Türkçe payını %20'ye çıkarıp CPT'yi tekrarlayacağım.

## 25.12.2026 — Yeni corpus'la Adım 5: Domain Base v1.0 (S2)

`adim5_domain_base.ipynb`'yi Colab T4'te bütün hücreleriyle çalıştırdım (`DENEME = False`). Yeni CPT adapter'ını
S0 ile birleştirip `models/domain_base_v1.0`'a kaydettim (float16, 3,44 GB). S2'yi Adım 2'deki fonksiyonlarla, aynı
metinlerde ve aynı TurkishMMLU ayarlarıyla ölçtüm:

| Ölçüm | S0 | S2 | Fark |
|---|---|---|---|
| Alan perplexity (test kümesinin ilk 300 dokümanı) | 6,491 | 6,107 | −0,384 (%5,9 düşüş) |
| Genel perplexity (Türkçe Vikipedi, 300 makale) | 9,690 | 9,201 | −0,489 (%5,1 düşüş) |
| TurkishMMLU | %47,22 | %47,22 | 0 |

Rehber'in üç beklentisine göre:

- **Alan perplexity'si düştü** (%5,9). Düşüş Rehber'in örneğindeki kadar büyük değil (orada 9,8 → 6,4). S0 bu
  metinleri zaten iyi tahmin ediyor: test kümesinin ilk 300 dokümanının 234'ü İngilizce Stack Exchange başlığı,
  Qwen3'ün ön eğitimde çok gördüğü türden. Adım 4'te doğrulama loss'u da aynı yönde düşmüştü (perplexity 5,584 →
  5,298, %5,1).
- **Unutma yok.** Genel Türkçe perplexity'si artmak yerine %5,1 düştü. Eğitim verisindeki genel Türkçe payı yine
  %10, ama miktar 133.811 token'dan 954.097 token'a çıktı; bu makaleler genel testteki 300 makaleden farklı (Adım 3'te
  kontrol ettim). Genel Türkçe payını %20'ye çıkarmam gerekmedi.
- **TurkishMMLU değişmedi.** İki model de 900 sorunun 425'ini doğru cevapladı. Derslere göre değişimler −2 ile +5
  puan arasında (din kültürü 56 → 61, kimya 44 → 42, fizik 38 → 40); toplamın aynı çıkması bir rastlantı. Ölçülen
  modelin gerçekten S2 olduğunu iki yerden kontrol ettim: sonuç dosyasında model yolu `models/domain_base_v1.0`, ve
  ders puanları S0'ınkinden farklı.

16.12'deki S2 ile karşılaştırma: genel perplexity aynı 300 makalede ölçüldüğü için doğrudan karşılaştırılabilir;
eski S2'de 9,542, yeni S2'de 9,201. TurkishMMLU eski S2'de %46,89, yenisinde %47,22. Alan perplexity'sindeki düşüş
eskisinde %3,0, yenisinde %5,9; ama iki ölçüm farklı metinlerde yapıldığı için bu iki oran kesin bir karşılaştırma
değil.

Cümle tamamlama (`eval/cumle_tamamlama.json`, kanıt değil, sunum için): S0 cümleyi yine çoğunlukla bir soru kalıbına
çeviriyor ("Bu ifade doğru mu?", "Is this statement true or false? Additionally, can you explain..."). S2 bir ders
kitabı ya da forum cevabı gibi devam ediyor: Dijkstra'nın negatif kenarlarda neden kullanılamadığını açıklıyor;
doğrusal yoklamada kümelenme (clustering) sorununu ve çözüm olarak double hashing'i anlatıyor; quicksort için en kötü
durumu Θ(n²), ortalamayı Θ(n log n) olarak yazıyor ve en kötü durumun pivot en küçük ya da en büyük eleman olduğunda
oluştuğunu söylüyor. S2'nin hataları da var: iki çocuklu düğüm silmede "en sol düğümü sileriz" diyor (doğrusu düğümü
sağ alt ağacın en küçüğüyle ya da sol alt ağacın en büyüğüyle değiştirmek) ve aynı cümleyi tekrarlıyor; quicksort'ta
en kötü durumun olasılığını yanlış veriyor (1/n!). Bunlar base model çıktısı; soru cevaplamayı Adım 6'daki SFT
öğretecek.

## 25.12.2026 — Yeni corpus'la Adım 6: SFT eğitimi

`adim6_sft.ipynb`'yi Colab T4'te bütün hücreleriyle çalıştırdım (`DENEME = False`). Başlangıç modeli yeni Domain Base
v1.0 (S2). Veri ve ayarlar 16.12'deki SFT ile aynı (Instruction Dataset v1.0, Rehber'in SFT tablosu, özel işaret
satırları 1e-3 ile eğitiliyor); değişen yalnızca başlangıç modeli. Not defteri çıktısında: "Öğrenme hızları: LoRA
0.0001 | özel işaretler 0.001 | parametre: 8192", eğitilen parametre 17.440.768 (%1,00), hepsi float32. 1.024 token'ı
aşan 72 eğitim (2.579 → 2.507) ve 10 doğrulama örneği (324 → 314) yine çıkarıldı; görev türleri 16.12'dekiyle aynı
(eğitimde 31 algoritma izleme, 24 çoktan seçmeli soru üretimi, 9 kod okuma, 5 hata bulma, 2 karşılaştırma, 1 konu
özeti). Chat template kontrolünde loss'a yalnızca boş düşünme etiketi ve cevap giriyor. Süre 75,6 dakika, 314 adım,
tek oturum.

| Adım | 50 | 100 | 150 | 200 | 250 | 300 | 314 |
|---|---|---|---|---|---|---|---|
| Doğrulama loss'u | 1,2883 | 1,2313 | 1,2024 | 1,1937 | 1,1879 | 1,1854 | 1,1853 |

Eğitim loss'u 1,767'den (ilk 10 adım) 1,040'a indi; gradient normu 0,55–1,30, `nan` ya da sıçrama yok. Eğri yine
Rehber §9'daki Şekil 2'ye benziyor: iki çizgi de önce hızla sonra yavaş düşüyor, doğrulama çizgisi eğitimin biraz
üstünde ve sonda düzleşiyor. İkinci epoch başlarken (yaklaşık 157. adım) eğitim loss'u bir basamak iniyor
(100–157. adımlarda ortalama 1,199, 157–200. adımlarda 1,077): model aynı örnekleri ikinci kez görüyor. Doğrulama
loss'u ikinci epoch'ta da düştü, yükselmedi; Şekil 3'teki ezberleme yok. En iyi checkpoint son checkpoint
(`checkpoint-314`, doğrulama loss'u 1,1853) ve adapter `models/sft_adapter`'a bu hâliyle kaydedildi.

16.12'deki SFT'de doğrulama loss'u 1,2879 → 1,1863'tü; aynı doğrulama örneklerinde yeni S2'den başlayan SFT 1,1853'te
bitti. Fark çok küçük: CPT'nin modele kattığı alan bilgisi SFT verisindeki cevapların tahmin edilmesini belirgin
şekilde kolaylaştırmadı. Asıl karşılaştırmayı Adım 7'de S3'ün cevaplarıyla yapacağım.

## 26.12.2026 — Yeni corpus'la Adım 7: Domain Assistant v1.0 (S3)

`adim7_domain_assistant.ipynb`'yi Colab T4'te bütün hücreleriyle çalıştırdım (`DENEME = False`). Yeni Domain Base
v1.0 ile yeni `sft_adapter`'ı birleştirip `models/domain_assistant_v1.0`'a kaydettim, sonra 150 soruyu 16.12'deki
ayarlarla (aynı sistem mesajı, düşünme modu kapalı, `do_sample=False`, en fazla 512 token, `<|im_end|>`'de durma)
S3'e sordum (21,1 dakika). Cevaplar `eval/cevaplar_S3.jsonl`'da; 150 cevabın id'leri ve sırası eval setiyle aynı.
Bütün sorulardan önceki duman testinde ilk üç soru 162, 185 ve 164 token'da `<|im_end|>` ile bitti; cevaplar Türkçe
ve soruyla ilgili, model kullanıcı yerine konuşmuyor ve yeni soru yazmıyor. İkinci cevap (insidans matrisi) aynı
ifadeyi tekrar ediyor; bu, durdurma değil içerik sorunu olduğu için devam ettim.

| | S1 (Qwen3-1.7B) | Eski S3 (16.12) | Yeni S3 |
|---|---|---|---|
| `<|im_end|>` ile biten cevap | 13 / 150 | 143 / 150 | 143 / 150 |
| Elle yazılan 50 soruda biten | | 48 / 50 | 50 / 50 |
| 512 token sınırına ulaşan | 137 | 7 | 7 |
| Cevap uzunluğu (token, medyan / ortalama) | 512 / 502 | 142 / 168 | 142 / 172 |
| Aynı 8 kelimelik dizi en az 3 kez geçen cevap | 32 | 15 | 9 |
| TurkishMMLU | %44,67 | %45,78 | %45,44 |

Hiçbir cevap boş değil, hiçbirinde düşünme etiketi yok, hepsi Türkçe. Eski S3 ile yeni S3'ün 150 cevabından
yalnızca 2'si birebir aynı; model gerçekten değişti.

Sınıra ulaşan 7 cevabın beşi tekrar döngüsü: EV011 ("rastgele" kelimesini tekrarlıyor), EV031 (izlemede aynı
adımları), EV037 (sıfırları), EV087 (Kanuni Sultan Süleyman sorusunda uydurma bir listeyi) ve EV100 (bir ifadeyi).
EV026 (algoritma izleme) ve EV086 (PyTorch, bilgi yetersizliği) uzun bir adım listesini bitiremeden sınıra ulaşıyor.
Eski S3'te sınıra ulaşan EV110 ve EV132 artık kendiliğinden bitiyor, EV037 ve EV100 yeni. Tekrar eden cevap sayısı
15'ten 9'a indi (5'i kendiliğinden biten, çoğu çoktan seçmeli soru üretiminde şık kalıplarını tekrarlayan cevaplar).
Bu cevapları hata analizinde "tekrar eden veya yarım kalan cevap" olarak sayacağım.

TurkishMMLU: S2'den (%47,22) S3'e 1,78 puan düştü; eski eğitimde düşüş 1,11 puandı (%46,89 → %45,78). Rehber'in sorun
eşiği 10 puan. Derslere göre değişimler (her derste 100 soru) −6 ile +11 puan arasında: matematik 30 → 41 en
büyük artış, kimya ve din kültürü −6 en büyük düşüş. S3 yine S1'in (%44,67) üstünde. Cevapların doğruluğunu
Adım 8'de kör puanlamayla ölçeceğim.

## 26.12.2026 — Yeni sonuçlar depoya, Adım 8 için yeni kör puanlama tablosu

İlk eğitimin (Domain Corpus v1.0) sonuç dosyalarını depoda `eval/onceki_egitim/`'e taşıdım: S3'ün cevapları, kör
puanlama tablosu ve anahtarı, doldurduğum puanlama, sonuç tabloları, hata analizi, loss eğrileri, eğitim özetleri,
cümle tamamlama ve S2/S3'ün TurkishMMLU sonuçları. Silmedim; ilk eğitimin kaydı olarak duruyorlar. Yeni eğitimin
Drive'daki sonuçlarını `eval/`'e koydum (cevaplar_S3, sonuclar.json, turkishmmlu_S2/S3, cpt_ozet, sft_ozet, loss
eğrileri, cumle_tamamlama); dosya boyutları Drive'dakilerle aynı. Değişmeyen dosyalar (değerlendirme seti,
cevaplar_S1, turkishmmlu_S0/S1) yerinde kaldı. README'de ve EVAL_CARD'da ilk eğitimin sonuçlarına giden
bağlantıları yeni yere yönlendirdim; iki belgeyi yeni sonuçlarla Adım 9'dan sonra güncelleyeceğim.

Yeni kör puanlama tablosunu `final/adim8_puanlama.py` ile S1'in ve yeni S3'ün 300 cevabından ürettim
(`eval/puanlama.csv`, anahtar `eval/anahtar.csv`). İlk denemede tablo eskisiyle satır satır aynı sırada çıktı:
seed aynı (42) ve soru listesi aynı olduğu için karıştırma da aynı oluyordu. Eski anahtarı bilen biri kodlardan
sistemi çıkarabilirdi; tablo kör olmazdı. Betiğe `--seed` seçeneği ekledim ve yeni tabloyu `--seed 2027` ile
ürettim: 300 satırın hiçbiri eski koduyla ya da eski konumuyla eşleşmiyor. Bilgi yetersizliği sorularının 30
satırı yine `dogru_ret_doldur` sütununda işaretli. Testler (134) ve teslim kontrolü geçti.

## 26.12.2026 — Yeni corpus'la Adım 8 ve 9: kör puanlama, sonuçlar, hata analizi

**Puanlama.** `eval/puanlama.csv`'nin 300 satırını (seed 2027) EVAL_CARD'daki ölçüt ve kurallarla, açılır listeli
bir tablo kopyasında (dogruluk ve kapsam 1–5, uydurma ve dogru_ret evet/hayır) puanladım.
Puanlarken bir dil modelinden satır başına öneri aldım; her satırın puanını cevabı okuyarak ben verdim. Önerinin
gerekçesi ve cevaptan alıntısı not sütununda "Öneri:" diye duruyor. Dolu tablo `eval/puanlama_dolu.csv`.

Anahtarı açmadan önce tabloyu kontrol ettim:
- 300 satırın hepsi dolu, değerler geçerli (1–5, evet/hayır).
- Soru, referans ve cevap metinleri boş tablodakiyle aynı.
- Doğru ret yalnızca işaretli 30 satırda dolu.
- Tekrara giren iki cevapta (C0131, C0195) kapsam kuralını uygulamamıştım; kapsamlarını 3'ten 2'ye indirdim.

Anahtarı açtıktan sonra kesilen S1 cevaplarından dördünde (C0138, C0239, C0278, C0297) kapsamın 2'nin üstünde
kaldığını gördüm. İlk puanlamadaki gibi puan değiştirmedim; kuralı uygulasaydım S1'in kapsam ortalaması 2,10 yerine
2,06 olurdu.

**Sonuçlar** (`python -m final.adim9_sonuclar`, `eval/sonuc_tablosu.md`):

| | S1 | S3 | İlk eğitimde S1 / S3 |
|---|---|---|---|
| Doğruluk (135 soru) | 2,64 | 2,62 | 2,68 / 2,67 |
| Kapsam | 2,10 | 3,05 | 1,96 / 3,32 |
| Uydurma | %67 | %65 | %44 / %54 |
| Doğru ret (15 soru) | %0 | %47 | %0 / %53 |

- **Doğruluk:** bootstrap'te S3 − S1 = −0,022, %95 aralığı [−0,244, +0,207]; aralık sıfırı içerdiği için anlamlı
  bir fark yok.
- **Doğru ret:** +0,467, aralık [+0,200, +0,733]; S3 daha iyi.
- **Görev türleri:** S3 karmaşıklık analizi (+0,33), çoktan seçmeli soru üretimi (+0,27) ve bilgi yetersizliğinde
  (+1,47) önde; kod okuma (−0,40), algoritma izleme (−0,27) ve konu özetinde (−0,27) geride. İlk eğitimdeki büyük
  açık, hata bulmada −1,00, −0,07'ye indi.
- **Soru kaynağı:** instruction_test 2,65 – 2,60, elle yazılan 2,64 – 2,66; kaynaklar arasında fark yok.

**İki puanlamanın tutarlılığı.** S1'in 150 cevabı iki puanlamada birebir aynı; bu cevaplardaki farklar yalnızca benim
puanlamamdan geliyor.
- Doğruluk: 84 cevap aynı puanı aldı, 139'u en fazla 1 puan farklı.
- Kapsam: 104 aynı, 147'si en fazla 1 puan farklı.
- Uydurma: 39 cevap "hayır"dan "evet"e döndü, tersi 1 cevapta oldu. İkinci puanlamada uydurmayı daha sıkı
  uyguladım; satır başına aldığım önerilerin de bunda payı olabilir.

Bu yüzden uydurma oranlarını iki eğitim arasında doğrudan karşılaştırmıyorum, yalnızca aynı puanlamadaki S1 ile
karşılaştırıyorum: ilk eğitimde S3 S1'den 10 puan yüksekti, şimdi 2 puan düşük.

**Hata analizi** (`eval/hata_analizi.md`, `eval/hata_analizi.csv`). S3'ün doğruluğu 1–2 olan 75 cevabın hepsini ilk
eğitimdeki hata türlerine yerleştirdim:

| Hata türü | Sayı |
|---|---|
| Yanlış bilgi | 21 |
| Koddaki hatayı bulamama | 12 |
| Algoritma izleme hatası | 10 |
| Bozuk çoktan seçmeli soru | 7 |
| Tekrar eden veya yarım kalan cevap | 6 |
| Bilgi sınırını tanımama | 6 |
| Nadir konuda uydurma | 5 |
| Eksik cevap | 4 |
| Yanlış öncülü onaylama | 3 |
| Gereksiz ret | 1 |

Yeni tür "gereksiz ret": EV107'de BFS/DFS için soru hazırlamayı reddetti. Bu 75 satırın notlarındaki alıntıların
hepsi cevaplarda geçiyor (10'u yalnızca kod biçimi farkıyla).

**Yorum.** Corpus'u sekiz kat büyütmek alan perplexity'sini düşürdü (%3,0 yerine %5,9) ama doğruluğu değiştirmedi:
S3 ile S1 arasındaki fark iki eğitimde de sıfıra çok yakın. SFT'nin kazandırdıkları aynı kaldı:
- cevabı bitirme (143/150);
- alan dışı ya da kaynakta olmayan soruyu reddetme (%47).

Muhtemel nedenler:
- Alan metninin %86'sı İngilizce, Türkçe payı %0,8.
- Model 1,7B parametreli.
- CPT LoRA ile ve tek epoch yapıldı.

**Belgeler.** README'nin final bölümünü, EVAL_CARD'ın puanlama ve sınırlılıklar bölümlerini ve iki Model Card'ı
(`kartlar/`) yeni sonuçlarla güncelledim. İlk eğitimin rakamları README'de ve kartlarda yalnızca karşılaştırma
için duruyor, dosyaları `eval/onceki_egitim/`'de.

## 27.12.2026 — Hugging Face'e yeniden yükleme ve v2.0 veri paketi

**Hugging Face.** Güncel iki Model Card'ı Drive'daki `bitirme/kartlar/`'a koydum ve `hf_yukleme.ipynb`'yi Colab'da
çalıştırdım. Önce `YUKLE = False` ile neyin nereye gideceğine baktım, sonra yükledim.

Colab'da `HF_TOKEN` gizli anahtarıyla iki depoyu kontrol ettim:
- İkisi de gizli.
- En üstteki commit "v1.0: Domain Corpus v2.0 ile eğitilmiş model" (27.12.2026).
- `model.safetensors` iki depoda da 3.441.185.296 bayt, Drive'dakiyle aynı.
- Model Card'lar depodaki kartlarla aynı.
- Danışmanım organizasyonda üye olarak duruyor.

İlk eğitimin modelleri depoların commit geçmişinde kalıyor.

**Veri paketi.** Modelleri Corpus v2.0 ile eğittiğim halde README'deki yeniden üretme adımları vizedeki v1.0 veri
paketini gösteriyordu; bu haliyle başka biri aynı veriye ulaşamazdı. `dist/DSA-DataSet-v2.0-data.zip`'i hazırladım
(36 MB, 20 dosya, `SHA256SUMS.txt` ve `OKUBENI.txt` ile):
- `data/final/`: Corpus v2.0 ile Instruction Dataset v1.0.
- `data/instruction/`: üretimin ara dosyaları.
- `drive/bitirme/`: Colab'da kullandığım `cpt_train.jsonl`, `cpt_validation.jsonl` ve `genel_test.jsonl`.

Paketi boş bir klasöre açarak kontrol ettim:
- Checksum'ların hepsi tutuyor.
- Dosyalar depodaki ve Drive'daki kopyalarla aynı.
- Instruction dosyaları v1.0 paketindekilerle bayt bayt aynı.
- Doküman ve token sayıları DATASET_CARD'la aynı.
- Ayrımlar arasında ortak doküman ya da metin yok.
- `cpt_train` train'in bütün metinlerini ve 471 Vikipedi makalesini içeriyor; test, validation ya da genel test metni
  içermiyor.
- `cpt_validation` validation kümesinin ilk 300 dokümanı.
- `final.hazirlik`'in instruction dönüşümü Drive'daki dosyaları birebir veriyor.

**Belgeler.**
- README'nin yeniden üretme adımları ve "Büyük dosyalar" tablosu v2.0 paketini gösteriyor.
- Puanlama komutuna `--seed 2027` eklendi.
- README'deki kaynak tablosuna v2.0'da eklenen kaynaklar eklendi.
- DATASET_CARD'a dosyaların nerede olduğu yazıldı.

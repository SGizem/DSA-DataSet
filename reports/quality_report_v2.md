# Kalite kontrol raporu: corpus v2.0 yeni kaynakları

`python -m scripts.13_qc_report --expansion` üretir. Tarih: 25.12.2026. Örneklemi `scripts/12_sample_for_manual_qc.py --expansion` seed 42 ile çekti: yalnızca corpus v2.0'da eklenen kaynakların dokümanları, kaynağa göre orantılı tabakalı, kaynak başına en az 5. Vize kaynaklarının dokümanları v1.0'da iki turda incelendi (`reports/quality_report.md`); metinleri değişmedi. Her kontrol 1 (başarılı) ya da 0 (başarısız).

Kontrol tanımları: readable (metin okunabiliyor), in_domain (veri yapıları ve algoritmalar alanında, `DATASET_CARD.md` "Kapsam" kurallarına göre), extraction_ok (metin eksiksiz ve doğru sırada çıkarılmış), header_footer_clean (başlık/altbilgi, menü, gezinme kalıntısı yok), no_broken_chars (bozuk karakter yok), metadata_ok (başlık, kaynak, dil, yıl, alt konu doğru).

## İki kontrol turu

1. turda 150 doküman kontrol edildi. Bulunan hatalar pipeline'da düzeltildi (`experiments.md`, 25.12.2026); kapsam dışı içerik için eklenen kurallar corpus'un tamamına uygulandı. Bu kurallarla örneklemden 12 doküman elendi: 11 tanesi 1. turda kapsam dışı işaretlenmişti, 1 tanesi (DOC_004007) 1. turda kapsam içiydi (kuralın yanlış pozitifi). Kalan 138 doküman 2. turda güncel metinleriyle yeniden kontrol edildi.

| Kontrol | 1. tur (hepsi) | 1. tur (2. turdakiler) | 2. tur |
| --- | --- | --- | --- |
| readable | 150/150 (%100,0) | 138/138 (%100,0) | 138/138 (%100,0) |
| in_domain | 136/150 (%90,7) | 135/138 (%97,8) | 135/138 (%97,8) |
| extraction_ok | 147/150 (%98,0) | 135/138 (%97,8) | 138/138 (%100,0) |
| header_footer_clean | 149/150 (%99,3) | 137/138 (%99,3) | 138/138 (%100,0) |
| no_broken_chars | 150/150 (%100,0) | 138/138 (%100,0) | 138/138 (%100,0) |
| metadata_ok | 135/150 (%90,0) | 127/138 (%92,0) | 132/138 (%95,7) |
| **hepsi başarılı** | 122/150 (%81,3) | 121/138 (%87,7) | 130/138 (%94,2) |

### 1. turun bulguları

| Doküman | Kaynak | Başarısız kontroller | Not |
| --- | --- | --- | --- |
| DOC_001311 | cs_stackexchange | in_domain | karmaşıklık sınıfları (BPP, polinom hiyerarşisi); kapsam dışı (vizede karmaşıklık sınıfları alınmadı) |
| DOC_001858 | cs_stackexchange | metadata_ok | alt konu yanlış (siralama_ve_arama; algoritma verimliliği üzerine genel soru, genel olmalı) |
| DOC_001875 | cs_stackexchange | in_domain, metadata_ok | proof-of-work, tek yönlü fonksiyonlar (kriptografi); kapsam dışı; alt konu da yanlış (siralama_ve_arama) |
| DOC_001930 | cs_stackexchange | in_domain, metadata_ok | ısı haritası için interpolasyon ve bulanıklaştırma (görüntü/sinyal işleme); kapsam dışı; alt konu yanlış (yigin_ve_kuyruk) |
| DOC_001949 | cs_stackexchange | metadata_ok | alt konu yanlış (diziler_ve_listeler; böl ve yönet, algoritma_paradigmalari olmalı) |
| DOC_002495 | cs_stackexchange | metadata_ok | alt konu yanlış (yigin_ve_kuyruk; asimptotik gösterim, karmasiklik_analizi olmalı) |
| DOC_003791 | cs_stackexchange | in_domain | donanımda bölme ve kayan nokta maliyeti, Bresenham (bilgisayar mimarisi ve grafik); kapsam dışı |
| DOC_003981 | cs_stackexchange | in_domain | en uzun çevrimin NP-zorluğu, FP||FNP ve SAT indirgemeleri; kapsam dışı (vizede NP-zorluk alınmadı) |
| DOC_004037 | cs_stackexchange | metadata_ok | alt konu yanlış (karmasiklik_analizi; dinamik programlama problemi, ozyineleme_ve_dp olmalı) |
| DOC_004350 | cs_stackexchange | in_domain | benzetimli tavlama (metasezgisel); kapsam dışı (kod kaynaklarında da metasezgiseller alınmadı) |
| DOC_005206 | cs_stackexchange | metadata_ok | alt konu yanlış (agaclar; alt küme arama problemi, genel olmalı) |
| DOC_007631 | cs_stackexchange | metadata_ok | alt konu yanlış (agaclar; kısıt sağlama problemlerinde geri izleme sezgiselleri, algoritma_paradigmalari olmalı) |
| DOC_008873 | cs_stackexchange | in_domain, metadata_ok | çember etrafına çember yerleştirme (trigonometri, geometri); kapsam dışı; alt konu yanlış (graflar) |
| DOC_009889 | cs_stackexchange | metadata_ok | alt konu yanlış (agaclar; yönlü çizgede erişilebilirlik, graflar olmalı) |
| DOC_009962 | cs_stackexchange | in_domain | P ile NP-tam problem çiftleri (NP-tamlık); kapsam dışı (vizede NP-zorluk alınmadı) |
| DOC_010535 | cs_stackexchange | metadata_ok | alt konu yanlış (agaclar; açgözlü iş sıralama, algoritma_paradigmalari olmalı) |
| DOC_012872 | cs_stackexchange | in_domain | bağlantılı sırt çantası probleminin NP-zorluk indirgemesi; kapsam dışı (vizede NP-zorluk alınmadı) |
| DOC_013178 | opendsa_cs3 | extraction_ok | blok formül çıkarımda kayboldu (T(n) = T(n-1) + 1 yinelemesi); 1. turda gözden kaçtı, DOC_013234 düzeltmesinden sonra fark edildi |
| DOC_013234 | opendsa_cs3 | extraction_ok | blok formül çıkarımda kayboldu ("A useful identity to know is:" sonrası 2^{log n} = n); 02'de Sphinx div.math düzeltildi |
| DOC_013247 | opendsa_cs3 | extraction_ok | blok formül çıkarımda kayboldu (Quicksort ortalama durum yinelemesi); 1. turda gözden kaçtı, DOC_013234 düzeltmesinden sonra fark edildi |
| DOC_013655 | thealgorithms_go | metadata_ok | alt konu yanlış (karmasiklik_analizi; Kadane algoritması, ozyineleme_ve_dp olmalı) |
| DOC_014791 | thealgorithms_rust | in_domain | yalnızca Rust modül listesi (mod/pub use satırları), algoritma içeriği yok; 9 mod.rs ve 2 doc.go filtre kuralıyla elendi |
| DOC_014810 | vikipedi_tr_ek | in_domain, metadata_ok | ilk bölüm sezgisel arama (A*, en iyi öncelikli), büyük kısmı metasezgisel optimizasyon algoritmaları listesi; kapsam dışı; alt konu da yanlış (graflar) |
| DOC_014828 | wikibooks_en | header_footer_clean | ilk satırda kitabın bölüm gezinme listesi ("Top, Chapters: 1, 2, ..., A"); 02'de silindi |
| DOC_014892 | wikipedia_en_ek | in_domain | eşzamanlı erişimli hash tablosu (eşzamanlılık, iş parçacıkları); kapsam dışı |
| DOC_014945 | wikipedia_en_ek | in_domain | çok boyutlu veritabanı indeksi (R-tree ailesi); kapsam dışı (veritabanı iç yapısı) |
| DOC_014958 | wikipedia_en_ek | in_domain, metadata_ok | makine komutu sayısıyla performans ölçümü (bilgisayar mimarisi); kapsam dışı; alt konu da yanlış (siralama_ve_arama) |
| DOC_014976 | wikipedia_en_ek | metadata_ok | alt konu yanlış (yigin_ve_kuyruk; artımlı sezgisel en kısa yol araması, graflar olmalı) |

### 1. turdan sonra elenen dokümanlar

| Doküman | Kaynak | Başlık | Eleme gerekçesi |
| --- | --- | --- | --- |
| DOC_001311 | cs_stackexchange | Assuming $\mbox{BPP}\subseteq \Pi_2$ -What conclusions can we make? | karmaşıklık sınıfı sorusu (complexity-theory etiketi; soruda: BPP) |
| DOC_001875 | cs_stackexchange | Using a proof-of-work system to discourage piracy or encourage donations | kapsam dışı etiket: one-way-functions, proof-of-work |
| DOC_001930 | cs_stackexchange | Which algorithms are usable for heatmaps and what are their pros and cons | kapsam dışı etiket: image-processing, signal-processing |
| DOC_003791 | cs_stackexchange | Why are division/floating points inefficient in comparison to integer addition/multiplication/subtraction? | kapsam dışı etiket: graphics |
| DOC_003981 | cs_stackexchange | Longest cycle in a digraph | karmaşıklık sınıfı sorusu (complexity-theory etiketi; soruda: NP) |
| DOC_004007 | cs_stackexchange | Why not to take the unary representation of numbers in numeric algorithms? | karmaşıklık sınıfı sorusu (complexity-theory etiketi; soruda: P=NP) |
| DOC_009962 | cs_stackexchange | Problems for which a small change in the statement causes a big change in time complexity | karmaşıklık sınıfı sorusu (complexity-theory etiketi; soruda: NP-complete) |
| DOC_014791 | thealgorithms_rust | mod.rs | içerik yok: Rust modul listesi (mod ve pub use satirlari) |
| DOC_014810 | vikipedi_tr_ek | Sezgisel algoritma | kapsam dışı listesi (filter.out_of_scope_urls): cogunlugu metasezgisel optimizasyon algoritmalari listesi |
| DOC_014892 | wikipedia_en_ek | Concurrent hash table | kapsam dışı listesi (filter.out_of_scope_urls): eszamanli ve paralel veri yapisi |
| DOC_014945 | wikipedia_en_ek | Hilbert R-tree | kapsam dışı listesi (filter.out_of_scope_urls): veritabani ve uzamsal indeks yapisi |
| DOC_014958 | wikipedia_en_ek | Instruction path length | kapsam dışı listesi (filter.out_of_scope_urls): bilgisayar donanimi ve performans olcumu |

## 2. tur

### Kontrol bazında başarı

| Kontrol | Başarılı | Oran |
| --- | --- | --- |
| readable | 138/138 | %100,0 |
| in_domain | 135/138 | %97,8 |
| extraction_ok | 138/138 | %100,0 |
| header_footer_clean | 138/138 | %100,0 |
| no_broken_chars | 138/138 | %100,0 |
| metadata_ok | 132/138 | %95,7 |
| **hepsi başarılı** | 130/138 | %94,2 |

### Kaynak bazında

| Kaynak | İncelenen | Hepsi başarılı | Başarısız kontroller |
| --- | --- | --- | --- |
| cp_algorithms | 6 | 6 (%100,0) | — |
| cs_stackexchange | 80 | 74 (%92,5) | in_domain 3, metadata_ok 4 |
| opendsa_cs3 | 6 | 6 (%100,0) | — |
| thealgorithms_cpp | 6 | 6 (%100,0) | — |
| thealgorithms_go | 7 | 6 (%85,7) | metadata_ok 1 |
| thealgorithms_java | 8 | 8 (%100,0) | — |
| thealgorithms_python_ek | 7 | 7 (%100,0) | — |
| thealgorithms_rust | 5 | 5 (%100,0) | — |
| vikipedi_tr_ek | 4 | 4 (%100,0) | — |
| wikibooks_en | 5 | 5 (%100,0) | — |
| wikipedia_en_ek | 4 | 3 (%75,0) | metadata_ok 1 |

### Hatalı dokümanlar

| Doküman | Kaynak | Başarısız kontroller | Not |
| --- | --- | --- | --- |
| DOC_001949 | cs_stackexchange | metadata_ok | alt konu hâlâ yanlış (diziler_ve_listeler): sorunun yalnızca algorithms etiketi var, başlık/gövde yöntemine düşüyor |
| DOC_004350 | cs_stackexchange | in_domain | benzetimli tavlama sorusu (metasezgisel) hâlâ corpus'ta: etiketleri (optimization, routing) kuralların dışında kalıyor |
| DOC_005206 | cs_stackexchange | metadata_ok | alt konu hâlâ yanlış (agaclar): yalnızca algorithms etiketi var |
| DOC_008873 | cs_stackexchange | in_domain, metadata_ok | geometri sorusu hâlâ corpus'ta (etiketleri algorithms, graphs); alt konu da yanlış (graflar) |
| DOC_010275 | cs_stackexchange | metadata_ok | alt konu yeni kuralla kötüleşti: heap-sort etiketinden siralama_ve_arama oldu; soru yığının yüksekliği, agaclar olmalı (1. turda doğruydu) |
| DOC_012872 | cs_stackexchange | in_domain | NP-zorluk indirgemesi hâlâ corpus'ta: complexity-theory etiketi yok, kural yakalamıyor |
| DOC_013655 | thealgorithms_go | metadata_ok | alt konu hâlâ yanlış (karmasiklik_analizi; Kadane algoritması): klasör adı 'dynamic' terim listesindeki 'dynamic programming' ile eşleşmiyor, gövdede 'complexity' geçiyor |
| DOC_014976 | wikipedia_en_ek | metadata_ok | alt konu hâlâ yanlış (yigin_ve_kuyruk; Vikipedi maddesi, başlık/gövde yöntemi) |

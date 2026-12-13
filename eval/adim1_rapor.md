# Adım 1 — Değerlendirme seti: seçim raporu

`python -m final.adim1_degerlendirme aday` üretir. Seed 42.

## instruction_test'ten seçilenler

| Görev türü | Testte | Seçilen | Seçilenlerden elle onaylı | Elle yazılacak |
| --- | --- | --- | --- | --- |
| kavram_aciklama | 70 | 11 | 4 | 4 |
| coktan_secmeli_soru_uretimi | 47 | 11 | 1 | 4 |
| algoritma_izleme | 37 | 10 | 1 | 5 |
| karsilastirma | 33 | 11 | 0 | 4 |
| kod_okuma | 30 | 11 | 1 | 4 |
| karmasiklik_analizi | 32 | 11 | 1 | 4 |
| hata_bulma | 21 | 10 | 0 | 5 |
| yanlis_cevap_aciklama | 9 | 6 | 1 | 9 |
| bilgi_yetersizligi | 14 | 9 | 1 | 6 |
| konu_ozeti_anlatim | 16 | 10 | 0 | 5 |

Toplam: 100 seçilen + 50 elle yazılacak = 150 soru.

## Sızıntı kontrolünde takılan instruction_test soruları

instruction_test'in 309 sorusu instruction_train'in 2579 sorusuyla karşılaştırıldı (birebir aynı soru; art arda 8 kelime). Takılanlar seçilmedi; seçim sırası onlara gelmediyse de aşağıda listelenir.

| Test örneği | Görev türü | Eğitimdeki eşi | Tür | Ortak kelimeler |
| --- | --- | --- | --- | --- |
| INS_00191 | coktan_secmeli_soru_uretimi | INS_01007 | 8_kelime | durumu hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00191 | coktan_secmeli_soru_uretimi | INS_01080 | 8_kelime | durumu hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00191 | coktan_secmeli_soru_uretimi | INS_01905 | 8_kelime | durumu hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00384 | coktan_secmeli_soru_uretimi | INS_00362 | 8_kelime | operasyonu hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00384 | coktan_secmeli_soru_uretimi | INS_00363 | 8_kelime | operasyonu hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00384 | coktan_secmeli_soru_uretimi | INS_00453 | 8_kelime | operasyonu hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00597 | coktan_secmeli_soru_uretimi | INS_00059 | 8_kelime | yaklaşımı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00597 | coktan_secmeli_soru_uretimi | INS_00546 | 8_kelime | yaklaşımı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00597 | coktan_secmeli_soru_uretimi | INS_02548 | 8_kelime | yaklaşımı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00598 | karsilastirma | INS_00626 | 8_kelime | 43 27 45 24 35 47 22 48 |
| INS_00599 | kavram_aciklama | INS_00626 | 8_kelime | 43 27 45 24 35 47 22 48 |
| INS_00600 | coktan_secmeli_soru_uretimi | INS_01312 | 8_kelime | algoritması hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00600 | coktan_secmeli_soru_uretimi | INS_01638 | 8_kelime | algoritması hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00600 | coktan_secmeli_soru_uretimi | INS_01776 | 8_kelime | algoritması hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00603 | coktan_secmeli_soru_uretimi | INS_01120 | 8_kelime | koşulları hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_00697 | hata_bulma | INS_00703 | 8_kelime | __init__ self none self head node none none |
| INS_00698 | kod_okuma | INS_00703 | 8_kelime | __init__ self none self head node none none |
| INS_00707 | algoritma_izleme | INS_00703 | 8_kelime | class node data int next_node node none none |
| INS_00856 | algoritma_izleme | INS_00877 | 8_kelime | fonksiyonunu 0 5 7 10 15 dizisi ve |
| INS_00857 | algoritma_izleme | INS_00877 | 8_kelime | fonksiyonunu 0 5 7 10 15 dizisi ve |
| INS_00858 | hata_bulma | INS_00876 | 8_kelime | ascending sorted collection with comparable items param item |
| INS_00862 | algoritma_izleme | INS_00876 | 8_kelime | 0 5 7 10 15 dizisinde 7 değerini |
| INS_00863 | algoritma_izleme | INS_00876 | 8_kelime | ascending sorted collection with comparable items param item |
| INS_00863 | algoritma_izleme | INS_00878 | 8_kelime | if list sorted_collection sorted sorted_collection raise valueerror sorted_collection |
| INS_00864 | algoritma_izleme | INS_00876 | 8_kelime | 0 0 4 0 binary_search_by_recursion 0 5 7 |
| INS_00864 | algoritma_izleme | INS_00878 | 8_kelime | def exponential_search sorted_collection list int item int int |
| INS_00896 | kod_okuma | INS_00791 | 8_kelime | 1 1 2 3 4 5 6 7 |
| INS_00896 | kod_okuma | INS_00181 | 8_kelime | 1 2 3 4 5 6 7 8 |
| INS_00896 | kod_okuma | INS_00182 | 8_kelime | 1 2 3 4 5 6 7 8 |
| INS_00951 | coktan_secmeli_soru_uretimi | INS_01072 | 8_kelime | an algorithm for the organization of information 2 |
| INS_00990 | algoritma_izleme | INS_01865 | 8_kelime | 2 4 1 dizisi üzerinde adım adım çalıştırır |
| INS_00990 | algoritma_izleme | INS_00903 | 8_kelime | 5 2 4 1 dizisi üzerinde adım adım |
| INS_00990 | algoritma_izleme | INS_00917 | 8_kelime | 5 2 4 1 dizisi üzerinde adım adım |
| INS_00991 | kod_okuma | INS_01865 | 8_kelime | a j 1 a j j j 1 |
| INS_00991 | kod_okuma | INS_01866 | 8_kelime | a j 1 a j j j 1 |
| INS_00991 | kod_okuma | INS_01867 | 8_kelime | a j 1 a j j j 1 |
| INS_01015 | algoritma_izleme | INS_01759 | 8_kelime | a b ve c düğümlerinden oluşan ve aralarında |
| INS_01423 | coktan_secmeli_soru_uretimi | INS_00013 | 8_kelime | problemleri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_01423 | coktan_secmeli_soru_uretimi | INS_00176 | 8_kelime | problemleri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_01423 | coktan_secmeli_soru_uretimi | INS_01891 | 8_kelime | problemleri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_01429 | yanlis_cevap_aciklama | INS_02662 | 8_kelime | ben o n 2 dedim ama yanlış kabul |
| INS_01711 | kod_okuma | INS_00795 | 8_kelime | dist i j dist i k dist k |
| INS_01711 | kod_okuma | INS_00796 | 8_kelime | dist i j dist i k dist k |
| INS_01715 | kod_okuma | INS_00795 | 8_kelime | dist i j dist i k dist k |
| INS_01715 | kod_okuma | INS_00796 | 8_kelime | dist i j dist i k dist k |
| INS_01719 | coktan_secmeli_soru_uretimi | INS_00005 | 8_kelime | karmaşıklığı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_01719 | coktan_secmeli_soru_uretimi | INS_00250 | 8_kelime | karmaşıklığı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_01719 | coktan_secmeli_soru_uretimi | INS_00366 | 8_kelime | karmaşıklığı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_01859 | coktan_secmeli_soru_uretimi | INS_00473 | 8_kelime | ve özellikleri hakkında bir çoktan seçmeli soru hazırlar |
| INS_01859 | coktan_secmeli_soru_uretimi | INS_01052 | 8_kelime | ve özellikleri hakkında bir çoktan seçmeli soru hazırlar |
| INS_01859 | coktan_secmeli_soru_uretimi | INS_01109 | 8_kelime | ve özellikleri hakkında bir çoktan seçmeli soru hazırlar |
| INS_01881 | yanlis_cevap_aciklama | INS_02662 | 8_kelime | ben o n 2 dedim ama yanlış kabul |
| INS_01890 | algoritma_izleme | INS_02298 | 8_kelime | 1 2 dizisi üzerinde adım adım uygular mısın |
| INS_01890 | algoritma_izleme | INS_00916 | 8_kelime | algoritmasını 3 1 2 dizisi üzerinde adım adım |
| INS_01890 | algoritma_izleme | INS_01022 | 8_kelime | algoritmasını 3 1 2 dizisi üzerinde adım adım |
| INS_01957 | coktan_secmeli_soru_uretimi | INS_00413 | 8_kelime | sınırları hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_01957 | coktan_secmeli_soru_uretimi | INS_02622 | 8_kelime | sınırları hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_01957 | coktan_secmeli_soru_uretimi | INS_02958 | 8_kelime | sınırları hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02004 | karmasiklik_analizi | INS_00624 | 8_kelime | algoritmasının en kötü durum zaman karmaşıklığı nedir ve |
| INS_02004 | karmasiklik_analizi | INS_01396 | 8_kelime | algoritmasının en kötü durum zaman karmaşıklığı nedir ve |
| INS_02008 | coktan_secmeli_soru_uretimi | INS_01155 | 8_kelime | mantığı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02008 | coktan_secmeli_soru_uretimi | INS_02145 | 8_kelime | mantığı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02008 | coktan_secmeli_soru_uretimi | INS_03022 | 8_kelime | mantığı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02017 | coktan_secmeli_soru_uretimi | INS_00001 | 8_kelime | tanımı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02017 | coktan_secmeli_soru_uretimi | INS_01562 | 8_kelime | tanımı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02017 | coktan_secmeli_soru_uretimi | INS_01851 | 8_kelime | tanımı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02019 | coktan_secmeli_soru_uretimi | INS_02343 | 8_kelime | kullanımları hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02022 | coktan_secmeli_soru_uretimi | INS_00052 | 8_kelime | çözümü hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02022 | coktan_secmeli_soru_uretimi | INS_02929 | 8_kelime | çözümü hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02026 | kavram_aciklama | INS_02827 | 8_kelime | yukarıdaki metne göre son ek dizisi suffix array |
| INS_02027 | coktan_secmeli_soru_uretimi | INS_00448 | 8_kelime | optimizasyonu hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02027 | coktan_secmeli_soru_uretimi | INS_02442 | 8_kelime | optimizasyonu hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02038 | yanlis_cevap_aciklama | INS_02682 | 8_kelime | ben o log n dedim ama yanlış kabul |
| INS_02038 | yanlis_cevap_aciklama | INS_00063 | 8_kelime | log n dedim ama yanlış kabul edildi neden |
| INS_02038 | yanlis_cevap_aciklama | INS_00282 | 8_kelime | log n dedim ama yanlış kabul edildi neden |
| INS_02073 | hata_bulma | INS_01578 | 8_kelime | do do something with node value node node |
| INS_02074 | kod_okuma | INS_01578 | 8_kelime | do do something with node value node node |
| INS_02090 | coktan_secmeli_soru_uretimi | INS_00255 | 8_kelime | özellikleri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02090 | coktan_secmeli_soru_uretimi | INS_00369 | 8_kelime | özellikleri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02090 | coktan_secmeli_soru_uretimi | INS_00473 | 8_kelime | özellikleri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02123 | bilgi_yetersizligi | INS_02101 | 8_kelime | also been studied in the setting of online |
| INS_02123 | bilgi_yetersizligi | INS_02102 | 8_kelime | also been studied in the setting of online |
| INS_02264 | coktan_secmeli_soru_uretimi | INS_00255 | 8_kelime | özellikleri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02264 | coktan_secmeli_soru_uretimi | INS_00369 | 8_kelime | özellikleri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02264 | coktan_secmeli_soru_uretimi | INS_00473 | 8_kelime | özellikleri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02265 | karmasiklik_analizi | INS_01219 | 8_kelime | zaman karmaşıklığı nedir neden bu şekilde ifade edilir |
| INS_02265 | karmasiklik_analizi | INS_01375 | 8_kelime | zaman karmaşıklığı nedir neden bu şekilde ifade edilir |
| INS_02473 | coktan_secmeli_soru_uretimi | INS_00019 | 8_kelime | dizileri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02473 | coktan_secmeli_soru_uretimi | INS_01762 | 8_kelime | dizileri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02473 | coktan_secmeli_soru_uretimi | INS_01797 | 8_kelime | dizileri hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02515 | hata_bulma | INS_00754 | 8_kelime | döngüye girip hata veriyor hata nerede python def |
| INS_02516 | kod_okuma | INS_00050 | 8_kelime | fonksiyon ne yapar factorial 3 çağrısı ne döndürür |
| INS_02589 | coktan_secmeli_soru_uretimi | INS_01779 | 8_kelime | düğüm yapısı hakkında bir çoktan seçmeli soru hazırlar |
| INS_02589 | coktan_secmeli_soru_uretimi | INS_02581 | 8_kelime | düğüm yapısı hakkında bir çoktan seçmeli soru hazırlar |
| INS_02589 | coktan_secmeli_soru_uretimi | INS_00135 | 8_kelime | yapısı hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02591 | kavram_aciklama | INS_02541 | 8_kelime | tree is a self balancing binary search tree |
| INS_02766 | coktan_secmeli_soru_uretimi | INS_00413 | 8_kelime | sınırları hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02766 | coktan_secmeli_soru_uretimi | INS_02622 | 8_kelime | sınırları hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02766 | coktan_secmeli_soru_uretimi | INS_02958 | 8_kelime | sınırları hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02987 | coktan_secmeli_soru_uretimi | INS_01281 | 8_kelime | uygulamaları hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_02987 | coktan_secmeli_soru_uretimi | INS_02889 | 8_kelime | uygulamaları hakkında bir çoktan seçmeli soru hazırlar mısın |
| INS_03078 | karsilastirma | INS_02546 | 8_kelime | 1 the join based implementation has the same |
| INS_03078 | karsilastirma | INS_01075 | 8_kelime | algorithm for intersection or difference is similar but |
| INS_03078 | karsilastirma | INS_01415 | 8_kelime | optimal in terms of the number of comparisons |

## Elle yazılan sorular: sızıntı kontrolü

Elle yazdığım 50 soruyu kontrol ettim; takılan yok.

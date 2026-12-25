# İstatistik raporu — Domain Corpus v2.0

`python -m scripts.08_statistics` üretir. Kaynak: `data/registry.csv`, `reports/exclusions.csv`, `data/final/*.jsonl`, `reports/token_stats.json`.

## Özet

| Özellik | Değer |
| --- | --- |
| Veri kaynağı sayısı | 17 |
| Ham doküman | 15.085 |
| Ham dosya boyutu | 216,5 MB (15.063 dosya) |
| Extraction başarılı | 15.083 |
| Extraction başarısız | 2 |
| Filtering sonrası | 13.801 |
| Exact duplicate | 99 |
| Near duplicate | 4 |
| Final doküman | 13.698 |
| Final corpus dosya boyutu (3 JSONL, metadata dahil) | 47,6 MB |
| Toplam karakter | 40.888.458 |
| Toplam kelime | 6.739.898 |
| Toplam token | 10.732.812 |
| Türkçe içerik (token) | %0,8 |
| Manuel kontrol örneği | 150 |
| Manuel kalite başarısı | %90,0 |
| Manuel kontrol örneği, v2.0 yeni kaynaklar (2. tur) | 138 |
| Manuel kalite başarısı, v2.0 yeni kaynaklar (2. tur) | %94,2 |
| Instruction örneği | 3.212 |
| Instruction kontrol örneği | 200 |

## (a) Erime tablosu

| Aşama | Kalan doküman | Bu aşamada elenen |
| --- | --- | --- |
| Ham (indirilen) | 15.085 | — |
| Extraction sonrası | 15.083 | 2 |
| Temizleme ve filtreleme sonrası | 13.801 | 1.282 |
| Exact duplicate sonrası | 13.702 | 99 |
| Near duplicate sonrası | 13.698 | 4 |
| Final | 13.698 | — |

## (b) Eleme sebepleri

| Aşama | Sebep | Doküman |
| --- | --- | --- |
| filter | out_of_domain | 1.032 |
| filter | too_short | 244 |
| dedup | duplicate | 99 |
| dedup | near_duplicate | 4 |
| filter | wrong_language | 4 |
| extract | too_short | 2 |
| filter | held_out_eval | 1 |
| filter | too_much_noise | 1 |

Toplam elenen: 1.387

## (c) Kaynaklar

Kaynak sayısı: 17

| Kaynak | Doküman | Doküman payı | Token | Token payı | Kelime | Karakter |
| --- | --- | --- | --- | --- | --- | --- |
| cs_stackexchange | 11.287 | %82,4 | 7.175.085 | %66,9 | 4.590.657 | 26.753.067 |
| wikipedia_en | 397 | %2,9 | 982.088 | %9,2 | 706.465 | 4.243.656 |
| thealgorithms_java | 450 | %3,3 | 345.253 | %3,2 | 194.722 | 1.488.905 |
| thealgorithms_python_ek | 351 | %2,6 | 318.525 | %3,0 | 137.266 | 1.149.198 |
| thealgorithms_cpp | 214 | %1,6 | 276.005 | %2,6 | 138.496 | 1.013.866 |
| wikipedia_en_ek | 199 | %1,5 | 267.335 | %2,5 | 189.133 | 1.153.522 |
| thealgorithms_rust | 177 | %1,3 | 238.002 | %2,2 | 97.605 | 868.273 |
| cp_algorithms | 76 | %0,6 | 191.216 | %1,8 | 123.315 | 718.410 |
| erickson_algorithms | 10 | %0,1 | 178.257 | %1,7 | 119.299 | 674.426 |
| opendsa_cs3 | 99 | %0,7 | 152.010 | %1,4 | 108.244 | 644.499 |
| thealgorithms_go | 220 | %1,6 | 135.351 | %1,3 | 60.141 | 412.821 |
| open_data_structures | 14 | %0,1 | 113.109 | %1,1 | 72.403 | 394.221 |
| thealgorithms_python | 100 | %0,7 | 105.305 | %1,0 | 45.541 | 389.291 |
| wikibooks_en | 19 | %0,1 | 91.492 | %0,9 | 60.126 | 373.370 |
| open_guide_dsa | 11 | %0,1 | 77.086 | %0,7 | 60.976 | 347.863 |
| vikipedi_tr | 54 | %0,4 | 56.722 | %0,5 | 23.334 | 173.918 |
| vikipedi_tr_ek | 20 | %0,1 | 29.971 | %0,3 | 12.175 | 89.152 |

**UYARI:** `cs_stackexchange` kaynağının token payı %66,9 (sınır %50).

## (d) Dil dağılımı (token bazlı)

| Dil | Doküman | Token | Token payı |
| --- | --- | --- | --- |
| en | 12.112 | 9.227.678 | %86,0 |
| code | 1.512 | 1.418.441 | %13,2 |
| tr | 74 | 86.693 | %0,8 |

## (e) Alt konu dağılımı

| Alt konu | Doküman | Doküman payı | Token | Token payı |
| --- | --- | --- | --- | --- |
| graflar | 3.062 | %22,4 | 2.205.750 | %20,6 |
| karmasiklik_analizi | 3.020 | %22,0 | 1.968.348 | %18,3 |
| agaclar | 1.878 | %13,7 | 1.704.810 | %15,9 |
| siralama_ve_arama | 1.779 | %13,0 | 1.454.961 | %13,6 |
| diziler_ve_listeler | 1.106 | %8,1 | 950.915 | %8,9 |
| ozyineleme_ve_dp | 986 | %7,2 | 884.760 | %8,2 |
| hash_tablolari | 539 | %3,9 | 509.150 | %4,7 |
| genel | 480 | %3,5 | 237.188 | %2,2 |
| algoritma_paradigmalari | 472 | %3,4 | 442.816 | %4,1 |
| yigin_ve_kuyruk | 376 | %2,7 | 374.114 | %3,5 |

## (f) Split boyutları

| Split | Doküman | Doküman payı | Token | Token payı |
| --- | --- | --- | --- | --- |
| train | 10.958 | %80,0 | 8.568.754 | %79,8 |
| validation | 1.370 | %10,0 | 1.099.994 | %10,2 |
| test | 1.370 | %10,0 | 1.064.064 | %9,9 |

| Kaynak | train | validation | test |
| --- | --- | --- | --- |
| cp_algorithms | 60 | 8 | 8 |
| cs_stackexchange | 9.029 | 1.129 | 1.129 |
| erickson_algorithms | 8 | 1 | 1 |
| open_data_structures | 12 | 1 | 1 |
| open_guide_dsa | 9 | 1 | 1 |
| opendsa_cs3 | 79 | 10 | 10 |
| thealgorithms_cpp | 172 | 21 | 21 |
| thealgorithms_go | 176 | 22 | 22 |
| thealgorithms_java | 360 | 45 | 45 |
| thealgorithms_python | 80 | 10 | 10 |
| thealgorithms_python_ek | 281 | 35 | 35 |
| thealgorithms_rust | 141 | 18 | 18 |
| vikipedi_tr | 44 | 5 | 5 |
| vikipedi_tr_ek | 16 | 2 | 2 |
| wikibooks_en | 15 | 2 | 2 |
| wikipedia_en | 317 | 40 | 40 |
| wikipedia_en_ek | 159 | 20 | 20 |

## (g) Token istatistikleri (doküman başına)

Tokenizer: `Qwen/Qwen3-4B-Base` (revision `906bfd4`), özel token eklenmeden.

| Küme | Doküman | Toplam | Min | Medyan | Ortalama | P95 | Max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tümü | 13.698 | 10.732.812 | 34 | 545,5 | 783,5 | 2.038,3 | 33.370 |
| train | 10.958 | 8.568.754 | 34 | 545,0 | 782,0 | 2.038,3 | 33.370 |
| validation | 1.370 | 1.099.994 | 82 | 555,0 | 802,9 | 2.049,8 | 21.380 |
| test | 1.370 | 1.064.064 | 106 | 541,0 | 776,7 | 2.003,4 | 9.438 |

80.000 token'dan uzun doküman: 0

## (h) Instruction istatistikleri

Toplam örnek: 3.212

Erime (planlanan görevden final örneğe):

| Aşama | Kalan örnek | Bu aşamada elenen |
| --- | --- | --- |
| Planlanan görev | 3.760 | — |
| Üretilen | 3.757 | 3 üretim hatası |
| Otomatik kontroller sonrası | 3.629 | 128 |
| Yargıç model sonrası | 3.263 | 366 |
| Derleme sonrası (passage'ı v1.0'da silinmiş olanlar) | 3.261 | 2 |
| Manuel kontrol sonrası (final) | 3.212 | 49 |

Eleme sebepleri:

| Aşama | Sebep | Örnek |
| --- | --- | --- |
| judge | task_mismatch | 147 |
| judge | judge_rejected | 140 |
| auto_check | task_mismatch | 92 |
| judge | not_grounded | 79 |
| manual_qc | manual_rejected | 49 |
| auto_check | wrong_language | 20 |
| auto_check | duplicate_instruction | 8 |
| auto_check | too_short | 8 |
| generate | generation_error | 3 |
| build | not_grounded | 2 |

Görev türü dağılımı:

| Görev türü | Planlanan | Elenen | Final | Final payı |
| --- | --- | --- | --- | --- |
| algoritma_izleme | 694 | 316 | 378 | %11,8 |
| kavram_aciklama | 621 | 25 | 596 | %18,6 |
| coktan_secmeli_soru_uretimi | 414 | 17 | 397 | %12,4 |
| karsilastirma | 414 | 36 | 378 | %11,8 |
| kod_okuma | 345 | 13 | 332 | %10,3 |
| karmasiklik_analizi | 345 | 50 | 295 | %9,2 |
| hata_bulma | 306 | 72 | 234 | %7,3 |
| konu_ozeti_anlatim | 207 | 7 | 200 | %6,2 |
| yanlis_cevap_aciklama | 207 | 6 | 201 | %6,3 |
| bilgi_yetersizligi | 207 | 6 | 201 | %6,3 |

bilgi_yetersizligi alt türleri: alan_disi 101, metinde_yok 100

| Split | Örnek | Oran |
| --- | --- | --- |
| train | 2.579 | %80,3 |
| validation | 324 | %10,1 |
| test | 309 | %9,6 |

with_context oranı: %40,7 (1.306 örnek)

Örnek başına token (kullanıcı mesajı + cevap, Qwen3):

| Toplam | Min | Medyan | Ortalama | 95. yüzdelik | Maks |
| --- | --- | --- | --- | --- | --- |
| 1.423.322 | 66 | 298 | 443,1 | 938 | 1.293 |

| verified_by | Örnek |
| --- | --- |
| auto_judge | 3.061 |
| manual | 151 |

Üretim modeli ve prompt:

| Öğretmen model | prompt_version | prompt_sha | Örnek |
| --- | --- | --- | --- |
| gemini-3.5-flash-lite | v1 | 8efe20f68258 | 3.212 |

## (i) Manuel kalite kontrolü

Corpus manuel kontrolü: 150 örneği inceledim.

| Kontrol | Başarılı | Oran |
| --- | --- | --- |
| readable | 150/150 | %100,0 |
| in_domain | 150/150 | %100,0 |
| extraction_ok | 144/150 | %96,0 |
| header_footer_clean | 149/150 | %99,3 |
| no_broken_chars | 146/150 | %97,3 |
| metadata_ok | 146/150 | %97,3 |
| hepsi başarılı | 135/150 | %90,0 |

Corpus v2.0 yeni kaynakları manuel kontrolü (2. tur, reports/quality_report_v2.md): 138 doküman kontrol edildi.

| Kontrol | Başarılı | Oran |
| --- | --- | --- |
| readable | 138/138 | %100,0 |
| in_domain | 135/138 | %97,8 |
| extraction_ok | 138/138 | %100,0 |
| header_footer_clean | 138/138 | %100,0 |
| no_broken_chars | 138/138 | %100,0 |
| metadata_ok | 132/138 | %95,7 |
| hepsi başarılı | 130/138 | %94,2 |

Instruction manuel kontrolü: 200 örneği inceledim.

| Kontrol | Başarılı | Oran |
| --- | --- | --- |
| instruction_clear | 192/200 | %96,0 |
| response_correct | 183/200 | %91,5 |
| grounded_in_source | 189/200 | %94,5 |
| answers_instruction | 194/200 | %97,0 |
| task_type_ok | 181/200 | %90,5 |
| hepsi başarılı | 151/200 | %75,5 |

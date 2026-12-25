# Sonuçlar (Rehber Adım 9)

`python -m final.adim9_sonuclar` üretir.

## Özet tablo

| Sistem | Alan PPL | Genel PPL | TurkishMMLU | Doğruluk (1–5) | Kapsam (1–5) | Uydurma | Doğru ret |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S0 Hazır base | 5,76 | 9,69 | 47,2 | – | – | – | – |
| S1 Hazır instruct | – | – | 44,7 | 2,68 | 1,96 | %44 | %0 |
| S2 Domain Base | 5,59 | 9,54 | 46,9 | – | – | – | – |
| S3 Domain Assistant | – | – | 45,8 | 2,67 | 3,32 | %54 | %53 |

Doğruluk, kapsam ve uydurma 135 soru üzerinden (bilgi yetersizliği soruları hariç); doğru ret 15 bilgi yetersizliği sorusu üzerinden.

## Görev türüne göre doğruluk

| Görev türü | Soru | S1 | S3 | Fark (S3 − S1) |
| --- | --- | --- | --- | --- |
| kavram_aciklama | 15 | 2,13 | 2,80 | +0,67 |
| coktan_secmeli_soru_uretimi | 15 | 1,53 | 1,73 | +0,20 |
| algoritma_izleme | 15 | 2,20 | 2,07 | -0,13 |
| karsilastirma | 15 | 2,27 | 2,67 | +0,40 |
| kod_okuma | 15 | 4,13 | 4,07 | -0,07 |
| karmasiklik_analizi | 15 | 3,40 | 3,60 | +0,20 |
| hata_bulma | 15 | 2,87 | 1,87 | -1,00 |
| yanlis_cevap_aciklama | 15 | 2,47 | 2,73 | +0,27 |
| bilgi_yetersizligi | 15 | 1,47 | 3,20 | +1,73 |
| konu_ozeti_anlatim | 15 | 3,13 | 2,47 | -0,67 |

## Soru kaynağına göre doğruluk

instruction_test sorularını S3'ün eğitim verisiyle aynı yoldan ürettim; elle yazılan soruları değil. Bilgi yetersizliği soruları hariç.

| Kaynak | Soru | S1 | S3 | Fark (S3 − S1) |
| --- | --- | --- | --- | --- |
| instruction_test | 91 | 2,71 | 2,69 | -0,02 |
| elle_yazildi | 44 | 2,61 | 2,61 | +0,00 |

## Fark gerçek mi? (bootstrap, 1.000 tekrar)

| Ölçüt | Soru | Ortalama fark (S3 − S1) | %95 aralığı | Sonuç |
| --- | --- | --- | --- | --- |
| Doğruluk | 135 | -0.015 | [-0.304, +0.259] | anlamlı bir fark bulunamadı (aralık sıfırı içeriyor) |
| Doğru ret | 15 | +0.533 | [+0.267, +0.800] | S3 daha iyi (aralığın tamamı sıfırdan büyük) |

Doğru ret farkı: soru başına S3'ün doğru reddi (1/0) eksi S1'inki.

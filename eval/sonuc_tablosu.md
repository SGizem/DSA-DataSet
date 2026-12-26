# Sonuçlar (Rehber Adım 9)

`python -m final.adim9_sonuclar` üretir.

## Özet tablo

| Sistem | Alan PPL | Genel PPL | TurkishMMLU | Doğruluk (1–5) | Kapsam (1–5) | Uydurma | Doğru ret |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S0 Hazır base | 6,49 | 9,69 | 47,2 | – | – | – | – |
| S1 Hazır instruct | – | – | 44,7 | 2,64 | 2,10 | %67 | %0 |
| S2 Domain Base | 6,11 | 9,20 | 47,2 | – | – | – | – |
| S3 Domain Assistant | – | – | 45,4 | 2,62 | 3,05 | %65 | %47 |

Doğruluk, kapsam ve uydurma 135 soru üzerinden (bilgi yetersizliği soruları hariç); doğru ret 15 bilgi yetersizliği sorusu üzerinden.

## Görev türüne göre doğruluk

| Görev türü | Soru | S1 | S3 | Fark (S3 − S1) |
| --- | --- | --- | --- | --- |
| kavram_aciklama | 15 | 2,40 | 2,47 | +0,07 |
| coktan_secmeli_soru_uretimi | 15 | 1,80 | 2,07 | +0,27 |
| algoritma_izleme | 15 | 2,33 | 2,07 | -0,27 |
| karsilastirma | 15 | 2,40 | 2,47 | +0,07 |
| kod_okuma | 15 | 3,93 | 3,53 | -0,40 |
| karmasiklik_analizi | 15 | 3,07 | 3,40 | +0,33 |
| hata_bulma | 15 | 2,33 | 2,27 | -0,07 |
| yanlis_cevap_aciklama | 15 | 2,60 | 2,67 | +0,07 |
| bilgi_yetersizligi | 15 | 1,20 | 2,67 | +1,47 |
| konu_ozeti_anlatim | 15 | 2,93 | 2,67 | -0,27 |

## Soru kaynağına göre doğruluk

instruction_test sorularını S3'ün eğitim verisiyle aynı yoldan ürettim; elle yazılan soruları değil. Bilgi yetersizliği soruları hariç.

| Kaynak | Soru | S1 | S3 | Fark (S3 − S1) |
| --- | --- | --- | --- | --- |
| instruction_test | 91 | 2,65 | 2,60 | -0,04 |
| elle_yazildi | 44 | 2,64 | 2,66 | +0,02 |

## Fark gerçek mi? (bootstrap, 1.000 tekrar)

| Ölçüt | Soru | Ortalama fark (S3 − S1) | %95 aralığı | Sonuç |
| --- | --- | --- | --- | --- |
| Doğruluk | 135 | -0.022 | [-0.244, +0.207] | anlamlı bir fark bulunamadı (aralık sıfırı içeriyor) |
| Doğru ret | 15 | +0.467 | [+0.200, +0.733] | S3 daha iyi (aralığın tamamı sıfırdan büyük) |

Doğru ret farkı: soru başına S3'ün doğru reddi (1/0) eksi S1'inki.

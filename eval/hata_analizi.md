# Hata analizi (Rehber Adım 9)

S3'ün (Domain Assistant v1.0, Corpus v2.0 ile eğitilen) doğruluk puanı 1 ya da 2 olan 75 cevabın hepsini tek bir hata
türüne yerleştirdim. Bir cevapta birden fazla sorun varsa en belirleyici olanı seçtim. Hata türlerini ilk eğitimin
analiziyle (`eval/onceki_egitim/hata_analizi.md`) aynı tuttum ki iki eğitim karşılaştırılabilsin; ilk eğitimde
olmayan tek tür "gereksiz ret". Satır satır sınıflandırma `eval/hata_analizi.csv` dosyasında (hata_turu ve
muhtemel_neden sütunları); puanlarken aldığım notlar da orada.

| Hata türü | Sayı | İlk eğitim | Muhtemel neden |
| --- | --- | --- | --- |
| Yanlış bilgi | 21 | 22 | CPT verisi 9,5 milyon token'a çıktı ama alan perplexity'si yalnızca %5,9 düştü ve alan metninin %86'sı İngilizce, %0,8'i Türkçe; bilgi büyük ölçüde base modelden geliyor. Öğretmen modelin ürettiği eğitim cevaplarının vizedeki kontrolde %91,5'i doğruydu, yani bir kısmı hatalı. |
| Koddaki hatayı bulamama / kodu yanlış okuma | 12 | 14 | Eğitimdeki hata bulma cevaplarının %95'i "Hatalı satır … Düzeltilmiş satır …" kalıbıyla başlıyor; model kalıbı kodu çözümlemeden dolduruyor, çoğu zaman etkisiz ya da yanlış bir düzeltme öneriyor. Bu tür eğitimde en az örneği olan türlerden (189). |
| Algoritma izleme / hesaplama hatası | 10 | 9 | Her adımda doğru ara hesap gerekiyor; 1,7B model düşünme modu kapalıyken (Rehber gereği) yığıt, indeks ve aritmetik takibinde hata yapıyor. En uzun 31 izleme örneği 1024 token sınırı yüzünden eğitimden çıkarıldı. |
| Bozuk çoktan seçmeli soru | 7 | 12 | Model JSON soru kalıbını öğrendi ama birbirinden farklı, net şıklar üretemiyor; şıklar birbirini kopyalıyor ya da çelişiyor. Bu türün 1024 token'ı aşan 24 örneği eğitimden çıkarıldı; rastgeleliksiz üretim şıkların benzeşmesini artırıyor. |
| Tekrar eden veya yarım kalan cevap | 6 | 9 | Cevap üretme ayarları: Rehber gereği rastgelelik ve tekrar cezası yok; model bilgisinin yetmediği yerde bir ifadeye takılıyor. |
| Bilgi sınırını tanımama | 6 | 4 | Eğitimdeki bilgi yetersizliği örnekleri 163 tane (%6); model doğru reddi %47 oranında öğrendi, kalan sorularda yine cevap vermeye çalışıyor. |
| Nadir konuda uydurma | 5 | 5 | Konu alanın nadir konularından; SFT her soruya kendinden emin cevap vermeyi öğretti, alan içindeki bilmediği ayrıntıda "emin değilim" demeyi öğretmedi. |
| Eksik / içi boş cevap | 4 | 5 | Eğitim cevapları kısa (türüne göre ortanca 36–103 kelime) ve kalıplı; model kalıbı kurup asıl noktayı atlıyor. |
| Yanlış öncülü onaylama | 3 | 3 | Eğitimde sorudaki yanlış varsayımı düzelten örnek yok; yanlış cevap açıklama örneklerinin %85'i "Doğru cevap …" diye başlıyor ve model bu kalıptan sonra öğrencinin yanlış iddiasını tekrarlıyor. |
| Gereksiz ret | 1 | 0 | Model ret kalıbını öğrendi ama alan içi ile alan dışı soruyu her zaman ayıramıyor. |
| **Toplam** | **75** | **83** | |

512 token sınırına ulaşan 7 cevabın beşi (EV011, EV026, EV031, EV037, EV100) "tekrar" satırında; ikisi (EV086
PyTorch, EV087 Kanuni Sultan Süleyman) alan dışı sorular olduğu için "bilgi sınırını tanımama" satırında. "Tekrar"
satırındaki altıncı cevap (EV094) kendiliğinden bitiyor ama aynı cümleyi dört kez tekrarlıyor.

## İlk eğitimle karşılaştırırken dikkat

İki eğitimin puanlamasını ayrı zamanlarda yaptım. S1'in cevapları iki puanlamada birebir aynı olduğu için iki
puanlamanın ölçeğini S1 üzerinden karşılaştırabildim: 150 cevabın doğruluk puanında 84'ü aynı, 139'u en fazla 1
puan farklı; kapsamda 104'ü aynı, 147'si en fazla 1 puan farklı. Uydurmada ise 39 cevap "hayır"dan "evet"e döndü,
tersi yalnızca 1 cevapta oldu: ikinci puanlamada uydurmayı daha sıkı uyguladım. Bu yüzden iki eğitimin uydurma
oranlarını doğrudan karşılaştırmıyorum; karşılaştırmayı her puanlamanın kendi içindeki S3 − S1 farkıyla yapıyorum.

| | İlk eğitim | Corpus v2.0 |
| --- | --- | --- |
| Doğruluk S3 − S1 (135 soru) | −0,015 [−0,304, +0,259] | −0,022 [−0,244, +0,207] |
| Kapsam S1 → S3 | 1,96 → 3,32 | 2,10 → 3,05 |
| Uydurma S1 → S3 | %44 → %54 | %67 → %65 |
| Doğru ret S1 → S3 | %0 → %53 | %0 → %47 |
| S3'te doğruluğu 1–2 olan cevap | 83 | 75 |

## Ortak bir neden: kalıp öğrenildi, içerik base modelin bilgisi kadar

Corpus'u 1,2 milyon token'dan 9,5 milyon token'a çıkarmak alan perplexity'sini düşürdü (%3,0 yerine %5,9) ama
cevapların doğruluğunu değiştirmedi: S3 ile S1 arasındaki doğruluk farkı iki eğitimde de sıfıra çok yakın ve
anlamlı değil. Hataların önemli bir kısmında model yine Instruction Dataset'teki cevap kalıbını kusursuz kuruyor ama
içini yanlış ya da boş dolduruyor: "Hatalı satır …", "Doğru cevap …", JSON biçimli soru. SFT modele biçimi, durmayı
ve alan dışı soruyu reddetmeyi öğretti (kapsam ve doğru ret S1'den belirgin yüksek). Doğruluk ise base modelin
bilgisiyle sınırlı kalıyor. Bunun muhtemel nedenleri: corpus'un %86'sı İngilizce, sorular ve cevaplar Türkçe; 1,7B
bir model; LoRA ile tek epoch CPT.

## Örnekler

**EV133 — yanlış öncülü onaylama.** Soru: "AVL agacinda aramanin en kotu durumu O(n) dir dedim puan kirildi, ama
agac tek tarafa uzarsa O(n) olmaz mi" Cevap: "Doğru cevap O(n)'dir. … arama en kötü durumda O(n) sürede
gerçekleşir." Model "Doğru cevap" kalıbıyla başlayıp öğrencinin yanlış iddiasını onaylıyor; oysa AVL ağacı
döndürmelerle dengelendiği için arama en kötü O(log n)'dir.

**EV130 — koddaki hatayı bulamama.** Döngülü grafta bitmeyen bir BFS kodu soruluyor; asıl hata `ziyaret` kümesine
hiç eleman eklenmemesi. Model "Hatalı satır `while kuyruk:`" deyip `while len(kuyruk) > 0:` öneriyor; bu, aynı
anlama gelen etkisiz bir değişiklik. İlk eğitimdeki S3 de bu soruda aynı hatayı yapmıştı.

**EV107 — gereksiz ret.** Soru: "bfs ve dfs ile ilgili sinavda cikabilecek tarzda 4 sikli bir soru hazirla" Cevap:
"Bu konuda sinav soruları hazırlanamam; ben yalnızca Veri Yapıları ve Algoritmalar dersine yardımcı olmak için
hazırlandım." BFS ve DFS dersin temel konusu; ilk eğitimdeki S3 bu soruya (bozuk da olsa) bir soru üretmişti.

**EV023 — algoritma izleme hatası.** Insertion sort [12, 11, 13, 5, 6] üzerinde: 4. adımda 5'in en başa kadar
kaydırılması gerekirken model onu yalnızca 13'ün önüne koyuyor ve sonuç olarak sıralı olmayan [11, 12, 5, 6, 13]
dizisini veriyor; doğrusu [5, 6, 11, 12, 13].

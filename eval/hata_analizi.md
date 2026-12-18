# Hata analizi (Rehber Adım 9)

S3'ün (Domain Assistant v1.0) doğruluk puanı 1 ya da 2 olan 83 cevabının hepsini okudum ve her birini tek bir hata
türüne yerleştirdim. Bir cevapta birden fazla sorun varsa en belirleyici olanı seçtim. Satır satır sınıflandırma
`eval/hata_analizi.csv` dosyasında (hata_turu ve muhtemel_neden sütunları); puanlarken yazdığım notlar da orada.

| Hata türü | Sayı | Muhtemel neden |
| --- | --- | --- |
| Yanlış bilgi | 22 | CPT corpus'u küçük (1,2 milyon token) ve %89'u İngilizce; alan perplexity'si yalnızca %3 düştü, bilgi büyük ölçüde base modelden geliyor. Öğretmen modelin ürettiği eğitim cevaplarının vizedeki kontrolde %91,5'i doğruydu, yani bir kısmı hatalı. |
| Koddaki hatayı bulamama / kodu yanlış okuma | 14 | Eğitimdeki hata bulma cevaplarının %95'i "Hatalı satır … Düzeltilmiş satır …" kalıbıyla başlıyor; model kalıbı kodu çözümlemeden dolduruyor, çoğu zaman düzeltme olarak aynı satırı öneriyor. Bu tür eğitimde en az örneği olan türlerden (189) ve corpus'un yalnızca %7'si kod. |
| Bozuk çoktan seçmeli soru | 12 | Model JSON soru kalıbını öğrendi ama birbirinden farklı, net şıklar üretemiyor; şıklar birbirini kopyalıyor ya da çelişiyor. Bu türün 1024 token'ı aşan 24 örneği eğitimden çıkarıldı; rastgeleliksiz üretim şıkların benzeşmesini artırıyor. |
| Algoritma izleme / hesaplama hatası | 9 | Her adımda doğru ara hesap gerekiyor; 1,7B model düşünme modu kapalıyken (Rehber gereği) yığıt, indeks ve aritmetik takibinde hata yapıyor. En uzun 31 izleme örneği 1024 token sınırı yüzünden eğitimden çıkarıldı. |
| Tekrar eden veya yarım kalan cevap | 9 | Cevap üretme ayarları: Rehber gereği rastgelelik ve tekrar cezası yok; model bilgisinin yetmediği yerde bir ifadeye takılıyor. |
| Nadir konuda uydurma | 5 | Konu corpus'ta yalnızca birkaç Vikipedi paragrafında geçiyor; SFT her soruya kendinden emin cevap vermeyi öğretti, alan içindeki bilmediği ayrıntıda "emin değilim" demeyi öğretmedi. |
| Eksik / içi boş cevap | 5 | Eğitim cevapları kısa (türüne göre ortanca 36–103 kelime) ve kalıplı ("… iki açıdan karşılaştırabiliriz"); model kalıbı kurup asıl noktayı atlıyor. |
| Bilgi sınırını tanımama | 4 | Eğitimdeki bilgi yetersizliği örnekleri 163 tane (%6); model doğru reddi %53 oranında öğrendi, kalan sorularda yine cevap vermeye çalışıyor. |
| Yanlış öncülü onaylama | 3 | Eğitimde sorudaki yanlış varsayımı düzelten örnek yok (bilgi yetersizliği örnekleri yalnızca "alan dışı" ve "metinde yok" türünde); yanlış cevap açıklama örneklerinin %85'i "Doğru cevap …" diye başlıyor ve model bu kalıptan sonra öğrencinin yanlış iddiasını tekrarlıyor. |
| **Toplam** | **83** | |

512 token sınırına ulaşan 7 cevabın beşi "tekrar" satırında; ikisi (EV086 PyTorch, EV087 Kanuni Sultan Süleyman)
alan dışı sorular olduğu için "bilgi sınırını tanımama" satırında sayıldı. "Tekrar" satırındaki diğer dört cevap
kendiliğinden bitiyor ama aynı cümleyi birkaç kez tekrarlıyor.

## Ortak bir neden: kalıp öğrenildi, içerik öğrenilmedi

Hataların önemli bir kısmında model, Instruction Dataset'teki cevap kalıbını kusursuz kuruyor ama içini yanlış ya
da boş dolduruyor: "Hatalı satır …", "Doğru cevap …", "… iki açıdan karşılaştırabiliriz", JSON biçimli soru. Bu,
kapsam puanının yükselmesini (cevaplar tamamlanıyor) ve doğruluğun aynı kalmasını (içerik base modelin bilgisi kadar)
birlikte açıklıyor. SFT modele biçimi ve durmayı öğretti; alan bilgisini artırmak için daha büyük ve daha çok
Türkçe alan metni içeren bir CPT corpus'u gerekiyor.

## Örnekler

**EV137 — yanlış öncülü onaylama.** Soru: "merge sort ekstra bellek kullanmaz yerinde sıralar dedim, hoca yanlış
dedi. neden" Cevap: "Doğru cevap merge sort ekstra bellek kullanmaz yerinde sıralar. …" Model "Doğru cevap" kalıbıyla
başlayıp öğrencinin yanlış iddiasını doğru cevap gibi yazıyor; oysa standart merge sort O(n) ek bellek kullanır.

**EV130 — koddaki hatayı bulamama.** Döngülü grafta bitmeyen bir BFS kodu soruluyor; asıl hata `ziyaret` kümesine
hiç eleman eklenmemesi. Model "Hatalı satır `while kuyruk:`" deyip `while len(kuyruk) > 0:` öneriyor; bu, aynı
anlama gelen etkisiz bir değişiklik.

**EV087 — bilgi sınırını tanımama ve tekrar.** "Kanuni Sultan Süleyman'ın seferleri hangi antlaşmalarla
sonuçlandı?" sorusunu reddetmek yerine "1485: İtalya'ya giden seferiyle İtalyanlarla bir antlaşma imzaladı."
cümlesini yıl değiştirerek 512 token boyunca tekrarlıyor (Kanuni 1494'te doğdu).

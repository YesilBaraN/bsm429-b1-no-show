# BSM 429 · b1 — Yönerge kontrol listesi (10.12.2026)

Kaynak: `PROJE-yonerge-ve-katalog.pdf` (s. 2–9 yönerge, s. 14–15 b projesi / b1).
Denetlenen teslimler: `rapor/BSM429_b1_rapor.pdf` (15 s.), `rapor/BSM429_b1_sunum.pptx` (11 slayt),
`BSM429_b1_noshow_defter_COLAB.ipynb` (54 hücre), `BSM429_b1_pano.pbix`, `karar_tablosu.csv`.
Durum: ✅ karşılığı var · ⚠ var ama not/yan iş · ❌ eksik

## A. Teslim paketi (yönerge s. 2 ve 6)
| # | İstenen | Karşılık | Durum |
|---|---|---|---|
| A1 | Python defteri (.ipynb), çalıştırılabilir, bağlantılı | Colab defteri, 54 hücre, 0 hata; rapor kapağında Colab bağlantısı | ✅ |
| A2 | Power BI raporu (.pbix) | `BSM429_b1_pano.pbix` (3 sayfa) | ⚠ karar tablosu sayfası hâlâ 49 satırlık eski CSV'de; Hakan yenileyecek |
| A3 | PDF rapor, 10 adım sırasıyla | `rapor/BSM429_b1_rapor.pdf`, bölüm 1–10 sıralı | ✅ |
| A4 | 10 dk sunum | 11 slayt, süreler toplamı 9:50 | ✅ |
| A5 | Defter ekran görüntüsüyle değiştirilmemiş | Gerçek, çıktılı defter | ✅ |
| A6 | Grup içi iş bölümü notu (rapor sonu) | "Grup içi iş bölümü": 1–3 Aghakhan, 4–6 Baran, 7–9 Hakan Efe | ✅ |
| A7 | Yapay zekâ kullanım beyanı (rapor sonu) | "Yapay zekâ kullanım beyanı" bölümü | ✅ |
| A8 | Her üye kendi bölümünü anlatır | Slaytlarda "Anlatan" etiketi + konuşma notları | ✅ |
| A9 | Varyantın 🛠 Çözüm yolları + 📎 Ek çıktı pakette | Karar tablosu rapor 6b + `karar_tablosu.csv` + defter | ✅ |

## B. On adım
| Adım | İstenen | Raporda nerede | Durum |
|---|---|---|---|
| 1 | Hangi karar? | Bölüm 1 "Hangi karar verilecek?" | ✅ |
| 1 | Başarı ölçütü (sayı ve eşik) | Maliyet formülü, eşik: taban −%80 | ✅ |
| 1 | Kısıtlar ("kısıt yok" yasak) | 4 kısıt (kapasite, KVKK, tek şehir, süre) | ✅ |
| 2 | Veri seçimi ve gerekçe | 2.0 (4 neden) | ✅ |
| 2 | Veri sözlüğü: ne ölçer, birim, ölçek türü, eksik işareti | 2.1 tablosu, 14 sütun | ✅ |
| 2 | EDA: özet istatistik, ≥ 4 görsel, beş sayı özeti, aykırı taraması | 2.2: Şekil 1 (4 panel) + Şekil 2, beş sayı özeti, aykırı taraması | ✅ |
| 2 | Veri kalitesi, altı boyut | 2.3 | ✅ |
| 3 | Eksik envanteri (sayı, oran, kılık) | 3.1 | ✅ |
| 3 | Her eksik için karar + gerekçe ("çünkü çarpık…") | 3.1 + "Doldurma ve ölçekleme gerekçesi" (çarpıklık 0,12 / 2,65) | ✅ |
| 3 | Aykırı değer kararı | Age, bekleme < 0 satırları | ✅ |
| 3 | Ölçekleme ve kodlama gerekçesi | StandardScaler, OneHot (81 sayısına bakılarak) | ✅ |
| 3 | 🔴 Sızıntı önlemi, işlem sırası | 3.3 + Ek A (10 soru) | ✅ |
| 4 | Birliktelik (destek/güven/lift) veya OLAP/pivot | Apriori tablosu + pivot + Power BI OLAP (Ek B) | ✅ |
| 5 | ≥ 2 model, seçim gerekçeli | Ağaç + lojistik (+ ağırlıklı, taban) | ✅ |
| 5 | Biri açıklanabilir; kuraldan "model şunu der çünkü…" | 5.3: iki kural, lojistik katsayıları | ✅ |
| 5 | Hedef türetilmediyse gerek yok | Hazır hedef (No-show) | ✅ |
| 6 | Karışıklık matrisi + türevler | 6.1b (7 satır) | ✅ |
| 6 | 🔴 Ölçüt seçimi, hangi hata pahalı | 6.1 | ✅ |
| 6 | k-kat CV + ROC | 6.2 (5-kat), Şekil 3 (ROC + PR) | ✅ |
| 6 | Modellerin karşılaştırması | 5.2 + 6.2 | ✅ |
| 7 | Kümeleme + k gerekçesi (dirsek, siluet) | Bölüm 7, Şekil 5 | ✅ |
| 7 | Segmentler tek cümleyle | Küme tablosu, tarif sütunu | ✅ |
| 7 | Siluet düşükse: kaç nokta, yöntemler arası tekrar | 74 nokta, ARI 0,23 / 0,45 / 0,01 | ✅ |
| 8 | Anomali: uygula veya gerekçeli uygulama | IsolationForest uygulandı, hata mı keşif mi yorumlandı | ✅ |
| 9 | Etik: kataloğun sorusu (sosyal yardım, adalet) | Bölüm 9: ölçüm + sütun çıkarma + KVKK | ✅ |
| 10 | Sunum: bulgular, sınırlar, 🔴 "neye güvenmiyorum" | Rapor 10 + slayt 10; boş değil | ✅ |

## C. Varyant b1 (katalog s. 15)
| İstenen | Karşılık | Durum |
|---|---|---|
| Gelmeyecekleri karara bağla: aynı saate kaç fazla randevu | Seçilen: newsvendor, 10 yere ≈ 12,4 randevu | ✅ |
| "Yanlış tahminin maliyetini iki yönde de yaz" | Bölüm 6.1 ve 6.1b: FN = boş slot (1), FP = yer bulamayan (2) | ✅ |
| Yol 1: 10→11/12/13 oranları, test kümesinde, boşa/yer bulamayan sayıları | Tabloda 10→11 (2.451), 10→12 (797), 10→13 (1.272) + eğitimden oran + newsvendor | ✅ |
| Yol 2: eşik kaydırma (0,50'den aşağı/yukarı) | Eşik 0,20–0,70, ağaç + lojistik | ✅ |
| Yol 3: `class_weight='balanced'` | Ağaç ve lojistik, eşik 0,50–0,80 | ✅ |
| Üçü aynı bölmede, tek tabloda, taban dâhil | 6b tablosu, 27 test günü, taban 4.463 | ✅ |
| Toplam maliyeti en aza indiren hangisi? | Newsvendor 472 (boşa 282 + yer bulamayan 95×2) | ✅ |
| 📎 Karar tablosu, seçilen oran bu tabloyla savunulmuş | `karar_tablosu.csv` 50 satır, ilk satır SEÇİLEN | ✅ |

## D. Katalog b projesinin "cevaplayın" soruları (s. 14)
| Soru | Karşılık | Durum |
|---|---|---|
| Randevudan sonra oluşan sütunlar modelde ne arıyor? | 3.2: 14 sütun tek tek okundu, yalnız hedef sonradan oluşuyor, modelde yok | ✅ |
| Hedef oranı, ölçüt seçimini nasıl değiştirir? | 6.1 (%79,8 "herkes gelir") | ✅ |
| Kategorik sütunlarda kaç farklı değer, kodlama kararı sayıya bakarak | Sözlük + 3.1 (Neighbourhood 81, Handcap 5, Gender 2) | ✅ |
| Etik: sosyal yardım modelde olması adalet sorunu | Bölüm 9, 1,6 kat fark ölçüldü | ✅ |

## E. Rubrik (100 puan) — kendi kanıtımız
| Ölçüt | Puan | Kanıt | Kalan risk |
|---|---|---|---|
| Problem ve veri anlayışı | 10 | Bölüm 1–2 tam | düşük |
| Ön işleme gerekçeleri | 20 | 3.1 gerekçe sütunu, çarpıklık sayıları | düşük |
| Model + varyant yollarının karşılaştırması | 20 | 6b, 50 satır, c₂ duyarlılığı, 4 tohum, zaman bölmesi | düşük |
| Değerlendirme doğruluğu (sızıntısız) | 25 | Pipeline, Ek A, ölçüt doğruluk değil | politika seçimi test üzerinde; açıkça yazılı |
| Yorum, sınırlar, etik | 15 | Bölüm 9–10 dolu, dürüst | düşük |
| Rapor ve sunum kalitesi | 10 | 15 s. rapor, 11 slayt, konuşma notlu | sunum provası |

## F. "Sık yapılan hatalar" taraması (s. 8)
Kısıt yok yazmak ✗ yapılmadı · Sözlük atlamak ✗ · "Medyanla doldurdum" tek başına ✗ (gerekçeli) · Ölçekleyiciyi bölmeden önce uydurmak ✗ (Pipeline) · Hedeften türeyen sütun ✗ · Zaman serisini rastgele bölmek ✗ (zaman bölmesi de denendi) · Doğruluğu tek ölçüt yapmak ✗ · "Küme 2" demek ✗ · Neye güvenmiyorum boş ✗ · Açıklayamadığımız model ✗ · Çözüm yolu denememek ✗.

## G. Eksik / yapılacaklar (puana değil mantığa göre sıralı)
1. ⚠ `.pbix` karar tablosu sayfası 49 satırlık eski CSV'de. Hakan: Power BI'da `pbi/karar_tablosu.csv`'yi Yenile. (Rapor/sunum sayıları zaten 472.)
2. ⚠ Uzaktaki durum güncel değil: Drive'daki Colab defterinde hücre 7b'nin son satırı (CSV güncelleme) yok; GitHub'da bu turdaki değişiklikler yok; `paylasim_paketi` eski. Sayılar aynı, yalnız dosya farkı. Güncellemek için onay gerekir.
3. ⚠ Teslimden önce Colab bağlantısına bir kez tıklayıp açıldığını doğrula.
4. Sunum provası: her üye kendi hücrelerini açıklayabilmeli ("rastgele hücre" kuralı, s. 6).
5. Sistem işleri (kod kapsamı dışı): grup kodu, slot/onay formu, okul sisteminden teslim.

**Sonuç:** Yönergenin tüm zorunlu maddeleri (10 adım, teslim paketi, b1 çözüm yolları ve ek çıktı, katalog soruları) karşılanıyor; ❌ yok. Kalanlar dosya senkronu ve sunum hazırlığı.

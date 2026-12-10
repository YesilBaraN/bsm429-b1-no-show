> ⚠ **10 Aralık 2026 notu:** Bu dosya ESKİ taslaktır (seçilen politika "eğitimden oran", 517). Grup kararıyla seçilen politika **newsvendor** (o = 0,807, maliyet 472). Güncel metinler: defter (§ Seçilen politika), `rapor/BSM429_b1_rapor.pdf`, `SONUCLAR.md` en üst bölüm.

# TASLAK METİNLER — defterdeki `TODO`'ların yerine geçecek (onay bekliyor)

Nasıl kullanılır: her başlık defterdeki bir hücrenin adı. Metni okuyun, kendi cümlenize çevirin, onaylayınca deftere işlenir (`TODO` kelimesi o zaman silinir).
Dil bilerek sade: sunumda "bu hücre ne yapıyor?" sorusuna bu cümlelerle cevap verebilirsiniz. Bütün sayılar `SONUCLAR.md` → "GÜNCEL KOŞU" ya da ilk koşu bölümlerindendir.

> **Sunumda 3 cümleyle tüm proje:**
> 1. Hastaların %20'si randevuya gelmiyor; hastane bu yüzden boş slot yaşıyor, biz de "aynı saate kaç fazla randevu verilir?" sorusuna cevap aradık.
> 2. Gelmemeyi en çok **randevunun kaç gün sonrasına verildiği** belirliyor (aynı gün %5, bir ay sonrası %33); model bunu iyi yakalıyor ama tek tek hastayı tahmin etmekte zayıf kaldı.
> 3. Bu yüzden en iyi çözüm basit çıktı: **her 10 randevuluk yere yaklaşık 12,5 randevu vermek**. Maliyet 4.463'ten yaklaşık 517'ye düşüyor.

---

## Adım 1 · İş problemi (hücre: "📝 Karar / Gerekçe — yarım sayfa")

**Hangi karar verilecek?**
Bir randevu gününe kapasitenin üstünde kaç randevu verileceği. "Bu hasta gelmez" tahmini kendi başına karar değil; bu tahmin sonunda "10 yer için 12 randevu verelim" gibi bir orana dönüşüyor.

**Başarı neyle ölçülecek?**
Toplam maliyet = boşa giden randevu × 1 + yer bulamayan hasta × 2. Yer bulamayan hastayı iki kat pahalı saydık: sağlık hizmetinden geri çevrilmek, boş bir slottan daha ağır bir sorun. Başarı: seçtiğimiz politikanın maliyeti, "fazla randevu verme" (taban çizgisi, 4.463) politikasından en az %80 düşük olsun. (Seçilen politika bunu sağlıyor: ≈ %88.)

**Kısıtlar neler?**
- Poliklinik kapasitesi sabit; yer bulamayan hasta mağdur olur.
- Sağlık verisi özel nitelikli kişisel veridir (KVKK md. 6); hasta kimliği raporda gösterilmez.
- Veri tek şehir (Vitória, Brezilya), 3 ay, 2016; başka yerlere genellenemez.
- Veride randevu saati yok, yalnızca gün var; karar birimi gündür.
- Üç haftalık süre.
- Model hastayı reddetmek için değil, yalnızca planlama için kullanılır.

---

## Adım 2.4 · Veri kalitesi — altı boyut (tablo hücresi)

| Boyut | Bulgu (tek cümle) |
|---|---|
| Doğruluk | Yaşı −1 olan 1 satır ve yaşı 115 olan 5 satır var; randevu gününden önce alınmış (bekleme < 0) 5 satır var. |
| Bütünlük (eksiksizlik) | Hiçbir sütunda boş hücre yok; eksik değer "−1" kılığında yalnızca `Age`'de, o da 1 satır. |
| Tutarlılık | Randevu alınma tarihi randevu gününden sonra olan 5 satır tutarsız; `Handcap` 0–4 arası sayı (5 değer), ikili değil. |
| Zamanlılık | Veri Nisan–Haziran 2016, tek şehir; bugünkü karara olduğu gibi taşınmaz. |
| Geçerlilik | İkili sütunlar gerçekten 0/1, `Gender` yalnız F/M; `Handcap` 0–4. |
| Benzersizlik | `AppointmentID` 110.527 satırın hepsinde benzersiz, yinelenen satır 0; `PatientId` 62.299 farklı hasta (aynı hasta çok randevu alıyor, en çok 88). |

---

## Adım 3.2 · Her bulgu için karar + gerekçe (tablo hücresi)

| Sütun / bulgu | Bulgu (sayı) | Karar | Gerekçe |
|---|---|---|---|
| `Age` = −1 | 1 satır | Silme, boş (NaN) yap; Pipeline medyanla doldursun | Yaş eksi olamaz, ölçülememiş demek. 1 satır için veriyi silmeye gerek yok. |
| `Age` ≥ 110 | 5 satır (hepsi 115) | Aynı: NaN yap, medyanla doldur | 115 yaş şüpheli; yalnızca 5 satır, sonucu etkilemez. 102 yaşındaki 2 hasta mümkün, bırakıldı. |
| `ScheduledDay` > `AppointmentDay` (bekleme < 0) | 5 satır | Sil | Randevu alınmadan önce gerçekleşemez, kayıt hatası. Beşinin de hedefi "gelmedi"; kuralımız yalnızca tarihe bakıyor, hedefe bakmıyor. |
| `Neighbourhood` 81 değer | 81 mahalle; 7'si < 100 randevulu | One-hot; 100'den az görülen mahalleler tek "seyrek" sütununda | 110 bin satırda 81 sütun taşınabilir; ama 1 randevulu mahalle sadece gürültü. Birleştirmek skoru değiştirmedi (PR-AUC 0,3067 → 0,3067). |

(Diğer satırlar — `Handcap`, kimlikler, tarihler, ölçekleme, kodlama — zaten dolu.)

---

## Adım 4 · Denetimsiz analiz (hücre: "📝 Karar")

Birliktelik kuralı (Apriori) seçtik. Pivot tablosunu da yaptık ama ana analiz olarak Apriori'yi kullandık, çünkü "lift" sayısı "ne kadar sık birlikte görülüyor"u tek rakamla söylüyor. Pivot'taki mahalle × gün hücreleri küçük olduğundan oranlar oynak (0,14–0,31). Power BI'daki OLAP sayfası pivotun karşılığı.

Okuma: "7 günden uzun bekleyen hastaların gelmeme olasılığı genel ortalamanın 1,59 katı" (lift 1,59). Dikkat: SMS ve uzun bekleme birlikte geliyor çünkü SMS yalnızca uzun bekleyenlere gönderilmiş; bu bir **nedensellik değil, gönderim politikasının izi**.

---

## Adım 5 · Model seçimi (hücre: "📝 Model seçimi gerekçesi")

Veri bir tablo (metin ya da resim değil), 110 bin satır, karışık sütunlar, hedef dengesiz (%20 gelmez). Üç model:
- **Karar ağacı:** "bekleme şu kadar günden uzunsa şunu der" diye insan diline çevrilebilir. Açıklanabilirlik şartını karşılar.
- **Lojistik regresyon:** her sütunun yönünü ve gücünü katsayıyla verir; olasılık üretir, eşik oyunları için doğal.
- **Taban çizgisi "herkes gelir":** doğruluğu %79,8. Her tablonun ilk satırı.

SVM ve sinir ağı kullanmadık: derste anlatılmadı, anlatamadığımız model puanlanmaz.

---

## Adım 5 · Modelin bir kuralı, insan dilinde (hücre: "📝 Modelin bir kuralı")

Eğitim verisinde **bekleme süresine göre gelmeme oranı** (genel ortalama %20,2):

| Randevu kaç gün sonra | Gelmeme oranı | Hasta sayısı |
|---|---:|---:|
| Aynı gün | %4,6 | 30.918 |
| 1–7 gün | %24,2 | 25.712 |
| 8–14 gün | %30,5 | 9.647 |
| 15–30 gün | %32,5 | 13.797 |
| 30 günden uzun | %33,1 | 8.343 |

Ağacın kuralı: **"Randevu en az 1 gün sonraya verilmiş, hasta 44 yaşın altında ve bekleme 9,5 günden uzunsa model 'gelmeyecek' diyor; çünkü eğitimde bu gruptaki hastaların %37'si gelmemiş (genel %20)."** Tersine, aynı gün alınan randevuda 21 yaşın üstü hastaların yalnızca %3,3'ü gelmemiş.
(Eşikler ağacın ölçeklenmiş değerleri olduğundan ham günlere ve yaşa eğitim ortalaması 10,19 gün / 37,1 yaş ve standart sapması 15,28 / 23,08 ile çevrildi.)

---

## Adım 6 · Ölçüt seçimi (hücre: "📝 Ölçüt seçimi ve gerekçesi")

**Neden doğruluk değil?** "Herkes gelir" demek bile %79,8 doğruluk alıyor; doğruluk dengesiz veride bir şey söylemiyor. Ağaç (%79,82) ve lojistik (%79,55) doğrulukta tabandan ayırt edilemiyor, ama gelmeyenleri yakalama oranları (duyarlılık) %0,25 ve %1,68 — yani modeller çoğu zaman "gelir" diyor.

**Hangi hata daha pahalı?**
- Gelmeyecek hastaya "gelir" demek → slot boş kalır (maliyet 1).
- Gelecek hastaya "gelmez" demek → fazla randevu verilir, o hasta yer bulamayabilir (maliyet 2).

Bu yüzden model için **duyarlılık, kesinlik ve PR-AUC**, karar için **toplam maliyet** raporlanır.

---

## Adım 6 · Modellerin karşılaştırması (hücre: "📝 Modellerin karşılaştırması")

Test tablosu ve çapraz doğrulama aynı şeyi söylüyor: ağaç PR-AUC'de lojistikten biraz önde (0,335 / 0,342 ağaç; 0,306 / 0,307 lojistik; tahmin tabanı 0,20). Aradaki 0,03'lük fark, çapraz doğrulamadaki oynaklığın (±0,005) çok üstünde, yani şans değil. Ağaç kural da üretiyor, bu yüzden hem daha iyi hem daha açıklanabilir. İkisinin de karar eşiği 0,50'de neredeyse hiç "gelmeyecek" dememesi normal: olasılıklar 0,50'ye ulaşmıyor; bu yüzden eşiği kaydırdık.

---

## Varyant b1 · Seçilen politika (hücre: "📝 Seçilen politika ve gerekçesi")

**Seçtiğimiz politika: eğitim verisindeki gelmeme oranından hesaplanan sabit oran.** Eğitimde %20,19 gelmiyor → her 10 randevuluk yere 1 / (1 − 0,2019) = 1,253 kat randevu veriyoruz (≈ 12,5).

Test günlerinde sonuç (c₁ = 1, c₂ = 2): maliyet **517** (boşa 173 + yer bulamayan 172 × 2). Taban (fazla randevu yok) 4.463. Yani ≈ %88 azalma.

Üç yolun karşılaştırması (hepsi aynı test günlerinde):
| Yol | En iyisi | Maliyet |
|---|---|---:|
| Taban | fazla randevu yok | 4.463 |
| Yol 1 · sabit oran | eğitimden türetilen oran 1,253 | **517** |
| Yol 2 · eşik kaydırma | ağaç, eşik 0,32 (lojistik 0,28: 1.688) | 956 |
| Yol 3 · sınıf ağırlığı | ağaç ağırlıklı, eşik 0,65 | 1.035 |
| (Ek) beklenen gelmeyen = olasılıkların toplamı | ağaç | 478 |

**Neden model değil sabit oran?** Gün başına yaklaşık 860 randevu var, yani günlük gelmeme oranı hep ≈ %20 (27 günde 0,16–0,23). Sabit oran bunu zaten yakalıyor; model hastayı tek tek ayırsa bile günlük toplamı pek değiştirmiyor. Model en iyi hâlinde (478) sabit orandan (517) sadece 40 puan iyi; 4 farklı bölmede sıralama değişmiyor ama aralıklar üst üste biniyor (448–520 ve 517–613). Eşik ve sınıf ağırlığı yolları ise bölmeye göre çok oynuyor (örneğin ağaç eşiği 787–1.503).
**c₂'ye duyarlılık:** Sabit oranlar arasında c₂ = 1'de 10→13, c₂ ≥ 2'de 10→12 kazanır; tablonun tamamında c₂ = 1–3 için Σp ağaç birinci, eğitimden oran ikinci, c₂ = 5'te sabit 10→12 birinci. Seçtiğimiz c₂ = 2 bir varsayım ve bunu raporda belirtiyoruz.

---

## Adım 7 · Kümeleme (hücre: "📝 Küme profil tablosu")

k = 2 seçtik: siluet puanı en yüksek k = 2'de (0,289); k = 3'te 0,249. Ama her k için 0,30'un altında: **mahalleler net gruplara ayrılmıyor.**

| Küme | Mahalle sayısı | Gelmeme oranı | Tek cümlelik tarif | Önerilen müdahale |
|---|---:|---:|---|---|
| 0 | 43 | %20,5 | Daha genç (34,7), sosyal yardım oranı yüksek (%14), randevusu çabuk verilen (7,9 gün) mahalleler | Gelmeme biraz yüksek: ek hatırlatma (SMS/arama) |
| 1 | 31 | %19,5 | Daha yaşlı (41,3), sosyal yardım oranı düşük (%4), randevuya uzun beklenen (12,1 gün) mahalleler | Bekleme uzun: randevudan önce yeniden teyit |

Dürüst not: iki küme arasındaki gelmeme farkı yalnızca 1 puan; bu yüzden "ayrık mahalle segmenti yok, mahalleler bir sürekliliğin üzerinde" diyoruz. 74 mahalle kümeleme için az olduğundan siluet de güvenilir bir ölçü değil.

---

## Adım 8 · Anomali (hücre: "📝 Karar")

**Uyguladık.** Yaş, bekleme günü ve hasta başına randevu sayısı üzerinde `IsolationForest`; eğitim kümesinde en uç %1'i (885 satır) işaretledi. Temizlikte "hata mı?" diye bakmıştık; burada "keşif mi?" diye bakıyoruz.

---

## Adım 8 · Yorum: hata mı, keşif mi? (hücre: "📝 Yorum")

885 aykırının 651'i çok randevulu hasta (en az 20 randevu), 223'ü 60 günden uzun bekleyen, 63'ü 85 yaş üstü. **Bunlar kayıt hatası gibi durmuyor; gerçek ama nadir durumlar** (tekrar tekrar kontrole gelen kronik hastalar gibi). Gelmeme oranı aykırılarda %10, diğerlerinde %20; özellikle ≥ 20 randevulu hastalarda yalnızca %4: bu hastalar neredeyse hiç kaçırmıyor. Uyarı: "hasta başına randevu sayısı" hastanın gelecekteki randevularını da saydığı için modele **girmedi** (girerse sızıntı olurdu).

---

## Adım 9 · Etik (hücre: "📝 Etik değerlendirme")

- **Sosyal yardım alanlara "gelmeyecek" denme oranı daha yüksek miydi?** Evet, `Scholarship` modeldeyken (eşik 0,30): %21,4'e karşı %13,1 (1,6 kat); aşırı rezervasyon bu gruba uygulansaydı yer bulamama riski onlar için daha yüksek olacaktı. Bu yüzden **`Scholarship` modelden çıkarıldı.**
- **Çıkarınca ne oldu?** Fark kapandı (aynı eşikte %14,2'ye karşı %13,7), PR-AUC yalnızca 0,001 düştü. Mahalle üzerinden dolaylı öğrenme ölçüldü: fark kapandığına göre küçük. Güncel modelle (eşik 0,28) denme oranı %18,6'ya karşı %17,1.
- **Seçtiğimiz politika modelsiz** (sabit oran): kimseye tek tek "güvenilmez hasta" damgası yok.
- Model bir **planlama aracıdır**, hastayı reddetme aracı değildir. Sağlık verisi özel nitelikli kişisel veridir (KVKK md. 6); veri anonim, `PatientId` raporda gösterilmez.

---

## Adım 10 · Bulgular (3–5 madde)

1. **En belirleyici şey bekleme süresi:** aynı gün %4,6, 1–7 gün %24, 30 günden fazla %33 gelmeme.
2. **Doğruluk yanıltıcı:** "herkes gelir" %79,8; modelin gerçek gücü PR-AUC'de (0,31–0,34, tahmin tabanı 0,20).
3. **Fazla randevu vermek işe yarıyor:** maliyet 4.463 → 517 (≈ %88), oran ≈ 12,5 randevu / 10 yer.
4. **Model sabit orana az katıyor:** en iyi model 478, sabit oran 517; fark bölmeye göre oynayan kadar küçük.
5. **Sosyal yardım sütunu modelden çıkarılınca adalet farkı kapandı**, kayıp yalnızca 0,001 PR-AUC.

---

## Adım 10 · Neye güvenmiyorum (puanlanır)

- **Simülasyon geçmiş veriyle:** fazla randevu uygulanınca hastaların davranışı değişebilir (örneğin "nasılsa fazla veriyorlar" diye gelmeyenler artabilir).
- **Sonuçlar bölmeye göre oynuyor:** 4 farklı bölmede seçtiğimiz politika (eğitimden oran) 517–613; en iyi model 448–520; eşik yolları 787–1.691. Gün başına bazen yalnızca 5 test randevusu var (Cumartesi), küçük günlerde sayılar oynak.
- **SMS'e güvenmiyoruz:** uzun bekleyenlerde SMS alanlar %29,4, almayanlar %36,0 gelmiyor ama SMS rastgele dağıtılmamış (yalnız uzun bekleyenlere gönderilmiş); "SMS işe yarıyor" demiyoruz.
- **Tek şehir, 3 ay, 2016:** başka hastaneye taşınmaz.
- **Mahalle kümeleri 74 noktada,** siluet 0,289 (< 0,30): kümeler bulgu değil, betimleme.
- **Bölme türü:** katmanlı rastgele bölmede 10.436 hasta hem eğitimde hem testte; hasta bazlı bölmede sonuç neredeyse aynı (lojistik PR-AUC 0,307 → 0,299; ağaç 0,335 → 0,336). Zamana göre bölmede ise ağaç 0,335'ten 0,306'ya düştü: model başka döneme taşındığında zayıflıyor. (Bu üç sayı ilk koşunun ek deneyinden, `Scholarship` modeldeyken; yönü değişmez.)
- **Test üzerinde seçim:** eşik ve oran listesini test günlerinde karşılaştırdık; en iyi satırın maliyeti bu yüzden biraz iyimser. Seçtiğimiz oran eğitimden türetildiği için bundan etkilenmiyor.

---

## Grup içi iş bölümü (SİZİN DOLDURMANIZ GEREKEN — gerçeği yazın)
Gerçek durumu yazmalısınız; ben uyduramam. Örnek şablon:

| Üye | Yürüttüğü adımlar |
|---|---|
| Aghakhan Aghayev | (ne yaptıysa yazın; yapmadıysa "—" ya da "sunumda …'yı anlatır") |
| Baran Yeşilyurt | Veri, ön işleme, modeller, değerlendirme, karar tablosu, kümeleme, anomali, etik, rapor |
| Hakan Efe Tüysüz | (ne yaptıysa yazın, ör. Power BI) |

---

## Yapay zekâ kullanım beyanı (okuyup doğrulayın)
Yapay zekâ aracı olarak **Claude (Claude Code)** kullanıldı: defter iskeleti ve ön işleme Pipeline'ı, defterin gerçek veriyle çalıştırılması, ek deneyler (ağaç derinliği, tohum tekrarı, alternatif bölmeler), sonuç tablolarının derlenmesi (`SONUCLAR.md`), Power BI için CSV çıktıları ve bu metin taslakları. **Kararları (maliyet oranı, `Scholarship`'in çıkarılması, parametre değerleri, seçilen politika) kullanıcı verdi.** Üretilen kod sızıntı açısından hücre hücre okundu (10 soruluk denetim, `SONUCLAR.md`). Sunumda her hücre kullanıcı tarafından açıklanabilir olmalıdır.

---

# Koddaki `TODO` yorumları (sadece yorum satırı değişir, kod aynı)

Şu hücrelerdeki `# TODO: …` yorumları `# KARAR: …` olarak bırakılacak:
- `YAS_ALT, YAS_UST = 0, 110` → "KARAR: 0–110 dışı (6 satır) NaN, Pipeline medyanla doldurur."
- `NEGATIF_BEKLEME_SIL = True` → "KARAR: 5 satır, randevu alınmadan önceki güne yazılmış; silinir."
- `MAHALLE_MIN_SIKLIK = 100`, `MIN_RANDEVU = 100`, `K_SECILEN = 2` → zaten "SEÇİLDİ" yazıyor, `TODO` kelimesi kalkar.
- `AGAC_DERINLIK = 5` → "KARAR: 3 → 5 PR-AUC +0,017; 5 → 8 yalnız +0,005 ama 32 → 206 yaprak."
- `MALIYET_BOS_SLOT = 1.0`, `MALIYET_YER_BULAMAYAN = 2.0` → "KARAR: yer bulamayan hasta boş slottan 2 kat pahalı."
- `KIRLILIK = 0.01` → "KARAR: keşif amaçlı, işaretlenen satır oranı bu değerle belirlenir."
- `MIN_DESTEK = 0.02`, `uzun_bekleme > 7` → "KARAR: 8 anlamlı kural çıkıyor; 7 gün medyan bekleme civarı."
- Adalet hücresi `SECILEN_ESIK = 0.28` → "KARAR: seçilen politika modelsiz; bu satır modelli alternatifin karşılaştırması."

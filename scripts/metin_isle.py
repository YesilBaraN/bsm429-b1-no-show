import nbformat, sys
nb = nbformat.read(sys.argv[1], as_version=4)

def cut(i, start, end, body):
    s = nb.cells[i].source
    a = s.index(start)
    b = s.index(end) if end else len(s)
    assert b >= a
    nb.cells[i].source = s[:a] + body.strip("\n") + ("\n\n" + s[b:] if end else "\n")

def rep(i, old, new):
    s = nb.cells[i].source
    assert s.count(old) == 1, (i, old)
    nb.cells[i].source = s.replace(old, new)

def repline(i, prefix, new):
    lines = nb.cells[i].source.split("\n")
    idx = [k for k, l in enumerate(lines) if l.startswith(prefix)]
    assert len(idx) == 1, (i, prefix, idx)
    lines[idx[0]] = new
    nb.cells[i].source = "\n".join(lines)

# ---- Hücre 0 / 46: meta cümleler
rep(0, "- `TODO` yazan yerler grup kararıdır; boş kalmış `TODO` teslimden önce aranır (`Ctrl+F`).",
       "- Karar ve gerekçe hücreleri doldurulmuştur; kararlar grubundur, sayılar `SONUCLAR.md`'deki çıktılarla birebir tutar.")
rep(46, "`TODO` araması sıfır sonuç veriyor mu?", "Karar hücrelerinin hiçbiri boş kalmadı mı?")

# ---- Adım 1
cut(4, "**Hangi karar verilecek?**", None, """
**Hangi karar verilecek?** (tahmin değil, karar)
Bir randevu gününe kapasitenin üstünde kaç randevu verileceği. "Bu hasta gelmez" tahmini kendi başına karar değil; bu tahmin sonunda "10 yer için 12 randevu verelim" gibi bir orana dönüşüyor.

**Başarı neyle ölçülecek?** (sayı ve eşik)
Toplam maliyet = boşa giden randevu × 1 + yer bulamayan hasta × 2. Yer bulamayan hastayı iki kat pahalı saydık: sağlık hizmetinden geri çevrilmek, boş bir slottan daha ağır bir sorun. Başarı: seçtiğimiz politikanın maliyeti, "fazla randevu verme" (taban çizgisi) politikasından en az %80 düşük olsun. (Seçilen politika bunu sağlıyor: ≈ %88.)

**Kısıtlar neler?** ("kısıt yok" kabul edilmez)
- Poliklinik kapasitesi sabit; yer bulamayan hasta mağdur olur.
- Sağlık verisi özel nitelikli kişisel veridir (KVKK md. 6); hasta kimliği raporda gösterilmez.
- Veri tek şehir (Vitória, Brezilya), 3 ay, 2016; başka yerlere genellenemez.
- Veride randevu saati yok, yalnızca gün var; karar birimi gündür.
- Üç haftalık süre.
- Model hastayı reddetmek için değil, yalnızca planlama için kullanılır.
""")

# ---- 2.4 kalite
cut(10, "| Boyut | Bulgu (tek cümle) |", None, """
| Boyut | Bulgu (tek cümle) |
|---|---|
| Doğruluk | Yaşı −1 olan 1 satır ve yaşı 115 olan 5 satır var; randevu gününden önce alınmış (bekleme < 0) 5 satır var. |
| Bütünlük (eksiksizlik) | Hiçbir sütunda boş hücre yok; eksik değer "−1" kılığında yalnızca `Age`'de, o da 1 satır. |
| Tutarlılık | Randevu alınma tarihi randevu gününden sonra olan 5 satır tutarsız; `Handcap` 0–4 arası sayı (5 değer), ikili değil. |
| Zamanlılık | Veri Nisan–Haziran 2016, tek şehir; bugünkü karara olduğu gibi taşınmaz. |
| Geçerlilik | İkili sütunlar gerçekten 0/1, `Gender` yalnız F/M; `Handcap` 0–4. |
| Benzersizlik | `AppointmentID` 110.527 satırın hepsinde benzersiz, yinelenen satır 0; `PatientId` 62.299 farklı hasta (aynı hasta çok randevu alıyor, en çok 88). |
""")

# ---- 3.2 tablo satırları
repline(13, "| `Age` = −1", "| `Age` = −1 | 1 satır | NaN yap, Pipeline medyanla doldursun | Yaş eksi olamaz, ölçülememiş demek. 1 satır için veriyi silmeye gerek yok. |")
repline(13, "| `Age` ≥ 110", "| `Age` ≥ 110 | 5 satır (hepsi 115) | Aynı: NaN yap, medyanla doldur | 115 yaş şüpheli; yalnızca 5 satır, sonucu etkilemez. 102 yaşındaki 2 hasta mümkün, bırakıldı. |")
repline(13, "| `ScheduledDay` > `AppointmentDay`", "| `ScheduledDay` > `AppointmentDay` (bekleme < 0) | 5 satır | Sil | Randevu alınmadan önce gerçekleşemez, kayıt hatası. Beşinin de hedefi \"gelmedi\"; kuralımız yalnızca tarihe bakıyor, hedefe bakmıyor. |")
repline(13, "| `Neighbourhood` 81 değer", "| `Neighbourhood` 81 değer | 81 mahalle; 7'si < 100 randevulu | One-hot; 100'den az görülen mahalleler tek \"seyrek\" sütununda | 110 bin satırda 81 sütun taşınabilir; ama 1 randevulu mahalle sadece gürültü. Birleştirmek skoru değiştirmedi (PR-AUC 0,3067 → 0,3067). |")

# ---- Adım 4
cut(17, "TODO — Hangisi seçildi", "Alışkanlık", """
Birliktelik kuralı (Apriori) seçtik; pivot tablosunu da yaptık ama ana analiz Apriori. Çünkü "lift" sayısı, iki şeyin ne kadar sık birlikte görüldüğünü tek rakamla söylüyor. Pivot'taki mahalle × gün hücreleri küçük olduğundan oranlar oynak (0,14–0,31). Power BI'daki OLAP sayfası pivotun karşılığıdır.

**Okuma:** "7 günden uzun bekleyen hastaların gelmeme olasılığı genel ortalamanın 1,59 katı" (lift 1,59). **Dikkat:** SMS ve uzun bekleme birlikte geliyor, çünkü SMS yalnızca uzun bekleyenlere gönderilmiş; bu bir nedensellik değil, gönderim politikasının izi.
""")

# ---- Adım 5 model seçimi
cut(20, "TODO — Veri türü", "**Taban çizgisi:**", """
Veri bir tablo (metin ya da resim değil), 110 bin satır, karışık sütunlar, hedef dengesiz (%20 gelmez).
- **Karar ağacı** (derinlik sınırlı): "bekleme şu kadar günden uzunsa şunu der" diye insan diline çevrilebilir → açıklanabilirlik şartını karşılar.
- **Lojistik regresyon:** her sütunun yönünü ve gücünü katsayıyla verir; olasılık üretir → eşik kaydırma (b1 yol 2) için doğal.
- (İsteğe bağlı) **Rastgele orman:** karşılaştırma için; tek başına açıklanamaz. Kullanılmadı.
- SVM / sinir ağı kullanılmadı: ders kapsamı dışı, anlatılamayan model puanlanmaz.
""")

# ---- Kural
cut(23, "TODO — ör.", None, """
Eğitim verisinde **bekleme süresine göre gelmeme oranı** (genel ortalama %20,2):

| Randevu kaç gün sonra | Gelmeme oranı | Hasta sayısı |
|---|---:|---:|
| Aynı gün | %4,6 | 30.918 |
| 1–7 gün | %24,2 | 25.712 |
| 8–14 gün | %30,5 | 9.647 |
| 15–30 gün | %32,5 | 13.797 |
| 30 günden uzun | %33,1 | 8.343 |

Ağacın kuralı: **"Randevu en az 1 gün sonraya verilmiş, hasta 44 yaşın altında ve bekleme 9,5 günden uzunsa model 'gelmeyecek' diyor; çünkü eğitimde bu gruptaki hastaların %37'si gelmemiş (genel %20)."** Tersine, aynı gün alınan randevuda 21 yaşın üstü hastaların yalnızca yaklaşık %3,5'i gelmemiş.
(Ağaçtaki eşikler ölçeklenmiş z-skorudur; ham güne ve yaşa eğitim ortalaması 10,19 gün / 37,1 yaş ve standart sapması 15,28 / 23,08 ile çevrildi. Yukarıdaki yaprak oranları derinlik-3 ağaçtan, ek deney: `SONUCLAR.md`.)
""")

# ---- Ölçüt
cut(24, "TODO — **Neden doğruluk değil?**", None, """
**Neden doğruluk değil?** "Herkes gelir" demek bile %79,8 doğruluk alıyor; doğruluk dengesiz veride bir şey söylemiyor. Ağaç (%79,82) ve lojistik (%79,55) doğrulukta tabandan ayırt edilemiyor, ama gelmeyenleri yakalama oranları (duyarlılık) %0,25 ve %1,68; yani modeller çoğu zaman "gelir" diyor.

**Hangi hata daha pahalı?**
- Yanlış negatif (gelmeyecek hastayı "gelir" sanmak) → slot boşa gider (maliyet 1).
- Yanlış pozitif (gelecek hastayı "gelmez" sanmak) → aşırı rezervasyonla o hasta yer bulamayabilir (maliyet 2).

Bu yüzden model düzeyinde **duyarlılık (recall) + kesinlik + PR-AUC**, karar düzeyinde **toplam maliyet** raporlanır.
""")

# ---- Karşılaştırma
cut(28, "TODO — Test tablosu", None, """
Test tablosu ve çapraz doğrulama aynı şeyi söylüyor: ağaç PR-AUC'de lojistikten önde (ağaç 0,335 test / 0,342 CV; lojistik 0,306 / 0,307; "herkes gelir" tabanı 0,20). Aradaki ≈ 0,03'lük fark, çapraz doğrulamadaki oynaklığın (±0,005) çok üstünde, yani şans değil. Ağaç hem daha iyi hem kural üretebiliyor (açıklanabilirlik). Karar eşiği 0,50'de ikisi de neredeyse hiç "gelmeyecek" demiyor, çünkü olasılıklar 0,50'ye ulaşmıyor; bu yüzden eşiği kaydırdık (yol 2).
""")

# ---- Seçilen politika
cut(34, "TODO — Toplam maliyeti", None, """
**Seçtiğimiz politika: eğitim verisindeki gelmeme oranından hesaplanan sabit oran.** Eğitimde %20,19 gelmiyor → her 10 randevuluk yere 1 / (1 − 0,2019) = 1,253 kat randevu veriyoruz (≈ 12,5). Bu oran test verisine bakılmadan hesaplanıyor.

Test günlerinde sonuç (c₁ = 1, c₂ = 2): maliyet **517** (boşa 173 + yer bulamayan 172 × 2). Taban (fazla randevu yok): 4.463 → ≈ %88 azalma.

| Yol | En iyisi | Maliyet |
|---|---|---:|
| Taban | fazla randevu yok | 4.463 |
| Yol 1 · sabit oran | eğitimden türetilen oran 1,253 | **517** |
| Yol 2 · eşik kaydırma | ağaç, eşik 0,32 (lojistik, eşik 0,28: 1.688) | 956 |
| Yol 3 · sınıf ağırlığı | ağaç ağırlıklı, eşik 0,65 | 1.035 |
| (Ek) beklenen gelmeyen = olasılıkların toplamı (Σp) | ağaç | 478 |

**Neden model değil sabit oran?** Gün başına yaklaşık 860 randevu var; günlük gelmeme oranı hep ≈ %20 (27 günde 0,16–0,23). Sabit oran bunu zaten yakalıyor; model hastayı tek tek ayırt etse bile günlük toplamı pek değiştirmiyor. En iyi model (478) sabit orandan (517) yalnız ≈ 40 puan iyi; 4 farklı bölmede sabit oran 517–613, en iyi model 448–520: aralıklar üst üste biniyor. Eşik ve sınıf ağırlığı yolları bölmeye göre çok oynuyor (ör. ağaç eşiği 787–1.503).

**c₂'ye duyarlılık:** Sabit oranlar arasında c₂ = 1'de 10→13, c₂ ≥ 2'de 10→12 en iyisidir. Tablonun tamamında ise c₂ = 1, 2, 3 için birinci Σp ağaç, ikinci eğitimden türetilen oran; c₂ = 5'te sabit 10→12 (815) birinci olur. c₂ = 2 bir varsayım; raporda belirtiyoruz.
""")

# ---- Küme tablosu
cut(38, "| Küme | Mahalle sayısı", "Kümeler ayrışmıyorsa", """
k = 2 seçtik: siluet en yüksek k = 2'de (0,289); k = 3'te 0,249. Ama her k için 0,30'un altında: **mahalleler net gruplara ayrılmıyor.**

| Küme | Mahalle sayısı | Gelmeme oranı | Tek cümlelik tarif | Önerilen müdahale |
|---|---:|---:|---|---|
| 0 | 43 | %20,5 | Daha genç (34,7), sosyal yardım oranı yüksek (%14), randevusu çabuk verilen (7,9 gün) mahalleler | Gelmeme biraz yüksek: ek hatırlatma (SMS/arama) |
| 1 | 31 | %19,5 | Daha yaşlı (41,3), sosyal yardım oranı düşük (%4), randevuya uzun beklenen (12,1 gün) mahalleler | Bekleme uzun: randevudan önce yeniden teyit |

Dürüst not: iki küme arasındaki gelmeme farkı yalnızca 1 puan; 74 mahalle kümeleme için az olduğundan siluet de çok güvenilir bir ölçü değil.
""")

# ---- Anomali karar
cut(39, "TODO — İki seçenek", None, """
**Uyguladık.** Yaş, bekleme günü ve hasta başına randevu sayısı üzerinde `IsolationForest`; eğitim kümesinde en uç %1'i (885 satır) işaretledi. Temizlikte "hata mı?" diye bakmıştık; burada "keşif mi?" diye bakıyoruz.
""")

# ---- Anomali yorum
cut(41, "TODO — Aykırı çıkan", None, """
885 aykırının 651'i çok randevulu hasta (en az 20 randevu), 223'ü en az 60 gün bekleyen, 63'ü en az 85 yaşında. **Bunlar kayıt hatası gibi durmuyor; gerçek ama nadir durumlar** (tekrar tekrar kontrole gelen kronik hastalar gibi). Gelmeme oranı aykırılarda %10, diğerlerinde %20; özellikle ≥ 20 randevulu hastalarda yalnızca %4: bu hastalar neredeyse hiç kaçırmıyor. Uyarı: "hasta başına randevu sayısı" hastanın gelecekteki randevularını da saydığı için modele **girmedi** (girerse sızıntı olurdu).
""")

# ---- Etik
cut(44, "TODO —", None, """
- **Sosyal yardım alanlara "gelmeyecek" denme oranı daha yüksek miydi?** Evet: `Scholarship` modeldeyken (eşik 0,30) %21,4'e karşı %13,1 (1,6 kat); aşırı rezervasyon bu gruba uygulansaydı yer bulamama riski onlar için daha yüksek olacaktı. Bu yüzden **`Scholarship` modelden çıkarıldı.**
- **Çıkarınca ne oldu?** Fark kapandı (aynı eşikte %14,2'ye karşı %13,7), PR-AUC yalnızca 0,001 düştü. Mahalle üzerinden dolaylı öğrenme ölçüldü: fark kapandığına göre küçük. Güncel modelle (eşik 0,28) denme oranı %18,6'ya karşı %17,1.
- **Seçtiğimiz politika modelsiz** (sabit oran): kimseye tek tek "güvenilmez hasta" damgası yok.
- Model bir **planlama aracıdır**, hastayı reddetme aracı değildir. Sağlık verisi özel nitelikli kişisel veridir (KVKK md. 6); veri anonim, `PatientId` raporda gösterilmez.
""")

# ---- Sonuç
cut(45, "### Bulgular (3–5 madde)", None, """
### Bulgular (3–5 madde)
1. **En belirleyici şey bekleme süresi:** aynı gün %4,6, 1–7 gün %24, 30 günden fazla %33 gelmeme.
2. **Doğruluk yanıltıcı:** "herkes gelir" %79,8; modelin gerçek gücü PR-AUC'de (0,31–0,34, tahmin tabanı 0,20).
3. **Fazla randevu vermek işe yarıyor:** maliyet 4.463 → 517 (≈ %88); oran ≈ 12,5 randevu / 10 yer.
4. **Model sabit orana az katıyor:** en iyi model 478, sabit oran 517; fark bölmeye göre oynayan kadar küçük.
5. **Sosyal yardım sütunu modelden çıkarılınca adalet farkı kapandı;** kayıp yalnızca 0,001 PR-AUC.

### Neye güvenmiyorum (puanlanır, boş bırakılamaz)
- **Simülasyon geçmiş veriyle:** fazla randevu uygulanınca hastaların davranışı değişebilir (ör. "nasılsa fazla veriyorlar" diye gelmeyenler artabilir).
- **Sonuçlar bölmeye göre oynuyor:** 4 farklı bölmede seçtiğimiz politika (eğitimden oran) 517–613; en iyi model 448–520; eşik yolları 787–1.691. Gün başına bazen yalnızca 5 test randevusu var (Cumartesi); küçük günlerde sayılar oynak.
- **SMS'e güvenmiyoruz:** uzun bekleyenlerde SMS alanlar %29,4, almayanlar %36,0 gelmiyor; ama SMS rastgele dağıtılmamış (yalnız uzun bekleyenlere gönderilmiş), "SMS işe yarıyor" demiyoruz.
- **Tek şehir, 3 ay, 2016:** başka hastaneye taşınmaz.
- **Mahalle kümeleri 74 noktada,** siluet 0,289 (< 0,30): kümeler bulgu değil, betimleme.
- **Bölme türü:** katmanlı rastgele bölmede 10.436 hasta hem eğitimde hem testte; hasta bazlı bölmede sonuç neredeyse aynı (lojistik PR-AUC 0,307 → 0,299; ağaç 0,335 → 0,336). Zamana göre bölmede ağaç 0,335'ten 0,306'ya düştü: model başka döneme taşındığında zayıflıyor. (Bu üç sayı ilk koşunun ek deneyinden, `Scholarship` modeldeyken; yönü değişmez. Bkz. `SONUCLAR.md`.)
- **Test üzerinde seçim:** eşik ve oran listesini test günlerinde karşılaştırdık; en iyi satırın maliyeti bu yüzden biraz iyimser. Seçtiğimiz oran eğitimden türetildiği için bundan etkilenmiyor.

### Grup içi iş bölümü
| Üye | Yürüttüğü adımlar |
|---|---|
| Aghakhan Aghayev | (gerçek katkıya göre yazılacak) |
| Baran Yeşilyurt | Veri, ön işleme, modeller, değerlendirme, karar tablosu, kümeleme, anomali, etik, rapor |
| Hakan Efe Tüysüz | (gerçek katkıya göre yazılacak) |

### Yapay zekâ kullanım beyanı
Yapay zekâ aracı olarak **Claude (Claude Code)** kullanıldı: defter iskeleti ve ön işleme Pipeline'ı, defterin gerçek veriyle çalıştırılması, ek deneyler (ağaç derinliği, tohum tekrarı, alternatif bölmeler), sonuç tablolarının derlenmesi (`SONUCLAR.md`), Power BI için CSV çıktıları ve bu metin taslakları. **Kararları (maliyet oranı, `Scholarship`'in çıkarılması, parametre değerleri, seçilen politika) kullanıcı verdi.** Üretilen kod sızıntı açısından hücre hücre okundu (10 soruluk denetim, `SONUCLAR.md`). Sunumda her hücre kullanıcı tarafından açıklanabilir olmalıdır.
""")

# ---- Kod yorumları
rep(14, "# TODO: karar — bu aralığın dışı NaN yapılır, Pipeline medyanla doldurur", "# KARAR: bu aralığın dışı (6 satır) NaN yapılır, Pipeline medyanla doldurur")
rep(14, "# TODO: karar — ScheduledDay > AppointmentDay satırları silinsin mi", "# KARAR: 5 satır randevu alınmadan önceki güne yazılmış → silinir")
rep(16, "# TODO: karar (SEÇİLDİ: 100; 100'den az görülen 7 mahalle tek 'seyrek' sütununda; PR-AUC değişmiyor) — ör. 300 yazılırsa 300'den az görülen mahalleler tek \"seyrek\" sütununda toplanır",
        "# KARAR: 100 — 100'den az görülen 7 mahalle tek 'seyrek' sütununda toplanır; PR-AUC değişmiyor")
rep(19, "# TODO: eşik kararı", "# KARAR: 7 gün (bekleme süresinin medyanı civarı)")
rep(19, "# TODO: eşik taraması — çok düşükse binlerce kural, çok yüksekse hiç", "# KARAR: 0,02 — 8 anlamlı kural çıkıyor; çok düşükse binlerce kural, çok yüksekse hiç")
rep(21, "# TODO: karar — derinlik arttıkça başarı artar, okunabilirlik düşer (ödünleşimi sayıyla yazın)", "# KARAR: 5 — derinlik 3→5'te PR-AUC +0,017; 5→8'de yalnız +0,005 ama yaprak 32→206 (okunabilirlik düşer)")
rep(30, "# TODO: karar + gerekçe — bir boş slotun bedeli", "# KARAR: 1 — bir boş slotun bedeli (birim)")
rep(30, "# TODO: karar + gerekçe — yer bulamayan bir hastanın bedeli. SEÇİLDİ: c₂ = 2·c₁ (sağlık hizmeti alamama mağduriyeti boş slottan pahalı; duyarlılık SONUCLAR.md'de)",
        "# KARAR: c₂ = 2·c₁ — yer bulamayan hasta boş slottan daha pahalı (sağlık hizmeti alamama); duyarlılık SONUCLAR.md'de")
rep(36, "# TODO: karar (SEÇİLDİ: 100; 50 randevuda gelmeme oranının şans std'si ≈ 0,057, 100'de ≈ 0,040) — bundan az randevusu olan mahalle profili güvenilmez, dışarıda bırakılır",
        "# KARAR: 100 — bundan az randevusu olan mahalle profili güvenilmez, dışarıda kalır (50 randevuda şans std'si ≈ 0,057, 100'de ≈ 0,040)")
rep(37, "# TODO: karar (SEÇİLDİ: 2 — en yüksek siluet; yine de siluet < 0,30: ayrışma zayıf) — dirsek ve siluet grafiklerine göre; gerekçesini yazın",
        "# KARAR: 2 — en yüksek siluet (0,289); yine de < 0,30: ayrışma zayıf")
rep(40, "# TODO: karar — beklenen aykırı oranı; eşik neye göre?", "# KARAR: 0,01 — keşif amaçlı; işaretlenen satır oranı bu değerle belirlenir (885 satır)")
rep(43, "# TODO: grup onayı — seçilen politika modelsiz olduğu için burada karşılaştırma için en iyi lojistik eşik (0,28) kullanıldı",
        "# KARAR: seçilen politika modelsiz; bu satır modelli alternatifin (lojistik, en iyi eşik 0,28) grup hatalarını karşılaştırır")

nbformat.write(nb, sys.argv[1])
left = [(i, c.cell_type) for i, c in enumerate(nb.cells) if "TODO" in c.source]
print("kalan TODO hücreleri:", left)

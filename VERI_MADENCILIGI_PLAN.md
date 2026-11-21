# BSM 429 Veri Madenciliği — Dönem Projesi Çalışma Planı (b1)

Kaynak: `PROJE-yonerge-ve-katalog.pdf` (Yönerge + 12 projelik katalog, 32 sayfa, 13.10.2026 tarihli).
Yan kaynak: `büyük veri.pdf` ve `BUYUK-VERI-PLAN.md` (BSM 461, aynı dönem — takvim çakışması).
İlk plan: 01.11.2026. **Bu sürüm: 21.11.2026 — onay geldi, grup üç kişi, kalan süreye göre yeniden kuruldu.**

---

## 0. Durum — 21 Kasım 2026, 9. haftanın sonu

### Kesinleşenler
| | |
|---|---|
| Proje × varyant | **b · Hastane randevu no-show tahmini — b1 (Aşırı rezervasyon)** — asistan atamasıyla onaylı |
| Veri | Kaggle – Medical Appointment No Shows, `KaggleV2-May-2016.csv`, 110.527 veri satırı × 14 sütun (dosyada başlık + boş son satırla 110.529 satır görünür) |
| Hedef sütun | `No-show` (Yes / No), gelmeyen oranı %20,2 |
| Grup | Aghakhan Aghayev (G231210556) · Baran Yeşilyurt (G231210078) · Hakan Efe Tüysüz (B231210098) |
| Teslim | 13. hafta: **14–18 Aralık 2026**, ders gününde — PDF + .ipynb + .pbix + 10 dk sunum |
| Çakışma | Büyük veri (BSM 461) teslimi **11 Aralık Cuma 23.59**, yani bir hafta önce |

### Kalan süre

| Hafta | Tarih | Veri madenciliğinde ne olacak |
|---|---|---|
| H10 | 23–27 Kasım | Kurulum + Adım 1–4 (üç kişi paralel) |
| H11 | 30 Kasım – 4 Aralık | Adım 5–8 + varyant çözümü — **defter Cuma biter** |
| H12 | 7–11 Aralık | Yalnız rapor birleştirme ve çapraz okuma; kod yok (büyük veri haftası) |
| H13 | 14–18 Aralık | Prova + **teslim + sunum** |

Üç çalışma haftası var. On adım bu sürede ancak üç kişi **aynı anda farklı adımlarda** çalışırsa biter;
"önce biri yapsın, sonra öbürü devam etsin" düzeni yetmez. İş bölümü Bölüm 5'te.

### Pazartesi (23 Kasım) bitmesi gerekenler
1. Üç kişi de veriyi indirdi; `df.shape` çıktısı `(110527, 14)` olarak doğrulandı.
2. Ortak Drive klasörü açıldı; **`BSM429_b1_noshow_defter.ipynb`** (bu klasörde hazır iskelet) Drive'a yüklenip Colab'da açıldı, üçü de düzenleyebiliyor.
3. Defterdeki `VERI_YOLU` Drive yoluna çevrildi; Adım 0 ve Adım 2'nin kod hücreleri gerçek veriyle çalıştırıldı.
4. İş bölümü (Bölüm 5) konuşuldu ve kabul edildi; isim değiştirdiyseniz bu dosyayı güncelleyin.
5. Asistanın atama mesajı Drive'a kopyalandı (onay kanıtı).

### Defter iskeleti — `BSM429_b1_noshow_defter.ipynb` (21.11.2026)
- 10 adım başlık olarak hazır; her adımın altında 📝 Karar / Gerekçe hücresi ve `TODO` işaretleri var. Teslimden önce `TODO` araması sıfır sonuç vermeli.
- Sızıntısız kurulum hazır: satır bazlı türetme → **bölme** → `ColumnTransformer` + `Pipeline` (doldurma/ölçekleme/one-hot yalnız eğitim katında). Bu sırayı bozmayın.
- b1'in üç yolu (sabit oran · eşik kaydırma · sınıf ağırlığı) tek `karar_tablosu` olarak kodlanmış; `MALIYET_BOS_SLOT` / `MALIYET_YER_BULAMAYAN` grubun kararıdır.
- Kod, gerçek veriyle değil 3.000 satırlık sahte veriyle sınandı (bu makinede veri yok); gerçek veride ilk koşuda çıkan sayılar plana işlenir.

### Gerçek veri ilk koşu — 21.11.2026
Defter gerçek veriyle (Python 3.14.3, sklearn 1.9.1, `RASTGELE = 42`) **25/25 kod hücresi hatasız** koştu (≈ 38 sn). Ayrıntı, tüm tablolar ve karar önerileri: `SONUCLAR.md`. Ana sayılar:
1. **Hedef oranı:** 110.527 satır, gelmeyen **%20,19** (22.319 Yes); türetme sonrası 110.522 satır (5 negatif-bekleme silindi, 6 `Age` NaN).
2. **Test boyutu:** 22.105 satır (eğitim 88.417), iki yanda gelmeyen oranı 0,2019; 27 randevu günü.
3. **En iyi model:** PR-AUC'de **karar ağacı (derinlik 5) 0,3354**, lojistik 0,3067 (taban 0,2019); CV PR-AUC 0,342 ± 0,005 / 0,307 ± 0,005. Eşik 0,50'de F1 ≈ 0 (ağaç 0,005, lojistik 0,032) — model neredeyse hiç "gelmeyecek" demiyor; ağırlıklı (balanced) hâlde F1 0,443 / 0,405.
4. **Karar tablosu ilk satırı:** yol 1 · sabit oran 10→13 → maliyet **636** (taban 4.463). En iyi yol 2: lojistik eşik 0,30 → 1.668; en iyi yol 3: lojistik ağırlıklı eşik 0,60 → 1.292. Ek deneyde (SONUCLAR.md) 4 tohumda ilk satır 636–695; r = 1,25 → 346, `Σp` politikası → 311–524.
5. **Siluet (mahalle kümeleri, 76 mahalle):** k = 2 → 0,286 (en yüksek), k = 3 → 0,250; hepsi < 0,30 → ayrık segment zayıf.

**2. koşu (aynı gün, kararlar uygulandıktan sonra):** c₂ = 2·c₁, `Scholarship` modelden çıkarıldı, `MAHALLE_MIN_SIKLIK` 100, ince eşik ızgarası, karar tablosuna "eğitimden türetilen oran" ve "Σp" satırları, `MIN_RANDEVU` 100, `K_SECILEN` 2. Güncel karar tablosu ilk satırı: **yol 2 · Σp · ağaç → 478** (taban 4.463; 4 tohumda 448–520), eğitimden türetilen oran 517–613; siluet k = 2 → 0,289 (74 mahalle). Güncel tüm sayılar: `SONUCLAR.md` → "GÜNCEL KOŞU". Yukarıdaki 1–5 maddeleri ilk koşunun sayılarıdır.

**Güncelleme (aynı gün, akşam):** 57 `TODO`'nun hepsi `TASLAK_METINLER.md`'deki onaylı metinlerle dolduruldu, kod yorumları `# KARAR:` oldu; defter yeniden hatasız koştu, `TODO` araması sıfır. **Kalan tek açık iş:** "Grup içi iş bölümü" tablosunda Aghakhan ve Hakan Efe satırları (gerçek katkıya göre yazılacak) ve yapay zekâ beyanının doğrulanması.
(Eski not, kayıt için:) defterdeki 57 `TODO` işareti (karar/gerekçe/iş bölümü/YZ beyanı hücreleri). `SONUCLAR.md` → "Karar önerileri" her biri için sayıya dayalı öneri içeriyor; onaylanmadı. Power BI çıktıları `pbi/` altında hazır.

---

## 1. Projenin iskeleti (yönergeden damıtıldı)

### 1.1 Ağırlık ve teslim
- Yıl içi notunun %50'si (ara sınavla eşit).
- Tek teslim, ara teslim yok. Paket: **PDF rapor + .ipynb (Colab, çalışır hâlde, bağlantısıyla) + .pbix (Power BI) + 10 dk sunum.**
- Raporun sonuna: grup içi iş bölümü notu + yapay zekâ kullanım beyanı.
- Sunumda her üye kendi bölümünü anlatır; rastgele bir hücre gösterilip açıklaması istenir. **Açıklanamayan çıktı puanlanmaz.**

### 1.2 Puanlama (100)

| Ölçüt | Puan | Ne demek |
|---|---|---|
| Problem tanımı + veri anlayışı | 10 | Adım 1–2 |
| Ön işleme kararlarının **gerekçesi** | 20 | "medyanla doldurdum" değil, "çünkü sütun çarpık" |
| Model çeşitliliği + 🛠 varyant çözüm yollarının karşılaştırması | 20 | b1'in üç yolu, tek tabloda, taban çizgisiyle |
| 🔴 Değerlendirme doğruluğu: doğru ölçüt, **sızıntısız** kurulum | 25 | En ağır kalem |
| Yorum, sınırların dürüst bildirimi, etik | 15 | "neye güvenmiyorum" bölümü zorunlu |
| Rapor ve sunum kalitesi | 10 | |

**%99 doğruluk gösteren sızıntılı kurulum, %78 gösteren dürüst kurulumdan az puan alır.**
Düşük başarı puan düşürmez; açıklanamayan veya sızıntılı başarı düşürür.

### 1.3 On adım (hepsi zorunlu, varyant bunlara eklenir)

| # | Adım | Ders | Asgari içerik |
|---|---|---|---|
| 1 | İş problemi ve başarı ölçütü | H1 | Yarım sayfa: hangi **karar**, hangi sayı/eşik, hangi kısıtlar ("kısıt yok" kabul edilmez) |
| 2 | Veri anlayışı | H2 | Veri sözlüğü (her sütun: ne ölçer, birim, ölçek türü, eksik işareti) · EDA (≥4 görsel, beş sayı özeti, aykırı tarama) · veri kalitesi 6 boyut |
| 3 | Ön işleme | H3 | Eksik envanteri (sayı, oran, kılık) · her sütun için karar + gerekçe · aykırı kararı · ölçekleme/kodlama gerekçesi · 🔴 **sızıntı önlemi: hangi adım bölmeden önce, hangisi sonra** |
| 4 | Bir denetimsiz analiz | H4–H5 | Birliktelik kuralı (destek/güven/lift) **veya** OLAP küpü / pivot özeti |
| 5 | Sınıflandırma | H6–H8 | ≥2 model, seçim gerekçeli; **en az biri açıklanabilir** (ağaç kuralı / katsayı insan diline çevrilir) |
| 6 | Değerlendirme | H9 | Karışıklık matrisi · 🔴 ölçüt seçimi + gerekçe (hangi hata daha pahalı?) · k-katlı CV · ROC · model karşılaştırması |
| 7 | Kümeleme | H10–H11 | Küme sayısı gerekçesi (dirsek/siluet) · her küme **tek cümleyle** profil ("Küme 2" yasak) · ayrışmıyorsa bunu yazmak puan getirir |
| 8 | Anomali tespiti | H11 | Veri uygunsa uygula; değilse **gerekçeli "uygulamadım"** (tam puan) |
| 9 | Etik ve mahremiyet | H13 | Katalogdaki b etik paragrafından başla: sosyal yardım sütunu ve adalet |
| 10 | Sunum | H13 | 10 dk · bulgular · sınırlar · 🔴 **"neye güvenmiyorum"** (puanlanır, boş bırakılamaz) |

8b (metin madenciliği) bu projede yok.

### 1.4 Kırmızı çizgiler
- Ölçekleyiciyi / doldurucuyu **bölmeden önce** uydurmak → veri sızıntısı, en ağır kayıp. Yapay zekâ ajanlarının en sık hatası budur; üretilen kodu bu gözle oku.
- Hedeften veya randevu sonrasından türeyen sütunu modele koymak → sahte %99.
- Doğruluğu tek ölçüt olarak raporlamak (hedef %20 / %80 dengesiz; "herkes gelir" demek %79,8 doğruluk alır).
- Varyantın sorununu gösterip 🛠 çözüm yollarını denememek.
- SVM / yapay sinir ağı serbest ama derste anlatılmıyor; **anlatamadığın model puanlanmaz** — kaçın.

---

## 2. Varyant b1 ne istiyor

**Soru:** Model "gelmeyecek" diyor; ama karar bu değil. Karar: **aynı saate kaç fazla randevu verilir?**
Yanlış tahminin maliyeti iki yönlü: fazla verirsen hasta yer bulamaz, az verirsen slot boşa gider.

### 🛠 Üç çözüm yolu — üçü de aynı test kümesinde, tek tabloda
1. **Aşırı rezervasyon oranı denemesi:** test kümesinde her gün (mümkünse gün × saat) için "10 yerine 11 / 12 / 13 randevu verseydik" politikası; gerçekte kaç hasta geldiğine bakıp **boşa giden randevu** ve **yer bulamayan hasta** sayısı.
2. **Karar eşiğini kaydırma:** "gelmeyecek" demek için gereken olasılık sınırı 0,50'den aşağı/yukarı (en az 0,30 · 0,40 · 0,50 · 0,60 · 0,70).
3. **Sınıf ağırlığı:** `class_weight='balanced'` ile yeniden eğitim (modeli değiştirir; eşik değiştirmez — ikisi ayrı yol).

**Karşılaştırma ölçüsü:** her seçenek için boşa giden randevu + yer bulamayan hasta = **toplam maliyet**. En düşük hangisi?

### 📎 Ek çıktı (teslim paketinin parçası)
**Karar tablosu:** denenen her aşırı rezervasyon oranı × (boşa giden randevu, yer bulamayan hasta, toplam maliyet).
Seçilen oran bu tabloyla savunulur. Eşik ve sınıf ağırlığı satırları da aynı tabloya girer.

### 🔎 Katalogun b için zorunlu kıldığı sorular (raporda cevaplanır)
- Hangi sütunlar randevudan **sonra** oluşuyor? (`ScheduledDay` > `AppointmentDay` olan satırlar; randevu gününden türetilen alanlar.) Bunların modelde ne işi var?
- Hedef oranı %20,2 — bu oran ölçüt seçimini nasıl değiştiriyor?
- Her kategorik sütunda kaç farklı değer var? `Neighbourhood` = 81 → kodlama kararı **sayıya bakarak** verilir.

### Veriye özgü bilinen tuzaklar (Adım 3'ün malzemesi)
- Sütun adlarında yazım hatası: `Hipertension`, `Handcap` — sözlüğe aynen, raporda not.
- `Age`: −1 değerli satır ve 115 yaşındakiler; karar ver, gerekçele.
- `Handcap` 0–4 arası sayı (kaç engel), ikili değil.
- `PatientId` ondalıklı görünür; aynı hasta birden çok randevuda — hasta bazlı sızıntı için bölmeyi hasta kimliğine göre yapmayı tartış.
- `SMS_received` rastgele dağıtılmamış (yalnız bekleme süresi uzun olanlara gönderilmiş) — nedensellik iddia edilmez.
- Veri tek şehir (Vitória, Brezilya), Nisan–Haziran 2016.

---

## 3. Haftalık plan (H10 → H13)

Üye kodları Bölüm 5'teki iş bölümünden: **Ü1 = Aghakhan · Ü2 = Baran · Ü3 = Hakan Efe** (öneri; aranızda değiştirin, dosyayı güncelleyin).

### H10 · 23–27 Kasım — Kurulum + Adım 1–4, üç koldan
- [ ] **Pazartesi, hepsi:** Bölüm 0'daki beş madde.
- [ ] **Ü1 — Adım 1:** karar (slot başına fazla randevu sayısı), ölçüt (toplam maliyet = boşa giden + yer bulamayan; eşik: taban politikadan düşük olmalı), kısıtlar (poliklinik kapasitesi, hasta mağduriyeti, KVKK/sağlık verisi, 3 hafta süre, yalnız 2016 verisi).
- [ ] **Ü1 — Adım 2:** 14 sütunluk veri sözlüğü (ne ölçer, birim, ölçek türü, eksik işareti) · EDA ≥4 görsel (hedef oranı, yaş dağılımı, bekleme günü × no-show, mahalle × no-show) · beş sayı özeti · aykırı taraması · 6 boyutlu kalite tablosu.
- [ ] **Ü2 — Adım 3:** eksik envanteri (sayı, oran, kılık: boş / 0 / −1 / nöbetçi) · her sütun için karar + gerekçe tablosu · türetilen öznitelikler (bekleme günü, randevu haftanın günü, kayıt saati) ve her biri için "randevudan önce bilinebilir mi?" tek cümle · `Neighbourhood` kodlama kararı (81 değere bakarak) · ölçekleme kararı dağılıma bakarak · **stratified `train_test_split` ilk veri dokunuşu, sonra `Pipeline` + `ColumnTransformer`** · sızıntı sırası şeması (rapora çizilecek).
- [ ] **Ü3 — Adım 4:** `mlxtend` apriori ile kategorik sütunlarda birliktelik kuralı (`Scholarship`, `Hipertension`, `Diabetes`, `Alcoholism`, `Handcap`, `SMS_received`, `No-show`; destek/güven/lift) **veya** Power BI pivot (mahalle × haftanın günü × SMS × no-show). Birini seç, seçimi gerekçele.
- [ ] **Ü3 — Power BI:** ham CSV bağlandı, tarih tablosu kuruldu, sayfa 1 (veri anlayışı panosu).
- [ ] **Cuma:** Bölüm 1–4 raporda yazılı; Ü2'nin bölünmüş veri çerçevesi ve pipeline'ı defterde hazır (H11'de hepsi bunu kullanacak).

### H11 · 30 Kasım – 4 Aralık — Adım 5–8 + varyant (notun %45'i bu hafta)
- [ ] **Ü2 — Adım 5 (Pzt–Salı):** karar ağacı (`max_depth` sınırlı, açıklanabilir) + lojistik regresyon; isteğe bağlı rastgele orman. Seçim gerekçesi: tablo verisi, dengesiz hedef, açıklanabilirlik şartı. Taban çizgisi "herkes gelir" (%79,8) tüm tabloların ilk satırı. Ağaçtan bir kural insan dilinde: "bekleme günü > X ve SMS yoksa model gelmeyecek diyor, çünkü…".
- [ ] **Ü2 — Adım 6 (Çar–Per):** karışıklık matrisi · duyarlılık / kesinlik / F1 / PR-AUC · **neden doğruluk değil** paragrafı · hangi hata pahalı · 5-katlı stratified CV · ROC · modeller aynı bölmede karşılaştırıldı.
- [x] **Ü2 — 🛠 yol 2 ve 3:** eşik taraması (0,30–0,70) ve `class_weight='balanced'`; test kümesi olasılıkları Ü1'e verilir. *(Kod ve sayılar defterde: `In[19]`, `In[20]`, `In[21]`; yorum/gerekçe hâlâ grupta.)*
- [ ] **Ü1 — 🛠 yol 1 + 📎 Karar tablosu:** test kümesinde gün (× saat) bazında aşırı rezervasyon simülasyonu 10→11/12/13; boşa giden + yer bulamayan; eşik ve ağırlık satırlarıyla **tek tablo**; seçilen oran ve gerekçe.
- [ ] **Ü3 — Adım 7:** mahalle profili (81 satır: no-show oranı, yaş ortalaması, SMS oranı, sosyal yardım oranı, randevu sayısı) → k-means; dirsek + siluet; her küme tek cümle + önerilen müdahale (ek hatırlatma hangi mahalleye?). Ayrışmıyorsa bunu yaz; 81 nokta için siluetin ne kadar güvenilir olduğunu tartış.
- [ ] **Ü3 — Adım 8:** ya uygula (`IsolationForest` ile `Age` / bekleme günü / hasta başına randevu sayısı; bulgular hata mı keşif mi) ya da gerekçeli uygulamama (aranan aykırılık ne, veride karşılığı var mı, eşik neye göre).
- [ ] **Ü3 — Power BI:** sayfa 2 (pivot / OLAP), sayfa 3 (karar tablosu + mahalle kümeleri).
- [ ] **Cuma 4 Aralık:** defter baştan sona **Runtime → Run all** ile hatasız; Bölüm 5–8 + varyant raporda. **Defter burada biter, sonra koda dokunulmaz.**

### H12 · 7–11 Aralık — Büyük veri teslim haftası; veri madenciliğinde yalnız masa başı iş
- [ ] **Ü3 — Adım 9:** sosyal yardım + mahalle = "güvenilmez hasta" damgası riski; grup bazlı hata oranı tablosu (sosyal yardım alan / almayan); "model bir planlama aracıdır, hastayı reddetme aracı değildir" cümlesi; sağlık verisi özel nitelikli kişisel veri.
- [ ] **Ü1 — Rapor birleştirme:** 10 adım sırasıyla, varyant bölümü, 📎 karar tablosu, iş bölümü notu, YZ beyanı (hangi aşamada, ne için), **"neye güvenmiyorum"** (taslak aşağıda).
- [ ] **Çapraz okuma:** Ü2, Ü3'ün hücrelerini; Ü3, Ü2'nin hücrelerini yalnız şu gözle okur: *bölmeden önce veriye dokunan satır var mı? hedeften türeyen sütun var mı?*
- [ ] Kod yazılmaz. 11 Aralık büyük veri teslimi.

### H13 · 14–18 Aralık — Prova + teslim + sunum
- [ ] **Pazartesi prova:** 10 dk dağılımı — problem (1) · veri ve ön işleme kararları (2) · modeller + karar tablosu (4) · kümeler (1) · sınırlar + neye güvenmiyorum (2). Her üye kendi bölümü; rastgele hücre sorusu için her üye **diğerlerinin** hücrelerini de açıklayabilmeli.
- [ ] Teslim: PDF + .ipynb (Colab bağlantısı "bağlantıya sahip herkes görüntüleyebilir") + .pbix + atama mesajının kopyası.

### "Neye güvenmiyorum" — taslak maddeler (H12'de yazılır)
- Simülasyon geçmiş veriyle yapıldı; politika uygulanınca hasta davranışı değişebilir (gelmeyen oranı düşerse fazla randevu yer bulamayan hasta üretir).
- Test kümesinde gün × saat hücrelerindeki sayılar küçük; toplam maliyet oynak — birkaç farklı bölmede tekrar edip aralık ver.
- `SMS_received` rastgele dağıtılmamış; SMS etkisi gibi görünen şey bekleme süresi etkisi olabilir.
- Tek şehir, üç ay, 2016 — başka hastaneye taşınmaz.
- Mahalle kümeleri 81 nokta üzerinde; siluet düşükse kümeler bulgu değil.

---

## 4. Teslimden önce 10 soru (sızıntı ve rubrik denetimi)

1. `train_test_split` koddaki **ilk** veri dokunuşu mu? Impute / scale / encode hepsi ondan sonra mı?
2. Ön işleme bir `Pipeline` içinde mi, yoksa elle `fit_transform` tüm veriye mi uygulanmış?
3. Hedeften veya randevu sonrasından türeyen sütun öznitelik listesinde var mı?
4. Ölçüt doğruluk mu? Hangi hata pahalı — yazıldı mı?
5. b1'in üç yolu da denendi mi, **aynı test kümesinde** mi, **tek tabloda** mı, "herkes gelir" taban çizgisi dahil mi?
6. 📎 Karar tablosu pakette mi, seçilen oran onunla savunuldu mu?
7. Her küme tek cümleyle tarif edildi mi? Küme sayısı gerekçeli mi?
8. Adım 8 ya uygulandı ya gerekçeli reddedildi mi?
9. Açıklanabilir modelden en az bir kural insan diline çevrildi mi?
10. "Neye güvenmiyorum" dolu mu? İş bölümü notu ve YZ beyanı var mı?

---

## 5. İş bölümü (öneri — aranızda değiştirin)

| Üye | Birincil sorumluluk | Sunumda anlattığı |
|---|---|---|
| **Ü1 · Aghakhan Aghayev** | Adım 1–2 · 🛠 yol 1 (aşırı rezervasyon simülasyonu) + 📎 karar tablosu · rapor birleştirme | Problem, veri, karar tablosu |
| **Ü2 · Baran Yeşilyurt** | Adım 3 (ön işleme + pipeline + sızıntı şeması) · Adım 5–6 · 🛠 yol 2–3 | Ön işleme kararları, modeller, değerlendirme |
| **Ü3 · Hakan Efe Tüysüz** | Adım 4 · 7 · 8 · 9 · Power BI (.pbix) | Birliktelik/pivot, kümeler, etik, pano |

Yük dengesi: Ü2'nin payı rubriğin en ağır iki kalemi (20 + 25 puan); Ü1 ve Ü3'ün H11 işleri Ü2'nin pipeline'ına bağlı,
o yüzden Ü2'nin Adım 3'ü **H10 Cuma'ya kadar** bitmiş olmalı. Her üye diğerlerinin hücrelerini okumuş olmalı.

---

## 6. Büyük veri projesiyle ortak takvim

İki teslim arasında bir hafta var. Tek çıkış: veri madenciliği defterini **4 Aralık'ta kapatmak**.

| Hafta | Veri madenciliği (bu plan) | Büyük veri (`BUYUK-VERI-PLAN.md`) |
|---|---|---|
| H10 · 23–27 Kas | Adım 1–4, üç koldan | Kit, ölçek, Parquet, bölümleme |
| H11 · 30 Kas–4 Ara | Adım 5–8 + varyant, **defter biter** | Spark toplu iş, servis deposu, akış hattı |
| H12 · 7–11 Ara | Yalnız rapor ve çapraz okuma | **Kırılma, rapor, teslim 11 Aralık** |
| H13 · 14–18 Ara | **Teslim + sunum** | Sunum haftası |

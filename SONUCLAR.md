# SONUÇLAR — BSM 429 b1 · kayıt dosyası

> **Nasıl okunur:** GÜNCEL sayılar yalnızca iki bölümdedir: "🆕 10 Aralık 2026" ve "⭐ GÜNCEL KOŞU". "🗄 ARŞİV" başlığından sonraki her şey
> 21.11.2026 **ilk koşunun** kaydıdır; oradaki sayılar, `TODO` ve "grup onayı bekliyor" ifadeleri o günün durumudur ve **güncel değildir**
> (teslim defterlerinde `TODO` kalmadı; kararlar ve gerekçeler dolu). Rapor ve sunum güncel bölümlere dayanır.

> Bu dosyadaki **her sayı** `BSM429_b1_noshow_defter.ipynb` çıktısından ya da aşağıda "ek deney" diye işaretlenen
> betik çıktısından kopyalanmıştır; uydurma sayı yoktur. Hücre göndermeleri defterdeki **`In [N]`** sıra numarasıdır
> (Jupyter/Colab'da hücrenin solunda görünür).
> Ortam: Python 3.14.3 · pandas 3.1.1 · numpy 2.5.5 · scikit-learn 1.9.1 · mlxtend 0.25.0 · `RASTGELE = 42`.
> Karar işaretleri (`TODO`) **silinmedi**; karar grubundur. Bu dosyadaki "ÖNERİ" satırları yalnızca öneridir.

**Ek deneyler** (defterde olmayan, G5 için ayrı betikle çalıştırılan ölçümler) "(ek deney)" etiketiyle işaretlidir. Defter hücreleri aynen
(aynı kod, yalnız tohum/derinlik değiştirilerek) yeniden çalıştırıldı; deftere ve `karar_tablosu.csv`'ye dokunulmadı.

---

# 🆕 10 Aralık 2026 — değerlendirme sonrası eklemeler (defter 31 kod hücresi, hepsi koştu, hata yok)

Yeni defter hücreleri (sayılar defter çıktısından): **3.3b** saat dilimi · **5.3b** derinlik-5 ağacın yaprak kuralları · **7b** newsvendor · **7c** zamana göre karar tablosu · **7d** bölme türüne duyarlılık · **9b** Scholarship dahil/hariç. `karar_tablosu.csv` bu eklemeler yapılırken 49 satırdı; sonra (10 Aralık, dış inceleme düzeltmesi) hücre 7b seçilen newsvendor satırını da tabloya ekleyip CSV'yi yeniden yazdı → **50 satır, ilk satır `SEÇİLEN · newsvendor (o = 0.8066)`: boşa 282 · yer 95 · toplam 472** (pbi kopyasıyla aynı). Defterin diğer hücrelerinin çıktıları değişmedi.

- **Saat:** kayit_saati 6–21, tepe 07:00 (19.213 kayıt), %99,91'i 06:00–19:59 → saatler yerel mesai saati; dizgedeki `Z` yalnız biçim.
- **Apriori:** sonucu yalnız {gelmedi} olan 5 kural (lift 1,786 · 1,587 · 1,455 · 1,366 · 1,180). Eski 1,999 lifti "SMS_received, gelmedi" birleşik sonucundandı.
- **Derinlik-5 ağaç, 32 yaprak:** bekleme ≥ 1 gün, yaş ≤ 44, bekleme > 22 gün, SMS yok → 3.347 hasta, gelmeme %44,2. Aynı gün, yaş ≥ 22, SANTOS DUMONT/SÃO PEDRO/DA PENHA değil → 19.023 hasta, gelmeme %3,1. 0,50 eşiğinde yalnız 3 küçük yaprak (1, 48, 51 hasta) "gelmez" diyor.
- **Newsvendor (c₂ = 1/2/3/5):** 345 / 472 / 524 / 629. Eğitimden oran 345 / 517 / 689 / 1.033; Σp ağaç 311 / 478 / 645 / 979; en iyi sabit 636 / 797 / 803 / 815. Başa baş (r vs 10→12): c₂ ≈ 3,7.
- **Zamana göre bölme (ilk 20 gün eğitim, son 7 gün test; 79.792 / 30.730 satır; gelmeme %20,9 → %18,4):** taban 5.649 · sabit 10→12 527 · eğitimden oran r = 1,264: 1.536 · newsvendor 816 · Σp ağaç 1.194 · Σp lojistik 2.224. 1000 randevuda: 183,8 · 17,1 · 50,0 · 26,6 · 38,9 · 72,4 (rastgele bölmede: eğitimden oran 23,4, Σp ağaç 21,6).
- **PR-AUC (ağaç / lojistik):** rastgele 0,335 / 0,306 · hasta bazlı 0,336 / 0,299 · zamana göre 0,297 / 0,284.
- **Etik (eşik 0,30):** Scholarship dahil → denme 0,131 / 0,214, duyarlılık 0,227 / 0,345, FPR 0,108 / 0,174; hariç → 0,137 / 0,142, 0,234 / 0,236, 0,113 / 0,114. Test PR-AUC 0,3067 → 0,3057.
- **Rapor/sunum:** c₂ cümlesi düzeltildi, bölüm numaraları yönergeye çekildi (b1 = 6b, kümeleme 7, anomali 8, etik 9, sonuç 10).
- **KARAR (10 Aralık, grup): seçilen politika = newsvendor.** K = N × o; o = eğitim günlerinde gelen oranının %66,7'lik (= c₂/(c₁+c₂)) yüzdeliği = **0,8066** → her 10 yere 12,40 randevu. Test (c₂ = 2): boşa **282** + yer bulamayan **95** × 2 = **472** (taban 4.463 → ≈ %89). Defter hücre 7b çıktısı. 4 tohumda (`scripts/tohum_newsvendor.py`): newsvendor **472 / 545 / 557 / 425**, eğitimden oran 517 / 593 / 613 / 517, Σp ağaç 478 / 511 / 520 / 448 (tohum 42 / 1 / 7 / 123). Newsvendor her bölmede eğitimden orandan iyi; Σp ağaçla 2 bölmede iyi, 2'sinde kötü (aralıklar üst üste biner).
- Eğitimden oran (r = 1,253; 517) karşılaştırma olarak kaldı; bırakılma gerekçesi: c₂ ≈ 3,7'de 10→12'ye yenilir, c₂ = 5'te %76,9 (< %80), zaman bölmesinde 1000 randevuda 23,4 → 50,0. Dürüst not: seçim test sonuçları görüldükten sonra yapıldı; kuralın kendisi kuramdan geliyor.

---

# ⭐ GÜNCEL KOŞU — kararlar uygulandıktan sonra (21.11.2026, 2. koşu)

> Aşağıdaki bölümler (Düzeltmeler, 1–13, Karar önerileri, Sızıntı denetimi) **ilk koşunun** (karar öncesi) sayılarıdır ve kayıt olarak durur.
> **Güncel sayılar bu bölümdedir.** Defterin ilk koşu hâli `_yedek/…_karar-oncesi.ipynb`, eski karar tablosu `_yedek/karar_tablosu_…_ilk-kosu.csv`.

**Uygulanan kararlar (grup/kullanıcı onayı, 21.11.2026):**
| Parametre | Eski | **Yeni** |
|---|---|---|
| `MALIYET_YER_BULAMAYAN` (c₂; c₁ = 1) | 1,0 | **2,0** |
| `IKILI` (model öznitelikleri) | `Scholarship` dahil | **`Scholarship` modelden çıkarıldı** (Apriori, pivot, küme profili ve adalet tablosu betimleyici olarak kullanmaya devam eder) |
| `MAHALLE_MIN_SIKLIK` | `None` | **100** |
| Eşik ızgarası | tek liste 0,20–0,70 (0,10 adım) | **yol 2: 0,20–0,40 (0,02 adım) + 0,50/0,60/0,70 · yol 3: 0,50–0,80 (0,05 adım)** |
| Karar tablosuna eklenen satırlar | – | **yol 1 · eğitimden türetilen oran r = 1/(1−0,2019) = 1,253** ve **yol 2 · beklenen gelmeyen Σp (lojistik, ağaç)** |
| `MIN_RANDEVU` / `K_SECILEN` | 50 / 3 | **100 / 2** |

Yol 3 ızgarasını önerdiğimden bir adım (0,70 → 0,80) geniş tuttum: ağırlıklı ağacın en iyi eşiği 0,70'te ilk koşuda kenarda kalmıştı.
Defter yeniden **hatasız** koştu (25/25 hücre, ≈ 40 sn); `TODO` işaretleri duruyor.

**Modeller (In[15], In[20]) — Scholarship çıkarıldıktan sonra değişenler** (ağaç satırları aynı kaldı):
| Model | duyarlılık | kesinlik | F1 | ROC-AUC | PR-AUC | TP | FP | FN | TN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lojistik regresyon | 0,0168 | 0,3606 | 0,0321 | 0,6628 | **0,3057** | 75 | 133 | 4388 | 17509 |
| lojistik (ağırlıklı) | 0,5870 | 0,3112 | 0,4068 | 0,6680 | 0,3061 | 2620 | 5799 | 1843 | 11843 |

**Karar tablosu (In[21]) — c₁ = 1, c₂ = 2, 49 satır; hücre 7b'nin ardından CSV'de seçilen newsvendor satırıyla 50 satır** (`karar_tablosu.csv`, `pbi/karar_tablosu.csv`). Taban: boşa 4.463 · yer 0 · **toplam 4.463**.

| # | Politika | Boşa | Yer bulamayan | Toplam (c₂ = 2) |
|--:|---|---:|---:|---:|
| 0 | yol 2 · beklenen gelmeyen Σp · ağaç | 144 | 167 | **478** |
| 1 | yol 1 · eğitimden türetilen oran r = 1,253 | 173 | 172 | 517 |
| 2 | yol 2 · beklenen gelmeyen Σp · lojistik | 261 | 263 | 787 |
| 3 | yol 1 · sabit oran 10→12 | 785 | 6 | 797 |
| 4 | yol 2 · ağaç · eşik 0,32 (0,34 aynı) | 382 | 287 | 956 |
| 6 | yol 3 · ağaç ağırlıklı · eşik 0,65 | 281 | 377 | 1.035 |
| 7 | yol 1 · sabit oran 10→13 | 0 | 636 | 1.272 |
| 8 | yol 2 · lojistik · eşik 0,28 | 1.000 | 344 | 1.688 |
| 10 | yol 3 · lojistik ağırlıklı · eşik 0,60 | 761 | 566 | 1.893 |
| 14 | yol 1 · sabit oran 10→11 | 2.451 | 0 | 2.451 |
| 35 | **taban: fazla randevu yok** | 4.463 | 0 | **4.463** |

**Tohum duyarlılığı (bölme + model tohumu 42 / 1 / 7 / 123; hepsinde test 22.105 satır, taban 4.463; c₂ = 2):**
| Tohum | İlk satır (en düşük) | Yol 1 en iyi sabit | Yol 1 eğitimden r | Yol 2 Σp (ağaç) | Yol 2 eşik (lojistik / ağaç) | Yol 3 en iyi |
|---:|---|---:|---:|---:|---|---:|
| 42 | Σp ağaç **478** | 797 (10→12) | 517 | 478 | 1.688 / 956 | 1.035 (ağaç ağırlıklı 0,65) |
| 1 | Σp ağaç **511** | 779 | 593 | 511 | 1.683 / 787 | 1.826 |
| 7 | Σp ağaç **520** | 786 | 613 | 520 | 1.580 / 1.503 | 1.469 |
| 123 | Σp ağaç **448** | 780 | 517 | 448 | 1.691 / 832 | 1.170 |

- **İlk satır dört tohumda da aynı politika (Σp ağaç): maliyet aralığı 448 – 520** (taban 4.463 → ≈ %88 – 90 azalma).
- Eğitimden türetilen oran 517 – 613, sabit 10→12 779 – 797. **Σp ile eğitimden r arasındaki fark (≈ 40 – 100) tohum oynaklığı mertebesinde; model sabit orana göre sınırlı katkı veriyor.** Eşik yolları (yol 2) hâlâ en oynak: ağaç eşiği 787 – 1.503 arasında, ağırlıklı yol 1.035 – 1.826.
- c₂ = 2 altında 10→13 artık kazanan değil (1.272); sabit orandan 10→12 (797) daha iyi, ama ikisi de 1,25'i (10→12,5) kaçırıyor.

**Kümeleme (In[22], In[23]) — MIN_RANDEVU = 100, k = 2:** kümelenen mahalle **74**; siluet **{2: 0,289 · 3: 0,249 · 4: 0,229 · 5: 0,213 · 6: 0,224 · 7: 0,235 · 8: 0,216}** → k = 2 en yüksek, hepsi < 0,30 (zayıf yapı).
| Küme | Mahalle | Randevu | Gelmeme oranı | Yaş ort. | SMS oranı | Sosyal yardım | Bekleme ort. |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 43 | 55.140 | 0,205 | 34,7 | 0,306 | 0,141 | 7,9 |
| 1 | 31 | 33.093 | 0,195 | 41,3 | 0,363 | 0,042 | 12,1 |

**Adalet tablosu (In[25]) — açık uyarı:** hücre hâlâ `SECILEN_ESIK = 0,50` kullanıyor; bu eşikte model neredeyse hiç "gelmeyecek" demiyor (`Scholarship` 0 → 0,010 · 1 → 0,005) ve tablo anlamsız. Politika seçilince `SECILEN_P` / `SECILEN_ESIK` ona göre güncellenmeli (şu an bekleyen karar; aşağıda). `Scholarship` modelden çıkarıldığı için model artık sosyal yardım durumunu görmüyor; ilk koşuda eşik 0,30'da bu çıkarmanın farkı kapattığı ölçülmüştü (denme 0,142 vs 0,137).

**SEÇİLEN POLİTİKA (kullanıcı kararı, 21.11.2026): yol 1 · eğitimden türetilen oran (r = 1,253).** Gerekçe: en basit, test verisine bakmadan hesaplanıyor, hasta bazında tahmin yapmıyor (adalet riski yok); maliyeti 517 – 613, en iyi model politikasından (Σp ağaç, 448 – 520) yalnız ≈ 40 – 100 geride (tohum oynaklığı mertebesinde).

**Adalet hücresi güncellendi** (`In[25]`, lojistik, eşik 0,28 — karşılaştırma için modelli alternatif; `Scholarship` modelde yok): `Scholarship` 0 → "gelmeyecek" denme 0,171, duyarlılık 0,287, FPR 0,142 · `Scholarship` 1 → 0,186 / 0,301 / 0,151. Gender: F 0,176 / 0,294 / 0,147 · M 0,165 / 0,280 / 0,135. **Gruplar arası fark küçük** (ilk koşuda sosyal yardım dahilken denme 0,214 vs 0,131'di).

**Bekleyen:** `TODO` metinleri (grup/kullanıcı yazacak).

---

# 🗄 ARŞİV — 21.11.2026 ilk koşu (karar öncesi; GÜNCEL DEĞİL)

> Bu satırdan sonrası tarihsel kayıttır. Sayılar o günkü koşuya aittir (c₂ = 1, `Scholarship` modelde, `karar_tablosu.csv` 28 satır); `TODO` ve
> "bekleyen" ifadeleri çözülmüştür. Güncel durum için yukarıdaki "🆕 10 Aralık" ve "⭐ GÜNCEL KOŞU" bölümlerine bakın.

## Düzeltmeler (G3)

- Defter gerçek veriyle **baştan sona hatasız** çalıştı: 25/25 kod hücresinde çıktı var, hiçbirinde traceback yok; toplam süre ≈ 38 sn (`n_jobs=-1` kalabildi). **Defter kodunda hiçbir değişiklik yapılmadı.**
- Yürütmeden önce `jupyter` için `python3` çekirdeği `.venv`'e bağlandı (`ipykernel install --user --name python3`). Defteri etkilemez.
- Konsolda görünen ama sonucu etkilemeyen iki uyarı: (a) Windows'ta zmq `Proactor event loop` uyarısı, (b) çıkışta joblib `resource_tracker` `KeyError` izi (kapanışta geçici klasör temizliği). Çıktıda hata yok, defter yazıldı (`Writing 458596 bytes`).
- Kendi ek betiğimde bir hata oldu ve düzeltildi: kümeleme hücresi `plt.show()` içerdiği için not defteri dışında çalıştırılınca grafik penceresi açılıp bekledi; `MPLBACKEND=Agg` ile yeniden çalıştırıldı. Defter etkilenmedi.
- Dikkat (Colab): pandas 3.x'te metin sütunları `str` dtype'ıdır (`In[3]` çıktısı). Colab'ın pandas sürümü farklıysa küçük görünüm farkları olabilir; sayılar değişmemeli.

---

## 1 · Veri (In[2], In[3])

- Şekil: **110.527 × 14** (beklenen ile aynı). Sütunlar tam olarak beklenen 14 ad.
- Hedef `No-show`: **No = 88.208 (0,7981) · Yes = 22.319 (0,2019)**.
- `nunique` (In[3]):

| Sütun | Farklı değer | | Sütun | Farklı değer |
|---|---:|---|---|---:|
| PatientId | 62.299 | | Alcoholism | 2 |
| AppointmentID | 110.527 | | Handcap | **5** |
| Gender | 2 | | SMS_received | 2 |
| ScheduledDay | 103.549 | | No-show | 2 |
| AppointmentDay | 27 | | Neighbourhood | **81** |
| Age | 104 | | Scholarship / Hipertension / Diabetes | 2 / 2 / 2 |

- Beş sayı özeti (In[4]): `Age` min −1 · Q1 18 · medyan 37 · Q3 55 · max 115; `bekleme_gunu` min −6 · Q1 0 · medyan 4 · Q3 15 · max 179; `Handcap` 0 · 0 · 0 · 0 · 4.
- `Handcap` değer dağılımı: {0: 108.286, 1: 2.042, 2: 183, 3: 13, 4: 3} → ikili değil.

## 2 · Aykırı / eksik (In[6], In[7])

| Bulgu | Sayı |
|---|---:|
| `Age < 0` | **1** (değer −1) |
| `Age > 100` | **7** (değerler 102 ve 115) |
| (ek deney) `Age ≥ 110` | 5 (hepsi 115) · `Age` 100–109: 2 · `Age == 0`: 3.539 |
| `bekleme_gunu < 0` | **5** (değerler −1 ×4, −6 ×1; **beşinin de `No-show` = Yes**, ek deney) |
| `bekleme_gunu > 90` | 217 |
| (ek deney) `bekleme_gunu > 30` | 10.378 (türetme sonrası veri) |
| Yinelenen satır | **0** |
| `AppointmentID` benzersiz mi | Evet |
| Hasta başına en çok randevu | **88** · tek randevulu hasta oranı 0,609 |

**Eksik envanteri (In[7])** — boş (NaN) hücre **hiçbir sütunda yok**; boş metin yok. Kılık değiştirmiş eksik: yalnız `Age = −1` (1 satır).

| Sütun | NaN | −1 | 0 | Sütun | NaN | −1 | 0 |
|---|---:|---:|---:|---|---:|---:|---:|
| Age | 0 | 1 | 3.539 | Alcoholism | 0 | 0 | 107.167 |
| Scholarship | 0 | 0 | 99.666 | Handcap | 0 | 0 | 108.286 |
| Hipertension | 0 | 0 | 88.726 | SMS_received | 0 | 0 | 75.045 |
| Diabetes | 0 | 0 | 102.584 | (diğer sütunlar) | 0 | 0 | – |

## 3 · Türetme sonrası (In[8])

`ozellik_turet(ham)`: **(110.522, 18)** · **silinen satır: 5** (negatif bekleme) · **`Age` NaN: 6** (1 satır −1 + 5 satır 115 yaş; `YAS_ALT, YAS_UST = 0, 110`).

## 4 · Bölme (In[9])

- Eğitim: **88.417 × 12**, gelmeyen oranı **0,2019** (80 %)
- Test: **22.105 × 12**, gelmeyen oranı **0,2019** (20 %) — katmanlı bölme iki tarafta oranı korudu.

## 5 · Pivot ve Apriori (eğitim kümesi)

**Pivot (In[11]) — en kalabalık 10 mahalle × randevu günü → gelmeme oranı**

| Mahalle | Cuma | Pazartesi | Perşembe | Salı | Çarşamba |
|---|---:|---:|---:|---:|---:|
| BONFIM | 0,185 | 0,163 | 0,194 | 0,185 | 0,232 |
| CENTRO | 0,203 | 0,215 | 0,218 | 0,231 | 0,203 |
| ITARARÉ | 0,226 | 0,262 | 0,309 | 0,259 | 0,262 |
| JARDIM CAMBURI | 0,182 | 0,194 | 0,202 | 0,211 | 0,170 |
| JARDIM DA PENHA | 0,189 | 0,151 | 0,147 | 0,169 | 0,146 |
| JESUS DE NAZARETH | 0,271 | 0,178 | 0,212 | 0,259 | 0,265 |
| MARIA ORTIZ | 0,191 | 0,211 | 0,199 | 0,207 | 0,229 |
| RESISTÊNCIA | 0,238 | 0,242 | 0,183 | 0,154 | 0,190 |
| SANTA MARTHA | 0,161 | 0,167 | 0,144 | 0,164 | 0,146 |
| TABUAZEIRO | 0,172 | 0,192 | 0,162 | 0,190 | 0,185 |

(Çıktıda Cumartesi sütunu yok: bu 10 mahallede Cumartesi randevusu bulunmuyor.)

**Apriori (In[12]) — `min_support = 0,02`, sonucu `gelmedi` olan kurallar, lift'e göre.** Yalnız **8** kural çıktı ("ilk 10" istenmişti; 10'a ulaşmıyor):

| # | Öncül | Sonuç | Destek | Güven | Lift |
|---|---|---|---:|---:|---:|
| 1 | uzun_bekleme (>7 gün) | SMS_received, gelmedi | 0,0635 | 0,177 | 1,999 |
| 2 | uzun_bekleme, SMS_yok | gelmedi | 0,0517 | 0,360 | 1,786 |
| 3 | SMS_received | uzun_bekleme, gelmedi | 0,0635 | 0,198 | 1,721 |
| 4 | uzun_bekleme | gelmedi | 0,1152 | 0,320 | 1,587 |
| 5 | SMS_received, uzun_bekleme | gelmedi | 0,0635 | 0,294 | 1,455 |
| 6 | SMS_received | gelmedi | 0,0884 | 0,276 | 1,366 |
| 7 | uzun_bekleme | gelmedi, SMS_yok | 0,0517 | 0,144 | 1,266 |
| 8 | Scholarship | gelmedi | 0,0234 | 0,238 | 1,180 |

## 6 · Modeller (In[13]–In[17], In[20])

**Test kümesi karşılaştırması (In[15] + In[20]) — hepsi aynı test kümesi, eşik 0,50**

| Model | Doğruluk | Duyarlılık | Kesinlik | F1 | ROC-AUC | PR-AUC | TP | FP | FN | TN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| taban: herkes gelir | 0,7981 | 0,0000 | 0,0000 | 0,0000 | 0,5000 | 0,2019 | 0 | 0 | 4463 | 17642 |
| karar ağacı (derinlik 5) | 0,7982 | 0,0025 | 0,5500 | 0,0049 | 0,7196 | 0,3354 | 11 | 9 | 4452 | 17633 |
| lojistik regresyon | 0,7956 | 0,0166 | 0,3645 | 0,0317 | 0,6632 | 0,3067 | 74 | 129 | 4389 | 17513 |
| karar ağacı (ağırlıklı) | 0,6065 | 0,7757 | 0,3102 | 0,4432 | 0,7195 | 0,3342 | 3462 | 7698 | 1001 | 9944 |
| lojistik (ağırlıklı) | 0,6534 | 0,5853 | 0,3101 | 0,4054 | 0,6682 | 0,3067 | 2612 | 5811 | 1851 | 11831 |

**Okuma:** eşik 0,50'de iki sınıflandırıcı da neredeyse herkese "gelir" diyor (duyarlılık %0,25 ve %1,66) — doğruluk taban çizgisiyle aynı (≈0,798) ve bu yüzden hiçbir şey söylemiyor. Modelin sıralama gücü PR-AUC'de görünüyor (0,31–0,34, tabanın ≈ 0,20'sinin üstünde).

**Ağacın ilk 3 derinlik kuralı (In[14])** — eşikler `StandardScaler` z-skorudur (eğitim ortalaması/std: `Age` 37,10 / 23,08 · `bekleme_gunu` 10,19 / 15,28 · `kayit_saati` 10,78 / 3,21, ek deney):
```
|--- bekleme_gunu <= -0.63         (≈ aynı gün, ≤ 0,6 gün)
|   |--- Age <= -0.68              (≈ ≤ 21 yaş)
|   |   |--- Age <= -1.33          (≈ ≤ 6 yaş)
|   |   |   |--- Neighbourhood_BELA VISTA ...
|   |--- Age > -0.68
|   |   |--- Neighbourhood_SANTOS DUMONT <= 0.5  → SÃO PEDRO ... / > 0.5 → randevu_gunu_Tuesday ...
|--- bekleme_gunu > -0.63          (≥ 1 gün)
|   |--- Age <= 0.32               (≈ ≤ 44 yaş)
|   |   |--- bekleme_gunu <= -0.04 (≈ ≤ 9,6 gün)  → kayit_saati ...
|   |   |--- bekleme_gunu > -0.04                 → SMS_received ...
|   |--- Age > 0.32
|       |--- bekleme_gunu <= -0.04 → Age ...   |--- bekleme_gunu > -0.04 → SMS_received ...
```
**En önemli 10 öznitelik (ağaç, In[14]):** bekleme_gunu 0,8125 · Age 0,1256 · SMS_received 0,0246 · kayit_saati 0,0093 · Gender_F 0,0063 · randevu_gunu_Tuesday 0,0044 · Neighbourhood_SANTOS DUMONT 0,0039 · Neighbourhood_GURIGICA 0,0038 · randevu_gunu_Monday 0,0033 · Alcoholism 0,0014.

**Lojistik katsayı uçları (In[14])** — en negatif 5: Gender_M −0,461 · Gender_F −0,432 · Neighbourhood_SOLON BORGES −0,394 · Neighbourhood_JARDIM CAMBURI −0,384 · Neighbourhood_JUCUTUQUARA −0,340. En pozitif 5: SMS_received +0,353 · Neighbourhood_PARQUE MOSCOSO +0,372 · bekleme_gunu +0,373 · Neighbourhood_SANTA CLARA +0,374 · Neighbourhood_SANTOS DUMONT +0,392. (Gender_M/Gender_F'nin ikisinin birden negatif olması one-hot + kesişim terimi etkisidir; tek başına cinsiyet etkisi olarak okunmamalı.)

## 7 · 5-kat çapraz doğrulama (In[17], eğitim kümesi, ortalama ± std)

| Model | duyarlılık | kesinlik | F1 | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|
| karar ağacı | 0,005 ± 0,003 | 0,504 ± 0,143 | 0,009 ± 0,006 | 0,724 ± 0,004 | 0,342 ± 0,005 |
| lojistik regresyon | 0,017 ± 0,001 | 0,335 ± 0,026 | 0,032 ± 0,002 | 0,666 ± 0,005 | 0,307 ± 0,005 |

Test tablosu (PR-AUC 0,335 / 0,307) ve CV (0,342 / 0,307) aynı şeyi söylüyor: ağaç PR-AUC'de lojistikten ≈ 0,03 önde; fark CV std'sinin (0,005) çok üstünde.

## 8 · Eşik tarama (In[19], test kümesi)

**Lojistik**

| eşik | duyarlılık | kesinlik | yakalanan gelmeyen | yanlış alarm (gelen hasta) | kaçan gelmeyen |
|---:|---:|---:|---:|---:|---:|
| 0,2 | 0,600 | 0,302 | 2679 | 6182 | 1784 |
| 0,3 | 0,240 | 0,349 | 1073 | 2002 | 3390 |
| 0,4 | 0,067 | 0,364 | 298 | 520 | 4165 |
| 0,5 | 0,017 | 0,365 | 74 | 129 | 4389 |
| 0,6 | 0,005 | 0,296 | 21 | 50 | 4442 |
| 0,7 | 0,002 | 0,357 | 10 | 18 | 4453 |

**Karar ağacı**

| eşik | duyarlılık | kesinlik | yakalanan gelmeyen | yanlış alarm | kaçan gelmeyen |
|---:|---:|---:|---:|---:|---:|
| 0,2 | 0,826 | 0,302 | 3686 | 8524 | 777 |
| 0,3 | 0,530 | 0,337 | 2366 | 4649 | 2097 |
| 0,4 | 0,084 | 0,420 | 377 | 521 | 4086 |
| 0,5 | 0,002 | 0,550 | 11 | 9 | 4452 |
| 0,6 | 0,002 | 0,550 | 11 | 9 | 4452 |
| 0,7 | 0,000 | 0,000 | 0 | 0 | 4463 |

## 9 · Ağırlıklı modeller (In[20])

Tablo Bölüm 6'nın son iki satırıdır. `class_weight='balanced'` ile duyarlılık eşik 0,50'de 0,78 (ağaç) / 0,59 (lojistik)'e çıktı; kesinlik ≈ 0,31'e, doğruluk 0,61 / 0,65'e indi. PR-AUC değişmedi (0,334 / 0,307) — ağırlık sıralamayı değil olasılık ölçeğini kaydırıyor.

## 10 · Karar tablosu (In[21]) — 📎 ek çıktı

Tam tablo (28 satır): **`karar_tablosu.csv`** (proje klasörü; `pbi/karar_tablosu.csv` kopyası). c₁ = c₂ = 1. Test: 27 randevu günü, 22.105 randevu.

**Taban satırı (sıra 18):** fazla randevu yok → boşa giden **4.463** · yer bulamayan 0 · toplam maliyet **4.463.**

**Maliyete göre ilk 15 satır:**

| # | Politika | Boşa giden | Yer bulamayan | Toplam |
|--:|---|---:|---:|---:|
| 0 | yol 1 · sabit oran 10→13 | 0 | 636 | **636** |
| 1 | yol 1 · sabit oran 10→12 | 785 | 6 | 791 |
| 2 | yol 3 · lojistik ağırlıklı · eşik 0,60 | 729 | 563 | 1292 |
| 3 | yol 2 · lojistik · eşik 0,30 | 1528 | 140 | 1668 |
| 4 | yol 1 · sabit oran 10→11 | 2451 | 0 | 2451 |
| 5 | yol 2 · ağaç · eşik 0,30 | 0 | 2552 | 2552 |
| 6 | yol 3 · ağaç ağırlıklı · eşik 0,70 | 2789 | 0 | 2789 |
| 7 | yol 3 · lojistik ağırlıklı · eşik 0,70 | 2852 | 12 | 2864 |
| 8 | yol 2 · ağaç · eşik 0,40 | 3565 | 0 | 3565 |
| 9 | yol 2 · lojistik · eşik 0,40 | 3645 | 0 | 3645 |
| 10 | yol 3 · lojistik ağırlıklı · eşik 0,50 | 0 | 3960 | 3960 |
| 11 | yol 3 · ağaç ağırlıklı · eşik 0,60 | 0 | 4065 | 4065 |
| 12 | yol 2 · lojistik · eşik 0,50 | 4260 | 0 | 4260 |
| 13 | yol 2 · lojistik · eşik 0,60 | 4392 | 0 | 4392 |
| 14 | yol 2 · lojistik · eşik 0,20 | 0 | 4398 | 4398 |

Yorum için ek ölçümler Bölüm "Karar önerileri → Maliyet"te.

## 11 · Kümeleme (In[22], In[23])

- Kümelenen mahalle sayısı: **76** (81 mahalleden 5'i eğitimde < 50 randevulu: AEROPORTO 4, ILHA DO BOI 27, ILHA DO FRADE 10, ILHAS OCEÂNICAS DE TRINDADE 2, PARQUE INDUSTRIAL 1).
- k → siluet: **{2: 0,286 · 3: 0,250 · 4: 0,238 · 5: 0,222 · 6: 0,215 · 7: 0,212 · 8: 0,240}**
- Seçilen k = 3 (defterdeki `K_SECILEN`) için küme özeti (In[23]):

| Küme | Mahalle | Randevu | Gelmeme oranı | Yaş ort. | SMS oranı | Sosyal yardım | Bekleme ort. |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 26 | 29.870 | 0,215 | 36,2 | 0,362 | 0,083 | 12,1 |
| 1 | 30 | 38.679 | 0,197 | 34,5 | 0,285 | 0,155 | 7,1 |
| 2 | 20 | 19.824 | 0,186 | 43,6 | 0,359 | 0,032 | 10,4 |

- (ek deney) mahalle gelmeme oranı 76 mahallede min 0,148 · max 0,292 · std 0,029; yalnız şansla beklenen std ≈ 0,012 (ort. 1.163 randevu).
- (ek deney) en kalabalık mahalleler: küme 0 → MARIA ORTIZ, RESISTÊNCIA, ITARARÉ, JESUS DE NAZARETH · küme 1 → SANTA MARTHA, TABUAZEIRO, BONFIM, SANTO ANTÔNIO · küme 2 → JARDIM CAMBURI, JARDIM DA PENHA, CENTRO, PRAIA DO CANTO.

## 12 · Anomali (In[24])

- `IsolationForest`, `contamination = 0,01`: işaretlenen **885 / 88.417** (≈ %1,0; kirlilik parametresi bu sayıyı doğrudan belirler).
- İlk 15 aykırı (skora göre): yaş 38–90, bekleme 7–162 gün, hasta randevu sayısı 1–69. İki örüntü: (a) **çok randevulu hastalar** (51–69 randevu: satırlar 32792, 109199, 7199, 109211, 109185, 28979, 28867, 103510, 20044); (b) **çok yaşlı + çok uzun bekleme** (90 yaş/90 gün, 78/103, 85/91, 89/162 gün/1 randevu).
- (ek deney) 885 aykırının **651'i ≥ 20 randevulu hasta**, 223'ü bekleme ≥ 60 gün, 63'ü yaş ≥ 85. Aykırı grup ort.: yaş 54,4 (tümü 37,1) · bekleme 26,8 gün (tümü 10,2) · hasta başına randevu 38,3 (tümü 3,0).
- (ek deney) **gelmeme oranı: aykırılarda 0,1006, diğerlerinde 0,2029**; ≥ 20 randevulu hasta aykırılarında yalnız **0,0415** (n = 651); bekleme ≥ 60 gün aykırılarında 0,2601 (n = 223). Eğitimdeki en çok randevulu hasta: 69.

## 13 · Etik (In[25] ve ek deney)

**In[25] — `p_lojistik`, eşik 0,50 (defterin varsayılanı):**

| Scholarship | n | gerçek gelmeme | "gelmeyecek" denme | duyarlılık | FPR |
|---:|---:|---:|---:|---:|---:|
| 0 | 19.948 | 0,198 | 0,009 | 0,017 | 0,007 |
| 1 | 2.157 | 0,234 | 0,009 | 0,014 | 0,008 |

| Gender | n | gerçek gelmeme | "gelmeyecek" denme | duyarlılık | FPR |
|---|---:|---:|---:|---:|---:|
| F | 14.273 | 0,201 | 0,010 | 0,018 | 0,008 |
| M | 7.832 | 0,204 | 0,008 | 0,014 | 0,006 |

Eşik 0,50'de model neredeyse hiç "gelmeyecek" demediği için bu tablo grupları ayırt etmez; anlamlı karşılaştırma karar tablosunun kullandığı eşiklerde yapılır:

**(ek deney) lojistik, eşik 0,30 — Scholarship**

| Scholarship | n | gerçek gelmeme | "gelmeyecek" denme | duyarlılık | FPR |
|---:|---:|---:|---:|---:|---:|
| 0 | 19.948 | 0,198 | 0,131 | 0,227 | 0,107 |
| 1 | 2.157 | 0,234 | 0,214 | 0,347 | 0,174 |

**(ek deney) lojistik, eşik 0,30 — Gender:** F 0,143 (duyarlılık 0,247, FPR 0,116) · M 0,133 (0,228 / 0,108).
**(ek deney) ağaç, eşik 0,30 — Scholarship:** 0 → denme 0,307, FPR 0,256 · 1 → denme 0,415, FPR 0,335.
**(ek deney) `Scholarship` modelden çıkarılmış lojistik, eşik 0,30:** Scholarship 0 → denme 0,137, FPR 0,113 · Scholarship 1 → denme 0,142, FPR 0,114. PR-AUC 0,3067 → 0,3057. `Scholarship = 1` grubunun ort. tahmin olasılığı 0,237 → 0,211 (grup 0: 0,198 → 0,201).

---

# Karar önerileri (G5) — ARŞİV: grup onayı o tarihte bekleniyordu, kararlar sonradan verildi (güncel bölümlere bakın)

> Aşağıdaki her madde: **ÖNERİ + gerekçe (yukarıdaki gerçek sayıya dayanarak)**. Defterdeki `TODO` yerinde duruyor; grup onaylayınca kendisi siler.

### Adım 2 / 3 — veri kalitesi ve temizlik
- **`YAS_ALT, YAS_UST = 0, 110` — ÖNERİ: olduğu gibi kalsın.** Bu aralığın dışı yalnızca 6 satır (1 × −1, 5 × 115; %0,005). 102 yaşındaki 2 hasta aralığın içinde kalıyor ve fizyolojik olarak mümkün; `Age = 0` (3.539 satır) bebek olduğu için geçerli. Satırı silmek yerine `NaN` yapıp `Pipeline` medyanıyla doldurmak (mevcut kurulum) hem veriyi korur hem sızıntı yaratmaz. Etki 6 satırda bitiyor; hangi seçimi yaparsanız yapın sonuç değişmez, önemli olan gerekçeyi yazmak.
- **`NEGATIF_BEKLEME_SIL = True` — ÖNERİ: sil (mevcut).** 5 satır (%0,005): randevu, alınmadan önceki bir güne yazılmış → mantıksal tutarsızlık. Dikkat çeken ayrıntı: **5 satırın 5'i de `No-show = Yes`** (ek deney). Küçük sayı yüzünden eğitime etkisi yok ama raporda bunu açık yazın: "hepsi gelmedi; bu bir kayıt/yeniden planlama artefaktı olabilir (tahmin, doğrulanmadı)". Silme kuralı hedefe bakmıyor, yalnız tarihe bakıyor → sızıntı değil.
- **`MAHALLE_MIN_SIKLIK` — ÖNERİ: 100.** Eğitimde 81 mahallenin sıklığı: min 1 · Q1 324 · medyan 691 · Q3 1.607 · max 6.211. < 100 randevulu 7 mahalle (toplam randevunun %0,2'si), < 300 randevulu 20 mahalle (%3,05). (ek deney) lojistik test PR-AUC: `None` 0,3067 · `100` 0,3067 · `300` 0,3065; sütun sayısı 98 → 92 → 79. Yani birleştirme skoru değiştirmiyor; 100, tek-satırlık mahalleleri ("PARQUE INDUSTRIAL" 1 randevu) gürültü sütunu olmaktan çıkarır. 300 de savunulur (skor aynı, sütun daha az) ama 20 mahalleyi "diğer"e atar, mahalle bazlı etik tartışmasını zayıflatır.

### Adım 4 — denetimsiz analiz
- **Seçim — ÖNERİ: birliktelik kuralı (Apriori) ana analiz; pivot, Power BI OLAP sayfasında.** Gerekçe: Apriori 6 ikili sütun + 2 türev öğeyle 8 anlamlı kural veriyor, lift okunabilir (en yüksek 2,0). Pivot'ta mahalle × gün hücreleri büyük oynak (0,144 – 0,309) ve hücre başına randevu sayısı küçük. Not: kural #1 ve #3 `uzun_bekleme` ile `SMS_received`'in birlikte gelmesini yakalıyor — SMS yalnız uzun bekleyenlere gönderildiği için bu bir **nedensellik değil, gönderim politikası izi**. "Neye güvenmiyorum"a yazın.
- **`MIN_DESTEK = 0,02`:** yalnız 8 kural çıktı (10 değil). 0,01 yapılırsa daha fazla kural çıkar; gerek yok, 8 yeterli ve okunabilir.

### Adım 5 — ağaç derinliği (ek deney: aynı Pipeline, aynı bölme)
| Derinlik | Yaprak | Test PR-AUC | CV PR-AUC (5-kat) | Test en iyi F1 (eşik) | Test F1 @ 0,50 |
|---:|---:|---:|---:|---:|---:|
| 3 | 8 | 0,3193 | 0,3262 ± 0,0018 | 0,440 (0,24) | 0,000 |
| 5 | 32 | 0,3354 | 0,3431 ± 0,0025 | 0,442 (0,22) | 0,005 |
| 8 | 206 | 0,3485 | 0,3481 ± 0,0033 | 0,444 (0,22) | 0,053 |

- **`AGAC_DERINLIK` — ÖNERİ: 5 (mevcut).** 3 → 5: CV PR-AUC +0,017 (std'nin ≈ 7 katı); 5 → 8: +0,005 ama yaprak sayısı 32 → 206 ve en iyi F1 hemen aynı (0,442 → 0,444). 3 derinlik en okunabilir (8 kural) fakat gerçek bir kayıp var; 5 derinlik ödünleşimin tatlı noktası. **Uyarı:** ağacın olasılıkları kaba adımlı olduğundan karar tablosu ağaç eşiğine çok duyarlı: eşik 0,30'daki maliyet derinlik 3 / 5 / 8 için **708 / 2.552 / 1.799**. Bu yüzden politika seçimini ağaca dayandırmayın; ağaç açıklanabilirlik için, olasılık işi lojistikte kalsın.
- **Ağaçtan insan dilinde kural (ek deney, derinlik 3, eşikler ham birimde):**
  - Randevu **en az 1 gün sonrasına** alınmış (bekleme > 0,5 gün), hasta **≤ 44 yaşında** ve bekleme **> 9,5 gün** → eğitimde gelmeme oranı **%37,0** (genel %20,2).
  - Aynı koşul ama bekleme **≤ 9,5 gün** → **%28,6**.
  - Randevu **aynı gün** (bekleme ≤ 0,5), hasta **> 21,5 yaşında** ve mahalle SANTOS DUMONT **değil** → **%3,3**.
  - Aynı gün, yaş ≤ 6,5 → %3,0.
  (Yaprak oranları eğitim kümesinden. Bu kuralların hepsinde baskın ayrım **bekleme süresi**; ağacın önem skorunun %81'i `bekleme_gunu`.)

### Adım 6 — ölçüt
- **Ölçüt — ÖNERİ:** model düzeyinde **duyarlılık + kesinlik + PR-AUC**, karar düzeyinde **toplam maliyet**; doğruluk yalnız "taban ≈ 0,798" göstermek için. Gerekçe sayıya dayalı: eşik 0,50'de iki model doğrulukta tabandan ayırt edilemiyor (0,7982 / 0,7956 / 0,7981) ama duyarlılıkları 0,0025 / 0,0166 — doğruluk modeli anlatmıyor.
- **Hangi hata pahalı?** b1'de yanlış negatif (gelmeyecek hastaya "gelir" demek) = boş slot; yanlış pozitif = fazla randevu → hasta yer bulamayabilir. Pahalılık oranı c₂/c₁'e bağlı, aşağıda.

### Maliyet — `MALIYET_BOS_SLOT`, `MALIYET_YER_BULAMAYAN`
(ek deney; karar tablosunun mevcut sayılarından yeniden hesaplandı; c₁ = 1)

| c₂ | Tablonun ilk satırı | İlk satırın maliyeti | Taban maliyeti | 2.–3. sıra |
|---:|---|---:|---:|---|
| 1 | yol 1 · 10→13 | 636 | 4.463 | yol 1 · 10→12 (791), yol 3 lojistik ağırlıklı 0,60 (1.292) |
| 2 | **yol 1 · 10→12** | 797 | 4.463 | yol 1 · 10→13 (1.272), yol 2 lojistik 0,30 (1.808) |
| 3 | **yol 1 · 10→12** | 803 | 4.463 | yol 1 · 10→13 (1.908), yol 2 lojistik 0,30 (1.948) |
| 5 | **yol 1 · 10→12** | 815 | 4.463 | yol 2 lojistik 0,30 (2.228), yol 1 · 10→11 (2.451) |

- **ÖNERİ: c₁ = 1, c₂ = 2.** Gerekçe: yer bulamayan hasta sağlık hizmeti alamama mağduriyeti taşıyor, boş slot "yalnızca" verimsizlik; c₂ > c₁ savunulabilir. **Ama sayı bir varsayım**, çünkü tabloda sonucu değiştiriyor: c₂ = c₁'de kazanan oran 10→13, c₂ ≥ 2c₁'de 10→12. Rapora bu duyarlılık tablosunu koyun; "seçtiğimiz c₂'ye göre" demeden sonuç yazmayın.
- **Önemli bulgu — sabit oran modele üstün.** En iyi model tabanlı satır (lojistik, eşik 0,30: 1.668; c₁ = c₂) sabit orandan (636) çok kötü. İnce tarama (ek deney, c₁ = c₂): r = 1,15 → 1.576 · 1,20 → 791 · **1,25 → 346** · 1,30 → 636 · 1,35 → 1.268. **Eğitim kümesinin gelmeme oranından türetilen r = 1/(1 − 0,2019) = 1,253 test verisine bakmadan 345 maliyet veriyor** (boş 173, yer bulamayan 172). Yani karar tablosunun "10→13" kazanması, ızgaranın kaba olmasından: 1,2 ile 1,3 arasındaki 1,25 yoktu. **ÖNERİ:** oran listesine 1,25'i (10→12,5) ve "eğitimden türetilen oran"ı ekleyin.
- **Neden model katkı vermiyor?** Karar günlük toplam üzerinden: günlük gelmeme oranı 27 günde yalnız 0,159 – 0,230 arasında (ort. 0,202), gün başına test randevusu medyan 864 (min 5 – max 986). Model hastayı tek tek ayırt edebilse de günlük toplamlar zaten ≈ %20'ye yakın; sabit oran bunu zaten yakalıyor. Eşik politikası (K = N − #(p ≥ eşik)) ise 0/1 işaretlemeye dayanıyor: eşiğin altında kalan gelmeyenler sayılmıyor (lojistik 0,30'da işaretlenen ≈ 3.075 hasta, gerçek gelmeyen 4.463), bu yüzden eşik, günlük toplamı doğru tutturmak için bir ayar düğmesi gibi davranıyor (yorum).
- (ek deney) **Beklenen-gelmeyen politikası K = N − Σp** (olasılıkların toplamı; eşiksiz): lojistik **524** (boş 262 / yer 262), ağaç **311** (boş 144 / yer 167). Eşik politikalarından çok iyi, sabit orana (eğitimden r) yakın. **ÖNERİ:** bu politikayı karar tablosuna dördüncü bir model-tabanlı satır olarak eklemeyi tartışın (ek analiz; deftere ben eklemedim).
- (ek deney) **Yol 3 ağırlıklı model, eşik 0,60 kazanıyor (1.292)** ama bu, ağırlıklı olasılıkların kaymasından: `class_weight='balanced'` olasılıkları yukarı kaydırıyor (ağırlıklı modelde eşik 0,50'de duyarlılık 0,59 – 0,78), bu yüzden "eşik 0,60" büyük olasılıkla bir kalibrasyon düzeltmesi işlevi görüyor (yorum; ayrıca test edilmedi). Ağırlıklandırma tablosundaki "kazanan" eşik, modelin ayırt etme gücünden çok bu kaymayı telafi ediyor olabilir.

### `ESIKLER`
- **ÖNERİ: aralığı değiştirin; 0,60–0,70 gereksiz, 0,20–0,40 sık olmalı.** Gerekçe: lojistik/ağaç olasılıkları 0,50 üstüne neredeyse hiç çıkmıyor (lojistik 0,60'ta 21 TP, 0,70'te 10). Optimum 0,20 – 0,40 arasında ve dar (ek deney, c₁ = c₂): **lojistik** 0,25 → 1.720 · **0,28 → 1.317** · 0,30 → 1.668 · 0,32 → 2.162; **ağaç** 0,30 → 2.552 · **0,32 → 669** · 0,35 → 2.707 (ağaç minimum eşik 0,30–0,35 arasında bir adımda saklı). 0,10'luk adım optimumu kaçırıyor.
- Ağırlıklı modeller için ise tablo tersi: 0,50 → 3.960 (ağırlıklı lojistik), 0,60 → 1.292, 0,70 → 2.864; minimum 0,50–0,70 arasında → **0,55 ve 0,65 ekleyin.**
- Kullanılacak ızgara önerisi: yol 2 için 0,20 – 0,40 arasında 0,02 adım; yol 3 için 0,50 – 0,70 arasında 0,05 adım.

### Adım 7 — kümeleme
- **`K_SECILEN` — ÖNERİ: k = 2** (en yüksek siluet 0,286; dirsek grafiği (In[22]) belirgin kırılma vermiyor). k = 3 (0,250) kabul edilebilir bir alternatif: üç ayrı müdahale tarif etmek istenirse. **Her iki durumda da siluet < 0,30: güçlü ayrışma yok** — raporda bunu yazın (puan getirir).
  - k = 2 profili (ek deney): **küme 0** — 32 mahalle, 33.175 randevu, gelmeme 0,194, yaş 41,3, sosyal yardım 0,041, bekleme 12,0 gün → "daha yaşlı, sosyal yardım oranı düşük, randevuya uzun bekleyen mahalleler"; **küme 1** — 44 mahalle, 55.198 randevu, gelmeme 0,204, yaş 34,6, sosyal yardım 0,139, bekleme 8,0 gün → "daha genç, sosyal yardım oranı yüksek, randevusu daha çabuk verilen mahalleler".
  - k = 3 için tek cümleler (In[23] tablosundan): **0** "bekleme en uzun (12,1 gün), gelmeme en yüksek (%21,5), SMS oranı yüksek"; **1** "en genç, sosyal yardım oranı en yüksek (%15,5), bekleme en kısa (7,1 gün)"; **2** "en yaşlı (43,6), sosyal yardım ≈ %3, gelmeme en düşük (%18,6)".
  - Dürüst yorum: kümeler arası gelmeme oranı farkı 0,186 – 0,215 (≈ 3 puan). Mahalle gelmeme oranları tek tek 0,148 – 0,292 arasında; şans (std ≈ 0,012) bu yayılımı açıklamıyor (gerçek std 0,029) → mahalleler gerçekten farklı ama **ayrık segment yok**, süreklilik var.
- **`MIN_RANDEVU` — ÖNERİ: 100.** 50 randevulu mahallede gelmeme oranının şans std'si √(0,2·0,8/50) ≈ 0,057 (küme farkından büyük); 100'de ≈ 0,040. Şu an 5 mahalle dışarıda (76 kümelenen); 100'e çıkınca 2 mahalle daha çıkar. Değiştirirseniz defteri yeniden çalıştırın; siluetler değişebilir.

### Adım 8 — anomali
- **ÖNERİ: uygula (mevcut hücre) ve yorumla.** Gerekçe: `IsolationForest` anlamlı iki örüntü buldu — (a) çok randevulu hastalar: 885 aykırının **651'i ≥ 20 randevulu**, ve bunların gelmeme oranı **%4,15** (genel %20,2). Bu bir **kayıt hatası değil, gerçek ve bilgi taşıyan nadir durum**: tekrar randevulu (kronik) hastalar neredeyse hiç kaçırmıyor. (b) yaş ≥ 85 / bekleme ≥ 60: 223 satır, gelmeme oranı 0,260 — genel ortalamaya yakın, hata gibi durmuyor ama kuşkulu uç değerler (115 yaş zaten temizlenmişti). Aykırılar hastanın **tüm** randevu sayısını (gelecekteki randevular dahil) kullanıyor: bu öznitelik **modele girerse sızıntı olur**; girecekse yalnız "bu randevudan önceki randevu sayısı" olarak türetilmeli.
- **`KIRLILIK = 0,01` — ÖNERİ: 0,01 kalsın.** Bu parametre doğrudan işaretlenen sayıyı belirler (885 = %1,0); eşik keşifsel, bunu raporda "keşif amaçlı, gerçek oran bilinmiyor" diye yazın.

### Adım 9 — etik
- **Bulgu:** eşik 0,30 lojistikte `Scholarship = 1` hastalara "gelmeyecek" denme oranı **0,214 vs 0,131** (1,6 kat) ve yanlış alarm oranı (FPR) **0,174 vs 0,107**; ağaçta 0,415 vs 0,307. Politika olarak aşırı rezervasyon bu gruba uygulanırsa **gelen bir sosyal yardım hastasının yer bulamama olasılığı yapısal olarak daha yüksek.** Gerçek gelmeme oranı da bu grupta daha yüksek (0,234 vs 0,198), yani fark kısmen gerçek davranıştan geliyor — ama yanlış alarm oranındaki fark (0,174 vs 0,107) "gelenlere haksız davranılan" kısımdır.
- **`Scholarship` çıkarılırsa:** eşik 0,30'da gruplar arasındaki fark kapanıyor (denme 0,142 vs 0,137; FPR 0,114 vs 0,113) ve PR-AUC yalnız 0,3067 → 0,3057 düşüyor (−0,001). **ÖNERİ: `Scholarship`'i model özniteliklerinden çıkarın** (`IKILI` listesinden); kayıp ihmal edilebilir, adalet kazancı belirgin. Mahalle üzerinden dolaylı öğrenme **ölçüldü**: mahalle `Scholarship`'i vekil olarak taşısaydı fark açık kalırdı; kapandığına göre dolaylı sızma küçük (yine de ort. olasılık 0,211 > 0,201: küçük bir kalıntı var).
- Cinsiyet farkı küçük (denme 0,143 vs 0,133). Raporda "model hastayı reddetme aracı değil, planlama aracıdır" cümlesi ve KVKK md. 6 notu yazılsın.

### "Neye güvenmiyorum" — tohum duyarlılığı (ek deney: bölme + model tohumu 42 / 1 / 7 / 123, hepsinde test 22.105 satır, taban maliyet 4.463)
| Tohum | İlk satır (en düşük maliyet) | En iyi yol 1 | En iyi yol 2 | En iyi yol 3 |
|---:|---|---:|---:|---:|
| 42 | yol 1 · 10→13: **636** | 636 | 1.668 (lojistik 0,30) | 1.292 (lojistik ağ. 0,60) |
| 1 | yol 1 · 10→13: **695** | 695 | 755 (ağaç 0,30) | 1.287 |
| 7 | yol 1 · 10→13: **636** | 636 | 805 (ağaç 0,30) | 1.267 |
| 123 | yol 1 · 10→13: **669** | 669 | 1.594 (lojistik 0,30) | 1.268 |

- **İlk satırın maliyet aralığı: 636 – 695** (her tohumda "yol 1 · 10→13" birinci; baz çizgisi 4.463 → ≈ %84 – 86 azalma). Bu, **sabit oran kazanıyor** sonucunun tohuma dayanıklı olduğunu gösteriyor.
- **Yol 2'nin en iyisi çok oynak: 755 – 1.668** ve kazanan model/eşik tohumla değişiyor (lojistik 0,30 ↔ ağaç 0,30). Bunun nedeni yukarıdaki ağaç-eşiği sorunu. "Yol 2 daha iyi/kötü" cümlesi kurmadan önce aralığı verin.
- **Yol 3 kararlı: 1.267 – 1.292.**
- Gün başına test randevusu **5'e kadar düşüyor** (en küçük gün), medyan 864: küçük günlerde simülasyon oynak. Maliyetler 27 gün üzerinden toplanıyor.

### "Neye güvenmiyorum" — alternatif bölmeler (ek deney)
| Bölme | Model | Test PR-AUC | Test ROC-AUC |
|---|---|---:|---:|
| katmanlı rastgele (defter) | lojistik | 0,3067 | 0,6632 |
| katmanlı rastgele (defter) | ağaç (5) | 0,3354 | 0,7196 |
| hasta bazlı (`GroupShuffleSplit`) | lojistik | 0,2987 | 0,6618 |
| hasta bazlı | ağaç (5) | 0,3358 | 0,7214 |
| zamana göre (son %20 randevu günü, > 2016-06-01) | lojistik | 0,2966 | 0,6655 |
| zamana göre | ağaç (5) | 0,3061 | 0,7163 |

- Katmanlı rastgele bölmede **10.436 hasta hem eğitimde hem testte**; hasta bazlı bölmede 0. PR-AUC farkı lojistikte −0,008, ağaçta +0,000: **hasta sızıntısı etkisi küçük**.
- Zamana göre bölmede ağaç PR-AUC 0,335 → 0,306 düşüyor (test gelmeme oranı 0,185 vs 0,202): **zamana taşınabilirlik daha zayıf**; "başka döneme taşınmaz" cümlesine sayı veriyor.
- **ÖNERİ:** raporun "neye güvenmiyorum"unda bu iki satırı kullanın; ana bölmeyi (katmanlı rastgele) değiştirmeyin.

### Test üzerinde seçim yapıldı — sızıntı değil ama iyimserlik
Karar tablosu hem politikayı hem eşiği **aynı test kümesinde** seçiyor (kasıtlı; yönerge "aynı test kümesi" ister). Bu nedenle "en iyi satırın maliyeti" tarafsız bir tahmin değil, seçim iyimserliği taşır. **ÖNERİ:** raporda bunu belirtin; eşik/oranı eğitimden türetmek (r = 1/(1 − gelmeme oranı) gibi) bu iyimserliği ortadan kaldırır.

---

# Sızıntı denetimi (G6) — ARŞİV (21.11 durumu; teslim defterinin sonundaki ✅ 10 soruluk liste güncel)

`VERI_MADENCILIGI_PLAN.md` Bölüm 4'teki 10 soru, defter üzerinde kontrol edildi (hücre numaraları `In[N]`).

**Defterde `fit(` / `fit_transform(` / `cross_validate` geçen yerler (tamamı):**

| Yer | Satır | Veri | Yorum |
|---|---|---|---|
| `In[13]` döngüsü | `m.fit(X_egitim, y_egitim)` (Dummy, ağaç, lojistik) | **eğitim** | Pipeline içinde, tek `fit` |
| `In[17]` | `cross_validate(m, X_egitim, y_egitim, cv=cv, …)` | **eğitim** | Pipeline her katmanda yeniden fit olur |
| `In[20]` | `m.fit(X_egitim, y_egitim)` (ağırlıklı ağaç + lojistik) | **eğitim** | aynı |
| `In[22]` | `StandardScaler().fit_transform(profil.drop(columns="randevu"))` | **mahalle profili (eğitimden)** | kümeleme, denetimsiz; test yok (kural istisnası) |
| `In[22]`, `In[23]` | `KMeans(...).fit(profil_olcekli)` | mahalle profili (eğitimden) | denetimsiz |
| `In[24]` | `IsolationForest(...).fit(anom[...])` | **eğitim** (`egitim`) | denetimsiz; test yok |

Eğitim verisi dışında `fit` **yok**. `train_test_split` (`In[9]`) ilk "öğrenen" adımdan önce; ondan önce yalnızca satır bazlı kurallar (`In[8]`) ve salt-bakma EDA var.

1. **`train_test_split` koddaki ilk veri dokunuşu mu? Doldurma/ölçekleme/kodlama hepsi ondan sonra mı?** — Evet, "ilk öğrenen adım" olarak. Bölmeden önce olanlar: EDA ve envanter (`In[3]–In[7]`, yalnız bakma, hiçbir şey öğrenilmiyor) ve `ozellik_turet` (`In[8]`, satır bazlı kurallar: tarih farkı, yaş aralığı → NaN, negatif bekleme satırlarını silme; ortalama/medyan/eşik **öğrenmiyor**). Doldurma/ölçekleme/one-hot `In[10]`'daki `ColumnTransformer` içinde ve yalnız `fit(X_egitim)`'de öğreniliyor. **Not:** 5 negatif-bekleme satırının silinmesi bölmeden önce oluyor; kural yalnız tarihlere bakıyor, hedefe bakmıyor (tesadüfen 5'i de `Yes`). Etki 5 / 110.527 satır; raporda belirtilmesi yeterli.
2. **Ön işleme `Pipeline` içinde mi, elle `fit_transform` tüm veriye mi?** — `Pipeline` içinde. Tek elle `fit_transform` kümeleme hücresinde (`In[22]`) ve yalnız eğitim kümesinden çıkan 76 mahalle profilinde — denetimsiz, hedef/test kullanmıyor.
3. **Hedeften veya randevu sonrasından türeyen sütun `OZNITELIK`'te var mı?** — **Hayır.** `OZNITELIK = [Age, bekleme_gunu, kayit_saati, Gender, Neighbourhood, randevu_gunu, Scholarship, Hipertension, Diabetes, Alcoholism, Handcap, SMS_received]`. `No-show`/`hedef` yok; `ScheduledDay`/`AppointmentDay` ham hâliyle yok; `PatientId`, `AppointmentID` yok. Türevler (bekleme günü, haftanın günü, kayıt saati) randevu alınırken bilinir. **Dikkat edilecek nokta:** `SMS_received` randevu *öncesi* gönderim işareti (randevuya yakın hatırlatma) → bilinebilir; yine de gönderim kuralı bekleme süresine bağlı (karışık etki; "neye güvenmiyorum"da yazılı). Mahalle gelmeme oranı (hedeften türer) yalnız `In[22]` betimleyici kümelemesinde ve modele girmiyor.
4. **Ölçüt doğruluk mu? Hangi hata pahalı yazıldı mı?** — Ana ölçüt **doğruluk değil**: duyarlılık/kesinlik/F1/PR-AUC (`In[15]`) ve toplam maliyet (`In[21]`). Doğruluk tabloda yalnız taban karşılaştırması için. "Hangi hata pahalı" metni defterde var (Adım 6 hücresi) ama `TODO` işaretli, **grup onayı bekliyor**.
5. **b1'in üç yolu da aynı test kümesinde, tek tabloda, taban çizgisiyle mi?** — Evet. `In[21]`: yol 1 (3 oran), yol 2 (lojistik + ağaç × 6 eşik), yol 3 (iki ağırlıklı model × 6 eşik), 28 satır, taban satırı dahil; hepsi aynı `sonuc` çerçevesi (test, 27 gün).
6. **`karar_tablosu.csv` pakette mi, seçilen oran onunla savunuldu mu?** — Dosya var (28 satır × 4 sütun). Seçim gerekçesi `TODO`; öneri bu dosyada ("Maliyet" bölümü).
7. **Her küme tek cümleyle tarif edildi mi, k gerekçeli mi?** — Tek cümleler ve k gerekçesi bu dosyada öneri olarak hazır (Adım 7); defterdeki tablo `TODO`, grup onaylayacak.
8. **Adım 8 uygulandı mı / gerekçeli reddedildi mi?** — Uygulandı (`In[24]`); yorum hücresi `TODO`, öneri bu dosyada.
9. **Açıklanabilir modelden en az bir kural insan diline çevrildi mi?** — Defterdeki yorum hücresi `TODO`; kurallar bu dosyada (ağaç derinlik 3, ham birimde).
10. **"Neye güvenmiyorum", iş bölümü, YZ beyanı dolu mu, `TODO` sıfır mı?** — **Hayır**, hepsi `TODO` (kasıtlı: grup yazacak). Taslak malzeme bu dosyada (tohum, bölme, SMS, tek şehir, siluet).

**Hayır çıkan:** soru 10 (grup işi). Sızıntıya dair **hiçbir "hayır" yok**; düzeltilecek bir sızıntı bulunmadı.

**Ek sızıntı bulguları (hayır değil, bilmeniz gerekenler):**
- Politika/eşik seçimi test kümesinde (yukarıda "iyimserlik").
- Katmanlı rastgele bölmede aynı hasta iki tarafta (10.436 hasta); ölçülen etki küçük (PR-AUC fark ≤ 0,008).
- Anomali hücresinde `hasta_randevu_sayisi` hastanın tüm eğitim satırlarını sayıyor (gelecek randevular dahil); öznitelik **olarak modele girmiyor**, yalnız betimleyici.

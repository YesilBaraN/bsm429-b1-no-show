# CLAUDE.md — BSM 429 b1 projesi: bu klasörde Claude ne yapacak

> Bu dosya bir **devir notudur**. Claude bu klasörde açıldığında ya da bu dosya kendisine verildiğinde
> aşağıdaki görevleri **soru sormadan, sırayla** uygular; yalnız "DUR" yazan yerlerde durup kullanıcıya sorar.
> Dil: Türkçe. Tarih: 21.11.2026'da yazıldı; takvim için `VERI_MADENCILIGI_PLAN.md` Bölüm 0.

## 1. Proje — üç satırda
- Sakarya Üni. **BSM 429 Veri Madenciliği** dönem projesi, katalog **b · Hastane randevu no-show**, varyant **b1 · Aşırı rezervasyon** (asistan atamasıyla onaylı).
- Grup: Aghakhan Aghayev (G231210556) · Baran Yeşilyurt (G231210078) · Hakan Efe Tüysüz (B231210098).
- Teslim: 13. hafta (14–18 Aralık 2026) — PDF rapor + Colab `.ipynb` + Power BI `.pbix` + 10 dk sunum. Büyük veri (BSM 461) teslimi bir hafta önce, 11 Aralık.

## 2. Klasördeki dosyalar
| Dosya | Ne |
|---|---|
| `PROJE-yonerge-ve-katalog.pdf` | Ders yönergesi + katalog (32 s.). Kural kaynağı budur; tereddütte buraya bak. |
| `VERI_MADENCILIGI_PLAN.md` | Haftalık plan, iş bölümü, b1 çözüm yolları, 10 soruluk sızıntı denetimi. **Önce Bölüm 0'ı oku.** |
| `BSM429_b1_noshow_defter.ipynb` | Proje defteri iskeleti: 10 adım, 📝 karar hücreleri, sızıntısız Pipeline, b1 karar tablosu. 47 hücre / 25 kod. Sahte veriyle 25/25 hatasız; **gerçek veriyle henüz koşulmadı.** |
| `KaggleV2-May-2016.csv` | Veri (110.527 × 14). **Klasörde yoksa Claude indiremez** — Kaggle giriş ister. Bkz. G2. |
| `büyük veri.pdf`, `BUYUK-VERI-PLAN.md` | Diğer dersin projesi; bu görevlerin kapsamı dışında. |

## 3. Kırmızı çizgiler (yönergeden; ihlali en ağır puan kaybı)
1. **Sızıntı sırası değişmez:** satır bazlı türetme → `train_test_split` → `ColumnTransformer`/`Pipeline` içinde doldurma, ölçekleme, one-hot. Bölmeden önce hiçbir `fit`/`fit_transform` yazılmaz (tek istisna: kümeleme hücresindeki mahalle profili — denetimsiz, hedef yok).
2. Hedeften veya randevu **sonrasından** türeyen hiçbir sütun `OZNITELIK` listesine girmez.
3. Ölçüt doğruluk değildir; duyarlılık / kesinlik / PR-AUC ve b1 için **toplam maliyet** raporlanır.
4. b1'in üç yolu (sabit oran · eşik · sınıf ağırlığı) **aynı test kümesinde, tek tabloda**, taban çizgisiyle.
5. **Kararlar grubundur.** Claude sayı üretir ve gerekçeli **öneri** yazar; defterdeki `TODO` işaretlerini silmez (grup onaylayınca kendisi siler). Sunumda "bu hücre ne yapıyor" sorusuna grup cevap verecek.
6. Hiçbir dosya silinmez; değiştirilen her dosyanın önce `_yedek/` altına tarihli kopyası alınır.
7. Veri ve çıktılar hiçbir yere yüklenmez, paylaşılmaz. SVM / sinir ağı eklenmez (ders dışı, puanlanmaz).
8. Çalışmayan bir şeyi "çalıştı" diye yazma. Her sayı defter çıktısından kopyalanır; uydurma sayı yok.

## 4. Görevler — sırayla, her birinin "bitti" ölçütü var

### G1 · Ortam
```
python -m venv .venv
.venv\Scripts\activate            # Windows   (Linux/Mac: source .venv/bin/activate)
pip install pandas numpy matplotlib scikit-learn mlxtend jupyter nbconvert ipykernel
```
Python ≥ 3.10. `.venv/` klasörü oluşur; dokunma, silme.
**Bitti:** `python -c "import sklearn, mlxtend, pandas; print('ok')"` → `ok`.

### G2 · Veri
Defterin yanında `KaggleV2-May-2016.csv` var mı?
- Yoksa → **DUR.** Kullanıcıya şunu söyle: "Veriyi https://www.kaggle.com/datasets/joniarroba/noshowappointments adresinden indirip bu klasöre `KaggleV2-May-2016.csv` adıyla koy." Kaggle'a kendin girme, başka kaynaktan indirme.
- Varsa doğrula: `pd.read_csv(...).shape == (110527, 14)` ve sütunlar tam olarak
  `PatientId, AppointmentID, Gender, ScheduledDay, AppointmentDay, Age, Neighbourhood, Scholarship, Hipertension, Diabetes, Alcoholism, Handcap, SMS_received, No-show`.
**Bitti:** şekil ve sütun adları tutuyor; `No-show` Yes oranı ≈ 0,202.

### G3 · Defteri gerçek veriyle baştan sona çalıştır
1. Yedek: `BSM429_b1_noshow_defter.ipynb` → `_yedek/BSM429_b1_noshow_defter_<yyyymmdd-hhmm>.ipynb`.
2. Çalıştır (çıktılar deftere yazılır):
   ```
   jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800 BSM429_b1_noshow_defter.ipynb
   ```
   `mlxtend` hücresi `!pip install` satırı yorumdadır; paket G1'de kurulduğu için gerek yok.
3. Bir hücre hata verirse: sebebi bul, **sızıntı sırasını bozmadan** düzelt, yeniden çalıştır. Her düzeltmeyi `SONUCLAR.md` → "Düzeltmeler" başlığına yaz (hücre, hata, ne değişti).
4. Beklenen süre: tam veri ile birkaç dakika; çapraz doğrulama hücresi en uzunu. 30 dk'yı aşarsa `n_jobs=-1` kaldır ve tekrar dene.
**Bitti:** 25 kod hücresinin hepsinde çıktı var, hiçbirinde traceback yok; `karar_tablosu.csv` oluştu.

### G4 · Gerçek sayıları `SONUCLAR.md`'ye çıkar
Yeni dosya `SONUCLAR.md`. Her başlık altına defter çıktısındaki **gerçek** tablo/sayı (kopyala, yuvarla, uydurma):
1. Veri: satır/sütun, hedef oranı, `nunique` tablosu (özellikle `Neighbourhood`, `Handcap`).
2. Aykırı/eksik: `Age < 0`, `Age > 100`, `bekleme < 0`, yinelenen satır, hasta başına max randevu; eksik envanteri tablosu.
3. Türetme sonrası: silinen satır, `Age` NaN sayısı.
4. Bölme: eğitim/test boyutu ve oranları.
5. Pivot (en kalabalık 10 mahalle × gün) ve Apriori'nin lift'e göre ilk 10 kuralı.
6. Model karşılaştırma tablosu (taban + ağaç + lojistik), ağacın ilk 3 derinlik kuralı, en önemli 10 öznitelik, lojistik katsayı uçları.
7. 5-kat CV tablosu.
8. Eşik tarama tabloları (lojistik, ağaç).
9. Ağırlıklı modellerin tablosu.
10. **Karar tablosu:** taban satırı + maliyete göre ilk 15 satır + tamamı için `karar_tablosu.csv` yolu.
11. Kümeleme: kümelenen mahalle sayısı, k→siluet sözlüğü, seçilen k'nın küme özeti.
12. Anomali: işaretlenen satır sayısı, ilk 15 aykırının örüntüsü.
13. Etik: `Scholarship` ve `Gender` grup hata tabloları.
**Bitti:** 13 başlığın hepsi dolu; her sayı deftere geri izlenebilir (hücre numarası yaz).

### G5 · Karar önerileri (grup onaylayacak)
`SONUCLAR.md` → "Karar önerileri" başlığı. Defterdeki her `TODO` için bir madde: **ÖNERİ + gerekçe (G4'teki gerçek sayıya dayanarak)**. En az şunlar:
- `YAS_ALT/YAS_UST`, `NEGATIF_BEKLEME_SIL` — sayı kaç, sil/sakla neden.
- `MAHALLE_MIN_SIKLIK` — 81 mahallenin sıklık dağılımına bakarak.
- `AGAC_DERINLIK` — 3/5/8 için test F1 ve kural sayısı ödünleşimi (bunu ölçmek için ayrı küçük deney yap, deftere ekleme; sonucu yaz).
- `MALIYET_BOS_SLOT`, `MALIYET_YER_BULAMAYAN` — c₂ = c₁, c₂ = 2c₁, c₂ = 3c₁ için karar tablosunun ilk satırı değişiyor mu?
- `ESIKLER` — tarama aralığı yeterli mi.
- `K_SECILEN`, `MIN_RANDEVU`, `KIRLILIK`.
- Adım 4 seçimi (birliktelik mi pivot mu), Adım 8 (uygula / gerekçeli uygulama).
- "Neye güvenmiyorum" için 3 farklı `random_state` ile bölmeyi tekrarlayıp karar tablosu ilk satırının maliyet aralığını yaz.
Deftere dokunma: `TODO` kalır. İstersen 📝 hücrelerine **"ÖNERİ (onay bekliyor):"** ön ekiyle paragraf ekle; `TODO` kelimesini silme.
**Bitti:** Her TODO'nun karşılığı var ve hepsi sayıya dayanıyor.

### G6 · Sızıntı denetimi
`VERI_MADENCILIGI_PLAN.md` Bölüm 4'teki 10 soruyu defter üzerinde tek tek kontrol et. Ek olarak defterde `fit(` ve `fit_transform(` geçen her satırı listele: eğitim verisi dışında fit var mı? Sonucu `SONUCLAR.md` → "Sızıntı denetimi" başlığına soru-cevap olarak yaz.
**Bitti:** 10 sorunun cevabı var; "hayır" çıkan varsa düzeltildi ya da neden düzeltilmediği yazıldı.

### G7 · Power BI için veri çıktıları
`pbi/` klasörü (Power BI dosyasını Claude yapamaz; Hakan Efe yapar — ona hazır CSV ver):
- `pbi/veri_temiz.csv` — `ozellik_turet(ham)` çıktısı (türetilmiş sütunlarla, hedef dahil, tarihler ISO).
- `pbi/mahalle_kumeleri.csv` — mahalle profili + küme etiketi.
- `pbi/karar_tablosu.csv` — defterin ürettiği tablo.
- `pbi/README.md` — her dosyanın sütun sözlüğü + önerilen 3 pano sayfası (veri anlayışı · pivot/OLAP · karar tablosu + mahalle kümeleri).
**Bitti:** üç CSV açılıyor, satır sayıları `SONUCLAR.md` ile tutuyor.

### G8 · Planı güncelle ve bitiş raporu
- `VERI_MADENCILIGI_PLAN.md` Bölüm 0'a alt başlık: **"Gerçek veri ilk koşu — <tarih>"**: 5 satırda ana sayılar (hedef oranı, test boyutu, en iyi model F1/PR-AUC, karar tablosu ilk satırı, siluet).
- Bölüm 3'te biten kutuları `[x]` yap (yalnız gerçekten bitenleri).
- Son mesajda kullanıcıya: ne yapıldı · ne çalışmadı · **grup kararı bekleyen** maddeler (G5 listesi) · bir sonraki adım (Colab'a yükleme — final teslim defteri Colab bağlantısıyla olacak, yönerge şartı).

## 5. Colab notu
Final teslim Colab defteri + bağlantısıdır. PC'deki koşu sayıları ve hataları görmek içindir. Defter Colab'a yüklendiğinde `VERI_YOLU` Drive yoluna çevrilir (Adım 0 hücresinde yorumlu iki satır), `mlxtend` için `!pip install mlxtend` satırı açılır. PC'de ve Colab'da `RASTGELE = 42` aynı olduğu için sayılar paket sürümleri aynıysa birebir, değilse çok yakın çıkar; fark görürsen raporda belirt.

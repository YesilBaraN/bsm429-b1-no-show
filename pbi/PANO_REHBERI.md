# Power BI panosu — adım adım rehber (yaklaşık 30–40 dk)

Power BI Desktop bu bilgisayarda kurulu (Başlat → "Power BI Desktop"). İlk açılışta giriş isterse **"Oturum açmadan devam et"/kapat** diyebilirsiniz; bu iş için hesap gerekmez.
Teslim dosyası: **`BSM429_b1_pano.pbix`** (Dosya → Farklı kaydet).

## 1 · Veriyi yükle (3 CSV)
1. Ana Sayfa → **Veri al → Metin/CSV**.
2. `pbi/veri_temiz.csv` seçin. **Dosya kaynağı: 65001: Unicode (UTF-8)** olmalı. → **Verileri Dönüştür**.
3. Aynısını `pbi/mahalle_kumeleri.csv` ve `pbi/karar_tablosu.csv` için yapın. (Üçü de Power Query'de açılmış olacak.)
4. Power Query'de sütun türlerini ayarlayın (sütun başlığındaki simge):
   - **veri_temiz:** `AppointmentDay` → *Tarih*; `ScheduledDay` → *Tarih/Saat/Saat dilimi* (ya da *Tarih/Saat*); `Age`, `bekleme_gunu`, `kayit_saati`, `hedef` → *Tam sayı*; `PatientId`, `AppointmentID` → *Metin*.
   - **mahalle_kumeleri:** `kume` → *Metin* (sayı değil, kategori olarak kullanılacak).
   - **karar_tablosu:** `boşa giden randevu`, `yer bulamayan hasta` → *Tam sayı*; `toplam maliyet` → *Ondalık sayı*.
5. **Kapat ve Uygula**.

Kolay sütun adı için Power Query'de `karar_tablosu` sütunlarını yeniden adlandırabilirsiniz: `boşa giden randevu` → `bos`, `yer bulamayan hasta` → `yer`, `toplam maliyet` → `maliyet_c2_2` (aşağıdaki DAX bu adlarla yazılmıştır; yeniden adlandırmazsanız DAX'ta köşeli parantez içinde orijinal adı kullanın).

## 2 · Hesaplanan sütunlar ve ölçüler (Modelleme sekmesi)
**veri_temiz** tablosunu seçip **Yeni sütun**:
```
Bekleme Grubu =
SWITCH(TRUE(),
    veri_temiz[bekleme_gunu] = 0, "Aynı gün",
    veri_temiz[bekleme_gunu] <= 7, "1–7 gün",
    veri_temiz[bekleme_gunu] <= 14, "8–14 gün",
    veri_temiz[bekleme_gunu] <= 30, "15–30 gün",
    "30+ gün")
```
```
Bekleme Sırası =
SWITCH(TRUE(),
    veri_temiz[bekleme_gunu] = 0, 1,
    veri_temiz[bekleme_gunu] <= 7, 2,
    veri_temiz[bekleme_gunu] <= 14, 3,
    veri_temiz[bekleme_gunu] <= 30, 4,
    5)
```
(Sonra `Bekleme Grubu` sütununu seçip Sütun araçları → **Sütuna göre sırala → Bekleme Sırası**.)

**Yeni ölçü** (veri_temiz için):
```
Randevu Sayısı = COUNTROWS(veri_temiz)
Gelmeme Oranı = AVERAGE(veri_temiz[hedef])
Gelmeyen Sayısı = SUM(veri_temiz[hedef])
```
**c₂ parametresi:** Modelleme → **Yeni parametre → Sayısal aralık**: ad `c2`, en az 1, en çok 5, artış 1, varsayılan **2**, "Dilimleyici ekle" işaretli. Bu, `c2 Değeri` ölçüsünü otomatik oluşturur.
**karar_tablosu** için ölçü:
```
Toplam Maliyet =
SUMX(karar_tablosu, karar_tablosu[bos] + [c2 Değeri] * karar_tablosu[yer])
```
(Sütunları yeniden adlandırmadıysanız: `karar_tablosu[boşa giden randevu]` ve `karar_tablosu[yer bulamayan hasta]`.)

## 3 · Sayfa 1 — "Veri anlayışı"
- **Kartlar (3 tane):** `Randevu Sayısı` (110.522), `Gelmeme Oranı` (yüzde, 1 ondalık → %20,2), `Gelmeyen Sayısı`.
- **Sütun grafiği:** Eksen `veri_temiz[Bekleme Grubu]`, Değer `Gelmeme Oranı`. Başlık: *"Randevu kaç gün sonra? Gelmeme oranı"*. Beklenen: aynı gün %4,6 → 30+ gün %33,1.
- **Histogram benzeri sütun grafiği:** Eksen `Age` (kutulara böl: sağ tık → Yeni grup → Kutu boyutu 5), Değer `Randevu Sayısı`.
- **Çubuk grafik:** Eksen `Neighbourhood`, Değer `Gelmeme Oranı`; Filtre: `Randevu Sayısı` en çok olan **ilk 15** (Filtreler → İlk N).
- **Dilimleyiciler:** `Gender`, `Scholarship`, `SMS_received`, `bolme`.

## 4 · Sayfa 2 — "Pivot / OLAP"
- **Matris:** Satır `Neighbourhood`, Sütun `randevu_gunu`, Değer `Gelmeme Oranı`. Satırlara filtre: `Randevu Sayısı` en çok olan ilk 10 mahalle (defterdeki pivot ile aynı).
- Koşullu biçimlendirme: Değer → ok → **Koşullu biçimlendirme → Arka plan rengi** (yeşil→kırmızı).
- Matrisin yanına `Randevu Sayısı` tablosu (küçük hücre = oynak oran uyarısı).
- Dilimleyici: `SMS_received`.

## 5 · Sayfa 3 — "Karar tablosu + mahalle kümeleri"
- **Çubuk grafik (yatay):** Eksen `karar_tablosu[politika]`, Değer `Toplam Maliyet`; Filtre: `Toplam Maliyet` ilk **12**. Taban satırını koyu renkle vurgulayın (Veri renkleri → koşullu).
- **Dilimleyici:** `c2` (1–5). c₂'yi değiştirince sıralamanın nasıl değiştiğini gösterin (c₂ = 1, 2, 3'te en düşük maliyet Σp ağaç — 311 / 478 / 645 — ikinci eğitimden oran 345 / 517 / 689; c₂ = 5'te sabit 10→12 birinci, 815. Yalnız sabit oranlara bakılırsa c₂ = 1'de 10→13, c₂ ≥ 2'de 10→12).
- **Dağılım grafiği:** `mahalle_kumeleri` → X `bekleme_ort`, Y `gelmeme_orani`, Renk `kume`, Boyut `randevu`, Ayrıntı `mahalle`.
- **Tablo:** `kume`, mahalle sayısı (`Count of mahalle`), `Average of gelmeme_orani`.
- **Metin kutusu (alt):** *"Neye güvenmiyorum: maliyetler tek bölme/seed için; 4 tohumda ilk satır (Σp ağaç) 448–520, eğitimden oran 517–613. Mahalle kümelerinde siluet 0,289 (< 0,30): ayrışma zayıf."*

## 6 · Kontrol listesi (kaydetmeden önce)
- [ ] Sayfa 1 kartları: 110.522 · %20,2.
- [ ] Bekleme grafiğinde sıralama Aynı gün → 30+ (alfabetik değil).
- [ ] Karar tablosu grafiğinde taban (4.463) en uzun çubuk; c2 = 2'de eğitimden oran 517. (Seçilen politika newsvendor, maliyet 472, `karar_tablosu.csv`'de yok; defter hücre 7b'dedir. İstenirse metin kutusu olarak panoya eklenebilir.)
- [ ] Küme sayısı 2 (0 ve 1), 74 mahalle.
- [ ] Sayfalara başlık: *1 · Veri anlayışı*, *2 · Pivot / OLAP*, *3 · Karar tablosu ve mahalle kümeleri*.
- [ ] Dosya → Farklı kaydet → `BSM429_b1_pano.pbix` (proje klasörüne).

## Sık sorunlar
- **Türkçe karakter bozuk:** CSV yüklerken dosya kaynağı 65001 UTF-8 seçilmemiş; Dönüştür → Kaynak adımında düzeltin.
- **Gelmeme oranı 0–1 görünüyor:** Ölçü → Biçimlendirme → **Yüzde**, 1 ondalık.
- **"Sütun bulunamadı" (DAX):** Sütun adlarını bire bir yazın; Türkçe karakterli adlarda köşeli parantez zorunlu.
- **PatientId panoda görünmesin:** Alanlar listesinde PatientId'yi gizleyin (sağ tık → Rapor görünümünde gizle).

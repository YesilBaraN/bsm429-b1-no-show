# pbi/ — Power BI için hazır veri (Hakan Efe için)

`.pbix` dosyasını Claude yapmaz; bu klasördeki üç CSV Power BI'a doğrudan bağlanır.
Hepsi defterin gerçek-veri koşusundan (`RASTGELE = 42`) üretildi; satır sayıları `SONUCLAR.md` ile tutuyor.
Kodlama: **UTF-8 (BOM'lu)** → Power BI'da *Dosya kaynağı: 65001 UTF-8* seçin, Türkçe/Portekizce karakterler (ÃŠ, É, Ô…) bozulmaz.

| Dosya | Satır | Ne |
|---|---:|---|
| `veri_temiz.csv` | **110.522** × 19 | `ozellik_turet(ham)` çıktısı: türetilmiş sütunlar + hedef + bölme etiketi |
| `mahalle_kumeleri.csv` | **74** × 8 | Mahalle profili (yalnız **eğitim** kümesinden, ≥ 100 randevulu mahalleler) + k-means küme etiketi (k = 2, defterdeki `K_SECILEN`) |
| `karar_tablosu.csv` | **50** × 4 | Defterin ürettiği 📎 karar tablosu (c₁ = 1, **c₂ = 2**), maliyete göre sıralı; **ilk satır seçilen newsvendor politikası (472)** |

*(Dosyalar karar-sonrası 2. koşudan; ilk koşunun kopyası `_yedek/pbi_ilk-kosu/`.)*

## Sütun sözlüğü

### `veri_temiz.csv`
| Sütun | Anlam | Not |
|---|---|---|
| `PatientId` | Hasta kimliği (tam sayı) | Anonim; panoda **gösterme**, yalnız sayım için |
| `AppointmentID` | Randevu kimliği | Benzersiz |
| `Gender` | F / M | |
| `ScheduledDay` | Randevunun alındığı an | ISO 8601, UTC (`2016-04-29T18:38:08Z`) |
| `AppointmentDay` | Randevu günü | ISO tarih (`2016-04-29`); saat bilgisi yok |
| `Age` | Yaş (yıl) | Boş = 6 satır (−1 ve 115 yaş temizlendi; `Age` aralığı 0–110) |
| `Neighbourhood` | Mahalle | 81 değer |
| `Scholarship` | Sosyal yardım (0/1) | Etik sayfasının ana sütunu |
| `Hipertension` | Hipertansiyon (0/1) | Yazım hatası kaynakta böyle, aynen bırakıldı |
| `Diabetes`, `Alcoholism` | 0/1 | |
| `Handcap` | Engel sayısı 0–4 | İkili değil |
| `SMS_received` | SMS hatırlatma (0/1) | Rastgele dağıtılmamış — nedensellik iddia etme |
| `No_show` | Ham hedef (`Yes` = gelmedi) | Power BI sütun adında tire sorun çıkarmasın diye `No-show` → `No_show` |
| `bekleme_gunu` | Randevu günü − alındığı gün (gün) | Negatifler silindi → ≥ 0 |
| `randevu_gunu` | Randevu haftanın günü (İngilizce ad) | Monday…Friday (+ Saturday) |
| `kayit_saati` | Randevunun alındığı saat (0–23) | |
| `hedef` | 1 = gelmedi, 0 = geldi | Gelmeme oranı = `AVERAGE(hedef)` |
| `bolme` | `egitim` (88.417) / `test` (22.105) | Karar tablosu ve model sayıları **test** satırlarına dayanır |

### `mahalle_kumeleri.csv`
| Sütun | Anlam |
|---|---|
| `mahalle` | Mahalle adı (74; eğitimde < 100 randevulu 7 mahalle dışarıda) |
| `gelmeme_orani` | Mahalledeki gelmeme oranı (eğitim kümesi) — betimleyici, modele girmez |
| `yas_ort`, `sms_orani`, `sosyal_yardim_orani`, `bekleme_ort` | Mahalle profil ortalamaları |
| `randevu` | Mahalledeki eğitim randevusu sayısı |
| `kume` | 0 / 1 (k = 2). Siluet 0,289 — **ayrışma zayıf**, panoda "kesin segment" diye sunma |

### `karar_tablosu.csv`
| Sütun | Anlam |
|---|---|
| `politika` | Taban · yol 1 (sabit oran, eğitimden türetilen oran) · yol 2 (eşik, beklenen gelmeyen Σp) · yol 3 (sınıf ağırlığı + eşik) |
| `boşa giden randevu` | Σ max(K − gelen, 0) — boş kalan slot |
| `yer bulamayan hasta` | Σ max(gelen − K, 0) |
| `toplam maliyet` | boşa giden × c₁ + yer bulamayan × c₂ (**c₁ = 1, c₂ = 2**) |

c₂'yi değiştirip panoyu yeniden hesaplamak için bir "c₂" **parametre dilimleyicisi** ekleyin: `toplam = [boşa giden randevu] + c2 * [yer bulamayan hasta]`. Taban çizgisi (fazla randevu yok): 4.463, c₂'den bağımsız.

## Önerilen 3 pano sayfası

1. **Veri anlayışı** — `veri_temiz`: kartlar (110.522 randevu, gelmeme %20,2); sütun grafiği `hedef` oranı; yaş histogramı (`Age`, 5'lik kutular); `bekleme_gunu` aralığı × gelmeme oranı (0 · 1–3 · 4–7 · 8–14 · 15–30 · 31+); mahalle × gelmeme oranı (en kalabalık 15, sıralı). Dilimleyiciler: `Gender`, `Scholarship`, `SMS_received`.
2. **Pivot / OLAP** — matris görseli: satır `Neighbourhood` (ilk N), sütun `randevu_gunu`, değer `AVERAGE(hedef)`; ek boyut `SMS_received`. Hücre başına randevu sayısını ayrı ölçü olarak göster (küçük hücre = oynak oran). Defterdeki pivot (`In[11]`) ile aynı kırılım.
3. **Karar tablosu + mahalle kümeleri** — `karar_tablosu`: yatay sütun grafiği `toplam maliyet` (politikaya göre), taban çizgisi vurgulu (4.463); tablo: boşa giden / yer bulamayan / toplam. Yanında `mahalle_kumeleri`: dağılım grafiği `gelmeme_orani` × `bekleme_ort`, renk = `kume`; tablo: küme başına mahalle sayısı, randevu, ort. gelmeme. Sayfanın altına **"neye güvenmiyorum"** notu: maliyetler tek bölme/seed için; 4 tohumda ilk satır (Σp ağaç) 448–520, eğitimden türetilen oran 517–613.

Veri notu: tek şehir (Vitória, Brezilya), Nisan–Haziran 2016. Sağlık verisi özel nitelikli kişisel veridir; panoda `PatientId` gösterilmez, veriler kimseyle paylaşılmaz.

# Defter yaması 4: seçilen politika = newsvendor (grup kararı, 10 Aralık). 7b hücresine seçilen satırın çıktısı eklenir (yeniden çalıştırılmalı).
# Kullanım:  python -X utf8 scripts/defter_yama4.py <defter.ipynb>
import re, sys, nbformat
yol = sys.argv[1]; nb = nbformat.read(yol, as_version=4); H = nb.cells

def bul(ipucu, tur=None):
    s = [i for i, c in enumerate(H) if ipucu in "".join(c.source) and (tur is None or c.cell_type == tur)]
    assert len(s) == 1, (ipucu, s); return s[0]
def kaynak(ipucu, tur=None): return "".join(H[bul(ipucu, tur)].source)
def yaz(ipucu, yeni, tur=None): H[bul(ipucu, tur)].source = yeni
def degistir(ipucu, eski, yeni, tur=None):
    k = kaynak(ipucu, tur); assert k.count(eski) == 1, (ipucu, eski[:50], k.count(eski)); yaz(ipucu, k.replace(eski, yeni), tur)

# --- 7b: seçilen satırın çıktısı ---
degistir("7b Ek 1 — maliyete duyarlı K", "newsvendor_tablosu = pd.DataFrame(nv)\nnewsvendor_tablosu",
         "newsvendor_tablosu = pd.DataFrame(nv)\n"
         "# SEÇİLEN politika (c₂ = 2): eğitim günlerinde gelen oranının %66,7'lik yüzdeliği → K = N × o\n"
         "a_secilen = egitim_gunluk.quantile(MALIYET_YER_BULAMAYAN / (MALIYET_BOS_SLOT + MALIYET_YER_BULAMAYAN))\n"
         "secilen_satir = simule(sonuc, lambda g, N: round(N * a_secilen), f\"SEÇİLEN · newsvendor (o = {a_secilen:.4f})\")\n"
         "print(f\"SEÇİLEN politika: o = {a_secilen:.4f} → her 10 yere {10 / a_secilen:.2f} randevu · boşa {secilen_satir['boşa giden randevu']} · \"\n"
         "      f\"yer bulamayan {secilen_satir['yer bulamayan hasta']} · toplam maliyet {secilen_satir['toplam maliyet']:.0f}\")\n"
         "newsvendor_tablosu")
degistir("7b Ek 1 — maliyete duyarlı K", "# Ölçek için EĞİTİM günlerindeki", "# (4 farklı bölmede tekrar: scripts/tohum_newsvendor.py)\n# Ölçek için EĞİTİM günlerindeki")

# --- Seçilen politika ve gerekçesi (tam yeniden yazım) ---
yaz("### 📝 Seçilen politika ve gerekçesi", (
    "### 📝 Seçilen politika ve gerekçesi\n"
    "**Seçtiğimiz politika (grup kararı, 10 Aralık): maliyete duyarlı yüzdelik kuralı (newsvendor).** Her gün için slot sayısı K = N × o; burada o, **eğitim günlerinde \"gelen / randevu\" oranının %66,7'lik yüzdeliğidir** "
    "(%66,7 = c₂/(c₁ + c₂) = 2/3). Eğitimde o = 0,807 → her 10 yere 1 / 0,807 ≈ **12,4 randevu**. Oran test verisine bakılmadan hesaplanıyor ve hasta bazında tahmin yapmıyor (adalet riski yok).\n\n"
    "**Neden bu kural?** Boş slot 1 puan, yer bulamayan hasta 2 puan. Hastayı kapıda bırakmak daha pahalı olduğu için ortalama kadar değil, biraz temkinli randevu veriyoruz: günlerin yaklaşık üçte ikisinde herkese yer yetsin.\n\n"
    "Test günlerinde (c₁ = 1, c₂ = 2; hücre 7b) maliyet **472** (boşa 282 + yer bulamayan 95 × 2). Taban (fazla randevu yok): 4.463 → ≈ %89 azalma.\n\n"
    "| Yol | En iyisi | Maliyet |\n|---|---|---:|\n"
    "| Taban | fazla randevu yok | 4.463 |\n"
    "| Yol 1 · sabit oran | **newsvendor, o = 0,807 (SEÇİLEN)** | **472** |\n"
    "| Yol 1 · sabit oran | eğitimden oran 1,253 (ortalamaya göre; c₂'yi görmez) | 517 |\n"
    "| Yol 2 · eşik kaydırma | ağaç, eşik 0,32 (lojistik, eşik 0,28: 1.688) | 956 |\n"
    "| Yol 3 · sınıf ağırlığı | ağaç ağırlıklı, eşik 0,65 | 1.035 |\n"
    "| (Ek) beklenen gelmeyen = olasılıkların toplamı (Σp) | ağaç | 478 |\n\n"
    "**Neden ilk seçtiğimiz \"eğitimden oran\"dan vazgeçtik?** (1) r = 1/(1 − gelmeme oranı) maliyetten bağımsızdır; c₂ ≈ 3,7'nin üstünde sabit 10→12'ye de kaybeder ve c₂ = 5'te 1.033'e çıkar (tabana göre %76,9; %80 ölçütünü geçemez). "
    "(2) Zamana göre bölmede oran kayınca (%20,9 → %18,4) 1000 randevuda maliyeti 23,4 → 50,0 olur; newsvendor 21,4 → 26,6 (hücre 7c). "
    "(3) 4 farklı bölmede newsvendor 425–557, eğitimden oran 517–613: newsvendor her bölmede daha iyi (`scripts/tohum_newsvendor.py`).\n\n"
    "**Neden model tabanlı bir politika değil?** Test kümesinde günde ortalama ≈ 820 randevu var (medyan 864; en küçük gün bir Cumartesi, 5 randevu); günlük gelmeme oranı hep ≈ %20 (27 günde 0,16–0,23). "
    "Model hastayı tek tek ayırt etse bile günlük toplamı pek değiştirmiyor. En iyi model (Σp ağaç, 478) newsvendordan (472) iyi değil; 4 bölmede newsvendor 425–557, en iyi model 448–520: aralıklar üst üste biniyor. "
    "Eşik ve sınıf ağırlığı yolları bölmeye göre çok oynuyor (ör. ağaç eşiği 787–1.503).\n\n"
    "**c₂'ye duyarlılık (hücre 7b):** Newsvendor c₂ = 1 / 2 / 3 / 5 için **345 / 472 / 524 / 629**; eğitimden oran 345 / 517 / 689 / 1.033; Σp ağaç 311 / 478 / 645 / 979; en iyi sabit oran 636 / 797 / 803 / 815. "
    "Newsvendor c₂ = 2, 3 ve 5'te tablonun en düşük maliyeti; c₂ = 1'de Σp ağaç (311) önde. Eğitimden oranın maliyeti 173 + 172·c₂, 10→12'nin 785 + 6·c₂: ikisi c₂ ≈ 3,7'de başa baş gelir. c₂ = 2 bir varsayım.\n\n"
    "**Zamana göre bölme (hücre 7c):** ilk 20 gün eğitim, son 7 gün test; oranlar yalnız geçmiş günlerden. Test döneminde gelmeme oranı %18,4 (eğitim dönemi %20,9). 1000 randevu başına maliyet: taban 183,8 · sabit 10→12 17,1 · "
    "eğitimden oran 50,0 · **newsvendor 26,6 (816; taban 5.649 → ≈ %86 azalma)** · Σp ağaç 38,9 · Σp lojistik 72,4. Sabit 10→12 bu dönemde en iyisi, ama bu şanstır (rastgele bölmede 797 ile 4. sıradaydı). "
    "Hiçbir politika her bölmede birinci değil; newsvendor oran kayınca en az kötüleşen.\n\n"
    "**Dürüst not:** Bu seçimi (eğitimden oran yerine newsvendor) test sonuçlarını gördükten sonra yaptık; kuralın kendisi (yüzdelik c₂/(c₁ + c₂)) kuramdan geliyor, test'e göre ayarlanmadı.\n"), "markdown")

# --- Etik / Sonuç / kod yorumu ---
degistir("### 📝 Etik değerlendirme", "**Seçtiğimiz politika modelsiz** (sabit oran)", "**Seçtiğimiz politika modelsiz** (newsvendor; eğitimden hesaplanan oran)", "markdown")
degistir("Grup bazlı hata oranları (test kümesi", "# SEÇİLEN POLİTİKA: yol 1 · eğitimden türetilen oran (modelden bağımsız", "# SEÇİLEN POLİTİKA: yol 1 · newsvendor (eğitim günlerinden türetilen oran; modelden bağımsız")

k = kaynak("## 10 · Sonuç, sınırlar ve", "markdown")
def sub(desen, yeni, k):
    s, n = re.subn(desen, lambda m: yeni, k, flags=re.S); assert n == 1, desen; return s
k = sub(r"3\. \*\*Fazla randevu vermek işe yarıyor:\*\*[^\n]*\n",
        "3. **Fazla randevu vermek işe yarıyor:** rastgele bölmede maliyet 4.463 → 472 (≈ %89), oran ≈ 12,4 randevu / 10 yer (newsvendor). Zamana göre bölmede 5.649 → 816 (≈ %86); eğitimden oran kullansaydık 1.536 (≈ %73) olurdu.\n", k)
k = sub(r"4\. \*\*Model sabit orana az katıyor:\*\*[^\n]*\n",
        "4. **Model sabit orana az katıyor:** en iyi model (Σp ağaç) 478, newsvendor 472; 4 bölmede newsvendor 425–557, en iyi model 448–520: aralıklar üst üste biniyor. Newsvendor, eğitimden orandan (517–613) her bölmede daha iyi.\n", k)
k = sub(r"seçtiğimiz politika \(eğitimden oran\) 517–613", "seçtiğimiz politika (newsvendor) 425–557 (eğitimden oran 517–613)", k)
k = sub(r"oran kayıyor ve eğitimden türeyen oran bundan etkileniyor \(hücre 7c\)\.",
        "oran kayıyor. Zaman bölmesinde 1000 randevuda newsvendor 26,6, eğitimden oran 50,0 (hücre 7c): newsvendor da kötüleşiyor, ama en az.", k)
k = sub(r"Seçtiğimiz oran eğitimden türetildiği için bundan etkilenmiyor, ama onu seçme kararımız da test'i gördükten sonra verildi\.",
        "Seçtiğimiz kural (newsvendor) eğitimden türetildiği için eşik/oran ızgarasından etkilenmiyor, ama onu (eğitimden oran yerine) seçme kararımız test sonuçlarını gördükten sonra verildi.", k)
yaz("## 10 · Sonuç, sınırlar ve", k, "markdown")

nbformat.write(nb, yol); print("yama4 tamam:", yol)

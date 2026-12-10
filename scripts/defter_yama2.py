# Defter yaması 2: yeni deney sonuçlarına dayanan metin güncellemeleri (sayılar defter çıktısından: hücre 5.3b, 7b, 7c, 7d, 9b).
# Kullanım:  python -X utf8 scripts/defter_yama2.py <defter.ipynb>
import re, sys, nbformat

yol = sys.argv[1]
nb = nbformat.read(yol, as_version=4)
H = nb.cells


def bul(ipucu, tur=None):
    s = [i for i, c in enumerate(H) if ipucu in "".join(c.source) and (tur is None or c.cell_type == tur)]
    assert len(s) == 1, (ipucu, s)
    return s[0]


def kaynak(ipucu, tur=None):
    return "".join(H[bul(ipucu, tur)].source)


def yaz(ipucu, yeni, tur=None):
    H[bul(ipucu, tur)].source = yeni


# --- Apriori yorumu ---
k = kaynak("4b Birliktelik kuralları")
assert "8 anlamlı kural çıkıyor" in k
yaz("4b Birliktelik kuralları", k.replace("8 anlamlı kural çıkıyor", "5 kural çıkıyor (yalnız sonucu {gelmedi} olanlar)"))

# --- 5.3b hücresi: 'gelmeyecek' diyen yapraklar da yazdırılsın ---
k = kaynak("5.3b Teslim edilen DERİNLİK-5")
if "gelmeyecek' diyen (oran > 0,5) yapraklar" not in k:
    k += ("\nprint(\"\\n'Gelmeyecek' diyen (oran > 0,5) yapraklar:\")\n"
          "print(yaprak_tablosu[yaprak_tablosu[\"gelmeme oranı\"] > 0.5].to_string(index=False))\n"
          "print(\"\\nAynı gün (bekleme ≤ 0,5) en kalabalık yaprak:\")\n"
          "print(yaprak_tablosu[yaprak_tablosu[\"kural\"].str.startswith(\"bekleme_gunu ≤ 0.5\")].sort_values(\"eğitimde hasta\", ascending=False).head(1).to_string(index=False))")
    yaz("5.3b Teslim edilen DERİNLİK-5", k)

# --- Modelin bir kuralı (derinlik-5 ağaçtan) ---
k = kaynak("### 📝 Modelin bir kuralı, insan dilinde", "markdown")
bas = k.split("Ağacın kuralı:")[0]
yeni = bas + (
    "Teslim edilen **derinlik-5 ağacın** (32 yaprak; hücre 5.3b) kuralları. Ağaçtaki eşikler ölçeklenmiş z-skorudur; ham birime şöyle çevrildi: ham = z × standart sapma + eğitim ortalaması "
    "(gün: z × 15,28 + 10,19; yaş: z × 23,08 + 37,1).\n\n"
    "- **\"Gelmez\" yönündeki kural:** \"Randevu en az 1 gün sonraya verilmiş, hasta 44 yaşında ya da daha genç, bekleme 22 günden uzun ve hasta SMS almamışsa, eğitimde bu gruptaki 3.347 hastanın %44,2'si gelmemiş (genel %20).\" "
    "Ağaç bu gruba 0,50 eşiğinde yine de \"gelmeyecek\" demiyor, çünkü oran 0,50'nin altında; 0,50'de yalnızca üç küçük yaprağa (1, 48 ve 51 hasta) diyor. Bu kural eşik 0,32'ye indirilince (yol 2) devreye giriyor.\n"
    "- **\"Gelir\" yönündeki kural:** \"Randevu aynı gün alınmışsa, hasta 22 yaşında ya da daha büyükse ve mahalle SANTOS DUMONT, SÃO PEDRO ya da DA PENHA değilse (eğitimde 19.023 hasta) yalnızca %3,1'i gelmemiş.\"\n")
yaz("### 📝 Modelin bir kuralı, insan dilinde", yeni, "markdown")

# --- Seçilen politika ve gerekçesi ---
k = kaynak("### 📝 Seçilen politika ve gerekçesi", "markdown")
bas = k.split("**Neden model değil sabit oran?**")[0]
yeni = bas + (
    "**Neden model değil sabit oran?** Test kümesinde günde ortalama ≈ 820 randevu var (medyan 864; en küçük gün bir Cumartesi, 5 randevu); günlük gelmeme oranı hep ≈ %20 (27 günde 0,16–0,23). "
    "Sabit oran bunu zaten yakalıyor; model hastayı tek tek ayırt etse bile günlük toplamı pek değiştirmiyor. En iyi model (478) sabit orandan (517) yalnız ≈ 40 puan iyi; "
    "4 farklı bölmede sabit oran 517–613, en iyi model 448–520: aralıklar üst üste biniyor (4 bölme: `scripts/tohum2.py`). Eşik ve sınıf ağırlığı yolları bölmeye göre çok oynuyor (ör. ağaç eşiği 787–1.503).\n\n"
    "**c₂'ye duyarlılık (hücre 7b):** Sabit oranlar arasında c₂ = 1'de 10→13, c₂ ≥ 2'de 10→12 en iyisidir. Eğitimden oranın maliyeti 173 + 172·c₂, 10→12'nin maliyeti 785 + 6·c₂; ikisi **c₂ ≈ 3,7'de başa baş** gelir, "
    "c₂ bunun üstüne çıkınca 10→12 daha iyidir. c₂ = 5'te eğitimden oran 1.033'tür: tabana göre yalnız %76,9 azalma, yani başarı ölçütümüz olan \"en az %80 azalma\"yı geçemez. "
    "Tablonun tamamında c₂ = 1, 2, 3 için birinci Σp ağaç, ikinci eğitimden oran; c₂ = 5'te sabit 10→12 (815) birinci. c₂ = 2 bir varsayım.\n\n"
    "**Ek bulgu 1 — maliyete duyarlı kural (newsvendor, hücre 7b):** r = 1/(1 − gelmeme) c₂'yi hiç görmez. Kuramsal en iyi slot sayısı, gelen hasta sayısının **c₂/(c₁ + c₂) yüzdeliğidir** (c₂ = 2 için %66,7). "
    "Eğitim günlerindeki \"gelen / randevu\" oranının bu yüzdeliğini alıp (test'e bakmadan) K = N × o oran yaptık. Maliyet, c₂ = 1 / 2 / 3 / 5 için **345 / 472 / 524 / 629**; "
    "eğitimden oran 345 / 517 / 689 / 1.033, Σp ağaç 311 / 478 / 645 / 979, en iyi sabit oran 636 / 797 / 803 / 815. c₂ = 2'de tablonun en düşük maliyeti (472) bu kural.\n\n"
    "**Ek bulgu 2 — zamana göre bölme (hücre 7c):** Rastgele bölmede eğitim ve test aynı 27 günü paylaşıyor; oysa gerçek kullanımda geçmişle geleceği planlarsınız. İlk 20 günü eğitim, son 7 günü test yaptık; "
    "oranları yalnız geçmiş günlerden hesapladık. Test döneminde gelmeme oranı %18,4'e düştü (eğitim döneminde %20,9): oran kaydı. 1000 randevu başına maliyet: taban 183,8 · sabit 10→12 **17,1** · "
    "geçmişten oran (r = 1,264) **50,0** · newsvendor **26,6** · Σp ağaç 38,9 · Σp lojistik 72,4. Rastgele bölmede eğitimden oran 23,4 idi. "
    "Yani seçtiğimiz oran gerçek kullanıma yakın bölmede ≈ 2 kat kötüleşiyor (1.536; taban 5.649 → yalnız ≈ %73 azalma, %80 ölçütünün altında); newsvendor 816 ile ≈ %86 azalma sağlıyor ve ölçütü geçiyor.\n\n"
    "**ÖNERİ (grup onayı bekliyor):** ana politikayı newsvendor kuralına çevirmek. Gerekçe: eğitimden hesaplanıyor, modelsiz (hasta bazında damga yok), c₂'yi kullanıyor, c₂ = 2'de rastgele bölmede en düşük maliyeti (472) veriyor "
    "ve zaman bölmesinde oran kayınca daha dayanıklı. Dürüst not: bu öneriyi test sonuçlarını gördükten sonra yapıyoruz; kuralın kendisi (yüzdelik c₂/(c₁+c₂)) kuramdan geliyor, test'e göre ayarlanmadı.\n")
yaz("### 📝 Seçilen politika ve gerekçesi", yeni, "markdown")

# --- Etik değerlendirme: bedeli kim ödüyor + hücre göndermesi ---
k = kaynak("### 📝 Etik değerlendirme", "markdown")
assert "Aşırı rezervasyonun bedelini kim ödüyor" not in k
k = k.replace("Bu yüzden **`Scholarship` modelden çıkarıldı.**", "Bu yüzden **`Scholarship` modelden çıkarıldı** (karşılaştırma tablosu: hücre 9b).")
k = k.rstrip("\n") + (
    "\n- **Aşırı rezervasyonun bedelini kim ödüyor?** Yer bulamayan hasta rastgele biri değildir; o gün geç gelen hastadır (uzaktan gelen, toplu taşımaya bağlı, yaşlı olabilir). "
    "Politika modelsiz olsa bile bu hastalar yükü taşır. Veride varış saati ve ulaşım bilgisi yok, bu yüzden bu etkiyi ölçemiyoruz; yalnız not düşüyoruz. "
    "Azaltma önerisi: yer bulamayan hastaya aynı gün/ertesi gün öncelikli yeniden randevu ve fazla randevuyu yalnızca uzun bekleyen (gelmeme %33) randevulara uygulamak.\n")
yaz("### 📝 Etik değerlendirme", k, "markdown")

# --- Sonuç ve neye güvenmiyorum ---
k = kaynak("## 10 · Sonuç, sınırlar ve", "markdown")
def sub(desen, yeni, k):
    s, n = re.subn(desen, lambda m: yeni, k, flags=re.S)
    assert n == 1, desen
    return s

k = sub(r"3\. \*\*Fazla randevu vermek işe yarıyor:\*\*[^\n]*\n",
        "3. **Fazla randevu vermek işe yarıyor:** rastgele bölmede maliyet 4.463 → 517 (≈ %88), oran ≈ 12,5 randevu / 10 yer. Zamana göre bölmede aynı kural 1.536 (taban 5.649, ≈ %73): kazanç sürüyor ama oran kayınca azalıyor.\n", k)
k = sub(r"4\. \*\*Model sabit orana az katıyor:\*\*[^\n]*\n",
        "4. **Model sabit orana az katıyor:** en iyi model 478, sabit oran 517; fark bölmeye göre oynayan kadar küçük. c₂'yi gören yüzdelik kuralı (newsvendor) rastgele bölmede 472, zaman bölmesinde 816 ile her ikisinde de daha güvenli.\n", k)
k = sub(r"- \*\*Bölme türü:\*\*.*?Bkz\. `SONUCLAR\.md`\.\)\n",
        "- **Bölme türü (hücre 7d):** katmanlı rastgele bölmede 10.436 hasta hem eğitimde hem testte; hasta bazlı bölmede sonuç neredeyse aynı (ağaç PR-AUC 0,335 → 0,336; lojistik 0,306 → 0,299). "
        "Zamana göre bölmede ikisi de düşüyor (ağaç 0,297; lojistik 0,284): model başka döneme taşındığında zayıflıyor. Üstelik test dönemindeki gelmeme oranı %18,4, eğitim dönemindeki %20,9: oran kayıyor ve eğitimden türeyen oran bundan etkileniyor (hücre 7c).\n", k)
k = sub(r"- \*\*Test üzerinde seçim:\*\*[^\n]*\n",
        "- **Test üzerinde seçim:** eşik ızgarası, oran listesi, c₂ ve `MAHALLE_MIN_SIKLIK` test sonuçlarına bakılarak ayarlandı; en iyi satırın maliyeti bu yüzden biraz iyimser. "
        "Seçtiğimiz oran eğitimden türetildiği için bundan etkilenmiyor, ama onu seçme kararımız da test'i gördükten sonra verildi.\n"
        "- **`SMS_received` karar anında bilinmeyebilir:** aşırı rezervasyon kararı randevu verilirken alınır, SMS ise sonradan gönderilir. Modele giren SMS bilgisi bu yüzden hafif zamansal sızıntı adayıdır; "
        "modelsiz politikayı (sabit oran, newsvendor) etkilemez, Σp ve eşik yollarını etkileyebilir.\n"
        "- **Aşırı rezervasyonun bedeli:** yer bulamayan hasta çoğunlukla geç gelen hastadır; yükün kime düştüğünü bu veriyle ölçemiyoruz (bkz. Etik bölümü).\n", k)
yaz("## 10 · Sonuç, sınırlar ve", k, "markdown")

nbformat.write(nb, yol)
print("yama2 tamam:", yol)

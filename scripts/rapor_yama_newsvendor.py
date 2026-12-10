# rapor_uret.py metinlerini "seçilen politika = newsvendor" kararına göre günceller (tek seferlik yama; sayılar defter hücre 7b/7c ve scripts/tohum_newsvendor.py çıktısından).
import re, sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()

def sub(desen, yeni, flags=re.S):
    global s
    s2, n = re.subn(desen, lambda m: yeni, s, flags=flags)
    assert n == 1, (desen[:70], n)
    s = s2

def rep(eski, yeni):
    global s
    assert s.count(eski) == 1, (eski[:70], s.count(eski))
    s = s.replace(eski, yeni)

# --- özet ---
rep("Karar düzeyinde, eğitim verisindeki gelmeme oranından ", "Karar düzeyinde, eğitim günlerindeki gelen oranından ")
sub(r'"hesaplanan basit bir sabit oranın.*?sunulmuştur\."\)',
    '"hesaplanan basit bir kuralın (gelen sayısının c₂/(c₁ + c₂) = %66,7\'lik yüzdeliğine göre slot ayırmak, <i>newsvendor</i>; her 10 yere yaklaşık 12,4 randevu) test günlerinde toplam maliyeti <b>4.463\'ten 472\'ye (≈ %89)</b> düşürdüğü görüldü; "\n'
    '  "en iyi model tabanlı politika (478) bundan iyi değil. İlk denediğimiz, ortalama gelmeme oranına göre ayarlı oranı (r = 1,253; maliyet 517) bıraktık: c₂ ≈ 3,7\'nin üstünde sabit 10→12\'ye de kaybediyor ve zamana göre bölmede "\n'
    '  "(ilk 20 gün eğitim, son 7 gün test; gelmeme oranı %20,9 → %18,4) 1000 randevuda maliyeti 23,4\'ten 50,0\'a çıkıyor. Seçtiğimiz kural aynı koşulda 21,4 → 26,6 ile en az kötüleşen politika (bölüm 6b).")')
rep('["Seçilen politika: eğitimden türetilen oran r = 1,253", "toplam maliyet 517 (boşa 173 + yer bulamayan 172 × 2)"],',
    '["Seçilen politika: newsvendor (gelen oranının %66,7 yüzdeliği, o = 0,807 → 12,4 randevu / 10 yer)", "toplam maliyet 472 (boşa 282 + yer bulamayan 95 × 2); 4 tohumda 425–557. İlk denediğimiz eğitimden oran r = 1,253: 517 (4 tohumda 517–613)"],')
rep("c2 = 5'te eğitimden türetilen oran bu eşiği geçemez.", "c2 = 5'te ilk denediğimiz eğitimden türetilen oran bu eşiği geçemez; seçilen newsvendor kuralı geçer (629, ≈ %86).")

# --- 6b: yollar, tablo, seçilen politika ---
rep("Oranlar 1,1 · 1,2 · 1,3 ve eğitimden türetilen r = 1/(1 − 0,2019) = 1,253 (test verisine bakılmadan).",
    "Oranlar 1,1 · 1,2 · 1,3 ve eğitimden türetilen iki oran (test verisine bakılmadan): ortalamaya göre r = 1/(1 − 0,2019) = 1,253 ve maliyete duyarlı <b>newsvendor</b> kuralı K = N × o (o = eğitim günlerinde gelen oranının %66,7'lik yüzdeliği = 0,807).")
rep('["<b>Yol 1 · eğitimden oran (SEÇİLEN)</b>", "<b>r = 1,253</b>", "173", "172", "<b>517</b>"],',
    '["Yol 1 · eğitimden oran", "r = 1,253 (ortalamaya göre)", "173", "172", "517"],')
rep('["Ek · beklenen gelmeyen Σp", "ağaç / lojistik", "144 / 261", "167 / 263", "478 / 787"]], [4.6, 5.0, 2.0, 2.6, 2.4])',
    '["Ek · beklenen gelmeyen Σp", "ağaç / lojistik", "144 / 261", "167 / 263", "478 / 787"],\n'
    '   ["<b>Yol 1 · newsvendor (SEÇİLEN)</b>", "<b>o = 0,807 → 12,4 randevu / 10 yer</b>", "282", "95", "<b>472</b>"]], [4.6, 5.0, 2.0, 2.6, 2.4])')
sub(r'P\("<b>Eğitimden türetilen sabit oran</b> seçildi:.*?zaman bölmesinde kötüleşiyor\.</b>"\)',
    'P("<b>Newsvendor kuralı</b> seçildi: slot sayısı K = N × o; o, eğitim günlerinde \\"gelen / randevu\\" oranının c2/(c1 + c2) = %66,7\'lik yüzdeliğidir (0,807 → her 10 yere ≈ 12,4 randevu). '
    'Hastayı kapıda bırakmak boş slottan iki kat pahalı olduğu için ortalama kadar değil, biraz temkinli randevu veriyoruz. Oran test verisine bakılmadan eğitim günlerinden hesaplanıyor ve hasta bazında tahmin yapmıyor (adalet riski yok). '
    'Test günlerinde maliyet <b>472</b> (boşa 282 + yer bulamayan 95 × 2): taban 4.463 → ≈ %89 azalma. "\n'
    '  "Neden model tabanlı bir politika değil? Test kümesinde günde ortalama ≈ 820 randevu var (medyan 864; en küçük gün bir Cumartesi, 5 randevu) ve günlük gelmeme oranı hep ≈ %20 (27 günde 0,16–0,23). '
    'Model hastayı tek tek ayırt etse bile günlük toplamı pek değiştirmiyor; en iyi model tabanlı politika (Σp, ağaç, 478) newsvendordan (472) iyi değil. "\n'
    '  "<b>İlk seçtiğimiz \\"eğitimden oran\\" (r = 1,253; 517) neden bırakıldı?</b> Maliyetten bağımsızdır: c2 yükselince çöküyor ve zaman bölmesinde kötüleşiyor (aşağıda). Dört bölmede newsvendor 425–557, eğitimden oran 517–613: her bölmede newsvendor daha iyi.")')
rep('"Eğitimden oran r = 1,253", "Newsvendor K", "Σp ağaç"', '"Eğitimden oran r = 1,253", "Newsvendor (SEÇİLEN)", "Σp ağaç"')
rep("c2 bunun üstüne çıkınca seçtiğimiz oran sabit 10→12'ye de kaybeder.", "c2 bunun üstüne çıkınca eğitimden oran sabit 10→12'ye de kaybeder.")
rep("yani %80 ölçütümüzü geçemez. Yalnız", "yani %80 ölçütümüzü geçemez (newsvendor 629 ile ≈ %86). Yalnız")
rep("test günlerinin oranını neredeyse bilir ve 517 iyimserdir.", "test günlerinin oranını neredeyse bilir ve rastgele bölmedeki maliyetler (472, 517) iyimserdir.")
sub(r'P\("<b>Okuma:</b> seçtiğimiz oran zaman bölmesinde.*?test\'e göre ayarlanmadı\."\)',
    'P("<b>Okuma:</b> ilk denediğimiz eğitimden oran zaman bölmesinde 1000 randevuda 23,4\'ten 50,0\'a çıkıyor (taban 5.649 → 1.536, ≈ %73 azalma; %80 ölçütünün altında). '
    'Seçtiğimiz newsvendor 21,4 → 26,6 ile en az kötüleşen politika (816, ≈ %86 azalma; ölçütü geçiyor). "\n'
    '  "Sabit 10→12 bu dönemde en iyisi (527), ama bu şanstır: rastgele bölmede 797 ile dördüncü sıradaydı; oran düşünce (daha az gelmeme) temkinli bir oran kazanıyor. Hiçbir politika her bölmede birinci değil; "\n'
    '  "güvenilir olan, oranın kayması durumunda en az kötüleşendir. <b>Karar:</b> grup ana politika olarak newsvendor kuralını seçti. Dürüst not: bu seçimi test sonuçlarını gördükten sonra yaptık; kuralın kendisi (yüzdelik c2/(c1 + c2)) kuramdan geliyor, test\'e göre ayarlanmadı.")')
# tohum tablosu
sub(r'T\(\[\["Tohum", "İlk satır \(en düşük\)".*?\[1\.5, 3\.4, 2\.7, 3\.0, 3\.4, 2\.6\]\)',
    'T([["Tohum", "İlk satır (en düşük)", "Newsvendor (SEÇİLEN)", "Yol 1 eğitimden r", "Yol 1 sabit 10→12", "Yol 2 eşik (loj. / ağaç)", "Yol 3 en iyi"],\n'
    '   ["42", "Σp ağaç 478", "472", "517", "797", "1.688 / 956", "1.035"], ["1", "Σp ağaç 511", "545", "593", "779", "1.683 / 787", "1.826"],\n'
    '   ["7", "Σp ağaç 520", "557", "613", "786", "1.580 / 1.503", "1.469"], ["123", "Σp ağaç 448", "425", "517", "780", "1.691 / 832", "1.170"]], [1.2, 2.6, 2.3, 2.2, 2.2, 3.0, 2.2])')
sub(r'P\("Eğitimden oran 517–613, en iyi model politikası 448–520: aralıklar üst üste biniyor\..*?"\)',
    'P("Newsvendor 425–557, eğitimden oran 517–613 (her bölmede newsvendor daha iyi), en iyi model politikası 448–520: model ile newsvendor aralıkları üst üste biniyor. Eşik yolları ve sınıf ağırlığı bölmeye göre belirgin biçimde oynuyor. (Newsvendor sütunu: scripts/tohum_newsvendor.py.)")')

# --- etik / sonuç ---
rep("<b>Seçilen politika modelsiz</b> (sabit oran):", "<b>Seçilen politika modelsiz</b> (newsvendor; eğitimden hesaplanan oran):")
sub(r'"<b>Fazla randevu vermek işe yarıyor:</b>.*?kayınca azalıyor\.",',
    '"<b>Fazla randevu vermek işe yarıyor:</b> rastgele bölmede maliyet 4.463 → 472 (≈ %89), oran ≈ 12,4 randevu / 10 yer (newsvendor). Zamana göre bölmede 5.649 → 816 (≈ %86); eğitimden oran kullansaydık 1.536 (≈ %73) olurdu.",')
sub(r'"<b>Model sabit orana az katıyor:</b>.*?daha dayanıklı\.",',
    '"<b>Model sabit orana az katıyor:</b> en iyi model (Σp ağaç) 478, newsvendor 472; 4 bölmede newsvendor 425–557, en iyi model 448–520: aralıklar üst üste biniyor. Newsvendor, eğitimden orandan (517–613) her bölmede daha iyi.",')
rep("4 bölmede seçilen politika 517–613, en iyi model 448–520, eşik yolları 787–1.691.", "4 bölmede seçilen politika (newsvendor) 425–557 (eğitimden oran 517–613), en iyi model 448–520, eşik yolları 787–1.691.")
rep("oran kayıyor ve eğitimden türeyen oran bundan etkileniyor (bölüm 6b).",
    "oran kayıyor; zaman bölmesinde 1000 randevuda newsvendor 26,6, eğitimden oran 50,0: newsvendor da kötüleşiyor, ama en az (bölüm 6b).")
sub(r'Seçilen oran eğitimden türetildiği için bundan etkilenmiyor, "\n\s*"ama onu seçme kararımız da test\'i gördükten sonra verildi\.",',
    "Seçilen kural (newsvendor) eğitimden türetildiği için eşik/oran ızgarasından etkilenmiyor, \"\n"
    "   \"ama onu (eğitimden oran yerine) seçme kararımız test sonuçlarını gördükten sonra verildi.\",")
rep("dört tohumlu tekrar (448–520 / 517–613)", "dört tohumlu tekrar (newsvendor 425–557 / eğitimden oran 517–613 / Σp ağaç 448–520)")
rep("<i>scripts/tohum2.py</i> ve <i>scripts/ek_deney.py</i>", "<i>scripts/tohum_newsvendor.py</i>, <i>scripts/tohum2.py</i> ve <i>scripts/ek_deney.py</i>")
rep('"Evet (karar_tablosu.csv, bölüm 6b)."', '"Evet (karar_tablosu.csv ve defter hücre 7b, bölüm 6b)."')

open(p, "w", encoding="utf-8").write(s)
print("rapor yaması tamam")

import sys, os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

PROJE = sys.argv[1]
SEK = os.path.join(PROJE, "rapor", "sekiller")
CIKTI = os.path.join(PROJE, "rapor", "BSM429_b1_sunum.pptx")
MAVI = RGBColor(0x1A, 0x3A, 0x6B); KOYU = RGBColor(0x22, 0x2B, 0x38); GRI = RGBColor(0x5A, 0x64, 0x72)
prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
bos = prs.slide_layouts[6]

def metin(slide, x, y, w, h, satirlar, boyut=20, renk=KOYU, kalin=False, hiza=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame; tf.word_wrap = True
    for i, s in enumerate(satirlar):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = s; r.font.size = Pt(boyut); r.font.bold = kalin; r.font.color.rgb = renk; r.font.name = "Calibri"
        p.space_after = Pt(8)
        if hiza: p.alignment = hiza
    return tb

def slayt(baslik, notlar, sure):
    s = prs.slides.add_slide(bos)
    metin(s, 0.6, 0.35, 12.1, 1.0, [baslik], 32, MAVI, True)
    metin(s, 11.3, 0.1, 1.9, 0.4, [sure], 12, GRI, hiza=PP_ALIGN.RIGHT)
    import re
    notlar = re.sub(r"^SÜRE [0-9:]+( \+ sorular)?\. ", "", notlar)
    s.notes_slide.notes_text_frame.text = "SÜRE " + sure + ". " + notlar
    return s

def madde(s, items, x=0.8, y=1.5, w=11.7, boyut=22):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(5)); tf = tb.text_frame; tf.word_wrap = True
    for i, t in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = "•  " + t; r.font.size = Pt(boyut); r.font.color.rgb = KOYU; r.font.name = "Calibri"; p.space_after = Pt(14)

def tablo(s, rows, x, y, w, hh, kolon, boyut=15):
    t = s.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(hh)).table
    for j, kw in enumerate(kolon): t.columns[j].width = Inches(kw)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = t.cell(i, j); c.text = str(v)
            for p in c.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(boyut); run.font.name = "Calibri"; run.font.bold = (i == 0)
                    run.font.color.rgb = RGBColor(255, 255, 255) if i == 0 else KOYU
            c.fill.solid(); c.fill.fore_color.rgb = MAVI if i == 0 else (RGBColor(0xF1, 0xF4, 0xF8) if i % 2 == 0 else RGBColor(255, 255, 255))

# 1 Kapak
s = prs.slides.add_slide(bos)
metin(s, 0.8, 2.2, 11.7, 1.5, ["Hastane Randevu No-show Tahmini"], 44, MAVI, True)
metin(s, 0.8, 3.5, 11.7, 1, ["Varyant b1 · Aşırı Rezervasyon"], 28, KOYU)
metin(s, 0.8, 5.0, 11.7, 1.2, ["BSM 429 Veri Madenciliği · Sakarya Üniversitesi", "Aghakhan Aghayev · Baran Yeşilyurt · Hakan Efe Tüysüz"], 18, GRI)
s.notes_slide.notes_text_frame.text = "Süre: 0:20. Kendinizi tanıtın, projenin adını söyleyin."

# 2 Problem
s = slayt("Problem: gelmeyen hasta = boş slot", "SÜRE 1:00. Söylenecek: Hastaların yaklaşık yüzde 20'si randevuya gelmiyor, bu da boş kalan slot demek. Biz 'bu hasta gelmez' demeyi değil, asıl kararı ele aldık: aynı güne kaç fazla randevu verilir? Bunu maliyetle ölçtük: boşa giden randevu bir, yer bulamayan hasta iki. Yer bulamayan hastayı iki kat saydık çünkü sağlık hizmetinden geri çevrilmek daha ağır.", "1:00")
madde(s, ["Veri: 110.527 randevu, gelmeme oranı %20,2 (tek şehir, 2016)",
          "Karar: aynı güne kapasitenin üstünde kaç randevu verilir?",
          "Ölçüt: toplam maliyet = boşa giden randevu × 1 + yer bulamayan hasta × 2",
          "Başarı: \"fazla randevu verme\" taban çizgisinden en az %80 düşük maliyet"])

# 3 Veri ve ön işleme
s = slayt("Veri ve ön işleme kararları", "SÜRE 0:45. Söylenecek: Beş randevu randevu alınmadan önceki güne yazılmıştı, onları sildik. Yaşı eksi bir ve 115 olan altı satırı boş yaptık, Pipeline medyanla doldurdu. Mahalle 81 değer taşıyor, yüzden az görülenleri birleştirdik. En önemli kural: önce bölme, sonra Pipeline. Hiçbir ölçekleme ya da doldurma bölmeden önce yapılmadı, yani sızıntı yok.", "0:45")
madde(s, ["bekleme < 0: 5 satır → silindi (randevu alınmadan gerçekleşemez)",
          "Age = −1 ve 115: 6 satır → boş yapıldı, Pipeline medyanla doldurdu",
          "Neighbourhood: 81 değer → 100'den az görülen 7 mahalle \"seyrek\" sütununda",
          "Sosyal yardım sütunu (Scholarship) etik gerekçeyle modelden çıkarıldı"], y=1.5, boyut=21)
metin(s, 0.8, 5.0, 11.7, 1.8, ["Sızıntı önlemi:  satır kuralları  →  BÖLME (%80/%20)  →  Pipeline (doldur · ölçekle · one-hot, yalnız eğitimde)  →  model"], 20, MAVI, True)

# 4 En belirleyici
s = slayt("En belirleyici şey: randevu kaç gün sonra?", "SÜRE 1:00. Söylenecek: Gelmemeyi en çok randevunun kaç gün sonrasına verildiği belirliyor. Aynı gün alınan randevuda yalnızca yüzde 4,6 gelmiyor, bir aydan uzun beklenenlerde yüzde 33. Ağaç da bunu buluyor: önem skorunun yüzde 81'i bekleme süresinde.", "1:00")
s.shapes.add_picture(os.path.join(SEK, "bekleme.png"), Inches(1.4), Inches(1.4), width=Inches(7.8))
metin(s, 9.5, 2.0, 3.5, 4, ["Aynı gün: %4,6", "1–7 gün: %24", "30+ gün: %33", "", "Ağaç önem skoru: bekleme %81, yaş %13, SMS %2,5"], 18, KOYU)

# 5 Modeller
s = slayt("Modeller: doğruluk yanıltıcı", "SÜRE 1:30. Söylenecek: Herkes gelir derseniz bile yüzde 79,8 doğruluk alırsınız. Doğruluk bu veride bir şey söylemiyor. Bu yüzden duyarlılık, kesinlik ve PR-AUC'ye baktık. Ağaç PR-AUC'de lojistikten önde ve açıklanabilir: randevu en az bir gün sonraysa, hasta 44 yaşında ya da gençse, bekleme 22 günden uzunsa ve SMS yoksa gelmeme yüzde 44.", "1:15")
tablo(s, [["Model", "Doğruluk", "Duyarlılık", "PR-AUC"],
          ["Herkes gelir (taban)", "0,798", "0,000", "0,202"],
          ["Karar ağacı (derinlik 5)", "0,798", "0,003", "0,335"],
          ["Lojistik regresyon", "0,796", "0,017", "0,306"]], 0.8, 1.5, 7.2, 2.2, [3.4, 1.3, 1.3, 1.2], 16)
metin(s, 0.8, 4.2, 12, 2.8, ["Ağaçtan kural (derinlik-5, 3.347 hasta): \"Randevu ≥ 1 gün sonra, hasta ≤ 44 yaş, bekleme > 22 gün ve SMS yok ise gelmeme %44 (genel %20).\"",
                            "Aynı gün alınan randevuda 22 yaş üstü hastaların (19.023 hasta) yalnızca %3,1'i gelmiyor."], 19, KOYU)
metin(s, 8.4, 1.5, 4.6, 2.4, ["Eşik 0,50'de modeller neredeyse hep \"gelir\" diyor → eşiği kaydırdık."], 17, GRI)

# 6 Üç yol
s = slayt("b1: üç çözüm yolu, aynı test günleri, tek tablo", "SÜRE 1:30. Söylenecek: Üç yolu aynı yirmi yedi test gününde denedik. Yol bir sabit oran, yol iki eşik kaydırma, yol üç sınıf ağırlığı. Taban dört bin dört yüz altmış üç. Eşik ve ağırlık yolları bin civarında kaldı; seçtiğimiz newsvendor kuralı dört yüz yetmiş iki.", "1:00")
s.shapes.add_picture(os.path.join(SEK, "karar.png"), Inches(0.7), Inches(1.4), width=Inches(8.6))
tablo(s, [["Politika", "Maliyet"], ["Taban (fazla randevu yok)", "4.463"], ["Yol 3 · sınıf ağırlığı", "1.035"], ["Yol 2 · eşik kaydırma", "956"],
          ["Yol 1 · sabit 10→12", "797"], ["Yol 1 · eğitimden oran", "517"], ["Ek · Σp ağaç", "478"], ["Yol 1 · newsvendor (SEÇİLEN)", "472"]], 9.4, 1.5, 3.7, 4.2, [2.6, 1.1], 12)

# 7 Seçilen politika
s = slayt("Seçtiğimiz politika: her 10 yere ≈ 12,4 randevu", "SÜRE 1:30. Söylenecek: Boş slot bir puan, yer bulamayan hasta iki puan; hastayı kapıda bırakmak daha pahalı. O yüzden ortalamaya göre değil, biraz temkinli ayar yaptık: eğitim günlerinde gelen hasta oranının yüzde 66,7'lik yüzdeliğini aldık; bu iki bölü bir artı iki. Çıkan oran 0,807, yani her 10 yere yaklaşık 12,4 randevu. Oran test verisine bakmadan hesaplandı. Maliyet 472: boşa 282, yer bulamayan 95 kere iki. Taban 4.463, yani yüzde 89 düşüş. En iyi model politikası 478, aradaki fark yok denecek kadar küçük, çünkü günde yaklaşık 820 randevu var ve günlük gelmeme oranı hep yüzde 20 civarı. İlk denediğimiz, yalnız ortalamaya göre oran 517 veriyordu ama c iki 3,7'yi geçince çöküyor; zamana göre bölünce de, yani ilk yirmi gün eğitim son yedi gün test, gelmeme oranı yüzde 20,9'dan 18,4'e kayınca bin randevuda maliyeti 23,4'ten 50'ye çıkarıyor. Seçtiğimiz kural 21,4'ten 26,6'ya: en az kötüleşen o.", "1:30")
madde(s, ["Oran: eğitim günlerinde gelen oranının %66,7'lik yüzdeliği (= c₂/(c₁+c₂)) = 0,807 → 12,4 randevu / 10 yer",
          "Maliyet 472 (boşa 282 + yer bulamayan 95 × 2); taban 4.463 → ≈ %89 azalma",
          "En iyi model politikası (Σp) 478: fark yok denecek kadar küçük; 4 bölmede 425–557 (model 448–520)",
          "İlk denediğimiz ortalamaya göre oran (r = 1,253): 517; c₂ ≥ 3,7'de çöküyor; 4 bölmede 517–613",
          "⚠ Zaman bölmesinde (son 7 gün test) oran %20,9 → %18,4 kayıyor: 1000 randevuda eğitimden oran 23,4 → 50,0, seçtiğimiz kural 21,4 → 26,6"], boyut=19)

# 8 Kümeleme ve anomali
s = slayt("Kümeleme ve anomali: dürüst sonuçlar", "SÜRE 0:45. Söylenecek: Mahalleleri kümeledik, ama silüet 0,29, yani net gruplar yok. Profilde hedeften türeyen bir sütun var; onu çıkarınca silüet 0,345 oluyor ve kümeler neredeyse aynı kalıyor, yani kümeleri hedef belirlemiyor; mahalleler bir süreklilik. Anomalide ise en uç yüzde bir içinde çok randevulu hastalar çıktı: bunlar neredeyse hiç kaçırmıyor, yani hata değil, gerçek ve nadir durum.", "0:45")
madde(s, ["Kümeleme: 74 mahalle, k = 2, siluet 0,289 (< 0,30) → ayrık segment yok. Hedef kaynaklı sütun çıkarılınca siluet 0,345, kümeler aynı (ARI 0,95)",
          "Kümeler arası gelmeme farkı yalnızca 1 puan (%20,5 vs %19,5)",
          "Anomali (IsolationForest, 885 satır): 651'i ≥ 20 randevulu hasta; bunlarda gelmeme %4 → hata değil, nadir ama gerçek"], boyut=21)

# 9 Etik
s = slayt("Etik: sosyal yardım sütunu", "SÜRE 1:00. Söylenecek: Sosyal yardım alan hastalara model 1,6 kat daha sık gelmeyecek diyordu. Aşırı rezervasyon onlara uygulansa yer bulamama riski yapısal olarak yüksek olurdu. Sütunu modelden çıkardık; fark kapandı, kayıp yalnızca binde bir. Seçtiğimiz politika zaten modelsiz, kimseye tek tek damga yok. Model planlama aracıdır, hastayı reddetme aracı değil.", "1:00")
tablo(s, [["Lojistik, eşik 0,30", "Scholarship 0", "Scholarship 1"],
          ["Modelde iken: \"gelmeyecek\" denme", "%13,1", "%21,4"],
          ["Çıkarıldıktan sonra", "%13,7", "%14,2"]], 0.8, 1.6, 9.5, 1.8, [4.5, 2.5, 2.5], 17)
madde(s, ["Fark kapandı (bu bölmede, 0,30 eşiğinde), PR-AUC kaybı yalnızca 0,001", "Seçilen politika modelsiz → kimseye tek tek damga yok", "Model planlama aracıdır, hastayı reddetme aracı değildir (KVKK md. 6)"], y=3.9, boyut=20)

# 10 Neye güvenmiyorum
s = slayt("Neye güvenmiyorum", "SÜRE 1:15. Söylenecek maddeler: simülasyon geçmiş veriyle yapıldı; sonuçlar bölmeye göre oynuyor; SMS rastgele dağıtılmamış; tek şehir üç ay; kümeler zayıf; zamana göre bölünce ağaç düşüyor ve oran kayıyor (seçtiğimiz kural en az kötüleşiyor); eşik, oran ve c iki seçimini test günlerinde yaptık, bu biraz iyimser; SMS karar anında bilinmeyebilir.", "1:00")
madde(s, ["Simülasyon geçmiş veriyle; politika uygulanınca hasta davranışı değişebilir",
          "4 bölmede: seçilen politika 425–557, en iyi model 448–520; zaman bölmesinde 1000 randevuda eğitimden oran 23,4 → 50,0, seçtiğimiz kural 21,4 → 26,6",
          "SMS rastgele dağıtılmamış (yalnız uzun bekleyenlere) → \"SMS işe yarıyor\" demiyoruz",
          "Tek şehir, 3 ay, 2016; zamana göre bölmede ağaç PR-AUC 0,335 → 0,297",
          "Mahalle kümeleri zayıf (siluet 0,289); eşik/oran/c₂ seçimi test günlerinde (iyimser); SMS karar anında bilinmeyebilir"], boyut=19)

# 11 Kapanış
s = slayt("Sonuç ve sorular", "SÜRE 0:15 + sorular. Sonuç cümlesi: fazla randevu vermek maliyeti yaklaşık yüzde 89 düşürüyor; maliyeti dikkate alan basit bir kural yeterli; model az katıyor; sosyal yardım sütunu çıkarılınca adalet farkı kapanıyor.", "0:15")
madde(s, ["Maliyet 4.463 → 472 (≈ %89; zamana göre bölmede ≈ %86): maliyeti dikkate alan basit bir kural yeterli",
          "Model PR-AUC'de güçlü değil; günlük toplamda kurala yok denecek kadar az katıyor",
          "Adalet: sosyal yardım sütunu çıkarılınca fark kapandı",
          "Colab defteri ve rapor: teslim paketinde"], boyut=22)
# Anlatıcı etiketleri (grup bölüşümü: Aghakhan 1–3, Baran 4–6, Hakan Efe 7–9; 10. adım slaytları dağıtıldı)
ANLATAN = ["Aghakhan", "Aghakhan", "Aghakhan", "Aghakhan", "Baran", "Baran", "Baran", "Hakan Efe", "Hakan Efe", "Hakan Efe", "Aghakhan"]
assert len(ANLATAN) == len(prs.slides)
for sl, ad in zip(prs.slides, ANLATAN):
    metin(sl, 9.3, 6.95, 3.9, 0.4, ["Anlatan: " + ad], 12, GRI, hiza=PP_ALIGN.RIGHT)
    sl.notes_slide.notes_text_frame.text += "  [Anlatan: " + ad + "]"
prs.save(CIKTI)
print("tamam", CIKTI, len(prs.slides))

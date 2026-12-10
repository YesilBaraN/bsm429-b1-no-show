import sys, os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

PROJE = sys.argv[1]
SEK = os.path.join(PROJE, "rapor", "sekiller")
CIKTI = os.path.join(PROJE, "rapor", "BSM429_b1_sunum.pptx")
MAVI = RGBColor(0x1A, 0x3A, 0x6B); KOYU = RGBColor(0x22, 0x2B, 0x38); GRI = RGBColor(0x5A, 0x64, 0x72)
ACIK = RGBColor(0xF1, 0xF4, 0xF8); BEYAZ = RGBColor(255, 255, 255); VURGU = RGBColor(0xDD, 0xE8, 0xF7)
prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
bos = prs.slide_layouts[6]

# ---------------------------------------------------------------------------------------------
# Konuşma metni (sunumda sesli okunacak). Slayt süreleri kelime sayısından hesaplanır (140 kelime/dk).
# ---------------------------------------------------------------------------------------------
KONUSMA = [
 # 1 Kapak
 "Merhaba, biz Aghakhan Aghayev, Baran Yeşilyurt ve Hakan Efe Tüysüz. BSM 429 dönem projemiz hastane randevularında gelmeyen hastaları ele alıyor; varyantımız b1, yani aşırı rezervasyon. Sunumu üçe böldük: ben problemi ve veriyi, Baran modelleri ve karar tablosunu, Hakan Efe kümelemeyi, etiği ve sınırlarımızı anlatacak.",
 # 2 Problem
 "Hastaların yaklaşık beşte biri, tam olarak yüzde 20,2'si randevusuna gelmiyor. Bu, boş kalan slot demek. Verimiz Brezilya'nın Vitória şehrinden, 110.527 randevu ve 14 sütun. Biz yalnızca 'bu hasta gelmez' demekle kalmadık, asıl kararı ele aldık: aynı güne kapasitenin üstünde kaç randevu verilir? Bunu maliyetle ölçtük. Boşa giden her randevu 1 puan, yer bulamayan her hasta 2 puan. Yer bulamayan hastayı iki kat saydık, çünkü sağlık hizmetinden geri çevrilmek boş bir slottan daha ağır bir sorun. Başarı eşiğimiz, hiç fazla randevu vermeyen tabana göre en az yüzde 80 daha düşük maliyet; bu bir varsayım. Kısıtlarımız: sabit kapasite, KVKK kapsamında özel nitelikli veri, tek şehir ve üç ay, karar birimi gün; model planlama için, hastayı reddetmek için değil.",
 # 3 Veri kararları
 "Önce veri kararlarımız. Randevusu alındığı günden önceki bir güne yazılmış 5 satır var; randevu alınmadan gerçekleşemeyeceği için bunları sildik. Yaşı eksi 1 olan bir satırı ve yaşı 115 olan beş satırı boş yaptık, medyanla doldurduk; yaş neredeyse simetrik, çarpıklık 0,12, medyan da uç değerlere dayanıklı. Mahalle sütununda 81 değer var; 100'den az randevusu olan 7 mahalleyi tek bir seyrek sütununda topladık. Sosyal yardım sütununu etik gerekçeyle modelden çıkardık, kimlik sütunları ise hiç girmedi. Hedef sütun, hastanın gelip gelmediği, randevudan sonra oluşan tek sütun; onu öznitelik yapsaydık model cevabı okurdu ve sahte bir yüzde 99 doğruluk çıkardı.",
 # 4 Sızıntı önlemi
 "Asıl önemli kısım bu sıra. Önce satır bazlı kurallar: türetme ve sabit temizlik, bunlar bir şey öğrenmiyor. Sonra yüzde 80, yüzde 20 bölme, katmanlı, tohum 42: 88.417 eğitim, 22.105 test satırı, 27 test günü. Doldurma, ölçekleme ve one-hot yalnızca eğitim verisinde, Pipeline içinde öğreniliyor; çapraz doğrulamada Pipeline her katmanda yeniden eğitiliyor. Test verisine yalnızca sonda bakıyoruz. Tek istisna mahalle profilinde yaptığımız kümeleme, çünkü orada modele etiket verilmiyor. Bölmeden önce hiçbir şey öğrenilmediği için sızıntı yok.",
 # 5 En belirleyici
 "Gelmemeyi en çok belirleyen şey, randevunun alındığı günden kaç gün sonrasına verildiği. Soldaki şekilde, sol alt grafikte görüyorsunuz: bekleme uzadıkça gelmeme oranı artıyor. Aynı gün alınan randevuda yalnızca yüzde 4,6 hasta gelmiyor; 1 ile 7 gün arasında yüzde 24; 30 günden uzun beklenenlerde yüzde 33. Karar ağacı da aynısını buluyor: önem skorunun yüzde 81'i bekleme süresinde, yüzde 12,6'sı yaşta, SMS yalnızca yüzde 2,5. Bekleme günü dağılımı çarpık: medyan 4 gün, üçüncü çeyrek 15 gün, en uzunu 179 gün. Bir uyarı: SMS yalnızca uzun bekleyen hastalara gönderilmiş, yani SMS ile bekleme birbirine karışıyor. SMS işe yarıyor diyemeyiz.",
 # 6 Modeller
 "Şimdi modeller. İlk satır taban çizgisi: herkese gelir demek. Bu bile yüzde 79,8 doğruluk alıyor, çünkü hastaların yüzde 80'i geliyor; yani doğruluk bu veride bir şey söylemiyor. Bu yüzden duyarlılığa, kesinliğe ve PR-AUC'ye baktık. Hataların maliyeti de eşit değil: gelmeyecek hastayı kaçırmak boş slot, maliyeti 1; gelecek hastaya gelmez deyip fazla randevu vermek ise o hasta yer bulamazsa maliyeti 2. İki model kurduk. Karar ağacı, kararını insan diline çevirebildiğimiz için; lojistik regresyon, olasılık verdiği ve eşik kaydırmaya uygun olduğu için. Ağaç PR-AUC'de 0,335 ile lojistiğin 0,306'sının önünde; 5 katlı çapraz doğrulamada da aynı sıra. Ağacın bir kuralı: randevu en az bir gün sonra, hasta 44 yaşında ya da genç, bekleme 22 günden uzun ve SMS yoksa, eğitimdeki 3.347 hastanın yüzde 44,2'si gelmemiş; genel oran yüzde 20. Eşik 0,50'de modeller neredeyse hiç gelmez demiyor; eşiği indirince duyarlılık yükseliyor ama yanlış alarm da artıyor.",
 # 7 Üç yol
 "Varyantın kalbi bu tablo: üç çözüm yolunu aynı 27 test gününde, tek tabloda ve tabanla birlikte denedik. Taban, hiç fazla randevu vermemek: maliyet 4.463, hepsi boşa giden slot. Yol 1, sabit oran: her 10 yere 12 randevu verirsek 797. Yol 2, eşik kaydırma: modelin gelmeyecek demesi için gereken olasılığı 0,50'den 0,32'ye indirince 956. Yol 3, sınıf ağırlığı: class weight balanced ile eğitilen ağaçta 1.035. Tabloda boşa giden ve yer bulamayan hasta sayıları ayrı görünüyor; toplam maliyet, boşa gidene artı yer bulamayanın iki katı. Eşik ve ağırlık yolları 1.000 civarında kalıyor, çünkü model hastayı tek tek iyi ayıramıyor ve günlük gelmeme oranı hep yüzde 20 civarı. En düşük maliyeti modelsiz bir kural veriyor: newsvendor, 472. Tam tablo 50 satır, karar_tablosu.csv dosyasında; seçimimizi bu tabloyla savunuyoruz.",
 # 8 Newsvendor kuralı
 "Seçtiğimiz politika newsvendor, yani gazeteci kuralı. Fikir şu: o güne ayırdığımız slot sayısı K, verilen randevu sayısı N çarpı bir oran o. Bu o'yu, eğitim günlerinde gelen hasta oranının yüzde 66,7'lik yüzdeliği olarak aldık; çünkü iki bölü bir artı iki, yani yer bulamayanın maliyetinin toplam maliyete oranı. Çıkan değer 0,807: her 10 yere yaklaşık 12,4 randevu. Oran test verisine bakmadan hesaplandı ve hasta bazında tahmin yapmadığı için kimseye damga vurmuyor. Sonuç: maliyet 472, yani 282 boşa ve 95 yer bulamayan çarpı iki; taban 4.463'ten yaklaşık yüzde 89 düşüş. En iyi model politikası 478, fark yok denecek kadar küçük. Bunun nedeni alttaki kutuda: test günlerinde günde ortalama 820 randevu var ve günlük gelmeme oranı 27 günde hep 0,16 ile 0,23 arasında. Model hastayı tek tek ayırt etse bile günlük toplamı pek değiştirmiyor.",
 # 9 c2 duyarlılığı ve zaman bölmesi
 "İlk fikrimiz ortalamaya göre orandı, onu neden bıraktık? Sol tabloda yer bulamayanın maliyeti c iki arttıkça o oran bozuluyor: c iki 5'te 1.033'e çıkıyor, tabana göre yalnızca yüzde 76,9 azalma, yani yüzde 80 eşiğimizi geçemiyor. Newsvendor 629'da kalıyor, yaklaşık yüzde 86. Sağ tabloda zaman bölmesini görüyorsunuz: ilk 20 gün eğitim, son 7 gün test. Gelmeme oranı yüzde 20,9'dan 18,4'e kayıyor; 1000 randevuda eğitimden oran 23,4'ten 50'ye çıkıyor, newsvendor 21,4'ten 26,6'ya. Sabit 10'a 12 bu dönemde en iyi, ama bu şans; rastgele bölmede dördüncüydü. Hiçbir politika her bölmede birinci değil, güvenilir olan en az kötüleşen. Dürüst not: bu seçimi test sonuçlarını gördükten sonra yaptık; kuralın kendisi kuramdan geliyor, teste göre ayarlanmadı.",
 # 10 Kümeleme
 "Kümeleme. 74 mahalleyi gelmeme oranı, yaş, SMS oranı, sosyal yardım oranı ve ortalama bekleme profiliyle kümeledik. K eşittir 2 seçtik, çünkü siluet en yüksek orada, ama değeri 0,289, yani 0,30'un altında: net gruplar yok. Farklı yöntemler aynı grupları vermiyor; Ward ile uyum 0,23, karışım modeliyle 0,45, ortalama bağlantıyla 0,01. Profilin bir sütunu hedeften türüyor; onu çıkarınca siluet 0,345 oluyor ve kümeler aynı kalıyor, yani kümeleri hedef belirlemiyor. İki küme arasındaki gelmeme farkı yalnızca 1 puan: bu veride ayrık segment yok, bir süreklilik var. Önerdiğimiz müdahaleler kanıtlanmış etki değil, hipotez.",
 # 11 Anomali
 "Anomali tespiti. Temizlikte aykırılara hata mı diye bakmıştık, burada keşif mi diye baktık. Yaş, bekleme günü ve hasta başına randevu sayısı üzerinde, yalnızca eğitim kümesinde IsolationForest çalıştırdık; 885 satır işaretlendi. Bunların 651'i 20'den fazla randevusu olan hasta, 223'ü en az 60 gün bekleyen, 63'ü en az 85 yaşında. Kayıt hatası gibi durmuyorlar. Gelmeme oranı aykırılarda yüzde 10, diğerlerinde yüzde 20; 20'den fazla randevusu olanlarda yalnızca yüzde 4. Yani hata değil, gerçek ama nadir bir durum, örneğin tekrar kontrole gelen hastalar. Hasta başına randevu sayısını modele koymadık, çünkü hastanın gelecekteki randevularını da sayıyor; koysaydık sızıntı olurdu.",
 # 12 Etik
 "Etik kısmı. Katalog, sosyal yardım durumunun modelde olmasının adalet sorunu yaratıp yaratmadığını soruyor; biz ölçtük. Sütun modeldeyken sosyal yardım alan hastalara gelmeyecek denme oranı yüzde 21,4, almayanlarda yüzde 13,1; yani 1,6 kat. Aşırı rezervasyon bu gruba uygulansa yer bulamama riski yapısal olarak daha yüksek olurdu. Sütunu modelden çıkardık: oranlar yüzde 14,2 ve yüzde 13,7'ye yaklaştı, PR-AUC kaybı yalnızca 0,001. Bunu bu test bölmesinde ve tek eşikte ölçtük, başka dönem için garanti değil. Seçtiğimiz newsvendor politikası zaten modelsiz, kimseye tek tek güvenilmez damgası yok. Bir risk daha: yer bulamayan hasta çoğunlukla geç gelen hastadır; uzaktan gelen ya da yaşlı olabilir. Bunu veride ölçemiyoruz, azaltma önerimiz öncelikli yeniden randevu. Model bir planlama aracıdır, hastayı reddetme aracı değil.",
 # 13 Neye güvenmiyorum
 "Neye güvenmiyoruz. Birincisi, simülasyonu geçmiş veriyle yaptık; fazla randevu verilince hastaların davranışı değişebilir. İkincisi, sonuçlar bölmeye göre oynuyor: dört farklı tohumda newsvendor 425 ile 557 arasında, eğitimden oran 517 ile 613, en iyi model 448 ile 520; yani model ile newsvendor aralıkları üst üste biniyor. Üçüncüsü, zaman bölmesinde ağacın PR-AUC'si 0,335'ten 0,297'ye düşüyor ve gelmeme oranı kayıyor; model başka döneme taşındığında zayıflıyor. Dördüncüsü, test üzerinde seçim yaptık: eşik, oran ve c iki değerlerini test günlerine bakarak ayarladık, bu yüzden 472 biraz iyimser; ayrı bir doğrulama kümemiz yok. SMS rastgele dağıtılmamış ve karar anında bilinmeyebilir. Veri tek şehir, üç ay ve 2016; başka hastaneye taşınmaz.",
 # 14 Kapanış
 "Sonuç olarak: fazla randevu vermek maliyeti yüzde 89, zamana göre bölmede de yüzde 86 düşürüyor. Maliyeti dikkate alan basit bir kural yeterli; model günlük toplamda kurala çok az katıyor. Sosyal yardım sütunu çıkarılınca adalet farkı kapandı. Teslim paketimizde rapor, Colab defteri ve Power BI panosu var. Dinlediğiniz için teşekkürler, sorularınızı alabiliriz.",
]
ANLATAN = ["Aghakhan"] * 5 + ["Baran"] * 4 + ["Hakan Efe"] * 4 + ["Aghakhan"]
KELIME_DK = 140


def sure_sn(i):  # i: 1 tabanlı slayt no
    return max(15, int(round(len(KONUSMA[i - 1].split()) / KELIME_DK * 60 / 5.0)) * 5)


def sure_str(i):
    sn = sure_sn(i)
    return "%d:%02d" % (sn // 60, sn % 60)


def metin(slide, x, y, w, h, satirlar, boyut=20, renk=KOYU, kalin=False, hiza=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame; tf.word_wrap = True
    for i, s in enumerate(satirlar):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = s; r.font.size = Pt(boyut); r.font.bold = kalin; r.font.color.rgb = renk; r.font.name = "Calibri"
        p.space_after = Pt(8)
        if hiza: p.alignment = hiza
    return tb


def _madde_isareti(p):
    """Asılı girintili gerçek madde imi (satır sarınca metin imin altına inmez)."""
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", "228600"); pPr.set("indent", "-228600")
    for t in ("a:buNone", "a:buChar", "a:buAutoNum"):
        for e in pPr.findall(qn(t)): pPr.remove(e)
    bu = etree.SubElement(pPr, qn("a:buChar")); bu.set("char", "•")


def slayt(baslik):
    s = prs.slides.add_slide(bos)
    i = len(prs.slides)
    metin(s, 0.6, 0.3, 11.0, 0.9, [baslik], 32, MAVI, True)
    metin(s, 11.3, 0.1, 1.9, 0.4, [sure_str(i)], 12, GRI, hiza=PP_ALIGN.RIGHT)
    return s


def kutu(s, x, y, w, h, dolgu=ACIK, yuvarlak=0.05):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = yuvarlak
    sh.fill.solid(); sh.fill.fore_color.rgb = dolgu; sh.line.fill.background(); sh.shadow.inherit = False
    return sh


def kart(s, x, y, w, h, baslik, items, boyut=15, bas_boyut=17):
    kutu(s, x, y, w, h)
    tb = s.shapes.add_textbox(Inches(x + 0.15), Inches(y + 0.08), Inches(w - 0.3), Inches(h - 0.12)); tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; r = p.add_run(); r.text = baslik
    r.font.size = Pt(bas_boyut); r.font.bold = True; r.font.color.rgb = MAVI; r.font.name = "Calibri"; p.space_after = Pt(6)
    for t in items:
        p = tf.add_paragraph(); r = p.add_run(); r.text = t
        r.font.size = Pt(boyut); r.font.color.rgb = KOYU; r.font.name = "Calibri"; p.space_after = Pt(5)
        _madde_isareti(p)
    return tb


def stat(s, x, y, w, h, sayi, etiket, sayi_boyut=30, etiket_boyut=13):
    kutu(s, x, y, w, h, MAVI)
    tb = s.shapes.add_textbox(Inches(x + 0.08), Inches(y + 0.06), Inches(w - 0.16), Inches(h - 0.1)); tf = tb.text_frame; tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = sayi; r.font.size = Pt(sayi_boyut); r.font.bold = True; r.font.color.rgb = BEYAZ; r.font.name = "Calibri"
    p = tf.add_paragraph(); p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = etiket; r.font.size = Pt(etiket_boyut); r.font.color.rgb = RGBColor(0xDD, 0xE6, 0xF3); r.font.name = "Calibri"


def tablo(s, rows, x, y, w, hh, kolon, boyut=14, vurgu=None, sag=()):
    t = s.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(hh)).table
    for j, kw in enumerate(kolon): t.columns[j].width = Inches(kw)
    for i in range(len(rows)): t.rows[i].height = Inches(hh / len(rows))
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = t.cell(i, j); c.text = str(v)
            c.margin_top = Inches(0.03); c.margin_bottom = Inches(0.03); c.vertical_anchor = MSO_ANCHOR.MIDDLE
            for p in c.text_frame.paragraphs:
                if j in sag and i > 0: p.alignment = PP_ALIGN.RIGHT
                for run in p.runs:
                    run.font.size = Pt(boyut); run.font.name = "Calibri"
                    run.font.bold = (i == 0) or (vurgu is not None and i == vurgu)
                    run.font.color.rgb = BEYAZ if i == 0 else KOYU
            c.fill.solid()
            c.fill.fore_color.rgb = MAVI if i == 0 else (VURGU if (vurgu is not None and i == vurgu) else (ACIK if i % 2 == 0 else BEYAZ))
    return t


# 1 Kapak
s = prs.slides.add_slide(bos)
metin(s, 0.8, 2.2, 11.7, 1.5, ["Hastane Randevu No-show Tahmini"], 44, MAVI, True)
metin(s, 0.8, 3.5, 11.7, 1, ["Varyant b1 · Aşırı Rezervasyon"], 28, KOYU)
metin(s, 0.8, 5.0, 11.7, 1.2, ["BSM 429 Veri Madenciliği · Sakarya Üniversitesi", "Aghakhan Aghayev · Baran Yeşilyurt · Hakan Efe Tüysüz"], 18, GRI)

# 2 Problem
s = slayt("Problem: gelmeyen hasta = boş slot")
for i, (sy, et) in enumerate([("110.527", "randevu · 14 sütun"), ("%20,2", "gelmeyen hasta"),
                              ("27", "test günü (karar birimi: gün)"), ("c₁ = 1 · c₂ = 2", "boş slot · yer bulamayan hasta")]):
    stat(s, 0.6 + i * 3.1, 1.35, 2.85, 1.3, sy, et, 28 if i == 3 else 30)
kart(s, 0.6, 2.9, 6.0, 3.85, "Karar ve başarı ölçütü", [
    "Karar: aynı güne kapasitenin üstünde kaç randevu verilir? (tahmin değil, karar)",
    "Ölçüt: toplam maliyet = boşa giden randevu × 1 + yer bulamayan hasta × 2",
    "Başarı eşiği: \"fazla randevu verme\" tabanından en az %80 düşük maliyet (bir varsayım)",
    "b1: üç yol (sabit oran · eşik kaydırma · sınıf ağırlığı), aynı test kümesinde, tek tabloda, tabanla birlikte"], 17)
kart(s, 6.8, 2.9, 5.95, 3.85, "Kısıtlar", [
    "Poliklinik kapasitesi sabit; yer bulamayan hasta mağdur olur",
    "Sağlık verisi özel nitelikli kişisel veri (KVKK md. 6); kimlik raporda yok",
    "Tek şehir (Vitória), Nisan–Haziran 2016: başka yere genellenmez",
    "Randevu saati yok, yalnız gün var → karar birimi gün",
    "Model planlama içindir, hastayı reddetmek için değil"], 17)

# 3 Veri kararları
s = slayt("Veri ve ön işleme kararları")
tablo(s, [["Bulgu", "Sayı", "Karar", "Gerekçe"],
          ["bekleme < 0", "5 satır", "Sil", "Randevu alınmadan önce gerçekleşemez"],
          ["Age = −1 ve 115", "1 + 5 satır", "NaN yap, Pipeline medyanla doldursun", "Yaş simetrik (çarpıklık 0,12); medyan uç değere dayanıklı"],
          ["Neighbourhood", "81 değer; 7'si < 100", "One-hot; seyrek olanlar tek sütun", "1 randevulu mahalle gürültüdür"],
          ["Scholarship", "–", "Modelden çıkarıldı", "Etik: adalet farkı (slayt 12)"],
          ["PatientId, AppointmentID", "–", "Modele girmez", "Kimliktir, bilgi taşımaz"],
          ["Ölçekleme · kodlama", "–", "StandardScaler · OneHot", "Lojistik ölçeğe duyarlı; yeni mahalle hata vermesin"]],
      0.6, 1.3, 12.15, 3.4, [2.55, 1.85, 3.5, 4.25], 14)
kart(s, 0.6, 4.9, 12.15, 1.85, "Hedef ve öznitelikler", [
    "Hedef No-show, randevudan sonra oluşan tek sütun: öznitelik olsaydı model cevabı okur, sahte %99 doğruluk çıkardı",
    "Türetilenler (bekleme_gunu, randevu_gunu, kayit_saati) randevu alınırken bilinen bilgiler",
    "Nihai öznitelikler: Age, bekleme_gunu, kayit_saati, Gender, Neighbourhood, randevu_gunu, Hipertension, Diabetes, Alcoholism, Handcap, SMS_received"], 14)

# 4 Sızıntı önlemi
s = slayt("Sızıntı önlemi: işlem sırası")
adimlar = [("1 · Satır kuralları", "türetme ve sabit temizlik; hiçbir şey öğrenmez"),
           ("2 · BÖLME", "%80 / %20, katmanlı, tohum 42: 88.417 eğitim / 22.105 test"),
           ("3 · Pipeline", "medyanla doldur · ölçekle · one-hot; fit yalnız eğitimde"),
           ("4 · Model + 5-kat CV", "Pipeline her katmanda yeniden fit edilir"),
           ("5 · Test", "tek sefer değerlendirme; 27 test günü")]
for i, (b, a) in enumerate(adimlar):
    x = 0.6 + i * 2.45
    kutu(s, x, 1.45, 2.2, 2.3, MAVI if i == 1 else ACIK)
    tb = s.shapes.add_textbox(Inches(x + 0.08), Inches(1.52), Inches(2.04), Inches(2.2)); tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; r = p.add_run(); r.text = b; r.font.size = Pt(17); r.font.bold = True; r.font.name = "Calibri"
    r.font.color.rgb = BEYAZ if i == 1 else MAVI; p.space_after = Pt(6)
    p = tf.add_paragraph(); r = p.add_run(); r.text = a; r.font.size = Pt(15); r.font.name = "Calibri"
    r.font.color.rgb = BEYAZ if i == 1 else KOYU
for i in range(4):
    metin(s, 0.6 + i * 2.45 + 2.12, 2.35, 0.45, 0.5, ["→"], 22, GRI, True, PP_ALIGN.CENTER)
kart(s, 0.6, 4.0, 6.0, 2.75, "Neden sızıntı yok?", [
    "Bölmeden önce yalnız satır bazlı kurallar var: ortalama, medyan, eşik öğrenmezler",
    "Doldurma, ölçekleme ve kodlama bölmeden sonra, yalnız eğitim katında öğrenilir",
    "Test verisine yalnızca sonda bakılır"], 16)
kart(s, 6.75, 4.0, 6.0, 2.75, "İstisna ve uyarı", [
    "Tek istisna: mahalle profilinde denetimsiz kümeleme (modele etiket verilmez)",
    "SMS_received karar anında bilinmeyebilir: hafif sızıntı adayı; seçilen politika SMS kullanmıyor",
    "Ek A'daki 10 soruluk sızıntı denetimi raporda"], 16)

# 5 En belirleyici
s = slayt("En belirleyici şey: randevu kaç gün sonra?")
s.shapes.add_picture(os.path.join(SEK, "eda.png"), Inches(0.5), Inches(1.3), width=Inches(6.5))
metin(s, 0.5, 5.6, 6.5, 0.9, ["Hedef dağılımı, yaş dağılımı, bekleme grubuna göre gelmeme oranı ve en kalabalık 15 mahalle."], 14, GRI)
for i, (sy, et) in enumerate([("%4,6", "aynı gün"), ("%24", "1–7 gün"), ("%33", "30+ gün")]):
    stat(s, 7.3 + i * 1.85, 1.35, 1.7, 1.15, sy, et + " gelmeme", 28, 13)
kart(s, 7.3, 2.7, 5.45, 2.1, "Ne öğrendik?", [
    "Ağaç önem skoru: bekleme %81, yaş %12,6, SMS %2,5",
    "Bekleme (gün): min −6 · Q1 0 · medyan 4 · Q3 15 · max 179",
    "Aykırı: yaş > 100 7 satır, bekleme > 90 gün 217 satır"], 15)
kart(s, 7.3, 4.95, 5.45, 1.8, "Veri kalitesi", [
    "Boş hücre yok; eksik yalnız Age = −1 (1 satır); yinelenen satır 0",
    "62.299 farklı hasta, %60,9'u tek randevulu",
    "SMS yalnız uzun bekleyenlere gidiyor (karıştırıcı)"], 15)

# 6 Modeller
s = slayt("Modeller: doğruluk yanıltıcı")
tablo(s, [["Model (test, eşik 0,50)", "Doğruluk", "Duyarlılık", "Kesinlik", "PR-AUC"],
          ["Herkes gelir (taban)", "0,798", "0,000", "–", "0,202"],
          ["Karar ağacı (derinlik 5)", "0,798", "0,003", "0,550", "0,335"],
          ["Lojistik regresyon", "0,796", "0,017", "0,361", "0,306"],
          ["Karar ağacı (ağırlıklı)", "0,607", "0,776", "0,310", "0,334"],
          ["Lojistik (ağırlıklı)", "0,654", "0,587", "0,311", "0,306"]],
      0.6, 1.3, 7.7, 2.6, [3.1, 1.15, 1.25, 1.1, 1.1], 15, sag=(1, 2, 3, 4))
kart(s, 8.5, 1.3, 4.25, 2.6, "Neden bu ölçütler?", [
    "\"Herkes gelir\" bile %79,8 doğruluk alır",
    "Kaçan gelmeyen = boş slot (1); \"gelmez\" denen ama gelen = yer bulamama (2)",
    "5-kat CV PR-AUC: ağaç 0,342 ± 0,005, lojistik 0,306 ± 0,005"], 14)
kart(s, 0.6, 4.1, 6.0, 2.1, "Ağaçtan kural: GELMEZ yönü", [
    "Randevu ≥ 1 gün sonra, yaş ≤ 44, bekleme > 22 gün, SMS yok → eğitimde 3.347 hastanın %44,2'si gelmemiş (genel %20)",
    "0,50 eşiğinde bu yaprak \"gelmez\" demez; eşik 0,32'ye inince devreye girer"], 14)
kart(s, 6.75, 4.1, 6.0, 2.1, "Ağaçtan kural: GELİR yönü", [
    "Randevu aynı gün, yaş ≥ 22, mahalle SANTOS DUMONT / SÃO PEDRO / DA PENHA değil → 19.023 hastanın yalnızca %3,1'i gelmemiş",
    "Derinlik 5: 32 yaprak, okunabilir (derinlik 8: 206)"], 14)
metin(s, 0.6, 6.3, 12.2, 0.6, ["Eşik 0,50 → 0,28 (lojistik): duyarlılık 0,017 → 0,289, yanlış alarm 133 → 2.518. Bu yüzden eşik kaydırma ve toplam maliyet gerekli."], 14, GRI)

# 7 Üç yol
s = slayt("b1: üç çözüm yolu, aynı test günleri, tek tablo")
tablo(s, [["Politika", "Boşa", "Yer bulamayan", "Toplam"],
          ["Taban (fazla randevu yok)", "4.463", "0", "4.463"],
          ["Yol 3 · sınıf ağırlığı (ağaç, 0,65)", "281", "377", "1.035"],
          ["Yol 2 · eşik kaydırma (ağaç, 0,32)", "382", "287", "956"],
          ["Yol 1 · sabit oran 10→12", "785", "6", "797"],
          ["Yol 1 · eğitimden oran (r = 1,253)", "173", "172", "517"],
          ["Ek · beklenen gelmeyen Σp (ağaç)", "144", "167", "478"],
          ["Yol 1 · newsvendor (SEÇİLEN)", "282", "95", "472"]],
      0.6, 1.3, 7.4, 3.7, [3.8, 0.9, 1.5, 1.2], 14, vurgu=7, sag=(1, 2, 3))
s.shapes.add_picture(os.path.join(SEK, "karar.png"), Inches(8.2), Inches(1.35), width=Inches(4.6))
kart(s, 8.2, 3.95, 4.55, 2.8, "Nasıl okunur?", [
    "K: o güne ayrılan slot. Boşa = max(K − gelen, 0); yer bulamayan = max(gelen − K, 0)",
    "Taban K = N: boşa giden = gelmeyen sayısı",
    "27 test günü, c₁ = 1, c₂ = 2"], 14)
kart(s, 0.6, 5.2, 7.4, 1.55, "Ne gördük?", [
    "Eşik ve ağırlık yolları ~1.000'de kalıyor: model hastayı ayırt etse de günlük toplam hep ≈ %20 gelmeme",
    "Tam tablo 50 satır: karar_tablosu.csv ve defter hücre 7b"], 14)

# 8 Newsvendor kuralı
s = slayt("Seçtiğimiz politika: her 10 yere ≈ 12,4 randevu")
kart(s, 0.6, 1.3, 6.3, 2.55, "Newsvendor kuralı", [
    "Slot sayısı K = N × o  (N: o gün verilen randevu sayısı)",
    "o = eğitim günlerinde \"gelen / randevu\" oranının c₂/(c₁+c₂) = %66,7'lik yüzdeliği = 0,807",
    "Test verisine bakılmadan hesaplandı; hasta bazında tahmin yok, kimseye damga yok"], 14)
for i, (sy, et) in enumerate([("472", "maliyet (282 + 95×2)"), ("%89", "azalma (4.463 → 472)"), ("12,4", "randevu / 10 yer")]):
    stat(s, 7.1 + i * 1.95, 1.3, 1.8, 1.3, sy, et, 30, 13)
kart(s, 7.1, 2.75, 5.65, 1.1, "En iyi model politikası", [
    "Σp ağaç 478; newsvendordan iyi değil (472)"], 14, 15)
kart(s, 0.6, 4.05, 12.15, 2.7, "Model neden kurala az katıyor?", [
    "Test günlerinde günde ortalama ≈ 820 randevu var (medyan 864; en küçük gün bir Cumartesi, 5 randevu)",
    "Günlük gelmeme oranı 27 günde hep 0,16–0,23 arasında: günlük toplam neredeyse sabit",
    "Model hastayı tek tek ayırt etse bile günlük toplamı pek değiştirmiyor → Σp ağaç 478, newsvendor 472",
    "4 bölmede: newsvendor 425–557, model 448–520, eğitimden oran 517–613; her bölmede newsvendor eğitimden orandan iyi"], 18)

# 9 c2 duyarlılığı ve zaman bölmesi
s = slayt("Neden bu kural? c₂ ve zaman bölmesi")
metin(s, 0.6, 1.2, 6.9, 0.4, ["c₂ duyarlılığı (maliyet, 27 test günü)"], 15, MAVI, True)
tablo(s, [["c₂", "Eğitimden oran", "Newsvendor", "Σp ağaç", "En iyi sabit"],
          ["1", "345", "345", "311", "636 (10→13)"],
          ["2", "517", "472", "478", "797 (10→12)"],
          ["3", "689", "524", "645", "803 (10→12)"],
          ["5", "1.033", "629", "979", "815 (10→12)"]],
      0.6, 1.65, 6.9, 2.5, [0.6, 1.5, 1.4, 1.2, 2.2], 15, sag=(1, 2, 3, 4))
metin(s, 7.7, 1.2, 5.1, 0.4, ["Zaman bölmesi (1000 randevuda maliyet)"], 15, MAVI, True)
tablo(s, [["Politika", "Rastgele", "Zaman"],
          ["Eğitimden oran", "23,4", "50,0"],
          ["Newsvendor", "21,4", "26,6"],
          ["Sabit 10→12", "36,1", "17,1"],
          ["Σp ağaç", "21,6", "38,9"],
          ["Σp lojistik", "35,6", "72,4"]],
      7.7, 1.65, 5.05, 2.5, [2.45, 1.3, 1.3], 15, vurgu=2, sag=(1, 2))
kart(s, 0.6, 4.35, 6.9, 2.4, "c₂ yükselince ne oluyor?", [
    "Eğitimden oranın maliyeti 173 + 172·c₂, sabit 10→12'ninki 785 + 6·c₂: c₂ ≈ 3,7'de başa baş",
    "c₂ = 5'te eğitimden oran 1.033: tabana göre yalnız %76,9 azalma, %80 eşiğini geçemez",
    "Newsvendor 629 (≈ %86): c₂ yükseldikçe en az kötüleşen"], 14)
kart(s, 7.7, 4.35, 5.05, 2.4, "Zaman bölmesi: ilk 20 gün eğitim, son 7 gün test", [
    "Gelmeme %20,9 → %18,4; taban 5.649 → newsvendor 816 (≈ %86), eğitimden oran 1.536 (≈ %73)",
    "Sabit 10→12 bu dönemde en iyi, ama şans: rastgele bölmede 4. sıradaydı",
    "Seçimi test sonuçlarını gördükten sonra yaptık"], 14, 15)

# 10 Kümeleme
s = slayt("Kümeleme: mahalle profilleri")
s.shapes.add_picture(os.path.join(SEK, "kume_secimi.png"), Inches(0.6), Inches(1.3), width=Inches(6.4))
metin(s, 0.6, 3.65, 6.4, 0.7, ["Siluet: k=2 0,289 · k=3 0,249 · k=4 0,229 · k=5 0,213 · k=6 0,224 · k=7 0,235 · k=8 0,216"], 13, GRI)
tablo(s, [["Küme", "Mahalle", "Gelmeme", "Tek cümlelik tarif"],
          ["0", "43", "%20,5", "Daha genç (34,7), sosyal yardım oranı yüksek (%14), randevusu çabuk verilen (7,9 gün)"],
          ["1", "31", "%19,5", "Daha yaşlı (41,3), sosyal yardım düşük (%4), uzun beklenen (12,1 gün)"]],
      7.2, 1.3, 5.55, 2.6, [0.85, 0.95, 1.05, 2.7], 14)
kart(s, 0.6, 4.4, 6.1, 2.35, "Neden ayrık segment yok?", [
    "74 mahalle (≥ 100 randevu), 5 özellik: gelmeme oranı, yaş, SMS, sosyal yardım, bekleme",
    "k = 2 en yüksek siluet (0,289) ama her k için < 0,30",
    "Kümeler arası gelmeme farkı yalnız 1 puan"], 15)
kart(s, 6.85, 4.4, 5.9, 2.35, "Yöntemler ve duyarlılık", [
    "Ward ARI 0,23 · GMM 0,45 · ortalama bağlantı 0,01 (73 + 1): yöntemler uyuşmuyor",
    "Hedefsiz sürüm (4 özellik): siluet 0,345, kümeler aynı (ARI 0,946)",
    "Müdahale önerileri (ek hatırlatma, randevu öncesi teyit) hipotezdir"], 15)

# 11 Anomali
s = slayt("Anomali tespiti: hata mı, keşif mi?")
for i, (sy, et) in enumerate([("885", "işaretlenen satır (88.417'de %1)"), ("651", "≥ 20 randevulu hasta"),
                              ("223", "≥ 60 gün bekleyen"), ("63", "≥ 85 yaş")]):
    stat(s, 0.6 + i * 3.1, 1.35, 2.85, 1.3, sy, et, 30, 13)
kart(s, 0.6, 2.9, 6.0, 3.85, "Yöntem", [
    "IsolationForest, contamination = 0,01, yalnız eğitim kümesinde",
    "Öznitelikler: yaş, bekleme günü, hasta başına randevu sayısı",
    "Temizlikte \"hata mı?\" diye bakmıştık; burada \"keşif mi?\" diye bakıldı"], 20)
kart(s, 6.8, 2.9, 5.95, 3.85, "Yorum", [
    "Gelmeme: aykırılarda %10, diğerlerinde %20; ≥ 20 randevulu hastalarda yalnız %4",
    "Kayıt hatası gibi durmuyor: gerçek ama nadir (tekrar kontrole gelen hastalar gibi)",
    "Hasta başına randevu sayısı modele girmedi: gelecekteki randevuları da sayar, sızıntı olurdu"], 20)

# 12 Etik
s = slayt("Etik: sosyal yardım sütunu")
tablo(s, [["Lojistik, eşik 0,30", "Scholarship", "Hasta", "\"Gelmeyecek\" denme", "Duyarlılık", "Yanlış alarm"],
          ["Sütun modelde", "0", "19.948", "%13,1", "0,227", "0,108"],
          ["Sütun modelde", "1", "2.157", "%21,4", "0,345", "0,174"],
          ["Sütun çıkarıldı", "0", "19.948", "%13,7", "0,234", "0,113"],
          ["Sütun çıkarıldı", "1", "2.157", "%14,2", "0,236", "0,114"]],
      0.6, 1.3, 12.15, 2.3, [2.9, 1.7, 1.4, 2.65, 1.8, 1.7], 15, sag=(1, 2, 3, 4, 5))
kart(s, 0.6, 3.85, 6.0, 2.9, "Ne ölçtük, ne yaptık?", [
    "Sütun modeldeyken sosyal yardım alanlara \"gelmeyecek\" denme 1,6 kat yüksekti (0,214 vs 0,131)",
    "Çıkarılınca fark kapandı (0,142 vs 0,137); PR-AUC kaybı yalnız 0,001",
    "Bu bölmede ve tek eşikte ölçüldü; başka dönem için güvence değil",
    "Cinsiyet farkı küçük (0,176 vs 0,165)"], 14)
kart(s, 6.75, 3.85, 6.0, 2.9, "Politika ve risk", [
    "Seçilen newsvendor politikası modelsiz: kimseye tek tek damga yok",
    "Yer bulamayan hasta çoğunlukla geç gelen hasta; bunu veriyle ölçemiyoruz",
    "Azaltma: yer bulamayana öncelikli yeniden randevu; fazla randevuyu yalnız uzun bekleyenlere uygula",
    "Model planlama aracıdır, reddetme aracı değil (KVKK md. 6)"], 14)

# 13 Neye güvenmiyorum
s = slayt("Neye güvenmiyorum")
metin(s, 0.6, 1.25, 6.4, 0.4, ["Sonuçlar bölmeye göre oynuyor (maliyet, taban 4.463)"], 15, MAVI, True)
tablo(s, [["Tohum", "Newsvendor", "Eğitimden oran", "Σp ağaç"],
          ["42", "472", "517", "478"],
          ["1", "545", "593", "511"],
          ["7", "557", "613", "520"],
          ["123", "425", "517", "448"]],
      0.6, 1.7, 6.4, 2.2, [1.2, 1.7, 1.9, 1.6], 15, sag=(0, 1, 2, 3))
kart(s, 0.6, 4.1, 6.4, 2.65, "Zaman bölmesi ve bölme türü", [
    "Zaman bölmesi (son 7 gün): gelmeme %20,9 → %18,4; ağaç PR-AUC 0,335 → 0,297, lojistik 0,306 → 0,284",
    "Hasta bazlı bölmede sonuç neredeyse aynı (ağaç 0,335 → 0,336)",
    "10.436 hasta katmanlı bölmede hem eğitimde hem testte"], 16)
kart(s, 7.2, 1.25, 5.55, 5.5, "Neye güvenmiyoruz?", [
    "Simülasyon geçmiş veriyle: fazla randevu verilince hasta davranışı değişebilir",
    "SMS rastgele dağıtılmamış (yalnız uzun bekleyenlere): \"SMS işe yarıyor\" demiyoruz; karar anında bilinmeyebilir",
    "Tek şehir, 3 ay, 2016: başka hastaneye taşınmaz",
    "Test üzerinde seçim: eşik, oran, c₂ test günlerinde ayarlandı; 472 biraz iyimser, ayrı doğrulama kümesi yok",
    "Kümeler zayıf (siluet 0,289); profilde hedef kaynaklı sütun var",
    "Günde bazen yalnız 5 test randevusu (Cumartesi)"], 17)

# 14 Kapanış
s = slayt("Sonuç ve sorular")
for i, (sy, et) in enumerate([("4.463 → 472", "toplam maliyet (≈ %89 azalma)"), ("≈ %86", "zaman bölmesinde azalma (5.649 → 816)"),
                              ("≈ 12,4", "randevu / 10 yer (newsvendor)"), ("0,31–0,34", "model PR-AUC (taban 0,20)")]):
    stat(s, 0.6 + i * 3.1, 1.35, 2.85, 1.5, sy, et, 28, 13)
kart(s, 0.6, 3.1, 7.4, 3.65, "Ne bulduk?", [
    "Maliyeti dikkate alan basit bir kural yeterli: model günlük toplamda kurala yok denecek kadar az katıyor",
    "Model PR-AUC'de güçlü değil; hastayı tek tek ayırt etmekte zayıf",
    "Adalet: sosyal yardım sütunu çıkarılınca fark kapandı",
    "Üç yolun hepsi tabandan iyi; en düşük maliyet modelsiz newsvendor (472), en iyi model politikası 478",
    "SMS için nedensellik iddia etmiyoruz: yalnız uzun bekleyenlere gönderilmiş",
    "Sınırlar: test üzerinde seçim, tek şehir, bölmeye göre oynama (slayt 13)"], 16)
kart(s, 8.2, 3.1, 4.55, 3.65, "Teslim paketi", [
    "PDF rapor (15 sayfa, 10 adım sırasıyla)",
    "Colab defteri (bağlantı raporun kapağında)",
    "Power BI panosu (.pbix, 3 sayfa)",
    "Bu sunum",
    "Sorular?"], 17)

assert len(KONUSMA) == len(prs.slides) == len(ANLATAN)
for i, (sl, k, ad) in enumerate(zip(prs.slides, KONUSMA, ANLATAN), 1):
    metin(sl, 9.3, 6.98, 3.9, 0.4, ["Anlatan: " + ad], 12, GRI, hiza=PP_ALIGN.RIGHT)
    sl.notes_slide.notes_text_frame.text = "SÜRE " + sure_str(i) + ". " + k + "  [Anlatan: " + ad + "]"
prs.save(CIKTI)

# Aynı metni yazdırılabilir dosya olarak da yaz
md = ["# Sunum konuşma metni (BSM 429 · b1)", "",
      "Her slaytın metni, kendi süresine göre yazıldı (dakikada ≈ %d kelime). Aynı metin pptx'te Notlar bölümünde de var." % KELIME_DK, ""]
top = 0; topsn = 0
for i, (k, ad) in enumerate(zip(KONUSMA, ANLATAN), 1):
    n = len(k.split()); top += n; topsn += sure_sn(i)
    md += ["## Slayt %d · %s · Anlatan: %s · %d kelime" % (i, sure_str(i), ad, n), "", k, ""]
md += ["---", "Toplam: %d kelime; slayt süreleri toplamı %d:%02d." % (top, topsn // 60, topsn % 60)]
open(os.path.join(PROJE, "KONUSMA_METNI.md"), "w", encoding="utf-8").write("\n".join(md))
print("tamam", CIKTI, len(prs.slides), "slayt;", top, "kelime; süre toplamı %d:%02d" % (topsn // 60, topsn % 60))

import sys, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                Image, PageBreak, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

PROJE = sys.argv[1]
SEK = os.path.join(PROJE, "rapor", "sekiller")
CIKTI = os.path.join(PROJE, "rapor", "BSM429_b1_rapor.pdf")
F = "C:/Windows/Fonts/"
pdfmetrics.registerFont(TTFont("A", F + "arial.ttf")); pdfmetrics.registerFont(TTFont("A-B", F + "arialbd.ttf"))
pdfmetrics.registerFont(TTFont("A-I", F + "ariali.ttf")); pdfmetrics.registerFont(TTFont("A-BI", F + "arialbi.ttf"))
pdfmetrics.registerFontFamily("A", normal="A", bold="A-B", italic="A-I", boldItalic="A-BI")

MAVI = colors.HexColor("#1a3a6b"); GRI = colors.HexColor("#f1f4f8"); CIZGI = colors.HexColor("#c8d0dc")
S = {
    "p": ParagraphStyle("p", fontName="A", fontSize=10, leading=14, alignment=TA_JUSTIFY, spaceAfter=5),
    "h1": ParagraphStyle("h1", fontName="A-B", fontSize=15, leading=19, textColor=MAVI, spaceBefore=12, spaceAfter=6, keepWithNext=1),
    "h2": ParagraphStyle("h2", fontName="A-B", fontSize=11.5, leading=15, textColor=MAVI, spaceBefore=8, spaceAfter=3, keepWithNext=1),
    "b": ParagraphStyle("b", fontName="A", fontSize=10, leading=14, leftIndent=14, bulletIndent=3, spaceAfter=2, alignment=TA_JUSTIFY),
    "c": ParagraphStyle("c", fontName="A", fontSize=8.6, leading=11),
    "ch": ParagraphStyle("ch", fontName="A-B", fontSize=8.6, leading=11, textColor=colors.white),
    "cap": ParagraphStyle("cap", fontName="A-I", fontSize=8.5, leading=11, alignment=TA_CENTER, spaceAfter=8, textColor=colors.HexColor("#444444")),
    "k1": ParagraphStyle("k1", fontName="A-B", fontSize=24, leading=30, textColor=MAVI, alignment=TA_CENTER),
    "k2": ParagraphStyle("k2", fontName="A", fontSize=13, leading=18, alignment=TA_CENTER),
    "k3": ParagraphStyle("k3", fontName="A", fontSize=11, leading=16, alignment=TA_CENTER),
    "kutu": ParagraphStyle("kutu", fontName="A", fontSize=10, leading=14, alignment=TA_JUSTIFY),
}
st = []
def P(t): st.append(Paragraph(t, S["p"]))
def H1(t): st.append(Paragraph(t, S["h1"]))
def H2(t): st.append(Paragraph(t, S["h2"]))
def B(items):
    for t in items: st.append(Paragraph(t, S["b"], bulletText="•"))
def SP(h=6): st.append(Spacer(1, h))
def IMG(ad, w, cap):
    from reportlab.lib.utils import ImageReader
    iw, ih = ImageReader(os.path.join(SEK, ad)).getSize()
    st.append(KeepTogether([Image(os.path.join(SEK, ad), width=w * cm, height=w * cm * ih / iw), Paragraph(cap, S["cap"])]))
def T(rows, widths, hdr=True, zebra=True):
    data = []
    for i, r in enumerate(rows):
        data.append([Paragraph(str(x), S["ch"] if (hdr and i == 0) else S["c"]) for x in r])
    t = Table(data, colWidths=[w * cm for w in widths], repeatRows=1 if hdr else 0)
    sty = [("GRID", (0, 0), (-1, -1), 0.4, CIZGI), ("VALIGN", (0, 0), (-1, -1), "TOP"),
           ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
    if hdr: sty.append(("BACKGROUND", (0, 0), (-1, 0), MAVI))
    if zebra:
        for i in range(1, len(rows)):
            if i % 2 == 0: sty.append(("BACKGROUND", (0, i), (-1, i), GRI))
    t.setStyle(TableStyle(sty)); st.append(t); SP(8)
def KUTU(t):
    tb = Table([[Paragraph(t, S["kutu"])]], colWidths=[16.6 * cm])
    tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#eaf2fb")), ("BOX", (0, 0), (-1, -1), 0.6, MAVI),
                            ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                            ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    st.append(tb); SP(8)

# ================= KAPAK =================
SP(90)
st.append(Paragraph("BSM 429 Veri Madenciliği", S["k2"])); SP(6)
st.append(Paragraph("Dönem Projesi Raporu", S["k2"])); SP(40)
st.append(Paragraph("Hastane Randevu No-show Tahmini", S["k1"])); SP(8)
st.append(Paragraph("Varyant b1 · Aşırı Rezervasyon", S["k2"])); SP(60)
st.append(Paragraph("Sakarya Üniversitesi", S["k3"]))
st.append(Paragraph("Grup: Aghakhan Aghayev (G231210556) · Baran Yeşilyurt (G231210078) · Hakan Efe Tüysüz (B231210098)", S["k3"])); SP(50)
st.append(Paragraph("<b>Colab defteri:</b> https://colab.research.google.com/drive/1vs1QJRlqthZzhaMHRF8yYe_A1POLz0u7", S["c"]))
st.append(Paragraph("<b>Veri:</b> Kaggle, Medical Appointment No Shows (KaggleV2-May-2016.csv, 110.527 satır × 14 sütun)", S["c"]))
st.append(PageBreak())

# ================= ÖZET =================
H1("Özet")
P("Hastaların yaklaşık %20'si randevusuna gelmiyor ve bu, boş kalan slot demek. Bu çalışmada \"bu hasta gelmez\" tahmininin kendisi değil, "
  "asıl karar olan <b>\"aynı güne kapasitenin üstünde kaç randevu verilir?\"</b> sorusu ele alındı. Karar, maliyetle ölçüldü: "
  "toplam maliyet = boşa giden randevu × 1 + yer bulamayan hasta × 2.")
P("En belirleyici öznitelik randevunun kaç gün sonrasına verildiği (aynı gün %4,6, bir aydan uzun %33 gelmeme). Model bunu yakalıyor ama "
  "hastayı tek tek ayırt etmekte zayıf kalıyor (PR-AUC 0,31–0,34; tahmin tabanı 0,20). Karar düzeyinde, eğitim verisindeki gelmeme oranından "
  "hesaplanan basit bir sabit oranın (her 10 yere yaklaşık 12,5 randevu) test günlerinde toplam maliyeti <b>4.463'ten 517'ye (≈ %88)</b> düşürdüğü görüldü; "
  "en iyi model tabanlı politika yalnızca ≈ 40 puan daha iyi ve bölmeye göre oynuyor.")
T([["Ölçü", "Değer"],
   ["Veri / hedef", "110.527 randevu · gelmeme oranı %20,19"],
   ["Eğitim / test (katmanlı, %80/%20)", "88.417 / 22.105 satır; 27 test günü"],
   ["Taban çizgisi (fazla randevu yok)", "toplam maliyet 4.463"],
   ["Seçilen politika: eğitimden türetilen oran r = 1,253", "toplam maliyet 517 (boşa 173 + yer bulamayan 172 × 2)"],
   ["En iyi model tabanlı politika (beklenen gelmeyen Σp, ağaç)", "478; 4 tohumda 448–520"],
   ["Model gücü (test PR-AUC)", "ağaç 0,335 · lojistik 0,306 (taban 0,202)"],
   ["Kümeleme", "74 mahalle, k = 2, siluet 0,289 → ayrışma zayıf"]], [8.2, 8.4])

# ================= 1 =================
H1("1 · İş problemi ve başarı ölçütü")
H2("Hangi karar verilecek?")
P("Bir randevu gününe kapasitenin üstünde kaç randevu verileceği. \"Bu hasta gelmez\" tahmini tek başına karar değildir; bu tahmin "
  "\"10 yer için 12 randevu verelim\" gibi bir orana dönüşür. Veride randevu saati yok, yalnızca gün var; bu yüzden karar birimi <b>gündür</b>.")
H2("Başarı neyle ölçülecek?")
P("Toplam maliyet = <b>boşa giden randevu</b> (verilen slot, gelen hasta sayısından fazlaysa) × 1 + <b>yer bulamayan hasta</b> (gelen hasta, verilen slottan fazlaysa) × 2. "
  "Yer bulamayan hastayı iki kat pahalı saydık: sağlık hizmetinden geri çevrilmek, boş bir slottan daha ağır bir sorundur. Başarı eşiği: seçilen politikanın maliyeti, "
  "\"fazla randevu verme\" taban politikasından en az %80 düşük olmalı. Bu oran bir varsayımdır; bölüm 7'de c2 = 1, 2, 3, 5 için duyarlılık gösterilmiştir.")
H2("Kısıtlar")
B(["Poliklinik kapasitesi sabit; yer bulamayan hasta mağdur olur.",
   "Sağlık verisi özel nitelikli kişisel veridir (KVKK md. 6); hasta kimliği raporda gösterilmez.",
   "Veri tek şehir (Vitória, Brezilya), Nisan–Haziran 2016; başka yerlere genellenemez.",
   "Model hastayı reddetmek için değil, yalnızca planlama için kullanılır.",
   "Üç haftalık süre; SVM ve sinir ağı kullanılmadı (derste anlatılmadı)."])

# ================= 2 =================
H1("2 · Veri anlayışı")
H2("2.0 Veri kümesi seçimi ve neden bu veri")
P("Katalogdaki b projesi (Kaggle, Medical Appointment No Shows) seçildi. Neden: (1) 110.527 satır, kümeleme ve çapraz doğrulama için yeterince büyük (yönerge, birkaç yüz satırlık verinin anlamlı sonuç vermediğini söylüyor); "
  "(2) hazır ve ikili bir hedef sütunu var (<i>No-show</i>), türetmeye gerek yok; (3) karar odaklı bir problem: tahminin doğrudan operasyonel bir karara (aşırı rezervasyon) dönüşmesi; "
  "(4) sosyal yardım ve mahalle sütunları etik tartışmayı somut kılıyor. Varyant: <b>b1 · Aşırı rezervasyon</b>.")
H2("2.1 Veri sözlüğü")
T([["Sütun", "Ne ölçer", "Birim / ölçek", "Eksik işareti", "Not"],
   ["PatientId", "Hasta kimliği", "nominal", "yok", "62.299 farklı hasta; modele girmez"],
   ["AppointmentID", "Randevu kimliği", "nominal", "yok", "110.527 benzersiz; modele girmez"],
   ["Gender", "Cinsiyet", "F / M, nominal", "yok", ""],
   ["ScheduledDay", "Randevunun alındığı an", "tarih-saat, UTC", "yok", "bekleme günü ve kayıt saati buradan türer"],
   ["AppointmentDay", "Randevu günü", "tarih (27 gün)", "yok", "saat bilgisi yok → slot = gün"],
   ["Age", "Yaş", "yıl, oran", "−1 (1 satır)", "3.539 satır 0 yaş (bebek, geçerli)"],
   ["Neighbourhood", "Mahalle", "nominal, 81 değer", "yok", "kodlama kararı bu sayıya bakılarak verildi"],
   ["Scholarship", "Sosyal yardım (Bolsa Família)", "0/1", "yok", "etik analizin ana sütunu; modelden çıkarıldı"],
   ["Hipertension, Diabetes, Alcoholism", "Hastalık/bağımlılık", "0/1", "yok", "sütun adı kaynakta yazım hatalı, aynen bırakıldı"],
   ["Handcap", "Engel sayısı", "0–4, sayım", "yok", "ikili değil (5 değer)"],
   ["SMS_received", "SMS hatırlatma", "0/1", "yok", "rastgele dağıtılmamış (yalnız uzun bekleyenlere)"],
   ["No-show", "Hedef: gelmedi mi", "Yes/No", "yok", "Yes = gelmedi (%20,19)"]], [3.2, 3.4, 2.6, 2.2, 5.2])
H2("2.2 Keşifsel analiz")
IMG("eda.png", 15.5, "Şekil 1. Hedef dağılımı, yaş dağılımı, bekleme günü aralığına göre gelmeme oranı, en kalabalık 15 mahallede gelmeme oranı.")
T([["Beş sayı özeti", "min", "Q1", "medyan", "Q3", "max"],
   ["Age", "−1", "18", "37", "55", "115"], ["bekleme_gunu", "−6", "0", "4", "15", "179"], ["Handcap", "0", "0", "0", "0", "4"]], [4.6, 2.4, 2.4, 2.4, 2.4, 2.4])
P("Aykırı taraması: <b>Age &lt; 0</b> 1 satır; <b>Age &gt; 100</b> 7 satır (102 ve 115); <b>bekleme &lt; 0</b> 5 satır (randevu, alınmadan önceki güne yazılmış); "
  "bekleme &gt; 90 gün 217 satır; yinelenen satır 0; bir hastanın en çok randevusu 88; hastaların %60,9'u tek randevulu.")
IMG("bekleme.png", 11.5, "Şekil 2. Randevu, alındığı günden kaç gün sonraysa gelmeme oranı (eğitim kümesi). Aynı gün alınan randevuda yalnızca %4,6 gelmiyor.")
H2("2.3 Veri kalitesi — altı boyut")
T([["Boyut", "Bulgu"],
   ["Doğruluk", "Yaşı −1 olan 1 ve yaşı 115 olan 5 satır; randevu gününden önce alınmış 5 satır."],
   ["Bütünlük", "Hiçbir sütunda boş hücre yok; eksik değer \"−1\" kılığında yalnızca Age'de, 1 satır."],
   ["Tutarlılık", "Alınma tarihi randevu gününden sonra olan 5 satır tutarsız; Handcap 0–4 arası sayı, ikili değil."],
   ["Zamanlılık", "Nisan–Haziran 2016, tek şehir; bugünkü karara olduğu gibi taşınmaz."],
   ["Geçerlilik", "İkili sütunlar gerçekten 0/1, Gender yalnız F/M."],
   ["Benzersizlik", "AppointmentID benzersiz, yinelenen satır 0; PatientId tekrar eder (aynı hasta çok randevu alıyor)."]], [3.2, 13.4])

# ================= 3 =================
H1("3 · Ön işleme")
H2("3.1 Eksik envanteri ve kararlar")
P("Hiçbir sütunda boş (NaN) hücre ve boş metin yok. Kılık değiştirmiş eksik yalnızca <b>Age = −1</b> (1 satır). Sıfır değerleri: Age 3.539 (bebek), "
  "Scholarship 99.666, Hipertension 88.726, Diabetes 102.584, Alcoholism 107.167, Handcap 108.286, SMS_received 75.045 (ikili sütunlarda anlamlı değerler, eksik değil).")
T([["Bulgu", "Sayı", "Karar", "Gerekçe"],
   ["Age = −1", "1", "NaN yap, Pipeline medyanla doldursun", "Yaş eksi olamaz; 1 satır için veriyi silmeye gerek yok."],
   ["Age ≥ 110", "5 (hepsi 115)", "Aynı: NaN yap, medyanla doldur", "115 şüpheli; 5 satır sonucu etkilemez. 102 yaşındaki 2 hasta mümkün, bırakıldı."],
   ["bekleme < 0", "5", "Sil", "Randevu alınmadan önce gerçekleşemez. Kural yalnız tarihe bakar, hedefe bakmaz (tesadüfen 5'i de Yes)."],
   ["Neighbourhood (81 değer)", "7 mahalle < 100 randevulu", "One-hot; 100'den azı tek \"seyrek\" sütunu", "110 bin satırda 81 sütun taşınabilir; ama 1 randevulu mahalle gürültüdür. Birleştirme skoru değiştirmedi (PR-AUC 0,3067 → 0,3067)."],
   ["Handcap", "5 değer", "Sayı olarak bırak", "Engel sayısıdır, one-hot gereksiz."],
   ["PatientId, AppointmentID", "–", "Modele girmez", "Kimliktir, bilgi taşımaz."],
   ["Ölçekleme", "–", "StandardScaler yalnız sayısallara, Pipeline içinde", "Lojistik regresyon ölçeğe duyarlıdır; aynı Pipeline iki modele de verildi."],
   ["Kodlama", "–", "OneHotEncoder(handle_unknown=ignore)", "Testte görülmemiş mahalle hata vermesin."]], [3.1, 2.4, 4.2, 6.9])
H2("Doldurma ve ölçekleme gerekçesi: neden medyan, dağılıma bakış")
P("Eksik/aykırı işaretlenen 6 <i>Age</i> satırı Pipeline içinde <b>medyanla</b> doldurulur. Dağılıma baktık (eğitim kümesi): <i>Age</i> ortalaması 37,1, medyanı 37, çarpıklık katsayısı <b>0,12</b>; yani yaş "
  "<b>neredeyse simetrik</b>, ortalama ile medyan arasındaki fark ihmal edilebilir. Medyanı yine de seçtik, çünkü ortalamadan farklı olarak 115 gibi uç değerlere dayanıklı; yalnızca 6 satırı doldurduğumuz için sonuç bu seçimden etkilenmiyor. "
  "<i>bekleme_gunu</i> ise çarpık (çarpıklık <b>2,65</b>; ortalama 10,2 gün, medyan 4 gün) ve eksiği yok, doldurulmuyor. <b>Ölçekleme (StandardScaler)</b> lojistik regresyon için gerekli (ölçeğe duyarlı), karar ağacı için gereksiz ama aynı Pipeline iki modele de verildi. "
  "Sınırlama: standart ölçekleme <i>bekleme_gunu</i>'nun çarpıklığını gidermez; lojistik için logaritmik dönüşüm denenmedi.")
H2("3.2 Türetilen öznitelikler: randevudan önce bilinebilir mi?")
T([["Öznitelik", "Nasıl türedi", "Randevudan önce bilinir mi?"],
   ["bekleme_gunu", "AppointmentDay − ScheduledDay (gün)", "Evet: randevu alınırken belli"],
   ["randevu_gunu", "Randevu günü haftanın günü", "Evet"],
   ["kayit_saati", "ScheduledDay saati", "Evet"],
   ["SMS_received", "Kaynaktaki sütun", "Evet (randevu öncesi hatırlatma); gönderim kuralı bekleme süresine bağlıdır"]], [3.4, 6.2, 7.0])
P("<b>Hangi sütunlar randevudan sonra oluşuyor?</b> 14 ham sütunu tek tek okuduk: randevudan <i>sonra</i> oluşan <b>tek sütun hedefin kendisi, <i>No-show</i></b> (hasta geldi mi); "
  "kalan 13 sütun randevu alınırken ya da öncesinde bellidir (<i>AppointmentDay</i> planlanan gündür, <i>SMS_received</i> randevu öncesi gönderilen hatırlatmadır, hastalık ve sosyal yardım bilgileri kayıt anında vardır). "
  "<i>No-show</i> modele konursa model cevabı okur ve %99'luk sahte bir doğruluk çıkar; bu yüzden hedef sütun öznitelik listesinin dışında tutulmuştur. Ayrıca randevu gününden önce alınmış görünen 5 satır (bekleme &lt; 0) tutarsız kayıttır, silinmiştir. "
  "Hedefe (<i>No-show</i>) ya da randevu sonrasına ait hiçbir sütun öznitelik listesinde yok. Nihai öznitelikler: Age, bekleme_gunu, kayit_saati, Gender, "
  "Neighbourhood, randevu_gunu, Hipertension, Diabetes, Alcoholism, Handcap, SMS_received. <b>Scholarship</b> etik gerekçeyle modelden çıkarıldı (bölüm 10).")
H2("3.3 Sızıntı önlemi: işlem sırası")
KUTU("<b>Ham veri → (1) eksik envanteri, yalnız bakmak → (2) satır bazlı türetme ve sabit kurallı temizlik</b> (ortalama/medyan/eşik öğrenmez; bölmeden önce olması sızıntı değildir) "
     "→ <b>(3) eğitim/test bölmesi</b> (katmanlı, test %20, tohum 42; ilk \"öğrenen\" adımdan önce) → <b>(4) Pipeline</b>: medyanla doldurma, ölçekleme, one-hot yalnızca eğitim katında öğrenilir "
     "→ (5) model ve çapraz doğrulama (Pipeline her katmanda yeniden fit edilir).<br/>Kural: bu çalışmada <i>fit</i> yalnızca eğitim verisinde ve Pipeline içinde geçer; "
     "istisna, eğitimden çıkan mahalle profilinde denetimsiz kümeleme ve aykırı değer analizidir (hedef ve test kullanılmaz).")

# ================= 4 =================
H1("4 · Denetimsiz analiz: birliktelik kuralları")
P("Birliktelik kuralı (Apriori) seçtik; pivot tablosunu da yaptık ama ana analiz Apriori. Çünkü <i>lift</i>, iki şeyin ne kadar sık birlikte görüldüğünü tek rakamla söyler. "
  "Pivot'taki mahalle × gün hücreleri küçük olduğundan oranlar oynak (0,14–0,31). Analiz yalnızca eğitim kümesinde, minimum destek 0,02 ile yapıldı; sonucu <i>gelmedi</i> olan 8 kural çıktı.")
T([["#", "Öncül", "Sonuç", "Destek", "Güven", "Lift"],
   ["1", "uzun_bekleme (&gt;7 gün)", "SMS_received, gelmedi", "0,0635", "0,177", "1,999"],
   ["2", "uzun_bekleme, SMS_yok", "gelmedi", "0,0517", "0,360", "1,786"],
   ["3", "SMS_received", "uzun_bekleme, gelmedi", "0,0635", "0,198", "1,721"],
   ["4", "uzun_bekleme", "gelmedi", "0,1152", "0,320", "1,587"],
   ["5", "SMS_received, uzun_bekleme", "gelmedi", "0,0635", "0,294", "1,455"],
   ["6", "SMS_received", "gelmedi", "0,0884", "0,276", "1,366"],
   ["7", "uzun_bekleme", "gelmedi, SMS_yok", "0,0517", "0,144", "1,266"],
   ["8", "Scholarship", "gelmedi", "0,0234", "0,238", "1,180"]], [0.8, 5.0, 4.6, 2.0, 2.0, 2.2])
P("<b>Okuma:</b> 7 günden uzun bekleyen hastaların gelmeme olasılığı genel ortalamanın 1,59 katı. <b>Dikkat:</b> SMS ve uzun bekleme birlikte geliyor, çünkü SMS yalnızca "
  "uzun bekleyenlere gönderilmiş; bu bir nedensellik değil, gönderim politikasının izidir.")

# ================= 5 =================
H1("5 · Sınıflandırma")
H2("5.1 Model seçimi")
P("Veri bir tablo, 110 bin satır, karışık sütunlar, hedef dengesiz (%20 gelmez). Üç model karşılaştırıldı: <b>taban çizgisi</b> (\"herkes gelir\", doğruluk %79,8); "
  "<b>karar ağacı</b> (derinlik 5), \"bekleme şu kadar günden uzunsa şunu der\" diye insan diline çevrilebildiği için açıklanabilirlik şartını karşılar; "
  "<b>lojistik regresyon</b>, her sütunun yönünü katsayıyla verir ve olasılık üretir, eşik kaydırma için doğaldır. Ağaç derinliği 5: 3'ten 5'e CV PR-AUC +0,017, 5'ten 8'e yalnız +0,005 "
  "ama yaprak sayısı 32 → 206 (okunabilirlik düşer).")
H2("5.2 Sonuçlar (aynı test kümesi, eşik 0,50)")
T([["Model", "Doğruluk", "Duyarlılık", "Kesinlik", "F1", "ROC-AUC", "PR-AUC"],
   ["taban: herkes gelir", "0,7981", "0,0000", "0,0000", "0,0000", "0,5000", "0,2019"],
   ["karar ağacı (derinlik 5)", "0,7982", "0,003", "0,5500", "0,0049", "0,7196", "0,3354"],
   ["lojistik regresyon", "0,7955", "0,0168", "0,3606", "0,0321", "0,6628", "0,3057"],
   ["karar ağacı (ağırlıklı)", "0,6065", "0,7757", "0,3102", "0,4432", "0,7195", "0,3342"],
   ["lojistik (ağırlıklı)", "0,6543", "0,5870", "0,3112", "0,4068", "0,6680", "0,3061"]], [4.6, 2.0, 2.1, 2.0, 1.9, 2.0, 2.0])
H2("5.3 Açıklanabilirlik: bir kural, insan dilinde")
P("Ağaç, bekleme süresini en önemli öznitelik buluyor (önem skoru %81, ardından yaş %12,6 ve SMS %2,5). Ölçeklenmiş eşikler ham birime çevrildiğinde (eğitim ortalaması 10,19 gün / 37,1 yaş; "
  "standart sapma 15,28 / 23,08) kural şudur:")
KUTU("<b>\"Randevu en az 1 gün sonraya verilmiş, hasta 44 yaşın altında ve bekleme 9,5 günden uzunsa model 'gelmeyecek' diyor; çünkü eğitimde bu gruptaki hastaların %37'si gelmemiş (genel %20).\"</b> "
     "Tersine, aynı gün alınan randevuda 21 yaşın üstü hastaların yalnızca yaklaşık %3,5'i gelmemiş.")
P("Lojistik katsayı uçları: SMS_received +0,357, bekleme_gunu +0,372 (gelmeme olasılığını artırır); mahalle katsayıları (örn. SANTOS DUMONT +0,440, JARDIM CAMBURI −0,387) "
  "mahalleye özgü farklar gösterir.")

# ================= 6 =================
H1("6 · Değerlendirme")
H2("6.1 Ölçüt seçimi")
P("<b>Neden doğruluk değil?</b> \"Herkes gelir\" demek bile %79,8 doğruluk alır; doğruluk dengesiz veride bir şey söylemez. Ağaç (%79,82) ve lojistik (%79,55) doğrulukta tabandan ayırt edilemiyor, "
  "ama gelmeyenleri yakalama oranları (duyarlılık) %0,25 ve %1,68. <b>Hangi hata daha pahalı?</b> Yanlış negatif (gelmeyecek hastaya \"gelir\" demek) slotu boşa çıkarır (maliyet 1); "
  "yanlış pozitif (gelecek hastaya \"gelmez\" demek) fazla randevuya yol açar, o hasta yer bulamayabilir (maliyet 2). Bu yüzden model için <b>duyarlılık, kesinlik ve PR-AUC</b>, karar için <b>toplam maliyet</b> raporlandı.")
H2("6.1b Karışıklık matrisleri (test, 22.105 satır; pozitif sınıf = gelmedi)")
T([["Model · eşik", "Gerçek gelen, \"gelir\" dendi (TN)", "Gelen, \"gelmez\" dendi (FP)", "Gelmeyen, \"gelir\" dendi (FN)", "Gelmeyen, \"gelmez\" dendi (TP)", "Duyarlılık", "Kesinlik"],
   ["taban: herkes gelir", "17.642", "0", "4.463", "0", "0,000", "–"],
   ["karar ağacı · 0,50", "17.633", "9", "4.452", "11", "0,003", "0,550"],
   ["lojistik · 0,50", "17.509", "133", "4.388", "75", "0,017", "0,361"],
   ["lojistik · 0,28", "15.124", "2.518", "3.174", "1.289", "0,289", "0,339"],
   ["karar ağacı · 0,32", "14.851", "2.791", "2.886", "1.577", "0,353", "0,361"],
   ["ağaç, ağırlıklı · 0,50", "9.944", "7.698", "1.001", "3.462", "0,776", "0,310"],
   ["lojistik, ağırlıklı · 0,50", "11.843", "5.799", "1.843", "2.620", "0,587", "0,311"]], [3.6, 2.5, 2.3, 2.5, 2.4, 1.7, 1.6])
P("<b>Yanlış tahminin maliyeti iki yönde:</b> FN (gelmeyecek hastaya \"gelir\" demek) boş slot demektir, maliyeti 1; FP (gelecek hastaya \"gelmez\" demek) fazla randevuyla o hastanın yer bulamaması demektir, maliyeti 2. "
  "Eşiği düşürmek FN'yi azaltır (daha çok gelmeyeni yakalar) ama FP'yi artırır; örnek: lojistikte 0,50 → 0,28 duyarlılığı 0,017'den 0,289'a çıkarır, yanlış alarmı 133'ten 2.518'e çıkarır.")
H2("6.2 Çapraz doğrulama ve eğriler")
T([["5-kat CV (eğitim)", "duyarlılık", "kesinlik", "F1", "ROC-AUC", "PR-AUC"],
   ["karar ağacı", "0,005 ± 0,003", "0,504 ± 0,143", "0,009 ± 0,006", "0,724 ± 0,004", "0,342 ± 0,005"],
   ["lojistik regresyon", "0,016 ± 0,001", "0,325 ± 0,023", "0,031 ± 0,002", "0,666 ± 0,005", "0,306 ± 0,005"]], [3.6, 2.6, 2.7, 2.6, 2.6, 2.5])
P("Test ve CV aynı şeyi söylüyor: ağaç PR-AUC'de lojistikten ≈ 0,03 önde; fark CV oynaklığının (±0,005) çok üstünde. Eşik 0,50'de ikisi de neredeyse hiç \"gelmeyecek\" demiyor "
  "çünkü olasılıklar 0,50'ye ulaşmıyor; bu yüzden eşik kaydırma (bölüm 7, yol 2) gerekli.")
IMG("roc_pr.png", 15.5, "Şekil 3. ROC ve kesinlik–duyarlılık eğrileri (test kümesi).")

# ================= 7 =================
H1("7 · Varyant b1 — Aşırı rezervasyon: üç çözüm yolu")
P("Test kümesinde her randevu gününde N randevu verilmiş ve A hasta gelmiş. Bir politika o güne K slot ayırır: <b>boşa giden = max(K − A, 0)</b>, <b>yer bulamayan = max(A − K, 0)</b>. "
  "Taban politikada K = N (boşa giden = gelmeyen sayısı). Üç yol aynı 27 test gününde, tek tabloda, taban çizgisiyle karşılaştırıldı:")
B(["<b>Yol 1 · sabit oran:</b> K = N / r. Oranlar 1,1 · 1,2 · 1,3 ve eğitimden türetilen r = 1/(1 − 0,2019) = 1,253 (test verisine bakılmadan).",
   "<b>Yol 2 · eşik kaydırma:</b> K = N − #(p ≥ eşik); eşik 0,20–0,40 arası 0,02 adım (+ 0,50, 0,60, 0,70). Ek olarak eşiksiz beklenen gelmeyen politikası: K = N − Σp.",
   "<b>Yol 3 · sınıf ağırlığı:</b> class_weight='balanced' ile yeniden eğitilen modelin olasılıkları, eşik 0,50–0,80 arası."])
T([["Yol", "En iyisi", "Boşa", "Yer bulamayan", "Toplam maliyet"],
   ["Taban", "fazla randevu yok", "4.463", "0", "4.463"],
   ["Yol 3 · sınıf ağırlığı", "ağaç ağırlıklı, eşik 0,65", "281", "377", "1.035"],
   ["Yol 2 · eşik kaydırma", "ağaç, eşik 0,32 (lojistik, 0,28: 1.688)", "382", "287", "956"],
   ["Yol 1 · sabit oran", "10→12", "785", "6", "797"],
   ["<b>Yol 1 · eğitimden oran (SEÇİLEN)</b>", "<b>r = 1,253</b>", "173", "172", "<b>517</b>"],
   ["Ek · beklenen gelmeyen Σp", "ağaç / lojistik", "144 / 261", "167 / 263", "478 / 787"]], [4.6, 5.0, 2.0, 2.6, 2.4])
IMG("karar.png", 14.5, "Şekil 4. Politikaların toplam maliyeti (c1 = 1, c2 = 2; 27 test günü). Tam tablo (49 satır) Colab defterinde ve karar_tablosu.csv dosyasında.")
H2("Seçilen politika ve gerekçesi")
P("<b>Eğitimden türetilen sabit oran</b> seçildi: en basit, test verisine bakmadan hesaplanıyor ve hasta bazında tahmin yapmıyor (adalet riski yok). Neden model tabanlı bir politika değil? "
  "Gün başına yaklaşık 860 randevu var ve günlük gelmeme oranı hep ≈ %20 (27 günde 0,16–0,23). Sabit oran bunu zaten yakalıyor; model hastayı tek tek ayırt etse bile günlük toplamı pek değiştirmiyor. "
  "En iyi model tabanlı politika (Σp, ağaç, 478) sabit orandan (517) yalnızca ≈ 40 puan iyi.")
H2("c2 duyarlılığı")
T([["c2 (c1 = 1)", "Tablonun ilk satırı (49 satırlık güncel tablo)", "Maliyet", "En iyi sabit oran"],
   ["1", "yol 2 · Σp · ağaç", "311", "10→13 (636)"], ["2", "yol 2 · Σp · ağaç", "478", "10→12 (797)"],
   ["3", "yol 2 · Σp · ağaç", "645", "10→12 (803)"], ["5", "yol 1 · sabit 10→12", "815", "10→12 (815)"]], [2.6, 6.2, 2.6, 5.2])
P("Sonuç c2'ye duyarlı. c2 = 1, 2, 3'te ilk iki satır Σp ağaç ve eğitimden türetilen orandır (c2 = 1'de 311 ve 345; c2 = 2'de 478 ve 517; c2 = 3'te 645 ve 689); "
  "c2 = 5'te sabit 10→12 (815) birinci olur. Yalnız sabit oranlara bakılırsa c2 = 1'de 10→13, c2 ≥ 2'de 10→12 en iyisidir. c2 = 2 bir varsayımdır. "
  "(Tablo, 49 satırlık güncel karar tablosundan hesaplanmıştır.)")
H2("Tohum duyarlılığı (bölme + model tohumu; c2 = 2; taban her zaman 4.463)")
T([["Tohum", "İlk satır (en düşük)", "Yol 1 eğitimden r", "Yol 1 sabit 10→12", "Yol 2 eşik (loj. / ağaç)", "Yol 3 en iyi"],
   ["42", "Σp ağaç 478", "517", "797", "1.688 / 956", "1.035"], ["1", "Σp ağaç 511", "593", "779", "1.683 / 787", "1.826"],
   ["7", "Σp ağaç 520", "613", "786", "1.580 / 1.503", "1.469"], ["123", "Σp ağaç 448", "517", "780", "1.691 / 832", "1.170"]], [1.5, 3.4, 2.7, 3.0, 3.4, 2.6])
P("Eğitimden oran 517–613, en iyi model politikası 448–520: aralıklar üst üste biniyor. Eşik yolları ve sınıf ağırlığı bölmeye göre belirgin biçimde oynuyor.")

# ================= 8 =================
H1("8 · Kümeleme: mahalle profilleri")
P("Analiz birimi mahalle (eğitimde ≥ 100 randevulu 74 mahalle). Profil: gelmeme oranı, yaş ortalaması, SMS oranı, sosyal yardım oranı, ortalama bekleme (yalnız eğitim kümesinden, "
  "betimleyici; modele girmez). K-means, k seçimi dirsek ve siluetle yapıldı.")
IMG("kume_secimi.png", 13.5, "Şekil 5. Dirsek (atalet) ve siluet eğrileri. Siluet: k=2 0,289 · k=3 0,249 · k=4 0,229 · k=5 0,213 · k=6 0,224 · k=7 0,235 · k=8 0,216.")
P("k = 2 seçildi (en yüksek siluet); ancak her k için siluet 0,30'un altında: <b>mahalleler net gruplara ayrılmıyor</b>.")
T([["Küme", "Mahalle", "Gelmeme oranı", "Tek cümlelik tarif", "Önerilen müdahale"],
   ["0", "43", "%20,5", "Daha genç (34,7), sosyal yardım oranı yüksek (%14), randevusu çabuk verilen (7,9 gün) mahalleler", "Gelmeme biraz yüksek: ek hatırlatma (SMS/arama)"],
   ["1", "31", "%19,5", "Daha yaşlı (41,3), sosyal yardım oranı düşük (%4), randevuya uzun beklenen (12,1 gün) mahalleler", "Bekleme uzun: randevudan önce yeniden teyit"]], [1.4, 1.8, 2.2, 6.6, 4.6])
P("<b>Kümeler 74 nokta üzerinde kuruldu ve farklı yöntemlerde tekrar etmiyor.</b> Aynı 74 mahalle profilinde (5 özellik, standartlaştırılmış, k = 2) K-means'e karşı Ward bağlantılı hiyerarşik kümeleme ile uyum (düzeltilmiş Rand indeksi, ARI) yalnızca <b>0,23</b>, "
  "Gauss karışım modeliyle <b>0,45</b>, ortalama bağlantılı hiyerarşik kümelemeyle 0,01 (tek mahalleyi ayrı küme yaptı: 73 + 1). ARI = 1 aynı bölünme, ≈ 0 rastgele uyum demektir; "
  "yani bölünme yönteme göre değişiyor. Bu, düşük siluetle (0,289) birlikte <b>\"bu veride ayrık mahalle segmenti yok\"</b> sonucunu destekler.")
P("Dürüst not: iki küme arasındaki gelmeme farkı yalnızca 1 puan; 74 mahalle kümeleme için az olduğundan siluet de çok güvenilir bir ölçü değil. Mahalle gelmeme oranları tek tek 0,148–0,292 arasında "
  "(standart sapma 0,029; yalnız şansla beklenen ≈ 0,012): mahalleler gerçekten farklı ama ayrık segment yok, bir süreklilik var.")

# ================= 9 =================
H1("9 · Anomali tespiti")
P("<b>Uygulandı.</b> Yaş, bekleme günü ve hasta başına randevu sayısı üzerinde IsolationForest (contamination = 0,01), yalnız eğitim kümesinde: 885 / 88.417 satır işaretlendi. "
  "Temizlikte \"hata mı?\" diye bakmıştık; burada \"keşif mi?\" diye bakıldı.")
P("885 aykırının 651'i çok randevulu hasta (en az 20 randevu), 223'ü en az 60 gün bekleyen, 63'ü en az 85 yaşında. <b>Bunlar kayıt hatası gibi durmuyor; gerçek ama nadir durumlar</b> "
  "(tekrar kontrole gelen kronik hastalar gibi). Gelmeme oranı aykırılarda %10, diğerlerinde %20; ≥ 20 randevulu hastalarda yalnızca %4: bu hastalar neredeyse hiç kaçırmıyor. "
  "Uyarı: \"hasta başına randevu sayısı\" hastanın gelecekteki randevularını da saydığı için modele <b>girmedi</b> (girerse sızıntı olurdu).")

# ================= 10 =================
H1("10 · Etik ve mahremiyet")
P("Katalogun sorusu: model bazı hasta gruplarını sistematik olarak \"güvenilmez\" sayabilir; sosyal yardım durumunun modelde olması adalet sorunu doğurur. Ölçtük:")
T([["Model (eşik)", "Scholarship", "n", "Gerçek gelmeme", "\"Gelmeyecek\" denme", "Duyarlılık", "FPR"],
   ["lojistik, Scholarship modelde (0,30)", "0", "19.948", "0,198", "0,131", "0,227", "0,107"],
   ["", "1", "2.157", "0,234", "0,214", "0,347", "0,174"],
   ["lojistik, Scholarship çıkarılmış (0,30)", "0", "19.948", "0,198", "0,137", "0,234", "0,113"],
   ["", "1", "2.157", "0,234", "0,142", "0,234", "0,114"],
   ["güncel model (0,28)", "0", "19.948", "0,198", "0,171", "0,287", "0,142"],
   ["", "1", "2.157", "0,234", "0,186", "0,301", "0,151"]], [5.0, 1.8, 1.5, 2.2, 2.4, 1.9, 1.8])
B(["Sosyal yardım alanlara \"gelmeyecek\" denme oranı <b>1,6 kat</b> yüksekti (0,214 vs 0,131) ve yanlış alarm oranı 0,174 vs 0,107: aşırı rezervasyon onlara uygulansa yer bulamama riski yapısal olarak daha yüksek olurdu.",
   "Bu yüzden <b>Scholarship modelden çıkarıldı</b>: fark kapandı (0,142 vs 0,137), PR-AUC yalnız 0,001 düştü. Mahalle üzerinden dolaylı öğrenme ölçüldü: fark kapandığına göre küçük.",
   "<b>Seçilen politika modelsiz</b> (sabit oran): kimseye tek tek \"güvenilmez hasta\" damgası yok. Cinsiyet farkı küçük (0,176 vs 0,165).",
   "Model bir <b>planlama aracıdır</b>, hastayı reddetme aracı değildir. Sağlık verisi özel nitelikli kişisel veridir (KVKK md. 6); veri anonim, PatientId raporda gösterilmedi."])

# ================= 11 =================
H1("11 · Sonuç, sınırlar ve neye güvenmiyorum")
H2("Bulgular")
B(["<b>En belirleyici şey bekleme süresi:</b> aynı gün %4,6, 1–7 gün %24, 30 günden fazla %33 gelmeme.",
   "<b>Doğruluk yanıltıcı:</b> \"herkes gelir\" %79,8; modelin gerçek gücü PR-AUC'de (0,31–0,34, tahmin tabanı 0,20).",
   "<b>Fazla randevu vermek işe yarıyor:</b> maliyet 4.463 → 517 (≈ %88); oran ≈ 12,5 randevu / 10 yer.",
   "<b>Model sabit orana az katıyor:</b> en iyi model 478, sabit oran 517; fark bölmeye göre oynayan kadar küçük.",
   "<b>Sosyal yardım sütunu modelden çıkarılınca adalet farkı kapandı;</b> kayıp yalnızca 0,001 PR-AUC."])
H2("Neye güvenmiyorum")
B(["<b>Simülasyon geçmiş veriyle:</b> fazla randevu uygulanınca hastaların davranışı değişebilir (\"nasılsa fazla veriyorlar\" diye gelmeyenler artabilir).",
   "<b>Sonuçlar bölmeye göre oynuyor:</b> 4 bölmede seçilen politika 517–613, en iyi model 448–520, eşik yolları 787–1.691. Gün başına bazen yalnızca 5 test randevusu var (Cumartesi).",
   "<b>SMS'e güvenmiyoruz:</b> uzun bekleyenlerde SMS alanlar %29,4, almayanlar %36,0 gelmiyor; ama SMS rastgele dağıtılmamış, \"SMS işe yarıyor\" demiyoruz.",
   "<b>Tek şehir, 3 ay, 2016:</b> başka hastaneye taşınmaz.",
   "<b>Mahalle kümeleri 74 noktada,</b> siluet 0,289 (&lt; 0,30): kümeler bulgu değil, betimleme.",
   "<b>Bölme türü:</b> katmanlı rastgele bölmede 10.436 hasta hem eğitimde hem testte; hasta bazlı bölmede sonuç neredeyse aynı (lojistik PR-AUC 0,307 → 0,299; ağaç 0,335 → 0,336). "
   "Zamana göre bölmede ağaç 0,335'ten 0,306'ya düştü: model başka döneme taşındığında zayıflıyor (bu üç sayı Scholarship modelde iken yapılan ek deneyden; yönü değişmez).",
   "<b>Test üzerinde seçim:</b> eşik ve oran listesi test günlerinde karşılaştırıldı; en iyi satırın maliyeti biraz iyimser. Seçilen oran eğitimden türetildiği için bundan etkilenmiyor."])

# ================= İŞ BÖLÜMÜ / YZ =================
H1("Grup içi iş bölümü")
P("Veri hazırlama, ön işleme, modelleme, değerlendirme, b1 karar tablosu, kümeleme, anomali, etik analiz ve bu raporun yazımı <b>Baran Yeşilyurt</b> tarafından yürütülmüştür.")
P("<font backColor='#fff3b0'>[Aghakhan Aghayev ve Hakan Efe Tüysüz'ün gerçek katkısı burada yazılmalıdır; yapılan iş yoksa \"bu çalışmaya katkı sunmamıştır\", varsa ne yaptığı belirtilmelidir.]</font>")
H1("Yapay zekâ kullanım beyanı")
P("Yapay zekâ aracı olarak <b>Claude (Claude Code)</b> kullanılmıştır: defter iskeleti ve ön işleme Pipeline'ı, defterin gerçek veriyle çalıştırılması, ek deneyler "
  "(ağaç derinliği, tohum tekrarı, alternatif bölmeler), sonuç tablolarının derlenmesi, Power BI için CSV çıktıları ve bu raporun taslağı. <b>Kararları</b> (maliyet oranı, Scholarship'in modelden çıkarılması, "
  "parametre değerleri, seçilen politika) <b>kullanıcı vermiştir.</b> Üretilen kod sızıntı açısından hücre hücre okunmuş (aşağıdaki denetim) ve sonuçlar bağımsız iki ortamda (yerel Python 3.14 ve Colab Python 3.13) "
  "tekrarlanmıştır: 22 hücrede çıktılar birebir aynıdır, kalan iki hücrede yalnızca biçim farkı vardır.")

# ================= EK =================
H1("Ek A · Sızıntı denetimi (10 soru)")
T([["#", "Soru", "Cevap"],
   ["1", "train_test_split ilk veri dokunuşu mu?", "Evet; öncesinde yalnız salt-bakma EDA ve satır bazlı kurallar (öğrenme yok). Doldurma/ölçekleme/kodlama bölmeden sonra, Pipeline içinde."],
   ["2", "Ön işleme Pipeline içinde mi?", "Evet. Elle fit_transform yalnız eğitimden çıkan mahalle profilinde (denetimsiz kümeleme)."],
   ["3", "Hedeften/sonrasından türeyen sütun var mı?", "Hayır. Öznitelikler yalnız randevu alınırken bilinen bilgiler."],
   ["4", "Ölçüt doğruluk mu?", "Hayır: duyarlılık, kesinlik, PR-AUC ve toplam maliyet; hangi hata pahalı yazıldı."],
   ["5", "Üç yol aynı test kümesinde, tek tabloda, tabanla mı?", "Evet (49 satırlık karar tablosu)."],
   ["6", "Karar tablosu pakette, seçim onunla savunuldu mu?", "Evet (karar_tablosu.csv, bölüm 7)."],
   ["7", "Kümeler tek cümleyle tarif edildi, k gerekçeli mi?", "Evet (bölüm 8)."],
   ["8", "Anomali uygulandı mı?", "Evet (bölüm 9)."],
   ["9", "Ağaçtan kural insan diline çevrildi mi?", "Evet (bölüm 5.3)."],
   ["10", "Neye güvenmiyorum, iş bölümü, YZ beyanı dolu mu?", "Evet (bölüm 11 ve ilgili başlıklar)."]], [0.8, 6.4, 9.4])
P("Eğitim verisi dışında hiçbir yerde fit yoktur. Ek sınırlılıklar: politika/eşik seçimi test günlerinde yapıldı (iyimserlik, yukarıda belirtildi); katmanlı bölmede aynı hasta iki tarafta olabilir (etki küçük).")

def alt(c, d):
    c.saveState(); c.setFont("A", 8); c.setFillColor(colors.HexColor("#666666"))
    c.drawString(2 * cm, 1.2 * cm, "BSM 429 · b1 Aşırı Rezervasyon · G231210556 · G231210078 · B231210098")
    c.drawRightString(A4[0] - 2 * cm, 1.2 * cm, str(d.page)); c.restoreState()
doc = BaseDocTemplate(CIKTI, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.8 * cm, bottomMargin=1.8 * cm,
                      title="BSM 429 Dönem Projesi Raporu — b1 Aşırı Rezervasyon", author="BSM 429 grubu")
doc.addPageTemplates([PageTemplate(id="a", frames=[Frame(2 * cm, 1.8 * cm, A4[0] - 4 * cm, A4[1] - 3.6 * cm, id="f")], onPage=alt)])
doc.build(st)
print("tamam", CIKTI)

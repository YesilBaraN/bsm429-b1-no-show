# Defter yaması 3: zaman bölmesi yorumunu düzelt (sabit 10→12 o dönemde en iyi; newsvendor "en iyi" değil "en az kötüleşen").
import sys, nbformat
yol = sys.argv[1]; nb = nbformat.read(yol, as_version=4)
def degistir(ipucu, eski, yeni):
    s = [c for c in nb.cells if c.cell_type == "markdown" and ipucu in "".join(c.source)]
    assert len(s) == 1, ipucu
    k = "".join(s[0].source); assert k.count(eski) == 1, eski[:40]
    s[0].source = k.replace(eski, yeni)
degistir("### 📝 Seçilen politika ve gerekçesi",
         "newsvendor 816 ile ≈ %86 azalma sağlıyor ve ölçütü geçiyor.",
         "newsvendor 816 ile ≈ %86 azalma sağlıyor ve ölçütü geçiyor. (Sabit 10→12 bu dönemde 527 ile daha da iyi, ama bu şans: rastgele bölmede 797 ile 4. sıradaydı; hangi sabit oranın iyi çıkacağı döneme göre değişiyor. "
         "1000 randevu başına maliyet, rastgele → zaman bölmesi: eğitimden oran 23,4 → 50,0 · newsvendor 21,4 → 26,6 · sabit 10→12 36,0 → 17,1. Newsvendor en iyi değil, en az kötüleşen politika.)")
degistir("### 📝 Seçilen politika ve gerekçesi",
         "ve zaman bölmesinde oran kayınca daha dayanıklı.",
         "ve zaman bölmesinde oran kayınca eğitimden orana göre çok daha dayanıklı (1000 randevu başına 21,4 → 26,6; eğitimden oran 23,4 → 50,0).")
degistir("## 10 · Sonuç, sınırlar ve", "her ikisinde de daha güvenli.", "her ikisinde de eğitimden orandan daha dayanıklı.")
nbformat.write(nb, yol); print("yama3 tamam", yol)

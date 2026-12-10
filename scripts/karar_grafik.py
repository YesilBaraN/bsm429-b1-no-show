# Rapor Şekil 4: politikaların toplam maliyeti (c1 = 1, c2 = 2; 27 test günü). Seçilen: newsvendor (defter hücre 7b; maliyet 472).
# Kullanım:  python -X utf8 scripts/karar_grafik.py <proje klasörü> <çıktı klasörü>
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

PROJE, CIKTI = sys.argv[1], sys.argv[2]
kt = pd.read_csv(os.path.join(PROJE, "karar_tablosu.csv"))
def al(onek):
    return kt[kt.politika.str.startswith(onek)].iloc[0]["toplam maliyet"]
NEWSVENDOR = 472   # defter hücre 7b çıktısı (c2 = 2): eğitim günlerinde gelen oranının %66,7 yüzdeliği (0,807) → K = N × 0,807
satirlar = [
    ("Taban: fazla randevu yok", al("taban")),
    ("Yol 3 · sınıf ağırlığı (ağaç, eşik 0,65)", al("yol 3 · ağaç ağırlıklı")),
    ("Yol 2 · eşik kaydırma (ağaç, eşik 0,32)", al("yol 2 · ağaç · eşik")),
    ("Yol 1 · sabit oran 10→12", al("yol 1 · sabit")),
    ("Yol 1 · eğitimden türetilen oran 1,253", al("yol 1 · eğitimden")),
    ("Ek · beklenen gelmeyen Σp (ağaç)", al("yol 2 · beklenen gelmeyen Σp · ağaç")),
    ("Yol 1 · newsvendor, o = 0,807 (SEÇİLEN)", NEWSVENDOR),
]
fig, ax = plt.subplots(figsize=(7.4, 3.8))
etik = [s[0] for s in satirlar][::-1]; deg = [s[1] for s in satirlar][::-1]
renk = ["#718096" if "Taban" in e else ("#2b6cb0" if "SEÇİLEN" in e else "#90cdf4") for e in etik]
ax.barh(etik, deg, color=renk)
for i, v in enumerate(deg):
    ax.text(v + 60, i, f"{v:,.0f}".replace(",", "."), va="center", fontsize=9)
ax.set_xlabel("Toplam maliyet (test, 27 gün; c2 = 2)")
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.savefig(os.path.join(CIKTI, "karar.png"), dpi=130); plt.close()
print("tamam", os.path.join(CIKTI, "karar.png"))

# Rapor için grafikler: defter hücreleri aynen çalıştırılır, plt.show() yerine PNG kaydedilir.
import json, os, sys, io, contextlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd

PROJE = sys.argv[1]
CIKTI = sys.argv[2]
os.makedirs(CIKTI, exist_ok=True)
nb = json.load(open(os.path.join(PROJE, "BSM429_b1_noshow_defter.ipynb"), encoding="utf8"))
src = {i: "".join(c["source"]) for i, c in enumerate(nb["cells"]) if c["cell_type"] == "code"}
os.chdir(os.environ["TEMP"])

sayac = {"n": 0}
adlar = {8: "eda", 26: "roc_pr", 36: "kume_secimi"}
aktif = {"h": None}
def kaydet():
    ad = adlar.get(aktif["h"], f"sekil{sayac['n']}")
    sayac["n"] += 1
    plt.savefig(os.path.join(CIKTI, ad + ".png"), dpi=130, bbox_inches="tight")
    plt.close("all")
plt.show = kaydet

ns = {"display": lambda x: None, "plt": plt}
for h in [2, 3, 7, 8, 14, 15, 16, 18, 21, 25, 26, 30, 31, 32, 33, 36]:
    aktif["h"] = h
    s = src[h].replace('VERI_YOLU = "KaggleV2-May-2016.csv"', 'VERI_YOLU = r"%s\\KaggleV2-May-2016.csv"' % PROJE)
    with contextlib.redirect_stdout(io.StringIO()):
        exec(s, ns)

# ---- Özel grafik 1: bekleme süresi x gelmeme oranı (eğitim)
eg = ns["egitim"]
kut = pd.cut(eg.bekleme_gunu, [-1, 0, 7, 14, 30, 1000], labels=["Aynı gün", "1–7 gün", "8–14 gün", "15–30 gün", "30+ gün"])
g = eg.groupby(kut, observed=True)["hedef"].agg(["mean", "size"])
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.bar(g.index.astype(str), g["mean"] * 100, color="#2b6cb0")
ax.axhline(eg.hedef.mean() * 100, color="#c53030", ls="--", lw=1)
ax.text(-0.45, eg.hedef.mean() * 100 + 0.8, "genel ortalama %20,2", color="#c53030", ha="left", fontsize=9)
for i, (m, n) in enumerate(zip(g["mean"], g["size"])):
    ax.text(i, m * 100 + 0.7, f"%{m*100:.1f}".replace(".", ","), ha="center", fontsize=9)
ax.set_ylabel("Gelmeme oranı (%)"); ax.set_xlabel("Randevu, alındığı günden kaç gün sonra")
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.savefig(os.path.join(CIKTI, "bekleme.png"), dpi=130); plt.close()

# ---- Özel grafik 2: karar tablosu özeti (c2 = 2)
kt = pd.read_csv(os.path.join(PROJE, "karar_tablosu.csv"))
def al(onek):
    return kt[kt.politika.str.startswith(onek)].iloc[0]
satirlar = [
    ("Taban: fazla randevu yok", kt[kt.politika.str.startswith("taban")].iloc[0]["toplam maliyet"]),
    ("Yol 3 · sınıf ağırlığı (ağaç, eşik 0,65)", al("yol 3 · ağaç ağırlıklı")["toplam maliyet"]),
    ("Yol 2 · eşik kaydırma (ağaç, eşik 0,32)", al("yol 2 · ağaç · eşik")["toplam maliyet"]),
    ("Yol 1 · sabit oran 10→12", al("yol 1 · sabit")["toplam maliyet"]),
    ("Yol 1 · eğitimden türetilen oran 1,253 (SEÇİLEN)", al("yol 1 · eğitimden")["toplam maliyet"]),
    ("Ek · beklenen gelmeyen Σp (ağaç)", al("yol 2 · beklenen gelmeyen Σp · ağaç")["toplam maliyet"]),
]
fig, ax = plt.subplots(figsize=(7.4, 3.6))
etik = [s[0] for s in satirlar][::-1]; deg = [s[1] for s in satirlar][::-1]
renk = ["#718096" if "Taban" in e else ("#2b6cb0" if "SEÇİLEN" in e else "#90cdf4") for e in etik]
ax.barh(etik, deg, color=renk)
for i, v in enumerate(deg):
    ax.text(v + 60, i, f"{v:,.0f}".replace(",", "."), va="center", fontsize=9)
ax.set_xlabel("Toplam maliyet (test, 27 gün; c2 = 2)")
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.savefig(os.path.join(CIKTI, "karar.png"), dpi=130); plt.close()
print(sorted(os.listdir(CIKTI)))

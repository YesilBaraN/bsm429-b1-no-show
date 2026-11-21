import json, os, sys, io, contextlib
import numpy as np
PROJE = sys.argv[1]
nb = json.load(open(os.path.join(PROJE, "BSM429_b1_noshow_defter.ipynb"), encoding="utf8"))
src = {i: "".join(c["source"]) for i, c in enumerate(nb["cells"]) if c["cell_type"] == "code"}
os.chdir(os.environ["TEMP"])
ns = {"display": lambda x: None}
for h in [2, 3, 14, 15, 16, 18, 36, 37]:
    s = src[h].replace('VERI_YOLU = "KaggleV2-May-2016.csv"', 'VERI_YOLU = r"%s\\KaggleV2-May-2016.csv"' % PROJE)
    with contextlib.redirect_stdout(io.StringIO()):
        exec(s, ns)
pr = ns["profil"]; eg = ns["egitim"]
o = open(sys.argv[2], "w", encoding="utf8")
P = lambda *a: print(*a, file=o)
P("mahalle sayısı (>=50 randevu):", len(pr), "| eğitimde toplam mahalle:", eg["Neighbourhood"].nunique())
P("randevusu <50 olan mahalleler:", sorted(set(eg["Neighbourhood"].unique()) - set(pr.index)))
P("gelmeme_orani 76 mahallede: min", round(pr.gelmeme_orani.min(), 3), "max", round(pr.gelmeme_orani.max(), 3), "std", round(pr.gelmeme_orani.std(), 3))
P("binom beklenen sd ~", round(float(np.sqrt(0.2 * 0.8 / pr.randevu.mean())), 3), "(ort. randevu", round(pr.randevu.mean()), ")")
for k, g in pr.groupby("kume"):
    P("küme", k, "en kalabalık 4:", g.sort_values("randevu", ascending=False).head(4).index.tolist())
P("silüet sözlüğü:", {k: round(s, 3) for k, s in zip(range(2, 9), ns["siluet"])})
o.close()

import json, os, sys, io, contextlib
import numpy as np, pandas as pd
PROJE = sys.argv[1]
nb = json.load(open(os.path.join(PROJE, "BSM429_b1_noshow_defter.ipynb"), encoding="utf8"))
src = {i: "".join(c["source"]) for i, c in enumerate(nb["cells"]) if c["cell_type"] == "code"}
os.chdir(os.environ["TEMP"])
ns = {"display": lambda x: None}
for h in [2, 3, 14, 15, 16, 18, 36]:
    s = src[h].replace('VERI_YOLU = "KaggleV2-May-2016.csv"', 'VERI_YOLU = r"%s\\KaggleV2-May-2016.csv"' % PROJE)
    with contextlib.redirect_stdout(io.StringIO()):
        exec(s, ns)
o = open(sys.argv[2], "w", encoding="utf8"); P = lambda *a: print(*a, file=o)
from sklearn.cluster import KMeans
pr = ns["profil"].copy()
for k in [2, 3]:
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(ns["profil_olcekli"])
    pr["kume"] = km.labels_
    P(f"--- k={k}")
    P(pr.groupby("kume").agg(mahalle=("randevu","size"), randevu=("randevu","sum"), gelmeme=("gelmeme_orani","mean"), yas=("yas_ort","mean"), sms=("sms_orani","mean"), sosyal=("sosyal_yardim_orani","mean"), bekleme=("bekleme_ort","mean")).round(3).to_string())
# ağaç derinlik 3, ham birimde kurallar
from sklearn.tree import DecisionTreeClassifier
from sklearn.pipeline import Pipeline
on = ns["on_isleme"]; Xe, ye = ns["X_egitim"], ns["y_egitim"]; Xt, yt = ns["X_test"], ns["y_test"]
m = Pipeline([("on", on), ("model", DecisionTreeClassifier(max_depth=3, random_state=42))]).fit(Xe, ye)
sc = m.named_steps["on"].named_transformers_["sayisal"].named_steps["olcek"]
P("\nsayısal ölçekleyici (eğitim): ortalama", dict(zip(ns["SAYISAL"], sc.mean_.round(2))), "std", dict(zip(ns["SAYISAL"], sc.scale_.round(2))))
mu = dict(zip(ns["SAYISAL"], sc.mean_)); sd = dict(zip(ns["SAYISAL"], sc.scale_))
adlar = list(m.named_steps["on"].get_feature_names_out()); t = m.named_steps["model"].tree_
def ad(i, thr):
    a = adlar[i]
    if a.startswith("sayisal__"):
        n = a.split("__")[1]; return n, thr * sd[n] + mu[n]
    return a.split("__")[1], thr
def gez(node, kosul):
    if t.children_left[node] == -1:
        v = t.value[node][0]; n = int(v.sum()); oran = v[1] / v.sum()
        P(f"YAPRAK n={n} gelmeme={oran:.3f} :: " + " VE ".join(kosul)); return
    a, thr = ad(t.feature[node], t.threshold[node])
    gez(t.children_left[node], kosul + [f"{a} <= {thr:.2f}"]); gez(t.children_right[node], kosul + [f"{a} > {thr:.2f}"])
gez(0, [])
o.close()

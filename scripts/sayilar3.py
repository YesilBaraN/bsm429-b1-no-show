import json, os, sys, io, contextlib
import numpy as np, pandas as pd
PROJE = sys.argv[1]
nb = json.load(open(os.path.join(PROJE, "BSM429_b1_noshow_defter.ipynb"), encoding="utf8"))
src = {i: "".join(c["source"]) for i, c in enumerate(nb["cells"]) if c["cell_type"] == "code"}
os.chdir(os.environ["TEMP"])
ns = {"display": lambda x: None}
for h in [2, 3, 14, 15, 16, 18, 21]:
    s = src[h].replace('VERI_YOLU = "KaggleV2-May-2016.csv"', 'VERI_YOLU = r"%s\\KaggleV2-May-2016.csv"' % PROJE)
    with contextlib.redirect_stdout(io.StringIO()): exec(s, ns)
o = open(sys.argv[2], "w", encoding="utf8"); P = lambda *a: print(*a, file=o)
eg = ns["egitim"]
bins = pd.cut(eg.bekleme_gunu, [-1, 0, 7, 14, 30, 1000], labels=["aynı gün", "1-7", "8-14", "15-30", "30+"])
P("bekleme aralığı → gelmeme (eğitim), n:"); P(eg.groupby(bins, observed=True)["hedef"].agg(["mean", "size"]).round(3).to_string())
P("SMS × (bekleme>7):"); P(eg.groupby([eg.SMS_received, eg.bekleme_gunu > 7], observed=True)["hedef"].agg(["mean", "size"]).round(3).to_string())
P("yaş grubu → gelmeme:"); P(eg.groupby(pd.cut(eg.Age, [-1, 17, 34, 49, 64, 120]), observed=True)["hedef"].agg(["mean", "size"]).round(3).to_string())
P("Scholarship → gelmeme:", eg.groupby("Scholarship")["hedef"].agg(["mean", "size"]).round(3).to_dict())
from sklearn.tree import DecisionTreeClassifier
from sklearn.pipeline import Pipeline
on = ns["on_isleme"]; Xe, ye = ns["X_egitim"], ns["y_egitim"]
m = Pipeline([("on", on), ("model", DecisionTreeClassifier(max_depth=3, random_state=42))]).fit(Xe, ye)
sc = m.named_steps["on"].named_transformers_["sayisal"].named_steps["olcek"]
mu = dict(zip(ns["SAYISAL"], sc.mean_)); sd = dict(zip(ns["SAYISAL"], sc.scale_))
adlar = list(m.named_steps["on"].get_feature_names_out()); t = m.named_steps["model"].tree_
def ad(i, thr):
    a = adlar[i]
    if a.startswith("sayisal__"):
        n = a.split("__")[1]; return n, thr * sd[n] + mu[n]
    return a.split("__")[1], thr
def gez(node, kosul):
    if t.children_left[node] == -1:
        v = t.value[node][0]; P(f"YAPRAK gelmeme={v[1]/v.sum():.3f} :: " + " VE ".join(kosul)); return
    a, thr = ad(t.feature[node], t.threshold[node])
    gez(t.children_left[node], kosul + [f"{a} <= {thr:.2f}"]); gez(t.children_right[node], kosul + [f"{a} > {thr:.2f}"])
gez(0, [])
o.close()

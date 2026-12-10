# Newsvendor (c2/(c1+c2) yüzdeliği) için 4 tohumlu bölme tekrarı + seed 42 ayrıntıları. Defterdeki 7b hücresiyle aynı mantık.
# Kullanım:  python -X utf8 scripts/tohum_newsvendor.py <proje klasörü>
import os, sys
import numpy as np, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

proje = sys.argv[1]
d = pd.read_csv(os.path.join(proje, "pbi", "veri_temiz.csv"))
SAY = ["Age", "bekleme_gunu", "kayit_saati"]; KAT = ["Gender", "Neighbourhood", "randevu_gunu"]
IK = ["Hipertension", "Diabetes", "Alcoholism", "Handcap", "SMS_received"]
C1, C2 = 1.0, 2.0
X, y = d[SAY + KAT + IK], d["hedef"]
gun = pd.to_datetime(d["AppointmentDay"]).dt.date

def simule(df, slot_fn):
    bos = yer = 0
    for _, g in df.groupby("gun"):
        N = len(g); A = int((g["gelmedi"] == 0).sum()); K = int(slot_fn(g, N))
        bos += max(K - A, 0); yer += max(A - K, 0)
    return bos, yer, bos * C1 + yer * C2

for seed in [42, 1, 7, 123]:
    Xe, Xt, ye, yt = train_test_split(X, y, test_size=0.20, stratify=y, random_state=seed)
    on = ColumnTransformer([("s", Pipeline([("d", SimpleImputer(strategy="median")), ("o", StandardScaler())]), SAY),
                            ("k", OneHotEncoder(handle_unknown="ignore", min_frequency=100), KAT), ("i", "passthrough", IK)])
    agac = Pipeline([("on", on), ("m", DecisionTreeClassifier(max_depth=5, random_state=seed))]).fit(Xe, ye)
    sonuc = pd.DataFrame({"gun": gun[Xt.index].values, "gelmedi": yt.values, "p": agac.predict_proba(Xt)[:, 1]}, index=Xt.index)
    r = 1 / (1 - ye.mean())
    gunluk = pd.Series(1 - ye.values, index=ye.index).groupby(gun[ye.index].values).mean()
    a = gunluk.quantile(C2 / (C1 + C2))
    taban = simule(sonuc, lambda g, N: N)
    sr = simule(sonuc, lambda g, N: round(N / r))
    nv = simule(sonuc, lambda g, N: round(N * a))
    sp = simule(sonuc, lambda g, N: N - round(g["p"].sum()))
    print(f"seed {seed}: taban {taban[2]:.0f} | eğitimden r={r:.3f}: {sr[2]:.0f} | newsvendor a={a:.4f} (≈{1/a:.3f} randevu/yer): boş {nv[0]} yer {nv[1]} → {nv[2]:.0f} | Σp ağaç {sp[2]:.0f}")

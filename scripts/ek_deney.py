# Ek deneyler (G5). Defter hücrelerini aynen çalıştırır; deftere / karar_tablosu.csv'ye dokunmaz (geçici klasörde çalışır).
import json, os, sys, tempfile, io, contextlib
import numpy as np, pandas as pd

PROJE = sys.argv[1]
CIKTI = sys.argv[2]
nb = json.load(open(os.path.join(PROJE, "BSM429_b1_noshow_defter.ipynb"), encoding="utf8"))
src = {i: "".join(c["source"]) for i, c in enumerate(nb["cells"]) if c["cell_type"] == "code"}
tmp = tempfile.mkdtemp()
os.chdir(tmp)
out = open(CIKTI, "w", encoding="utf8")
def P(*a):
    print(*a, file=out); out.flush()

def calistir(seed, hucreler):
    ns = {"display": lambda x: None}
    for h in hucreler:
        s = src[h].replace("RASTGELE = 42", f"RASTGELE = {seed}").replace('VERI_YOLU = "KaggleV2-May-2016.csv"', f'VERI_YOLU = r"{PROJE}\\KaggleV2-May-2016.csv"')
        with contextlib.redirect_stdout(io.StringIO()):
            exec(s, ns)
    return ns

TEMEL = [2, 3, 14, 15, 16, 21, 25, 30, 31, 32, 33]

# ---- 1) Üç farklı bölme (random_state) -> karar tablosu ilk satırı ve yol başına en iyi
P("=== SEED TEKRARI (bölme + model tohumu birlikte) ===")
for seed in [42, 1, 7, 123]:
    ns = calistir(seed, TEMEL)
    kt = ns["karar_tablosu"]
    taban = kt[kt.politika.str.startswith("taban")].iloc[0]
    P(f"seed {seed}: test={len(ns['X_test'])}, taban maliyet={taban['toplam maliyet']:.0f}")
    P("  ilk satır:", kt.iloc[0]["politika"], kt.iloc[0]["toplam maliyet"])
    for yol in ["yol 1", "yol 2", "yol 3"]:
        k = kt[kt.politika.str.startswith(yol)].iloc[0]
        P(f"  en iyi {yol}: {k['politika']} -> boş {k['boşa giden randevu']}, yer {k['yer bulamayan hasta']}, maliyet {k['toplam maliyet']:.0f}")
    if seed == 42:
        ns42 = ns

ns = ns42
sonuc, X_test, y_test, X_egitim, y_egitim, veri = ns["sonuc"], ns["X_test"], ns["y_test"], ns["X_egitim"], ns["y_egitim"], ns["veri"]

# ---- 2) Maliyet duyarlılığı (mevcut karar tablosu sayılarından)
P("\n=== MALİYET DUYARLILIĞI (seed 42) ===")
kt = ns["karar_tablosu"]
for c2 in [1, 2, 3, 5]:
    t = kt.copy(); t["m"] = t["boşa giden randevu"] * 1 + t["yer bulamayan hasta"] * c2
    t = t.sort_values("m")
    taban = t[t.politika.str.startswith("taban")]["m"].iloc[0]
    P(f"c2={c2}*c1: ilk 3:", [(r.politika, round(r.m)) for r in t.head(3).itertuples()], "| taban:", round(taban))

# ---- 3) Sabit oran ince tarama ve eğitimden türetilen oran
P("\n=== YOL 1 İNCE TARAMA (c1=c2) ===")
gunler = sonuc.groupby("gun")
def sim(slot_fn):
    bos = yer = 0
    for gun, g in gunler:
        N = len(g); A = int((g["gelmedi"] == 0).sum()); K = int(slot_fn(g, N))
        bos += max(K - A, 0); yer += max(A - K, 0)
    return bos, yer
for r in [1.10, 1.15, 1.20, 1.25, 1.30, 1.35]:
    b, y = sim(lambda g, N, r=r: round(N / r)); P(f"r={r}: boş {b}, yer {y}, toplam {b+y}")
r_egitim = 1 / (1 - y_egitim.mean()); b, y = sim(lambda g, N: round(N / r_egitim))
P(f"EĞİTİM gelmeme oranından türetilen r = 1/(1-{y_egitim.mean():.4f}) = {r_egitim:.3f}: boş {b}, yer {y}, toplam {b+y}  (test verisine bakılmadan)")
P("gün başına test randevusu: min/medyan/max =", gunler.size().min(), gunler.size().median(), gunler.size().max())
P("günlük gelmeme oranı: min/ort/max =", round(gunler["gelmedi"].mean().min(), 3), round(gunler["gelmedi"].mean().mean(), 3), round(gunler["gelmedi"].mean().max(), 3))

# ---- 4) İnce eşik taraması + beklenen-gelmeyen (Σp) politikası
P("\n=== İNCE EŞİK (yol 2) + Σp POLİTİKASI ===")
for p_kol in ["p_lojistik", "p_agac", "p_lojistik_agirlikli"]:
    for e in [0.15, 0.20, 0.22, 0.25, 0.28, 0.30, 0.32, 0.35, 0.40]:
        b, y = sim(lambda g, N, p=p_kol, e=e: N - int((g[p] >= e).sum())); P(f"{p_kol} eşik {e:.2f}: boş {b}, yer {y}, toplam {b+y}")
for p_kol in ["p_lojistik", "p_agac"]:
    b, y = sim(lambda g, N, p=p_kol: N - round(g[p].sum())); P(f"Σp politikası ({p_kol}): K = N - Σp  -> boş {b}, yer {y}, toplam {b+y}")

# ---- 5) Ağaç derinliği 3/5/8
P("\n=== AĞAÇ DERİNLİĞİ ===")
from sklearn.tree import DecisionTreeClassifier
from sklearn.pipeline import Pipeline
from sklearn.model_selection import cross_validate
from sklearn.metrics import f1_score, average_precision_score, roc_auc_score
on = ns["on_isleme"]
for d in [3, 5, 8]:
    m = Pipeline([("on", on), ("model", DecisionTreeClassifier(max_depth=d, random_state=42))]).fit(X_egitim, y_egitim)
    p = m.predict_proba(X_test)[:, 1]
    f05 = f1_score(y_test, p >= 0.5, zero_division=0)
    en_iyi = max((f1_score(y_test, p >= e, zero_division=0), e) for e in np.arange(0.1, 0.7, 0.02))
    yaprak = m.named_steps["model"].get_n_leaves()
    cv = cross_validate(Pipeline([("on", on), ("model", DecisionTreeClassifier(max_depth=d, random_state=42))]), X_egitim, y_egitim,
                        cv=ns["cv"] if "cv" in ns else 5, scoring=["average_precision", "roc_auc"])
    sonuc[f"p_d{d}"] = p
    bos, yer = sim(lambda g, N, c=f"p_d{d}": N - int((g[c] >= 0.30).sum()))
    P(f"derinlik {d}: yaprak {yaprak}, test F1@0.5 {f05:.3f}, test en iyi F1 {en_iyi[0]:.3f} (eşik {en_iyi[1]:.2f}), test PR-AUC {average_precision_score(y_test,p):.4f}, ROC-AUC {roc_auc_score(y_test,p):.4f}, CV PR-AUC {cv['test_average_precision'].mean():.4f}±{cv['test_average_precision'].std():.4f}, karar tablosu (eşik 0.30) maliyet {bos+yer}")

# ---- 6) Mahalle sıklık dağılımı
P("\n=== MAHALLE SIKLIĞI (eğitim) ===")
mc = X_egitim["Neighbourhood"].value_counts()
P("mahalle sayısı", len(mc), "min", mc.min(), "Q1", mc.quantile(.25), "medyan", mc.median(), "Q3", mc.quantile(.75), "max", mc.max())
for e in [50, 100, 300, 500]:
    P(f"  <{e} randevulu mahalle: {(mc < e).sum()}; bunların toplam randevu payı: {mc[mc < e].sum()/mc.sum():.4f}")
P("  en küçük 5:", mc.tail(5).to_dict())
# MAHALLE_MIN_SIKLIK etkisi: lojistik PR-AUC
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
for mmin in [None, 100, 300]:
    onx = ColumnTransformer([("sayisal", Pipeline([("doldur", SimpleImputer(strategy="median")), ("olcek", StandardScaler())]), ns["SAYISAL"]),
                             ("kategorik", OneHotEncoder(handle_unknown="ignore", min_frequency=mmin), ns["KATEGORIK"]),
                             ("ikili", "passthrough", ns["IKILI"])])
    m = Pipeline([("on", onx), ("model", LogisticRegression(max_iter=2000))]).fit(X_egitim, y_egitim)
    p = m.predict_proba(X_test)[:, 1]
    P(f"MAHALLE_MIN_SIKLIK={mmin}: lojistik test PR-AUC {average_precision_score(y_test,p):.4f}, ROC-AUC {roc_auc_score(y_test,p):.4f}, sütun sayısı {len(m.named_steps['on'].get_feature_names_out())}")

# ---- 7) Aykırı / yaş ayrıntıları
P("\n=== YAŞ / BEKLEME AYRINTI (ham) ===")
ham = ns["ham"];
P("Age>=110:", int((ham.Age >= 110).sum()), "| Age 100-109:", int(((ham.Age > 100) & (ham.Age < 110)).sum()), "| Age==0:", int((ham.Age == 0).sum()))
d0 = veri
P("bekleme>=0 sonrası bekleme_gunu==0 oranı:", round((d0.bekleme_gunu == 0).mean(), 3), "| bekleme>30:", int((d0.bekleme_gunu > 30).sum()))
P("silinen 5 negatif-bekleme satırının hedefleri:")
neg = ns["eda"] if "eda" in ns else None
tmp_ns = calistir(42, [2, 3, 7])
eda = tmp_ns["eda"]
P(eda[eda.bekleme_gunu < 0][["Age", "bekleme_gunu", "No-show"]].to_string())

# ---- 8) Anomali ayrıntıları
P("\n=== ANOMALİ ===")
an = calistir(42, [2, 3, 14, 15, 16, 18, 40])
a = an["anom"]; eg = an["egitim"]
P("işaretlenen:", int(a.aykiri.sum()), "/", len(a))
fl = a[a.aykiri]
P("aykırı grupta: Age ort", round(fl.Age.mean(), 1), "(tümü", round(a.Age.mean(), 1), ") | bekleme ort", round(fl.bekleme_gunu.mean(), 1), "(tümü", round(a.bekleme_gunu.mean(), 1), ") | hasta_randevu ort", round(fl.hasta_randevu_sayisi.mean(), 1), "(tümü", round(a.hasta_randevu_sayisi.mean(), 1), ")")
P("aykırıların alt grupları: hasta_randevu>=20:", int((fl.hasta_randevu_sayisi >= 20).sum()), "| bekleme>=60:", int((fl.bekleme_gunu >= 60).sum()), "| Age>=85:", int((fl.Age >= 85).sum()))
P("gelmeme oranı: aykırı", round(eg.loc[fl.index, "hedef"].mean(), 4), "| diğer", round(eg.loc[a.index[~a.aykiri], "hedef"].mean(), 4))
for ad, mask in [("hasta_randevu>=20", fl.hasta_randevu_sayisi >= 20), ("bekleme>=60", fl.bekleme_gunu >= 60)]:
    P(f"  {ad} aykırıları: n={int(mask.sum())}, gelmeme oranı {eg.loc[fl.index[mask], 'hedef'].mean():.4f}")
P("en çok randevusu olan hasta (adet):", int(a.hasta_randevu_sayisi.max()))

# ---- 9) Etik: seçilen eşikte grup oranları + Scholarship çıkarılırsa
P("\n=== ETİK ===")
from sklearn.metrics import confusion_matrix
def grup_tab(p, esik, kolon):
    g = veri.loc[X_test.index, [kolon]].copy(); g["gelmedi"] = y_test.values; g["tahmin"] = (p >= esik).astype(int)
    r = []
    for v, gg in g.groupby(kolon):
        tn, fp, fn, tp = confusion_matrix(gg["gelmedi"], gg["tahmin"], labels=[0, 1]).ravel()
        r.append(dict(grup=v, n=len(gg), gercek_gelmeme=round(gg.gelmedi.mean(), 3), gelmeyecek_denme=round(gg.tahmin.mean(), 3), duyarlilik=round(tp / (tp + fn), 3), FPR=round(fp / (fp + tn), 3)))
    return pd.DataFrame(r)
for e in [0.30]:
    P(f"lojistik, eşik {e}, Scholarship:\n", grup_tab(sonuc["p_lojistik"], e, "Scholarship").to_string())
    P(f"lojistik, eşik {e}, Gender:\n", grup_tab(sonuc["p_lojistik"], e, "Gender").to_string())
    P(f"ağaç, eşik {e}, Scholarship:\n", grup_tab(sonuc["p_agac"], e, "Scholarship").to_string())
IKILI_S = [c for c in ns["IKILI"] if c != "Scholarship"]
onS = ColumnTransformer([("sayisal", Pipeline([("doldur", SimpleImputer(strategy="median")), ("olcek", StandardScaler())]), ns["SAYISAL"]),
                         ("kategorik", OneHotEncoder(handle_unknown="ignore"), ns["KATEGORIK"]), ("ikili", "passthrough", IKILI_S)])
mS = Pipeline([("on", onS), ("model", LogisticRegression(max_iter=2000))]).fit(X_egitim.drop(columns="Scholarship"), y_egitim)
pS = mS.predict_proba(X_test.drop(columns="Scholarship"))[:, 1]
P("Scholarship ÇIKARILMIŞ lojistik, eşik 0.30:\n", grup_tab(pS, 0.30, "Scholarship").to_string())
P("PR-AUC: Scholarship'li", round(average_precision_score(y_test, sonuc["p_lojistik"]), 4), "| çıkarılmış", round(average_precision_score(y_test, pS), 4))
mm = X_test.assign(p=sonuc["p_lojistik"].values, pS=pS)
P("Scholarship=1 ortalama olasılık: dahil", round(mm[mm.Scholarship == 1].p.mean(), 4), "çıkarılmış", round(mm[mm.Scholarship == 1].pS.mean(), 4), "| Scholarship=0 dahil", round(mm[mm.Scholarship == 0].p.mean(), 4), "çıkarılmış", round(mm[mm.Scholarship == 0].pS.mean(), 4))
P("Scholarship=1 / mahalle bağı: Scholarship oranı mahalle bazında min-max:", round(veri.groupby("Neighbourhood").Scholarship.mean().min(), 3), round(veri.groupby("Neighbourhood").Scholarship.mean().max(), 3))

# ---- 10) Hasta bazlı ve zaman bazlı bölme
P("\n=== ALTERNATİF BÖLMELER (lojistik / ağaç derinlik 5) ===")
from sklearn.model_selection import GroupShuffleSplit
def degerle(Xa, ya, Xb, yb, ad):
    for mad, mdl in [("lojistik", LogisticRegression(max_iter=2000)), ("ağaç(5)", DecisionTreeClassifier(max_depth=5, random_state=42))]:
        m = Pipeline([("on", on), ("model", mdl)]).fit(Xa, ya); p = m.predict_proba(Xb)[:, 1]
        P(f"{ad} · {mad}: test={len(Xb)}, gelmeme {yb.mean():.4f}, PR-AUC {average_precision_score(yb,p):.4f}, ROC-AUC {roc_auc_score(yb,p):.4f}")
X = veri[ns["OZNITELIK"]]; y = veri["hedef"]
degerle(X_egitim, y_egitim, X_test, y_test, "katmanlı rastgele (defter)")
gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
ia, ib = next(gss.split(X, y, groups=veri["PatientId"]))
degerle(X.iloc[ia], y.iloc[ia], X.iloc[ib], y.iloc[ib], "hasta bazlı (GroupShuffleSplit)")
P("  hasta bazlı: eğitim∩test hasta kesişimi:", len(set(veri["PatientId"].iloc[ia]) & set(veri["PatientId"].iloc[ib])))
P("  katmanlı rastgele: eğitim∩test hasta kesişimi:", len(set(veri.loc[X_egitim.index, "PatientId"]) & set(veri.loc[X_test.index, "PatientId"])))
gun = veri["AppointmentDay"]; esik_gun = gun.quantile(0.8)
ma = gun <= esik_gun
degerle(X[ma], y[ma], X[~ma], y[~ma], f"zamana göre (son %20 randevu günü, > {esik_gun.date()})")

# ---- 11) Kümeleme: siluet ve hedefe göre ayrışma
P("\n=== KÜMELEME ===")
k = calistir(42, [2, 3, 14, 15, 16, 18, 36, 37])
pr = k["profil"]
P("mahalle sayısı (>=50 randevu):", len(pr), "| eğitimde toplam mahalle:", k["egitim"]["Neighbourhood"].nunique())
P("randevusu <50 olan mahalleler:", sorted(set(k["egitim"]["Neighbourhood"].unique()) - set(pr.index)))
P("gelmeme_orani 76 mahallede: min", round(pr.gelmeme_orani.min(), 3), "max", round(pr.gelmeme_orani.max(), 3), "std", round(pr.gelmeme_orani.std(), 3))
P(pr.groupby("kume").apply(lambda g: g.sort_values("randevu", ascending=False).head(4).index.tolist()).to_string())
P("  mahalle gelmeme oranı sd (binom beklenen ~ sqrt(.2*.8/ort_n)):", round(float(np.sqrt(0.2 * 0.8 / pr.randevu.mean())), 3))
out.close()

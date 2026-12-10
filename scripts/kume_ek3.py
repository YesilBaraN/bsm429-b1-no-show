# Kümeleme duyarlılığı: hedef kaynaklı gelmeme_orani profil girdisinden çıkarılırsa siluet / küme yapısı ne olur?
# Defterdeki hücre 7 ile aynı veri akışı: pbi/veri_temiz.csv, bolme == "egitim", MIN_RANDEVU = 100.
import pandas as pd, numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, adjusted_rand_score
v = pd.read_csv("pbi/veri_temiz.csv"); e = v[v["bolme"] == "egitim"]
p = (e.groupby("Neighbourhood").agg(gelmeme_orani=("hedef", "mean"), yas_ort=("Age", "mean"), sms_orani=("SMS_received", "mean"),
     sosyal_yardim_orani=("Scholarship", "mean"), bekleme_ort=("bekleme_gunu", "mean"), randevu=("hedef", "size")))
p = p[p["randevu"] >= 100]; print("mahalle:", len(p))
def kos(kolonlar, ad):
    X = StandardScaler().fit_transform(p[kolonlar]); sil = {}
    for k in range(2, 9): sil[k] = round(silhouette_score(X, KMeans(n_clusters=k, n_init=10, random_state=42).fit(X).labels_), 3)
    lab = KMeans(n_clusters=2, n_init=10, random_state=42).fit(X).labels_
    print(ad, sil); return lab
a = kos(["gelmeme_orani", "yas_ort", "sms_orani", "sosyal_yardim_orani", "bekleme_ort"], "5 özellik (defter):  ")
b = kos(["yas_ort", "sms_orani", "sosyal_yardim_orani", "bekleme_ort"], "4 özellik (hedefsiz): ")
print("k=2 etiket uyumu (ARI):", round(adjusted_rand_score(a, b), 3), "| küme boyutları 5ö:", np.bincount(a), "4ö:", np.bincount(b))
p["k4"] = b; print(p.groupby("k4")[["gelmeme_orani", "yas_ort", "sosyal_yardim_orani", "bekleme_ort"]].mean().round(3))

# G7: Power BI CSV'leri. Defter hücrelerini aynen çalıştırır (seed 42), çıktıları pbi/ altına yazar.
import json, os, sys, io, contextlib, shutil
import pandas as pd

PROJE = sys.argv[1]
nb = json.load(open(os.path.join(PROJE, "BSM429_b1_noshow_defter.ipynb"), encoding="utf8"))
src = {i: "".join(c["source"]) for i, c in enumerate(nb["cells"]) if c["cell_type"] == "code"}
os.chdir(PROJE)
ns = {"display": lambda x: None}
for h in [2, 3, 14, 15, 16, 18, 36, 37]:
    with contextlib.redirect_stdout(io.StringIO()):
        exec(src[h], ns)

os.makedirs("pbi", exist_ok=True)
veri = ns["veri"].copy()
veri["ScheduledDay"] = veri["ScheduledDay"].dt.strftime("%Y-%m-%dT%H:%M:%SZ")
veri["AppointmentDay"] = veri["AppointmentDay"].dt.strftime("%Y-%m-%d")
veri["PatientId"] = veri["PatientId"].astype("int64")
veri["bolme"] = "egitim"
veri.loc[ns["X_test"].index, "bolme"] = "test"
veri = veri.rename(columns={"No-show": "No_show"})
veri.to_csv("pbi/veri_temiz.csv", index=False, encoding="utf-8-sig")

pr = ns["profil"].reset_index().rename(columns={"Neighbourhood": "mahalle"})
pr.to_csv("pbi/mahalle_kumeleri.csv", index=False, encoding="utf-8-sig")

shutil.copyfile("karar_tablosu.csv", "pbi/karar_tablosu.csv")
print("veri_temiz", veri.shape, "| bolme:", veri.bolme.value_counts().to_dict())
print("mahalle_kumeleri", pr.shape, "| kume:", pr.kume.value_counts().sort_index().to_dict())
print("karar_tablosu", pd.read_csv("pbi/karar_tablosu.csv").shape)
print("sütunlar veri_temiz:", list(veri.columns))
print("sütunlar mahalle:", list(pr.columns))

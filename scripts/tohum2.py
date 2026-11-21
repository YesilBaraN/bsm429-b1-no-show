import json, os, sys, io, contextlib
PROJE = sys.argv[1]
nb = json.load(open(os.path.join(PROJE, "BSM429_b1_noshow_defter.ipynb"), encoding="utf8"))
src = {i: "".join(c["source"]) for i, c in enumerate(nb["cells"]) if c["cell_type"] == "code"}
os.chdir(os.environ["TEMP"])
o = open(sys.argv[2], "w", encoding="utf8"); P = lambda *a: print(*a, file=o); o.flush()
for seed in [42, 1, 7, 123]:
    ns = {"display": lambda x: None}
    for h in [2, 3, 14, 15, 16, 21, 25, 30, 31, 32, 33]:
        s = src[h].replace("RASTGELE = 42", f"RASTGELE = {seed}").replace('VERI_YOLU = "KaggleV2-May-2016.csv"', 'VERI_YOLU = r"%s\\KaggleV2-May-2016.csv"' % PROJE)
        with contextlib.redirect_stdout(io.StringIO()):
            exec(s, ns)
    kt = ns["karar_tablosu"]; taban = kt[kt.politika.str.startswith("taban")].iloc[0]["toplam maliyet"]
    P(f"seed {seed}: taban {taban:.0f} | ilk satır: {kt.iloc[0]['politika']} {kt.iloc[0]['toplam maliyet']:.0f}")
    for key, ad in [("yol 1 · sabit", "yol1 sabit oran (10→12/13...)"), ("yol 1 · eğitimden", "yol1 eğitimden r"), ("yol 2 · beklenen", "yol2 Σp"), ("yol 2 · lojistik · eşik", "yol2 lojistik eşik"), ("yol 2 · ağaç · eşik", "yol2 ağaç eşik"), ("yol 3", "yol3")]:
        k = kt[kt.politika.str.startswith(key)]
        k = k.iloc[0]; P(f"   en iyi {ad}: {k['politika']} -> {k['toplam maliyet']:.0f}")
o.close()

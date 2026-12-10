import nbformat, sys
sys.stdout.reconfigure(encoding="utf-8")
# Colab defterinde 7b hücresinin yeni print satırının çıktısı: yerel koşudan (aynı kod, aynı sayılar) alınır.
yerel = nbformat.read("BSM429_b1_noshow_defter.ipynb", 4)
satir = None
for c in yerel.cells:
    if c.cell_type == "code" and c.source.lstrip().startswith("# 7b Ek 1"):
        for o in c.outputs:
            if o.get("output_type") == "stream" and "karar_tablosu.csv güncellendi" in "".join(o["text"]):
                satir = [l for l in "".join(o["text"]).splitlines() if "karar_tablosu.csv güncellendi" in l][0]
assert satir, "yerel çıktıda satır yok"
f = "BSM429_b1_noshow_defter_COLAB.ipynb"
nb = nbformat.read(f, 4)
c = [c for c in nb.cells if c.cell_type == "code" and c.source.lstrip().startswith("# 7b Ek 1")][0]
st = [o for o in c.outputs if o.get("output_type") == "stream" and o.get("name") == "stdout"][0]
assert "güncellendi" not in st["text"]
st["text"] = st["text"].rstrip("\n") + "\n" + satir + "\n"
nbformat.validate(nb); nbformat.write(nb, f)
print("eklendi:", satir)

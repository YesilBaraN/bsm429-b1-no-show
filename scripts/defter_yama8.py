import nbformat, sys
sys.stdout.reconfigure(encoding="utf-8")
EKLE = '''# Seçilen politika da karar tablosuna eklenir ve CSV yeniden yazılır → karar_tablosu.csv seçimi kendisi savunur.
# (SEÇİLEN satırı önce atılır: hücre tekrar çalışınca çiftlenmez.)
karar_tablosu = (pd.concat([karar_tablosu[~karar_tablosu["politika"].str.startswith("SEÇİLEN")], pd.DataFrame([secilen_satir])],
                           ignore_index=True).sort_values("toplam maliyet").reset_index(drop=True))
karar_tablosu.to_csv("karar_tablosu.csv", index=False)
print(f"karar_tablosu.csv güncellendi: {len(karar_tablosu)} satır · ilk satır → {karar_tablosu.iloc[0]['politika']} ({karar_tablosu.iloc[0]['toplam maliyet']:.0f})")
'''
for f in ["BSM429_b1_noshow_defter.ipynb", "BSM429_b1_noshow_defter_COLAB.ipynb"]:
    nb = nbformat.read(f, 4)
    hedef = [i for i, c in enumerate(nb.cells) if c.cell_type == "code" and c.source.lstrip().startswith("# 7b Ek 1")]
    assert len(hedef) == 1, (f, hedef)
    c = nb.cells[hedef[0]]
    assert "karar_tablosu.to_csv" not in c.source, "zaten yamalı"
    assert c.source.rstrip().endswith("newsvendor_tablosu")
    govde = c.source.rstrip()[: -len("newsvendor_tablosu")]
    c.source = govde + EKLE + "newsvendor_tablosu"
    nbformat.validate(nb); nbformat.write(nb, f)
    print(f, "hücre", hedef[0], "yamalandı")

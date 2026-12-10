import nbformat, sys
sys.stdout.reconfigure(encoding="utf-8")
f = "BSM429_b1_noshow_defter_COLAB.ipynb"
nb = nbformat.read(f, 4)
c = nb.cells[2]
old = 'import warnings; warnings.filterwarnings("ignore")\n'
assert old in c.source and "pre_run_cell" not in c.source
new = '''import os, warnings
os.environ["PYTHONWARNINGS"] = "ignore"   # çok işlemli (n_jobs) çalışan süreçler de bu ayarı devralır
warnings.filterwarnings("ignore")
# Colab'da bir kütüphane uyarı süzgecini sıfırlayabiliyor (scipy/sklearn "L-BFGS-B disp/iprint" gibi kullanımdan
# kaldırma uyarıları bu yüzden görünüyordu). Süzgeci her hücrenin başında yeniden kuruyoruz; sonuçları etkilemez.
def _uyari_sustur(*_):
    warnings.simplefilter("ignore")
try:
    get_ipython().events.register("pre_run_cell", _uyari_sustur)
except Exception:
    pass
'''
c.source = c.source.replace(old, new, 1)
nbformat.validate(nb); nbformat.write(nb, f)
print(nbformat.read(f,4).cells[2].source)

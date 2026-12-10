import nbformat, sys
sys.stdout.reconfigure(encoding="utf-8")
f = "BSM429_b1_noshow_defter_COLAB.ipynb"
nb = nbformat.read(f, 4)
c = nb.cells[2]
old = 'import warnings; warnings.filterwarnings("ignore")\n'
assert old in c.source and "_js.utcnow" not in c.source
new = old + '''# Colab'ın eski jupyter_client sürümü her mesajda datetime.utcnow() çağırıp DeprecationWarning basıyor.
# Projenin kodundan gelmiyor, sonuçları etkilemiyor; filterwarnings de bunu susturmuyor. Kaynağı değiştiriyoruz:
# aynı değeri (UTC, saat dilimli) uyarısız üreten işlev. Yeni sürümde zaten böyle olduğu için zararsız.
try:
    import jupyter_client.session as _js
    from datetime import datetime as _dt, timezone as _tz
    _js.utcnow = lambda: _dt.now(_tz.utc)
except Exception:
    pass
'''
c.source = c.source.replace(old, new, 1)
# bu hücrenin eski çıktısındaki 5 uyarı satırı (kütüphane gürültüsü) temizlenir
c.outputs = [o for o in c.outputs if not (o.get("output_type")=="stream" and o.get("name")=="stderr" and "DeprecationWarning" in "".join(o.get("text","")))]
nbformat.validate(nb)
nbformat.write(nb, f)
nb2 = nbformat.read(f, 4)
print(nb2.cells[2].source); print("outputs:", len(nb2.cells[2].outputs), "cells:", len(nb2.cells))

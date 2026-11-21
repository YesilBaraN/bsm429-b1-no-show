# scripts/

Raporu, sunumu, grafikleri ve ek deneyleri üreten betikler (Python, `.venv` içinde çalıştırılır).
Betikler proje klasörünün tam yolunu ilk argüman olarak alır; yol makineye göre değiştirilmelidir.

| Betik | Ne yapar |
|---|---|
| `ek_deney.py` | Ağaç derinliği, tohum tekrarı, alternatif bölmeler, anomali ve etik ek deneyleri (defter hücrelerini aynen çalıştırır) |
| `tohum2.py` | Karar-sonrası ayarlarla 4 tohumda karar tablosu |
| `kume_ek.py`, `kume_ek2.py`, `sayilar3.py` | Kümeleme, ağaç kuralı ve bekleme grubu yardımcı hesapları |
| `grafik_uret.py` | Rapor şekilleri (`rapor/sekiller/`) |
| `rapor_uret.py` | PDF rapor (`reportlab`) |
| `sunum_uret.py` | Sunum (`python-pptx`) |
| `pbi_uret.py` | `pbi/` CSV'leri |
| `uygula.py`, `metin_isle.py` | Karar ve metinleri deftere işleyen tek seferlik düzenleme betikleri (kayıt) |

Dikkat: `-I` ile çalıştırırken `PYTHONUTF8` yok sayılır; `-X utf8` kullanın.

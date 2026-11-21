# BSM 429 Veri Madenciliği — Dönem Projesi (b1 · Aşırı rezervasyon)

Hastane randevu no-show tahmini ve aşırı rezervasyon kararı. Sakarya Üniversitesi, BSM 429.

## İçerik
| Yol | Ne |
|---|---|
| `BSM429_b1_noshow_defter.ipynb` | Proje defteri (yerel çalıştırma, çıktılar dahil) |
| `BSM429_b1_noshow_defter_COLAB.ipynb` | Colab sürümü (veriyi bağlantıdan indirir) |
| `BSM429_b1_noshow_defter_COLAB_CALISMIS.ipynb` | Colab'da çalıştırılmış ilk kopya (kayıt) |
| `BSM429_b1_pano.pbix` | Power BI panosu (3 sayfa) |
| `rapor/` | PDF rapor, sunum (.pptx), rapor şekilleri |
| `pbi/` | Power BI için CSV'ler + `PANO_REHBERI.md` |
| `SONUCLAR.md`, `TASLAK_METINLER.md`, `VERI_MADENCILIGI_PLAN.md` | Sonuçlar, metin taslakları, plan |
| `KaggleV2-May-2016.csv` | Veri (Kaggle, Medical Appointment No Shows) |
| `karar_tablosu.csv` | b1 karar tablosu (c1=1, c2=2) |
| `_yedek/` | Değişiklik öncesi yedekler |
| `CLAUDE.md`, `BUYUK-VERI-PLAN.md`, `*.pdf` | Devir notu, diğer dersin planı, ders yönergeleri |

## Çalıştırma
```bash
python -m venv .venv
.venv\Scripts\activate        # Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace BSM429_b1_noshow_defter.ipynb
```
`RASTGELE = 42`. Sonuçların özeti: `SONUCLAR.md` ("GÜNCEL KOŞU" bölümü).

Colab: defter `KaggleV2-May-2016.csv`'yi paylaşılan bağlantıdan indirir (`gdown`).

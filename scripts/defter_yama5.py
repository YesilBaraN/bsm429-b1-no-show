# Defter yaması 5: dış inceleme bulguları (iş bölümü tablosu, hedef kaynaklı küme girdisi, "şans değil", müdahale iddiası, test seçimi, adalet kapsamı).
import sys, nbformat
yol = sys.argv[1]; nb = nbformat.read(yol, as_version=4); H = nb.cells
def bul(ipucu, tur=None):
    s = [i for i, c in enumerate(H) if ipucu in "".join(c.source) and (tur is None or c.cell_type == tur)]
    assert len(s) == 1, (ipucu, s); return s[0]
def degistir(ipucu, eski, yeni, tur=None):
    i = bul(ipucu, tur); k = "".join(H[i].source); assert k.count(eski) == 1, (ipucu, eski[:60], k.count(eski)); H[i].source = k.replace(eski, yeni)

# 1 iş bölümü tablosu
degistir("### Grup içi iş bölümü",
 "| Üye | Yürüttüğü adımlar |\n|---|---|\n| Aghakhan Aghayev | (gerçek katkıya göre yazılacak) |\n| Baran Yeşilyurt | Veri, ön işleme, modeller, değerlendirme, karar tablosu, kümeleme, anomali, etik, rapor |\n| Hakan Efe Tüysüz | (gerçek katkıya göre yazılacak) |",
 "| Üye | Adımlar | İçerik |\n|---|---|---|\n| Aghakhan Aghayev (G231210556) | 1–3 | İş problemi ve başarı ölçütü · veri anlayışı · ön işleme |\n| Baran Yeşilyurt (G231210078) | 4–6 (+ 6b) | Birliktelik kuralları · sınıflandırma · değerlendirme · b1 karar tablosu |\n| Hakan Efe Tüysüz (B231210098) | 7–9 | Kümeleme · anomali tespiti · etik ve mahremiyet |\n\n10. adım (sonuç, \"neye güvenmiyorum\") ortak yazıldı. Sunumda her üye kendi bölümünü anlatır.", "markdown")
# 2 şans değil
degistir("### 📝 Modellerin karşılaştırması", "çok üstünde, yani şans değil.", "çok üstünde; bu bölmede ve bu çapraz doğrulama kurulumunda gözlenen fark gürültüden büyük (resmî bir anlamlılık testi yapmadık, gösterge olarak okuyun).", "markdown")
# 3 adalet kapsamı
degistir("## 10 · Sonuç, sınırlar ve", "5. **Sosyal yardım sütunu modelden çıkarılınca adalet farkı kapandı;** kayıp yalnızca 0,001 PR-AUC.",
 "5. **Sosyal yardım sütunu modelden çıkarılınca adalet farkı kapandı** (bu test bölmesinde ve tek eşikte, 0,30; başka dönem veya alt grup için güvence değil); kayıp yalnızca 0,001 PR-AUC.", "markdown")
# 4 kümeleme güven maddesi + test seçimi maddesi
degistir("## 10 · Sonuç, sınırlar ve", "- **Mahalle kümeleri 74 noktada,** siluet 0,289 (< 0,30): kümeler bulgu değil, betimleme.",
 "- **Mahalle kümeleri 74 noktada,** siluet 0,289 (< 0,30): kümeler bulgu değil, betimleme. Profilin bir sütunu (gelmeme oranı) hedeften türer; çıkarılınca siluet 0,345, kümeler aynı (ARI 0,946; `scripts/kume_ek3.py`). Küme başına \"müdahale\" önerileri doğrulanmamış hipotezdir.", "markdown")
degistir("## 10 · Sonuç, sınırlar ve", "- **Test üzerinde seçim:** eşik ızgarası",
 "- **Test üzerinde seçim** (472 bu testte gözlenen değerdir; ayrı bir doğrulama kümesi yok): eşik ızgarası", "markdown")
# 5 kümeleme açıklaması
degistir("## 7 · Kümeleme (H10–H11)", "bu tablo **modele öznitelik olarak girmez** (hedef kodlama = sızıntı), yalnız betimleyici kümeleme içindir.",
 "bu tablo **modele öznitelik olarak girmez** (hedef kodlama = sızıntı), yalnız betimleyici kümeleme içindir.\n**Önemli:** bu yüzden kümeleme \"hedefsiz\" değildir: öğrenme sırasında etiket verilmez ama profil sütunlarından biri (gelmeme oranı) eğitim kümesinde hedeften türer; test kullanılmaz. Duyarlılık (`scripts/kume_ek3.py`): bu sütun çıkarılınca (4 özellik) k = 2 siluet 0,345, kümeler 42 / 32 mahalle ve defterdeki kümelerle uyum ARI 0,946; yani kümeleri hedef oranı belirlemiyor.", "markdown")
degistir("# Mahalle profili → ölçekle → k-means", "# denetimsiz: hedef yok, test yok", "# denetimsiz: etiket verilmez (gelmeme_orani hedeften türer, duyarlılık: scripts/kume_ek3.py); test yok")
degistir("### 📝 Küme profil tablosu", "| Önerilen müdahale |", "| Önerilen müdahale (doğrulanmamış hipotez) |", "markdown")
degistir("### 📝 Küme profil tablosu", "Dürüst not: iki küme arasındaki gelmeme farkı yalnızca 1 puan;", "Dürüst not: müdahale önerileri veriyle doğrulanmış etki değil, hipotezdir (SMS'in etkisi ölçülemiyor, siluet düşük). İki küme arasındaki gelmeme farkı yalnızca 1 puan;", "markdown")
nbformat.write(nb, yol); print("yama5 tamam:", yol)

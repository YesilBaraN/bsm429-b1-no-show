import nbformat, sys
p = sys.argv[1]
nb = nbformat.read(p, as_version=4)
def src(i): return nb.cells[i].source
def rep(i, old, new):
    s = nb.cells[i].source
    assert s.count(old) == 1, (i, old)
    nb.cells[i].source = s.replace(old, new)

# Hücre 30: c2 = 2*c1
rep(30, "MALIYET_YER_BULAMAYAN = 1.0   # TODO: karar + gerekçe — yer bulamayan bir hastanın bedeli (çoğu zaman c₂ > c₁ savunulur)",
        "MALIYET_YER_BULAMAYAN = 2.0   # TODO: karar + gerekçe — yer bulamayan bir hastanın bedeli. SEÇİLDİ: c₂ = 2·c₁ (sağlık hizmeti alamama mağduriyeti boş slottan pahalı; duyarlılık SONUCLAR.md'de)")

# Hücre 14: Scholarship modelden çıkar
rep(14, 'IKILI     = ["Scholarship", "Hipertension", "Diabetes", "Alcoholism", "Handcap", "SMS_received"]',
        'IKILI     = ["Hipertension", "Diabetes", "Alcoholism", "Handcap", "SMS_received"]   # Scholarship ÇIKARILDI (etik karar: sosyal yardım durumu modele girmez; yalnız betimleyici analiz ve adalet tablosunda kullanılır)')

# Hücre 19: Apriori betimleyici, Scholarship kalsın
rep(19, "sepet = egitim[IKILI].astype(bool).copy()", 'sepet = egitim[IKILI + ["Scholarship"]].astype(bool).copy()   # Apriori betimleyici: Scholarship burada kalır (modelde yok)')

# Hücre 16: mahalle min sıklık
rep(16, "MAHALLE_MIN_SIKLIK = None   # TODO: karar", "MAHALLE_MIN_SIKLIK = 100    # TODO: karar (SEÇİLDİ: 100; 100'den az görülen 7 mahalle tek 'seyrek' sütununda; PR-AUC değişmiyor)")

# Hücre 31: eşik ızgaraları
rep(31, "ESIKLER = [0.20, 0.30, 0.40, 0.50, 0.60, 0.70]",
        "# Yol 2 (olasılıklar 0.50 üstüne neredeyse hiç çıkmıyor; optimum 0.20-0.40 arası dar) → ince ızgara. Yol 3 (balanced olasılıklar yukarı kayar) → 0.50-0.80.\n"
        "ESIKLER_YOL2 = [round(0.20 + 0.02 * i, 2) for i in range(11)] + [0.50, 0.60, 0.70]\n"
        "ESIKLER_YOL3 = [0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80]\n"
        "ESIKLER = ESIKLER_YOL2                                                  # esik_tarama tablosu yol 2 ızgarasını kullanır")

# Hücre 33: ızgaralar + iki ek satır
rep(33, """for p_kolon, etiket in [("p_lojistik", "yol 2 · lojistik"), ("p_agac", "yol 2 · ağaç"),
                        ("p_lojistik_agirlikli", "yol 3 · lojistik ağırlıklı"), ("p_agac_agirlikli", "yol 3 · ağaç ağırlıklı")]:
    for e in ESIKLER:                                                            # Yol 2 / Yol 3
        satirlar.append(simule(sonuc, lambda g, N, p=p_kolon, e=e: N - int((g[p] >= e).sum()), f"{etiket} · eşik {e:.2f}"))
""", """r_egitim = 1 / (1 - y_egitim.mean())                                             # Yol 1b: oran test'e bakmadan, EĞİTİM gelmeme oranından
satirlar.append(simule(sonuc, lambda g, N: round(N / r_egitim), f"yol 1 · eğitimden türetilen oran r={r_egitim:.3f}"))
for p_kolon, etiket in [("p_lojistik", "yol 2 · lojistik"), ("p_agac", "yol 2 · ağaç")]:
    for e in ESIKLER_YOL2:                                                       # Yol 2
        satirlar.append(simule(sonuc, lambda g, N, p=p_kolon, e=e: N - int((g[p] >= e).sum()), f"{etiket} · eşik {e:.2f}"))
for p_kolon, etiket in [("p_lojistik_agirlikli", "yol 3 · lojistik ağırlıklı"), ("p_agac_agirlikli", "yol 3 · ağaç ağırlıklı")]:
    for e in ESIKLER_YOL3:                                                       # Yol 3
        satirlar.append(simule(sonuc, lambda g, N, p=p_kolon, e=e: N - int((g[p] >= e).sum()), f"{etiket} · eşik {e:.2f}"))
for p_kolon, etiket in [("p_lojistik", "yol 2 · beklenen gelmeyen Σp · lojistik"), ("p_agac", "yol 2 · beklenen gelmeyen Σp · ağaç")]:
    satirlar.append(simule(sonuc, lambda g, N, p=p_kolon: N - round(g[p].sum()), etiket))   # K = N − Σp (eşiksiz)
""")

# Hücre 36/37: kümeleme
rep(36, "MIN_RANDEVU = 50      # TODO: karar", "MIN_RANDEVU = 100     # TODO: karar (SEÇİLDİ: 100; 50 randevuda gelmeme oranının şans std'si ≈ 0,057, 100'de ≈ 0,040)")
rep(37, "K_SECILEN = 3     # TODO: karar", "K_SECILEN = 2     # TODO: karar (SEÇİLDİ: 2 — en yüksek siluet; yine de siluet < 0,30: ayrışma zayıf)")

nbformat.write(nb, p)
print("tamam")

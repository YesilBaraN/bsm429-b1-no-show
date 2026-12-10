# Defter yaması 1 (5 Aralık sonrası değerlendirme düzeltmeleri): yeni deney hücreleri + sayı gerektirmeyen metin düzeltmeleri.
# Kullanım:  python -X utf8 scripts/defter_yama1.py <defter.ipynb>
import sys, nbformat

yol = sys.argv[1]
nb = nbformat.read(yol, as_version=4)
H = nb.cells


def bul(ipucu, tur=None):
    s = [i for i, c in enumerate(H) if ipucu in "".join(c.source) and (tur is None or c.cell_type == tur)]
    assert len(s) == 1, (ipucu, s)
    return s[0]


def degistir(ipucu, eski, yeni, tur=None):
    i = bul(ipucu, tur)
    k = "".join(H[i].source)
    assert k.count(eski) == 1, (ipucu, eski[:50], k.count(eski))
    H[i].source = k.replace(eski, yeni)


def ekle_sonra(ipucu, hucre, tur=None):
    i = bul(ipucu, tur)
    H.insert(i + 1, hucre)


kod, md = nbformat.v4.new_code_cell, nbformat.v4.new_markdown_cell

# ---------- metin / yorum düzeltmeleri ----------
degistir("3.3 Satır bazlı türetme", "# randevunun alındığı saat — randevudan önce bilinir",
         "# randevunun alındığı saat — randevudan önce bilinir (dizgedeki 'Z' yalnız biçimdir; saatler yerel mesai saatidir, bkz. 3.3b)")
degistir("3.3 Satır bazlı türetme", "yalnız betimleyici analiz ve adalet tablosunda kullanılır)",
         "yalnız betimleyici analiz ve adalet tablosunda kullanılır). Handcap aslında 0–4 SAYIMDIR, ikili değil: ölçeklenmeden olduğu gibi (passthrough) geçer")
degistir("3.5 Ön işleme yalnız Pipeline", "PR-AUC değişmiyor",
         "PR-AUC değişmiyor. DİKKAT: min_frequency TÜM kategorik sütunlara uygulanır; eğitimde yalnız 34 randevusu olan Cumartesi de 'seyrek' kovasına düşer")
degistir("4b Birliktelik kuralları", "# KARAR: 7 gün (bekleme süresinin medyanı civarı)",
         "# KARAR: 7 gün = \"bir haftadan uzun bekleme\" (bekleme medyanı 4 gün; 7 takvim açısından anlamlı eşik)")
degistir("4b Birliktelik kuralları",
         'kurallar = kurallar[kurallar["consequents"].apply(lambda c: "gelmedi" in c)]',
         '# yalnız sonucu TEK BAŞINA {gelmedi} olan kurallar: "SMS_received, gelmedi" gibi birleşik sonuçlar lifti şişirir ve "gelmedi" kuralı değildir\n'
         '    kurallar = kurallar[kurallar["consequents"].apply(lambda c: c == frozenset({"gelmedi"}))]\n'
         '    print("Kural sayısı (sonucu yalnız {gelmedi}):", len(kurallar))')
degistir("Analiz birimi:** mahalle (81 satır)", "**Analiz birimi:** mahalle (81 satır). Her mahalle için profil: gelmeme oranı · yaş ortalaması · SMS oranı · sosyal yardım oranı · ortalama bekleme · randevu sayısı.",
         "**Analiz birimi:** mahalle (81 mahalleden ≥ 100 randevulu 74'ü). Her mahalle için profil: gelmeme oranı · yaş ortalaması · SMS oranı · sosyal yardım oranı · ortalama bekleme. "
         "Randevu sayısı yalnız eleme ölçütüdür (≥ 100); ölçekleme ve kümelemeye girmez.\n\n"
         "Not: `Neighbourhood`, Kaggle açıklamasına göre randevunun gerçekleştiği sağlık biriminin mahallesidir; kümeler bu yüzden \"hasta mahalleleri\" değil \"sağlık birimlerinin hasta profilleri\"dir.", "markdown")
degistir("Analiz birimi:** mahalle", "81 nokta kümelemek için yeterli mi?", "74 nokta kümelemek için yeterli mi?", "markdown")
degistir("| `Neighbourhood` | Hastanın mahallesi", "| `Neighbourhood` | Hastanın mahallesi |",
         "| `Neighbourhood` | Randevunun gerçekleştiği sağlık biriminin mahallesi (Kaggle açıklaması; hastanın ikamet mahallesi olmayabilir) |", "markdown")

# ---------- yeni hücre 1: saat dilimi kontrolü ----------
ekle_sonra("3.3 Satır bazlı türetme", kod(
    "# 3.3b Saat dilimi kontrolü: sözlükte ScheduledDay \"UTC\" (dizgedeki 'Z'). Saatler yerel mesai saatine mi denk geliyor, 3 saat kaymış mı?\n"
    "# Vitória UTC−3. Değerler gerçekten UTC olsaydı yerel saat 03–18 olurdu (gece 03:00 kayıtları); oysa değerler 06–21 arası ve tepe 07:00 → saatler zaten yerel.\n"
    "saat = veri[\"kayit_saati\"].value_counts().sort_index()\n"
    "print(\"kayit_saati aralığı:\", saat.index.min(), \"–\", saat.index.max(), \"· 06:00–19:59 arası pay:\", round(saat.loc[6:19].sum() / saat.sum(), 4), \"· en kalabalık saat:\", saat.idxmax())\n"
    "print(\"En çok kayıt alınan 3 saat:\", saat.sort_values(ascending=False).head(3).to_dict())"))

# ---------- yeni hücre 2: derinlik-5 ağacın yaprak kuralları ----------
ekle_sonra("Açıklanabilirlik: ağacın kuralları", kod(
    "# 5.3b Teslim edilen DERİNLİK-5 ağacın yaprak kuralları. Eşikler ölçeklenmiş z-skorudur; ham birim = z × standart sapma + eğitim ortalaması.\n"
    "# Yaprak başına: eğitimde kaç hasta düştü, gerçek gelmeme oranı ne. (Rapordaki insan-dili kural bu tablodan alınır.)\n"
    "agac_t = agac.named_steps[\"model\"].tree_\n"
    "_olcek = agac.named_steps[\"on\"].named_transformers_[\"sayisal\"].named_steps[\"olcek\"]\n"
    "_ort = dict(zip(SAYISAL, _olcek.mean_)); _sd = dict(zip(SAYISAL, _olcek.scale_))\n\n"
    "def _kosul(ad, esik, kucuk_esit):\n"
    "    tur, kol = ad.split(\"__\", 1)\n"
    "    if tur == \"sayisal\":\n"
    "        ham = esik * _sd[kol] + _ort[kol]\n"
    "        return f\"{kol} ≤ {ham:.1f}\" if kucuk_esit else f\"{kol} > {ham:.1f}\"\n"
    "    return f\"{kol} = 0\" if kucuk_esit else f\"{kol} = 1\"      # one-hot / ikili: ≤ 0,5 → yok, > 0,5 → var\n\n"
    "def _yapraklar(dugum=0, yol=()):\n"
    "    if agac_t.children_left[dugum] == -1:\n"
    "        deger = agac_t.value[dugum][0]\n"
    "        yield {\"kural\": \" VE \".join(yol), \"eğitimde hasta\": int(agac_t.n_node_samples[dugum]), \"gelmeme oranı\": round(float(deger[1] / deger.sum()), 3)}\n"
    "        return\n"
    "    ad, e = adlar[agac_t.feature[dugum]], agac_t.threshold[dugum]\n"
    "    yield from _yapraklar(agac_t.children_left[dugum], yol + (_kosul(ad, e, True),))\n"
    "    yield from _yapraklar(agac_t.children_right[dugum], yol + (_kosul(ad, e, False),))\n\n"
    "yaprak_tablosu = pd.DataFrame(_yapraklar())\n"
    "pd.set_option(\"display.max_colwidth\", 220)\n"
    "print(\"Yaprak sayısı:\", len(yaprak_tablosu), \"· 'gelmeyecek' diyen (oran > 0,5) yaprak sayısı:\", int((yaprak_tablosu[\"gelmeme oranı\"] > 0.5).sum()))\n"
    "print(\"\\nEn kalabalık 6 yaprak:\")\n"
    "print(yaprak_tablosu.sort_values(\"eğitimde hasta\", ascending=False).head(6).to_string(index=False))\n"
    "print(\"\\nGelmeme oranı en yüksek 5 yaprak (≥ 500 hastalık):\")\n"
    "print(yaprak_tablosu[yaprak_tablosu[\"eğitimde hasta\"] >= 500].sort_values(\"gelmeme oranı\", ascending=False).head(5).to_string(index=False))"))

# ---------- yeni hücreler 3–5: newsvendor, zaman bölmesi, bölme türleri (karar tablosundan sonra) ----------
ekle_sonra("Yol 1 + Yol 2 + Yol 3 → TEK karar tablosu", kod(
    "# 7b Ek 1 — maliyete duyarlı K (gazeteci / newsvendor kuralı). r = 1/(1−gelmeme) c₂'yi HİÇ görmez; bu kural görür.\n"
    "# Gün başına gelen hasta sayısı belirsiz; boş slot (c₁) ile yer bulamayan hasta (c₂) bedeli farklı → en iyi slot sayısı K, gelen sayısının q = c₂/(c₁+c₂) yüzdeliğidir.\n"
    "# Ölçek için EĞİTİM günlerindeki \"gelen / randevu\" oranının q-yüzdeliğini alırız (test'e bakılmaz) ve K = N × o oran.\n"
    "egitim_gunluk = (pd.Series(1 - y_egitim.values, index=X_egitim.index)\n"
    "                 .groupby(veri.loc[X_egitim.index, \"AppointmentDay\"].dt.date).mean())\n"
    "def maliyet_c2(slot_fn, c2):\n"
    "    s = simule(sonuc, slot_fn, \"\")\n"
    "    return s[\"boşa giden randevu\"] * MALIYET_BOS_SLOT + s[\"yer bulamayan hasta\"] * c2\n\n"
    "nv = []\n"
    "for c2 in [1, 2, 3, 5]:\n"
    "    q = c2 / (MALIYET_BOS_SLOT + c2)\n"
    "    a_q = egitim_gunluk.quantile(q)\n"
    "    nv.append({\"c₂\": c2, \"q\": round(q, 3), \"eğitimde q-yüzdelik gelen oranı\": round(a_q, 3),\n"
    "               \"newsvendor K\": maliyet_c2(lambda g, N, a=a_q: round(N * a), c2),\n"
    "               \"sabit r (eğitimden)\": maliyet_c2(lambda g, N: round(N / r_egitim), c2),\n"
    "               \"Σp ağaç\": maliyet_c2(lambda g, N: N - round(g[\"p_agac\"].sum()), c2),\n"
    "               \"en iyi sabit 10→11/12/13\": min(maliyet_c2(lambda g, N, r=r: round(N / r), c2) for r in [1.1, 1.2, 1.3])})\n"
    "newsvendor_tablosu = pd.DataFrame(nv)\n"
    "newsvendor_tablosu"))

ekle_sonra("7b Ek 1 — maliyete duyarlı K", kod(
    "# 7c Ek 2 — ZAMANA GÖRE karar tablosu: ilk 20 gün eğitim, son 7 gün test. Gerçek kullanım böyle: geçmiş günlerle gelecek günü planlarsınız.\n"
    "# Katmanlı rastgele bölmede eğitim ve test AYNI 27 günü paylaşır; bu yüzden eğitimden türeyen oran test günlerini neredeyse biliyordur (iyimser). Burada oran yalnız geçmiş günlerden hesaplanır.\n"
    "from sklearn.base import clone\n"
    "gun_serisi = veri[\"AppointmentDay\"].dt.date\n"
    "gunler = sorted(gun_serisi.unique())\n"
    "egit_gun, test_gun = gunler[:20], gunler[20:]\n"
    "zi_e, zi_t = gun_serisi.isin(egit_gun), gun_serisi.isin(test_gun)\n"
    "Xz_e, yz_e, Xz_t, yz_t = veri.loc[zi_e, OZNITELIK], veri.loc[zi_e, \"hedef\"], veri.loc[zi_t, OZNITELIK], veri.loc[zi_t, \"hedef\"]\n"
    "zm = {ad: clone(m).fit(Xz_e, yz_e) for ad, m in modeller.items() if not ad.startswith(\"taban\")}\n"
    "zsonuc = pd.DataFrame({\"gun\": gun_serisi[zi_t].values, \"gelmedi\": yz_t.values,\n"
    "                       \"p_agac\": zm[\"karar ağacı\"].predict_proba(Xz_t)[:, 1],\n"
    "                       \"p_lojistik\": zm[\"lojistik regresyon\"].predict_proba(Xz_t)[:, 1]}, index=Xz_t.index)\n"
    "r_zaman = 1 / (1 - yz_e.mean())\n"
    "z_gunluk = pd.Series(1 - yz_e.values, index=yz_e.index).groupby(gun_serisi[zi_e]).mean()\n"
    "q2 = MALIYET_YER_BULAMAYAN / (MALIYET_BOS_SLOT + MALIYET_YER_BULAMAYAN)\n"
    "a_nv = z_gunluk.quantile(q2)\n"
    "zr = [simule(zsonuc, lambda g, N: N, \"taban: fazla randevu yok\"),\n"
    "      simule(zsonuc, lambda g, N: round(N / 1.2), \"yol 1 · sabit oran 10→12\"),\n"
    "      simule(zsonuc, lambda g, N: round(N / 1.3), \"yol 1 · sabit oran 10→13\"),\n"
    "      simule(zsonuc, lambda g, N: round(N / r_zaman), f\"yol 1 · yalnız geçmiş günlerden oran r={r_zaman:.3f}\"),\n"
    "      simule(zsonuc, lambda g, N: round(N * a_nv), f\"newsvendor K (q=0,667; oran {a_nv:.3f})\"),\n"
    "      simule(zsonuc, lambda g, N: N - round(g[\"p_agac\"].sum()), \"yol 2 · Σp · ağaç\"),\n"
    "      simule(zsonuc, lambda g, N: N - round(g[\"p_lojistik\"].sum()), \"yol 2 · Σp · lojistik\")]\n"
    "zaman_tablosu = pd.DataFrame(zr)\n"
    "zaman_tablosu[\"maliyet / 1000 randevu\"] = (zaman_tablosu[\"toplam maliyet\"] / len(zsonuc) * 1000).round(1)\n"
    "print(f\"Eğitim: {len(egit_gun)} gün ({egit_gun[0]} … {egit_gun[-1]}), {int(zi_e.sum()):,} satır · Test: {len(test_gun)} gün ({test_gun[0]} … {test_gun[-1]}), {int(zi_t.sum()):,} satır\")\n"
    "ana_r = karar_tablosu.loc[karar_tablosu[\"politika\"].str.contains(\"eğitimden\"), \"toplam maliyet\"].iloc[0]\n"
    "ana_s = karar_tablosu.loc[karar_tablosu[\"politika\"].str.contains(\"Σp · ağaç\"), \"toplam maliyet\"].iloc[0]\n"
    "print(f\"Karşılaştırma (rastgele bölme, 1000 randevu başına): eğitimden oran {ana_r/len(sonuc)*1000:.1f} · Σp ağaç {ana_s/len(sonuc)*1000:.1f}\")\n"
    "zaman_tablosu"))

ekle_sonra("7c Ek 2 — ZAMANA GÖRE", kod(
    "# 7d Ek 3 — bölme türüne duyarlılık (\"neye güvenmiyorum\"): aynı iki model, üç farklı bölme, test PR-AUC. (Güncel öznitelikler; Scholarship yok.)\n"
    "from sklearn.model_selection import GroupShuffleSplit\n"
    "from sklearn.metrics import average_precision_score\n"
    "def pr_auc_bolme(e_idx, t_idx):\n"
    "    s = {}\n"
    "    for ad in [\"karar ağacı\", \"lojistik regresyon\"]:\n"
    "        m = clone(modeller[ad]).fit(veri.loc[e_idx, OZNITELIK], veri.loc[e_idx, \"hedef\"])\n"
    "        s[ad] = round(average_precision_score(veri.loc[t_idx, \"hedef\"], m.predict_proba(veri.loc[t_idx, OZNITELIK])[:, 1]), 3)\n"
    "    return s\n"
    "g_e, g_t = next(GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=RASTGELE).split(veri[OZNITELIK], veri[\"hedef\"], groups=veri[\"PatientId\"]))\n"
    "bolme_tablosu = pd.DataFrame({\n"
    "    \"katmanlı rastgele (ana)\": pr_auc_bolme(X_egitim.index, X_test.index),\n"
    "    \"hasta bazlı (aynı hasta tek tarafta)\": pr_auc_bolme(veri.index[g_e], veri.index[g_t]),\n"
    "    \"zamana göre (ilk 20 gün → son 7 gün)\": pr_auc_bolme(veri.index[zi_e], veri.index[zi_t])}).T\n"
    "bolme_tablosu"))

# ---------- yeni hücre 6: etik karşılaştırma (Scholarship dahil / hariç) ----------
ekle_sonra("Grup bazlı hata oranları (test kümesi", kod(
    "# 9b Neden Scholarship modelden çıkarıldı? AYNI lojistik, sosyal yardım sütunu DAHİL ve HARİÇ; aynı eşik (0,30), aynı test kümesi. (Raporun etik tablosu bu hücreden.)\n"
    "from sklearn.metrics import average_precision_score\n"
    "IKILI_S = IKILI + [\"Scholarship\"]\n"
    "on_s = ColumnTransformer([(\"sayisal\", Pipeline([(\"doldur\", SimpleImputer(strategy=\"median\")), (\"olcek\", StandardScaler())]), SAYISAL),\n"
    "                          (\"kategorik\", OneHotEncoder(handle_unknown=\"ignore\", min_frequency=MAHALLE_MIN_SIKLIK), KATEGORIK),\n"
    "                          (\"ikili\", \"passthrough\", IKILI_S)])\n"
    "loj_s = Pipeline([(\"on\", on_s), (\"model\", LogisticRegression(max_iter=2000))])\n"
    "loj_s.fit(veri.loc[X_egitim.index, OZNITELIK + [\"Scholarship\"]], y_egitim)\n"
    "p_dahil = loj_s.predict_proba(veri.loc[X_test.index, OZNITELIK + [\"Scholarship\"]])[:, 1]\n"
    "p_haric = sonuc[\"p_lojistik\"].values\n"
    "ESIK_ETIK = 0.30\n"
    "sch = veri.loc[X_test.index, \"Scholarship\"].values\n"
    "etik_satir = []\n"
    "for ad, p in [(\"Scholarship DAHİL\", p_dahil), (\"Scholarship HARİÇ (teslim edilen)\", p_haric)]:\n"
    "    tahmin = (p >= ESIK_ETIK).astype(int)\n"
    "    for deger in [0, 1]:\n"
    "        m = sch == deger\n"
    "        tn, fp, fn, tp = confusion_matrix(y_test.values[m], tahmin[m], labels=[0, 1]).ravel()\n"
    "        etik_satir.append({\"model\": ad, \"Scholarship\": deger, \"n\": int(m.sum()), \"gerçek gelmeme\": round(y_test.values[m].mean(), 3),\n"
    "                           \"'gelmeyecek' denme oranı\": round(tahmin[m].mean(), 3), \"duyarlılık\": round(tp / (tp + fn), 3), \"FPR\": round(fp / (fp + tn), 3)})\n"
    "print(\"Test PR-AUC — dahil:\", round(average_precision_score(y_test, p_dahil), 4), \"· hariç:\", round(average_precision_score(y_test, p_haric), 4))\n"
    "pd.DataFrame(etik_satir)"))

nbformat.write(nb, yol)
print("yama1 tamam:", yol, len(nb.cells), "hücre")

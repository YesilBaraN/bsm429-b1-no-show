# Sunum konuşma metni (BSM 429 · b1)

Her slaytın metni, kendi süresine göre yazıldı (dakikada ≈ 140 kelime). Aynı metin pptx'te Notlar bölümünde de var.

## Slayt 1 · 0:20 · Anlatan: Aghakhan · 44 kelime

Merhaba, biz Aghakhan Aghayev, Baran Yeşilyurt ve Hakan Efe Tüysüz. BSM 429 dönem projemiz hastane randevularında gelmeyen hastaları ele alıyor; varyantımız b1, yani aşırı rezervasyon. Sunumu üçe böldük: ben problemi ve veriyi, Baran modelleri ve karar tablosunu, Hakan Efe kümelemeyi, etiği ve sınırlarımızı anlatacak.

## Slayt 2 · 0:50 · Anlatan: Aghakhan · 116 kelime

Hastaların yaklaşık beşte biri, tam olarak yüzde 20,2'si randevusuna gelmiyor. Bu, boş kalan slot demek. Verimiz Brezilya'nın Vitória şehrinden, 110.527 randevu ve 14 sütun. Biz yalnızca 'bu hasta gelmez' demekle kalmadık, asıl kararı ele aldık: aynı güne kapasitenin üstünde kaç randevu verilir? Bunu maliyetle ölçtük. Boşa giden her randevu 1 puan, yer bulamayan her hasta 2 puan. Yer bulamayan hastayı iki kat saydık, çünkü sağlık hizmetinden geri çevrilmek boş bir slottan daha ağır bir sorun. Başarı eşiğimiz, hiç fazla randevu vermeyen tabana göre en az yüzde 80 daha düşük maliyet; bu bir varsayım. Kısıtlarımız: sabit kapasite, KVKK kapsamında özel nitelikli veri, tek şehir ve üç ay, karar birimi gün; model planlama için, hastayı reddetmek için değil.

## Slayt 3 · 0:40 · Anlatan: Aghakhan · 96 kelime

Önce veri kararlarımız. Randevusu alındığı günden önceki bir güne yazılmış 5 satır var; randevu alınmadan gerçekleşemeyeceği için bunları sildik. Yaşı eksi 1 olan bir satırı ve yaşı 115 olan beş satırı boş yaptık, medyanla doldurduk; yaş neredeyse simetrik, çarpıklık 0,12, medyan da uç değerlere dayanıklı. Mahalle sütununda 81 değer var; 100'den az randevusu olan 7 mahalleyi tek bir seyrek sütununda topladık. Sosyal yardım sütununu etik gerekçeyle modelden çıkardık, kimlik sütunları ise hiç girmedi. Hedef sütun, hastanın gelip gelmediği, randevudan sonra oluşan tek sütun; onu öznitelik yapsaydık model cevabı okurdu ve sahte bir yüzde 99 doğruluk çıkardı.

## Slayt 4 · 0:30 · Anlatan: Aghakhan · 75 kelime

Asıl önemli kısım bu sıra. Önce satır bazlı kurallar: türetme ve sabit temizlik, bunlar bir şey öğrenmiyor. Sonra yüzde 80, yüzde 20 bölme, katmanlı, tohum 42: 88.417 eğitim, 22.105 test satırı, 27 test günü. Doldurma, ölçekleme ve one-hot yalnızca eğitim verisinde, Pipeline içinde öğreniliyor; çapraz doğrulamada Pipeline her katmanda yeniden eğitiliyor. Test verisine yalnızca sonda bakıyoruz. Tek istisna mahalle profilinde yaptığımız kümeleme, çünkü orada modele etiket verilmiyor. Bölmeden önce hiçbir şey öğrenilmediği için sızıntı yok.

## Slayt 5 · 0:40 · Anlatan: Aghakhan · 96 kelime

Gelmemeyi en çok belirleyen şey, randevunun alındığı günden kaç gün sonrasına verildiği. Soldaki şekilde, sol alt grafikte görüyorsunuz: bekleme uzadıkça gelmeme oranı artıyor. Aynı gün alınan randevuda yalnızca yüzde 4,6 hasta gelmiyor; 1 ile 7 gün arasında yüzde 24; 30 günden uzun beklenenlerde yüzde 33. Karar ağacı da aynısını buluyor: önem skorunun yüzde 81'i bekleme süresinde, yüzde 12,6'sı yaşta, SMS yalnızca yüzde 2,5. Bekleme günü dağılımı çarpık: medyan 4 gün, üçüncü çeyrek 15 gün, en uzunu 179 gün. Bir uyarı: SMS yalnızca uzun bekleyen hastalara gönderilmiş, yani SMS ile bekleme birbirine karışıyor. SMS işe yarıyor diyemeyiz.

## Slayt 6 · 1:00 · Anlatan: Baran · 142 kelime

Şimdi modeller. İlk satır taban çizgisi: herkese gelir demek. Bu bile yüzde 79,8 doğruluk alıyor, çünkü hastaların yüzde 80'i geliyor; yani doğruluk bu veride bir şey söylemiyor. Bu yüzden duyarlılığa, kesinliğe ve PR-AUC'ye baktık. Hataların maliyeti de eşit değil: gelmeyecek hastayı kaçırmak boş slot, maliyeti 1; gelecek hastaya gelmez deyip fazla randevu vermek ise o hasta yer bulamazsa maliyeti 2. İki model kurduk. Karar ağacı, kararını insan diline çevirebildiğimiz için; lojistik regresyon, olasılık verdiği ve eşik kaydırmaya uygun olduğu için. Ağaç PR-AUC'de 0,335 ile lojistiğin 0,306'sının önünde; 5 katlı çapraz doğrulamada da aynı sıra. Ağacın bir kuralı: randevu en az bir gün sonra, hasta 44 yaşında ya da genç, bekleme 22 günden uzun ve SMS yoksa, eğitimdeki 3.347 hastanın yüzde 44,2'si gelmemiş; genel oran yüzde 20. Eşik 0,50'de modeller neredeyse hiç gelmez demiyor; eşiği indirince duyarlılık yükseliyor ama yanlış alarm da artıyor.

## Slayt 7 · 0:55 · Anlatan: Baran · 124 kelime

Varyantın kalbi bu tablo: üç çözüm yolunu aynı 27 test gününde, tek tabloda ve tabanla birlikte denedik. Taban, hiç fazla randevu vermemek: maliyet 4.463, hepsi boşa giden slot. Yol 1, sabit oran: her 10 yere 12 randevu verirsek 797. Yol 2, eşik kaydırma: modelin gelmeyecek demesi için gereken olasılığı 0,50'den 0,32'ye indirince 956. Yol 3, sınıf ağırlığı: class weight balanced ile eğitilen ağaçta 1.035. Tabloda boşa giden ve yer bulamayan hasta sayıları ayrı görünüyor; toplam maliyet, boşa gidene artı yer bulamayanın iki katı. Eşik ve ağırlık yolları 1.000 civarında kalıyor, çünkü model hastayı tek tek iyi ayıramıyor ve günlük gelmeme oranı hep yüzde 20 civarı. En düşük maliyeti modelsiz bir kural veriyor: newsvendor, 472. Tam tablo 50 satır, karar_tablosu.csv dosyasında; seçimimizi bu tabloyla savunuyoruz.

## Slayt 8 · 0:55 · Anlatan: Baran · 131 kelime

Seçtiğimiz politika newsvendor, yani gazeteci kuralı. Fikir şu: o güne ayırdığımız slot sayısı K, verilen randevu sayısı N çarpı bir oran o. Bu o'yu, eğitim günlerinde gelen hasta oranının yüzde 66,7'lik yüzdeliği olarak aldık; çünkü iki bölü bir artı iki, yani yer bulamayanın maliyetinin toplam maliyete oranı. Çıkan değer 0,807: her 10 yere yaklaşık 12,4 randevu. Oran test verisine bakmadan hesaplandı ve hasta bazında tahmin yapmadığı için kimseye damga vurmuyor. Sonuç: maliyet 472, yani 282 boşa ve 95 yer bulamayan çarpı iki; taban 4.463'ten yaklaşık yüzde 89 düşüş. En iyi model politikası 478, fark yok denecek kadar küçük. Bunun nedeni alttaki kutuda: test günlerinde günde ortalama 820 randevu var ve günlük gelmeme oranı 27 günde hep 0,16 ile 0,23 arasında. Model hastayı tek tek ayırt etse bile günlük toplamı pek değiştirmiyor.

## Slayt 9 · 0:45 · Anlatan: Baran · 110 kelime

İlk fikrimiz ortalamaya göre orandı, onu neden bıraktık? Sol tabloda yer bulamayanın maliyeti c iki arttıkça o oran bozuluyor: c iki 5'te 1.033'e çıkıyor, tabana göre yalnızca yüzde 76,9 azalma, yani yüzde 80 eşiğimizi geçemiyor. Newsvendor 629'da kalıyor, yaklaşık yüzde 86. Sağ tabloda zaman bölmesini görüyorsunuz: ilk 20 gün eğitim, son 7 gün test. Gelmeme oranı yüzde 20,9'dan 18,4'e kayıyor; 1000 randevuda eğitimden oran 23,4'ten 50'ye çıkıyor, newsvendor 21,4'ten 26,6'ya. Sabit 10'a 12 bu dönemde en iyi, ama bu şans; rastgele bölmede dördüncüydü. Hiçbir politika her bölmede birinci değil, güvenilir olan en az kötüleşen. Dürüst not: bu seçimi test sonuçlarını gördükten sonra yaptık; kuralın kendisi kuramdan geliyor, teste göre ayarlanmadı.

## Slayt 10 · 0:40 · Anlatan: Hakan Efe · 89 kelime

Kümeleme. 74 mahalleyi gelmeme oranı, yaş, SMS oranı, sosyal yardım oranı ve ortalama bekleme profiliyle kümeledik. K eşittir 2 seçtik, çünkü siluet en yüksek orada, ama değeri 0,289, yani 0,30'un altında: net gruplar yok. Farklı yöntemler aynı grupları vermiyor; Ward ile uyum 0,23, karışım modeliyle 0,45, ortalama bağlantıyla 0,01. Profilin bir sütunu hedeften türüyor; onu çıkarınca siluet 0,345 oluyor ve kümeler aynı kalıyor, yani kümeleri hedef belirlemiyor. İki küme arasındaki gelmeme farkı yalnızca 1 puan: bu veride ayrık segment yok, bir süreklilik var. Önerdiğimiz müdahaleler kanıtlanmış etki değil, hipotez.

## Slayt 11 · 0:40 · Anlatan: Hakan Efe · 95 kelime

Anomali tespiti. Temizlikte aykırılara hata mı diye bakmıştık, burada keşif mi diye baktık. Yaş, bekleme günü ve hasta başına randevu sayısı üzerinde, yalnızca eğitim kümesinde IsolationForest çalıştırdık; 885 satır işaretlendi. Bunların 651'i 20'den fazla randevusu olan hasta, 223'ü en az 60 gün bekleyen, 63'ü en az 85 yaşında. Kayıt hatası gibi durmuyorlar. Gelmeme oranı aykırılarda yüzde 10, diğerlerinde yüzde 20; 20'den fazla randevusu olanlarda yalnızca yüzde 4. Yani hata değil, gerçek ama nadir bir durum, örneğin tekrar kontrole gelen hastalar. Hasta başına randevu sayısını modele koymadık, çünkü hastanın gelecekteki randevularını da sayıyor; koysaydık sızıntı olurdu.

## Slayt 12 · 0:50 · Anlatan: Hakan Efe · 115 kelime

Etik kısmı. Katalog, sosyal yardım durumunun modelde olmasının adalet sorunu yaratıp yaratmadığını soruyor; biz ölçtük. Sütun modeldeyken sosyal yardım alan hastalara gelmeyecek denme oranı yüzde 21,4, almayanlarda yüzde 13,1; yani 1,6 kat. Aşırı rezervasyon bu gruba uygulansa yer bulamama riski yapısal olarak daha yüksek olurdu. Sütunu modelden çıkardık: oranlar yüzde 14,2 ve yüzde 13,7'ye yaklaştı, PR-AUC kaybı yalnızca 0,001. Bunu bu test bölmesinde ve tek eşikte ölçtük, başka dönem için garanti değil. Seçtiğimiz newsvendor politikası zaten modelsiz, kimseye tek tek güvenilmez damgası yok. Bir risk daha: yer bulamayan hasta çoğunlukla geç gelen hastadır; uzaktan gelen ya da yaşlı olabilir. Bunu veride ölçemiyoruz, azaltma önerimiz öncelikli yeniden randevu. Model bir planlama aracıdır, hastayı reddetme aracı değil.

## Slayt 13 · 0:45 · Anlatan: Hakan Efe · 104 kelime

Neye güvenmiyoruz. Birincisi, simülasyonu geçmiş veriyle yaptık; fazla randevu verilince hastaların davranışı değişebilir. İkincisi, sonuçlar bölmeye göre oynuyor: dört farklı tohumda newsvendor 425 ile 557 arasında, eğitimden oran 517 ile 613, en iyi model 448 ile 520; yani model ile newsvendor aralıkları üst üste biniyor. Üçüncüsü, zaman bölmesinde ağacın PR-AUC'si 0,335'ten 0,297'ye düşüyor ve gelmeme oranı kayıyor; model başka döneme taşındığında zayıflıyor. Dördüncüsü, test üzerinde seçim yaptık: eşik, oran ve c iki değerlerini test günlerine bakarak ayarladık, bu yüzden 472 biraz iyimser; ayrı bir doğrulama kümemiz yok. SMS rastgele dağıtılmamış ve karar anında bilinmeyebilir. Veri tek şehir, üç ay ve 2016; başka hastaneye taşınmaz.

## Slayt 14 · 0:20 · Anlatan: Aghakhan · 51 kelime

Sonuç olarak: fazla randevu vermek maliyeti yüzde 89, zamana göre bölmede de yüzde 86 düşürüyor. Maliyeti dikkate alan basit bir kural yeterli; model günlük toplamda kurala çok az katıyor. Sosyal yardım sütunu çıkarılınca adalet farkı kapandı. Teslim paketimizde rapor, Colab defteri ve Power BI panosu var. Dinlediğiniz için teşekkürler, sorularınızı alabiliriz.

---
Toplam: 1388 kelime; slayt süreleri toplamı 9:50.
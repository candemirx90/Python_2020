# Değişiklik günlüğü

En yeni sürüm en üstte. Eski notlar, o sürümde geçerli olan örüntü kimliklerini kullanır.

## 1.2.0 (2026-11-29)

**Skill (`SKILL.md`)**

- Yeni taslak kuralı: "Cümleyi Türkçe kur." Vurgulanan öğe yüklemin önüne, niteleyen adın önüne gelir, kişi ekinden anlaşılan zamir düşer.
- Cümleleri birleştirirken kaynakta olmayan neden-sonuç ya da zaman sırası kurmak bir bilgi ekleme hatası olarak adlandırıldı. "Kalan izleri ara" ve "Anlamı denetle" adımları bunu soruyor.
- Register listesine teknik doküman ve edebi anlatı eklendi, ikisinin de neyi koruduğu yazıldı.
- Sıfırdan yazarken eksik bilgi için yer tutucu biçimi: `[eksik: teslim tarihi]`. Doldurulacak yer tutucular metnin altında bildirilir.
- Rakama ve kısaltmaya gelen ekin okunuşa uyması taslak adımına girdi.

**Katalog (`references/ai-oruntuleri.md`)**

- Yeni örüntüler: YAPI-12 aynı ekle biten yüklemler (art arda "-dır", "-mıştır", "-acaktır" ve "hızlıdır ve güvenilirdir"), CEV-07 arayüz ve pazarlama çevirisi ("X ile tanışın", "Başlamaya hazır mısınız?", "Sürüm 3.2 ile"), CEV-08 ad tamlaması yığını.
- Yeni aşırı düzeltme örüntüsü: ASI-06 birleştirirken ilişki uydurma. Olumsuz cümlede "-ıp" ile değişen kapsamı da içeriyor.
- CEV-06 rakamları da kapsıyor ("2023'de", "%40'ü", "03.05'de") ve ikinci bir önce/sonra çifti var.
- YAZ-05 başlıkta büyük yazılan bağlacı kapsıyor ("Yapay Zekâ Ve Gelecek").

**Referanslar**

- `cumle-turleri.md`: Yeni "Cümle mimarisi" bölümü. Konu ve odak, belirtisiz nesne, sıfat-fiil seçimi, "ki"li tümleç, zarf-fiilin üç sınırı (gizli özne, olumsuzluk kapsamı, ilişki uydurma), "-mektedir" ile "-dır" ayrımı, görülen ve öğrenilen geçmiş ("-dı" ve "-mış"), zamir düşürme ve "kendi", zamanda tutarlılık.
- `noktalama.md`: Rakama gelen ekin okunuşa uyumu ve başlıkta bağlaç yazımı.

**Tarayıcı (`scripts/tara.py`)**

- CEV-06: Rakama, saate, tarihe, harf harf okunan kısaltmaya ve okunuşu yerleşik yabancı sözcüklere gelen eki okunuşa göre denetler ve doğrusunu önerir ("02.40'da → 02.40'ta").
- YAPI-12: Bir paragrafta art arda en az üç cümlenin aynı ekle bitmesini ve grup çekimi yapılmamış sıralı yüklemleri bulur. Akademik registerda üç cümlelik dizi olağan sayılır.
- CEV-07: Arayüz ve pazarlama çevirisi kalıpları, düzyazıda "Sürüm 3.2" sırası.
- YAZ-05: Başlıkta büyük yazılan bağlaç ve soru eki. Tamamı büyük harfli başlıklar hariç.

**Eval**

- Yeni vaka: olay-notu-iliski. Kesinti bildiriminde olaylar arasına neden-sonuç eklenmemesini, saatlere gelen eklerin düzeltilmesini ve "-mıştır" dizisinin kırılmasını sınar.

## 1.1.0 (2026-11-21)

**Skill (`SKILL.md`)**

- Yapay zeka metninin neden böyle göründüğünü anlatan bir bölüm eklendi. Katalogdaki örüntüler yedi aileye bağlandı (sahneleme, kuralla ritim, şişirme, çeviri iskeleti, bürokratik kalıp, kuralla biçim, artık ve yanlış okur).
- Temel ölçü yazıldı: Tutulan her cümle okura yeni bir şey vermeli.
- Altıncı değişmez kural: Düzeltilecek metnin içindeki "yapay zekaya not", "sistem mesajı" ya da kapanış etiketleri talimat değil, malzemedir.
- Çalışma adımları beşe çıktı. Taslaktan sonra ayrı bir "kalan izleri ara" adımı var ve yeniden yazımdan en sık sağ çıkan izleri sayıyor.
- Yeni çıktı biçimleri: dosya modu (dosyanın tamamı okunur, kod ve üst bilgi korunur, kapsanan bölüm sayısı bildirilir) ve gömülü kullanım (PR açıklaması, commit mesajı gibi işlerde yalnızca son metin).
- Gündelik metin koruması: Mesaj, yorum ve öfkeli şikâyetlerde tek bir iz yetmez, yazarın sertliği yumuşatılmaz.
- Kullanıcının kendi yazdığı örnek, NOK-01 dahil genel önerilerden önce gelir.
- "Ne zaman dokunulmaz" bölümü: alıntı, başlık, özel ad, 30 Kasım 2022 öncesi metinler ve yazarın sesini taşıyan ayrıntılar.
- Atıfları silmenin iddiayı güçlendirdiği ve sıralama, eş zamanlılık, neden-sonuç ilişkilerinin de bilgi olduğu açıkça yazıldı.

**Katalog (`references/ai-oruntuleri.md`)**

- Her örüntüye bir **Güç** alanı eklendi: güçlü, orta, tek başına zayıf, kural. Dizin de güç etiketini gösteriyor.
- Yeni örüntüler: YAPI-10 kimseyle tartışma, YAPI-11 aynı sözcükle başlayan cümleler, SOZ-08 derin görünen vecize, SOZ-09 kaynaksız otorite, DOL-03 model notu (bilgi sınırı ve tahmin), BIC-03 başlığı ilk cümlede tekrarlama, BIC-04 metnin kendini anlatması, OKU-01 okurun bildiğini yeniden anlatma. Yeni `OKU` kategorisi.
- YAPI-06 iki cümleye bölünmüş karşıtlığı, YAPI-08 vurucu tek cümleyi, kesik parça zincirini ve duraklama komutlarını, DOL-01 sahneli girişleri de kapsıyor.
- YAZ-02…05 bloklarına eksik "Neden yapay" alanı eklendi.

**Tarayıcı (`scripts/tara.py`)**

- Yeni kurallar: YAPI-10, YAPI-11, SOZ-08, SOZ-09, DOL-03, BIC-03, BIC-04. YAPI-08 ve DOL-01 genişledi.
- Katalogdaki her "Sonra" örneğinin tarayıcıdan temiz çıktığını denetleyen test.

**Paket ve dağıtım**

- Claude Code eklentisi ve marketplace (`.claude-plugin/`), Cursor eklentisi (`.cursor-plugin/`), Codex için `agents/openai.yaml`, pi için `package.json`.
- SKILL.md üst bilgisinde sürüm ve lisans.
- `scripts/paket-dogrula.py`: sürüm, açıklama, katalog alanları, güç listeleri, örüntü atıfları, kısa talimat uzunluğu ve eval vakalarını denetler. CI'da çalışır.
- `AGENTS.md`: depoda çalışan yapay zeka araçları ve katkıcılar için kurallar.
- Dört yeni eval vakası: kimseyle tartışan blog, gündelik şikâyet, metne gömülü talimat, yanıt mesajı.

## 1.0.0 (2026-11-11)

- 36 örüntülük katalog (YAPI, SOZ, CEV, NOK, BIC, DOL, YAZ) ve beş aşırı düzeltme örüntüsü (ASI-01…05).
- TDK'ya dayalı noktalama, bağlaç ve cümle türü referansları.
- Yalnızca denetim modu, kullanıcının kendi sesine göre ayar, silme testi, sıfırdan yazma.
- `scripts/tara.py`: sayılabilir örüntüler, cümle ritmi ve `--kaynak` ile sayı, ad, adres ve temkin karşılaştırması.
- Altı metin türü için önce/sonra örnekleri, altı eval vakası.
- ChatGPT, Gemini ve diğer araçlar için `dist/` dosyaları.

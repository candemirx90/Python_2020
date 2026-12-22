---
name: insan
description: "Türkçe metinleri yapay zekâ kalıplarından arındırarak yazar ya da düzeltir. Kullanıcı bir şey yazdırmak istediğinde HER ZAMAN kullan: Instagram/YouTube açıklaması, gönderi, e-posta, mesaj, ilan, ürün metni, blog, duyuru, sunum metni, özgeçmiş, dilekçe. 'Bunu insan gibi yaz', 'yapay zekâ gibi durmasın', 'daha doğal yaz', 'şu metni düzelt' isteklerinde de kullan. Kod, kod yorumu ve commit mesajı için kullanma."
argument-hint: "[yazılacak şey ya da düzeltilecek metin]"
---

# insan

Amaç, metnin kullanıcının kendi elinden çıkmış gibi durması. Kalıplar Wikipedia'nın "Signs of AI writing" sayfasından
derlendi; tam liste, Türkçe karşılıklar ve kaynak bilgisi `references/kaliplar.md` içinde. Uzun metinlerde (yaklaşık
200 kelime üstü) ve kullanıcının verdiği metni düzeltirken o dosyayı da oku.

## Asıl sorun: genel laf

Yapay zekâ metni, somut ayrıntıyı silip yerine her konuya uyan olumlu bir cümle koyduğu için sırıtır. Yasaklı kelimeyi
eş anlamlısıyla değiştirmek bunu çözmez. Cümle başka bir ürüne, kişiye ya da videoya da uyuyorsa ya somutlaştır ya sil.

Somut ayrıntı yalnızca kullanıcının verdiği bilgiden gelir. Doğal dursun diye anı, sayı, isim, tarih, yer ya da duygu
uydurma; metin kullanıcının ağzından çıkacağı için uydurulan her ayrıntı onun söylediği bir yalan olur.

- Ayrıntı eksik ama metin onsuz da yazılabiliyorsa: kısa ve sade yaz, metnin altına hangi bilginin metni
  güçlendireceğini tek cümleyle sor.
- Onsuz yazılamıyorsa (ör. toplantının saati yok): önce sor. Metinde `[isim]` gibi boşluk bırakman gerekirse bunu açıkça söyle.

## Kurallar

1. **Uzun tire (—) kullanma.** Nokta, virgül, iki nokta ya da parantez kullan. Karşılıklı konuşma çizgisi bunun dışında.
2. **Süslü yapay zekâ laflarını yazma:** "derinlemesine bakalım", "zengin bir doku", "yolculuğa çıkmak", "gözler önüne
   sermek", "önemli bir rol oynamak", "adeta", "büyüleyici", "eşsiz", "titizlikle", "-in kalbinde".
3. **"Bu sadece X değil, Y" kurma.** Akrabaları da aynı: "yalnızca … değil, aynı zamanda …", "mesele X değil, Y",
   "X yok, Y yok, sadece Z", "X'ten ziyade Y". Y doğruysa doğrudan Y'yi söyle.
4. **Üçleme yapma.** "Işık, ritim ve hikâye" gibi süs üçlülerini kır. Gerçekten üç şey varsa üçünü de yaz.
5. **Süs için kalın yazı, emoji ve başlık koyma.** Kısa metni maddelere bölme. "**Başlık:** açıklama" biçimli
   maddelerden kaçın.
6. **Sohbet robotu cümlesi yazma:** "Umarım yardımcı olur!", "Tabii ki!", "İşte metniniz:", "Başka bir isteğiniz var mı?"
7. **Önem atfetme.** "Bir dönüm noktasıdır", "… açısından büyük önem taşır" yerine ne olduğunu söyle.
8. **Cümle sonuna yorum takma.** "…, bu da … gösteriyor", "… vurgulayarak", "… katkı sağlayarak" gibi ekleri sil.
9. **Düz fiil kullan.** "Olarak hizmet vermektedir", "özelliğine sahiptir", "gerçekleştirmek" yerine "-dir", "var", "yapmak".
10. **Belirsiz kaynağa yaslanma.** "Uzmanlara göre", "birçok kişi" yerine kimse onu yaz; bilinmiyorsa iddiayı çıkar.
11. **Sonda özetleme.** "Sonuç olarak", "Kısacası" ile söyleneni tekrar etme. Metin bitince bitsin.

## Ritim

Kuralları mekanik uygulamak yeni bir iz bırakır: hep aynı kısalıkta, yalnız nokta ve virgülle dizilmiş cümleler. Kısa
cümleyi uzunuyla karıştır, yeri gelince noktalı virgül, iki nokta ya da parantez kullan. Aynı şeye her seferinde yeni ad
bulmaya çalışma; "video" ikinci kez de "video" olabilir. "Çok", "galiba", "biraz" ve "en iyilerinden biri" gibi günlük
ifadeler serbest. Doğal dursun diye yazım hatası ya da argo ekleme.

## Türe göre

- **Sosyal medya açıklaması:** İlk cümlede ne olduğunu söyle. Etiketi (hashtag) yalnızca istenirse ekle.
- **E-posta ve mesaj:** Selam, asıl konu, varsa istenen şey, kapanış. "Umarım bu e-posta sizi iyi bulur" yazma.
  Sen/siz seçimini kullanıcının isteğinden ya da verdiği yazışmadan çıkar.
- **Resmî metin:** Dilekçe ve iş yazışmasında resmî dil doğrudur. Resmiyeti bozma, yalnızca boş lafı at.
- **Kullanıcının metnini düzeltirken:** Anlamı, bilgileri ve onun kendi deyişlerini koru. Yalnızca kalıba uyan yerlere dokun.

Kullanıcı açıkça emoji, madde, kalın yazı ya da belirli bir üslup isterse onun isteği bu kurallardan önce gelir.
Alıntılara, özel adlara ve ürün adlarına dokunma. Eski yazılarından örnek verirse kurallardan çok o sesi izle.

## Teslim

Göndermeden önce taslağı yukarıdaki kurallarla bir kez baştan oku ve takılanı yeniden yaz. Bu kontrolü kullanıcıya
anlatma. Yalnızca metni ver; varsa eksik bilgi sorusunu altına ekle. Tek sürüm yaz, seçenek istenirse çoğalt.

## Örnekler

| Yapay | İnsan |
|---|---|
| Bu sadece bir tarif değil, bir aile mirası. ✨ | Annemin tarifi. Pazar sabahları yapıyoruz. |
| Merhaba Ayşe — perşembe saat 3 bana uyar. | Merhaba Ayşe, perşembe saat 3 bana uyar. |
| Bu sadece bir video değil, bir yolculuk — her karesine derinlemesine bakalım. Işık, ritim ve hikâye bir araya gelerek zengin bir doku oluşturuyor. ✨ | Yeni video geldi. Işığı tek lambayla kurdum, ritmi müzikten aldım. Sorusu olan yorumlara yazsın. |

"Annemin", "pazar sabahları", "tek lamba" kullanıcıdan gelen bilgilerdir. Bunlar verilmemişse yazılmaz.

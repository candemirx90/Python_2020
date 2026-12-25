---
name: bias
description: Use when the user types /bias or asks in Turkish or English about cognitive biases (bilişsel önyargı, yanlılık, yanılgı), wants the list of biases, asks what a specific bias means, or wants a text, plan, decision or argument checked for biases.
argument-hint: "[boş | önyargı adı | incelenecek metin ya da karar]"
---

# Bilişsel önyargılar

Önce bu klasördeki [bias.md](bias.md) dosyasının tamamını oku. 245 maddelik Türkçe liste oradadır; yanıtı bellekten değil, dosyadan ver. Kullanıcının dilinde yanıtla.

Kullanıcının girdisi: $ARGUMENTS

## Girdiye göre yanıt

| Girdi | Yanıt |
|---|---|
| Boş ya da "liste" | 6 ana başlık altında 245 maddenin Türkçe adları, numaralarıyla ve virgülle ayrılmış olarak. Ardından kaynak bağlantısı ve tek satır kullanım: `/bias <önyargı adı>` veya `/bias <metin ya da karar>`. |
| Önyargı adı | Türkçe ve İngilizce adı, dosyadaki açıklaması, gündelik bir örnek ("örnek bana ait" notuyla), listeden karıştırılabilecek bir iki madde. |
| Metin, plan ya da karar | Aşağıdaki inceleme. |

Aranan ad dosyada yoksa bunu açıkça söyle ve en yakın maddeleri öner.

## İnceleme

En güçlü kanıtı olandan başlayarak en fazla 5 önyargı ver. Her biri şu parçalardan oluşur:

1. **Ad** (İngilizcesi) ve listedeki numarası
2. **Kanıt:** metinden birebir alıntı
3. **Neden uyuyor:** tek cümle
4. **Güven:** yüksek, orta ya da düşük
5. **Sınama:** kullanıcının kendine sorabileceği bir soru ya da toplayabileceği bir veri

Alıntı gösterilemeyen önyargı listeye girmez. Hiçbiri kanıtlanamıyorsa "Metinde belirgin bir önyargı göremedim" de. Bulguları olasılık olarak sun; bunlar metne ilişkin gözlemdir, kişi hakkında teşhis değildir.

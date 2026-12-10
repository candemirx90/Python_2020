---
name: hepsiburada-cok-degerlendirilen
description: "Hepsiburada'da kullanıcının verdiği ürünü arar (ör. 'telefon tutucu') ve sonuçları 'Çok değerlendirilenler' sıralamasıyla listeler; en çok yorum alan ürünleri ad, puan, değerlendirme sayısı, fiyat ve bağlantıyla tablo olarak verir. Hepsiburada'da en çok değerlendirilen / en çok yorum alan ürünleri bulma, 'çok değerlendirilenlere göre sırala' istekleri için kullan."
argument-hint: "[aranacak ürün, ör. telefon tutucu] [adet, varsayılan 20]"
allowed-tools: AskUserQuestion, Bash, mcp__playwright__browser_navigate, mcp__playwright__browser_snapshot, mcp__playwright__browser_evaluate, mcp__playwright__browser_click, mcp__playwright__browser_type, mcp__playwright__browser_press_key, mcp__playwright__browser_wait_for, mcp__playwright__browser_take_screenshot, mcp__playwright__browser_close
user-invocable: true
---

# Hepsiburada – Çok Değerlendirilenler

Ekran kaydındaki elle yapılan akışın otomatik hali:

1. Hepsiburada arama kutusuna ürün adı yazılır (ör. **telefon tutucu**) ve aranır.
2. Sonuç sayfasında **Sıralama** (⇅) düğmesine basılır.
3. Açılan listeden **Çok değerlendirilenler** seçilir.
4. Sıralanmış ürünler listelenir.

Kullanıcıdan **yalnızca aranacak ürün** sorulur; geri kalan her adım otomatik yapılır.

## Adım 1 – Aranacak ürünü al (tek kullanıcı girdisi)

- Skill argümanla çağrıldıysa (`/hepsiburada-cok-degerlendirilen telefon tutucu`) argümanı arama terimi olarak kullan. Argümanın sonunda tek başına bir sayı varsa (ör. `telefon tutucu 30`) onu listelenecek ürün adedi say; yoksa adet **20**.
- Argüman yoksa **AskUserQuestion** ile sor ve cevabı bekle:
  - Soru: "Hepsiburada'da hangi ürünü aramak istiyorsunuz? Sonuçlar 'Çok değerlendirilenler'e göre sıralanacak."
  - Başlık: `Ürün`
  - Seçenekler (kullanıcı "Other" ile istediğini yazabilir): `telefon tutucu`, `kablosuz kulaklık`, `powerbank`
- Bu adımdan sonra kullanıcıya başka soru sorma; aşağıdaki adımları kesintisiz uygula.

## Adım 2 – Arama + sıralama (Playwright MCP)

Araçlar `mcp__playwright__*` (proje `.mcp.json` içindeki `playwright` sunucusu). Araçlar yüklü değilse önce
`ToolSearch` ile `select:mcp__playwright__browser_navigate,mcp__playwright__browser_snapshot,mcp__playwright__browser_evaluate,mcp__playwright__browser_click,mcp__playwright__browser_type,mcp__playwright__browser_wait_for` yükle.

### 2a – Hızlı yol: doğrudan sıralı URL

Arama terimini URL-kodla (`encodeURIComponent`, boşluk → `+` olabilir) ve git:

```
https://www.hepsiburada.com/ara?q=<TERIM>&siralama=yorumsayisi
```

`siralama=yorumsayisi` = "Çok değerlendirilenler". (Diğer değerler bilgi için: `coksatan` Çok satanlar, `artanfiyat` En düşük fiyat, `azalanfiyat` En yüksek fiyat, `degerlendirmepuani` Yüksek puanlılar, `enyeni` Yeni eklenenler, `indirimorani` İndirim oranı.)

Sayfa yüklenince çerez/izin penceresi çıkarsa "Kabul Et" / "Reddet" ile kapat.

**Doğrula:** `browser_evaluate` ile şunu çalıştır:

```js
() => {
  const u = new URL(location.href);
  const t = document.body.innerText;
  return { url: location.href, siralama: u.searchParams.get('siralama'),
           etiketVar: /Çok değerlendirilen/i.test(t) };
}
```

`siralama` hâlâ `yorumsayisi` ise ve sayfada ürün kartları varsa 2b'yi atla, Adım 3'e geç. Site parametreyi değiştirmiş, yönlendirme yapmış ya da sıralamayı uygulamamışsa 2b'ye geç.

### 2b – Yedek yol: ekran kaydındaki gibi arayüzden tıkla

1. `https://www.hepsiburada.com/` adresine git, çerez penceresini kapat.
2. `browser_snapshot` al; arama kutusunu ("Ürün, kategori veya marka ara" benzeri `searchbox`/`combobox`) bul, `browser_type` ile terimi yaz, `submit: true`.
3. Sonuç sayfasında `browser_snapshot` al. Sıralama kontrolünü bul: masaüstünde "Önerilen sıralama" yazan açılır menü / düğme, mobil görünümde ⇅ ikonlu "Sıralama" düğmesi. Tıkla.
4. Açılan listede **"Çok değerlendirilenler"** seçeneğine tıkla.
5. `browser_wait_for` ile ürün listesinin yenilenmesini bekle (ör. 2 sn) ve URL'de `siralama=` olduğunu kontrol et.

## Adım 3 – Ürünleri çıkar

`browser_evaluate` ile aşağıdaki fonksiyonu çalıştır (aynı kod `scripts/hb_cok_degerlendirilen.js` içinde `extractProducts` olarak da var). Hepsiburada sınıf adları değişken olduğu için ürün bağlantılarını (`-p-` / `-pm-` içeren href) ve kart metnindeki kalıpları kullanır:

```js
() => {
  const seen = new Set(); const out = [];
  const links = [...document.querySelectorAll('a[href]')]
    .filter(a => /-p(m)?-[A-Z0-9]{6,}/i.test(a.getAttribute('href') || ''));
  for (const a of links) {
    const href = a.href.split('?')[0];
    if (seen.has(href)) continue;
    let card = a;
    for (let i = 0; i < 6 && card.parentElement; i++) {
      if (/TL/.test(card.innerText) && card.innerText.length > 40) break;
      card = card.parentElement;
    }
    const text = card.innerText.replace(/ /g, ' ');
    const lines = text.split('\n').map(s => s.trim()).filter(Boolean);
    const name = (a.getAttribute('title') || a.querySelector('[title]')?.getAttribute('title')
      || lines.filter(l => l.length > 15 && !/TL|Kupon|Sepet|Reklam|satan|Kargo/i.test(l))
              .sort((x, y) => y.length - x.length)[0] || '').trim();
    if (!name) continue;
    seen.add(href);
    const rm = text.match(/(\d[.,]\d)\s*\(\s*([\d.]+)\s*\)/);
    const prices = [...text.matchAll(/([\d.]+(?:,\d{1,2})?)\s*TL/g)].map(m => m[1]);
    out.push({
      sira: out.length + 1,
      ad: name,
      puan: rm ? rm[1].replace(',', '.') : null,
      degerlendirme: rm ? Number(rm[2].replace(/\./g, '')) : null,
      fiyat: prices.length ? prices[prices.length - 1] + ' TL' : null,
      reklam: /\bReklam\b/.test(text),
      link: href
    });
  }
  return out;
}
```

- Sonuç boşsa ya da adlar anlamsızsa: `browser_snapshot` al ve ürün kartlarını snapshot metninden kendin oku (ad, "4,7 (7.730)" biçimindeki puan ve değerlendirme sayısı, fiyat).
- İstenen adet ilk sayfada yoksa sayfanın sonuna kaydır (`window.scrollTo(0, document.body.scrollHeight)`), bekle ve tekrar çıkar; ya da URL'ye `&sayfa=2` ekle.
- `reklam: true` olanları (sponsorlu "Reklam" etiketli kartlar) listeden çıkar ya da ayrı işaretle; sıralamanın parçası değiller.

## Adım 4 – Sonucu sun

Kullanıcıya Türkçe, şu biçimde ver:

```
**"<terim>" – Hepsiburada, Çok değerlendirilenler (ilk N)**
Kaynak: <son URL>

| # | Ürün | Puan | Değerlendirme | Fiyat |
|---|------|------|---------------|-------|
| 1 | [Ürün adı](link) | 4,7 | 7.730 | 442,66 TL |
```

- Sırayı sitedeki sırada tut (yeniden sıralama yapma).
- Fiyatlar sayfadaki o anki fiyattır; sepet/kupon indirimi varsa en son (indirimli) gösterilen fiyatı yaz.
- Sonunda tek satırla: "İsterseniz Yüksek puanlılar / Çok satanlar sıralamasını da çıkarabilirim."
- İş bitince `browser_close` ile tarayıcıyı kapat.

## Sorun giderme

- `ERR_TUNNEL_CONNECTION_FAILED` / proxy 403: Ortamın ağ ayarlarında `www.hepsiburada.com` izinli değil. Bulut oturumunda ortamın izinli host listesine `www.hepsiburada.com` (gerekirse `hepsiburada.com`) eklenmeli; kullanıcıya bunu söyle.
- Sayfa başlığı **"Hepsiburada | Güvenlik"**, HTTP 403 ya da `HBBlockandCaptcha` iframe'i: Hepsiburada'nın bot koruması IP'yi engelliyor (bulut/veri merkezi IP'lerinde olur). Captcha'yı aşmaya çalışma, başka siteye geçme. Kullanıcıya skill'i kendi bilgisayarında (Claude masaüstü / yerel Claude Code ile Playwright MCP) ya da Claude in Chrome ile çalıştırmasını söyle; ev/ofis bağlantısında site normal açılır.
- MCP yoksa: `node .claude/skills/hepsiburada-cok-degerlendirilen/scripts/hb_cok_degerlendirilen.js "telefon tutucu" 20` aynı akışı Playwright (Node) ile çalıştırır ve JSON basar (`npm i playwright` gerekir).

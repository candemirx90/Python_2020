---
name: hepsiburada-cok-degerlendirilen
description: "Hepsiburada'da kullanıcının verdiği ürünü arar (ör. 'telefon tutucu') ve sonuçları 'Çok değerlendirilenler' sıralamasıyla listeler; en çok yorum alan ürünleri ad, puan, değerlendirme sayısı, fiyat ve bağlantıyla tablo olarak verir; ardından ilk 5 ürünün linklerini paylaşıp ürün sayfalarındaki özelliklerini tabloda kıyaslar. Hepsiburada'da en çok değerlendirilen / en çok yorum alan ürünleri bulma, 'çok değerlendirilenlere göre sırala' istekleri için kullan."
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
5. **İlk 5 ürünün linkleri paylaşılır ve ürün özellikleri tablo halinde kıyaslanır.**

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

## Adım 4 – İlk 5 ürünün özelliklerini topla

Adım 3 listesinden **reklam olmayan ilk 5 ürünü** al (sitedeki sırayla). Her biri için sırayla:

1. `browser_navigate` ile ürünün `link` adresine git (çerez penceresi çıkarsa kapat).
2. `browser_evaluate` ile aşağıdaki fonksiyonu çalıştır (aynı kod `scripts/hb_cok_degerlendirilen.js` içinde `extractSpecs` olarak da var). Önce sayfadaki JSON-LD `Product` verisini, sonra "Ürün özellikleri" bölümündeki tablo / ad-değer satırlarını okur:

```js
() => {
  const clean = s => (s || '').replace(/\s+/g, ' ').trim();
  const out = { url: location.href.split('?')[0], ad: clean(document.querySelector('h1')?.innerText),
                marka: null, fiyat: null, puan: null, degerlendirme: null, satici: null, ozellikler: {} };
  for (const sc of document.querySelectorAll('script[type="application/ld+json"]')) {
    let data; try { data = JSON.parse(sc.textContent); } catch { continue; }
    for (const d of [].concat(data['@graph'] || data)) {
      if (!d || !/Product/i.test(d['@type'])) continue;
      out.ad = out.ad || clean(d.name);
      out.marka = clean(d.brand?.name || d.brand) || out.marka;
      const of = [].concat(d.offers || [])[0];
      if (of?.price) out.fiyat = `${of.price} ${of.priceCurrency || 'TRY'}`;
      if (of?.seller?.name) out.satici = clean(of.seller.name);
      if (d.aggregateRating) { out.puan = d.aggregateRating.ratingValue;
        out.degerlendirme = Number(d.aggregateRating.reviewCount || d.aggregateRating.ratingCount) || null; }
      for (const ap of [].concat(d.additionalProperty || []))
        if (ap?.name && ap?.value != null) out.ozellikler[clean(ap.name)] = clean(String(ap.value));
    }
  }
  const add = (k, v) => { k = clean(k).replace(/:$/, ''); v = clean(v);
    if (k && v && k.length <= 50 && v.length <= 200 && k !== v && !(k in out.ozellikler)) out.ozellikler[k] = v; };
  document.querySelectorAll('table tr').forEach(tr => {
    const c = tr.querySelectorAll('th,td'); if (c.length === 2) add(c[0].innerText, c[1].innerText); });
  document.querySelectorAll('dt').forEach(dt => { const dd = dt.nextElementSibling;
    if (dd?.tagName === 'DD') add(dt.innerText, dd.innerText); });
  const head = [...document.querySelectorAll('h2,h3,h4,button,span,div')]
    .find(e => e.children.length <= 1 && /^ürün özellikleri$/i.test(clean(e.innerText)));
  if (head) {
    let sec = head.parentElement;
    for (let i = 0; i < 4 && sec.parentElement && sec.innerText.length < 150; i++) sec = sec.parentElement;
    sec.querySelectorAll('*').forEach(el => {
      if (el.children.length !== 2 || /^(TABLE|THEAD|TBODY|TR|DL)$/.test(el.tagName)) return;
      const [a, b] = el.children;
      if (!/[\n\t]/.test(a.innerText + b.innerText)) add(a.innerText, b.innerText);
    });
  }
  const t = document.body.innerText;
  if (!out.satici) out.satici = clean(t.match(/Satıcı\s*:?\s*\n?\s*([^\n]+)/)?.[1]) || null;
  if (!out.puan) { const m = t.match(/(\d[.,]\d)\s*\n?\s*\(?\s*([\d.]+)\s*(?:değerlendirme|\))/i);
    if (m) { out.puan = m[1].replace(',', '.'); out.degerlendirme = Number(m[2].replace(/\./g, '')); } }
  return out;
}
```

3. `ozellikler` boşsa ya da 3'ten azsa: sayfada **"Ürün özellikleri"** sekmesine/bağlantısına tıkla (`browser_snapshot` ile bul), 1–2 sn bekle ve fonksiyonu tekrar çalıştır. Hâlâ boşsa `browser_snapshot` al ve özellikleri (ve gerekirse "Ürün açıklaması"ndaki madde işaretli bilgileri) snapshot metninden kendin oku.
4. Fiyat, puan, değerlendirme sayısı sayfadan gelmezse Adım 3 listesindeki değerleri kullan.

Bir ürün sayfası açılmazsa (hata, güvenlik sayfası) o ürünü tabloda "sayfa açılamadı" diye işaretle ve sıradakine geç; 5'i tamamlamak için listeden 6. ürünü alma.

## Adım 5 – Sonucu sun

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

Ardından ilk 5 ürünün linklerini ve kıyas tablosunu ver:

```
### İlk 5 ürün – linkler
1. [Ürün adı](link)
2. ...

### Özellik karşılaştırması
| Özellik | 1. <kısa ad> | 2. <kısa ad> | 3. <kısa ad> | 4. <kısa ad> | 5. <kısa ad> |
|---|---|---|---|---|---|
| Fiyat | 442,66 TL | ... |
| Puan (değerlendirme) | 4,7 (7.730) | ... |
| Marka | Spigen | ... |
| Satıcı | ... |
| Montaj yeri | Havalandırma | ... |
| Tutma şekli | Manyetik | ... |
| ... | | |
```

- Sütunlar ürünler (sitedeki sırayla), satırlar özellikler. Sütun başlığında ürün adını marka + 2–3 kelimeye kısalt; tam ad ve link yukarıdaki listede.
- İlk satırlar her zaman: Fiyat, Puan (değerlendirme), Marka, Satıcı. Sonra **en az 2 üründe bulunan** özellikleri ekle; anlamı aynı olan anahtarları birleştir (ör. "Renk" / "Ürün Rengi"). Sadece tek üründe olan ama kıyas için önemli bilgileri (ör. kablosuz şarj, uyumlu telefon boyutu) de ekleyebilirsin. Bilgi yoksa `—` yaz. Tabloyu en fazla ~15 satırda tut.
- Değerleri sayfada yazdığı gibi kullan; uydurma ya da tahmin etme.
- Tablodan sonra 3–5 maddelik kısa özet yaz: en uygun fiyatlı, en yüksek puanlı, en çok değerlendirilen ürün ve öne çıkan farklar (montaj tipi, malzeme, uyumluluk vb.).
- Sonunda tek satırla: "İsterseniz Yüksek puanlılar / Çok satanlar sıralamasını da çıkarabilirim."
- İş bitince `browser_close` ile tarayıcıyı kapat.

## Sorun giderme

- `ERR_TUNNEL_CONNECTION_FAILED` / proxy 403: Ortamın ağ ayarlarında `www.hepsiburada.com` izinli değil. Bulut oturumunda ortamın izinli host listesine `www.hepsiburada.com` (gerekirse `hepsiburada.com`) eklenmeli; kullanıcıya bunu söyle.
- Sayfa başlığı **"Hepsiburada | Güvenlik"**, HTTP 403 ya da `HBBlockandCaptcha` iframe'i: Hepsiburada'nın bot koruması IP'yi engelliyor (bulut/veri merkezi IP'lerinde olur). Captcha'yı aşmaya çalışma, başka siteye geçme. Kullanıcıya skill'i kendi bilgisayarında (Claude masaüstü / yerel Claude Code ile Playwright MCP) ya da Claude in Chrome ile çalıştırmasını söyle; ev/ofis bağlantısında site normal açılır.
- MCP yoksa: `node .claude/skills/hepsiburada-cok-degerlendirilen/scripts/hb_cok_degerlendirilen.js "telefon tutucu" 20` aynı akışı Playwright (Node) ile çalıştırır ve JSON basar: `urunler` listesi ve ilk 5 ürünün özelliklerini içeren `karsilastirma` (`npm i playwright` gerekir; kıyaslanacak ürün sayısı 3. argümanla değişir, `0` kıyası kapatır).

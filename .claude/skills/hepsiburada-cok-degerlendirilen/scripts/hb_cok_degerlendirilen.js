#!/usr/bin/env node
// Hepsiburada: aranan ürünü "Çok değerlendirilenler" sıralamasıyla listeler.
// ve ilk N ürünün (varsayılan 5) sayfasından özelliklerini toplayıp kıyas için döner.
// Kullanım: node hb_cok_degerlendirilen.js "telefon tutucu" [adet=20] [kiyas=5]
// Playwright MCP olmadan aynı akışı çalıştırmak için yedek betik.

const { chromium } = require('playwright');

const SORT = 'yorumsayisi'; // "Çok değerlendirilenler"

// Tarayıcı içinde çalışır; SKILL.md'deki browser_evaluate fonksiyonuyla aynı.
function extractProducts() {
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
      link: href,
    });
  }
  return out;
}

// Ürün sayfasında çalışır; SKILL.md Adım 4'teki browser_evaluate fonksiyonuyla aynı.
function extractSpecs() {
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

async function dismissCookies(page) {
  for (const label of ['Kabul Et', 'Tümünü Kabul Et', 'Reddet']) {
    const btn = page.getByRole('button', { name: label }).first();
    if (await btn.isVisible().catch(() => false)) { await btn.click().catch(() => {}); return; }
  }
}

async function sortViaUi(page, term) {
  // Ekran kaydındaki elle akış: ara -> Sıralama -> Çok değerlendirilenler
  await page.goto('https://www.hepsiburada.com/', { waitUntil: 'domcontentloaded' });
  await dismissCookies(page);
  const box = page.locator('input[type="search"], input[placeholder*="ara" i]').first();
  await box.click();
  await box.fill(term);
  await box.press('Enter');
  await page.waitForLoadState('domcontentloaded');
  await dismissCookies(page);
  const sortBtn = page.getByText(/Önerilen sıralama|Sıralama/i).first();
  await sortBtn.click();
  await page.getByText(/Çok değerlendirilenler/i).first().click();
  await page.waitForTimeout(2500);
}

(async () => {
  const term = process.argv[2];
  const limit = Number(process.argv[3] || 20);
  const compareN = Number(process.argv[4] ?? 5);
  if (!term) {
    console.error('Kullanım: node hb_cok_degerlendirilen.js "<ürün>" [adet]');
    process.exit(2);
  }
  const browser = await chromium.launch();
  const page = await browser.newPage({ locale: 'tr-TR', viewport: { width: 1366, height: 900 } });
  try {
    const url = `https://www.hepsiburada.com/ara?q=${encodeURIComponent(term)}&siralama=${SORT}`;
    await page.goto(url, { waitUntil: 'domcontentloaded' });
    await dismissCookies(page);
    await page.waitForTimeout(2000);

    if (new URL(page.url()).searchParams.get('siralama') !== SORT) {
      await sortViaUi(page, term);
    }

    let products = [];
    for (let pageNo = 1; pageNo <= 5; pageNo++) {
      if (pageNo > 1) {
        const u = new URL(page.url());
        u.searchParams.set('sayfa', String(pageNo));
        await page.goto(u.href, { waitUntil: 'domcontentloaded' });
        await page.waitForTimeout(1500);
      }
      await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
      await page.waitForTimeout(1000);
      const batch = (await page.evaluate(extractProducts)).filter(p => !p.reklam);
      const known = new Set(products.map(p => p.link));
      const fresh = batch.filter(p => !known.has(p.link));
      if (!fresh.length) break;
      products.push(...fresh);
      if (products.length >= limit) break;
    }
    products = products.slice(0, limit).map((p, i) => ({ ...p, sira: i + 1 }));
    const listUrl = page.url();

    const karsilastirma = [];
    for (const p of products.slice(0, compareN)) {
      try {
        await page.goto(p.link, { waitUntil: 'domcontentloaded' });
        await dismissCookies(page);
        await page.waitForTimeout(1500);
        let spec = await page.evaluate(extractSpecs);
        if (Object.keys(spec.ozellikler).length < 3) {
          const tab = page.getByText(/^Ürün özellikleri$/i).first();
          if (await tab.isVisible().catch(() => false)) {
            await tab.click().catch(() => {});
            await page.waitForTimeout(1500);
            spec = await page.evaluate(extractSpecs);
          }
        }
        karsilastirma.push({
          sira: p.sira, link: p.link, ...spec,
          ad: spec.ad || p.ad, fiyat: p.fiyat || spec.fiyat,
          puan: spec.puan ?? p.puan, degerlendirme: spec.degerlendirme ?? p.degerlendirme,
        });
      } catch (e) {
        karsilastirma.push({ sira: p.sira, link: p.link, ad: p.ad, hata: 'sayfa açılamadı: ' + e.message });
      }
    }
    console.log(JSON.stringify({ terim: term, siralama: 'Çok değerlendirilenler', url: listUrl,
                                 urunler: products, karsilastirma }, null, 2));
  } finally {
    await browser.close();
  }
})().catch(err => { console.error(err.message); process.exit(1); });

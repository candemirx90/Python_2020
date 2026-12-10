#!/usr/bin/env node
// Hepsiburada: aranan ürünü "Çok değerlendirilenler" sıralamasıyla listeler.
// Kullanım: node hb_cok_degerlendirilen.js "telefon tutucu" [adet=20]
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
    console.log(JSON.stringify({ terim: term, siralama: 'Çok değerlendirilenler', url: page.url(), urunler: products }, null, 2));
  } finally {
    await browser.close();
  }
})().catch(err => { console.error(err.message); process.exit(1); });

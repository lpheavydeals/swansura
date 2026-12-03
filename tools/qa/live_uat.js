// Live-site UAT: buttons + journeys at one width. node uat.js 1366|390 outdir
// Writes nothing to the store except a test cart (cleared). Never submits contact / newsletter / draw / back-in-stock forms, never pays.
const { chromium } = require('playwright');
const [W, OUT] = [+process.argv[2], process.argv[3]];
const B = 'https://www.swansura.com';
const PDP = '/products/lattafa-khamrah-qahwa-eau-de-parfum-100ml';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: W, height: 900 }, userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36' });
  await ctx.route(/\.(mp4|woff2?)(\?|$)/i, r => r.abort());
  const p = await ctx.newPage();
  const res = []; const errs = [];
  const ok = (n, v, x = '') => { const l = `${v ? 'PASS' : 'FAIL'} ${W} ${n} ${x}`; res.push(l); console.log(l); };
  p.on('pageerror', e => errs.push(`${p.url().replace(B, '')}: ${e.message.slice(0, 140)}`));
  const go = async u => { for (let t = 0; t < 4; t++) { const r = await p.goto(B + u, { waitUntil: 'load', timeout: 60000 }).catch(e => null); if (r && r.status() !== 429 && !(await p.title()).includes('Just a moment')) break; console.error('bot check on', u, '- waiting 90 s'); await p.waitForTimeout(90000); }
    await p.addStyleTag({ content: '#shopify-pc__banner,#shopify-pc__banner__dialog{display:none!important}' }).catch(() => {}); await p.waitForTimeout(1200); };
  const T = async (name, fn) => { try { await fn(); } catch (e) { ok(name, false, 'ERROR ' + e.message.split('\n')[0].slice(0, 120)); } };
  const clear = () => p.evaluate(() => fetch('/cart/clear.js', { method: 'POST' }));
  const shot = n => p.screenshot({ path: `${OUT}/${W}_${n}.png` }).catch(() => {});
  const esc = () => p.keyboard.press('Escape');

  // HOME
  await go('/'); await clear();
  await T('home loads + one H1', async () => ok('home loads + one H1', (await p.locator('h1').count()) === 1));
  await T('announcement bar', async () => ok('announcement bar', await p.locator('.announce, .ann, [class*="announce"]').first().isVisible()));
  if (W >= 900) await T('mega menu', async () => { const it = p.locator('nav.main .item').first(); await it.hover(); await p.waitForTimeout(500); ok('mega menu opens on hover', await it.locator('.mega').isVisible()); await shot('mega'); await p.mouse.move(5, 600); });
  else await T('burger drawer', async () => { await p.click('#burger'); await p.waitForTimeout(600); ok('burger opens drawer', await p.locator('#layer .drawer-nav').count() > 0); await shot('drawer'); await esc(); await p.waitForTimeout(300); });
  await T('search overlay', async () => { await p.click('#openSearch'); await p.fill('#q', 'oud'); await p.waitForSelector('#qres .p-card', { timeout: 15000 }); const n = await p.locator('#qres .p-card').count(); ok('search overlay results', n > 0, `cards=${n}`); await shot('search'); await esc(); await p.waitForTimeout(300); });
  await T('wishlist heart', async () => { await p.locator('.p-card .heart').first().click(); await p.waitForTimeout(400); ok('card heart -> wishlist count', (await p.textContent('#wishCount')).trim() === '1'); });
  await T('card add', async () => { await p.locator('.p-card .add').first().click(); await p.waitForTimeout(2500);
    const cnt = (await p.textContent('#bagCount')).trim(); ok('card Add -> bag count', +cnt >= 1, cnt);
    if (W >= 900) { ok('desktop bag drawer opens', await p.locator('#layer .bag .line').count() > 0); await shot('bagdrawer');
      await p.locator('#layer [data-bq]').filter({ hasText: '+' }).first().click(); await p.waitForTimeout(1800); ok('drawer qty +', +(await p.locator('#layer .bag .qty span').first().textContent()) >= 2);
      ok('drawer Checkout + View bag buttons', (await p.locator('#layer .bag a[href*="checkout"], #layer .bag [href="/checkout"], #layer .bag button:has-text("Checkout")').count()) > 0 && (await p.locator('#layer .bag a[href="/cart"]').count()) > 0);
      await p.locator('#layer .rm').first().click(); await p.waitForTimeout(1800); ok('drawer remove', await p.locator('#layer .bag-empty').count() > 0); await esc(); }
    else { ok('phone added-bar shows', await p.locator('#addedBar').isVisible()); await shot('addedbar'); ok('added-bar View bag link', (await p.locator('#addedBar a[href="/cart"]').count()) > 0); }
  });
  await clear();
  await T('beauty advisor', async () => { await p.click('#chatBtn'); await p.waitForTimeout(600); ok('Beauty Advisor opens', await p.locator('#chatPanel').isVisible());
    await p.locator('#chatPanel .as-chip', { hasText: 'Haircare' }).first().click(); await p.waitForTimeout(800);
    for (let i = 0; i < 4 && !(await p.locator('#chatPanel .as-card').count()); i++) { const c = p.locator('#chatPanel .as-chips').last().locator('.as-chip').first(); if (!(await c.count())) break; await c.click(); await p.waitForTimeout(2500); }
    const n = await p.locator('#chatPanel .as-card').count(); ok('Beauty Advisor haircare flow -> products', n > 0, `cards=${n}`); await shot('advisor');
    if (n) { await p.locator('#chatPanel .as-add').first().click(); await p.waitForTimeout(4000); ok('Beauty Advisor Add -> bag', +(await p.textContent('#bagCount')).trim() >= 1); }
    await p.fill('#asQ', 'delivery'); await p.press('#asQ', 'Enter'); await p.waitForTimeout(1500); ok('Beauty Advisor typed question answered', /£1\.99|delivery/i.test(await p.locator('#asLog').innerText()));
    await p.locator('[data-chatclose]').first().click().catch(() => esc()); await p.waitForTimeout(300); });
  await clear();
  await T('footer', async () => { const n = await p.locator('footer a[href]').count(); ok('footer links present', n > 20, `links=${n}`); ok('footer payment logos', (await p.locator('footer svg, footer img').count()) > 5); ok('newsletter form present (not submitted)', await p.locator('form[action*="contact"] input[type=email]').count() > 0); });

  // COLLECTION
  await go('/collections/fragrance');
  await T('collection', async () => { const c0 = Number(await p.textContent('#count'));
    if (W < 900) { await p.click('#ftoggle'); await p.waitForTimeout(500); }
    await p.locator('#filters input[type="checkbox"]').first().check({ force: true }); await p.waitForTimeout(800);
    const c1 = Number(await p.textContent('#count')); ok('filter narrows results', c1 > 0 && c1 < c0, `${c0} -> ${c1}`); await shot('filters');
    await p.locator('#filters input[type="checkbox"]').first().uncheck({ force: true }); await p.waitForTimeout(500); if (W < 900) await esc();
    await p.selectOption('#sort', 'low'); await p.waitForTimeout(800);
    const pr = await p.$$eval('#sw-pool .p-card:not([hidden]) .p-price, #results .p-card:not([hidden]) .p-price', a => a.slice(0, 6).map(x => +x.textContent.replace(/[^0-9.]/g, '').slice(0, 6)));
    ok('sort low-high', pr.length > 2 && pr.every((x, i) => !i || x >= pr[i - 1] - 0.01), JSON.stringify(pr));
    await p.selectOption('#sort', 'feat');
    const v0 = await p.locator('.p-card:visible').count(); await p.click('#loadMore'); await p.waitForTimeout(1500); const v1 = await p.locator('.p-card:visible').count(); ok('Load more', v1 > v0, `${v0} -> ${v1}`); });
  await T('brand share', async () => { await go('/collections/vilvah'); ok('VD10 strip on Vilvah page', await p.locator('.vd10, [class*="vd10"]').first().isVisible()); const sh = p.locator('[data-share]').first(); if (W >= 900) { await sh.click(); await p.waitForTimeout(400); ok('brand share menu', await p.locator('.sharemenu').isVisible()); await esc(); } else ok('brand share button present', await sh.count() > 0); });

  // PDP
  await go(PDP);
  await T('pdp', async () => { ok('PDP price shown', /£\d/.test(await p.textContent('#pdpPrice')));
    const th = p.locator('.thumbs button'); if (await th.count() > 1) { const s0 = await p.getAttribute('#mainImg img', 'src'); await th.nth(1).click(); await p.waitForTimeout(300); ok('gallery thumb switches photo', s0 !== await p.getAttribute('#mainImg img', 'src')); }
    const acc = p.locator('details summary'); const na = await acc.count(); let opened = 0; for (let i = 0; i < Math.min(na, 4); i++) { await acc.nth(i).click(); await p.waitForTimeout(150); if (await acc.nth(i).evaluate(s => s.parentElement.open)) opened++; } ok('accordions open', opened > 0, `${opened}/${Math.min(na, 4)}`);
    const q = p.locator('[data-q="+"], .qty button:has-text("+")').first(); if (await q.count()) { await q.click(); ok('qty +', (await p.inputValue('#qty').catch(async () => await p.textContent('#qty'))).trim() === '2'); }
    await p.locator('[data-addq]').first().click(); await p.waitForTimeout(2500); ok('PDP Add to bag', +(await p.textContent('#bagCount')).trim() >= 1); await esc();
    await p.locator('[data-wish]').first().click(); await p.waitForTimeout(300); ok('PDP wishlist heart', +(await p.textContent('#wishCount')).trim() >= 1);
    if (W >= 900) { await p.locator('[data-share]').first().click(); await p.waitForTimeout(400); ok('PDP share menu', await p.locator('.sharemenu').isVisible()); await esc(); }
    if (W < 900) { await p.mouse.wheel(0, 1500); await p.waitForTimeout(600); ok('phone sticky Add bar', await p.locator('#stickybar').isVisible()); }
    const fbt = p.locator('[data-addall]'); ok('Frequently bought together / Complete the ritual present', (await fbt.count()) > 0 || (await p.locator('.ritual, .ctr').count()) > 0);
    await p.locator('[data-review]').first().click().catch(() => {}); await p.waitForTimeout(2500); ok('Write a review opens Judge.me form', await p.getByText('How would you rate this product').first().isVisible().catch(() => false)); await shot('review'); });
  await T('buy it now', async () => { await clear(); await go(PDP); await Promise.all([p.waitForURL(/checkout/, { timeout: 30000 }).catch(() => {}), p.locator('[data-buynow]').first().click()]); ok('Buy it now -> Shopify checkout', /checkout/.test(p.url()), p.url().slice(0, 50)); await shot('checkout_buynow'); });
  await clear();
  await T('back in stock', async () => { await go('/products/versace-yellow-diamond-eau-de-toilette-90ml');
    const bi = p.locator('[data-backinstock]').first(); if (await bi.count()) { await bi.click(); await p.waitForTimeout(500); ok('Notify me opens back-in-stock form (not submitted)', await p.locator('.bis input[type=email]').isVisible()); await shot('bis'); await esc(); } else ok('sold-out product for Notify test', true, 'skipped: product in stock'); });

  // CART + CODES + CHECKOUT
  await T('cart', async () => { await go(PDP); await p.evaluate(async () => { const r = await fetch(location.pathname + '.js').then(r => r.json()); await fetch('/cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ id: r.variants[0].id, quantity: 3 }) }); });
    await go('/cart'); await p.waitForTimeout(1500); ok('bag page shows line', await p.locator('#bagPage .line').count() === 1); ok('bag page delivery options box', /Two-day|Next-day/.test(await p.locator('#bagPage').innerText()));
    await p.fill('#bagCode', 'SAVE5'); await p.locator('.bagcode button[type=submit]').click(); await p.waitForTimeout(3000); const t = await p.locator('#bagPage').innerText(); ok('SAVE5 applies over £70', /SAVE5/.test(t) && /−£5\.00|-£5\.00/.test(t)); await shot('cart_save5');
    const rm = p.locator('[data-code-rm]').first(); if (await rm.count()) { await rm.click(); await p.waitForTimeout(2500); ok('code remove', !(await p.locator('[data-code-rm]').count())); }
    await p.fill('#bagCode', 'NOTACODE1'); await p.locator('.bagcode button[type=submit]').click(); await p.waitForTimeout(2500); ok('bad code message', /not|invalid|couldn|isn/i.test(await p.locator('.bagcode').innerText()));
    const rmc = p.locator('[data-code-rm]').first(); if (await rmc.count()) { await rmc.click(); await p.waitForTimeout(2000); }
    await Promise.all([p.waitForURL(/checkout/, { timeout: 30000 }).catch(() => {}), p.click('#checkoutBtn')]); ok('bag Checkout -> Shopify checkout', /checkout/.test(p.url())); await p.waitForTimeout(4000); await shot('checkout');
    ok('checkout page renders (email/contact field)', await p.locator('input[type=email], input#email, input[name=email]').first().isVisible().catch(() => false)); });
  await go('/cart'); await clear();
  await T('VD10 link', async () => { await go('/discount/VD10?redirect=/collections/vilvah'); const c = await ctx.cookies(); ok('/discount/VD10 sets discount cookie', c.some(x => x.name === 'discount_code' && /VD10/i.test(x.value)), p.url().replace(B, '')); });

  // SEARCH PAGE + PAGER
  await T('search page', async () => { await go('/search?q=perfume&options%5Bunavailable_products%5D=last'); const n = await p.locator('.p-card').count(); ok('search page results', n > 0, `cards=${n}`); const nx = p.locator('nav.pager a').last(); await nx.click(); await p.waitForLoadState('load'); ok('pager next page', /page=2/.test(p.url())); await shot('search_p2'); });
  // JOURNAL
  await T('journal', async () => { await go('/blogs/journal'); ok('journal list cards', await p.locator('a[href*="/blogs/journal/"]').count() > 10); await go('/blogs/journal/oud-perfume-guide'); const g = p.locator('[data-gshop]'); ok('guide Shop button present', await g.count() > 0); await g.click(); await p.waitForTimeout(1500); const top = await p.evaluate(() => document.getElementById('shop-story').getBoundingClientRect().top); ok('Shop now scrolls to cards', top > 50 && top < 200, `top=${Math.round(top)}`); });
  // WISHLIST PAGE + OTHER PAGES
  await T('wishlist page', async () => { await go('/pages/wishlist'); await p.waitForTimeout(2000); ok('wishlist page lists saved', await p.locator('.p-card').count() > 0); });
  await T('rituals', async () => { await go('/pages/rituals'); ok('routines page has add buttons', await p.locator('button, a.btn').count() > 5); });
  await T('contact', async () => { await go('/pages/contact'); ok('contact form present (not submitted)', await p.locator('form[action*="contact"] textarea, form#ContactForm textarea, form textarea').count() > 0); ok('WhatsApp link', await p.locator('a[href*="wa.me"], a[href*="whatsapp"]').count() > 0); });
  await T('404', async () => { await go('/products/does-not-exist-xyz'); ok('404 page has search / links', await p.locator('a[href="/"], a[href^="/collections"]').count() > 0); });
  await T('account', async () => { await go('/account/login'); ok('account login page reachable', !/Page not found/i.test(await p.title()), p.url().replace(B, '').slice(0, 60)); });
  ok('no JS errors on any page', errs.length === 0, errs.slice(0, 5).join(' || '));
  await clear().catch(() => {});
  require('fs').writeFileSync(`${OUT}/res_${W}.txt`, res.join('\n') + '\n\nJS errors:\n' + errs.join('\n'));
  console.log(`done ${W}: ${res.filter(l => l.startsWith('PASS')).length} pass, ${res.filter(l => l.startsWith('FAIL')).length} fail`); await b.close();
})();

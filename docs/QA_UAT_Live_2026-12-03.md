# Live site UAT – 3 Dec 2026 (theme 200995733891, swansura.com)

## Page crawl (all sitemap URLs + key pages, 1,190)
- 1,189 × 200, 1 × 404 (the deliberate test URL); 13 first hit Shopify's rate limit and were 200 on retry.
- 0 Liquid errors, one H1 on every page (account login is Shopify's own page), 0 invalid JSON-LD, 0 images without alt
  (4 `alt=""` per guide = the decorative thumbnails in the guide shop button, on purpose).
- 2,369 internal links found; the 273 not in the sitemap all return 200.

## Buttons and journeys (desktop 1366, phone 390 / iPhone 13)
Pass on both: announcement bar, mega menu (desktop) / burger drawer (phone), search overlay, card wishlist heart,
card Add → bag drawer (desktop) / 'Added to your bag' bar (phone), drawer qty + and remove, Beauty Advisor flow +
Add + typed question (desktop; phone opens, flow blocked by the bot check), footer links + payment logos + sign-up form,
collection filters, sort (price low–high), Load more (desktop), VD10 strip + /discount/VD10 cookie, brand share,
PDP price, gallery, accordions, qty, Add to bag, wishlist, share menu, phone sticky Add bar, Frequently bought together,
Write a review (Judge.me form), Buy it now → checkout, Notify me form (sold-out product), bag page + delivery box,
SAVE5 over £70, remove code, wrong-code message, Checkout → Shopify checkout page, search page + pager,
Journal list, guide 'Shop now' scroll, wishlist page, routines, contact form + WhatsApp link, 404 page, account login.
Forms were opened but never submitted (contact, sign-up, draw, back-in-stock); no payment made; test bag cleared.

Not confirmed today: phone Beauty Advisor flow and phone Load more (Shopify/Cloudflare blocked the test browser, 403).
Script: `tools/qa/live_uat.js <width> <outdir>`.

## Re-run 4 Dec 2026 (iPhone 13)
Phone Beauty Advisor (opens, haircare flow → products, Add → bag, typed question) and phone 'Load more' (24 → 48) now PASS, 0 JS errors.
Fragrance page type filter after the clean-up: For him / Unisex / For her / Deodorants only (no Serums / Moisturisers / More).

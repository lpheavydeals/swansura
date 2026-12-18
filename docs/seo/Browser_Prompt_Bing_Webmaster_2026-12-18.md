# Browser prompt: Bing Webmaster Tools for swansura.com (18 Dec 2026)

Replaces the 25 Nov prompt (never run). Why: ChatGPT search and Microsoft Copilot lean on Bing's
index; ChatGPT is Swansura's biggest order source and Bing sent 2 orders in early December. The site
has no Bing verification yet (no msvalidate.01 tag). Free; about 10–15 minutes.

Run it in Claude in Chrome (or do the steps by hand) while signed in to Google as **info@swansura.com**
(the Search Console owner). All 20 URLs below were checked live on 18 Dec 2026 (all 200).

```
Set up Bing Webmaster Tools for https://www.swansura.com. Do not pay for anything, do not change DNS, do not install apps, do not sign up for Microsoft Advertising or Microsoft Merchant Center, and do not accept marketing offers.

1. Go to https://www.bing.com/webmasters and sign in with the Google account info@swansura.com ("Sign in with Google").
2. Add the site with "Import your sites from GSC" (Google Search Console). Allow the read-only permission it asks for, select only https://www.swansura.com/ and import. This verifies the site and copies the sitemap.
   - If import is not offered or fails: choose "Add your site manually", enter https://www.swansura.com/ and pick the HTML META TAG method. STOP there and give me the full meta tag (the msvalidate.01 content value). Do not try to edit the Shopify theme.
3. Sitemaps: if https://www.swansura.com/sitemap.xml is not listed, submit it. Tell me its status and the number of URLs discovered.
4. URL Submission: submit these URLs in this order, as many as the daily quota allows, and tell me the quota shown:
   https://www.swansura.com/
   https://www.swansura.com/products/mercedes-benz-club-black-eau-de-parfum-100ml
   https://www.swansura.com/products/arabiyat-prestige-nyla-eau-de-parfum-80ml
   https://www.swansura.com/products/al-haramain-amber-oud-gold-edition-eau-de-parfum-luxury-unisex-fruity-amber-fragrance
   https://www.swansura.com/products/franck-olivier-parisian-oud-collection-privee-le-parfum-100ml
   https://www.swansura.com/products/milk-drops-brightening-serum-40-ml-rice-milk-alpha-arbutin-skin-brightening-treatment-for-dark-spots-uneven-skin-tone
   https://www.swansura.com/collections/fragrance
   https://www.swansura.com/collections/perfume-gift-sets-for-her
   https://www.swansura.com/collections/aftershave-gift-sets-for-him
   https://www.swansura.com/collections/gifts-under-50
   https://www.swansura.com/collections/arabian-perfume
   https://www.swansura.com/collections/franck-olivier
   https://www.swansura.com/collections/armaf
   https://www.swansura.com/collections/mercedes-benz
   https://www.swansura.com/collections/arabiyat-prestige
   https://www.swansura.com/collections/al-haramain
   https://www.swansura.com/collections/vilvah
   https://www.swansura.com/collections/deyga
   https://www.swansura.com/collections/skincare-gift-sets
   https://www.swansura.com/blogs/journal
5. URL Inspection: inspect https://www.swansura.com/products/mercedes-benz-club-black-eau-de-parfum-100ml and tell me whether it is indexed and any issue shown.
6. IndexNow: open the IndexNow page in the left menu. Do not generate keys or change anything; just tell me what it offers.
7. Leave every crawl setting at its default.
8. Report back: verified yes/no and how; sitemap status and URL count; URLs submitted and the quota; the inspection result; any errors or warnings on the dashboard (SEO reports, crawl errors, site scan); any report about Copilot / AI answers / chat citations and what it shows; and whether a Microsoft Merchant Center or Bing Shopping link is offered (do not sign up).
```

After it is done:
- If the agent returns a meta tag instead of importing, Claude adds it to `layout/theme.liquid` on a new
  duplicate of the live theme for the user to publish (same as the Meta and Pinterest tags).
- Bing data appears within a few days. Next options: IndexNow (pings Bing when a product page changes;
  Shopify cannot serve the key file at the site root, so it needs an app or Bing's URL Submission API key)
  and Microsoft Merchant Center (free Bing Shopping + Copilot product listings; needs the Microsoft
  channel app) — both need the user's OK first.

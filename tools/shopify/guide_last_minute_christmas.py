"""Journal guide 'Last-minute Christmas gifts' (user, 10 Dec 2026: 'Write and Publish All').
Why: last two weeks before Christmas; ready-boxed in-stock sets for her, him and skincare, plus how our delivery options work.
Facts = each live description + the shipping policy (docs/policies/shipping_policy_live_2026-10-26.html).
NO PRICES (only the £40 free-delivery line and the under-£25 band); NO order-by dates (client has not given any).
Highborn London / anatomē left out: Shopify Collective products ship on the supplier's own rates.
Usage: python3 tools/shopify/guide_last_minute_christmas.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
A = {
    "title": "Last-minute Christmas gifts: boxed perfume sets, minis and skincare kits",
    "handle": "last-minute-christmas-gifts",
    "tag": "Gift guide",
    "summary": "Ready-boxed gifts for her, for him and for skincare lovers, all in stock at the time of writing, plus how our standard, two-day and next-day delivery work in the run-up to Christmas.",
    "mt": "Last-Minute Christmas Gifts: Sets, Minis & Kits | Swansura",
    "md": "Boxed perfume sets, miniature sets and Vilvah and Deyga skincare kits for last-minute Christmas gifts, with how UK delivery and dispatch work.",
    "pick": {
        "chloe": "chloe-women-s-miniature-perfume-set-4x5ml-nomade-edt-rose-tangerine-edt-chloe-edp-nomade-edp",
        "burberry": "burberry-women-s-miniature-perfume-set-4x5ml-her-london-dream-her-edt-her-edp",
        "flora": "gucci-flora-gorgeous-miniature-perfume-set-3x5ml-gardenia-magnolia-orchid",
        "dgwomen": "dolce-gabbana-women-s-miniature-fragrance-set-devotion-q-blue-jasmine-the-one-light-blue",
        "gres": "gres-cabotine-rose-eau-de-toilette-body-lotion-gift-set-100ml-200ml",
        "paco3": "paco-rabanne-mens-miniature-eau-de-toilette-set-1-million-invictus-phantom-3-x-4ml",
        "dgmen": "dolce-gabbana-men-s-miniature-fragrance-set-devotion-k-edt-k-edp-the-one-light-blue-pour-homme",
        "uomo": "guess-uomo-gift-set-100ml-170g",
        "jaguar": "jaguar-classic-eau-de-toilette-shower-gel-gift-set-100ml-200ml",
        "softlip": "deyga-soft-lip-combo",
        "tinted": "vilvah-tinted-lip-balm-kit",
        "deo": "vilvah-deo-shot-kit-pocket-size-solid-deodorant-bundle-rose-vanilla-lavender-sage-natural-butters-essential-oils-for-day-to-night-freshness",
        "annapoorna": "vilvah-x-annapoorna-gift-box",
        "milkbody": "vilvah-milk-body-kit-goat-milk-body-wash-milk-body-lotion-deep-hydration-skin-softening-nourishment-oat-milk-olive-squalane-coconut-oil-vanilla-scent",
        "hair": "vilvah-goat-milk-hair-kit",
        "glow": "deyga-healthy-glow-kit",
        "kdisc": "korloff-paris-discovery-set-eau-de-parfum-3x10ml",
    },
    "titles": {},
    "shop": ["chloe", "burberry", "paco3", "dgmen", "uomo", "softlip", "milkbody", "gres"],
    "body": """<p>Christmas is close and the list still has gaps. The easiest last-minute gifts are the ones that come ready-boxed: perfume gift sets, miniature sets and skincare kits, so there is nothing to put together. Everything below was in stock when we wrote this, and the last section explains how our delivery works, so you can choose the right option at checkout.</p>

<h2>How delivery works before Christmas</h2>
<p>Every order ships from our London studio. Orders placed before 1pm UK time, Monday to Friday, are usually packed and dispatched the same or the next working day; orders placed later, at the weekend or on a bank holiday go out on the next working day. In the run-up to Christmas, dispatch can take up to 2 extra working days.</p>
<p>After dispatch you choose the speed at checkout:</p>
<ul>
<li><strong>Standard delivery:</strong> 3–4 business days, free on orders over £40.</li>
<li><strong>Two-day delivery:</strong> 2 business days.</li>
<li><strong>Next-day delivery:</strong> the next business day.</li>
</ul>
<p>Business days do not include weekends or bank holidays, and the Scottish Highlands and Islands and Northern Ireland can take 1–2 extra working days. Our <a href="/pages/shipping">delivery page</a> has the full details. The sooner you order, the safer: if time is short, choose two-day or next-day delivery at checkout.</p>

<h2>For her: miniature sets and boxed perfume</h2>
<ul>
<li><strong>[[chloe|Chloé miniature set 4 x 5ml]]</strong>: Nomade Eau de Toilette, Rose Tangerine, Chloé Eau de Parfum and Nomade Eau de Parfum.</li>
<li><strong>[[burberry|Burberry miniature set 4 x 5ml]]</strong>: Her London Dream, Her Eau de Toilette and Her Eau de Parfum.</li>
<li><strong>[[flora|Gucci Flora Gorgeous miniature set 3 x 5ml]]</strong>: Gorgeous Gardenia, Gorgeous Magnolia and Gorgeous Orchid.</li>
<li><strong>[[dgwomen|Dolce &amp; Gabbana women’s miniature set]]</strong>: Devotion, Q, Blue Jasmine, The One and Light Blue.</li>
<li><strong>[[gres|Grès Cabotine Rose gift set]]</strong>: a 100ml eau de toilette (cherry blossom, pear, peony, mimosa, sandalwood, musk) with a 200ml perfumed body lotion.</li>
<li><strong>[[kdisc|Korloff Paris Discovery Set]]</strong>: three 10ml sprays, Miss, Lady and Korlove.</li>
</ul>

<h2>For him: miniatures and boxed aftershave</h2>
<ul>
<li><strong>[[paco3|Paco Rabanne men’s miniature set 3 x 4ml]]</strong>: 1 Million, Invictus and Phantom eaux de toilette.</li>
<li><strong>[[dgmen|Dolce &amp; Gabbana men’s miniature set]]</strong>: Devotion, K Eau de Toilette, K Eau de Parfum, The One and Light Blue Pour Homme.</li>
<li><strong>[[uomo|Guess Uomo gift set]]</strong>: a 100ml eau de toilette (grapefruit, cardamom, lavender, sage, saffron, vetiver), a 170g body spray, a shower gel and a pouch.</li>
<li><strong>[[jaguar|Jaguar Classic gift set]]</strong>: a 100ml eau de toilette (basil, lavender, mandarin, lotus, ginger, sandalwood) and a 200ml shower gel.</li>
</ul>

<h2>Skincare kits: Vilvah and Deyga</h2>
<ul>
<li><strong>[[softlip|Deyga Soft Lip Combo]]</strong>: a Mint Lip Scrub and the Classic Beetroot Lip Balm.</li>
<li><strong>[[tinted|Vilvah Tinted Lip Balm Kit]]</strong>: two tinted lip balms, Cream Bun and Mango Milkshake.</li>
<li><strong>[[annapoorna|Vilvah x Annapoorna Gift Box]]</strong>: Filter Kaapi and Rose Milk lip balms with Annapoorna coffee beans.</li>
<li><strong>[[deo|Vilvah Deo Shot Kit]]</strong>: two pocket-size solid deodorants, Rose &amp; Vanilla and Lavender &amp; Sage.</li>
<li><strong>[[glow|Deyga Healthy Glow Kit]]</strong>: a Rose &amp; Mulethi face pack and a Pure Rose Water Toner.</li>
<li><strong>[[milkbody|Vilvah Milk Body Kit]]</strong>: Goat Milk Body Wash and Milk Body Lotion.</li>
<li><strong>[[hair|Vilvah Goat Milk Hair Kit]]</strong>: Goat Milk Shampoo and Goat Milk Hair Mask.</li>
</ul>
<p>Our <a href="/blogs/journal/skincare-gift-sets-guide">skincare gift sets guide</a> lists what is in every kit.</p>

<h2>Under £25 and stocking fillers</h2>
<p>For a small gift, the Paco Rabanne 3 x 4ml set, the Korloff discovery set, the lip kits, the Deo Shot Kit and the Healthy Glow Kit all cost under £25; see more on our <a href="/collections/gifts-under-25">gifts under £25</a> page. Our <a href="/blogs/journal/stocking-fillers-for-her-under-25">stocking fillers guide</a> has more ideas.</p>

<h2>Good to know</h2>
<ul>
<li>Every product is 100% authentic and ships from the UK.</li>
<li>Combine a few small gifts to pass £40 and standard delivery is free.</li>
<li>Stock moves fast in December. If a product shows <em>Notify me when back</em>, leave your email and we will tell you when it returns.</li>
</ul>
<p>More ideas: <a href="/collections/perfume-gift-sets-for-her">perfume gift sets for her</a>, <a href="/collections/aftershave-gift-sets-for-him">aftershave gift sets for him</a>, <a href="/collections/skincare-gift-sets">skincare gift sets</a>, and our <a href="/blogs/journal/christmas-gift-guide">Christmas gift guide</a>.</p>
""",
    "faq": [
        ["How quickly do you dispatch before Christmas?", "Orders placed before 1pm UK time, Monday to Friday, are usually dispatched the same or the next working day. In the run-up to Christmas, dispatch can take up to 2 extra working days."],
        ["Which delivery options can I choose?", "Standard delivery (3–4 business days, free over £40), two-day delivery (2 business days) and next-day delivery (the next business day), all counted from dispatch. You choose at checkout."],
        ["What is the last day to order for Christmas?", "Add the dispatch time to the delivery time you choose: delivery is counted in business days from dispatch, so weekends and bank holidays do not count. Our delivery page has the full details; if time is short, choose two-day or next-day delivery."],
        ["Are the gift sets genuine?", "Yes. Every product we sell is 100% authentic and ships from the UK."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_last_minute_christmas_2026-12-10.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_last_minute_christmas_2026-12-10.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

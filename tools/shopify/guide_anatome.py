"""Journal guide 'anatomē: the eaux de parfum, pillow sprays, oils and bath salts explained' (user, 5 Dec 2026: 'Write and Publish All').
Why: anatome 880/mo, pillow spray 2,400/mo; 24 anatomē products in stock (Shopify Collective: no delivery-rate promise).
Facts = notes / key ingredients / set contents in each live description. No sleep, mood, calm or focus claims:
scents described by their notes only; product names used as names. NO PRICES.
Usage: python3 tools/shopify/guide_anatome.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
A = {
    "title": "anatomē: the eaux de parfum, pillow sprays, oils and bath salts explained",
    "handle": "anatome-guide",
    "tag": "Scent Studio",
    "summary": "A plain guide to anatomē: the six eaux de parfum by their notes, the Somali Frankincense and Roman Chamomile pillow sprays and oils, bath products and the gift sets.",
    "mt": "anatomē Guide: Perfumes, Pillow Sprays & Oils | Swansura",
    "md": "anatomē explained: Balance, Energy, Expression, Focus, Order and Support by their notes, plus the pillow sprays, oils, bath salts and gift sets.",
    "pick": {
        "balance": "balance-eau-de-parfum-centre-the-mind-restore-calm-100ml",
        "energy": "energy-eau-de-parfum-enhance-endurance-sharpen-clarity-100ml",
        "expr": "expression-eau-de-parfum-open-the-breath-support-expression-100ml",
        "focus": "focus-eau-de-parfum-sharpen-focus-awaken-the-senses-100ml",
        "order": "order-eau-de-parfum-clarify-the-mind-expand-thought-100ml",
        "support": "support-eau-de-parfum-protective-herbaceous-restorative",
        "disc": "parfum-travel-discovery-set-6-wellbeing-parfums",
        "fps": "somali-frankincense-sleep-pillow-spray-overactive-mind-anatome",
        "cps": "sleep-pillow-spray-roman-chamomile-28-botanical-extracts-anatome",
        "fso": "sleep-oil-for-an-overactive-mind-somali-frankincense-anatome",
        "cso": "sleep-oil-for-restless-sleep-roman-chamomile-cornish-lavender-anatome",
        "fbo": "bath-shower-oil-somali-frankincense",
        "cbo": "bath-shower-oil-with-roman-chamomile-cornish-lavender",
        "salts": "relax-sleep-chamomile-bath-salts",
        "gift": "the-gift-of-good-sleep-somali-frankincense",
        "little": "the-little-gift-of-good-sleep-frankincense-overactive-mind",
        "balm": "botanical-balm",
        "faceoil": "illuminating-rose-hip-grape-seed-avocado-face-oil",
    },
    "titles": {},
    "shop": ["fps", "disc", "balance", "cps", "gift", "energy", "salts", "fbo"],
    "body": """<p>anatomē is a London brand that makes eaux de parfum, pillow sprays, body oils and bath products from botanical ingredients. Its product names talk about how a scent should make you feel; we leave those words to the brand and describe each product by what is in it: its notes, its key ingredients, its size and how to use it.</p>

<h2>The six eaux de parfum</h2>
<p>Each comes in 10ml, 50ml and 100ml.</p>
<ul>
<li><strong>[[balance|Balance]]</strong>: Damask rose and saffron, amber and patchouli, then cypress, black spruce and Calabrian cedar. Rosy and woody.</li>
<li><strong>[[energy|Energy]]</strong>: Calabrian lemon and peppermint, then neroli and tobacco leaf. Bright and minty at first.</li>
<li><strong>[[expr|Expression]]</strong>: sea salt, sea moss and cedarwood, then cypress, camphor and hinoki. Fresh, salty and woody.</li>
<li><strong>[[focus|Focus]]</strong>: cardamom, elemi, black and green pepper and petitgrain, then nagarmotha, ylang ylang and nutmeg, over patchouli, opoponax, benzoin, tonka and sandalwood. The spiciest of the six.</li>
<li><strong>[[order|Order]]</strong>: the brand calls it a nude, blank-canvas scent, clean at the top and warm at the base. Quiet and close to the skin.</li>
<li><strong>[[support|Support]]</strong>: watermint, peppermint, parsley and coriander, then sage, rosemary, cardamom and basil, over oak moss, cedar and tree moss. Green and herbal.</li>
</ul>
<p>To try them all, the [[disc|Parfum Travel Discovery Set]] holds all six in 10ml glass travel atomisers.</p>

<h2>Pillow sprays and sleep oils</h2>
<p>anatomē’s bedtime products come in two scents.</p>
<ul>
<li><strong>Somali Frankincense:</strong> the [[fps|Pillow Spray]] (30ml or 50ml) is warm and resinous, with Cornish lavender, Dalmatian and clary sage, rose absolute and blue tansy among its 28 botanical extracts. The [[fso|Sleep Oil]] (15ml or 30ml) is a 16-ingredient essential oil blend, dry and airy, with citrus over a peppery, resinous undertone.</li>
<li><strong>Roman Chamomile:</strong> the [[cps|Pillow Spray]] (30ml or 50ml) pairs Roman chamomile with Cornish lavender, Dalmatian sage, rose absolute, blue tansy, clary sage and melissa. The [[cso|Roman Chamomile &amp; Cornish Lavender Sleep Oil]] (15ml or 30ml) uses three lavenders plus Roman and German chamomile.</li>
</ul>
<p><strong>How to use them:</strong> mist the pillow spray lightly over your pillow and linen a few minutes before bed and let it settle. The oils are applied to pulse points such as the wrists, behind the ears and the back of the neck. They are scented products, not medicines: if you have ongoing trouble sleeping, speak to a pharmacist or GP.</p>

<h2>Bath and shower</h2>
<ul>
<li><strong>[[fbo|Bath &amp; Shower Oil, Somali Frankincense]]</strong>: jojoba, coconut and sunflower oils with Somali frankincense, clary sage and rose damascena.</li>
<li><strong>[[cbo|Bath &amp; Shower Oil with Roman Chamomile &amp; Cornish Lavender]]</strong> (150ml): the same plant oils with Roman chamomile, clary sage and rose damascena.</li>
<li><strong>[[salts|Chamomile Bath Salts]]</strong>: natural salts with organic botanicals, in a 480g jar or a 480g pouch.</li>
</ul>
<p>Smooth the oils over damp skin at the end of a shower, or add them to running bath water. For more on bath and shower products, see our <a href="/blogs/journal/natural-body-wash-guide">body wash or bath bar guide</a>.</p>

<h2>Face</h2>
<ul>
<li><strong>[[balm|Botanical Balm]]</strong> (50ml) is a cleansing balm: massage onto dry skin to melt make-up, then remove with a warm, damp cloth.</li>
<li><strong>[[faceoil|Rose-hip, Grape Seed &amp; Avocado Face Oil]]</strong> (30ml) names rose-hip, grape seed, avocado and jojoba oils, with mandarin and tea tree.</li>
</ul>

<h2>Gift sets</h2>
<ul>
<li><strong>[[gift|The Gift of Good Sleep, Somali Frankincense]]</strong>: a 50ml Pillow Spray and a 30ml Sleep Oil.</li>
<li><strong>[[little|The Little Gift of Good Sleep, Somali Frankincense]]</strong>: a 10ml Pillow Spray and a 10ml Sleep Oil roller ball, small enough for travel or a stocking.</li>
</ul>

<h2>Where to start</h2>
<ul>
<li><strong>To find a perfume:</strong> the Discovery Set, then the full size of the one you like.</li>
<li><strong>If you like resinous, incense-style scents:</strong> anything in Somali Frankincense.</li>
<li><strong>If you like lavender and herbal scents:</strong> the Roman Chamomile range, or the Support eau de parfum.</li>
</ul>
<p>Patch test oils before first use and keep sprays away from the eyes.</p>

<h2>Buying anatomē at Swansura</h2>
<p>Every product is 100% authentic and shipped from the UK. See the full range on our <a href="/collections/anatome">anatomē page</a>, or compare more <a href="/blogs/journal/unisex-perfume-under-50">unisex scents by mood</a>.</p>
""",
    "faq": [
        ["What is in the anatomē Parfum Travel Discovery Set?", "All six anatomē eaux de parfum, Expression, Balance, Energy, Order, Support and Focus, each in a 10ml glass travel atomiser."],
        ["How do you use an anatomē pillow spray?", "Mist it lightly over your pillow, duvet and bed linen a few minutes before bed, and let the scent settle before lying down."],
        ["What does anatomē Somali Frankincense smell like?", "Warm, dry and resinous. The pillow spray blends it with lavender, sage, rose absolute and blue tansy; the sleep oil adds bright citrus over a peppery undertone."],
        ["What is in The Gift of Good Sleep?", "A 50ml Somali Frankincense Pillow Spray and a 30ml Somali Frankincense Sleep Oil. The Little Gift has a 10ml spray and a 10ml roller ball."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_anatome_2026-12-05.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_anatome_2026-12-05.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

"""Journal guide 'Al Haramain Amber Oud Ruby vs Gold vs Tobacco' (user, 18 Dec 2026: 1–18 Dec orders: Ruby x2 (one via ChatGPT), Gold, Tobacco).
Facts = live descriptions + variant availability (18 Dec). NO PRICES. Usage: python3 tools/shopify/guide_amber_oud_ruby_gold_tobacco.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Al Haramain Amber Oud Ruby vs Gold vs Tobacco: which edition to choose",
    "handle": "al-haramain-amber-oud-ruby-vs-gold-vs-tobacco",
    "tag": "Scent Studio",
    "summary": "Al Haramain Amber Oud Ruby, Gold and Tobacco Editions compared by their notes and sizes: saffron and almond, melon and vanilla, or tobacco and spice, and which one suits you.",
    "mt": "Amber Oud Ruby vs Gold vs Tobacco Compared | Swansura",
    "md": "Al Haramain Amber Oud Ruby, Gold and Tobacco Editions compared by notes and sizes: saffron and almond, melon and vanilla, or tobacco and spice.",
    "pick": {
        "ruby": "al-haramain-amber-oud-ruby-edition-eau-de-parfum-luxury-unisex-amber-floral-fragrance",
        "gold": "al-haramain-amber-oud-gold-edition-eau-de-parfum-luxury-unisex-fruity-amber-fragrance",
        "tobacco": "al-haramain-amber-oud-tobacco-edition-eau-de-parfum-60ml-luxury-unisex-spicy-tobacco-fragrance",
        "extreme": "al-haramain-amber-oud-extreme-gold-edition-extrait-de-parfum-luxury-unisex-fruity-amber-fragrance",
        "original": "al-haramain-amber-oud-eau-de-parfum-60ml-luxury-unisex-amber-woody-fragrance",
        "black": "al-haramain-amber-oud-black-edition-eau-de-parfum-100ml-luxury-unisex-woody-amber-fragrance",
        "musk": "al-haramain-amber-musk-eau-de-parfum-100ml-luxury-unisex-amber-musk-fragrance",
        "malaki": "chopard-amber-malaki-eau-de-parfum-80ml-luxury-unisex-amber-fragrance",
    },
    "titles": {},
    "shop": ["ruby", "gold", "tobacco", "extreme", "original", "black", "musk", "malaki"],
    "body": """<p><strong>Quick answer:</strong> choose <strong>Ruby</strong> if you like spice and a nutty, floral warmth (saffron, bitter almond, jasmine, cedarwood). Choose <strong>Gold</strong> if you like it sweet and fruity (melon, pineapple, amber, vanilla). Choose <strong>Tobacco</strong> if you want the darkest and spiciest of the three (tobacco leaf, cinnamon, cacao, dried fruits). All three are unisex eaux de parfum. Despite the Amber Oud name, none of the three lists oud among its notes on our pages. The notes below come from our product pages.</p>

<h2>The three editions at a glance</h2>
<ul>
<li><strong>Ruby:</strong> saffron and bitter almond, then jasmine and cedarwood, over ambergris, woody notes and musk. Spiced, golden and polished.</li>
<li><strong>Gold:</strong> bergamot and green notes, then melon, pineapple, amber and sweet notes, over vanilla, musk and woody notes. Sweet, fruity and creamy.</li>
<li><strong>Tobacco:</strong> tobacco leaf, cinnamon, black pepper and ginger, then vanilla, clove, star anise, cacao and tonka bean, over tobacco, dried fruits and woody notes. Dark, spiced and dessert-like.</li>
</ul>

<h2>Al Haramain Amber Oud Ruby Edition</h2>
<p>[[ruby|Amber Oud Ruby Edition]] opens with saffron and bitter almond: a warm, golden spice with a sweet, nutty edge. Jasmine softens the middle while cedarwood keeps it dry, and the ambergris and musk base sits close to the skin. It suits evenings, special occasions and autumn and winter, and it is easy to share. At the time of writing it is in stock in 100ml, 120ml and 200ml; the 60ml is sold out.</p>

<h2>Al Haramain Amber Oud Gold Edition</h2>
<p>[[gold|Amber Oud Gold Edition]] is the sweet one: a fresh bergamot start, then juicy melon and pineapple over amber, settling on vanilla and musk. It suits evenings out, parties and cooler weather, and it comes in 60ml, 100ml and 200ml. Its listed notes are the same as the original [[original|Al Haramain Amber Oud]], and the [[extreme|Extreme Gold Edition]] is the extrait de parfum version, the most concentrated style.</p>

<h2>Al Haramain Amber Oud Tobacco Edition</h2>
<p>[[tobacco|Amber Oud Tobacco Edition]] is the deepest of the three. Tobacco leaf, cinnamon and black pepper open it, cacao, clove and tonka bean form a rich heart, and dried fruits and tobacco give a sweet, smoky base. It is a cold-weather, evening scent, and we stock it in a 60ml spray.</p>

<h2>Which one should you choose?</h2>
<ul>
<li><strong>You like sweet, fruity scents:</strong> Gold (or Extreme Gold for an extrait).</li>
<li><strong>You like spice with a floral side:</strong> Ruby.</li>
<li><strong>You like tobacco, cocoa and dark spice:</strong> Tobacco.</li>
<li><strong>You want something darker still:</strong> [[black|Amber Oud Black Edition]], with cardamom, then leather and amber, over benzoin and vetiver.</li>
<li><strong>You want something soft and close:</strong> [[musk|Al Haramain Amber Musk]], amber and florals over musk, vanilla and resins.</li>
</ul>
<p>Every edition, including the fresher Bleu and Carbon, is compared in our <a href="/blogs/journal/al-haramain-amber-oud-editions">Al Haramain Amber Oud guide</a>. If you want a perfume with oud in its notes, see our <a href="/blogs/journal/oud-perfume-under-60">oud perfume under £60 guide</a>.</p>

<h2>Something in a similar mood</h2>
<p>[[malaki|Chopard Amber Malaki]] is a different perfume, not a copy, but it shares the warm amber style: orange blossom and frankincense, then amber and papyrus, over labdanum and Bourbon vanilla. Our <a href="/blogs/journal/chopard-malaki-guide">Chopard Malaki guide</a> has more.</p>

<h2>Good to know</h2>
<ul>
<li>All three are eaux de parfum; Extreme Gold is an extrait. Our guide to <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a> explains the labels.</li>
<li>Sizes in stock change from week to week; the product page shows what is available today.</li>
<li>Every bottle is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop all <a href="/collections/al-haramain">Al Haramain</a> or browse <a href="/collections/unisex-perfume">unisex perfume</a>.</p>""",
    "faq": [
        ["What is the difference between Amber Oud Ruby and Gold?", "Ruby is spiced and nutty (saffron, bitter almond, jasmine, cedarwood); Gold is sweet and fruity (melon, pineapple, amber, vanilla)."],
        ["Does Al Haramain Amber Oud contain oud?", "Ruby, Gold and Tobacco do not list oud among their notes on our pages. They are amber scents."],
        ["Which Amber Oud edition is best for winter?", "Tobacco is the darkest, with tobacco, cacao, clove and dried fruits; Ruby is a spiced alternative."],
        ["Are the Amber Oud editions unisex?", "Ruby, Gold and Tobacco are all listed as unisex."],
    ],
    "read": 3,
}
ALL = json.load(open(sys.argv[1]))
build(A, ALL, "guide_amber_oud_ruby_gold_tobacco_2026-12-18.jsonl")

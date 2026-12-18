"""Journal guide 'Dolce & Gabbana miniature sets' (user, 18 Dec 2026: women's set + men's set (via ChatGPT) sold 1–18 Dec).
Facts = live descriptions (18 Dec). NO PRICES. Usage: python3 tools/shopify/guide_dg_mini_sets.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Dolce & Gabbana miniature sets: what is in the men's and women's boxes",
    "handle": "dolce-gabbana-miniature-sets-guide",
    "tag": "Gift guide",
    "summary": "The Dolce & Gabbana men's and women's miniature sets explained: the five scents in each box, their notes, the sizes, and the full bottles to buy next.",
    "mt": "Dolce & Gabbana Mini Sets: Men's & Women's Boxes | Swansura",
    "md": "What is in the Dolce & Gabbana men's and women's miniature sets: Devotion, The One, K, Q, Light Blue and Blue Jasmine, with their notes.",
    "pick": {
        "women": "dolce-gabbana-women-s-miniature-fragrance-set-devotion-q-blue-jasmine-the-one-light-blue",
        "men": "dolce-gabbana-men-s-miniature-fragrance-set-devotion-k-edt-k-edp-the-one-light-blue-pour-homme",
        "q": "dolce-gabbana-q-eau-de-parfum-100ml-luxury-women-s-fruity-floral-fragrance",
        "devotion": "dolce-gabbana-devotion-eau-de-parfum-100ml-luxury-women-s-gourmand-fragrance",
        "devset": "dolce-gabbana-devotion-eau-de-parfum-gift-set-50ml-10ml-women-s-fragrance-set",
        "one": "dolce-gabbana-the-one-for-men-eau-de-parfum-100ml-luxury-men-s-fragrance",
        "kset": "dolce-gabbana-k-eau-de-parfum-gift-set-50ml-5ml-men-s-fragrance-set",
        "gold": "dolce-gabbana-the-one-gold-for-men-eau-de-parfum-intense-100ml-luxury-men-s-fragrance",
    },
    "titles": {},
    "shop": ["women", "men", "q", "devotion", "devset", "one", "kset", "gold"],
    "body": """<p><strong>Quick answer:</strong> the <strong>Dolce &amp; Gabbana women's miniature set</strong> holds Devotion, Q, Blue Jasmine, The One and Light Blue. The <strong>men's miniature set</strong> holds Devotion, K Eau de Toilette, K Eau de Parfum, The One and Light Blue Pour Homme. Each box has four 5ml miniatures plus a 4.5ml Light Blue. They are a way to try five scents before choosing a full bottle, or an easy gift. The notes below come from our product pages.</p>

<h2>The women's miniature set</h2>
<p>The [[women|Dolce &amp; Gabbana Women's Miniature Fragrance Set]] holds:</p>
<ul>
<li><strong>Devotion eau de parfum:</strong> candied citrus, orange blossom, vanilla.</li>
<li><strong>Q eau de parfum:</strong> Sicilian lemon, cherry, cedarwood.</li>
<li><strong>Blue Jasmine:</strong> fig, jasmine sambac, cedarwood.</li>
<li><strong>The One eau de parfum:</strong> peach, lychee, jasmine, vanilla, amber.</li>
<li><strong>Light Blue eau de toilette (4.5ml):</strong> Sicilian lemon, apple, jasmine, cedarwood, musk.</li>
</ul>
<p>Light Blue and Blue Jasmine are the brighter ones for sunny days; Q adds a fruity cherry twist; Devotion and The One, with vanilla and amber, are warmer for evenings and winter.</p>

<h2>The men's miniature set</h2>
<p>The [[men|Dolce &amp; Gabbana Men's Miniature Fragrance Set]] holds:</p>
<ul>
<li><strong>Devotion eau de parfum:</strong> citrus, coffee, patchouli.</li>
<li><strong>K eau de toilette:</strong> citrus, juniper, aromatic herbs, woods.</li>
<li><strong>K eau de parfum:</strong> blood orange, fig, clary sage, cedarwood.</li>
<li><strong>The One:</strong> citrus, spices, tobacco, amber, woods.</li>
<li><strong>Light Blue Pour Homme eau de toilette (4.5ml):</strong> citrus, juniper, rosemary, musk, woods.</li>
</ul>
<p>Light Blue Pour Homme and K Eau de Toilette are the fresher picks for warm days and the office; K Eau de Parfum is greener with fig and sage; Devotion and The One lean towards evenings and cooler weather.</p>

<h2>Found a favourite? The full bottles</h2>
<ul>
<li><strong>[[q|Dolce &amp; Gabbana Q Eau de Parfum]]:</strong> Sicilian lemon, blood orange and jasmine, then cherry and heliotrope, over cedarwood and musk.</li>
<li><strong>[[devotion|Devotion Eau de Parfum]]:</strong> candied citrus and orange blossom over Madagascar vanilla; also as a [[devset|50ml + 10ml gift set]].</li>
<li><strong>[[one|The One for Men Eau de Parfum]]:</strong> grapefruit, coriander and basil, then cardamom, ginger and orange blossom, over tobacco, amber and cedarwood; [[gold|The One Gold]] is the intense version.</li>
<li><strong>[[kset|K Eau de Parfum gift set]]:</strong> 50ml + 5ml of K, with blood orange, lemon and juniper, then clary sage, lavender and fig, over cedarwood, vetiver and patchouli.</li>
</ul>
<p>Every Dolce &amp; Gabbana scent we stock is compared in our <a href="/blogs/journal/dolce-gabbana-perfume-guide">Dolce &amp; Gabbana perfume guide</a>.</p>

<h2>Good to know</h2>
<ul>
<li>The sets mix eaux de parfum and eaux de toilette; our guide to <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a> explains the labels.</li>
<li>More mini sets are in our <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a> and, for him, our <a href="/blogs/journal/aftershave-miniatures-mini-sets-guide">aftershave miniatures guide</a>.</li>
<li>Every set is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop all <a href="/collections/dolce-gabbana">Dolce &amp; Gabbana</a>, <a href="/collections/perfume-gift-sets-for-her">perfume gift sets for her</a> or <a href="/collections/aftershave-gift-sets-for-him">aftershave gift sets for him</a>.</p>""",
    "faq": [
        ["What is in the Dolce & Gabbana women's miniature set?", "Devotion, Q, Blue Jasmine and The One in 5ml, plus Light Blue eau de toilette in 4.5ml."],
        ["What is in the Dolce & Gabbana men's miniature set?", "Devotion, K Eau de Toilette, K Eau de Parfum and The One in 5ml, plus Light Blue Pour Homme eau de toilette in 4.5ml."],
        ["Which scent in the men's set is the freshest?", "Light Blue Pour Homme (citrus, juniper, rosemary) and K Eau de Toilette (citrus, juniper, aromatic herbs)."],
        ["Which Dolce & Gabbana mini set makes a good gift?", "The women's set for someone who likes fruity florals and vanilla; the men's set for someone who likes citrus, herbs or tobacco and amber. Each lets them try five scents."],
    ],
    "read": 3,
}
ALL = json.load(open(sys.argv[1]))
build(A, ALL, "guide_dg_mini_sets_2026-12-18.jsonl")

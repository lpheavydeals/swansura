"""Journal guide 'Carolina Herrera Bad Boy Le Parfum' (user, 18 Dec 2026: 150ml sold via ChatGPT on 18 Dec, biggest single item of the month).
Facts = live descriptions + variant availability (18 Dec). NO PRICES. Usage: python3 tools/shopify/guide_bad_boy_le_parfum.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Carolina Herrera Bad Boy Le Parfum: 150ml or 10ml, and how it compares with Bad Boy Extreme",
    "handle": "carolina-herrera-bad-boy-le-parfum-guide",
    "tag": "Scent Studio",
    "summary": "Carolina Herrera Bad Boy Le Parfum explained: grapefruit, pepper, leather and vetiver, the 150ml bottle vs the 10ml spray, how it differs from Bad Boy Extreme, and similar men's scents.",
    "mt": "Bad Boy Le Parfum: 150ml vs 10ml vs Extreme | Swansura",
    "md": "Carolina Herrera Bad Boy Le Parfum explained: grapefruit, pepper, leather and vetiver, 150ml or 10ml, and how it differs from Bad Boy Extreme.",
    "pick": {
        "lp150": "carolina-herrera-bad-boy-le-parfum-eau-de-parfum-150ml-men-s-woody-aromatic-fragrance",
        "lp10": "carolina-herrera-bad-boy-le-parfum-eau-de-parfum-10ml-men-s-woody-aromatic-fragrance",
        "extreme": "carolina-herrera-bad-boy-extreme-eau-de-parfum-men-s-warm-spicy-amber-fragrance",
        "vip": "carolina-herrera-212-vip-men-eau-de-toilette-100ml-men-s-aromatic-woody-fragrance",
        "sexy": "carolina-herrera-212-sexy-men-eau-de-toilette-100ml-men-s-warm-spicy-fragrance",
        "black": "dunhill-desire-black-eau-de-toilette-100ml-men-s-spicy-woody-fragrance",
        "leather": "dunhill-signature-collection-british-leather-eau-de-parfum-100ml-men-s-leather-woody-fragrance",
        "oudm": "chopard-oud-malaki-eau-de-parfum-80ml-luxury-men-s-oud-fragrance",
        "joop": "joop-homme-le-parfum-75ml-men-s-warm-spicy-amber-fragrance",
    },
    "titles": {},
    "shop": ["lp150", "lp10", "extreme", "vip", "sexy", "black", "leather", "oudm"],
    "body": """<p><strong>Quick answer:</strong> <strong>Carolina Herrera Bad Boy Le Parfum</strong> is a men's eau de parfum built on spice, leather and woods: grapefruit and hemp, then black pepper and geranium, over leather and vetiver. It is dry and smoky rather than sweet. We stock it as a <strong>150ml bottle</strong> and a <strong>10ml travel spray</strong>, with the same notes in both. If you want the sweeter version with cocoa and tonka, that is <strong>Bad Boy Extreme</strong>. The notes below come from our product pages.</p>

<h2>What does Bad Boy Le Parfum smell like?</h2>
<ul>
<li><strong>Top notes:</strong> grapefruit, hemp.</li>
<li><strong>Heart notes:</strong> black pepper, geranium.</li>
<li><strong>Base notes:</strong> leather, vetiver.</li>
</ul>
<p>The citrus is a quick, fresh start; the character comes from the pepper and leather. Geranium adds a green, rosy edge so it does not turn heavy. It feels most at home on cool nights, at dinners and smarter events through autumn and winter.</p>

<h2>150ml or 10ml?</h2>
<ul>
<li><strong>[[lp150|Bad Boy Le Parfum 150ml]]:</strong> the large bottle, for the scent you wear most.</li>
<li><strong>[[lp10|Bad Boy Le Parfum 10ml]]:</strong> a travel spray for a jacket pocket or wash bag, or a way to try it before the big bottle.</li>
</ul>
<p>Both are the same eau de parfum with the same notes; only the size differs.</p>

<h2>Bad Boy Le Parfum or Bad Boy Extreme?</h2>
<p>[[extreme|Bad Boy Extreme]] opens with ginger and bergamot, has cacao and vetiver at its heart, and settles on patchouli and tonka bean. It is darker and sweeter, with a gourmand edge, where Le Parfum is drier and more leathery. At the time of writing Extreme is in stock only in the 10ml; the 50ml and 100ml are sold out.</p>
<ul>
<li><strong>Choose Le Parfum</strong> for pepper, leather and vetiver.</li>
<li><strong>Choose Extreme</strong> for cocoa and tonka sweetness.</li>
</ul>
<p>Carolina Herrera's 212 line is compared in our <a href="/blogs/journal/carolina-herrera-perfume-guide">Carolina Herrera perfume guide</a>: [[vip|212 VIP Men]] is the bright, party one, and [[sexy|212 Sexy Men]] the soft, warm one.</p>

<h2>Other men's scents in a similar mood</h2>
<p>These are different perfumes, not copies:</p>
<ul>
<li><strong>[[black|Dunhill Desire Black]]:</strong> black pepper, bergamot and grapefruit, then cypress, saffron and rose, over vetiver, olibanum and amber. The same pepper-and-grapefruit start.</li>
<li><strong>[[leather|Dunhill Signature Collection British Leather]]:</strong> bergamot, citrus and herbs, then leather and spices, over vetiver, patchouli, amber and woods.</li>
<li><strong>[[oudm|Chopard Oud Malaki]]:</strong> grapefruit, lavender and artemisia, then tobacco, spices and leather, over oud, ambergris and dark woods.</li>
<li><strong>[[joop|Joop! Homme Le Parfum]]:</strong> lavender and cinnamon, then orange blossom and tonka bean, over vanilla, amber and woods. Closer to Extreme's sweetness.</li>
</ul>

<h2>Good to know</h2>
<ul>
<li>Bad Boy Le Parfum is an eau de parfum; our guide to <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a> explains the labels.</li>
<li>Buying it as a present? See our <a href="/blogs/journal/valentines-day-aftershave-for-him">Valentine's Day aftershave for him</a> guide.</li>
<li>Every bottle is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop all <a href="/collections/carolina-herrera">Carolina Herrera</a> or browse <a href="/collections/perfume-for-men">perfume for men</a>.</p>""",
    "faq": [
        ["What does Bad Boy Le Parfum smell like?", "Grapefruit and hemp, then black pepper and geranium, over leather and vetiver: dry, peppery and leathery."],
        ["Is the 10ml Bad Boy Le Parfum the same as the 150ml?", "Yes, the same eau de parfum with the same notes; only the size differs."],
        ["What is the difference between Bad Boy Le Parfum and Bad Boy Extreme?", "Le Parfum is dry and leathery (pepper, leather, vetiver); Extreme is sweeter, with cacao, patchouli and tonka bean."],
        ["Is Bad Boy Le Parfum for men?", "Yes, it is a men's eau de parfum."],
    ],
    "read": 3,
}
ALL = json.load(open(sys.argv[1]))
build(A, ALL, "guide_bad_boy_le_parfum_2026-12-18.jsonl")

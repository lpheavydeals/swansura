"""Journal guide 'New Year's Eve perfume: party and evening scents' (user, 18 Dec 2026).
Why: seasonal searches 26-31 Dec; evening scents in stock. Facts = live descriptions (18 Dec). NO PRICES, no order-by dates.
Usage: python3 tools/shopify/guide_new_years_eve_perfume.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "New Year's Eve perfume: party and evening scents for her, for him and to share",
    "handle": "new-years-eve-perfume",
    "tag": "Scent Studio",
    "summary": "Perfume for New Year's Eve: golden, sweet and spicy evening scents for her, warm and leathery ones for him, and unisex picks, with the notes from our product pages.",
    "mt": "New Year’s Eve Perfume: Party & Evening Scents | Swansura",
    "md": "Perfume for New Year’s Eve: golden, sweet and spicy party scents for her, warm and leathery ones for him, and unisex picks, compared by their notes.",
    "pick": {
        "lady": "paco-rabanne-lady-million-eau-de-parfum-15ml",
        "scandal": "jean-paul-gaultier-scandal-gold-eau-de-parfum-80ml-luxury-women-s-chypre-fragrance",
        "party": "escada-party-love-eau-de-parfum-100ml-women-s-fruity-gourmand-fragrance",
        "tempted": "dkny-be-tempted-eau-de-parfum-100ml-women-s-fruity-floral-gourmand-fragrance",
        "satine": "lalique-satine-eau-de-parfum-100ml",
        "angel": "mugler-angel-elixir-eau-de-parfum-refillable-star",
        "million": "paco-rabanne-1-million-eau-de-toilette-200ml",
        "vip": "carolina-herrera-212-vip-men-eau-de-toilette-100ml-men-s-aromatic-woody-fragrance",
        "sexy": "carolina-herrera-212-sexy-men-eau-de-toilette-100ml-men-s-warm-spicy-fragrance",
        "badboy": "carolina-herrera-bad-boy-le-parfum-eau-de-parfum-150ml-men-s-woody-aromatic-fragrance",
        "phantom": "paco-rabanne-phantom-parfum-spray-15ml",
        "envy": "fomo-envy-le-parfum-100ml",
        "gold": "afnan-supremacy-gold-eau-de-parfum-100ml",
    },
    "titles": {},
    "shop": ["scandal", "angel", "party", "satine", "million", "vip", "badboy", "envy"],
    "body": """<p><strong>Quick answer:</strong> New Year's Eve suits a scent with a little sparkle and warmth. For her, <strong>Paco Rabanne Lady Million</strong> (raspberry, white flowers and honey) or <strong>Jean Paul Gaultier Scandal Gold</strong> (honey, saffron and leather). For him, <strong>Paco Rabanne 1 Million</strong> (blood mandarin, cinnamon and leather) or <strong>Carolina Herrera 212 VIP Men</strong>, with its cocktail-like vodka and gin notes. To share, <strong>Fomo Envy</strong>, a warm amber parfum. All the notes below come from our product pages.</p>

<h2>For her: golden and sparkling</h2>
<ul>
<li><strong>[[lady|Paco Rabanne Lady Million]]:</strong> raspberry, neroli and Amalfi lemon, then jasmine, African orange flower and gardenia, over white honey, patchouli and amber. A bright, honeyed floral; the 15ml spray fits a clutch bag.</li>
<li><strong>[[scandal|Jean Paul Gaultier Scandal Gold]]:</strong> honey, saffron and cardamom, then cypriol, jasmine sambac and rose, over leather, patchouli and sandalwood. Rich and opulent.</li>
</ul>

<h2>For her: sweet and fun</h2>
<ul>
<li><strong>[[party|Escada Party Love]]:</strong> cherry, pear and fruity accords, a soft floral heart, then vanilla, musk and creamy woods.</li>
<li><strong>[[tempted|DKNY Be Tempted]]:</strong> red berries, apple, lemon and licorice, then rose, violet and orange blossom, over vanilla, patchouli and myrrh.</li>
</ul>

<h2>For her: warm and creamy</h2>
<ul>
<li><strong>[[satine|Lalique Satine]]:</strong> jasmine, gardenia and heliotrope, then vanilla, tonka bean and pink peppercorn, over patchouli, sandalwood and vetiver.</li>
<li><strong>[[angel|Mugler Angel Elixir]]:</strong> pink pepper, then ylang-ylang, orange blossom and jasmine, over Bourbon vanilla and amber. Our <a href="/blogs/journal/mugler-perfume-guide">Mugler guide</a> compares it with Angel and Alien.</li>
</ul>

<h2>For him: party and spice</h2>
<ul>
<li><strong>[[million|Paco Rabanne 1 Million Eau de Toilette 200ml]]:</strong> blood mandarin, grapefruit and mint, then cinnamon and rose, over amber, leather, woods and Indian patchouli.</li>
<li><strong>[[vip|Carolina Herrera 212 VIP Men]]:</strong> lime, passion fruit, pepper and ginger, then vodka, gin, mint and spices, over amber, leather and woods. The most party-themed scent here.</li>
<li><strong>[[sexy|Carolina Herrera 212 Sexy Men]]:</strong> mandarin, bergamot and green notes, then cardamom, pepper and flowers, over vanilla, sandalwood, guaiac wood, musk and amber.</li>
</ul>

<h2>For him: darker and deeper</h2>
<ul>
<li><strong>[[badboy|Carolina Herrera Bad Boy Le Parfum]]:</strong> grapefruit and hemp, then black pepper and geranium, over leather and vetiver. Smoky rather than sweet.</li>
<li><strong>[[phantom|Paco Rabanne Phantom Parfum 15ml]]:</strong> cardamom, bergamot, lemon and rhubarb, then lavender, geranium, patchouli and cedar, over vanilla, tolu balsam and vetiver. A pocket-sized spray.</li>
</ul>
<p>Our <a href="/blogs/journal/carolina-herrera-perfume-guide">Carolina Herrera guide</a> and <a href="/blogs/journal/paco-rabanne-perfume-guide">Paco Rabanne guide</a> compare both houses in full.</p>

<h2>To share: warm and unisex</h2>
<ul>
<li><strong>[[envy|Fomo Envy le Parfum]]:</strong> grapefruit, black pepper, clove and mandarin, then sandalwood, carnation, cedar, violet and rose, over amber, labdanum, tonka and vanilla.</li>
<li><strong>[[gold|Afnan Supremacy Gold]]:</strong> nutmeg, cumin, violet and peach blossom, then iris and patchouli, over amber, vanilla, agarwood and benzoin.</li>
</ul>

<h2>How to wear perfume on a night out</h2>
<ul>
<li><strong>Spray before you dress:</strong> on pulse points such as the wrists and neck, and let it dry rather than rubbing it in.</li>
<li><strong>Know the label:</strong> eaux de parfum and parfums are more concentrated than eaux de toilette; our guide to <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a> explains the difference.</li>
<li><strong>Take a mini:</strong> a 10ml or 15ml spray fits a small bag; our <a href="/blogs/journal/aftershave-miniatures-mini-sets-guide">aftershave miniatures guide</a> and <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a> have more.</li>
</ul>

<h2>Good to know</h2>
<ul>
<li>Delivery: orders placed before 1pm on a working day usually ship the same or next working day, and you choose Standard, Two-day or Next-day delivery at checkout. Our <a href="/pages/shipping">delivery page</a> has the details for the holiday period.</li>
<li>Our <a href="/blogs/journal/winter-perfume-guide">winter perfume guide</a> has more warm amber, vanilla and spice scents.</li>
<li>Every bottle is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Browse <a href="/collections/perfume-for-women">perfume for women</a>, <a href="/collections/perfume-for-men">perfume for men</a> and <a href="/collections/scent-amber">amber scents</a>.</p>""",
    "faq": [
        ["What is a good perfume for New Year's Eve?", "A warm, sparkling evening scent. For her, Paco Rabanne Lady Million or Jean Paul Gaultier Scandal Gold; for him, Paco Rabanne 1 Million or Carolina Herrera 212 VIP Men; to share, Fomo Envy."],
        ["Which men's perfume has a party theme?", "Carolina Herrera 212 VIP Men: lime and passion fruit, then vodka, gin and mint, over amber, leather and woods."],
        ["Should I wear an eau de parfum or eau de toilette on a night out?", "Either works. An eau de parfum is more concentrated and an eau de toilette is lighter. Our extrait vs eau de parfum guide explains the labels."],
        ["Is there a small perfume I can take out with me?", "Yes. Paco Rabanne Lady Million 15ml and Phantom Parfum 15ml are small sprays that fit a bag or pocket."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_new_years_eve_perfume_2026-12-18.jsonl")

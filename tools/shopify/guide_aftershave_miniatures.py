"""Journal guide 'Aftershave miniatures: mini aftershave sets and travel sprays for men' (user, 8 Dec 2026:
GSC 29 Nov–5 Dec export + 'we need more purchases organically with AI and Google').
Why: the aftershave miniature cluster (aftershave miniatures, miniature aftershave, mens mini aftershave set,
aftershave miniatures gift set, mini aftershave sets ...) had ~520 impressions in 7 days at position 25–57,
with no page built for it; all products below in stock on 8 Dec. Facts = each live description.
NO PRICES in the text. Usage: python3 tools/shopify/guide_aftershave_miniatures.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
A = {
    "title": "Aftershave miniatures: mini aftershave sets and travel sprays for men",
    "handle": "aftershave-miniatures-mini-sets-guide",
    "tag": "Gift guide",
    "summary": "Men’s mini aftershave sets and single miniatures side by side: what is in each set, the notes of each mini, and which to give.",
    "mt": "Aftershave Miniatures & Mini Aftershave Sets UK | Swansura",
    "md": "Mini aftershave sets and aftershave miniatures for men: Paco Rabanne, Dolce & Gabbana, Calvin Klein, Carolina Herrera and Versace, with notes.",
    "pick": {
        "paco4": "paco-rabanne-mens-miniature-set-phantom-invictus-1-million-elixir-1-million-4-x-5ml",
        "paco3": "paco-rabanne-mens-miniature-eau-de-toilette-set-1-million-invictus-phantom-3-x-4ml",
        "dg": "dolce-gabbana-men-s-miniature-fragrance-set-devotion-k-edt-k-edp-the-one-light-blue-pour-homme",
        "defyp": "calvin-klein-defy-parfum-10ml-miniature-men-s-warm-woody-fragrance",
        "defy": "calvin-klein-defy-eau-de-parfum-10ml-miniature-men-s-fresh-woody-fragrance",
        "eternp": "calvin-klein-eternity-parfum-10ml-miniature-men-s-warm-aromatic-fragrance",
        "eterna": "calvin-klein-eternity-aromatic-essence-parfum-intense-10ml-miniature-men-s-aromatic-woody-fragrance",
        "badboy": "carolina-herrera-bad-boy-le-parfum-eau-de-parfum-10ml-men-s-woody-aromatic-fragrance",
        "trus": "trussardi-black-extreme-eau-de-toilette-7ml-miniature-men-s-woody-leather-fragrance",
        "mk": "michael-kors-pour-homme-eau-de-parfum-miniature-5ml",
        "vers": "versace-man-eau-fraiche-eau-de-toilette-miniature-5ml",
        "azzaro": "azzaro-the-most-wanted-eau-de-toilette-intense-gift-set-100ml-2x10ml-men-s-fragrance-set",
        "alien": "mugler-alien-man-eau-de-toilette-body-shampoo-travel-set-100ml-50ml",
        "paco8": "paco-rabanne-miniature-eau-de-parfum-set-8-x-2ml",
    },
    "titles": {},
    "shop": ["paco4", "dg", "defyp", "eternp", "badboy", "paco3", "trus", "vers"],
    "body": """<p><strong>Quick answer:</strong> for a men’s mini aftershave set, the <strong>[[paco4|Paco Rabanne 4 x 5ml set]]</strong> (Invictus, Phantom, 1 Million and 1 Million Elixir) and the <strong>[[dg|Dolce &amp; Gabbana men’s miniature set]]</strong> (Devotion, K EDT, K EDP, The One and Light Blue Pour Homme) give the most scents in one box. For a single aftershave miniature, the 10ml sprays from Calvin Klein and Carolina Herrera are the most practical size: big enough for weeks of wear, small enough for a jacket pocket. All of them are in stock and ship from the UK.</p>

<h2>Why buy aftershave miniatures?</h2>
<p>A miniature lets him try a scent before a full bottle, keeps one in the gym bag or the car, and goes through airport security in hand luggage. A set of minis is also an easy present when you do not know which scent he likes: he gets to choose by wearing them. One note on words: in the UK most men’s fragrance is sold as “aftershave”, but the bottles here are eau de toilette, eau de parfum or parfum, which are perfume strengths rather than splash-on after-shave lotions (our <a href="/blogs/journal/extrait-vs-eau-de-parfum">guide to the labels</a> explains the difference).</p>

<h2>Mini aftershave sets</h2>
<ul>
<li><strong>[[paco4|Paco Rabanne Men’s Miniature Set 4 x 5ml]]:</strong> Invictus (sea notes, grapefruit, mandarin over ambergris and guaiac wood), Phantom (lavender and lemon zest over vanilla and vetiver), 1 Million (blood mandarin, mint and cinnamon over amber and leather) and 1 Million Elixir (apple, davana and rose over vanilla, tonka and patchouli).</li>
<li><strong>[[paco3|Paco Rabanne Men’s Miniature Eau de Toilette Set 3 x 4ml]]:</strong> the smaller sister set, with 1 Million, Invictus and Phantom eau de toilette. A good stocking filler.</li>
<li><strong>[[dg|Dolce &amp; Gabbana Men’s Miniature Fragrance Set]]:</strong> five scents. Light Blue Pour Homme (citrus, juniper, rosemary) and K Eau de Toilette are the fresh ones; K Eau de Parfum adds fig and clary sage; Devotion (citrus, coffee, patchouli) and The One (spices, tobacco, amber) are the warm evening picks.</li>
<li><strong>[[paco8|Paco Rabanne Miniature Eau de Parfum Set 8 x 2ml]]:</strong> eight 2ml eaux de parfum from the house’s collection scents, from Oud Montaigne to Night Soul. Unisex, and a fun way to sample something less obvious.</li>
</ul>

<h2>Single aftershave miniatures (5–10ml)</h2>
<ul>
<li><strong>[[defyp|Calvin Klein Defy Parfum 10ml]]:</strong> mandarin and pink pepper, lavender and a suede accord, then vetiver, amber and woods. Warm and smooth.</li>
<li><strong>[[defy|Calvin Klein Defy Eau de Parfum 10ml]]:</strong> mandarin and black pepper, lavender and leather over vetiver and amber. The fresher Defy.</li>
<li><strong>[[eternp|Calvin Klein Eternity Parfum 10ml]]:</strong> lavender and rum, warm spices, then vanilla, woods and amber. A cosy winter scent.</li>
<li><strong>[[eterna|Calvin Klein Eternity Aromatic Essence 10ml]]:</strong> juniper berry, lavender and a coconut accord over cardamom, woods and amber.</li>
<li><strong>[[badboy|Carolina Herrera Bad Boy Le Parfum 10ml]]:</strong> grapefruit and hemp, black pepper and geranium, then leather and vetiver. Dark and dry.</li>
<li><strong>[[trus|Trussardi Black Extreme 7ml]]:</strong> lemon and sea notes, plum and violet leaf, then leather, patchouli and vetiver.</li>
<li><strong>[[mk|Michael Kors Pour Homme 5ml]]:</strong> bergamot, lavender and pink pepper, a sea-water and sage heart, then ambergris and vetiver.</li>
<li><strong>[[vers|Versace Man Eau Fraîche 5ml]]:</strong> white lemon, rosewood and star fruit, tarragon and sage, then musk and amber. The freshest of the minis, for summer and the gym.</li>
</ul>

<h2>A full bottle with travel sprays</h2>
<p>If he already has a favourite, a full bottle that comes with its own travel size is the best of both: the [[azzaro|Azzaro The Most Wanted Intense gift set]] has a 100ml bottle and two 10ml travel sprays (bergamot, lavender and a moss liquor accord), and the [[alien|Mugler Alien Man travel set]] pairs the 100ml eau de toilette with a 50ml body shampoo. More boxed sets are in our <a href="/collections/aftershave-gift-sets-for-him">aftershave gift sets for him</a>.</p>

<h2>Which one to choose</h2>
<ul>
<li><strong>He likes fresh, clean scents:</strong> Versace Man Eau Fraîche, Michael Kors Pour Homme, or Invictus in the Paco set.</li>
<li><strong>He likes warm, sweet or spicy:</strong> Eternity Parfum, Defy Parfum, or 1 Million and 1 Million Elixir in the Paco set.</li>
<li><strong>He likes dark, leathery scents:</strong> Bad Boy Le Parfum or Trussardi Black Extreme.</li>
<li><strong>You don’t know what he likes:</strong> a set. The D&amp;G set covers fresh to warm in five bottles.</li>
</ul>
<p>Shopping on a budget? See <a href="/blogs/journal/aftershave-under-50">aftershave under £50</a>. Looking for her? Our <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a> covers the women’s miniature sets.</p>

<h2>How to use a miniature</h2>
<ul>
<li><strong>Spray, don’t dab:</strong> most minis here are sprays; one or two sprays on the neck or chest is enough to start.</li>
<li><strong>Keep it cool:</strong> a glovebox in summer is too hot for perfume; a bag or a drawer is better.</li>
<li><strong>Travelling:</strong> bottles of 100ml or less can go in your clear liquids bag in hand luggage.</li>
</ul>
<p>Every mini is 100% authentic and dispatched from the UK, with free UK delivery over £40. Shop all <a href="/collections/travel-size-minis">travel-size minis</a> and <a href="/collections/perfume-for-men">perfume for men</a>.</p>""",
    "faq": [
        ["What is the best mini aftershave set?", "For the most scents in one box, the Paco Rabanne men’s 4 x 5ml set (Invictus, Phantom, 1 Million, 1 Million Elixir) and the Dolce & Gabbana men’s miniature set (Devotion, K EDT, K EDP, The One, Light Blue Pour Homme). Both are in stock at Swansura and ship from the UK."],
        ["Are aftershave miniatures the real fragrance?", "Yes. The miniatures we sell are the same fragrance as the full bottle in a smaller size, made by the brand. Every product at Swansura is 100% authentic."],
        ["Can I take aftershave miniatures on a plane?", "Yes. Bottles of 100ml or less can go in hand luggage inside your clear liquids bag, so 5ml and 10ml miniatures are ideal for travel."],
        ["How long does a 10ml aftershave last?", "It depends on how many sprays you use. A 10ml spray holds roughly 100 sprays, so at one or two sprays a day it lasts several weeks."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    out = build(A, ALL, "guide_aftershave_miniatures_2026-12-08.jsonl")

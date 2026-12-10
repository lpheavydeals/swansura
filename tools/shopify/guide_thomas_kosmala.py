"""Journal guide 'Thomas Kosmala perfume: every scent compared' (user, 10 Dec 2026: 'Write and Publish All').
Why: niche brand, all 12 listings in stock; small easy searches (star chaser 70/mo, no 9 bukhoor 20, wild stride 20).
Facts = the 'Fragrance notes' in each live description. NO PRICES in the text.
Usage: python3 tools/shopify/guide_thomas_kosmala.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
T = "thomas-kosmala-"
A = {
    "title": "Thomas Kosmala perfume: Après l’Amour, No. 9 Bukhoor, Star Chaser and every scent compared",
    "handle": "thomas-kosmala-perfume-guide",
    "tag": "Scent Studio",
    "summary": "All twelve Thomas Kosmala fragrances we stock, grouped by style: the No. 4 family, No. 10 Desire du Coeur and its Elixir, the oud and smoke scents, and the green and woody ones, with their notes.",
    "mt": "Thomas Kosmala Perfume: Every Scent Compared | Swansura",
    "md": "Thomas Kosmala No. 4 Après l’Amour, Neon, Candy and Sport, No. 9 Bukhoor, No. 12 Oud Douze, Star Chaser and more compared by notes.",
    "pick": {
        "apres": T + "no-4-apres-lamour-parfum-hair-mist-travel-kit-30ml-30ml",
        "neon": T + "no-4-neon-eau-de-parfum-100ml",
        "candy": T + "no-4-candy-eau-de-parfum-100ml",
        "sport": T + "no-4-sport-eau-de-parfum-100ml",
        "ten": T + "no-10-desire-du-coeur-eau-de-parfum-100ml",
        "tenx": T + "no-10-desire-du-coeur-elixir-eau-de-parfum-100ml",
        "one": T + "no-1-a-never-ending-love-eau-de-parfum-100ml",
        "bukhoor": T + "no-9-bukhoor-elixir-de-parfum-100ml",
        "oud": T + "no-12-oud-douze-eau-de-parfum-100ml",
        "star": T + "star-chaser-eau-de-parfum-100ml",
        "wild": T + "wild-stride-eau-de-parfum-100ml",
        "exsupero": T + "exsupero-eau-de-parfum-100ml",
    },
    "titles": {},
    "shop": ["apres", "bukhoor", "star", "oud", "neon", "ten", "wild", "one"],
    "body": """<p>Thomas Kosmala is a niche perfume house, and every scent in its range is made for men and women alike. The bottles are numbered, and a number can cover several versions: No. 4 has Après l’Amour, Neon, Candy and Sport, and No. 10 has an eau de parfum and an Elixir that smell nothing alike. This guide sorts out the twelve we stock, with the notes from each product page.</p>

<h2>The No. 4 family</h2>
<ul>
<li><strong>[[apres|No. 4 Après l’Amour]]</strong>: petitgrain, then spices, over amber, musk and vanilla absolute. Soft and warm. We stock it as a travel kit with a 30ml parfum and a 30ml hair mist in the same scent.</li>
<li><strong>[[neon|No. 4 Neon]]</strong>: yuzu and mandarin, then melon, galbanum and mango, over ozonic notes, aldehydes and solar notes. Bright, fruity and sunny.</li>
<li><strong>[[candy|No. 4 Candy]]</strong>: red fruits and cherry, then raspberry blossom and tiare flowers, over vanilla, cotton candy and caramel. The sweetest of the range.</li>
<li><strong>[[sport|No. 4 Sport]]</strong>: bergamot, grapefruit and lemon, then agave, melon and pineapple, over ozonic notes and seawater. Clean, citrus and watery.</li>
</ul>
<p>The four share a number, not a smell: Après l’Amour is warm and ambery, the other three are fruity or fresh.</p>

<h2>No. 10 Desire du Coeur: two different scents</h2>
<ul>
<li><strong>[[ten|No. 10 Desire du Coeur Eau de Parfum]]</strong>: vanilla absolute and blackcurrant, then peach, rose, coconut and jasmine, over patchouli, amber, vanilla absolute and jasmine. A sweet, fruity floral.</li>
<li><strong>[[tenx|No. 10 Desire du Coeur Elixir]]</strong>: bitter orange and lemon zest, then fresh spices, over dry wood, amber and musk. Citrus and spice, sold as an eau de parfum despite the Elixir name.</li>
</ul>
<p>The notes we hold for these two have nothing in common, so choose by the notes, not the number.</p>

<h2>Oud and smoke</h2>
<ul>
<li><strong>[[oud|No. 12 Oud Douze]]</strong>: saffron flower and rose, then sandalwood, cashmere, amber and patchouli leaf, over oud, vanilla and absolute musk. Our <a href="/blogs/journal/oud-perfume-guide">oud perfume guide</a> explains what oud is.</li>
<li><strong>[[bukhoor|No. 9 Bukhoor Elixir de Parfum]]</strong>: woody notes, then smoke, over agarwood (oud), amber and musk. Named after bukhoor, the scented wood chips burned in Arabian homes, and the smokiest of the range.</li>
</ul>

<h2>Rose</h2>
<ul>
<li><strong>[[one|No. 1 A Never Ending Love]]</strong>: white rose and bergamot, then white flowers, orange blossom and musk, over dry amber, white patchouli and rose absolute. A rose from top to base.</li>
</ul>

<h2>Green and woody</h2>
<ul>
<li><strong>[[star|Star Chaser]]</strong>: green apple, neroli and sea notes, then dry wood and tonka bean, over sandalwood and labdanum. Fresh at first, warm and woody later.</li>
<li><strong>[[wild|Wild Stride]]</strong>: bergamot and galbanum, then pineapple and woody notes, over oakmoss, olibanum and patchouli. Green and earthy.</li>
<li><strong>[[exsupero|Exsupero]]</strong>: orange, pink pepper and vetiver, then grass and green notes, over sandalwood, musk and patchouli. The greenest of the range.</li>
</ul>

<h2>Which Thomas Kosmala should you choose?</h2>
<ul>
<li><strong>If you like warm, soft scents:</strong> No. 4 Après l’Amour.</li>
<li><strong>If you like fresh, summery scents:</strong> No. 4 Sport, No. 4 Neon or Star Chaser.</li>
<li><strong>If you like sweet scents:</strong> No. 4 Candy or No. 10 Desire du Coeur.</li>
<li><strong>If you like dark, smoky scents:</strong> No. 9 Bukhoor or No. 12 Oud Douze.</li>
<li><strong>If you like green scents:</strong> Exsupero or Wild Stride.</li>
</ul>

<h2>Buying Thomas Kosmala at Swansura</h2>
<p>Every bottle is 100% authentic and ships from the UK, with free UK delivery over £40. See the full range on our <a href="/collections/thomas-kosmala">Thomas Kosmala page</a>, more independent houses on our <a href="/collections/niche-perfume">niche perfume page</a>, or scents to share in our <a href="/blogs/journal/unisex-perfume-under-50">unisex perfume guide</a>.</p>
""",
    "faq": [
        ["What does Thomas Kosmala No. 4 Après l’Amour smell like?", "Petitgrain at the top, spices in the heart, and amber, musk and vanilla absolute in the base. It is a soft, warm amber scent for men and women."],
        ["Is No. 10 Desire du Coeur Elixir a stronger version of No. 10?", "No. The notes we hold are different: the eau de parfum is a sweet fruity floral (blackcurrant, peach, rose, coconut, vanilla), the Elixir is citrus and spice (bitter orange, lemon zest, spices, dry wood, amber)."],
        ["Are Thomas Kosmala perfumes for men or women?", "Both. Every Thomas Kosmala scent we stock is made to be worn by men and women."],
        ["Are the Thomas Kosmala perfumes at Swansura genuine?", "Yes. Every bottle we sell is 100% authentic and ships from the UK, with free UK delivery on orders over £40."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_thomas_kosmala_2026-12-10.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_thomas_kosmala_2026-12-10.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

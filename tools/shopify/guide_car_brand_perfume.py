"""Journal guide 'Mercedes-Benz, Jaguar and Bentley perfume' (user, 4 Dec 2026: 'Write and Publish All').
Why: Mercedes-Benz Club Black = top seller of the last 30 days (3 orders), 4 Google landings + 3 brand-page visits.
10 in stock across the 3 brands. Facts = 'Fragrance notes' in each live description; Trio Nomade + Jaguar set
from their own text. NO PRICES. Usage: python3 tools/shopify/guide_car_brand_perfume.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
A = {
    "title": "Mercedes-Benz, Jaguar and Bentley perfume: Club Black and the car-brand fragrances compared",
    "handle": "mercedes-benz-jaguar-bentley-perfume-guide",
    "tag": "Scent Studio",
    "summary": "The Mercedes-Benz, Jaguar and Bentley fragrances we stock, from Mercedes-Benz Club Black to Bentley Absolute, with the notes of each and who they suit.",
    "mt": "Mercedes-Benz Club Black, Jaguar & Bentley | Swansura",
    "md": "Mercedes-Benz Club Black, Man Private and Intense, Jaguar Classic Red and Ultimate Power, and Bentley Absolute, Infinite and Momentum compared.",
    "pick": {
        "club": "mercedes-benz-club-black-eau-de-parfum-100ml",
        "private": "mercedes-benz-man-private-eau-de-parfum-100ml",
        "intense": "mercedes-benz-intense-eau-de-toilette-120ml",
        "trio": "mercedes-benz-trio-nomade-eau-de-parfum-set-land-sea-air-3-x-30ml",
        "jred": "jaguar-classic-red-eau-de-toilette-100ml",
        "jpower": "jaguar-ultimate-power-eau-de-toilette-100ml",
        "jset": "jaguar-classic-eau-de-toilette-shower-gel-gift-set-100ml-200ml",
        "babs": "bentley-for-men-absolute-eau-de-parfum-100ml-men-s-woody-spicy-fragrance",
        "binf": "bentley-infinite-eau-de-toilette-100ml-men-s-fresh-woody-aromatic-fragrance",
        "bmom": "bentley-momentum-unlimited-eau-de-toilette-100ml-men-s-fresh-woody-aromatic-fragrance",
    },
    "titles": {},
    "shop": ["club", "private", "intense", "trio", "jred", "jpower", "babs", "binf"],
    "body": """<p><strong>Mercedes-Benz, Jaguar and Bentley</strong> all make fragrances alongside their cars, and the most asked-about is <strong>Mercedes-Benz Club Black</strong>. We stock ten scents across the three houses. Here is what each one smells like, how they differ and which to choose.</p>
<h2>Mercedes-Benz Club Black</h2>
<p>[[club|Mercedes-Benz Club Black Eau de Parfum]] (100ml) opens with bergamot. Incense and jasmine sit at the heart, over vanilla, benzoin, ambroxan and woody notes. Smoky, sweet and smooth, it is the warmest of the Mercedes-Benz scents and suits evenings and the colder months.</p>
<h2>The other Mercedes-Benz fragrances</h2>
<ul>
<li>[[private|Man Private Eau de Parfum]] (100ml): cardamom, cypress and artemisia, then ambroxan, labdanum and lavender, over cashmere wood, cedar and patchouli. Aromatic and woody.</li>
<li>[[intense|Mercedes-Benz Intense Eau de Toilette]] (120ml): bergamot, Amalfi lemon, mandarin and violet leaf, then pepper, galbanum, nutmeg and violet, over vetiver, cedar and patchouli. Fresh and green.</li>
<li>[[trio|Trio Nomade Eau de Parfum Set]]: three 30ml eau de parfums, Land, Sea and Air, in a leather case. Each has its own notes, so it works as a small wardrobe of scents.</li>
</ul>
<h2>Jaguar</h2>
<ul>
<li>[[jred|Jaguar Classic Red Eau de Toilette]] (100ml): raspberry, blueberry and bergamot, then black pepper, jasmine and ozone, over tonka bean, amber, vanilla, cedar and patchouli. Fruity and warm.</li>
<li>[[jpower|Jaguar Ultimate Power Eau de Toilette]] (100ml): bergamot, lemon and mint, then apple, green leaves and ginger, over moss, patchouli and white woods. Crisp and fresh.</li>
<li>[[jset|Jaguar Classic Eau de Toilette and Shower Gel Gift Set]]: a 100ml eau de toilette and a 200ml shower gel. Basil, lavender, mandarin and bergamot, then lotus, orange blossom and ginger, over sandalwood, benzoin and white musk.</li>
</ul>
<h2>Bentley</h2>
<ul>
<li>[[babs|Bentley for Men Absolute Eau de Parfum]] (100ml): ginger and pink pepper, then papyrus, sandalwood and olibanum, over cedarwood, oud and amber. The darkest of the three Bentleys, with incense and oud.</li>
<li>[[binf|Bentley Infinite Eau de Toilette]] (100ml): grapefruit, cedar leaf and cardamom, then lavender, geranium and vetiver, over patchouli, cedarwood and amber.</li>
<li>[[bmom|Bentley Momentum Unlimited Eau de Toilette]] (100ml): grapefruit, green apple and cardamom, then cedarwood, vetiver and sandalwood, over leather, ambroxan and musk.</li>
</ul>
<h2>Which one should you choose?</h2>
<ul>
<li><strong>Smoky, sweet and warm:</strong> Mercedes-Benz Club Black.</li>
<li><strong>Incense and oud:</strong> Bentley Absolute.</li>
<li><strong>Fresh and green for every day:</strong> Mercedes-Benz Intense or Jaguar Ultimate Power.</li>
<li><strong>Aromatic woods:</strong> Mercedes-Benz Man Private, Bentley Infinite or Momentum Unlimited.</li>
<li><strong>Fruity and warm:</strong> Jaguar Classic Red.</li>
<li><strong>A gift with extras:</strong> the Mercedes-Benz Trio Nomade set or the Jaguar Classic gift set.</li>
</ul>
<h2>Good to know</h2>
<ul>
<li><strong>Buying a gift?</strong> See <a href="/collections/aftershave-gift-sets-for-him">aftershave gift sets for him</a> and our <a href="/blogs/journal/aftershave-under-50">aftershave under £50</a> guide.</li>
<li><strong>What the labels mean:</strong> read <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a>.</li>
<li><strong>Every bottle is 100% authentic</strong> and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop <a href="/collections/mercedes-benz">Mercedes-Benz</a>, <a href="/collections/jaguar">Jaguar</a> and <a href="/collections/bentley">Bentley</a> fragrances, or browse <a href="/collections/perfume-for-men">perfume for men</a>.</p>""",
    "faq": [
        ["What does Mercedes-Benz Club Black smell like?",
         "It opens with bergamot, has incense and jasmine at the heart, and dries down to vanilla, benzoin, ambroxan and woody notes: smoky, sweet and smooth."],
        ["What is in the Mercedes-Benz Trio Nomade set?",
         "Three 30ml eau de parfums, Land, Sea and Air, in a leather case. Each scent has its own notes."],
        ["Which Bentley fragrance has oud?",
         "Bentley for Men Absolute Eau de Parfum, with ginger and pink pepper, then papyrus, sandalwood and olibanum, over cedarwood, oud and amber."],
        ["Which car-brand fragrance is the freshest?",
         "Jaguar Ultimate Power, with bergamot, lemon, mint, apple and green leaves, and Mercedes-Benz Intense, with citrus, violet leaf, galbanum and vetiver."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_car_brand_perfume_2026-12-04.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_car_brand_perfume_2026-12-04.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

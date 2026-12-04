"""Journal guide 'Maison Alhambra, Inaaya and Attar Collection' (user, 4 Dec 2026: 'Write and Publish All').
Why: ~25 Google landings on these houses in 14 days (Salvo, Philos Rosso, Pink Shimmer, Inaaya Amal + Nawaal,
Attar Floral Musk; Amal 1 add-to-bag), 2 Arabiyat Nyla orders in Nov. Facts = 'Fragrance notes' in each live
description. No 'dupe'/'inspired by'. NO PRICES. Usage: python3 tools/shopify/guide_arabian_houses.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
M, I, T = "maison-alhambra-", "inaaya-", "attar-collection-"
A = {
    "title": "Maison Alhambra, Inaaya and Attar Collection: Arabian perfume houses compared",
    "handle": "maison-alhambra-inaaya-attar-collection-guide",
    "tag": "Scent Studio",
    "summary": "Three Arabian perfume houses we stock, compared: Maison Alhambra (Salvo, Philos, Pink Shimmer, Baroque), Inaaya (Amal, Nawaal, Ghali) and Attar Collection (Floral Musk, Persian Gold), with the notes of each.",
    "mt": "Maison Alhambra, Inaaya & Attar Collection | Swansura",
    "md": "Maison Alhambra, Inaaya and Attar Collection compared: Salvo, Philos Rosso, Pink Shimmer, Inaaya Amal, Nawaal and Attar Floral Musk.",
    "pick": {
        "salvo": M + "salvo-eau-de-parfum-100ml",
        "rosso": M + "philos-rosso-eau-de-parfum-100ml",
        "pura": M + "philos-pura-eau-de-parfum-100ml",
        "opus": M + "philos-opus-noir-eau-de-parfum-100ml",
        "pink": M + "pink-shimmer-secret-eau-de-parfum-100ml",
        "pinki": M + "pink-shimmer-secret-intense-eau-de-parfum-100ml",
        "baroque": M + "baroque-la-rouge-eau-de-parfum-100ml",
        "baroquex": M + "baroque-la-rouge-extreme-eau-de-parfum-100ml",
        "galatea": M + "galatea-eau-de-parfum-100ml",
        "amal": I + "amal-eau-de-parfum-100ml",
        "nawaal": I + "nawaal-eau-de-parfum-100ml",
        "ghali": I + "ghali-eau-de-parfum-100ml",
        "sameer": I + "sameer-eau-de-parfum-100ml",
        "jasim": I + "jasim-eau-de-parfum-100ml",
        "musk": T + "floral-musk-eau-de-parfum-100ml",
        "persian": T + "the-persian-gold-eau-de-parfum-100ml",
        "areej": T + "areej-eau-de-parfum-100ml",
        "azalea": T + "azalea-eau-de-parfum-100ml",
    },
    "titles": {},
    "shop": ["salvo", "rosso", "pink", "baroque", "amal", "nawaal", "musk", "persian"],
    "body": """<p><strong>Maison Alhambra, Inaaya and Attar Collection</strong> are three Arabian perfume houses we stock, mostly in 100ml eau de parfum. Their scents lean on amber, vanilla, musk, saffron and sweet fruit, and the range is wide: there is something fresh and peppery, something rosy and sweet, and something warm and gourmand. Here is how the three compare and where to start.</p>
<h2>Maison Alhambra</h2>
<p>The largest of the three on our shelves, with more than twenty scents.</p>
<ul>
<li>[[salvo|Salvo]]: Calabrian bergamot and pepper; then Sichuan and pink pepper, lavender, vetiver, patchouli, geranium and elemi; over ambroxan, cedar and labdanum. Fresh, peppery and woody.</li>
<li>[[rosso|Philos Rosso]]: raspberry and Sicilian lemon, then jasmine and rose, over amber, vanilla and musk. Fruity and rosy. [[pura|Philos Pura]] is lighter and citrusy (orange, bergamot, lemon over white musk and vanilla); [[opus|Philos Opus Noir]] darker, with Turkish rose, leather and nutmeg over cedar, vanilla and patchouli.</li>
<li>[[pink|Pink Shimmer Secret]]: grapefruit, pineapple and strawberry, then red berries, peony, orchid and jasmine, over oakmoss, woods and musk. [[pinki|Pink Shimmer Secret Intense]] is simpler and sweeter: cherry, red peony and vanilla.</li>
<li>[[baroque|Baroque la Rouge]]: saffron and jasmine, then amberwood and ambergris, over fir resin and cedar. [[baroquex|Baroque la Rouge Extreme]] adds bitter almond to the saffron and finishes on ambergris, woods and musk.</li>
<li>[[galatea|Galatea]]: fruits, mate, cypress and thyme, then rose, orris and jasmine, over leather, cedar, vetiver, vanilla and amber.</li>
</ul>
<h2>Inaaya</h2>
<p>Inaaya's scents are sweeter and more gourmand.</p>
<ul>
<li>[[amal|Amal]]: lemon, strawberry and marshmallow, then coconut, nectarine blossom and sugar, over musk, ambroxan and vanilla. The sweetest here.</li>
<li>[[nawaal|Nawaal]]: cardamom and pink pepper, then pineapple and sage, over vanilla and amber. Spiced fruit.</li>
<li>[[ghali|Ghali]]: cardamom, almond, hazelnut and bergamot, then pear and white flowers, over nougat, cocoa, cream and vanilla bean.</li>
<li>[[sameer|Sameer]] (spiced honey, tobacco leaf, tonka) and [[jasim|Jasim]] (pink pepper, chestnut, clove, amber) are warmer and spicier.</li>
</ul>
<h2>Attar Collection</h2>
<ul>
<li>[[musk|Floral Musk]]: tagetes and jasmine, then amber, caramel and white musk, over sandalwood, myrrh and woods. Soft, warm and musky.</li>
<li>[[persian|The Persian Gold]]: powdery notes and tea rose, then rose syrup and caramel, over nutmeg, vanilla and patchouli. A sweet rose.</li>
<li>[[areej|Areej]] is powdery and floral (magnolia, Damask rose, talc, vanilla); [[azalea|Azalea]] is creamy, with ylang-ylang, orchid, heliotrope and marzipan over myrrh and sandalwood.</li>
</ul>
<h2>Where should you start?</h2>
<ul>
<li><strong>Fresh and peppery:</strong> Maison Alhambra Salvo.</li>
<li><strong>Fruity and rosy:</strong> Philos Rosso, Pink Shimmer Secret.</li>
<li><strong>Saffron and amber:</strong> Baroque la Rouge.</li>
<li><strong>Very sweet and gourmand:</strong> Inaaya Amal or Ghali.</li>
<li><strong>Soft and musky:</strong> Attar Collection Floral Musk.</li>
<li><strong>Sweet rose:</strong> The Persian Gold.</li>
</ul>
<h2>Good to know</h2>
<ul>
<li><strong>More Arabian houses:</strong> read our <a href="/blogs/journal/lattafa-khamrah-qahwa-arabian-perfume">Lattafa and Arabian perfume guide</a>, the <a href="/blogs/journal/al-haramain-amber-oud-editions">Al Haramain Amber Oud guide</a> and <a href="/blogs/journal/armaf-club-de-nuit-guide">Armaf Club de Nuit compared</a>.</li>
<li><strong>Want oud?</strong> Few of these list oud. See our <a href="/blogs/journal/oud-perfume-under-60">oud perfume under £60</a> guide.</li>
<li><strong>Every bottle is 100% authentic</strong> and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop <a href="/collections/maison-alhambra">Maison Alhambra</a>, <a href="/collections/inaaya">Inaaya</a> and <a href="/collections/attar-collection">Attar Collection</a>, or browse all <a href="/collections/arabian-perfume">Arabian perfume</a>.</p>""",
    "faq": [
        ["What does Maison Alhambra Salvo smell like?",
         "Salvo opens with Calabrian bergamot and pepper, has Sichuan and pink pepper, lavender, vetiver, patchouli, geranium and elemi in the heart, and dries down to ambroxan, cedar and labdanum."],
        ["Which of these Arabian perfumes is the sweetest?",
         "Inaaya Amal, with strawberry, marshmallow, coconut and sugar over musk and vanilla. Inaaya Ghali, with nougat, cocoa and cream, is close behind."],
        ["What is the difference between Pink Shimmer Secret and Pink Shimmer Secret Intense?",
         "Pink Shimmer Secret is a fruity floral with grapefruit, pineapple, strawberry, peony and jasmine over oakmoss and musk. The Intense is simpler: cherry, red peony and vanilla."],
        ["What does Attar Collection Floral Musk smell like?",
         "Tagetes and jasmine at the top, amber, caramel and white musk at the heart, and sandalwood, myrrh and woods in the base."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_arabian_houses_2026-12-04.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_arabian_houses_2026-12-04.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

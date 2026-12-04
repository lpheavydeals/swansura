"""Journal guide 'Ferragamo Tuscan Creations compared' (user, 4 Dec 2026: 'Write and Publish All').
Why: ~6 Google landings on Tuscan Creations in 14 days (La Corte 3, Gentil Suono 2, Punta Ala, La Commedia),
Ferragamo brand-page add-to-bag. All 12 Tuscan Creations in stock. Facts = 'Fragrance notes' in each live
description. NO PRICES. Usage: python3 tools/shopify/guide_tuscan_creations.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
T = "salvatore-ferragamo-tuscan-creations-"
names = ["la-corte", "gentil-suono", "punta-ala", "bianco-di-carrara", "la-commedia", "viola-essenziale", "terra-rossa",
         "orto-delle-spezie", "arte-orafa", "rinascimento", "vendemmia", "e-pur-si-muove"]
A = {
    "title": "Ferragamo Tuscan Creations: La Corte, Gentil Suono, Punta Ala and all 12 scents compared",
    "handle": "ferragamo-tuscan-creations-guide",
    "tag": "Scent Studio",
    "summary": "All twelve Salvatore Ferragamo Tuscan Creations eau de parfums we stock, grouped by mood, with the notes of each and how to choose.",
    "mt": "Ferragamo Tuscan Creations: 12 Scents Compared | Swansura",
    "md": "Salvatore Ferragamo Tuscan Creations compared: La Corte, Gentil Suono, Punta Ala, Bianco di Carrara, La Commedia and more, by mood.",
    "pick": {n.replace("-", "_"): T + n + "-eau-de-parfum-100ml" for n in names},
    "titles": {},
    "shop": ["la_corte", "gentil_suono", "punta_ala", "bianco_di_carrara", "la_commedia", "viola_essenziale", "terra_rossa", "orto_delle_spezie"],
    "body": """<p><strong>Ferragamo Tuscan Creations</strong> is Salvatore Ferragamo's collection of 100ml eau de parfums named after places and ideas from Tuscany. We stock all twelve. They range from sunny citrus to white florals, spiced woods and oud. Here they are grouped by mood, with the notes of each.</p>
<h2>Fresh and citrus</h2>
<ul>
<li>[[punta_ala|Punta Ala]]: bergamot, mandarin, lemon and neroli, then olive leaves and jasmine, over cedarwood, vetiver, patchouli and musk. Bright and green, a scent for warm days.</li>
<li>[[vendemmia|Vendemmia]]: citrus, Italian bergamot and peach, then mandarin, jasmine and fig, over ambrox, sandalwood and tonka bean. Fruity and soft.</li>
<li>[[e_pur_si_muove|E Pur Si Muove]]: mineral notes, aldehydes and pink pepper, then clary sage, rose and cedar, over musk. Clean and airy.</li>
</ul>
<h2>Floral and powdery</h2>
<ul>
<li>[[la_corte|La Corte]]: Indian jasmine, almond milk, freesia and white lily, then Madagascar jasmine and white lily, over white amber, cashmere wood and Bourbon vanilla. A creamy white floral.</li>
<li>[[bianco_di_carrara|Bianco di Carrara]]: ambrette, Calabrian bergamot and white pepper, then iris, heliotrope and violet, over white suede, tonka and amber. Soft and powdery.</li>
<li>[[viola_essenziale|Viola Essenziale]]: mimosa, peach and lychee, then iris, heliotrope and lily, over vetiver, patchouli and vanilla.</li>
<li>[[rinascimento|Rinascimento]]: mandarin, basil and green pepper, then lily, tuberose and iris butter, over sandalwood and vetiver.</li>
</ul>
<h2>Spiced and woody</h2>
<ul>
<li>[[gentil_suono|Gentil Suono]]: geranium, black pepper and mandarin, then myrrh, plum and labdanum, over olibanum, Bourbon vetiver and cedar. Resinous and warm.</li>
<li>[[la_commedia|La Commedia]]: bitter orange, grapefruit and cardamom, then akigalawood, nutmeg and chilli pepper, over tonka, amber wood, vetiver and leather. Spicy and bright.</li>
<li>[[terra_rossa|Terra Rossa]]: bergamot, bitter orange and rose, then cypress, labdanum and patchouli, over amber and tonka bean. Earthy amber.</li>
</ul>
<h2>Oud</h2>
<ul>
<li>[[orto_delle_spezie|Orto delle Spezie]]: dates, saffron and nutmeg, then labdanum, cedar and sandalwood, over agarwood (oud). Rich and spiced.</li>
<li>[[arte_orafa|Arte Orafa]]: bergamot, lemon and cardamom, then raspberry, orange blossom and olibanum, over oud, opoponax and vetiver. Fruitier and lighter than Orto delle Spezie.</li>
</ul>
<h2>Which Tuscan Creation should you choose?</h2>
<ul>
<li><strong>Sunny and fresh:</strong> Punta Ala.</li>
<li><strong>Creamy white flowers:</strong> La Corte.</li>
<li><strong>Soft and powdery:</strong> Bianco di Carrara or Viola Essenziale.</li>
<li><strong>Warm resins:</strong> Gentil Suono.</li>
<li><strong>Spice and leather:</strong> La Commedia.</li>
<li><strong>Oud:</strong> Orto delle Spezie, or Arte Orafa for a fruitier take.</li>
</ul>
<h2>Good to know</h2>
<ul>
<li><strong>Size:</strong> every Tuscan Creation we stock is a 100ml eau de parfum.</li>
<li><strong>Niche scents:</strong> the collection sits in our <a href="/collections/niche-perfume">niche perfume</a> range. For more oud, read our <a href="/blogs/journal/oud-perfume-guide">oud perfume guide</a>.</li>
<li><strong>Every bottle is 100% authentic</strong> and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop every <a href="/collections/salvatore-ferragamo">Salvatore Ferragamo</a> fragrance, including Signorina and the leather gift sets.</p>""",
    "faq": [
        ["What is Ferragamo Tuscan Creations?",
         "A collection of Salvatore Ferragamo eau de parfums named after places and ideas from Tuscany. We stock all twelve, each in 100ml."],
        ["What does Ferragamo La Corte smell like?",
         "A creamy white floral: Indian and Madagascar jasmine, almond milk, freesia and white lily over white amber, cashmere wood and Bourbon vanilla."],
        ["Which Tuscan Creations contain oud?",
         "Orto delle Spezie, with dates, saffron and nutmeg over agarwood, and Arte Orafa, with raspberry, orange blossom and olibanum over oud, opoponax and vetiver."],
        ["Which Tuscan Creation is the freshest?",
         "Punta Ala, with bergamot, mandarin, lemon and neroli, olive leaves and jasmine, over cedarwood, vetiver and musk."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_tuscan_creations_2026-12-04.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_tuscan_creations_2026-12-04.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

"""Journal guide 'Ferragamo Arte Orafa' (user, 18 Dec 2026: sold twice 1–18 Dec, highest single-bottle price).
Facts = live descriptions (18 Dec). NO PRICES. Usage: python3 tools/shopify/guide_arte_orafa.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Ferragamo Arte Orafa: what it smells like, who it suits, and how it compares",
    "handle": "ferragamo-arte-orafa-guide",
    "tag": "Scent Studio",
    "summary": "Salvatore Ferragamo Tuscan Creations Arte Orafa explained: its citrus, raspberry, olibanum and oud notes, when to wear it, and how it compares with Orto delle Spezie, Gentil Suono and La Commedia.",
    "mt": "Ferragamo Arte Orafa: Notes & How It Compares | Swansura",
    "md": "Ferragamo Tuscan Creations Arte Orafa explained: citrus, raspberry, olibanum and oud, and how it compares with the other Tuscan scents.",
    "pick": {
        "arte": "salvatore-ferragamo-tuscan-creations-arte-orafa-eau-de-parfum-100ml",
        "orto": "salvatore-ferragamo-tuscan-creations-orto-delle-spezie-eau-de-parfum-100ml",
        "gentil": "salvatore-ferragamo-tuscan-creations-gentil-suono-eau-de-parfum-100ml",
        "commedia": "salvatore-ferragamo-tuscan-creations-la-commedia-eau-de-parfum-100ml",
        "terra": "salvatore-ferragamo-tuscan-creations-terra-rossa-eau-de-parfum-100ml",
        "incense": "chopard-black-incense-malaki-eau-de-parfum-80ml-luxury-unisex-incense-fragrance",
        "bukhoor": "thomas-kosmala-no-9-bukhoor-elixir-de-parfum-100ml",
        "oudm": "chopard-oud-malaki-eau-de-parfum-80ml-luxury-men-s-oud-fragrance",
    },
    "titles": {},
    "shop": ["arte", "orto", "gentil", "commedia", "terra", "incense", "bukhoor", "oudm"],
    "body": """<p><strong>Quick answer:</strong> <strong>Ferragamo Arte Orafa</strong> is a unisex woody eau de parfum from the Tuscan Creations collection. Bergamot, lemon and cardamom open it, raspberry, Tunisian orange blossom and olibanum (frankincense) form the heart, and oud, opoponax and vetiver sit underneath. It is bright at first, then fruity and resinous, then dark and warm: an evening and cold-weather scent that suits anyone. We stock it in a 100ml bottle. The notes below come from our product page.</p>

<h2>What does Arte Orafa smell like?</h2>
<ul>
<li><strong>Top notes:</strong> bergamot, lemon, cardamom.</li>
<li><strong>Heart notes:</strong> raspberry, Tunisian orange blossom, olibanum.</li>
<li><strong>Base notes:</strong> oud, opoponax, vetiver.</li>
</ul>
<p>Cardamom gives the citrus opening a warm, aromatic lift. In the heart, incense-like olibanum meets raspberry and orange blossom, and the fruit softens the smokier notes. The base of oud, sweet opoponax resin and earthy vetiver gives a dark, warm finish.</p>

<h2>Who is it for, and when to wear it?</h2>
<p>[[arte|Arte Orafa]] is listed as unisex. It suits evenings, special occasions and autumn and winter, and it is a good choice for someone who likes incense and oud but wants a little fruit to soften them.</p>

<h2>How it compares with the other Tuscan Creations</h2>
<ul>
<li><strong>[[orto|Orto delle Spezie]]:</strong> dates, saffron and nutmeg, then labdanum, cedar and sandalwood, over agarwood (oud). Sweeter and spicier, with no fruit-and-flower heart.</li>
<li><strong>[[gentil|Gentil Suono]]:</strong> geranium, black pepper and mandarin, then myrrh, plum and labdanum, over olibanum, vetiver and cedar. The closest in mood: resinous and smoky, with plum in place of raspberry, but no oud.</li>
<li><strong>[[commedia|La Commedia]]:</strong> bitter orange, grapefruit and cardamom, then akigalawood, nutmeg and chilli pepper, over tonka, amber wood, vetiver and leather. Spicier and more leathery.</li>
<li><strong>[[terra|Terra Rossa]]:</strong> bergamot, bitter orange and rose, then cypress, labdanum and patchouli, over amber and tonka. Earthy rather than smoky.</li>
</ul>
<p>All twelve Tuscan Creations are compared in our <a href="/blogs/journal/ferragamo-tuscan-creations-guide">Ferragamo Tuscan Creations guide</a>.</p>

<h2>Other incense and oud scents in a similar mood</h2>
<p>These are different perfumes, not copies:</p>
<ul>
<li><strong>[[incense|Chopard Black Incense Malaki]]:</strong> incense and spices, then oud and leather, over amber, woods and resins.</li>
<li><strong>[[oudm|Chopard Oud Malaki]]:</strong> grapefruit, lavender and artemisia, then tobacco, spices and leather, over oud, ambergris and dark woods. For men.</li>
<li><strong>[[bukhoor|Thomas Kosmala No. 9 Bukhoor]]:</strong> woody notes, then smoke, over oud, amber and musk.</li>
</ul>
<p>More in our <a href="/blogs/journal/oud-perfume-guide">oud perfume guide</a> and <a href="/blogs/journal/chopard-malaki-guide">Chopard Malaki guide</a>.</p>

<h2>Good to know</h2>
<ul>
<li>Arte Orafa is an eau de parfum; our guide to <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a> explains the labels.</li>
<li>Every bottle is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop all <a href="/collections/salvatore-ferragamo">Salvatore Ferragamo</a> or browse <a href="/collections/oud-perfume">oud perfume</a>.</p>""",
    "faq": [
        ["What does Ferragamo Arte Orafa smell like?", "Bergamot, lemon and cardamom, then raspberry, orange blossom and olibanum, over oud, opoponax and vetiver: bright, then resinous and warm."],
        ["Is Arte Orafa for men or women?", "It is listed as unisex."],
        ["Does Arte Orafa contain oud?", "Yes, oud is one of its base notes, with opoponax and vetiver."],
        ["Which Tuscan Creations scent is closest to Arte Orafa?", "Gentil Suono shares the resinous, incense-like mood (myrrh, labdanum, olibanum), with plum in place of raspberry and no oud."],
    ],
    "read": 3,
}
ALL = json.load(open(sys.argv[1]))
build(A, ALL, "guide_arte_orafa_2026-12-18.jsonl")

"""Journal guide 'Classic men's aftershaves: Davidoff, Azzaro, Antonio Banderas and Ralph Lauren' (user, 10 Dec 2026: 'Write and Publish All').
Why: ralph lauren perfume 3,600/mo, polo blue 880, polo red 590; gift-buyer brands before Christmas; 15 in stock.
Facts = the 'Fragrance notes' in each live description. NO PRICES in the text.
Usage: python3 tools/shopify/guide_mens_classics.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
A = {
    "title": "Classic men’s aftershaves: Davidoff, Azzaro, Antonio Banderas and Ralph Lauren Polo compared",
    "handle": "classic-mens-aftershave-guide",
    "tag": "Gift guide",
    "summary": "Four well-known men’s fragrance houses side by side: Davidoff The Game, Champion and Indigo, Azzaro Chrome Legend and The Most Wanted, Antonio Banderas Diavolo and Power of Seduction, and Ralph Lauren Polo Red and Cologne Intense.",
    "mt": "Classic Men’s Aftershave: Davidoff, Azzaro & Polo | Swansura",
    "md": "Davidoff, Azzaro, Antonio Banderas and Ralph Lauren Polo aftershaves compared by notes, grouped fresh, aromatic and warm, with how to choose a gift.",
    "pick": {
        "game": "davidoff-the-game-eau-de-toilette-100ml-men-s-woody-aromatic-fragrance",
        "indigo": "davidoff-indigo-eau-de-toilette-110ml-men-s-aromatic-fougere-fragrance",
        "champion": "davidoff-champion-eau-de-toilette-90ml-men-s-fresh-woody-aromatic-fragrance",
        "mwparfum": "azzaro-the-most-wanted-parfum-100ml-men-s-warm-spicy-amber-fragrance",
        "mwset": "azzaro-the-most-wanted-eau-de-toilette-intense-gift-set-100ml-2x10ml-men-s-fragrance-set",
        "chrome": "azzaro-chrome-legend-eau-de-toilette-125ml-men-s-fresh-aromatic-fragrance",
        "chrome75": "azzaro-chrome-legend-eau-de-toilette-75ml-men-s-fresh-aromatic-fragrance",
        "power": "antonio-banderas-power-of-seduction-eau-de-toilette-50ml-men-s-fresh-aromatic-fragrance",
        "diavolo": "antonio-banderas-diavolo-eau-de-toilette-100ml-men-s-warm-spicy-woody-fragrance",
        "redparfum": "ralph-lauren-polo-red-parfum-75ml",
        "rededt": "ralph-lauren-polo-red-eau-de-toilette-refillable-125ml",
        "cologne": "ralph-lauren-polo-cologne-intense-59ml",
        "blue": "ralph-lauren-polo-blue-eau-de-toilette-refillable-75ml",
    },
    "soldout": ["blue"],
    "titles": {},
    "shop": ["rededt", "chrome", "game", "mwset", "diavolo", "cologne", "champion", "redparfum"],
    "body": """<p>Some men’s fragrances are easy gifts because the name is already familiar: Davidoff, Azzaro, Antonio Banderas and Ralph Lauren Polo. Each house makes several scents, though, and they are not all alike. This guide puts the ones we stock side by side, grouped by style, with the notes from each product page, so you can match the bottle to the person.</p>

<h2>Fresh and citrus</h2>
<ul>
<li><strong>[[champion|Davidoff Champion]]</strong>: lemon and bergamot, then clary sage and galbanum, over cedarwood and oakmoss. Sporty and clean.</li>
<li><strong>[[chrome|Azzaro Chrome Legend]]</strong>: green apple, tea and bitter orange, then moss and tonka bean, over cedarwood and musk. Juicy and bright, in 125ml and [[chrome75|75ml]].</li>
<li><strong>[[cologne|Ralph Lauren Polo Cologne Intense]]</strong>: basil, mint and grapefruit, then clary sage, violet leaf and thyme, over patchouli, ambroxan and vetiver. Cool, green and herbal.</li>
<li><strong>[[power|Antonio Banderas Power of Seduction]]</strong>: bergamot and apple, then lavender, clary sage and artemisia, over patchouli, moss, amber and woods. Fresh with an aromatic heart, an easy everyday scent.</li>
</ul>
<p>[[blue|Ralph Lauren Polo Blue]] (cucumber, melon and mandarin over musk, woods and suede) is sold out at the moment; use <em>Notify me when back</em> on its page if you would like an email when it returns.</p>

<h2>Aromatic and woody</h2>
<ul>
<li><strong>[[game|Davidoff The Game]]</strong>: just three notes, juniper berries, iris and ebony wood. Simple and smooth.</li>
<li><strong>[[indigo|Davidoff Indigo]]</strong>: peppermint, lavender and sandalwood. A crisp, cooling fougère.</li>
<li><strong>[[mwset|Azzaro The Most Wanted Eau de Toilette Intense gift set]]</strong>: bergamot essence, lavender and a moss liquor accord. The set holds a 100ml bottle and two 10ml travel sprays, so it comes ready to give.</li>
</ul>

<h2>Warm and spicy</h2>
<ul>
<li><strong>[[rededt|Ralph Lauren Polo Red Eau de Toilette]]</strong>: cranberry, grapefruit and Italian lemon, then saffron and sage, over amber, coffee and woodsy notes. Fruity and warm, in a 125ml refillable bottle.</li>
<li><strong>[[redparfum|Ralph Lauren Polo Red Parfum]]</strong>: bergamot, blood orange and pink pepper, then orris, absinthe and lavender, over musk, cedar and opoponax. A different take on Polo Red, more herbal and powdery.</li>
<li><strong>[[mwparfum|Azzaro The Most Wanted Parfum]]</strong>: ginger, woody notes and bourbon vanilla. The sweetest scent in this guide.</li>
<li><strong>[[diavolo|Antonio Banderas Diavolo]]</strong>: bergamot, mandarin orange and green notes, then pepper, geranium and patchouli, over leather, sandalwood and musk. Spicy and woody, in 100ml and 200ml.</li>
</ul>

<h2>How to choose a gift</h2>
<ul>
<li><strong>For the office or the gym:</strong> Champion, Chrome Legend or Polo Cologne Intense.</li>
<li><strong>For someone who likes barbershop scents:</strong> Indigo, The Most Wanted Intense or Power of Seduction.</li>
<li><strong>For evenings:</strong> Polo Red Parfum, The Most Wanted Parfum or Diavolo.</li>
<li><strong>If you only know he likes Polo Red:</strong> the eau de toilette is the fruity, warm original; the Parfum is a different, herbal scent, not a stronger copy.</li>
</ul>
<p>Not sure of his taste? A miniature set lets him try several scents: see our <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a>.</p>

<h2>Buying them at Swansura</h2>
<p>Every bottle is 100% authentic and ships from the UK, with free UK delivery over £40. See the full ranges on our <a href="/collections/davidoff">Davidoff</a>, <a href="/collections/azzaro">Azzaro</a>, <a href="/collections/antonio-banderas">Antonio Banderas</a> and <a href="/collections/ralph-lauren">Ralph Lauren</a> pages, our <a href="/collections/aftershave-gift-sets-for-him">aftershave gift sets</a>, or more men’s scents in our <a href="/blogs/journal/aftershave-under-50">aftershave by scent type guide</a>.</p>
""",
    "faq": [
        ["What is the difference between Polo Red Eau de Toilette and Polo Red Parfum?", "The eau de toilette opens with cranberry, grapefruit and lemon over amber, coffee and woods. The Parfum is a different scent: bergamot, blood orange and pink pepper, then orris, absinthe and lavender, over musk, cedar and opoponax."],
        ["Which of these aftershaves is the freshest?", "Davidoff Champion (lemon, bergamot, clary sage), Azzaro Chrome Legend (green apple, tea, bitter orange) and Polo Cologne Intense (basil, mint, grapefruit)."],
        ["Which one comes as a gift set?", "The Azzaro The Most Wanted Eau de Toilette Intense gift set, with a 100ml bottle and two 10ml travel sprays. See our aftershave gift sets page for more."],
        ["Are these aftershaves genuine?", "Yes. Every bottle we sell is 100% authentic and ships from the UK, with free UK delivery on orders over £40."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_mens_classics_2026-12-10.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_mens_classics_2026-12-10.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

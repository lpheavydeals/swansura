"""Journal guide 'Hermès perfume: the Jardins collection compared' (user, 18 Dec 2026).
Why: all Hermès listings in stock; no Hermès guide. Only the first Cythère listing is linked (duplicate listing).
Facts = live descriptions (18 Dec). NO PRICES. Usage: python3 tools/shopify/guide_hermes.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Hermès perfume: Un Jardin à Cythère, en Méditerranée, sur le Toit and the Jardins set compared",
    "handle": "hermes-jardins-perfume-guide",
    "tag": "Scent Studio",
    "summary": "Hermès Jardins fragrances compared by their notes: Un Jardin à Cythère, Un Jardin en Méditerranée and Un Jardin sur le Toit in 15ml, plus the four-scent miniature set.",
    "mt": "Hermès Jardins Perfume Compared: Cythère & More | Swansura",
    "md": "Hermès Jardins perfume compared: Un Jardin à Cythère, en Méditerranée and sur le Toit by their notes, plus the Hermès 4 x 7.5ml miniature set.",
    "pick": {
        "cythere": "hermes-un-jardin-a-cythere-eau-de-toilette-15ml-miniature-unisex-fragrance",
        "med": "hermes-un-jardin-en-mediterranee-eau-de-toilette-15ml-miniature-unisex-fragrance",
        "toit": "hermes-un-jardin-sur-le-toit-eau-de-toilette-15ml-miniature-unisex-fragrance",
        "set": "hermes-miniature-edt-gift-set-4-x-7-5ml-unisex-fragrances",
        "colonia": "acqua-di-parma-colonia-pura-eau-de-cologne-20ml-unisex",
        "drop": "issey-miyake-a-drop-dissey-eau-de-parfum-fraiche-90ml",
        "magnolia": "issey-miyake-leau-dissey-eau-magnolia-eau-de-toilette-intense",
        "jasmin": "chloe-nomade-jasmin-naturel-intense-eau-de-parfum-50ml-women-s-floral-woody-fragrance",
    },
    "titles": {},
    "shop": ["cythere", "med", "toit", "set", "colonia", "drop", "magnolia", "jasmin"],
    "body": """<p><strong>Quick answer:</strong> the Hermès <strong>Jardins</strong> ("gardens") fragrances are light, unisex eaux de toilette, each built around a garden. <strong>Un Jardin à Cythère</strong> is citrus, pistachio and olive wood; <strong>Un Jardin en Méditerranée</strong> is fig and citrus; <strong>Un Jardin sur le Toit</strong> is apple, pear and rose. We stock them as 15ml miniatures, and the <strong>Hermès miniature set</strong> holds four Jardins in 7.5ml. The notes below come from our product pages.</p>

<h2>The Hermès Jardins at a glance</h2>
<ul>
<li><strong>Un Jardin à Cythère:</strong> fresh, green and softly nutty.</li>
<li><strong>Un Jardin en Méditerranée:</strong> fig, citrus and flowers.</li>
<li><strong>Un Jardin sur le Toit:</strong> crisp fruit, rose and grass.</li>
</ul>
<p>All three are unisex eaux de toilette in 15ml bottles, a handy size for a bag or for trying a scent before a larger bottle.</p>

<h2>Un Jardin à Cythère</h2>
<p>[[cythere|Hermès Un Jardin à Cythère]] is inspired by the Greek island of Kythira. Bright citrus opens it, then grasses and fresh pistachio, over olive wood. It is airy and green with a soft, nutty warmth, easy to wear all year.</p>

<h2>Un Jardin en Méditerranée</h2>
<p>[[med|Hermès Un Jardin en Méditerranée]] is built around fig, with citrus notes, floral accords and a woody base. It feels sunny and natural, a good choice for spring and summer days.</p>

<h2>Un Jardin sur le Toit</h2>
<p>[[toit|Hermès Un Jardin sur le Toit]] opens with crisp apple and pear, then rose and green grass, over soft woody notes. It is the fruitiest of the three, clean and modern.</p>

<h2>The Hermès miniature set</h2>
<p>The [[set|Hermès Miniature EDT Gift Set]] holds four 7.5ml eaux de toilette: Un Jardin à Cythère, Un Jardin sur le Nil, Le Jardin de Monsieur Li and Un Jardin sur la Lagune. Our page describes the set as fresh, citrus, floral and woody; it lists notes for Cythère only, so ask us if you would like more on the other three. It makes an easy gift or a way to find your favourite. More sets are in our <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a>.</p>

<h2>Which Hermès Jardin should you choose?</h2>
<ul>
<li><strong>Green and nutty:</strong> Un Jardin à Cythère.</li>
<li><strong>Fig and citrus:</strong> Un Jardin en Méditerranée.</li>
<li><strong>Fruity and rosy:</strong> Un Jardin sur le Toit.</li>
<li><strong>Not sure, or buying a gift:</strong> the four-scent miniature set.</li>
</ul>

<h2>Other fresh scents in a similar mood</h2>
<p>These are different perfumes, not copies, but they share the light, natural style:</p>
<ul>
<li><strong>[[colonia|Acqua di Parma Colonia Pura]]:</strong> bergamot, orange and petitgrain, then jasmine sambac, narcissus and coriander, over musk, cedarwood and patchouli. Unisex. Our <a href="/blogs/journal/acqua-di-parma-guide">Acqua di Parma guide</a> has more.</li>
<li><strong>[[drop|Issey Miyake A Drop d'Issey]]:</strong> a rain accord, then lilac and Damask rose, over sandalwood and musk.</li>
<li><strong>[[magnolia|Issey Miyake L'Eau d'Issey Eau & Magnolia]]:</strong> bergamot, then magnolia and rose, over sandalwood and musk. Our <a href="/blogs/journal/issey-miyake-leau-dissey-guide">L'Eau d'Issey guide</a> compares the range.</li>
<li><strong>[[jasmin|Chloé Nomade Jasmin Naturel Intense]]:</strong> a floral woody eau de parfum; our <a href="/blogs/journal/chloe-perfume-guide">Chloé guide</a> compares the Nomade family.</li>
</ul>

<h2>Good to know</h2>
<ul>
<li>An eau de toilette is lighter than an eau de parfum; our guide to <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a> explains the labels.</li>
<li>For more light scents to share, read our <a href="/blogs/journal/unisex-perfume-under-50">unisex perfume guide</a>.</li>
<li>Every bottle is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop every <a href="/collections/hermes">Hermès</a> fragrance, or browse <a href="/collections/unisex-perfume">unisex perfume</a> and <a href="/collections/travel-size-minis">travel-size minis</a>.</p>""",
    "faq": [
        ["What does Hermès Un Jardin à Cythère smell like?", "Bright citrus, then grasses and fresh pistachio, over olive wood: fresh, green and softly nutty."],
        ["Are the Hermès Jardins unisex?", "Yes. Un Jardin à Cythère, en Méditerranée and sur le Toit are all listed as unisex eaux de toilette."],
        ["What is in the Hermès miniature set?", "Four 7.5ml eaux de toilette: Un Jardin à Cythère, Un Jardin sur le Nil, Le Jardin de Monsieur Li and Un Jardin sur la Lagune."],
        ["Which Hermès Jardin is the fruitiest?", "Un Jardin sur le Toit: apple and pear, then rose and green grass, over woody notes."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_hermes_2026-12-18.jsonl")

"""Journal guide 'Tiziana Terenzi: Kirke, Gold Rose Oudh, Kaff and the extraits compared' (user, 5 Dec 2026: 'Write and Publish All').
Why: kirke 720/mo + tiziana terenzi brand searches; 12 TT scents in stock. Facts = the 'Fragrance notes' in each live description.
Only one Caput Mundi listing is linked (two exist). NO PRICES. Usage: python3 tools/shopify/guide_tiziana_terenzi.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
A = {
    "title": "Tiziana Terenzi perfume: Kirke, Gold Rose Oudh, Kaff and the extraits compared",
    "handle": "tiziana-terenzi-perfume-guide",
    "tag": "Scent Studio",
    "summary": "The Tiziana Terenzi extraits we stock, grouped by mood: fruity Kirke and Saiph, warm Gold Rose Oudh and Caput Mundi, fresh Akragas and Deriva, and the two Anniversary scents.",
    "mt": "Tiziana Terenzi Perfume: Kirke, Kaff & More | Swansura",
    "md": "Tiziana Terenzi Kirke, Gold Rose Oudh, Kaff, Caput Mundi, Akragas and the Anniversary extraits compared by notes, so you can choose one.",
    "pick": {
        "kirke": "kirke-extrait-de-parfum-100ml-luxury-unisex-fruity-niche-perfume",
        "saiph": "saiph-extrait-de-parfum-100ml-luna-stars-gold-luxury-unisex-perfume",
        "borelli": "borelli-extrait-de-parfum-linea-tt-100ml-comete-collection-luxury-unisex-perfume",
        "gro": "gold-rose-oudh-extrait-de-parfum-100ml-luxury-unisex-oud-perfume",
        "caput": "caput-mundi-extrait-de-parfum-100ml-luxury-unisex-oud-perfume",
        "ecstasy": "ecstasy-extrait-de-parfum-100ml-luxury-unisex-niche-perfume",
        "kaff": "kaff-extrait-de-parfum-100ml-luxury-unisex-niche-perfume",
        "akragas": "akragas-extrait-de-parfum-100ml-classic-collection-unisex-niche-perfume",
        "draconis": "draconis-extrait-de-parfum-100ml-luxury-unisex-niche-perfume",
        "deriva": "sea-stars-collection-deriva-extrait-de-parfum-100ml",
        "casanova": "tiziana-terenzi-casanova-anniversary-extrait-de-parfum-100ml-unisex-luxury-niche-perfume",
        "chimaera": "tiziana-terenzi-chimaera-anniversary-extrait-de-parfum-100ml-unisex-luxury-niche-perfume",
        "andromeda": "andromeda-extrait-de-parfum-100ml-unisex-luxury-niche-perfume",
        "orion": "orion-extrait-de-parfum-100ml-luxury-unisex-niche-perfume",
        "white": "white-fire-extrait-de-parfum-100ml-luxury-unisex-niche-perfume",
        "porpora": "porpora-extrait-de-parfum-100ml-luna-collection-red-moon-luxury-unisex-perfume",
    },
    "soldout": ["andromeda", "orion", "white", "porpora"],
    "titles": {},
    "shop": ["kirke", "gro", "kaff", "caput", "akragas", "casanova", "chimaera", "saiph"],
    "body": """<p>Tiziana Terenzi is an Italian perfume house, and every scent we stock from it is an <strong>extrait de parfum</strong>, the strongest of the usual concentrations. All of them are sold as unisex. The names come from stars, myths and Italian places, which tells you little about the smell, so this guide groups them by mood and lists the notes we hold for each.</p>

<h2>Fruity and floral</h2>
<ul>
<li><strong>[[kirke|Kirke]]</strong>: passion fruit, peach, pear, raspberry, cassis and a sand accord, then lily of the valley, over musk, sandalwood, vanilla, patchouli and heliotrope. The best known of the range, and the fruitiest.</li>
<li><strong>[[saiph|Saiph]]</strong>: lemon, bergamot, rose and an airy note, then florals, green notes, cedar, orris and passion fruit, over patchouli, vanilla, musk, vetiver and amber.</li>
<li><strong>[[borelli|Borelli]]</strong>: bergamot, mandarin, frangipani and aldehydes, then tuberose, rose, ylang, violet and lily of the valley, over birch, ebony, musk and sandalwood. A big white-flower scent.</li>
</ul>

<h2>Warm, rose and oud</h2>
<ul>
<li><strong>[[gro|Gold Rose Oudh]]</strong>: bergamot, fir and smoky ember notes, then rose, patchouli and black pepper, over oud, amber, sandalwood, musk and honey.</li>
<li><strong>[[caput|Caput Mundi]]</strong>: rose, iris, lily of the valley and cabreuva, then saffron, oud, patchouli, sandalwood and orris, over ambergris, oud, agarwood, cashmere wood and cedar. The deepest oud scent in the range; our <a href="/blogs/journal/oud-perfume-guide">oud perfume guide</a> explains what oud is.</li>
<li><strong>[[ecstasy|Ecstasy]]</strong>: pine, spruce and a mineral note, then incense, patchouli and rose, over sandalwood, amber, tonka, labdanum and musk.</li>
<li><strong>[[kaff|Kaff]]</strong>: bergamot, juniper and white iris, then lavender, magnolia, orris and leather, over amber, musk, sandalwood, cedar and vetiver.</li>
</ul>

<h2>Fresh and aromatic</h2>
<ul>
<li><strong>[[akragas|Akragas]]</strong>: myrtle, seaweed, grapefruit and neroli, then a salt accord, Atlas cedar, red thyme and geranium, over musk, benzoin, patchouli and vanilla. A Mediterranean, sea-air scent.</li>
<li><strong>[[deriva|Deriva]]</strong> (Sea Stars Collection): bergamot, lemon and marine notes, then herbs, florals and spices, over amber, musk and woods.</li>
<li><strong>[[draconis|Draconis]]</strong>: bergamot, lemon, grapefruit and neroli, then geranium, jasmine, lavender and spices, over amber, musk, patchouli, vetiver and woods.</li>
</ul>

<h2>The two Anniversary extraits</h2>
<ul>
<li><strong>[[casanova|Casanova Anniversary]]</strong>: powdery notes, fig leaf, orchid, bergamot and jasmine, then ambergris, myrrh, leather, cardamom, guaiac wood, pink pepper and vanilla, over white musk, ambroxan, cedar, amber, vetiver, tonka and oakmoss.</li>
<li><strong>[[chimaera|Chimaera Anniversary]]</strong>: black pepper, lemon, saffron and leather, then iris, peony, magnolia and rose, over oud, patchouli, tobacco, amber, caramel, vanilla and benzoin.</li>
</ul>

<h2>Sold out at the moment</h2>
<p>[[andromeda|Andromeda]], [[orion|Orion]], [[white|White Fire]] and [[porpora|Porpora]] are sold out right now, along with a few other Tiziana Terenzi scents. Use <em>Notify me when back</em> on a product page to get an email when it returns.</p>

<h2>Which Tiziana Terenzi should you choose?</h2>
<ul>
<li><strong>If you like fruity scents:</strong> Kirke, then Saiph.</li>
<li><strong>If you like rose and oud:</strong> Gold Rose Oudh, or Caput Mundi for a darker take.</li>
<li><strong>For warm weather:</strong> Akragas, Deriva or Draconis.</li>
<li><strong>If you like leather:</strong> Kaff, Casanova Anniversary or Chimaera Anniversary.</li>
<li><strong>If you love white flowers:</strong> Borelli.</li>
</ul>
<p>Extraits are concentrated, so start with a light spray on the skin and build from there. Our <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum guide</a> explains the difference between the labels.</p>

<h2>Buying Tiziana Terenzi at Swansura</h2>
<p>Every bottle is 100% authentic and ships from the UK, with free UK delivery over £40. See every scent on our <a href="/collections/tiziana-terenzi">Tiziana Terenzi page</a>, or browse more <a href="/collections/niche-perfume">niche perfume</a>.</p>
""",
    "faq": [
        ["What does Tiziana Terenzi Kirke smell like?", "Fruity: passion fruit, peach, pear, raspberry and cassis with a sand accord, a lily of the valley heart, and a base of musk, sandalwood, vanilla, patchouli and heliotrope."],
        ["Are Tiziana Terenzi perfumes unisex?", "All the Tiziana Terenzi scents we stock are sold as unisex extraits de parfum."],
        ["Which Tiziana Terenzi has oud?", "Gold Rose Oudh, Caput Mundi and Chimaera Anniversary list oud in their notes; Caput Mundi also lists agarwood."],
        ["Is Tiziana Terenzi at Swansura genuine?", "Yes. Every bottle we sell is 100% authentic and ships from the UK, with free UK delivery on orders over £40."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_tiziana_terenzi_2026-12-05.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_tiziana_terenzi_2026-12-05.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

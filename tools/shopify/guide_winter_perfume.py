"""Journal guide 'Winter perfume: warm amber, vanilla and spice scents' (user, 16 Dec 2026: 'Write and publish all 6').
Why: seasonal December-February topic; points to well-stocked amber/oud scents (Amber Oud Gold + Ruby sold this month).
Facts = live descriptions (16 Dec). No longevity or 'lasts longer in the cold' claims. NO PRICES.
Usage: python3 tools/shopify/guide_winter_perfume.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Winter perfume: warm amber, vanilla, spice and incense scents for cold months",
    "handle": "winter-perfume-guide",
    "tag": "Scent Studio",
    "summary": "Winter perfume explained: what makes a scent feel warm, and our picks in four moods, amber and resin, vanilla and gourmand, spice and tobacco, and incense and oud, with their notes from our product pages.",
    "mt": "Winter Perfume: Amber, Vanilla & Spice Scents | Swansura",
    "md": "Winter perfume guide: warm amber, vanilla, spice, tobacco and incense scents for cold months, grouped by mood with their notes.",
    "pick": {
        "ambermalaki": "chopard-amber-malaki-eau-de-parfum-80ml-luxury-unisex-amber-fragrance",
        "royalamber": "s-t-dupont-royal-amber-eau-de-parfum-100ml-unisex-amber-woody-fragrance",
        "moroccan": "dunhill-signature-collection-moroccan-amber-eau-de-parfum-100ml-men-s-amber-spicy-fragrance",
        "ambrenight": "fumeri-amber-night-unisex-eau-de-parfum-100ml",
        "ambermusk": "al-haramain-amber-musk-eau-de-parfum-100ml-luxury-unisex-amber-musk-fragrance",
        "eclipse": "natural-by-woods-eclipse-eau-de-parfum-with-travel-atomiser-100ml-5ml",
        "khamrah": "lattafa-khamrah-qahwa-eau-de-parfum-100ml",
        "teriaq": "lattafa-teriaq-eau-de-parfum-100ml",
        "devotion": "dolce-gabbana-devotion-eau-de-parfum-100ml-luxury-women-s-gourmand-fragrance",
        "candy": "thomas-kosmala-no-4-candy-eau-de-parfum-100ml",
        "hawas": "rasasi-hawas-elixir-eau-de-parfum-100ml",
        "ghali": "inaaya-ghali-eau-de-parfum-100ml",
        "lalique": "lalique-noir-premier-or-intemporel-1888-eau-de-parfum-100ml",
        "sensation": "adi-guru-sensation-eau-de-parfum-100ml",
        "joop": "joop-homme-le-parfum-75ml-men-s-warm-spicy-amber-fragrance",
        "habit": "guerlain-habit-rouge-eau-de-parfum-100ml-luxury-men-s-amber-woody-fragrance",
        "incense": "chopard-black-incense-malaki-eau-de-parfum-80ml-luxury-unisex-incense-fragrance",
        "bukhoor": "thomas-kosmala-no-9-bukhoor-elixir-de-parfum-100ml",
        "gentil": "salvatore-ferragamo-tuscan-creations-gentil-suono-eau-de-parfum-100ml",
        "royalnight": "natural-by-woods-royal-night-eau-de-parfum-with-travel-atomiser-100ml-5ml",
    },
    "titles": {},
    "shop": ["ambermalaki", "khamrah", "devotion", "royalamber", "lalique", "incense", "hawas", "royalnight"],
    "body": """<p><strong>Quick answer:</strong> a good <strong>winter perfume</strong> is built on warm notes: amber and resins, vanilla and tonka bean, spices such as cinnamon and cardamom, tobacco, incense or oud. They feel cosy with wool and dark evenings in a way bright citrus scents often do not. For amber try Chopard Amber Malaki, for vanilla Dolce &amp; Gabbana Devotion or Lattafa Khamrah Qahwa, for spice Lalique Noir Premier 1888, and for incense Chopard Black Incense Malaki. The notes below come from our product pages.</p>

<h2>What makes a perfume feel wintry?</h2>
<p>Perfumers describe scents in three layers: top notes you smell first, heart notes, and base notes that stay closest to the skin. Winter scents put their weight in the heart and base: <strong>amber</strong> (a warm, resinous accord built from materials such as labdanum and benzoin), <strong>vanilla and tonka bean</strong>, <strong>spices</strong>, <strong>tobacco and leather</strong>, and <strong>incense and oud</strong>. Many still open with citrus, which keeps the first spray bright.</p>

<h2>Amber and resin</h2>
<ul>
<li><strong>[[ambermalaki|Chopard Amber Malaki]]</strong>: orange blossom and frankincense, then amber and papyrus, over labdanum and Bourbon vanilla. Golden, smoky and smooth; unisex.</li>
<li><strong>[[royalamber|S.T. Dupont Royal Amber]]</strong>: spices and aromatic accords, then amber and resinous notes, over woods, musk and vanilla. Unisex.</li>
<li><strong>[[moroccan|Dunhill Signature Collection Moroccan Amber]]</strong>: citrus and spices, then amber and resinous accords, over woods, musk and warm spices. For men.</li>
<li><strong>[[ambrenight|Fumeri Ambre Night]]</strong>: warm spices and bergamot, then an amber accord and smoky woods, over vanilla, musk and sandalwood.</li>
<li><strong>[[ambermusk|Al Haramain Amber Musk]]</strong>: amber and floral notes, then musk and woods, over vanilla and resins. Softer than the rest.</li>
<li><strong>[[eclipse|Natural By Woods Eclipse]]</strong>: amber, woody notes and musk from start to finish, with no citrus opening.</li>
</ul>

<h2>Vanilla and gourmand</h2>
<ul>
<li><strong>[[khamrah|Lattafa Khamrah Qahwa]]</strong>: cinnamon, cardamom and ginger, then praline and candied fruits, over coffee, vanilla, tonka bean and benzoin. Our <a href="/blogs/journal/lattafa-khamrah-qahwa-arabian-perfume">Khamrah Qahwa guide</a> has more.</li>
<li><strong>[[teriaq|Lattafa Teriaq]]</strong>: caramel, bitter almond and apricot, then honey and rose, over leather, vanilla and labdanum.</li>
<li><strong>[[devotion|Dolce &amp; Gabbana Devotion]]</strong>: candied citrus and orange blossom over Madagascar vanilla. For women.</li>
<li><strong>[[candy|Thomas Kosmala No. 4 Candy]]</strong>: red fruits and cherry, then raspberry blossom and tiare flowers, over vanilla, cotton candy and caramel.</li>
<li><strong>[[hawas|Rasasi Hawas Elixir]]</strong>: mugwort, bergamot and mint, then dark chocolate, lavender and benzoin, over vanilla, tonka bean and white musk.</li>
<li><strong>[[ghali|Inaaya Ghali]]</strong>: cardamom, almond and hazelnut, then pear, freesia and jasmine, over nougat, cocoa, cream and vanilla bean.</li>
</ul>

<h2>Spice and tobacco</h2>
<ul>
<li><strong>[[lalique|Lalique Noir Premier Or Intemporel 1888]]</strong>: bergamot, black pepper and cardamom, then coffee, tobacco and violet, over patchouli, tolu balsam and vanilla.</li>
<li><strong>[[sensation|Adi Guru Sensation]]</strong>: tobacco leaf and spices, then tonka bean, tobacco blossom, vanilla and cacao pod, over dried fruits and woods.</li>
<li><strong>[[joop|Joop! Homme Le Parfum]]</strong>: lavender and cinnamon, then orange blossom and tonka bean, over vanilla, amber and woods. For men.</li>
<li><strong>[[habit|Guerlain Habit Rouge]]</strong>: citrus, then rose, patchouli and cinnamon, over leather, vanilla, amber and benzoin. For men.</li>
</ul>

<h2>Incense and oud</h2>
<ul>
<li><strong>[[incense|Chopard Black Incense Malaki]]</strong>: incense and spices, then oud and leather, over amber, woods and resins. Unisex.</li>
<li><strong>[[bukhoor|Thomas Kosmala No. 9 Bukhoor]]</strong>: woody notes, then smoke, over oud, amber and musk. An elixir de parfum.</li>
<li><strong>[[gentil|Ferragamo Tuscan Creations Gentil Suono]]</strong>: geranium, black pepper and mandarin, then myrrh, plum and labdanum, over olibanum, vetiver and cedar.</li>
<li><strong>[[royalnight|Natural By Woods Royal Night]]</strong>: saffron and cardamom, then rose and oud, over amber, sandalwood and musk. Our <a href="/blogs/journal/natural-by-woods-perfume-guide">Natural By Woods guide</a> compares the range.</li>
</ul>
<p>For more oud scents, read our <a href="/blogs/journal/oud-perfume-guide">oud perfume guide</a> and our <a href="/blogs/journal/al-haramain-amber-oud-editions">Al Haramain Amber Oud guide</a>.</p>

<h2>How to wear a winter perfume</h2>
<ul>
<li><strong>Start with less.</strong> Warm scents are fuller than fresh ones; one or two sprays on the neck or wrists is a good start, and you can add more.</li>
<li><strong>Spray skin, not wool.</strong> Fragrance can mark delicate fabrics, so spray before you dress.</li>
<li><strong>Layer with a body butter.</strong> Moisturised skin is a good base for perfume: our guide to <a href="/blogs/journal/layer-oud-with-body-butter">layering oud with body butter</a> shows how.</li>
</ul>

<h2>Good to know</h2>
<ul>
<li>Every bottle is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
<li>Skin feeling dry in the cold? Our <a href="/blogs/journal/winter-skincare-dry-skin">winter skincare guide</a> sets out a simple routine.</li>
</ul>
<p>Browse every <a href="/collections/scent-amber">amber fragrance</a> and <a href="/collections/oud-perfume">oud perfume</a>.</p>""",
    "faq": [
        ["What is a good winter perfume?", "Look for warm notes: amber, vanilla, tonka bean, spices, tobacco, incense or oud. Chopard Amber Malaki, Lattafa Khamrah Qahwa, Dolce & Gabbana Devotion and Lalique Noir Premier 1888 are good examples."],
        ["What is an amber perfume?", "Amber in perfume is a warm, resinous accord, usually built from materials such as labdanum, benzoin and vanilla, rather than fossilised amber. It gives a golden, cosy feel."],
        ["Can I wear a fresh perfume in winter?", "Yes, wear what you enjoy. Many people simply switch to warmer scents for dark evenings and keep a fresher one for daytime."],
        ["Are winter perfumes only for men?", "No. Many amber and incense scents are unisex, such as Chopard Amber Malaki, S.T. Dupont Royal Amber and Chopard Black Incense Malaki, and there are sweet vanilla scents made for women."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_winter_perfume_2026-12-16.jsonl")

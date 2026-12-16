"""Journal guide 'Chopard Malaki: Amber, Oud and Black Incense Malaki compared' (user, 16 Dec 2026).
Why: Chopard Malaki is purchase-backed (Amber Malaki #1027 via ChatGPT, Oud Malaki #1030 + #1056); no Chopard guide.
In stock 16 Dec: Amber / Oud / Black Incense Malaki, Imperiale Iris Malika, Gardens of Paradise 4x10ml set.
Facts = live descriptions. NO PRICES. Usage: python3 tools/shopify/guide_chopard_malaki.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Chopard Malaki perfume: Amber, Oud and Black Incense Malaki compared, plus Iris Malika",
    "handle": "chopard-malaki-guide",
    "tag": "Scent Studio",
    "summary": "Chopard's Malaki fragrances compared by their notes: Amber Malaki, Oud Malaki and Black Incense Malaki, plus Imperiale Iris Malika and the Gardens of Paradise discovery set.",
    "mt": "Chopard Malaki: Amber, Oud & Incense Compared | Swansura",
    "md": "Chopard Malaki compared: Amber Malaki, Oud Malaki and Black Incense Malaki by their notes, plus Iris Malika and the Gardens of Paradise set.",
    "pick": {
        "amber": "chopard-amber-malaki-eau-de-parfum-80ml-luxury-unisex-amber-fragrance",
        "oud": "chopard-oud-malaki-eau-de-parfum-80ml-luxury-men-s-oud-fragrance",
        "incense": "chopard-black-incense-malaki-eau-de-parfum-80ml-luxury-unisex-incense-fragrance",
        "iris": "chopard-imperiale-iris-malika-eau-de-parfum-100ml-luxury-women-s-floral-fragrance",
        "gardens": "chopard-gardens-of-paradise-discovery-set-4x10ml-luxury-unisex-eau-de-parfum-gift-set",
        "ambermusk": "al-haramain-amber-musk-eau-de-parfum-100ml-luxury-unisex-amber-musk-fragrance",
        "royalamber": "s-t-dupont-royal-amber-eau-de-parfum-100ml-unisex-amber-woody-fragrance",
        "bukhoor": "thomas-kosmala-no-9-bukhoor-elixir-de-parfum-100ml",
    },
    "titles": {},
    "shop": ["amber", "oud", "incense", "iris", "gardens", "ambermusk", "royalamber", "bukhoor"],
    "body": """<p><strong>Quick answer:</strong> Chopard's <strong>Malaki</strong> fragrances are rich eaux de parfum in an oriental style. <strong>Amber Malaki</strong> is golden and smooth, with frankincense, amber and Bourbon vanilla; <strong>Oud Malaki</strong> is the men's scent, fresh at first, then tobacco, leather and oud; <strong>Black Incense Malaki</strong> is the smokiest, with incense, oud and leather. Amber and Black Incense are unisex. The notes below come from our product pages.</p>

<h2>The Malaki fragrances at a glance</h2>
<ul>
<li><strong>Amber Malaki:</strong> warm and smooth, unisex, 80ml.</li>
<li><strong>Oud Malaki:</strong> fresh then dark and leathery, for men, 80ml.</li>
<li><strong>Black Incense Malaki:</strong> smoky and resinous, unisex, 80ml.</li>
<li><strong>Imperiale Iris Malika:</strong> a soft, powdery iris for women, 100ml.</li>
</ul>

<h2>Chopard Amber Malaki</h2>
<p>[[amber|Chopard Amber Malaki]] opens with orange blossom and frankincense, giving light and incense at the same time. Amber and papyrus form the heart, with papyrus adding a dry, woody thread, and labdanum and Bourbon vanilla round it off. The vanilla keeps the smoke smooth. It is one for colder months and evenings: dinners, the theatre, winter weddings. Unisex.</p>

<h2>Chopard Oud Malaki</h2>
<p>[[oud|Chopard Oud Malaki]] starts clean with grapefruit, lavender and artemisia, then turns darker as tobacco, spices and leather take over, over oud, ambergris and dark woods. The fresh opening makes it more approachable than many oud scents, and the leather and oud make it a natural choice for autumn and winter evenings. For men. Our <a href="/blogs/journal/oud-perfume-guide">oud perfume guide</a> explains what an oud note is.</p>

<h2>Chopard Black Incense Malaki</h2>
<p>[[incense|Chopard Black Incense Malaki]] puts smoke and spice first, with incense and spices on top, then oud and leather, over amber, woods and resins. It is the darkest of the three, and a good step for anyone who usually wears amber or woody scents and wants to try oud. Unisex.</p>

<h2>Which Malaki should you choose?</h2>
<ul>
<li><strong>You want warm and smooth:</strong> Amber Malaki.</li>
<li><strong>You want fresh at first, then leather and oud:</strong> Oud Malaki.</li>
<li><strong>You want smoke and incense:</strong> Black Incense Malaki.</li>
<li><strong>You are buying for a woman who prefers florals:</strong> Imperiale Iris Malika (below).</li>
</ul>

<h2>Chopard Imperiale Iris Malika</h2>
<p>[[iris|Chopard Imperiale Iris Malika]] is built around the soft, powdery side of iris. Spices and red berries lift the opening, iris and jasmine take over, and vanilla, benzoin and woods give it a warm, rounded base. It is floral and refined rather than sweet, a polished choice for the office or dinner.</p>

<h2>Chopard Gardens of Paradise discovery set</h2>
<p>The [[gardens|Chopard Gardens of Paradise Discovery Set]] holds four 10ml eaux de parfum from the collection: Orange Mauresque, Miel d'Arabie, Jasmin Moghol and Rose Seljuke. Unisex, and an easy way to try the range or give a gift. More sets are in our <a href="/blogs/journal/best-perfume-gift-sets-uk-2026">perfume gift sets guide</a>.</p>

<h2>Other scents in a similar mood</h2>
<p>These are different perfumes, not copies, but they share the Malaki warmth:</p>
<ul>
<li><strong>[[ambermusk|Al Haramain Amber Musk]]</strong>: amber and floral notes, then musk and woods, over vanilla and resins. Our <a href="/blogs/journal/al-haramain-amber-oud-editions">Al Haramain Amber Oud guide</a> compares the house.</li>
<li><strong>[[royalamber|S.T. Dupont Royal Amber]]</strong>: spices, then amber and resinous notes, over woods, musk and vanilla.</li>
<li><strong>[[bukhoor|Thomas Kosmala No. 9 Bukhoor]]</strong>: woody notes, then smoke, over oud, amber and musk. Our <a href="/blogs/journal/thomas-kosmala-perfume-guide">Thomas Kosmala guide</a> has more.</li>
</ul>

<h2>Good to know</h2>
<ul>
<li>All three Malaki fragrances are 80ml eaux de parfum; an eau de parfum is more concentrated than an eau de toilette, so start with a spray or two.</li>
<li>Our <a href="/blogs/journal/winter-perfume-guide">winter perfume guide</a> has more warm amber, vanilla and incense scents.</li>
<li>Every bottle is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop every <a href="/collections/chopard">Chopard</a> fragrance, or browse <a href="/collections/scent-amber">amber</a> and <a href="/collections/oud-perfume">oud</a> scents.</p>""",
    "faq": [
        ["What is the difference between Amber Malaki and Oud Malaki?", "Amber Malaki is warm and smooth: orange blossom and frankincense over amber, labdanum and Bourbon vanilla, unisex. Oud Malaki is the men's scent: grapefruit and lavender, then tobacco, spices and leather over oud and dark woods."],
        ["Which Chopard Malaki is unisex?", "Amber Malaki and Black Incense Malaki are unisex. Oud Malaki is made for men, and Imperiale Iris Malika for women."],
        ["Is Black Incense Malaki smoky?", "Yes. Incense and spices open it, then oud and leather, over amber, woods and resins. It is the smokiest of the three Malaki scents."],
        ["What is in the Chopard Gardens of Paradise set?", "Four 10ml eaux de parfum: Orange Mauresque, Miel d'Arabie, Jasmin Moghol and Rose Seljuke."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_chopard_malaki_2026-12-16.jsonl")

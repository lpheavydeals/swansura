"""Journal guide 'Natural By Woods Dusk' (user, 18 Dec 2026: topics from 1–18 Dec organic orders; Dusk sold 4 times, one via Google free listings).
Facts = live descriptions (18 Dec). NO PRICES. Usage: python3 tools/shopify/guide_nbw_dusk.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Natural By Woods Dusk: what it smells like, what is in the box, and similar scents",
    "handle": "natural-by-woods-dusk-guide",
    "tag": "Scent Studio",
    "summary": "Natural By Woods Dusk explained: its bergamot, pink pepper, patchouli and cedarwood notes, the 100ml bottle and 5ml travel atomiser, when to wear it and other woody scents in a similar mood.",
    "mt": "Natural By Woods Dusk: Notes & Similar Scents | Swansura",
    "md": "Natural By Woods Dusk explained: bergamot, pink pepper, patchouli and cedarwood, the 100ml bottle and 5ml atomiser, and similar woody scents.",
    "pick": {
        "dusk": "natural-by-woods-dusk-eau-de-parfum-with-travel-atomiser-100ml-5ml",
        "earth": "natural-by-woods-earth-eau-de-parfum-with-travel-atomiser-100ml-5ml",
        "dawn": "natural-by-woods-dawn-eau-de-parfum-with-travel-atomiser-100ml-5ml",
        "eclipse": "natural-by-woods-eclipse-eau-de-parfum-with-travel-atomiser-100ml-5ml",
        "north": "natural-by-woods-north-star-eau-de-parfum-with-travel-atomiser-100ml-5ml",
        "flame": "natural-by-woods-flame-eau-de-parfum-with-travel-atomiser-100ml-15ml",
        "patch": "hemel-patchouli-for-all-eau-de-parfum-100ml-luxury-unisex-woody-patchouli-fragrance",
        "gris": "hemel-gris-eau-de-parfum-100ml-luxury-unisex-citrus-woody-fragrance",
        "set": "natural-by-woods-discovery-set",
    },
    "titles": {},
    "shop": ["dusk", "earth", "dawn", "eclipse", "north", "flame", "patch", "gris"],
    "body": """<p><strong>Quick answer:</strong> <strong>Natural By Woods Dusk</strong> is a woody, unisex eau de parfum with a peppery edge. Bergamot and pink pepper open it, patchouli and cedarwood form the heart, and amber, vetiver and musk make up the base. It comes as a 100ml bottle together with a 5ml travel atomiser. If you like dry woods that are not sweet, Dusk is an easy place to start. The notes below come from our product page.</p>

<h2>What does Natural By Woods Dusk smell like?</h2>
<ul>
<li><strong>Top notes:</strong> bergamot, pink pepper.</li>
<li><strong>Heart notes:</strong> patchouli, cedarwood.</li>
<li><strong>Base notes:</strong> amber, vetiver, musk.</li>
</ul>
<p>A quick flash of citrus and spice gives way to dry cedar and earthy patchouli. Vetiver and amber keep the finish smooth and a little warm, so it reads woody rather than smoky or sugary.</p>

<h2>What is in the box?</h2>
<p>[[dusk|Natural By Woods Dusk Eau de Parfum]] comes as a 100ml bottle plus a 5ml travel atomiser: one stays on the shelf, the other goes in a bag, gym kit or jacket pocket. Most of the Natural By Woods range comes the same way; [[flame|Flame]] is the exception, with a larger 15ml atomiser.</p>

<h2>When to wear it</h2>
<p>As the name suggests, Dusk feels at home after work, in the evening and through autumn and winter, but it is not so heavy that it cannot be worn by day. It is listed as unisex, so it works as a scent to share.</p>

<h2>Dusk or another Natural By Woods scent?</h2>
<ul>
<li><strong>[[earth|Earth]]:</strong> bergamot, pink pepper and cardamom, then patchouli, cedarwood and vetiver, over amber, sandalwood, oakmoss and musk. The closest to Dusk, but mossier and greener.</li>
<li><strong>[[dawn|Dawn]]:</strong> pear, then jasmine and amber, over patchouli. Softer and fruitier.</li>
<li><strong>[[eclipse|Eclipse]]:</strong> amber, woody notes and musk throughout, with no citrus opening. Warmer and quieter.</li>
<li><strong>[[north|North Star]]:</strong> citrus and a marine accord, then cedarwood, ginger and nutmeg, over frankincense and sandalwood. The fresh one.</li>
<li><strong>[[flame|Flame]]:</strong> lemon zest and bitter orange blossom, then spices and amber. Brighter at first, warmer later.</li>
</ul>
<p>Not sure? The [[set|Natural By Woods Discovery Set]] lets you try several; message us and we will tell you which scents are inside. Our <a href="/blogs/journal/natural-by-woods-perfume-guide">Natural By Woods guide</a> compares every scent in the range.</p>

<h2>Other woody scents in a similar mood</h2>
<p>These are different perfumes, not copies, but they share Dusk's patchouli and woods:</p>
<ul>
<li><strong>[[patch|Hemel Patchouli For All]]:</strong> bergamot and spices, then patchouli, rose and cedarwood, over amber, musk, sandalwood and vanilla. A little sweeter.</li>
<li><strong>[[gris|Hemel Gris]]:</strong> pink pepper, lemon and bergamot, then rose, jasmine, sandalwood and patchouli, over oakmoss, vanilla, amber and musk. Tidier and more tailored.</li>
</ul>

<h2>Good to know</h2>
<ul>
<li>An eau de parfum is more concentrated than an eau de toilette; our guide to <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a> explains the labels.</li>
<li>For more warm scents, see our <a href="/blogs/journal/winter-perfume-guide">winter perfume guide</a> and <a href="/blogs/journal/unisex-perfume-under-50">unisex perfume guide</a>.</li>
<li>Every bottle is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop all <a href="/collections/natural-by-woods">Natural By Woods</a> or browse <a href="/collections/unisex-perfume">unisex perfume</a>.</p>""",
    "faq": [
        ["What does Natural By Woods Dusk smell like?", "Bergamot and pink pepper, then patchouli and cedarwood, over amber, vetiver and musk: dry, woody and a little warm."],
        ["What comes with Natural By Woods Dusk?", "A 100ml eau de parfum bottle and a 5ml travel atomiser."],
        ["Is Natural By Woods Dusk for men or women?", "It is listed as unisex, for men and women."],
        ["What is similar to Dusk in the Natural By Woods range?", "Earth is the closest: it shares bergamot, pink pepper, patchouli, cedarwood and vetiver, with oakmoss and sandalwood added."],
    ],
    "read": 3,
}
ALL = json.load(open(sys.argv[1]))
build(A, ALL, "guide_nbw_dusk_2026-12-18.jsonl")

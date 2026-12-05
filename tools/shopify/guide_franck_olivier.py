"""Journal guide 'Franck Olivier Collection Privée: every scent compared' (user, 4 Dec 2026: 'Write and Publish All').
Why: 1 Google-search order (Parisian Oud, Nov), ~25 Google landings on Franck Olivier products in 14 days,
brand page 2 add-to-bags from 3 visits, ChatGPT buyers. Facts = the 'Fragrance notes' in each live description.
NO PRICES in the text. Usage: python3 tools/shopify/guide_franck_olivier.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
F = "franck-olivier-"
A = {
    "title": "Franck Olivier Collection Privée: Parisian Oud, Ambre Gold, Tribal and every scent compared",
    "handle": "franck-olivier-collection-privee-guide",
    "tag": "Scent Studio",
    "summary": "Every Franck Olivier Collection Privée le Parfum we stock, from Parisian Oud and Ambre Gold to Tribal and Black Tiger, with the notes of each and how to choose.",
    "mt": "Franck Olivier Collection Privée Compared | Swansura",
    "md": "Franck Olivier Collection Privée compared: Parisian Oud, Ambre Gold, Tribal, Black Tiger, Red Addict, Santal Velvet and Magic Blossom.",
    "pick": {
        "oud": F + "parisian-oud-collection-privee-le-parfum-100ml",
        "ambre": F + "ambre-gold-collection-privee-le-parfum-100ml",
        "tribal": F + "tribal-collection-privee-le-parfum-100ml",
        "tiger": F + "black-tiger-collection-privee-le-parfum-100ml",
        "red": F + "red-addict-collection-privee-le-parfum-100ml",
        "santal": F + "santal-velvet-collection-privee-le-parfum-100ml",
        "blossom": F + "magic-blossom-collection-privee-le-parfum-100ml",
        "java": F + "sun-java-rose-oud-eau-de-parfum-75ml",
        "royal": F + "sun-royal-oud-eau-de-parfum-75ml",
        "pure": F + "pure-addiction-eau-de-parfum-100ml",
    },
    "titles": {},
    "shop": ["oud", "ambre", "tribal", "tiger", "red", "santal", "blossom", "java"],
    "body": """<p><strong>Franck Olivier Collection Privée</strong> is the French house's line of 100ml le parfum bottles. We stock seven of them: Parisian Oud, Ambre Gold, Tribal, Black Tiger, Red Addict, Santal Velvet and Magic Blossom. Here is what is in each one, which ones sit close to each other, and how to choose.</p>
<h2>Parisian Oud</h2>
<p>[[oud|Franck Olivier Parisian Oud]] opens with rose and sweet spices. Oud wood and incense sit at the heart, over a honeyed accord, amber woods and musk. It is the darkest and warmest of the seven, and the one to pick if you like rose-and-oud scents. For more on oud, read our <a href="/blogs/journal/oud-perfume-guide">oud perfume guide</a>.</p>
<h2>Ambre Gold</h2>
<p>[[ambre|Franck Olivier Ambre Gold]] starts bright, with bergamot, lemon and coconut. Rose, lily of the valley, sandalwood and orange blossom follow, and it settles on amber, musk and vanilla. Soft, sunny and creamy rather than heavy.</p>
<h2>Tribal and Black Tiger</h2>
<p>These two are close relatives. Both have patchouli, pink pepper and vetiver at the heart.</p>
<ul>
<li>[[tribal|Tribal]] opens with blackcurrant, bergamot and pineapple, and dries down to ambroxan and musk. Fruity at the start, clean and woody at the end.</li>
<li>[[tiger|Black Tiger]] opens with bergamot, lime, clary sage and fruity notes, and has leather with musk and ambroxan in the base. Choose it if you want a darker, leathery finish.</li>
</ul>
<h2>Red Addict</h2>
<p>[[red|Franck Olivier Red Addict]] opens with orange, marigold and bitter almond. Jasmine and saffron sit at the heart, over white amber, oakmoss, praline, white cedar and cashmere wood. Warm, sweet and spiced. If you like it, [[pure|Pure Addiction Eau de Parfum]] shares the orange, marigold, saffron, jasmine and praline, with moss and white cedar.</p>
<h2>Santal Velvet</h2>
<p>[[santal|Franck Olivier Santal Velvet]] is the quiet one: iris, cardamom and violet over cedarwood and papyrus, with sandalwood and musk in the base. Powdery and woody, an easy daytime scent.</p>
<h2>Magic Blossom</h2>
<p>[[blossom|Franck Olivier Magic Blossom]] is the most floral of the seven. Blackcurrant, bergamot and peach open it; jasmine, ylang-ylang and patchouli follow; vanilla and white musk finish it.</p>
<h2>Which Collection Privée should you choose?</h2>
<ul>
<li><strong>Rose and oud, warm and dark:</strong> Parisian Oud.</li>
<li><strong>Soft, sunny amber:</strong> Ambre Gold.</li>
<li><strong>Fruity and woody:</strong> Tribal; with leather, Black Tiger.</li>
<li><strong>Sweet and spiced:</strong> Red Addict.</li>
<li><strong>Powdery woods:</strong> Santal Velvet.</li>
<li><strong>Fruity floral:</strong> Magic Blossom.</li>
</ul>
<h2>More oud from Franck Olivier</h2>
<p>Outside the Collection Privée, [[java|Sun Java Rose Oud Eau de Parfum]] (75ml) has bergamot, orange and blackcurrant, then rose, jasmine and ylang-ylang, over oud, amber, sandalwood and vanilla. [[royal|Sun Royal Oud]] is a softer lemon, rose, patchouli and white woods scent over vanilla: despite the name, oud is not among its listed notes.</p>
<h2>Good to know</h2>
<ul>
<li><strong>Size:</strong> every Collection Privée bottle is 100ml le parfum.</li>
<li><strong>More from the house:</strong> Franck Olivier also makes eau de toilettes, eau de parfums and matching deodorant sprays, all on the <a href="/collections/franck-olivier">Franck Olivier page</a>.</li>
<li><strong>Other Arabian-style scents:</strong> see our <a href="/blogs/journal/oud-perfume-under-60">oud perfume under £60</a> guide and <a href="/collections/arabian-perfume">Arabian perfume</a>.</li>
<li><strong>Every bottle is 100% authentic</strong> and dispatched from the UK, with free UK delivery over £40.</li>
</ul>""",
    "faq": [
        ["What is Franck Olivier Collection Privée?",
         "It is Franck Olivier's line of 100ml le parfum bottles. We stock seven: Parisian Oud, Ambre Gold, Tribal, Black Tiger, Red Addict, Santal Velvet and Magic Blossom."],
        ["What does Franck Olivier Parisian Oud smell like?",
         "It opens with rose and sweet spices, has oud wood and incense at the heart, and dries down to a honeyed accord, amber woods and musk."],
        ["What is the difference between Tribal and Black Tiger?",
         "Both have patchouli, pink pepper and vetiver at the heart. Tribal opens with blackcurrant and pineapple and finishes on ambroxan and musk; Black Tiger opens with lime and clary sage and has leather in the base."],
        ["Does Franck Olivier Sun Royal Oud contain oud?",
         "Oud is not among its listed notes: lemon, patchouli, rose, white woods and vanilla. For a Franck Olivier scent with oud, choose Parisian Oud or Sun Java Rose Oud."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_franck_olivier_2026-12-04.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_franck_olivier_2026-12-04.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

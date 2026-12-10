"""Journal guide 'Roberto Cavalli and Moschino perfume' (user, 10 Dec 2026: 'Write and Publish All').
Why: moschino perfume 12,100/mo, roberto cavalli perfume 5,400, moschino toy boy 3,600, cavalli paradiso 880;
8 in stock. Facts = the 'Fragrance notes' in each live description. NO PRICES in the text.
Usage: python3 tools/shopify/guide_cavalli_moschino.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
A = {
    "title": "Roberto Cavalli and Moschino perfume: Paradiso, Florence, Uomo and Toy Boy compared",
    "handle": "roberto-cavalli-moschino-perfume-guide",
    "tag": "Scent Studio",
    "summary": "Every Roberto Cavalli and Moschino fragrance we stock, side by side: Paradiso, Paradiso Assoluto, Florence, Just Cavalli, Bloodiris, Uomo Parfum, Toy Boy and I Love Love, with their notes.",
    "mt": "Roberto Cavalli & Moschino Perfume Compared | Swansura",
    "md": "Roberto Cavalli Paradiso, Florence, Uomo and Bloodiris and Moschino Toy Boy and I Love Love compared by notes, with how to choose.",
    "pick": {
        "paradiso": "roberto-cavalli-paradiso-eau-de-parfum-100ml",
        "assoluto": "roberto-cavalli-paradiso-assoluto-eau-de-parfum-100ml",
        "florence": "roberto-cavalli-florence-eau-de-parfum",
        "just": "roberto-cavalli-just-cavalli-eau-de-toilette-for-her-30ml",
        "blood": "roberto-cavalli-gold-collection-bloodiris-eau-de-parfum-100ml",
        "uomo": "roberto-cavalli-uomo-parfum-100ml",
        "uomoedt": "roberto-cavalli-uomo-eau-de-toilette-100ml",
        "toyboy": "moschino-toy-boy-eau-de-parfum",
        "love": "moschino-i-love-love-eau-de-toilette-miniature-4-9ml",
    },
    "soldout": ["uomoedt"],
    "titles": {},
    "shop": ["paradiso", "florence", "assoluto", "uomo", "toyboy", "blood", "just", "love"],
    "body": """<p>Roberto Cavalli and Moschino are both Italian fashion houses, and both make perfume with a strong personality. Cavalli’s women’s scents lean on bright florals and Mediterranean greenery; its Uomo line and the Gold Collection are warmer and woodier. Moschino is more playful: Toy Boy is a spicy, woody scent for men with a rose in its heart, and I Love Love is a fizzy citrus for women. This guide covers every bottle we stock from both houses, with the notes from each product page.</p>

<h2>Roberto Cavalli for women</h2>
<ul>
<li><strong>[[paradiso|Paradiso Eau de Parfum]]</strong>: citrus notes, mandarin orange and bergamot, then jasmine, over cypress, pine tree and laurel. Unusually green for a women’s scent: citrus and jasmine on top of Mediterranean trees.</li>
<li><strong>[[assoluto|Paradiso Assoluto Eau de Parfum]]</strong>: wisteria, pink pepper, grapefruit, bergamot and lemon, then wild jasmine, red lily and passionfruit, over vanilla, cashmeran, sandalwood and patchouli. Richer and sweeter than Paradiso, with a creamy vanilla base.</li>
<li><strong>[[florence|Florence Eau de Parfum]]</strong>: black currant and tangerine, then orange blossom, grapefruit blossom and hibiscus seed blossom, over patchouli, musk and amber. A bright fruity floral, in 50ml and 75ml.</li>
<li><strong>[[just|Just Cavalli Eau de Toilette for Her]]</strong>: only three notes, neroli, Tahitian tiare flower and palisander rosewood. A small 30ml bottle, light and easy.</li>
</ul>

<h2>Roberto Cavalli for men and the Gold Collection</h2>
<ul>
<li><strong>[[uomo|Uomo Parfum]]</strong>: bergamot and citron, then black pepper, saffron and violet, over ambroxan, musk and woody notes. A clean citrus start that turns spicy and woody.</li>
<li><strong>[[blood|Gold Collection Bloodiris]]</strong>: blood orange, then Italian iris and turmeric, over musk and cashmeran. Unisex, powdery and slightly earthy; it sits in our niche perfume range.</li>
</ul>
<p>The [[uomoedt|Uomo Eau de Toilette]] is sold out at the moment; use <em>Notify me when back</em> on its page if you would like an email when it returns.</p>

<h2>Moschino</h2>
<ul>
<li><strong>[[toyboy|Toy Boy Eau de Parfum]]</strong>: pink pepper, pear, Indonesian nutmeg, elemi and bergamot, then rose, clove, magnolia and flax, over Haitian vetiver, cashmeran, sandalwood, amber and sylkolide. A men’s scent that is spicy and woody with a floral side. The 5ml size is in stock at the moment, a good way to try it.</li>
<li><strong>[[love|I Love Love Eau de Toilette Miniature]]</strong>: grapefruit, orange, lemon and red currant, then sugar cane, bulrush, lily of the valley, tea rose and cinnamon, over musk, cedar and thanaka wood. A sparkling citrus for women in a 4.9ml miniature.</li>
</ul>

<h2>Which one should you choose?</h2>
<ul>
<li><strong>If she likes fresh, green scents:</strong> Paradiso.</li>
<li><strong>If she likes sweet, creamy florals:</strong> Paradiso Assoluto.</li>
<li><strong>If she likes fruity florals:</strong> Florence, or I Love Love for something lighter.</li>
<li><strong>For a man who likes citrus and spice:</strong> Uomo Parfum.</li>
<li><strong>For a man who likes something less expected:</strong> Toy Boy, with its rose and clove heart.</li>
<li><strong>To share:</strong> Bloodiris, which is made for men and women.</li>
</ul>
<p>Paradiso and Paradiso Assoluto share a name but not a character: Paradiso is green and woody, Assoluto is warm and sweet. Compare the base notes before you choose.</p>

<h2>Buying Cavalli and Moschino at Swansura</h2>
<p>Every bottle is 100% authentic and ships from the UK, with free UK delivery over £40. See the full ranges on our <a href="/collections/roberto-cavalli">Roberto Cavalli page</a> and <a href="/collections/moschino">Moschino page</a>, or browse more by mood in our <a href="/blogs/journal/womens-perfume-under-50">women’s perfume guide</a> and <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a>.</p>
""",
    "faq": [
        ["What is the difference between Roberto Cavalli Paradiso and Paradiso Assoluto?", "Paradiso pairs citrus and jasmine with cypress, pine tree and laurel, so it is fresh and green. Paradiso Assoluto adds wisteria, pink pepper, red lily and passionfruit over vanilla, cashmeran and sandalwood, so it is warmer and sweeter."],
        ["What does Moschino Toy Boy smell like?", "Pink pepper, pear, nutmeg, elemi and bergamot open it, rose, clove and magnolia sit in the heart, and vetiver, cashmeran, sandalwood and amber make the base. It is a spicy, woody scent for men with a floral side."],
        ["Is Roberto Cavalli Bloodiris for men or women?", "Both. It is a unisex eau de parfum from the Gold Collection, with blood orange, iris and turmeric over musk and cashmeran."],
        ["Are the Cavalli and Moschino perfumes at Swansura genuine?", "Yes. Every bottle we sell is 100% authentic and ships from the UK, with free UK delivery on orders over £40."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_cavalli_moschino_2026-12-10.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_cavalli_moschino_2026-12-10.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

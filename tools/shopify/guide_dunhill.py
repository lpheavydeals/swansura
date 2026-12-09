"""Journal guide 'Dunhill perfume: Desire and the Signature Collection compared' (user, 5 Dec 2026: 'Write and Publish All').
Why: dunhill perfume 1,900/mo; 13 Dunhill scents in stock. Facts = the 'Fragrance notes' in each live description.
NO PRICES in the text. Usage: python3 tools/shopify/guide_dunhill.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
S = "dunhill-signature-collection-"
A = {
    "title": "Dunhill perfume: Desire and the Signature Collection compared",
    "handle": "dunhill-perfume-guide",
    "tag": "Scent Studio",
    "summary": "Dunhill’s two men’s lines side by side: the four Desire eaux de toilette and the nine Signature Collection eaux de parfum, with the notes of each and how to choose.",
    "mt": "Dunhill Perfume: Desire vs Signature Collection | Swansura",
    "md": "Dunhill Desire Black, Blue, Gold and Silver and the nine Signature Collection scents compared by notes, with how to choose the one for you.",
    "pick": {
        "black": "dunhill-desire-black-eau-de-toilette-100ml-men-s-spicy-woody-fragrance",
        "blue": "dunhill-desire-blue-eau-de-toilette-100ml-men-s-fresh-aquatic-fragrance",
        "gold": "dunhill-desire-gold-eau-de-toilette-100ml-men-s-woody-spicy-fragrance",
        "silver": "dunhill-desire-silver-eau-de-toilette-100ml-men-s-fresh-woody-fragrance",
        "agar": S + "agar-wood-eau-de-parfum-100ml-men-s-woody-spicy-fragrance",
        "amalfi": S + "amalfi-citrus-eau-de-parfum-100ml-men-s-citrus-aromatic-fragrance",
        "arabian": S + "arabian-desert-eau-de-parfum-100ml-men-s-amber-woody-fragrance",
        "leather": S + "british-leather-eau-de-parfum-100ml-men-s-leather-woody-fragrance",
        "sandal": S + "indian-sandalwood-eau-de-parfum-100ml-men-s-woody-spicy-fragrance",
        "cashmere": S + "mongolian-cashmere-eau-de-parfum-100ml-men-s-woody-amber-fragrance",
        "amber": S + "moroccan-amber-eau-de-parfum-100ml-men-s-amber-spicy-fragrance",
        "nordic": S + "nordic-fougere-eau-de-parfum-100ml-men-s-aromatic-woody-fragrance",
        "lavender": S + "valensole-lavender-eau-de-parfum-100ml-men-s-aromatic-fougere-fragrance",
        "smoke": S + "egyptian-smoke-eau-de-parfum-100ml-men-s-amber-spicy-fragrance",
    },
    "soldout": ["smoke"],
    "titles": {},
    "shop": ["black", "blue", "agar", "leather", "amalfi", "arabian", "gold", "lavender"],
    "body": """<p>Dunhill makes two lines of men’s fragrance, and they work in different ways. <strong>Desire</strong> is four eaux de toilette, each a broad mood: fresh, spicy, warm. The <strong>Signature Collection</strong> is a set of eaux de parfum, each named after a place and built around one material, such as agarwood, leather or lavender. This guide goes through both lines with the notes we hold for each, so you can pick by smell rather than by bottle colour.</p>

<h2>Desire or the Signature Collection?</h2>
<p>Choose <strong>Desire</strong> if you want an easy, everyday scent with a familiar shape: citrus at the top, a spicy or aromatic heart and a warm base. Choose the <strong>Signature Collection</strong> if you already know which material you like and want a perfume that leans into it. Desire is eau de toilette and the Signature scents are eau de parfum, so the Signature bottles carry a higher concentration of perfume oil (our <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum guide</a> explains the labels).</p>

<h2>Dunhill Desire: the four eaux de toilette</h2>
<ul>
<li><strong>[[black|Desire Black]]</strong>: black pepper, bergamot and grapefruit, then cypress, saffron and rose, over vetiver, olibanum and amber. The spiciest of the four, and the one to choose for evenings.</li>
<li><strong>[[blue|Desire Blue]]</strong>: bergamot and citrus, a lotus and marine heart, then amber, musk and woods. The fresh, watery one, easy for the office and warm days.</li>
<li><strong>[[gold|Desire Gold]]</strong>: citrus and spices, an aromatic, woody heart, then amber and musk. Warmer than Blue, softer than Black.</li>
<li><strong>[[silver|Desire Silver]]</strong>: citrus and fresh aromatic notes, a spicy, herbal heart, then musk, amber and woods. Clean and light, a good first Dunhill.</li>
</ul>

<h2>The Signature Collection: one material each</h2>
<h3>Woods and oud</h3>
<ul>
<li><strong>[[agar|Agar Wood]]</strong>: pink pepper, ginger and bergamot, then agarwood (oud), saffron and black iris, over tobacco and suede. Our <a href="/blogs/journal/oud-perfume-guide">oud perfume guide</a> explains what agarwood is.</li>
<li><strong>[[sandal|Indian Sandalwood]]</strong>: bergamot and spices, a sandalwood heart, then amber, musk and resins. Creamy and smooth.</li>
<li><strong>[[cashmere|Mongolian Cashmere]]</strong>: aromatic spices, then cashmere wood, cedarwood and warm spices, over amber, musk and resins. Soft and woody.</li>
</ul>
<h3>Amber and leather</h3>
<ul>
<li><strong>[[arabian|Arabian Desert]]</strong>: saffron, pink pepper and bergamot, then rose, oud and spices, over amber, incense, leather and woods. The richest of the set.</li>
<li><strong>[[amber|Moroccan Amber]]</strong>: citrus and spices, a resinous amber heart, then woods, musk and warm spices.</li>
<li><strong>[[leather|British Leather]]</strong>: bergamot, citrus and herbs, then leather and spices, over vetiver, patchouli, amber and woods.</li>
</ul>
<h3>Fresh and aromatic</h3>
<ul>
<li><strong>[[amalfi|Amalfi Citrus]]</strong>: lemon, bergamot and mandarin, then rosemary and green notes, over vetiver, cedarwood and musk. The one for summer.</li>
<li><strong>[[nordic|Nordic Fougère]]</strong>: fresh aromatic and citrus notes, then lavender, herbs and spices, over woods, musk and amber.</li>
<li><strong>[[lavender|Valensole Lavender]]</strong>: lavender at the top, a herbal, spicy heart, then amber, woods and musk.</li>
</ul>
<p>[[smoke|Egyptian Smoke]] is sold out at the moment; use <em>Notify me when back</em> on its page if you would like an email when it returns.</p>

<h2>Which Dunhill should you choose?</h2>
<ul>
<li><strong>For the office:</strong> Desire Blue, Desire Silver or Amalfi Citrus.</li>
<li><strong>For evenings:</strong> Desire Black, Arabian Desert or Agar Wood.</li>
<li><strong>If you like barbershop scents:</strong> Valensole Lavender or Nordic Fougère.</li>
<li><strong>If you like soft, warm woods:</strong> Indian Sandalwood or Mongolian Cashmere.</li>
</ul>
<p>Some of the Signature scents have short note lists (Indian Sandalwood, Mongolian Cashmere and Moroccan Amber name broad accords rather than single materials), so the name is the best guide to their character.</p>

<h2>Buying Dunhill at Swansura</h2>
<p>Every bottle is 100% authentic and ships from the UK, with free UK delivery over £40. See the full range on our <a href="/collections/dunhill">Dunhill page</a>, or compare other men’s scents in our <a href="/blogs/journal/aftershave-under-50">aftershave by scent type guide</a>.</p>
""",
    "faq": [
        ["What is the difference between Dunhill Desire and the Signature Collection?", "Desire is four eaux de toilette with broad moods (fresh Blue, spicy Black, warm Gold, clean Silver). The Signature Collection is a set of eaux de parfum, each built around one material such as agarwood, leather, sandalwood or lavender."],
        ["Which Dunhill Desire is the freshest?", "Desire Blue, with bergamot, citrus, lotus and marine notes over amber, musk and woods. Desire Silver is the other light, clean choice."],
        ["Does Dunhill Agar Wood contain oud?", "Its listed heart notes are agarwood (oud), saffron and black iris, over tobacco and suede. Arabian Desert also lists oud in its heart."],
        ["Are the Dunhill perfumes at Swansura genuine?", "Yes. Every bottle we sell is 100% authentic and ships from the UK, with free UK delivery on orders over £40."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_dunhill_2026-12-05.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_dunhill_2026-12-05.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

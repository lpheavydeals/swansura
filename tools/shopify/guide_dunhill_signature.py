"""Journal guide 'Dunhill Signature Collection, every scent compared' (user, 18 Dec 2026: a ChatGPT buyer took 4 Signature bottles on 15 Dec).
Facts = live descriptions (18 Dec). NO PRICES. Usage: python3 tools/shopify/guide_dunhill_signature.py <allp_map.json>
"""
import json, sys
from journal_lib import build
S = "dunhill-signature-collection-"
A = {
    "title": "Dunhill Signature Collection: all nine scents compared, and how to choose",
    "handle": "dunhill-signature-collection-guide",
    "tag": "Scent Studio",
    "summary": "Every Dunhill Signature Collection eau de parfum we stock compared by its notes: fresh, aromatic, woody, amber and oud, with ideas for choosing one or putting several together.",
    "mt": "Dunhill Signature Collection Compared | Swansura",
    "md": "Dunhill Signature Collection compared by notes: Amalfi Citrus, Valensole Lavender, Indian Sandalwood, Moroccan Amber, Agar Wood and more.",
    "pick": {
        "amalfi": S + "amalfi-citrus-eau-de-parfum-100ml-men-s-citrus-aromatic-fragrance",
        "lavender": S + "valensole-lavender-eau-de-parfum-100ml-men-s-aromatic-fougere-fragrance",
        "nordic": S + "nordic-fougere-eau-de-parfum-100ml-men-s-aromatic-woody-fragrance",
        "sandal": S + "indian-sandalwood-eau-de-parfum-100ml-men-s-woody-spicy-fragrance",
        "cashmere": S + "mongolian-cashmere-eau-de-parfum-100ml-men-s-woody-amber-fragrance",
        "leather": S + "british-leather-eau-de-parfum-100ml-men-s-leather-woody-fragrance",
        "amber": S + "moroccan-amber-eau-de-parfum-100ml-men-s-amber-spicy-fragrance",
        "agar": S + "agar-wood-eau-de-parfum-100ml-men-s-woody-spicy-fragrance",
        "desert": S + "arabian-desert-eau-de-parfum-100ml-men-s-amber-woody-fragrance",
        "smoke": S + "egyptian-smoke-eau-de-parfum-100ml-men-s-amber-spicy-fragrance",
    },
    "soldout": ["smoke"],
    "titles": {},
    "shop": ["amalfi", "lavender", "sandal", "leather", "amber", "agar", "desert", "cashmere"],
    "body": """<p><strong>Quick answer:</strong> the <strong>Dunhill Signature Collection</strong> is a line of men's eaux de parfum, each named after a place and a material. For fresh, choose <strong>Amalfi Citrus</strong>. For aromatic and herbal, <strong>Valensole Lavender</strong> or <strong>Nordic Fougère</strong>. For woods, <strong>Indian Sandalwood</strong>, <strong>Mongolian Cashmere</strong> or <strong>British Leather</strong>. For warm and spiced, <strong>Moroccan Amber</strong>. For oud, <strong>Agar Wood</strong> or <strong>Arabian Desert</strong>. All are 100ml. The notes below come from our product pages; several list broad accords rather than single ingredients, and we have kept them as they are.</p>

<h2>Fresh and aromatic</h2>
<ul>
<li><strong>[[amalfi|Amalfi Citrus]]:</strong> lemon, bergamot and mandarin orange, then rosemary, green notes and aromatic accords, over vetiver, cedarwood and musk. The freshest of the line, for warm days and the office.</li>
<li><strong>[[lavender|Valensole Lavender]]:</strong> lavender and fresh aromatic notes, then herbal accords and spices, over amber, woods and musk.</li>
<li><strong>[[nordic|Nordic Fougère]]:</strong> fresh aromatic notes and citrus, then lavender, herbs and spices, over woods, musk and amber. Close to Valensole Lavender, with more citrus at the start.</li>
</ul>

<h2>Woods and leather</h2>
<ul>
<li><strong>[[sandal|Indian Sandalwood]]:</strong> bergamot, spices and aromatic notes, then sandalwood and woody accords, over amber, musk and resins.</li>
<li><strong>[[cashmere|Mongolian Cashmere]]:</strong> aromatic spices and fresh accords, then cashmere wood, cedarwood and warm spices, over amber, musk and resins.</li>
<li><strong>[[leather|British Leather]]:</strong> bergamot, citrus and aromatic herbs, then leather and spices, over vetiver, patchouli, amber and woods.</li>
</ul>

<h2>Amber and oud</h2>
<ul>
<li><strong>[[amber|Moroccan Amber]]:</strong> citrus and spices, then amber and resinous accords, over woods, musk and warm spices.</li>
<li><strong>[[agar|Agar Wood]]:</strong> pink pepper, ginger and bergamot, then agarwood (oud), saffron and black iris, over tobacco and suede.</li>
<li><strong>[[desert|Arabian Desert]]:</strong> saffron, pink pepper and bergamot, then rose, oud and spices, over amber, incense, leather and woods.</li>
</ul>
<p>[[smoke|Egyptian Smoke]] is sold out at the moment; use Notify me when back on its page.</p>

<h2>How to choose</h2>
<ul>
<li><strong>One for every day:</strong> Amalfi Citrus or Nordic Fougère.</li>
<li><strong>One for evenings:</strong> Moroccan Amber or British Leather.</li>
<li><strong>If he likes oud:</strong> Agar Wood, or Arabian Desert for rose with the oud.</li>
<li><strong>Buying more than one:</strong> pick one from each group above, so they feel different: for example Amalfi Citrus for summer, Indian Sandalwood for every day and Moroccan Amber for winter evenings.</li>
</ul>
<p>Dunhill Desire and how it differs from the Signature Collection are in our <a href="/blogs/journal/dunhill-perfume-guide">Dunhill perfume guide</a>. For more oud, see our <a href="/blogs/journal/oud-perfume-under-60">oud perfume under £60 guide</a>.</p>

<h2>Good to know</h2>
<ul>
<li>Every Signature Collection scent we stock is a 100ml eau de parfum for men.</li>
<li>For gift ideas, see our <a href="/blogs/journal/aftershave-under-50">aftershave under £50</a> and <a href="/blogs/journal/classic-mens-aftershave-guide">classic men's aftershave</a> guides.</li>
<li>Every bottle is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop all <a href="/collections/dunhill">Dunhill</a> or browse <a href="/collections/perfume-for-men">perfume for men</a>.</p>""",
    "faq": [
        ["What is the Dunhill Signature Collection?", "A line of men's eaux de parfum named after places and materials, such as Amalfi Citrus, Indian Sandalwood, Moroccan Amber and Agar Wood."],
        ["Which Dunhill Signature scent is the freshest?", "Amalfi Citrus: lemon, bergamot and mandarin, then rosemary and green notes, over vetiver, cedarwood and musk."],
        ["Which Dunhill Signature scents contain oud?", "Agar Wood and Arabian Desert both list oud among their notes."],
        ["What size are the Dunhill Signature Collection bottles?", "We stock them as 100ml eaux de parfum."],
    ],
    "read": 3,
}
ALL = json.load(open(sys.argv[1]))
build(A, ALL, "guide_dunhill_signature_2026-12-18.jsonl")

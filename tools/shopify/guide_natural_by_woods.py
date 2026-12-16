"""Journal guide 'Natural By Woods perfume: every scent compared' (user, 16 Dec 2026: 'Write and publish all 6').
Why: Natural By Woods Dusk was the best-selling product 25 Nov - 15 Dec (5 orders, one from Google); no guide covered
the brand. Semrush shows no volume for the brand terms, so this is for ChatGPT / brand searches that already convert.
Facts = each live description's 'Fragrance notes' + 'Good to know' (16 Dec). Karma, Glow, Essence sold out (text only).
NO PRICES. Usage: python3 tools/shopify/guide_natural_by_woods.py <allp_map.json>
"""
import json, sys
from journal_lib import build
P = "natural-by-woods-{}-eau-de-parfum-with-travel-atomiser-100ml-5ml"
A = {
    "title": "Natural By Woods perfume: Dusk, Royal Night, Bloom, Flame and every scent compared",
    "handle": "natural-by-woods-perfume-guide",
    "tag": "Scent Studio",
    "summary": "Every Natural By Woods eau de parfum we stock, compared by its notes: Dusk, Earth, Royal Night, Eclipse, Flame, Bloom, Dawn, Sun and North Star, each with a travel atomiser in the box.",
    "mt": "Natural By Woods Perfume: Every Scent Compared | Swansura",
    "md": "Natural By Woods perfume compared: Dusk, Royal Night, Bloom, Flame, Earth and more, by their notes. Each 100ml comes with a travel atomiser.",
    "pick": {
        "dusk": P.format("dusk"), "earth": P.format("earth"), "royal": P.format("royal-night"),
        "eclipse": P.format("eclipse"), "flame": "natural-by-woods-flame-eau-de-parfum-with-travel-atomiser-100ml-15ml",
        "bloom": P.format("bloom"), "dawn": P.format("dawn"), "sun": P.format("sun"), "north": P.format("north-star"),
        "disc": "natural-by-woods-discovery-set",
        "karma": P.format("karma"), "glow": P.format("glow"), "essence": P.format("essence"),
    },
    "soldout": ["karma", "glow", "essence"],
    "titles": {},
    "shop": ["dusk", "royal", "earth", "flame", "bloom", "eclipse", "north", "sun"],
    "body": """<p><strong>Quick answer:</strong> <strong>Natural By Woods</strong> makes eaux de parfum in 100ml bottles, and each one comes with a small travel atomiser in the box (5ml, or 15ml with Flame). The best-known is <strong>Dusk</strong>, a dry woody scent of cedar, patchouli and vetiver. For something deeper, <strong>Royal Night</strong> pairs saffron with rose and oud; for something softer, <strong>Bloom</strong> is the floral of the range. Below, every scent we stock is compared by its notes, taken from our product pages.</p>

<h2>Which Natural By Woods scent is which?</h2>
<p>The range splits into four moods: dry and woody, warm and resinous, floral, and fresh. Every bottle is an eau de parfum, the same strength across the range, so the choice comes down to the notes you enjoy.</p>

<h2>Woody: Dusk and Earth</h2>
<ul>
<li><strong>[[dusk|Natural By Woods Dusk]]</strong>: bergamot and pink pepper, then patchouli and cedarwood, over amber, vetiver and musk. A quick flash of citrus and spice turns dry and woody. It suits autumn and winter evenings, but it is not so heavy that it cannot be worn by day.</li>
<li><strong>[[earth|Natural By Woods Earth]]</strong>: bergamot, pink pepper and cardamom, then patchouli, cedarwood and vetiver, over amber, sandalwood, oakmoss and musk. Dusk's neighbour with more of everything: oakmoss gives it a green, mossy depth and sandalwood a creamy finish.</li>
</ul>
<p>If you like Dusk but want it a little richer, try Earth; if Earth sounds too mossy, Dusk is the simpler of the two.</p>

<h2>Warm and resinous: Royal Night, Eclipse and Flame</h2>
<ul>
<li><strong>[[royal|Natural By Woods Royal Night]]</strong>: saffron and cardamom, then rose and oud, over amber, sandalwood and musk. The deepest of the range, listed as unisex. Rose softens the centre so it never reads as purely smoky. Our <a href="/blogs/journal/oud-perfume-guide">oud perfume guide</a> explains what an oud note is.</li>
<li><strong>[[eclipse|Natural By Woods Eclipse]]</strong>: amber, woody notes and musk all the way through, with no bright citrus opening. A steady, understated warmth for quiet evenings.</li>
<li><strong>[[flame|Natural By Woods Flame]]</strong>: lemon zest and bitter orange blossom, then spices and amber, over amber, woods and musk. It starts fresh and turns warm. Flame is the one that comes with a larger 15ml travel atomiser.</li>
</ul>

<h2>Floral: Bloom and Dawn</h2>
<ul>
<li><strong>[[bloom|Natural By Woods Bloom]]</strong>: lychee, rhubarb, bergamot and nutmeg, then Turkish rose, lily of the valley and peony, over vanilla, incense, white musk, cashmeran and woods. The most floral of the range: juicy fruit first, then a rose and peony bouquet.</li>
<li><strong>[[dawn|Natural By Woods Dawn]]</strong>: pear, then jasmine and amber, over patchouli. With so few notes, each is easy to pick out: fresh pear, warm jasmine, an earthy finish.</li>
</ul>

<h2>Fresh: Sun and North Star</h2>
<ul>
<li><strong>[[sun|Natural By Woods Sun]]</strong>: citrus, orange and ginger, then cedarwood, olibanum and rose, over amber, fresh spices and vanilla. Bright at first and gently warm underneath, listed as unisex.</li>
<li><strong>[[north|Natural By Woods North Star]]</strong>: bergamot, lemon, grapefruit, pink pepper and a marine accord, then ginger, nutmeg, cedarwood and jasmine, over frankincense, sandalwood and amberwood. Crisp and sea-fresh at first, then a drier, woodier finish. The freshest choice for warmer weather and the office.</li>
</ul>
<p>[[karma|Karma]], [[glow|Glow]] and [[essence|Essence]] are sold out at the moment: tap <em>Notify me when back</em> on their pages and we will email you.</p>

<h2>Not sure which one? The Discovery Set</h2>
<p>The [[disc|Natural By Woods Discovery Set]] lets you try the range on skin before choosing a full bottle. The scents in the set can vary, so message us on WhatsApp or Instagram and we will tell you exactly which ones are inside before you order. Wear one at a time and give each a day.</p>

<h2>Which one should you choose?</h2>
<ul>
<li><strong>You like dry woods and want an everyday scent:</strong> Dusk.</li>
<li><strong>You want something richer for evenings:</strong> Royal Night or Eclipse.</li>
<li><strong>You want fresh that turns warm:</strong> Flame or Sun.</li>
<li><strong>You prefer flowers:</strong> Bloom, or Dawn for something simpler.</li>
<li><strong>You want the freshest one:</strong> North Star.</li>
</ul>

<h2>Good to know</h2>
<ul>
<li><strong>What is in the box:</strong> a 100ml eau de parfum bottle and a travel atomiser (5ml, or 15ml with Flame), handy for a bag or a weekend away.</li>
<li><strong>Buying it as a gift?</strong> Our <a href="/blogs/journal/unisex-perfume-under-50">unisex perfume under £50 guide</a> and <a href="/blogs/journal/aftershave-under-50">aftershave under £50 guide</a> group more scents by mood.</li>
<li><strong>Every bottle is 100% authentic</strong> and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop every <a href="/collections/natural-by-woods">Natural By Woods</a> fragrance, or browse <a href="/collections/scent-woody">woody</a> and <a href="/collections/scent-amber">amber</a> scents.</p>""",
    "faq": [
        ["Which Natural By Woods perfume is the most popular?", "Dusk is the Natural By Woods scent our customers buy most: bergamot and pink pepper over patchouli, cedarwood, amber, vetiver and musk, a dry woody eau de parfum."],
        ["What comes in the Natural By Woods box?", "Each eau de parfum comes as a 100ml bottle with a travel atomiser in the box: 5ml for most scents and 15ml for Flame."],
        ["Which Natural By Woods perfume is floral?", "Bloom is the most floral: lychee and rhubarb, then Turkish rose, lily of the valley and peony over vanilla and incense. Dawn is a simpler pear and jasmine scent."],
        ["What is in the Natural By Woods Discovery Set?", "The scents in the set can vary, so message us on WhatsApp or Instagram and we will tell you exactly which ones are inside before you order."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_natural_by_woods_2026-12-16.jsonl")

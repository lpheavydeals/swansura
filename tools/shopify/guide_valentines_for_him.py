"""Journal guide 'Valentine's Day aftershave for him 2027' (user, 16 Dec 2026: 'Write and publish all 6').
Why: Valentine's Day (14 Feb) gifting for men; published in December so it is indexed before the January rise.
In-stock men's scents + gift sets, grouped by mood. Facts = live descriptions (16 Dec). Bad Boy Extreme left out (only
the 10ml in stock). NO PRICES, no order-by dates. Usage: python3 tools/shopify/guide_valentines_for_him.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Valentine's Day aftershave for him 2027: warm, fresh and leather scents and gift sets",
    "handle": "valentines-day-aftershave-for-him",
    "tag": "Gift guide",
    "summary": "Valentine's Day aftershave ideas for him, grouped by mood: warm and spicy, fresh, leather and woody, and gift sets with travel sprays or miniatures. Notes from our product pages.",
    "mt": "Valentine’s Day Aftershave for Him 2027 | Swansura",
    "md": "Valentine’s Day aftershave for him: warm, fresh and leather scents and men’s gift sets, grouped by mood with their notes. Free UK delivery over £40.",
    "pick": {
        "noir": "tom-ford-noir-extreme-parfum-100ml-for-men",
        "one": "dolce-gabbana-the-one-for-men-eau-de-parfum-100ml-luxury-men-s-fragrance",
        "mib": "bvlgari-man-in-black-eau-de-parfum-100ml-luxury-men-s-fragrance",
        "habit": "guerlain-habit-rouge-eau-de-parfum-100ml-luxury-men-s-amber-woody-fragrance",
        "joop": "joop-homme-le-parfum-75ml-men-s-warm-spicy-amber-fragrance",
        "million": "paco-rabanne-1-million-eau-de-toilette-200ml",
        "eros": "versace-eros-parfum",
        "kset": "dolce-gabbana-k-eau-de-parfum-gift-set-50ml-5ml-men-s-fragrance-set",
        "azzaro": "azzaro-the-most-wanted-eau-de-toilette-intense-gift-set-100ml-2x10ml-men-s-fragrance-set",
        "leather": "salvatore-ferragamo-intense-leather-eau-de-parfum-gift-set-100ml-10ml-100ml",
        "terrae": "bvlgari-man-terrae-essence-eau-de-parfum-gift-set-100ml-15ml-new-pack-men-s-fragrance-set",
        "alien": "mugler-alien-man-eau-de-toilette-body-shampoo-travel-set-100ml-50ml",
        "paco4": "paco-rabanne-mens-miniature-set-phantom-invictus-1-million-elixir-1-million-4-x-5ml",
        "oudmalaki": "chopard-oud-malaki-eau-de-parfum-80ml-luxury-men-s-oud-fragrance",
    },
    "titles": {},
    "shop": ["noir", "one", "mib", "habit", "eros", "kset", "azzaro", "leather"],
    "body": """<p><strong>Quick answer:</strong> the best <strong>Valentine's Day aftershave for him</strong> matches the scents he already likes. For warm and spicy, Tom Ford Noir Extreme or Dolce &amp; Gabbana The One; for fresh, Versace Eros Parfum or the Bvlgari Man Terrae Essence set; for leather and woods, Bvlgari Man in Black or the Ferragamo Intense Leather set. Gift sets add a travel spray or miniatures to the box. All the notes below come from our product pages.</p>

<h2>How to choose a Valentine's aftershave for him</h2>
<ul>
<li><strong>Check what he wears now.</strong> Fresh and citrusy, warm and sweet, or dark and woody? Stay in the same mood.</li>
<li><strong>Evening or every day?</strong> Valentine's is often a dinner, so a warmer eau de parfum suits it; if he wants something for the office too, choose a fresher one.</li>
<li><strong>"Aftershave" in the UK</strong> usually means men's fragrance: the bottles here are eau de toilette, eau de parfum or parfum. Our guide to <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a> explains the labels.</li>
</ul>

<h2>Warm and spicy</h2>
<ul>
<li><strong>[[noir|Tom Ford Noir Extreme Parfum]]</strong>: cardamom, nutmeg, saffron, mandarin and neroli, then rose, jasmine, kulfi and orange blossom, over vanilla, amber and sandalwood. Rich and creamy. Our <a href="/blogs/journal/tom-ford-perfume-guide">Tom Ford perfume guide</a> compares it with Black Orchid and Oud Wood.</li>
<li><strong>[[one|Dolce &amp; Gabbana The One for Men Eau de Parfum]]</strong>: grapefruit, coriander and basil, then cardamom, ginger and orange blossom, over tobacco, amber and cedarwood.</li>
<li><strong>[[joop|Joop! Homme Le Parfum]]</strong>: lavender and cinnamon, then orange blossom and tonka bean, over vanilla, amber and woods.</li>
<li><strong>[[million|Paco Rabanne 1 Million Eau de Toilette 200ml]]</strong>: blood mandarin, grapefruit and mint, then cinnamon and rose, over amber, leather and patchouli.</li>
</ul>

<h2>Fresh</h2>
<ul>
<li><strong>[[eros|Versace Eros Parfum]]</strong>: Italian lemon, mandarin and black pepper, then geranium, lavender and clary sage, over benzoin, patchouli and vanilla. Our <a href="/blogs/journal/versace-perfume-guide">Versace perfume guide</a> compares the Eros versions.</li>
<li><strong>[[terrae|Bvlgari Man Terrae Essence Gift Set]]</strong>: a 100ml eau de parfum and a 15ml travel spray. Citron and calamansi over vetiver, orris and styrax.</li>
<li><strong>[[kset|Dolce &amp; Gabbana K Eau de Parfum Gift Set]]</strong>: 50ml with a 5ml spray. Blood orange, lemon and juniper, then sage and lavender, over cedarwood and vetiver.</li>
</ul>

<h2>Leather, woods and oud</h2>
<ul>
<li><strong>[[mib|Bvlgari Man in Black]]</strong>: rum, spices and tobacco, then leather, tuberose and iris, over guaiac wood, benzoin and tonka bean. Our <a href="/blogs/journal/bvlgari-perfume-guide">Bvlgari perfume guide</a> has more.</li>
<li><strong>[[habit|Guerlain Habit Rouge Eau de Parfum]]</strong>: citrus, then rose, patchouli and cinnamon, over leather, vanilla, amber and benzoin. A classic.</li>
<li><strong>[[leather|Salvatore Ferragamo Intense Leather Gift Set]]</strong>: 100ml eau de parfum, a 10ml spray and a shower gel. Mandarin, pink pepper and clary sage, then apple and orris, over oakmoss and a leather accord.</li>
<li><strong>[[oudmalaki|Chopard Oud Malaki]]</strong>: grapefruit and lavender, then tobacco, spices and leather, over oud, ambergris and dark woods. Our <a href="/blogs/journal/chopard-malaki-guide">Chopard Malaki guide</a> compares the range.</li>
</ul>

<h2>Gift sets and miniatures</h2>
<p>The [[azzaro|Azzaro The Most Wanted Intense Gift Set]] holds a 100ml eau de toilette and two 10ml travel sprays (bergamot, lavender and a moss liquor accord), and the [[alien|Mugler Alien Man Travel Set]] pairs the 100ml eau de toilette with a body shampoo. If you are not sure of his taste, the [[paco4|Paco Rabanne Men's Miniature Set]] holds four 5ml bottles: Phantom, Invictus, 1 Million and 1 Million Elixir. More in our <a href="/blogs/journal/aftershave-miniatures-mini-sets-guide">aftershave miniatures guide</a> and <a href="/collections/aftershave-gift-sets-for-him">aftershave gift sets for him</a>.</p>

<h2>Good to know</h2>
<ul>
<li><strong>Order in good time.</strong> Orders before 1pm on a working day usually ship the same or next working day; choose Standard (3 to 4 business days), Two-day or Next-day delivery at checkout. Our <a href="/pages/shipping">delivery page</a> has the details.</li>
<li><strong>Every bottle is 100% authentic</strong> and dispatched from the UK, with free UK delivery over £40.</li>
<li><strong>Buying for her as well?</strong> Read our <a href="/blogs/journal/valentines-day-perfume-for-her">Valentine's Day perfume for her</a> guide.</li>
</ul>
<p>Browse every <a href="/collections/perfume-for-men">perfume for men</a>, or our <a href="/blogs/journal/aftershave-under-50">aftershave under £50 guide</a> for more ideas.</p>""",
    "faq": [
        ["What is a good Valentine's Day aftershave for him?", "Match what he already wears: Tom Ford Noir Extreme or Dolce & Gabbana The One for warm and spicy, Versace Eros Parfum for fresh, Bvlgari Man in Black or Guerlain Habit Rouge for leather and woods."],
        ["What if I don't know his aftershave?", "A miniature set such as the Paco Rabanne Men's Miniature Set lets him try four scents. A gift set with a travel spray is another safe, generous choice."],
        ["Is aftershave the same as eau de toilette?", "In the UK 'aftershave' is often used for any men's fragrance. The bottles here are eau de toilette, eau de parfum or parfum, which are perfume strengths."],
        ["How quickly can I get it before Valentine's Day?", "Orders before 1pm on a working day usually ship the same or next working day. Choose Standard, Two-day or Next-day delivery at checkout; UK delivery is free over £40."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_valentines_for_him_2026-12-16.jsonl")

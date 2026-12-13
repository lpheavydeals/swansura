"""Journal guide 'Christmas gifts for mum 2026: perfume gift sets, minis and pamper kits' (user, 12 Dec 2026).
Why: December long-tail 'christmas gifts for mum' / 'perfume gift sets for her' (GSC pos 65-68 for 'perfume gift sets
for her', 'fragrance gift sets for her', 'women's fragrance gift set'; 'miniature perfume set' pos 10; Jimmy Choo mini
set cluster ~150 impressions at pos 15-29, that set sold out, the I Want Choo Forever mini in stock). Not a repeat of
best-perfume-gift-sets-uk-2026: only sets in stock on 12 Dec, by the kind of mum, plus skincare pamper kits.
Facts = live descriptions. NO PRICES, no order-by dates. Usage: python3 tools/shopify/guide_christmas_gifts_for_mum.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Christmas gifts for mum 2026: perfume gift sets, minis and pamper kits in stock now",
    "handle": "christmas-gifts-for-mum",
    "tag": "Gift guide",
    "summary": "Christmas gifts for mum that are in stock now: perfume gift sets with a travel spray or body lotion, miniature sets for trying new scents, and Vilvah and Deyga pamper kits, grouped by the kind of scent she likes.",
    "mt": "Christmas Gifts for Mum 2026: Perfume Sets | Swansura",
    "md": "Christmas gifts for mum in stock now: perfume gift sets for her, miniature sets and Vilvah and Deyga pamper kits, grouped by the scents she likes.",
    "pick": {
        "chloe": "chloe-nomade-eau-de-parfum-gift-set-75ml-20ml-travel-spray-women-s-floral-chypre-fragrance-set",
        "lumiere": "elie-saab-le-parfum-lumiere-eau-de-parfum-gift-set-90ml-10ml-body-lotion-75ml-women-s-fragrance-set",
        "bloom": "gucci-bloom-eau-de-parfum-gift-set-100ml-10ml-body-lotion-100ml-women-s-fragrance-set",
        "dkny": "dkny-be-delicious-be-delicious-fresh-blossom-eau-de-parfum-gift-set-2x30ml-women-s-fragrance-duo",
        "guerlain": "guerlain-mon-guerlain-miniature-perfume-gift-set-4x5ml-women-s-fragrance-collection",
        "trussardi": "trussardi-pure-jasmine-lifestyle-mini-gift-set-eau-de-parfum-60ml-10ml-7ml",
        "devotion": "dolce-gabbana-devotion-eau-de-parfum-gift-set-50ml-10ml-women-s-fragrance-set",
        "korloff": "korloff-paris-discovery-set-eau-de-parfum-3x10ml",
        "burberry": "burberry-women-s-miniature-perfume-set-4x5ml-her-london-dream-her-edt-her-edp",
        "chloemini": "chloe-women-s-miniature-perfume-set-4x5ml-nomade-edt-rose-tangerine-edt-chloe-edp-nomade-edp",
        "dgmini": "dolce-gabbana-women-s-miniature-fragrance-set-devotion-q-blue-jasmine-the-one-light-blue",
        "choo": "jimmy-choo-i-want-choo-forever-eau-de-parfum-4-5ml-miniature-women-s-floral-gourmand-fragrance",
        "chooset": "jimmy-choo-women-s-miniature-fragrance-gift-set-5x4-5ml-5-piece-perfume-collection",
        "pacow": "paco-rabanne-womens-miniature-set-lady-million-olympea-fame-5ml-6ml-4ml-4ml",
        "milkbody": "vilvah-milk-body-kit-goat-milk-body-wash-milk-body-lotion-deep-hydration-skin-softening-nourishment-oat-milk-olive-squalane-coconut-oil-vanilla-scent",
        "footkit": "vilvah-foot-cream-body-lotion-kit",
        "footspa": "deyga-mini-foot-spa-combo",
    },
    "soldout": ["chooset"],
    "titles": {},
    "shop": ["chloe", "lumiere", "bloom", "dkny", "guerlain", "trussardi", "milkbody", "footspa"],
    "body": """<p><strong>Quick answer:</strong> the easiest Christmas gift for mum is a perfume gift set of a scent that matches what she already likes: a full bottle with a travel spray or a body lotion, ready to give. If you do not know her perfume, a miniature set lets her try four or five. For a mum who prefers skincare, a Vilvah or Deyga pamper kit is a safe choice. Everything in this guide was in stock when we wrote it, and the notes come from our product pages.</p>

<h2>For a mum who loves white florals</h2>
<ul>
<li><strong>[[bloom|Gucci Bloom Eau de Parfum Gift Set]]</strong>: 100ml eau de parfum, 10ml travel spray and 100ml body lotion. Jasmine bud, tuberose and Rangoon creeper: a full, creamy white floral.</li>
<li><strong>[[lumiere|Elie Saab Le Parfum Lumière Gift Set]]</strong>: 90ml eau de parfum, 10ml travel spray and 75ml body lotion. Mandarin, orange blossom and ylang-ylang, then jasmine and tuberose, over patchouli, amber and musk.</li>
<li><strong>[[trussardi|Trussardi Pure Jasmine Lifestyle Mini Gift Set]]</strong>: 60ml eau de parfum plus 10ml and 7ml sprays. Bergamot, pistachio and neroli over jasmine and champaca, with vanilla, sandalwood and patchouli.</li>
</ul>

<h2>For a mum who likes fruity and fresh</h2>
<ul>
<li><strong>[[dkny|DKNY Be Delicious and Be Delicious Fresh Blossom Gift Set]]</strong>: two 30ml eaux de parfum, one crisp green apple and grapefruit, the other lighter with cassis, apricot, rose and jasmine. She can switch between them.</li>
<li><strong>[[chloe|Chloé Nomade Eau de Parfum Gift Set]]</strong>: 75ml with a 20ml travel spray. Mirabelle plum, freesia and oakmoss, a grown-up floral chypre.</li>
</ul>

<h2>For a mum who likes warm and sweet</h2>
<ul>
<li><strong>[[devotion|Dolce &amp; Gabbana Devotion Gift Set]]</strong>: 50ml with a 10ml travel spray. Candied citrus, orange blossom and Madagascar vanilla.</li>
<li><strong>[[choo|Jimmy Choo I Want Choo Forever 4.5ml]]</strong>: rose and bitter almond, cherry and jasmine, over vanilla, tonka and amber. A tiny bottle for a stocking. The [[chooset|Jimmy Choo 5-piece miniature set]] is sold out at the moment.</li>
</ul>

<h2>If you do not know her perfume: miniature sets</h2>
<ul>
<li>[[guerlain|Guerlain Mon Guerlain Miniature Set 4 x 5ml]]: two Mon Guerlain eaux de parfum, Mon Guerlain Florale and Bloom of Rose. Lavender, jasmine sambac and vanilla run through all four.</li>
<li>[[burberry|Burberry Women’s Miniature Set 4 x 5ml]]: Her London Dream, Her eau de toilette and two Her eaux de parfum.</li>
<li>[[chloemini|Chloé Women’s Miniature Set 4 x 5ml]]: Nomade eau de toilette and eau de parfum, Rose Tangerine and the signature Chloé eau de parfum.</li>
<li>[[dgmini|Dolce &amp; Gabbana Women’s Miniature Set]]: Devotion, Q, Blue Jasmine, The One and Light Blue.</li>
<li>[[pacow|Paco Rabanne Women’s Miniature Set]]: Lady Million, Olympéa, Fame eau de parfum and Fame parfum. More in our <a href="/blogs/journal/paco-rabanne-perfume-for-her">Paco Rabanne for her guide</a>.</li>
<li>[[korloff|Korloff Paris Discovery Set 3 x 10ml]]: Miss, Lady and Korlove, three of the house’s women’s scents.</li>
</ul>

<h2>For a mum who prefers skincare: pamper kits</h2>
<ul>
<li>[[milkbody|Vilvah Milk Body Kit]]: Goat Milk Body Wash with a soft vanilla scent and Milk Body Lotion with oat milk, ceramide and olive squalane.</li>
<li>[[footkit|Vilvah Foot Cream &amp; Body Lotion Kit]]: a rich foot cream with shea, mango and cocoa butters and peppermint oil, plus the Milk Body Lotion.</li>
<li>[[footspa|Deyga Mini Foot Spa Combo]]: a salt foot soak, a sugar foot scrub and a foot butter for a home pedicure.</li>
</ul>
<p>For more ideas see our <a href="/blogs/journal/skincare-gift-sets-guide">skincare gift sets guide</a>, <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a>, <a href="/blogs/journal/last-minute-christmas-gifts">last-minute Christmas gifts</a>, and the collections <a href="/collections/perfume-gift-sets-for-her">perfume gift sets for her</a> and <a href="/collections/christmas-gifts">Christmas gifts</a>.</p>

<h2>Good to know</h2>
<p>Everything is 100% authentic and ships from the UK, with free UK delivery on orders over £40. Gift sets sell out quickly in December, so check the page before you plan around one. For delivery times before Christmas, see our <a href="/pages/shipping">shipping page</a>.</p>""",
    "faq": [
        ["What is a good Christmas gift for mum?", "A perfume gift set of a scent she already likes, with a travel spray or body lotion, is the easiest choice. If you do not know her perfume, a miniature set lets her try several. For a skincare lover, a Vilvah or Deyga pamper kit works well."],
        ["Which perfume gift sets for her include a body lotion?", "The Gucci Bloom Eau de Parfum Gift Set and the Elie Saab Le Parfum Lumière Gift Set both include a body lotion and a travel spray with the full bottle."],
        ["Is the Jimmy Choo miniature set in stock?", "The Jimmy Choo 5-piece miniature set is sold out at the moment. The I Want Choo Forever 4.5ml miniature is in stock."],
        ["Are your perfume gift sets authentic?", "Yes. Every fragrance we sell is 100% authentic and ships from the UK, with free UK delivery on orders over £40."],
    ],
}
build(A, json.load(open(sys.argv[1])), "guide_christmas_gifts_for_mum_2026-12-12.jsonl")

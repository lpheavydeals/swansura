"""Journal guide 'Classic perfumes for women: Nina Ricci, Trussardi, Korloff, Chopard and Hermès' (user, 10 Dec 2026: 'Write and Publish All').
Why: well-known houses for 'a perfume for mum' Christmas gifts, no guide yet; ~25 in stock.
Facts = each live description ('Fragrance notes', or the notes named in the description where none are listed). NO PRICES.
Usage: python3 tools/shopify/guide_womens_classics.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
A = {
    "title": "Classic perfumes for women: Nina Ricci, Trussardi, Korloff, Chopard and Hermès",
    "handle": "classic-womens-perfume-guide",
    "tag": "Gift guide",
    "summary": "Five houses for a classic women’s perfume gift: Nina Ricci L’Air du Temps and Nina, Trussardi Pure Jasmine and Delicate Rose, Korloff, Chopard Iris Malika and the Hermès Jardins miniatures, with their notes.",
    "mt": "Classic Women’s Perfume: Nina Ricci & Korloff | Swansura",
    "md": "Nina Ricci, Trussardi, Korloff, Chopard and Hermès perfumes for women compared by notes, with gift sets and minis and how to choose.",
    "pick": {
        "air": "nina-ricci-lair-du-temps-eau-de-toilette-women-s-floral-fragrance",
        "illusion": "nina-ricci-nina-illusion-eau-de-parfum-50ml-women-s-floral-fruity-fragrance",
        "gold": "nina-ricci-nina-precious-gold-eau-de-parfum-50ml-women-s-floral-gourmand-fragrance",
        "jasmine": "trussardi-pure-jasmine-eau-de-parfum-90ml-women-s-floral-fragrance",
        "jasmineset": "trussardi-pure-jasmine-lifestyle-mini-gift-set-eau-de-parfum-60ml-10ml-7ml",
        "rose": "trussardi-delicate-rose-eau-de-toilette-100ml-women-s-floral-fruity-fragrance",
        "ruby": "trussardi-ruby-red-eau-de-parfum-gift-set-60ml-stardust-body-emulsion-125ml-women-s-fragrance-set",
        "miss": "miss-korloff-eau-de-parfum-88ml",
        "lady": "korloff-lady-intense-eau-de-parfum-88ml",
        "royalrose": "korloff-royal-rose-eau-de-parfum-88ml",
        "kdisc": "korloff-paris-discovery-set-eau-de-parfum-3x10ml",
        "soir": "korloff-un-soir-a-paris-eau-de-parfum-100ml",
        "iris": "chopard-imperiale-iris-malika-eau-de-parfum-100ml-luxury-women-s-floral-fragrance",
        "gardens": "chopard-gardens-of-paradise-discovery-set-4x10ml-luxury-unisex-eau-de-parfum-gift-set",
        "hset": "hermes-miniature-edt-gift-set-4-x-7-5ml-unisex-fragrances",
        "toit": "hermes-un-jardin-sur-le-toit-eau-de-toilette-15ml-miniature-unisex-fragrance",
        "med": "hermes-un-jardin-en-mediterranee-eau-de-toilette-15ml-miniature-unisex-fragrance",
        "cythere": "hermes-un-jardin-a-cythere-eau-de-toilette-15ml-miniature-unisex-fragrance",
    },
    "soldout": ["soir"],
    "titles": {},
    "shop": ["air", "jasmine", "miss", "iris", "rose", "hset", "illusion", "ruby"],
    "body": """<p>When the brief is “a nice perfume for Mum”, a well-known house is a safe start. Nina Ricci, Trussardi, Korloff, Chopard and Hermès all make women’s fragrances with a long history, and between them they cover soft florals, fruity scents, powdery iris and fresh garden colognes. This guide goes through the ones we stock, with the notes from each product page, plus the gift sets and miniatures.</p>

<h2>Nina Ricci</h2>
<ul>
<li><strong>[[air|L’Air du Temps Eau de Toilette]]</strong>: carnation, rose, neroli, peach and bergamot, then jasmine, ylang-ylang, violet, iris, rosemary and orchid, over sandalwood, musk, cedarwood, amber, benzoin and oakmoss. A soft, spicy floral, in 30ml and 100ml.</li>
<li><strong>[[illusion|Nina Illusion]]</strong>: citrus, apple and fruity accords, then floral accords and jasmine, over vanilla, musk and woods. Fruity and playful.</li>
<li><strong>[[gold|Nina Precious Gold]]</strong>: fruity accords and citrus, then floral accords and jasmine, over vanilla, amber, musk and woods. Like Illusion with a warmer, amber base.</li>
</ul>

<h2>Trussardi</h2>
<ul>
<li><strong>[[jasmine|Pure Jasmine Eau de Parfum]]</strong>: bergamot, pistachio and neroli, then jasmine, champaca and mugane, over vanilla, sandalwood and patchouli. Also as a [[jasmineset|gift set]] with a 60ml bottle plus 10ml and 7ml minis.</li>
<li><strong>[[rose|Delicate Rose Eau de Toilette]]</strong>: kumquat, yuzu and bamboo, then rose, lotus, jasmine and apple, over musk, cedarwood and sandalwood. Fresh and light.</li>
<li><strong>[[ruby|Ruby Red gift set]]</strong>: a 60ml eau de parfum (fruity accords and citrus, rose and jasmine, amber, vanilla, musk and woods) with a 125ml Stardust body emulsion.</li>
</ul>

<h2>Korloff</h2>
<p>Korloff’s pages describe their notes in words rather than a list, so these are the notes each description names.</p>
<ul>
<li><strong>[[miss|Miss Korloff]]</strong>: apple, mandarin, cassis and ylang-ylang, then lily of the valley, lotus and rhubarb, over musk, vanilla and white cedar. A light fruity floral.</li>
<li><strong>[[lady|Korloff Lady Intense]]</strong>: pear, mandarin and orange, then orange blossom, jasmine and tuberose, over musk, sandalwood and cedarwood. A creamy white floral.</li>
<li><strong>[[royalrose|Korloff Royal Rose]]</strong>: bergamot, mandarin and pink pepper, then rose, elemi and incense, over woods, sandalwood and patchouli. A rose with a smoky edge.</li>
<li><strong>[[kdisc|Korloff Paris Discovery Set]]</strong>: three 10ml sprays, Miss, Lady and Korlove. A small way to try the house.</li>
</ul>
<p>[[soir|Un Soir à Paris]] is sold out at the moment; use <em>Notify me when back</em> on its page if you would like an email when it returns.</p>

<h2>Chopard</h2>
<ul>
<li><strong>[[iris|Imperiale Iris Malika]]</strong>: spices and red berries, then iris and jasmine, over vanilla, benzoin and woods. Soft and powdery.</li>
<li><strong>[[gardens|Gardens of Paradise Discovery Set]]</strong>: four 10ml eaux de parfum, Orange Mauresque, Miel d’Arabie, Jasmin Moghol and Rose Seljuke. Unisex, and a good gift for someone who likes to try several scents.</li>
</ul>

<h2>Hermès Jardins miniatures</h2>
<p>The Hermès pages give key notes only, so these are short. The [[hset|Hermès miniature gift set]] holds four 7.5ml eaux de toilette: Un Jardin à Cythère, Un Jardin sur le Nil, Le Jardin de Monsieur Li and Un Jardin sur la Lagune. Single 15ml minis:</p>
<ul>
<li><strong>[[cythere|Un Jardin à Cythère]]</strong>: citrus, pistachio and olive tree.</li>
<li><strong>[[toit|Un Jardin sur le Toit]]</strong>: apple, pear, rose, green accords and woody notes.</li>
<li><strong>[[med|Un Jardin en Méditerranée]]</strong>: fig, citrus notes, floral accords and woody notes.</li>
</ul>
<p>All the Hermès Jardins scents are unisex.</p>

<h2>Which one should you choose?</h2>
<ul>
<li><strong>For someone who likes traditional florals:</strong> L’Air du Temps or Lady Intense.</li>
<li><strong>For fruity and easy:</strong> Nina Illusion, Miss Korloff or Delicate Rose.</li>
<li><strong>For soft and powdery:</strong> Iris Malika.</li>
<li><strong>For something to open, not just one bottle:</strong> the Trussardi gift sets, the Korloff or Chopard discovery sets, or the Hermès miniatures.</li>
</ul>

<h2>Buying them at Swansura</h2>
<p>Every bottle is 100% authentic and ships from the UK, with free UK delivery over £40. See the full ranges on our <a href="/collections/nina-ricci">Nina Ricci</a>, <a href="/collections/trussardi">Trussardi</a>, <a href="/collections/korloff">Korloff</a>, <a href="/collections/chopard">Chopard</a> and <a href="/collections/hermes">Hermès</a> pages, our <a href="/collections/perfume-gift-sets-for-her">perfume gift sets for her</a>, or more by mood in our <a href="/blogs/journal/womens-perfume-under-50">women’s perfume guide</a>.</p>
""",
    "faq": [
        ["What does Nina Ricci L’Air du Temps smell like?", "Carnation, rose, neroli, peach and bergamot open it, jasmine, ylang-ylang, violet and iris form the heart, and sandalwood, musk, cedarwood, amber, benzoin and oakmoss make the base. It is a soft, spicy floral."],
        ["What is in the Hermès miniature gift set?", "Four 7.5ml eaux de toilette from the Jardins collection: Un Jardin à Cythère, Un Jardin sur le Nil, Le Jardin de Monsieur Li and Un Jardin sur la Lagune."],
        ["Which Korloff perfume is the lightest?", "Miss Korloff, a fruity floral with apple, mandarin and cassis, then lily of the valley, lotus and rhubarb, over musk, vanilla and white cedar."],
        ["Are these perfumes genuine?", "Yes. Every bottle we sell is 100% authentic and ships from the UK, with free UK delivery on orders over £40."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_womens_classics_2026-12-10.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_womens_classics_2026-12-10.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

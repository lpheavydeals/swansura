"""Journal guide 'Vilvah lip balms compared' (user, 18 Dec 2026).
Why: Lemon + Grapefruit balms sold together (#1068, 17 Dec); GSC 'vilvah lip balm review'; Vilvah = best margin.
Facts = live descriptions + stored custom.inci (Admin 18 Dec). No claims (lightening / pigmentation / healing). NO PRICES.
Usage: python3 tools/shopify/guide_vilvah_lip_balms.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Vilvah lip balms compared: Rose Milk, Mango Shake, Filter Kaapi, Lemon, Grapefruit and SPF 30",
    "handle": "vilvah-lip-balm-guide",
    "tag": "Skin Studio",
    "summary": "Every Vilvah lip balm compared: the tinted Rose Milk, Mango Shake and Filter Kaapi balms, Lemon and Grapefruit, the Milk Lip Balm SPF 30, and the lip kits and gift box, with their ingredients.",
    "mt": "Vilvah Lip Balms Compared: Tints & Ingredients | Swansura",
    "md": "Every Vilvah lip balm compared: Rose Milk, Mango Shake, Filter Kaapi, Lemon, Grapefruit and SPF 30, with their ingredients, tints and the lip kits.",
    "pick": {
        "lemon": "vilvah-natural-lemon-lip-balm-10g-deep-hydration-pigmentation-reduction-with-shea-butter-avocado-oil-vitamin-e",
        "grape": "vilvah-grape-fruit-lip-balm-10g",
        "rose": "vilvah-rose-milk-lip-balm-10g",
        "mango": "vilvah-mango-shake-lip-balm-10g",
        "kaapi": "vilvah-filter-kaapi-lip-balm-10g",
        "bun": "vilvah-cream-bun-lip-balm-10g",
        "spf": "vilvah-milk-lip-balm-spf-30-pa-natural-uv-protection-hydrating-lip-care-for-all-skin-types",
        "tinted": "vilvah-tinted-lip-balm-kit",
        "box": "vilvah-x-annapoorna-gift-box",
        "nourish": "vilvah-lip-nourishing-kit-grapefruit-lip-balm-lip-scrub-exfoliates-hydrates-softens-natural-tint-shea-butter-graperfruit-avocado-oil",
        "scrub": "vilvah-natural-lip-scrub-10-g-lemon-shea-butter-exfoliator-for-pigmented-dry-chapped-lips-gentle-sugar-polish-for-soft-even-lips",
    },
    "titles": {},
    "soldout": ["bun"],
    "shop": ["rose", "mango", "kaapi", "grape", "lemon", "spf", "tinted", "box"],
    "body": """<p><strong>Quick answer:</strong> Vilvah makes three kinds of lip balm. The <strong>tinted balms</strong> (Rose Milk, Mango Shake, Filter Kaapi and Grapefruit) add a sheer colour; the <strong>Lemon</strong> balm is untinted with a fresh citrus scent; and the <strong>Milk Lip Balm SPF 30 PA+++</strong> is the one to wear in the sun. All are 10g. The ingredients below come from our product pages, where each balm has its list on the Ingredients tab.</p>

<h2>Which Vilvah lip balm has which tint?</h2>
<ul>
<li><strong>Rose Milk:</strong> a soft pink tint.</li>
<li><strong>Mango Shake:</strong> a reddish-orange tint with a glazed finish.</li>
<li><strong>Filter Kaapi:</strong> a soft brown tint.</li>
<li><strong>Grapefruit:</strong> a sheer red tint from red iron oxide.</li>
<li><strong>Lemon:</strong> no tint.</li>
<li><strong>Milk Lip Balm SPF 30:</strong> no tint; mineral UV filters.</li>
</ul>

<h2>The tinted, drink-inspired balms</h2>
<p>Vilvah named three of its balms after South Indian drinks:</p>
<ul>
<li><strong>[[rose|Vilvah Rose Milk Lip Balm]]:</strong> paneer rose extract, olive squalane, avocado butter, shea butter, coconut extract and 1% vitamin E oil.</li>
<li><strong>[[mango|Vilvah Mango Shake Lip Balm]]:</strong> Alphonso mango pulp extract, mango butter, coconut milk, olive squalane, shea butter, sweet almond oil and vitamin E. The colour builds with a second coat.</li>
<li><strong>[[kaapi|Vilvah Filter Kaapi Lip Balm]]:</strong> coffee oil and Annapoorna coffee extract, with shea butter, coconut milk, olive squalane, sweet almond oil and 1% vitamin E oil.</li>
</ul>
<p>These three pages list key ingredients; ask us if you need the full list before buying. [[bun|Vilvah Cream Bun Lip Balm]] is sold out on its own at the moment, but it comes in the [[tinted|Vilvah Tinted Lip Balm Kit]] with a Mango Milkshake balm, and the kit's page carries the full ingredient list of both.</p>

<h2>Lemon and Grapefruit</h2>
<p>These two share the same short base: organic shea butter, avocado oil, almond oil and unrefined beeswax.</p>
<ul>
<li><strong>[[lemon|Vilvah Natural Lemon Lip Balm]]:</strong> that base with lemon essential oil, five ingredients in all, and no tint.</li>
<li><strong>[[grape|Vilvah Grape Fruit Lip Balm]]:</strong> the same base with grapefruit essential oil and red iron oxide for a sheer tint, six ingredients in all.</li>
</ul>

<h2>For daytime: the SPF lip balm</h2>
<p>[[spf|Vilvah Milk Lip Balm SPF 30 PA+++]] uses zinc oxide and titanium dioxide as UV filters, with soy milk extract, shea, soy and kokum butters, wheat germ oil and a soft vanilla note. Apply it before going outside and reapply through the day, after eating, drinking or swimming. Our <a href="/blogs/journal/lip-balm-guide">lip balm guide</a> explains SPF, tinted and natural balms in more detail.</p>

<h2>Lip kits and gifts</h2>
<ul>
<li><strong>[[tinted|Vilvah Tinted Lip Balm Kit]]:</strong> Cream Bun and Mango Milkshake balms.</li>
<li><strong>[[box|Vilvah x Annapoorna Gift Box]]:</strong> Filter Kaapi and Rose Milk balms with Annapoorna coffee beans.</li>
<li><strong>[[nourish|Vilvah Lip Nourishing Kit]]:</strong> the Vilvah lip scrub with the Grapefruit balm.</li>
</ul>
<p>The [[scrub|Vilvah Natural Lip Scrub]] is organic sugar in the same shea, avocado and almond base, with lemon and spearmint oils. Use it two or three times a week, then a balm; our <a href="/blogs/journal/how-to-use-lip-scrub">lip scrub guide</a> has the steps. More small gifts are in our <a href="/blogs/journal/skincare-gifts-under-25">skincare gifts under £25 guide</a>.</p>

<h2>Good to know</h2>
<ul>
<li>Several Vilvah balms list beeswax or almond oil, so not every one is vegan or suits anyone avoiding nuts; check the Ingredients tab.</li>
<li>Several contain essential oils, so patch test before first use, and do not use a scrub on cracked or sore lips. If dry or sore lips do not settle, ask a pharmacist or GP.</li>
<li>We are an official UK partner of Vilvah, and every order ships from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop all <a href="/collections/vilvah">Vilvah</a> or every <a href="/collections/lip-balm">lip balm and lip care</a> product. New to the brand? Read our <a href="/blogs/journal/vilvah-uk">Vilvah guide</a>.</p>""",
    "faq": [
        ["Which Vilvah lip balm is tinted?", "Rose Milk (soft pink), Mango Shake (reddish-orange), Filter Kaapi (soft brown) and Grapefruit (sheer red). The Lemon balm and the Milk Lip Balm SPF 30 have no tint."],
        ["Does any Vilvah lip balm have SPF?", "Yes, the Milk Lip Balm SPF 30 PA+++, with zinc oxide and titanium dioxide."],
        ["Are Vilvah lip balms vegan?", "Most are not: the Lemon, Grapefruit and SPF 30 balms list beeswax. Check each product's Ingredients tab."],
        ["What is in the Vilvah x Annapoorna Gift Box?", "The Filter Kaapi and Rose Milk lip balms, with Annapoorna coffee beans."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_vilvah_lip_balms_2026-12-18.jsonl")

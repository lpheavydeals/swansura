"""Journal guide 'Highborn London skincare: what is in each product and where to start' (user, 5 Dec 2026: 'Write and Publish All').
Why: highborn london 1,000/mo; 22 Highborn products in stock (Shopify Collective, supplier-shipped: no delivery-rate promise).
Facts = Key ingredients / What's in the set / Good to know in each live description; no effect claims.
NO PRICES. Usage: python3 tools/shopify/guide_highborn_london.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
A = {
    "title": "Highborn London skincare: what is in each product and where to start",
    "handle": "highborn-london-skincare-guide",
    "tag": "Skin Studio",
    "summary": "A walk through the Highborn London range in routine order, from Crystal Cleanser to Night Elixir, with the named ingredients of each product and what is in each set.",
    "mt": "Highborn London Skincare: Where to Start | Swansura",
    "md": "Highborn London skincare in routine order: cleanser, toner, serums, moisturisers, Night Elixir, lip butter and sets, with ingredients named.",
    "pick": {
        "cleanser": "crystal-cleanser-100ml",
        "toner": "diamond-toner-100ml",
        "ct": "cleanse-and-tone-pack",
        "pre": "pre-eminent-beauty-serum",
        "youth": "youthboost-anti-ageing-peptide-serum",
        "moist": "moistureburst-hydrating-glow-ceramide-serum",
        "baku": "bakuchiol-youth-elixir",
        "eye": "imperial-eye-gel",
        "imp": "imperial-moisturiser",
        "glow": "glowguard-spf30-anti-ageing-moisturiser",
        "gel": "organic-hydration-gel",
        "oil": "organic-age-defying-facial-oil",
        "night": "night-elixir",
        "lip": "superior-lip-butter-15ml",
        "lipl": "superior-lip-butter-large-50ml",
        "scrub": "natural-luminosity-scrub",
        "butter": "natural-luminosity-body-butter",
        "four": "four-phase-day-and-night",
        "dn": "ultimate-day-night-moisture-set",
        "rd": "revive-and-defy-starter-set",
        "seven": "seven-phase-collection",
    },
    "titles": {},
    "shop": ["cleanser", "pre", "imp", "night", "eye", "glow", "lip", "four"],
    "body": """<p>Highborn London is a British skincare brand made in England. Its range is small enough to follow as one routine: a cleanser and toner, a few serums, day and night creams, an eye gel and a lip butter, plus a body scrub and body butter. This guide goes through the products in the order you would use them, with the ingredients each product names, so you can build a routine or pick a single first product.</p>

<h2>Step 1: cleanse and tone</h2>
<ul>
<li><strong>[[cleanser|Crystal Cleanser]]</strong> (100ml) is a gentle face cleanser for morning and night that names Co-Enzyme Q10 as its key ingredient. Massage it over the face and neck, then rinse or remove with a warm cloth.</li>
<li><strong>[[toner|Diamond Toner]]</strong> (100ml) is a moisturising toner that follows the cleanser. Sweep it on with a cotton pad or press it in with your hands.</li>
</ul>
<p>The [[ct|Cleanse and Tone Pack]] puts a Highborn London cleanser and toner together. New to toners? Our <a href="/blogs/journal/toner-for-dry-skin">toner guide</a> explains where one fits.</p>

<h2>Step 2: serum</h2>
<ul>
<li><strong>[[pre|Pre-Eminent Beauty Serum]]</strong> is a light, non-oily serum that names hyaluronic acid and vitamin C. It comes in a 50ml or 30ml jar, or a 30ml bottle.</li>
<li><strong>[[youth|YOUTHBOOST Peptide Serum]]</strong> names four peptides: Matrixyl 3000, Argireline, Tripeptide-5 and Copper Tripeptide-1.</li>
<li><strong>[[moist|MOISTUREBURST Hydrating Glow Ceramide Serum]]</strong> (30ml or 50ml) is built around ceramides, lipids that are also found naturally in skin. The brand describes it as vegan-friendly.</li>
<li><strong>[[baku|Bakuchiol Youth Elixir]]</strong> is a bakuchiol serum the brand makes for mature and sensitive skin, for day or night.</li>
</ul>
<p>Our <a href="/blogs/journal/peptide-bakuchiol-serum-guide">peptide and bakuchiol serum guide</a> explains those two ingredients, and the <a href="/blogs/journal/face-serum-guide">face serum guide</a> covers how to layer serums.</p>

<h2>Step 3: eyes</h2>
<p><strong>[[eye|Imperial Eye Gel]]</strong> (15ml) names glycerin, a form of hyaluronic acid, and argan, avocado and sunflower oils. Pat a small amount around the eye area after your serum.</p>

<h2>Step 4: moisturise by day</h2>
<ul>
<li><strong>[[imp|Imperial Moisturiser]]</strong> (50ml) is a rich face cream for dry skin, used each morning before sunscreen.</li>
<li><strong>[[glow|GLOWGUARD SPF30 Moisturiser]]</strong> combines a moisturiser with non-nano zinc oxide, a mineral UV filter, plus niacinamide, aloe vera, baobab, jojoba and prickly pear seed oils, green tea and vitamin E.</li>
<li><strong>[[gel|Organic Hydration Gel]]</strong> (100ml tube) is a light gel to use on its own or under a moisturiser. The brand describes it as organic and vegan.</li>
<li><strong>[[oil|Organic Facial Oil]]</strong> is a blend of organic botanical oils for those who like a face oil.</li>
</ul>
<p>Not sure which texture suits you? See our <a href="/blogs/journal/moisturiser-for-your-skin-type">moisturiser by skin type guide</a>.</p>

<h2>Step 5: night</h2>
<p><strong>[[night|Night Elixir]]</strong> is a rich night cream for dry skin, the last step before bed. It comes in 50ml, or a 10ml size to try first.</p>

<h2>Lips and body</h2>
<ul>
<li><strong>[[lip|Superior Lip Butter]]</strong> comes in a 15ml jar or a [[lipl|large 50ml jar]], made with RSPO-certified organic palm oil.</li>
<li><strong>[[scrub|Natural Luminosity Scrub]]</strong> is a body scrub in a large glass jar, for a weekly pamper before body butter.</li>
<li><strong>[[butter|Natural Luminosity Body Butter]]</strong> (220ml glass jar) is a rich butter for the body and, if you like, the face. The brand states it is paraben and sulphate free.</li>
</ul>

<h2>The sets</h2>
<ul>
<li><strong>[[four|Four Phase Day and Night]]</strong>: Pre-Eminent Beauty Serum (30ml, jar or bottle), Imperial Eye Gel (15ml), Imperial Moisturiser (50g) and Night Elixir (50g). The fullest way to start.</li>
<li><strong>[[dn|Ultimate Day &amp; Night Moisture Set]]</strong>: Imperial Moisturiser and Night Elixir, 50ml jars each.</li>
<li><strong>[[rd|Revive and Defy Starter Set]]</strong>: Pre-Eminent Beauty Serum (30ml bottle) and Imperial Eye Gel (15ml jar).</li>
<li><strong>[[seven|Seven Phase Collection]]</strong>: seven Highborn London products covering cleansing, toning, face and neck, eyes, a daytime step, lips and night.</li>
</ul>

<h2>Where to start</h2>
<ul>
<li><strong>One product:</strong> Imperial Moisturiser for dry skin, or the 10ml Night Elixir to try the brand.</li>
<li><strong>A simple routine:</strong> Crystal Cleanser, Pre-Eminent Beauty Serum and Imperial Moisturiser, with sunscreen in the day.</li>
<li><strong>As a gift:</strong> the Ultimate Day &amp; Night Moisture Set or the Four Phase Day and Night.</li>
</ul>
<p>Patch test any new product before first use, and if your skin is irritated or you have a skin condition, ask a pharmacist or GP first.</p>

<h2>Buying Highborn London at Swansura</h2>
<p>Every product is 100% authentic and shipped from the UK. See the full range on our <a href="/collections/highborn-london">Highborn London page</a>.</p>
""",
    "faq": [
        ["Where is Highborn London skincare made?", "Highborn London products are made in England."],
        ["What is in the Highborn London Four Phase Day and Night set?", "Pre-Eminent Beauty Serum (30ml, in a jar or a bottle), Imperial Eye Gel (15ml), Imperial Moisturiser (50g) and Night Elixir (50g)."],
        ["Which Highborn London product has SPF?", "GLOWGUARD SPF30 Moisturiser, which uses non-nano zinc oxide, a mineral UV filter."],
        ["Is there a small size to try Highborn London?", "Night Elixir comes in a 10ml size as well as 50ml, and Superior Lip Butter comes in a 15ml jar."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_highborn_london_2026-12-05.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_highborn_london_2026-12-05.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

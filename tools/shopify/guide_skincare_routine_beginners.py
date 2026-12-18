"""Journal guide 'A simple skincare routine for beginners' (user, 18 Dec 2026).
Why: January 'new routine' searches; links the face wash / toner / serum / moisturiser guides. Facts = live descriptions (18 Dec).
No skin-effect claims. NO PRICES. Usage: python3 tools/shopify/guide_skincare_routine_beginners.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "A simple skincare routine for beginners: cleanse, tone, serum, moisturise and SPF",
    "handle": "skincare-routine-for-beginners",
    "tag": "Skin Studio",
    "summary": "A simple skincare routine for beginners in five steps, with Vilvah and Deyga products for dry, oily and sensitive skin, plus the order to apply them and how to start.",
    "mt": "Skincare Routine for Beginners: 5 Simple Steps | Swansura",
    "md": "A simple skincare routine for beginners: cleanse, tone, serum, moisturise and SPF, with Vilvah and Deyga picks for dry, oily and sensitive skin.",
    "pick": {
        "oat": "deyga-oat-milk-face-wash-100-ml",
        "ff": "vilvah-fragrance-free-cream-face-wash-100ml-gentle-hydrating-cleanser-for-sensitive-dry-skin-sulfate-free-paraben-free-silicone-free-enriched-with-banana-coconut-milk-extracts",
        "powder": "vilvah-store-milk-powder-face-wash-50g-brightening-powder-to-foam-cleanser-with-rice-complex-hyaluronic-acid-papain-for-normal-to-oily-skin-fragrance-talc-free",
        "rose": "deyga-pure-rose-water-toner-100-ml",
        "milktoner": "vilvah-milk-face-toner-100ml-earth-marine-water-rice-milk-glycolic-acid-pore-minimizer-hydrating-brightening-toner",
        "drops": "milk-drops-brightening-serum-40-ml-rice-milk-alpha-arbutin-skin-brightening-treatment-for-dark-spots-uneven-skin-tone",
        "ha": "deyga-2-hyaluronic-acid-serum-20ml",
        "ultra": "vilvah-ultra-moisturising-cream-anti-aging-hydration-for-fine-lines-wrinkles-50ml",
        "deep": "deyga-deep-moisturising-face-cream-30g",
        "light": "deyga-light-moisturising-face-cream-30g",
        "spf": "vilvah-skin-finish-sunscreen-spf-50-pa",
        "dspf": "deyga-sunscreen-50ml",
        "kit": "vilvah-skin-hydration-kit-milk-face-toner-milk-drops-brightening-serum-hydrate-minimize-pores-brighten-skin-naturally",
    },
    "titles": {},
    "shop": ["oat", "powder", "rose", "drops", "ha", "ultra", "light", "spf"],
    "body": """<p><strong>Quick answer:</strong> a beginner's skincare routine needs only five steps, and you can start with three. In the morning: <strong>cleanse, moisturise, sunscreen</strong>. In the evening: <strong>cleanse and moisturise</strong>. When that feels easy, add a <strong>toner</strong> and a <strong>serum</strong> between cleansing and moisturising. Below are Vilvah and Deyga picks for each step, with their ingredients from our product pages.</p>

<h2>The order: thinnest to thickest</h2>
<ol>
<li><strong>Cleanse</strong> to wash away the day.</li>
<li><strong>Tone</strong> (optional) for a light layer of hydration.</li>
<li><strong>Serum</strong> (optional): a few drops of a watery serum.</li>
<li><strong>Moisturise</strong> to seal it all in.</li>
<li><strong>Sunscreen</strong>, mornings only, as the last step.</li>
</ol>

<h2>Step 1: cleanse</h2>
<ul>
<li><strong>Dry skin:</strong> [[oat|Deyga Oat Milk Face Wash]], a cream cleanser with oat milk, mild coconut-derived cleansers and provitamin B5. It contains added fragrance.</li>
<li><strong>Sensitive skin:</strong> [[ff|Vilvah Fragrance-Free Cream Face Wash]], with banana fruit extract, hydrolysed wheat protein and no added fragrance.</li>
<li><strong>Oily skin:</strong> [[powder|Vilvah Milk Powder Face Wash]], a powder that foams with water: rice powder, rice milk extract, hyaluronic acid and papain, fragrance-free.</li>
</ul>
<p>Use lukewarm water, massage for about 30 seconds and pat dry. Our <a href="/blogs/journal/face-wash-for-your-skin-type">face wash guide</a> compares more cleansers.</p>

<h2>Step 2: tone (optional)</h2>
<ul>
<li>[[rose|Deyga Pure Rose Water Toner]] has two ingredients, rose and distilled water, and no alcohol. An easy first toner.</li>
<li>[[milktoner|Vilvah Milk Face Toner]] adds a little glycolic acid. If your skin is new to acids, start it every other evening, and wear sunscreen in the day.</li>
</ul>
<p>Our <a href="/blogs/journal/toner-for-dry-skin">toner guide</a> explains which suits which skin.</p>

<h2>Step 3: serum (optional)</h2>
<ul>
<li>[[drops|Vilvah Milk Drops Hydrating Serum]]: aloe vera juice, hyaluronic acid, rice milk extract, betaine and glycerin. Two or three drops on slightly damp skin. Our <a href="/blogs/journal/vilvah-milk-drops-serum">Milk Drops guide</a> has more.</li>
<li>[[ha|Deyga 2% Hyaluronic Acid Serum]]: a light serum with hyaluronic acid, centella and panthenol, and no added fragrance.</li>
</ul>
<p>The [[kit|Vilvah Skin Hydration Kit]] pairs the Milk Face Toner with Milk Drops. Our <a href="/blogs/journal/face-serum-guide">face serum guide</a> explains vitamin C, hyaluronic acid and niacinamide.</p>

<h2>Step 4: moisturise</h2>
<ul>
<li><strong>Dry skin:</strong> [[ultra|Vilvah Ultra Moisturising Cream]] (olive squalane and glycerine) or [[deep|Deyga Deep Moisturising Face Cream]] (shea butter, marula oil and almond oil).</li>
<li><strong>Oily skin:</strong> [[light|Deyga Light Moisturising Face Cream]], a fast-absorbing cream with rosehip seed oil, avocado oil and ectoin.</li>
</ul>
<p>Our <a href="/blogs/journal/moisturiser-for-your-skin-type">moisturiser guide</a> covers each skin type.</p>

<h2>Step 5: sunscreen, every morning</h2>
<p>[[spf|Vilvah Skin Finish Sunscreen SPF 50 PA+++]] is a light face sunscreen with titanium dioxide, niacinamide, sodium hyaluronate and ceramides. [[dspf|Deyga Sunscreen]] comes in SPF 30 or SPF 50 and uses zinc oxide. Apply a generous amount as the last step, and reapply every two hours in the sun.</p>

<h2>How to start</h2>
<ul>
<li><strong>Add one product at a time</strong>, a week or two apart, so you know how each one suits you.</li>
<li><strong>Patch test</strong> each new product on a small area first.</li>
<li><strong>Keep it simple in winter:</strong> our <a href="/blogs/journal/winter-skincare-dry-skin">winter skincare guide</a> has a routine for dry skin.</li>
<li>If your skin stays sore, red or flaky, ask a pharmacist or GP before adding more products.</li>
</ul>

<h2>Good to know</h2>
<ul>
<li>Every product page has the full ingredient list on its Ingredients tab.</li>
<li>We are an official UK partner of Vilvah and Deyga, and every order ships from the UK, with free UK delivery over £40.</li>
<li>Not sure which brand to start with? Read <a href="/blogs/journal/deyga-or-vilvah">Deyga or Vilvah</a>.</li>
</ul>
<p>Shop <a href="/collections/vilvah">Vilvah</a>, <a href="/collections/deyga">Deyga</a> or all <a href="/collections/skincare">skincare</a>.</p>""",
    "faq": [
        ["What is the correct order for a skincare routine?", "Cleanse, tone, serum, moisturise, then sunscreen in the morning: thinnest to thickest. Toner and serum are optional."],
        ["What is the simplest routine for a beginner?", "Cleanse, moisturise and sunscreen in the morning; cleanse and moisturise in the evening. Add a toner and serum later."],
        ["Which face wash should I start with?", "For dry skin, Deyga Oat Milk Face Wash; for sensitive skin, Vilvah Fragrance-Free Cream Face Wash; for oily skin, Vilvah Milk Powder Face Wash."],
        ["Do I need sunscreen in winter?", "Daylight reaches the skin all year, so many routines keep sunscreen as the last morning step every day. Vilvah Skin Finish Sunscreen SPF 50 PA+++ is light enough to wear under makeup."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_skincare_routine_beginners_2026-12-18.jsonl")

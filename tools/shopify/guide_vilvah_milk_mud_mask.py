"""Journal guide 'How to use Vilvah Milk Mud Mask and Milk Powder Face Wash' (user, 12 Dec 2026).
Why: GSC 29 Nov-5 Dec 'how to use vilvah milk mud mask' / 'vilvah mud mask how to use' ~30 impressions at pos 9-17;
ChatGPT + Google orders since 12 Nov include Milk Powder Face Wash (x3) and Milk Mud Mask. Facts = stored custom.inci
(Oil Control Kit = mask + powder wash) and live descriptions. No tan / brightening / oil-control / pore claims;
claim-named kits named once. NO PRICES. Usage: python3 tools/shopify/guide_vilvah_milk_mud_mask.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "How to use Vilvah Milk Mud Mask and Milk Powder Face Wash, and which kit to choose",
    "handle": "how-to-use-vilvah-milk-mud-mask",
    "tag": "Skin Studio",
    "summary": "Step by step: how to use the Vilvah Milk Mud Mask and the Milk Powder Face Wash, what is in each, how often, and which Vilvah kit pairs them with Milk Drops or the toner.",
    "mt": "How to Use Vilvah Milk Mud Mask & Face Wash | Swansura",
    "md": "How to use Vilvah Milk Mud Mask and Milk Powder Face Wash step by step, what is in them, how often, and which Vilvah kit to choose.",
    "pick": {
        "mud": "vilvah-milk-mud-mask-50ml-de-tan-brightening-face-mask-with-oat-milk-saffron-kaolin-clay-natural-tan-removal-oil-control-radiant-glow-for-all-skin-types",
        "powder": "vilvah-store-milk-powder-face-wash-50g-brightening-powder-to-foam-cleanser-with-rice-complex-hyaluronic-acid-papain-for-normal-to-oily-skin-fragrance-talc-free",
        "mfk": "vilvah-milk-face-kit-milk-mud-mask-milk-drops-brightening-serum-de-tans-brightens-clears-skin-oatmilk-saffron-rice-milk-extracts",
        "fbk": "vilvah-face-brightening-kit-milk-powder-face-wash-milk-drops-brightening-serum-duo-milky-cleanse-radiance-boost-evens-skin-tone-fades-dark-spots",
        "ock": "vilvah-oil-control-kit",
        "shk": "vilvah-skin-hydration-kit-milk-face-toner-milk-drops-brightening-serum-hydrate-minimize-pores-brighten-skin-naturally",
        "toner": "vilvah-milk-face-toner-100ml-earth-marine-water-rice-milk-glycolic-acid-pore-minimizer-hydrating-brightening-toner",
        "drops": "milk-drops-brightening-serum-40-ml-rice-milk-alpha-arbutin-skin-brightening-treatment-for-dark-spots-uneven-skin-tone",
        "rose": "vilvah-wild-rose-face-mask-100ml-natural-brightening-clay-mask-for-even-skin-tone-deep-hydration",
        "umc": "vilvah-ultra-moisturising-cream-anti-aging-hydration-for-fine-lines-wrinkles-50ml",
    },
    "titles": {},
    "shop": ["mud", "powder", "mfk", "fbk", "shk", "toner", "drops", "rose"],
    "body": """<p><strong>Quick answer:</strong> use the <strong>[[mud|Vilvah Milk Mud Mask]]</strong> once or twice a week: spread a thin layer on clean, dry skin, leave it for about 10 minutes, and rinse with lukewarm water before it dries completely. Use the <strong>[[powder|Vilvah Milk Powder Face Wash]]</strong> morning and evening: tip about half a teaspoon into damp palms, add a few drops of water, rub into a foam and massage over wet skin for 30 to 60 seconds, then rinse. Follow both with serum and moisturiser.</p>

<h2>What is in the Milk Mud Mask?</h2>
<p>A 50ml clay mask. Its stored ingredient list, in pack order: aqua, kaolin, liquorice root extract, glycerin, magnesium aluminium silicate, sorbitan stearate and sucrose cocoate, xanthan gum, caprylic/capric triglyceride, C15-19 alkane, oat milk extract, saffron extract, sodium benzoate and potassium sorbate.</p>
<ul>
<li><strong>Kaolin</strong> is a fine white clay that lifts everyday grime.</li>
<li><strong>Oat milk extract</strong> keeps the paste creamy and comfortable on the skin.</li>
<li><strong>Glycerin</strong> helps skin feel hydrated after rinsing.</li>
</ul>
<p>It has no added fragrance and is made without silicones or sulphates.</p>

<h2>How to use the Vilvah Milk Mud Mask, step by step</h2>
<ol>
<li>Cleanse your face and pat it dry.</li>
<li>Spread an even, thin layer with your fingertips or a brush, keeping clear of the eyes and lips.</li>
<li>Leave it on for about 10 minutes. Rinse it off before it dries and cracks: a clay mask that dries hard can leave skin feeling tight.</li>
<li>Rinse with lukewarm water and pat dry.</li>
<li>Follow with serum and moisturiser.</li>
</ol>
<p>Once or twice a week is enough. Patch test before first use, and skip it on broken or irritated skin.</p>

<h2>What is in the Milk Powder Face Wash?</h2>
<p>A 50g powder that turns into foam with water. Its list starts with corn starch, then mild cleansers (sodium lauryl sarcosinate, sodium cocoyl isethionate), betaine, rice powder, rice milk extract, hyaluronic acid, rice silk powder, oat flour, papain (an enzyme from papaya) and saffron extract. It is fragrance-free, talc-free and water-free, with a pH of 6 to 7 according to the brand. The fine rice powders give a gentle polish.</p>

<h2>How to use the Milk Powder Face Wash</h2>
<ol>
<li>Wet your face.</li>
<li>Tip about half a teaspoon of powder into damp palms. Keep water out of the tub, so the powder stays dry.</li>
<li>Add a few drops of water and rub your hands together until it foams.</li>
<li>Massage over the face for 30 to 60 seconds, avoiding the eyes, then rinse well.</li>
</ol>
<p>Use it morning and evening, and close the lid after each use. The brand suggests it for oily skin; if your skin feels dry after washing, use it once a day.</p>

<h2>Can I use them together?</h2>
<p>Yes. On mask days, wash with the powder first, then apply the mask, then serum and moisturiser. The [[ock|Vilvah Oil Control Kit]] holds exactly these two products.</p>

<h2>Which Vilvah milk kit should I choose?</h2>
<ul>
<li>[[mfk|Vilvah Milk Face Kit]]: Milk Mud Mask and Milk Drops serum, suggested for dry skin.</li>
<li>[[fbk|Vilvah Face Brightening Kit]]: Milk Powder Face Wash and Milk Drops serum, for oily and combination skin.</li>
<li>[[shk|Vilvah Skin Hydration Kit]]: [[toner|Milk Face Toner]] and Milk Drops. The toner holds a little glycolic acid, so start every other day and wear sunscreen.</li>
</ul>
<p>[[drops|Milk Drops]] is a light, water-based serum with aloe vera juice, hyaluronic acid and rice milk extract. Finish with a moisturiser such as the [[umc|Ultra Moisturising Cream]]. For a softer clay mask, the [[rose|Wild Rose Face Mask]] has just three ingredients: aloe vera, French pink clay and rose hydrosol.</p>
<p>More in our <a href="/blogs/journal/face-mask-guide">face mask guide</a>, <a href="/blogs/journal/face-wash-for-your-skin-type">face wash for your skin type</a> and <a href="/blogs/journal/vilvah-milk-drops-serum">Vilvah Milk Drops guide</a>, or shop the full range on our <a href="/collections/vilvah">Vilvah page</a>.</p>

<h2>Good to know</h2>
<p>We are the official UK partner of Vilvah, and everything ships from the UK, with free UK delivery on orders over £40. The full ingredient list of every product is on its Ingredients tab.</p>""",
    "faq": [
        ["How long do you leave the Vilvah Milk Mud Mask on?", "About 10 minutes. Rinse it off with lukewarm water before it dries completely."],
        ["How often should I use the Milk Mud Mask?", "Once or twice a week, on clean, dry skin, followed by serum and moisturiser."],
        ["How do you use Vilvah Milk Powder Face Wash?", "Tip about half a teaspoon into damp palms, add a few drops of water, rub into a foam, massage over wet skin for 30 to 60 seconds and rinse. Keep the tub dry and the lid closed."],
        ["Which Vilvah kit has the Milk Mud Mask?", "The Milk Face Kit pairs it with Milk Drops serum, and the Oil Control Kit pairs it with the Milk Powder Face Wash."],
    ],
}
build(A, json.load(open(sys.argv[1])), "guide_vilvah_milk_mud_mask_2026-12-12.jsonl")

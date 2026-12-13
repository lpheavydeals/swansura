"""Journal guide 'Vilvah Under Eye Cream and night cream: a simple evening routine' (user, 12 Dec 2026).
Why: GSC 29 Nov-5 Dec 'vilvah night cream' 56 impressions at pos 8.4 (no page answers it: Vilvah sells no product called
a night cream); Google Trends UK 'vilvah under eye cream' = Breakout; ChatGPT + Google orders since 12 Nov include the
Vilvah Under Eye Cream (x2) and the AM PM Serum Kit. Facts = stored custom.inci (Under Eye Cream 20 ml, Face Lift Kit)
and the live descriptions. No dark circle / puffiness / wrinkle / firming / repair claims; claim-named products named once.
NO PRICES. Usage: python3 tools/shopify/guide_vilvah_under_eye_night.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Vilvah Under Eye Cream and night cream: what is in them and a simple evening routine",
    "handle": "vilvah-under-eye-cream-night-cream",
    "tag": "Skin Studio",
    "summary": "What is in the Vilvah Natural Under Eye Cream, which Vilvah cream to use at night, and a three-step evening routine with the bakuchiol serum, plus the kits that bundle them.",
    "mt": "Vilvah Under Eye Cream & Night Cream: How to Use | Swansura",
    "md": "What is in Vilvah Under Eye Cream, which Vilvah cream to use at night, and a simple evening routine with the bakuchiol serum and the kits.",
    "pick": {
        "eye": "vilvah-natural-under-eye-cream-for-dark-circles-puffiness-under-eye-dark-circle-control-cream-bamboo-goji-berry-dipalmitoyl-hydroxyproline-20-ml",
        "umc": "vilvah-ultra-moisturising-cream-anti-aging-hydration-for-fine-lines-wrinkles-50ml",
        "nrk": "vilvah-night-repair-kit-better-ageing-serum-under-eye-cream-targets-fine-lines-wrinkles-dark-circles-natural-bakuchiol-peptides-bamboo-extract-goji-berry",
        "serum": "vilvah-better-ageing-serum-20ml-natural-anti-ageing-firming-wrinkle-reducing-face-serum-with-organic-botanicals",
        "bak": "vilvah-better-ageing-kit-face-serum-20-ml-ultra-moisturising-cream-50-g-natural-anti-aging-skincare-for-wrinkles-fine-lines-skin-elasticity",
        "fl": "vilvah-face-lift-kit",
        "ampm": "vilvah-am-pm-serum-kit",
        "drops": "milk-drops-brightening-serum-40-ml-rice-milk-alpha-arbutin-skin-brightening-treatment-for-dark-spots-uneven-skin-tone",
        "ffw": "vilvah-fragrance-free-cream-face-wash-100ml-gentle-hydrating-cleanser-for-sensitive-dry-skin-sulfate-free-paraben-free-silicone-free-enriched-with-banana-coconut-milk-extracts",
        "deye": "deygas-under-eye-cream-15-g-natural-organic-eye-brightening-moisturizer-for-dark-circles-puffiness",
    },
    "titles": {},
    "shop": ["eye", "nrk", "umc", "ampm", "serum", "bak", "drops", "deye"],
    "body": """<p><strong>Quick answer:</strong> Vilvah does not make a product called a night cream. The cream people use at night is the <strong>[[umc|Vilvah Ultra Moisturising Cream]]</strong>, a rich face moisturiser with olive squalane and glycerine. For the eye area there is the <strong>[[eye|Vilvah Natural Under Eye Cream]]</strong> (20 ml), made with witch hazel extract, shea butter, sunflower seed oil, bamboo and goji berry extracts. A simple evening routine is: cleanse, a few drops of serum, the eye cream, then the moisturiser.</p>

<h2>What is in the Vilvah Under Eye Cream?</h2>
<p>The full list on our Ingredients tab, in pack order, is: aqua, vegetable glycerine, witch hazel extract, sorbitan stearate and sucrose cocoate, shea butter, sunflower seed oil, bamboo rhizome extract, goji berry fruit extract, sophora flavescens root extract, pyracantha fortuneana fruit extract, dipalmitoyl hydroxyproline, xanthan gum and cardamom extract.</p>
<ul>
<li><strong>Glycerine</strong> draws in water, so the skin around the eyes feels hydrated.</li>
<li><strong>Shea butter and sunflower seed oil</strong> give the cream its soft, cushioning feel.</li>
<li><strong>Bamboo, goji berry, sophora and pyracantha</strong> are plant extracts in the moisturising base. The same group appears in the Ultra Moisturising Cream.</li>
<li><strong>Dipalmitoyl hydroxyproline</strong> is a skin-conditioning ingredient made from an amino acid.</li>
</ul>
<p>There is no added fragrance in the list. It is a cosmetic moisturiser, so we do not promise it will change how the eye area looks.</p>

<h2>How do you use an under eye cream?</h2>
<ol>
<li>Take a rice-grain amount on your ring finger: it presses most gently.</li>
<li>Dot it along the bone under the eye, not on the lid or lash line.</li>
<li>Tap it in lightly until it disappears. Do not rub or drag the skin.</li>
<li>Use it at night, and in the morning under sunscreen if you like.</li>
</ol>
<p>Patch test before first use, and keep it out of the eyes.</p>

<h2>Which Vilvah cream is best at night?</h2>
<p>The [[umc|Ultra Moisturising Cream]] (50 ml) is the richest Vilvah face cream: glycerine, caprylic/capric triglyceride and olive squalane, with bamboo, goji berry and pyracantha extracts and a touch of white lily essential oil for scent. It spreads into a soft layer that is not greasy, which is why it suits the end of an evening routine, especially for dry skin in winter.</p>

<h2>A simple Vilvah evening routine</h2>
<ol>
<li><strong>Cleanse.</strong> A mild wash such as the [[ffw|Vilvah Fragrance-Free Cream Face Wash]]. Pat dry.</li>
<li><strong>Serum.</strong> Two or three drops of the [[serum|Vilvah Better Ageing Serum]], a light serum with bakuchiol, blue pea flower extract, pomegranate seed oil, hyaluronic acid, two ceramides, niacinamide and olive squalane. Or the lighter [[drops|Milk Drops serum]] (aloe vera juice, hyaluronic acid and rice milk extract) if your skin prefers a water-based gel.</li>
<li><strong>Eye cream.</strong> A rice grain of the Under Eye Cream, tapped in.</li>
<li><strong>Moisturiser.</strong> The Ultra Moisturising Cream over face and neck.</li>
</ol>
<p>Bakuchiol is a plant ingredient from babchi seeds. Wear sunscreen the next morning.</p>

<h2>Which Vilvah kit should I buy?</h2>
<ul>
<li>[[nrk|Vilvah Night Repair Kit]]: the bakuchiol serum and the Under Eye Cream, both without added fragrance.</li>
<li>[[bak|Vilvah Better Ageing Kit]]: the bakuchiol serum and the Ultra Moisturising Cream.</li>
<li>[[ampm|Vilvah AM PM Serum Kit]]: Milk Drops for the morning and the bakuchiol serum for the evening.</li>
<li>[[fl|Vilvah Face Lift Kit]]: the Ultra Moisturising Cream with a different eye cream, the Under Eye Cream (Advanced), whose stored list includes chlorella and seaweed extracts, shea butter, niacinamide, bakuchiol, ceramides, olive squalane and hyaluronic acid.</li>
</ul>
<p>Prefer a shorter list? The [[deye|Deyga Under Eye Cream]] (15 g) is made with aloe vera, cucumber hydrosol, almond oil and vitamin E.</p>
<p>More on the subject in our <a href="/blogs/journal/under-eye-cream-guide">under eye cream guide</a>, <a href="/blogs/journal/peptide-bakuchiol-serum-guide">peptide and bakuchiol serum guide</a> and <a href="/blogs/journal/winter-skincare-dry-skin">winter skincare for dry skin</a>. See the whole range on our <a href="/collections/vilvah">Vilvah page</a> or read about the brand in <a href="/blogs/journal/vilvah-uk">Vilvah in the UK</a>.</p>

<h2>Good to know</h2>
<p>We are the official UK partner of Vilvah, and everything ships from the UK, with free UK delivery on orders over £40. If the skin around your eyes becomes swollen, sore or itchy, stop using the product and speak to a pharmacist or GP.</p>""",
    "faq": [
        ["Does Vilvah make a night cream?", "Vilvah does not sell a product called a night cream. The Ultra Moisturising Cream is its richest face moisturiser and is the one most people use at night, after a serum and the Under Eye Cream."],
        ["What is in the Vilvah Under Eye Cream?", "Glycerine, witch hazel extract, shea butter, sunflower seed oil, bamboo, goji berry, sophora and pyracantha extracts, dipalmitoyl hydroxyproline, xanthan gum and cardamom extract. The full list is on the Ingredients tab."],
        ["Will an under eye cream remove dark circles?", "No cream can promise that. Dark circles often come from genetics, thin skin or tiredness. An eye cream keeps the area moisturised. If the area darkens suddenly or swells, speak to a pharmacist or GP."],
        ["Which Vilvah kit has the Under Eye Cream?", "The Vilvah Night Repair Kit pairs the Under Eye Cream with the bakuchiol serum. The Face Lift Kit holds a different eye cream, the Under Eye Cream (Advanced), with the Ultra Moisturising Cream."],
    ],
}
build(A, json.load(open(sys.argv[1])), "guide_vilvah_under_eye_night_2026-12-12.jsonl")

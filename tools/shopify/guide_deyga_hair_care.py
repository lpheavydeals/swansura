"""Journal guide 'Deyga hair care: Rice Water Shampoo, Soy Milk Conditioner and the hair kits' (user, 12 Dec 2026).
Why: GSC 29 Nov-5 Dec 'deyga' 38 + 'deyga organics' 31 impressions, 'deyga hair growth oil' 3; Google Trends UK 'vilvah hair
serum' Breakout while the Vilvah Anti-Frizz Serum and Vilvah hair kits are sold out, so Deyga's in-stock wash-day
products answer the hair demand. Facts = live descriptions (key ingredients from stored INCI). No growth / hair-fall /
dandruff-effect claims; Hair Growth Oil and Anti Dandruff Shampoo named, never explained. NO PRICES.
Usage: python3 tools/shopify/guide_deyga_hair_care.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Deyga hair care: Rice Water Shampoo, Soy Milk Conditioner and the hair kits explained",
    "handle": "deyga-hair-care-guide",
    "tag": "Skin Studio",
    "summary": "What is in Deyga’s Rice Water Shampoo, Soy Milk Conditioner and pre-wash hair oil, how to use them on wash day, and which of the three Deyga hair kits to buy.",
    "mt": "Deyga Hair Care: Rice Water Shampoo & Hair Kits | Swansura",
    "md": "Deyga Rice Water Shampoo, Soy Milk Conditioner and the pre-wash oil: what is in them, a simple wash-day routine and which Deyga hair kit to buy.",
    "pick": {
        "rws": "deygas-rice-water-shampoo-220ml-natural-hair-care-for-smooth-nourished-hair",
        "smc": "deygas-soy-milk-conditioner-220-ml-vegan-protein-enriched-hair-conditioner-smooth-soft-frizz-free-hair",
        "oil": "deygas-hair-growth-oil-100-ml-natural-blend-of-coconut-amla-hibiscus-stronger-hair",
        "hck": "hair-care-set-deygas-rice-water-shampoo-soy-milk-conditioner-hair-growth-oil-set-for-strong-smooth-frizz-tamed-hair",
        "duk": "daily-use-healthy-hair-combo-deygas-natural-hair-care-set-with-shampoo-conditioner-nourishing-and-strengthening-routine",
        "nhk": "natural-hair-care-duo-deygas-nourishing-hair-oil-gentle-shampoo-for-smooth-strong-and-healthy-looking-hair",
        "ads": "deygas-anti-dandruff-shampoo-220-ml-scalp-soothing-flake-control-hair-cleanser",
        "comb": "vilvah-neem-wood-comb-with-handle-eco-friendly-anti-frizz-anti-static-detangling-for-healthy-hair-all-hair-types-gentle-scalp-care-set-of-2",
        "vserum": "vilvah-anti-frizz-hair-serum-30ml-silicone-free-hair-serum-with-black-seed-curry-leaf-oil-for-frizz-control-split-end-prevention-and-heat-protection",
    },
    "soldout": ["vserum"],
    "titles": {},
    "shop": ["hck", "duk", "rws", "smc", "oil", "nhk", "ads", "comb"],
    "body": """<p><strong>Quick answer:</strong> Deyga’s wash-day routine has three steps: a pre-wash <strong>hair oil</strong> (coconut, almond and castor oils with amla and hibiscus), the <strong>[[rws|Rice Water Shampoo]]</strong> and the <strong>[[smc|Soy Milk Conditioner]]</strong>. The [[hck|Deyga Hair Care Kit]] holds all three; the [[duk|Daily Use Healthy Hair Kit]] holds just the shampoo and conditioner. Everything below comes from the ingredient lists on our product pages.</p>

<h2>Deyga Rice Water Shampoo: what is in it?</h2>
<p>Rice water is the first ingredient. The lather comes from mild cleansers made from coconut and sugar beet: cocamidopropyl betaine, decyl glucoside and coco-glucoside, with glyceryl oleate so hair feels conditioned rather than stripped. It is light enough for daily washing and comes in 220 ml and 50 ml bottles.</p>

<h2>Deyga Soy Milk Conditioner</h2>
<p>A light conditioner with soybean extract, argan oil, panthenol (provitamin B5) and vitamin E. It gives slip for detangling without weighing hair down. Smooth it through the mid-lengths and ends, leave it for two to three minutes and rinse. Also in 220 ml and 50 ml, and free from sulphates and parabens.</p>

<h2>The pre-wash hair oil</h2>
<p>[[oil|Deyga’s Hair Growth Oil]] (100 ml) is a pre-wash oil of virgin coconut, almond, castor and sunflower oils, infused with amla, hibiscus, fenugreek, curry leaf and bhringraj, with rosemary essential oil for scent. It has an applicator tip, so you can put it straight onto the partings. Oils like this condition the scalp and lengths before washing; for hair loss or thinning, a GP or pharmacist is the right first stop.</p>

<h2>A simple Deyga wash-day routine</h2>
<ol>
<li><strong>Oil.</strong> Part dry hair, apply a little oil along the partings, massage the scalp and smooth the rest through the lengths. Leave for at least an hour, or overnight.</li>
<li><strong>Shampoo.</strong> Lather the Rice Water Shampoo at the roots and let it run through the lengths. Shampoo twice if needed to lift all the oil.</li>
<li><strong>Condition.</strong> Soy Milk Conditioner on the mid-lengths and ends for two to three minutes, then rinse.</li>
<li><strong>Detangle.</strong> Comb through gently with a wide-tooth comb, such as the [[comb|Vilvah Neem Wood Comb with Handle]].</li>
</ol>
<p>Oil once or twice a week; shampoo and condition as often as you wash. Patch test the oil first, as it contains essential oil.</p>

<h2>Which Deyga hair kit should I buy?</h2>
<ul>
<li>[[hck|Deyga Hair Care Kit]]: Rice Water Shampoo, Soy Milk Conditioner and the hair oil. The full three-step routine.</li>
<li>[[duk|Deyga Daily Use Healthy Hair Kit]]: Rice Water Shampoo and Soy Milk Conditioner, in a 50 ml set or a 220 ml set. The 50 ml set is a good way to try both.</li>
<li>[[nhk|Deyga Natural Hair Care Kit]]: a hair oil and a mild shampoo, for an oil-then-wash routine. Add the Soy Milk Conditioner if your ends feel dry.</li>
</ul>
<p>Deyga also makes [[ads|Deyga’s Anti Dandruff Shampoo]], built on rosemary leaf hydrosol with ginger extract, yeast ferment extract and coconut-derived cleansers. If flakes do not settle, speak to a pharmacist.</p>

<h2>Looking for the Vilvah hair serum?</h2>
<p>The [[vserum|Vilvah Anti-Frizz Hair Serum]] is sold out at the moment; use <em>Notify me when back</em> on its page. Until it returns, the Deyga conditioner and a little of the oil on dry ends are the closest steps we have in stock. Our <a href="/blogs/journal/frizzy-hair-serum-oil-mask">frizzy hair guide</a> explains serum, oil and mask.</p>
<p>More reading: <a href="/blogs/journal/hair-oil-guide">hair oils explained</a>, <a href="/blogs/journal/natural-shampoo-guide">natural shampoo guide</a> and <a href="/blogs/journal/deyga-organics-uk">Deyga Organics in the UK</a>. Shop the whole range on our <a href="/collections/deyga">Deyga page</a> or all <a href="/collections/haircare">haircare</a>.</p>

<h2>Good to know</h2>
<p>We are the official UK partner of Deyga, and everything ships from the UK, with free UK delivery on orders over £40. Some Deyga items are in short supply, so the kits may sell out before Christmas.</p>""",
    "faq": [
        ["What is in Deyga Rice Water Shampoo?", "Rice water, with mild coconut and sugar beet derived cleansers (cocamidopropyl betaine, decyl glucoside, coco-glucoside) and glyceryl oleate. The full list is on the Ingredients tab."],
        ["Is Deyga Soy Milk Conditioner free from sulphates?", "Yes. It is made with soybean extract, argan oil, panthenol and vitamin E, and is free from sulphates and parabens."],
        ["What is in the Deyga Hair Care Kit?", "Rice Water Shampoo, Soy Milk Conditioner and Deyga’s pre-wash hair oil with coconut, almond and castor oils, amla and hibiscus."],
        ["How often should I oil my hair with Deyga oil?", "Once or twice a week, for at least an hour or overnight before washing. Patch test first, as it contains rosemary essential oil."],
    ],
}
build(A, json.load(open(sys.argv[1])), "guide_deyga_hair_care_2026-12-12.jsonl")

"""Journal guide 'Natural deodorant: what aluminium-free means and how to switch' (user, 16 Dec 2026).
Why: Semrush UK natural deodorant 6,600 (KD 26), aluminium free deodorant 2,900 (KD 20), natural deodorant for women
1,000. Products: Vilvah Deo Shots (stored custom.inci: no aluminium listed; Rose & Vanilla 'No preservatives, No
aluminium, No synthetic fragrance, No alcohol'). No odour / sweat / protection / detox / skin-effect claims; deodorant vs
antiperspirant explained in general terms. NO PRICES. Usage: python3 tools/shopify/guide_natural_deodorant.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Natural deodorant: what aluminium-free means, and how to switch",
    "handle": "natural-deodorant-guide",
    "tag": "Skin Studio",
    "summary": "What a natural, aluminium-free deodorant is, how it differs from an antiperspirant, what is inside the Vilvah Deo Shots, and simple tips for switching.",
    "mt": "Natural Deodorant UK: Aluminium-Free Balms | Swansura",
    "md": "Natural deodorant explained: what aluminium-free means, deodorant vs antiperspirant, what is inside the Vilvah Deo Shots and how to switch.",
    "pick": {
        "kit": "vilvah-deo-shot-kit-pocket-size-solid-deodorant-bundle-rose-vanilla-lavender-sage-natural-butters-essential-oils-for-day-to-night-freshness",
        "lavender": "vilvah-lavender-sage-deo-shot-20g-natural-deodorant-for-men-women-chemical-free-long-lasting-odour-protection",
        "rose": "vilvah-deo-shot-rose-vanilla-20g-natural-deodorant-cream-for-women-men-24-hour-odour-protection-skin-soothing-paraben-sulphate-free",
        "goatwash": "vilvah-goat-milk-body-wash-200ml-moisturizing-body-wash-with-vanilla-extract-virgin-coconut-oil-acai-oil-gentle-cleanser-for-dry-sensitive-skin-ph-5-5",
        "wildberry": "deyga-wild-berry-body-wash-220ml",
        "charcoal": "deyga-activated-charcoal-body-wash-220ml",
        "soap": "classic-goatmilk-soap-bar-115g",
        "shea": "deyga-shea-saffron-bath-bar-100g",
        "lotion": "vilvah-milk-body-lotion-250ml-vegan-paraben-free-with-oat-milk-ceramides-olive-squalane-deep-moisturizing-for-dry-sensitive-skin-non-greasy-fast-absorbing-formula",
    },
    "titles": {},
    "shop": ["kit", "lavender", "rose", "goatwash", "wildberry", "soap", "shea", "lotion"],
    "body": """<p><strong>Quick answer:</strong> a <strong>natural deodorant</strong> is usually a balm, cream or stick made from plant butters, oils and powders, without the aluminium salts found in antiperspirants. It does not stop you sweating; it gives the underarm a fresh scent. The <strong>Vilvah Deo Shots</strong> are solid balms in pocket-size tins, made with shea butter, coconut, jojoba and cocoa butter, arrowroot powder and kaolin clay, scented with essential oils. Their ingredient lists show no aluminium.</p>

<h2>Deodorant or antiperspirant: what is the difference?</h2>
<p>The two are often sold side by side, but they are different products:</p>
<ul>
<li><strong>Antiperspirants</strong> are made to reduce sweating. Most use aluminium salts, which is why the label says <em>antiperspirant</em>.</li>
<li><strong>Deodorants</strong> do not reduce sweating. They give the underarm a scent and a fresh feel.</li>
</ul>
<p>An <strong>aluminium-free deodorant</strong> is simply a deodorant without those aluminium salts. Some people prefer one because they like a short, plant-based ingredient list or a balm texture; others simply prefer a softer scent. If you have questions about sweating or a skin condition, ask a pharmacist or your GP.</p>

<h2>What is inside the Vilvah Deo Shots?</h2>
<p>Both Deo Shots are 20g solid balms. They soften with the warmth of a fingertip, so there is no spray and no mess. From their ingredient lists:</p>
<ul>
<li><strong>[[rose|Vilvah Deo Shot Rose &amp; Vanilla]]</strong>: shea butter, virgin coconut oil, jojoba oil, cocoa butter, arrowroot powder, rose and vanilla essential oils, vitamin E, kaolin clay and beeswax. Vilvah lists it as free from preservatives, aluminium, synthetic fragrance and alcohol. A soft floral scent.</li>
<li><strong>[[lavender|Vilvah Lavender &amp; Sage Deo Shot]]</strong>: virgin coconut oil, jojoba oil, shea butter, cocoa butter, beeswax, arrowroot powder, kaolin clay, vitamin E, and lavender and sage essential oils. A calm, herbal scent.</li>
<li><strong>[[kit|Vilvah Deo Shot Kit]]</strong>: one of each, a good way to try both scents.</li>
</ul>
<p>Both contain beeswax, so they are not vegan, and both are scented with essential oils.</p>

<h2>How to use a balm deodorant</h2>
<ol>
<li><strong>Start with clean, dry skin.</strong> After a shower is ideal.</li>
<li><strong>Take a pea-sized amount</strong> on a fingertip and let it soften for a second.</li>
<li><strong>Smooth it on</strong> in a thin layer and let it settle before you dress.</li>
<li><strong>Carry the tin.</strong> Some people like to top up during the day, and the pocket-size tin makes that easy.</li>
</ol>

<h2>Tips for switching</h2>
<ul>
<li><strong>Give it a few weeks.</strong> A balm feels different from a spray or roll-on, and it can take a little while to find how much suits you.</li>
<li><strong>Patch test first.</strong> Essential oils can irritate some skin. Try a little on your inner arm first, and stop if you notice redness or itching.</li>
<li><strong>Not straight after shaving.</strong> Wait until the skin has settled.</li>
<li><strong>Wash with something mild.</strong> A gentle body wash or bar is a good partner: see our <a href="/blogs/journal/natural-body-wash-guide">body wash or bath bar guide</a>.</li>
</ul>

<h2>A simple natural body routine</h2>
<ul>
<li><strong>Wash:</strong> [[goatwash|Vilvah Goat Milk Body Wash]], [[wildberry|Deyga Wild Berry Body Wash]] or [[charcoal|Deyga Activated Charcoal Body Wash]]. Prefer a bar? [[soap|Vilvah Classic Goatmilk Soap]] or [[shea|Deyga Shea Saffron Bath Bar]]; our <a href="/blogs/journal/goat-milk-soap-guide">goat milk soap guide</a> explains the bars.</li>
<li><strong>Moisturise:</strong> [[lotion|Vilvah Milk Body Lotion]], made with oat milk, ceramide and olive squalane.</li>
<li><strong>Deodorant:</strong> a Deo Shot, once the skin is dry.</li>
</ul>

<h2>Good to know</h2>
<ul>
<li>Swansura is an official UK partner of Vilvah, so every Deo Shot is genuine and ships from UK stock, with free UK delivery over £40.</li>
<li>The full ingredient list is on each product page.</li>
<li>New to the brand? Read <a href="/blogs/journal/vilvah-uk">Vilvah in the UK</a>.</li>
</ul>
<p>Browse <a href="/collections/vilvah">Vilvah</a> and the full <a href="/collections/bodycare">body care</a> range.</p>""",
    "faq": [
        ["What is a natural deodorant?", "Usually a balm, cream or stick made from plant butters, oils and powders, without the aluminium salts used in antiperspirants. The Vilvah Deo Shots are balms of shea, coconut, jojoba and cocoa butter with arrowroot and kaolin clay."],
        ["Is an aluminium-free deodorant the same as an antiperspirant?", "No. Antiperspirants are made to reduce sweating and usually contain aluminium salts. A deodorant does not reduce sweating; it gives the underarm a fresh scent."],
        ["Are the Vilvah Deo Shots vegan?", "No. Both Deo Shots contain beeswax. They are scented with essential oils: rose and vanilla, or lavender and sage."],
        ["How do I use a balm deodorant?", "Warm a pea-sized amount on a fingertip and smooth a thin layer onto clean, dry skin. Patch test first, and wait after shaving before applying."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_natural_deodorant_2026-12-16.jsonl")

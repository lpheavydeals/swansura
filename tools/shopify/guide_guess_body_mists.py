"""Journal guide 'Guess body mists compared' (user, 4 Dec 2026: 'Write and Publish All').
Why: ~15 Google landings on Guess body mists in 14 days (Seductive Red 5, Sexy Skin, Love, Bella Vita, 1981 ...),
30 mists in stock. Facts = 'Fragrance notes' in each live description. No longevity wording. NO PRICES.
Usage: python3 tools/shopify/guide_guess_body_mists.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
G = "guess-"
A = {
    "title": "Guess body mists compared: Seductive, Sexy Skin, Love, Bella Vita and 1981",
    "handle": "guess-body-mist-guide",
    "tag": "Scent Studio",
    "summary": "The Guess body mists we stock, grouped by family: Seductive, Sexy Skin, Love, Bella Vita, Girl and 1981, with the notes of each and the eau de toilette that matches.",
    "mt": "Guess Body Mists Compared: Scents & Notes | Swansura",
    "md": "Guess body mists compared: Seductive, Sexy Skin, Love, Bella Vita, Girl and 1981, grouped by mood, with the notes of each.",
    "pick": {
        "sred": G + "seductive-red-body-mist",
        "snoir": G + "seductive-noir-body-mist-250ml",
        "sblue": G + "seductive-blue-fragrance-mist",
        "sed": G + "seductive-body-mist",
        "sugar": G + "sexy-skin-sweet-sugar-body-mist-250ml",
        "solar": G + "sexy-skin-solar-warmth-body-mist-250ml",
        "champ": G + "sexy-skin-metallique-champagne-body-mist-250ml",
        "mojito": G + "sexy-skin-metallique-mojito-body-mist-250ml",
        "wild": G + "sexy-skin-wild-flower-body-mist-250ml",
        "tropical": G + "sexy-skin-tropical-breeze-body-mist-250ml",
        "blush": G + "love-romantic-blush-body-mist-250ml",
        "sheer": G + "love-sheer-attraction-body-mist-250ml",
        "kiss": G + "love-passion-kiss-body-mist-250ml",
        "bella": G + "bella-vita-body-mist-250ml",
        "rosa": G + "bella-vita-rosa-body-mist-250ml",
        "mykonos": G + "mykonos-breeze-shimmer-body-mist-250ml",
        "miami": G + "miami-vibes-shimmer-body-mist-250ml",
        "ibiza": G + "ibiza-radiant-shimmer-body-mist-250ml",
        "girlbelle": G + "girl-belle-body-mist-250ml",
        "pink": G + "pink-body-mist",
        "y1981": G + "1981-body-mist-250ml",
        "indigo": G + "1981-indigo-body-mist-250ml",
        "la": G + "1981-los-angeles-body-mist-250ml",
        "sredt": G + "seductive-red-eau-de-toilette-75ml",
        "set": G + "seductive-eau-de-toilette-gift-set-seductive-noir-red-blue-4-x-15ml",
    },
    "titles": {},
    "shop": ["sred", "sugar", "solar", "blush", "bella", "mykonos", "y1981", "set"],
    "body": """<p><strong>Guess body mists</strong> are lighter, all-over sprays of the brand's scents. We stock around thirty of them in 250ml bottles, in six families: Seductive, Sexy Skin, Love, Bella Vita, Girl and 1981, plus the Shimmer mists with a light sparkle. Here is what each family smells like and which mist to pick.</p>
<h2>What is a body mist?</h2>
<p>A body mist holds less fragrance than an eau de toilette, so it feels lighter on the skin. People use it after a shower, on clothes and hair, or alongside the matching perfume. If you want the stronger version of a scent, choose the eau de toilette.</p>
<h2>Seductive</h2>
<ul>
<li>[[sred|Seductive Red Body Mist]]: cherry, almond and pink pepper, then cherry blossom, violet and magnolia, over vanilla, tonka bean and sandalwood. Sweet and warm. It matches the [[sredt|Seductive Red Eau de Toilette]].</li>
<li>[[sed|Seductive Body Mist]]: bergamot, blackcurrant and pear, then jasmine, orange flower and orris, over vanilla, cashmere wood and olibanum.</li>
<li>[[snoir|Seductive Noir Body Mist]]: bergamot, sage and peony, then iris, jasmine and lily of the valley, over vanilla, vetiver and white suede.</li>
<li>[[sblue|Seductive Blue Fragrance Mist]]: pear and bergamot, then peony, rosewater, freesia and cyclamen, over plum, musk, amber and patchouli.</li>
</ul>
<h2>Sexy Skin</h2>
<ul>
<li>[[sugar|Sweet Sugar]]: orange blossom and pink berries, then crystal sugar, almond and jasmine, over vanilla and sandalwood. The sweetest of the range.</li>
<li>[[solar|Solar Warmth]]: orange and coconut, then peach blossom and hibiscus, over sandalwood and vanilla orchid. A beachy scent.</li>
<li>[[champ|Metallique Champagne]]: blood orange, bergamot, cardamom and blackcurrant, then peony and almond cream, over benzoin, tonka, vanilla and milk.</li>
<li>[[mojito|Metallique Mojito]]: pear, mandarin and calone, then jasmine, waterlily and mint tea, over ambrette and woods. The freshest Sexy Skin.</li>
<li>[[wild|Wild Flower]] and [[tropical|Tropical Breeze]] are fruity florals: grapefruit, berries and tuberose over caramel and rum; or pineapple and cassis with violet and lily over amber and peach.</li>
</ul>
<h2>Love</h2>
<ul>
<li>[[blush|Romantic Blush]]: sea salt, apple blossom and quince, then wild berry, peony and freesia, over hibiscus, tonka and musk.</li>
<li>[[sheer|Sheer Attraction]]: mango and pear, then peach blossom, tiare and frangipani, over amber and vanilla.</li>
<li>[[kiss|Passion Kiss]]: raspberry, orange and grapefruit, then jasmine, plumeria and nectarine, over musk, violet and vanilla.</li>
</ul>
<h2>Bella Vita and the Shimmer mists</h2>
<p>[[bella|Bella Vita]] has black cherry, lemon and cassis, then jasmine, tuberose and vanilla orchid, over tonka, amberwood and praline. [[rosa|Bella Vita Rosa]] is greener: lemon, blackcurrant and quince with magnolia and plum skin over orris, moss and vetiver. Both come as Shimmer versions too. Of the holiday Shimmers, [[mykonos|Mykonos Breeze]] is salty and watery (pear, watermelon, aquatic notes, praline), [[miami|Miami Vibes]] fruity and floral (red currant, raspberry, hibiscus, rose), and [[ibiza|Ibiza Radiant]] white-floral (cherry, jasmine, honeysuckle, vanilla).</p>
<h2>Girl, Pink and 1981</h2>
<p>[[girlbelle|Girl Belle]] mixes wild berries and champagne with peony and jasmine over musk and vanilla. [[pink|Guess Pink]] is a bright fruity floral with strawberry, green apple and peach. The [[y1981|1981]] mist is soft and musky: violet and ambrette, then pear and sandalwood, over musk, cedar and amber. [[indigo|1981 Indigo]] is cooler, with fig, sea notes and iris over red wine, cedar and vetiver, and [[la|1981 Los Angeles]] is sweet, with peony and orange blossom over praline.</p>
<h2>Which Guess body mist should you choose?</h2>
<ul>
<li><strong>Sweet and gourmand:</strong> Sexy Skin Sweet Sugar, Seductive Red, Bella Vita.</li>
<li><strong>Fresh and watery:</strong> Metallique Mojito, Mykonos Breeze, 1981 Indigo.</li>
<li><strong>Sunny and tropical:</strong> Solar Warmth, Sheer Attraction, Tropical Breeze.</li>
<li><strong>Soft and musky:</strong> 1981, Seductive Noir.</li>
</ul>
<h2>Good to know</h2>
<ul>
<li><strong>Want the perfume too?</strong> The [[set|Guess Seductive Eau de Toilette Gift Set]] holds four 15ml sprays: Seductive, Noir, Red and Blue.</li>
<li><strong>Gifting?</strong> Body mists make easy stocking fillers: see our <a href="/blogs/journal/stocking-fillers-for-her-under-25">stocking fillers for her</a> guide.</li>
<li><strong>Every bottle is 100% authentic</strong> and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop every <a href="/collections/guess">Guess</a> fragrance, or browse <a href="/collections/perfume-for-women">perfume for women</a>.</p>""",
    "faq": [
        ["What is the difference between a Guess body mist and the eau de toilette?",
         "A body mist holds less fragrance than an eau de toilette, so it feels lighter. It is made to spray all over after a shower or on clothes; the eau de toilette is the stronger version of the scent."],
        ["Which Guess body mist is the sweetest?",
         "Sexy Skin Sweet Sugar, with crystal sugar, almond, vanilla and sandalwood. Seductive Red and Bella Vita are also sweet, with cherry, vanilla and tonka."],
        ["What does Guess Seductive Red body mist smell like?",
         "Cherry, almond and pink pepper, then cherry blossom, violet and magnolia, over vanilla, tonka bean and sandalwood."],
        ["What are the Guess Shimmer body mists?",
         "Shimmer versions of Guess mists with a light sparkle. We stock Bella Vita Shimmer, Bella Vita Rosa Shimmer, Mykonos Breeze, Miami Vibes and Ibiza Radiant."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_guess_body_mists_2026-12-04.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_guess_body_mists_2026-12-04.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

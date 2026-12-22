"""Claim-free rewrites of the seven descriptions left under the wave-9 quick answers
(user, 22 Dec 2026: 'Yes, rewrite those seven descriptions without the claims'):
Deyga Rose & Geranium Body Butter, Deyga Mint Lip Scrub, Hugo Boss Bottled EDP 200ml,
Vilvah Face Lift Kit, Vilvah Pore Minimising Kit, Vilvah Natural Under Eye Cream, Vilvah Tinted Lip Balm Kit.
Quick answer kept; body, custom.sw answers (+ Hugo Boss notes without stray bullets) and custom.pdp
ben/chips/how rewritten from each product's stored INCI / notes only. SEO title + description unchanged.

Usage: python3 tools/shopify/claim_rewrites_wave9_2026-12-22.py <mf.json> <live.json> <out json>
  mf.json   = Admin read of id, handle, seo, sw, pdp (objects)
  live.json = {handle: live storefront description} read just before writing
"""
import json, re, sys

BAN = re.compile(r"long[- ]lasting|lasting|iconic|timeless|powerful|luxur|sensual|linger|stretch mark|uneven|"
                 r"even[- ]?(skin )?tone|all skin|chemical|repair|prevent|heal|soothe|calm|dark circle|melanin|"
                 r"puffi|wrinkle|fine line|firm|elastic|radian|glow|bright|pore|oil control|excess oil|"
                 r"clearer|dull|4 weeks|results|anti-", re.I)
NAMES = re.compile(r"Face Lift Kit|Pore Minimising Kit|Under Eye Cream \(Advanced\)|Milk Drops Brightening", re.I)

UEC = "/products/vilvah-natural-under-eye-cream-for-dark-circles-puffiness-under-eye-dark-circle-control-cream-bamboo-goji-berry-dipalmitoyl-hydroxyproline-20-ml"
UMC = "/products/vilvah-ultra-moisturising-cream-anti-aging-hydration-for-fine-lines-wrinkles-50ml"

BODY = {
"deyga-rose-geranium-body-butter-40g": """<p>Deyga Rose &amp; Geranium Body Butter is a 40g body butter with a six-ingredient list: shea butter, almond oil and jojoba oil with vitamin E, scented with rose and geranium essential oils. It is a rich, solid butter that softens as you warm it in your hands.</p>
<h3>Key ingredients</h3><ul>
<li>Shea butter: a rich plant butter that leaves dry skin feeling soft and cushioned</li>
<li>Almond oil and jojoba oil: light plant oils that help the butter spread</li>
<li>Rose and geranium essential oils: give the butter its floral scent</li>
<li>Vitamin E (tocopherol): part of the oil blend</li></ul>
<h3>How to use</h3>
<p>Warm a small amount between your palms and massage into slightly damp skin after a bath or shower, paying attention to elbows, knees and other dry areas. Use daily. Patch test before first use, as it contains essential oils, and do not use on broken skin.</p>
<h3>Good to know</h3><ul>
<li>Size: 40g</li>
<li>Contains almond oil (a nut oil) and essential oils</li>
<li>Official UK partner of Deyga, shipped from the UK</li>
<li>Full ingredient list on the Ingredients tab</li>
<li>Pairs well with: <a href="/products/deyga-chocolate-body-butter-100g">Deyga Chocolate Body Butter</a> for a larger, cocoa-scented jar</li></ul>
<p>More in our guide: <a href="/blogs/journal/how-to-use-body-butter">how to choose and use a body butter</a>.</p>""",
"deyga-mint-lip-scrub-16g": """<p>Deyga Mint Lip Scrub is a 16g sugar scrub for dry, flaky lips. Granulated sugar sits in a base of avocado oil, almond oil, shea butter and beeswax, with mint essential oil for a fresh, cool feel.</p>
<h3>Key ingredients</h3><ul>
<li>Granulated sugar: fine grains that buff away dry flakes</li>
<li>Avocado oil, almond oil and shea butter: leave lips feeling soft after scrubbing</li>
<li>Beeswax: holds the scrub together</li>
<li>Mint essential oil: gives the fresh scent and cool feel</li></ul>
<h3>How to use</h3>
<p>Massage a small amount over dry lips in small circles for 20 to 30 seconds, then wipe or rinse off. Follow with a lip balm. Use once or twice a week, gently, and not on cracked, broken or irritated lips. Patch test before first use, as it contains mint essential oil.</p>
<h3>Good to know</h3><ul>
<li>Size: 16g</li>
<li>Contains beeswax, so it is not vegan, and almond oil (a nut oil)</li>
<li>Official UK partner of Deyga, shipped from the UK</li>
<li>Full ingredient list on the Ingredients tab</li>
<li>Pairs well with: <a href="/products/deyga-natural-vanilla-lip-balm-8g">Deyga Natural Lip Balm</a> or, for a fruity scent, <a href="/products/strawberry-lip-scrub-16g-deygas-natural-exfoliating-lip-care-avocado-almond-oils-shea-butter-and-vitamin-e-hydrates-softens-smooths-lips">Deyga Strawberry Lip Scrub</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/how-to-use-lip-scrub">how to use a lip scrub and the balm to follow it</a>.</p>""",
"hugo-boss-bottled-eau-de-parfum-200ml-for-men": """<p>Hugo Boss Bottled Eau de Parfum is the eau de parfum version of Boss Bottled, a men's fragrance with fruit at the top, spice in the heart and woods underneath. This is the large 200ml bottle.</p>
<h3>Fragrance notes</h3><ul>
<li>Top notes: Apple, citrus accords</li>
<li>Heart notes: Warm spices</li>
<li>Base notes: Woody notes, earthy accords</li></ul>
<h3>How it wears</h3>
<p>Crisp apple and citrus make a fresh start, warm spices take over in the middle, and the woody, earthy base gives it a smooth finish. It is an easy everyday scent that moves from work to an evening out, and the spice in the heart makes it feel at home in autumn and winter. As an eau de parfum it is richer than the eau de toilette style.</p>
<h3>Good to know</h3><ul>
<li>Size: 200ml spray</li>
<li>Eau de parfum</li>
<li>Made for men</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/davidoff-champion-eau-de-toilette-90ml-men-s-fresh-woody-aromatic-fragrance">Davidoff Champion</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/hugo-boss-perfume-guide">Hugo Boss perfume: Bottled, HUGO Man, The Scent and Alive compared</a>.</p>""",
"vilvah-face-lift-kit": """<p>The Vilvah Face Lift Kit is a pair of creams: the Ultra Moisturising Cream for the face and the Under Eye Cream (Advanced) for the eye area. Use them together after cleansing, morning and evening.</p>
<h3>What's in the kit</h3><ul>
<li>Ultra Moisturising Cream: a water-based cream with glycerine, olive squalane, bamboo and goji berry extracts, dipalmitoyl hydroxyproline and white lily essential oil</li>
<li>Under Eye Cream (Advanced): an eye cream with shea butter, sunflower oil, niacinamide, bakuchiol, ceramides, olive squalane, hyaluronic acid and rice milk extract</li></ul>
<h3>How to use</h3><ul>
<li>After cleansing, pat a small amount of eye cream around the eye area with your ring finger, keeping clear of the lash line.</li>
<li>Smooth the moisturising cream over the face and neck.</li>
<li>Use morning and evening, with sunscreen in the day.</li>
<li>Patch test both before first use.</li></ul>
<h3>Good to know</h3><ul>
<li>Two products: face cream and eye cream</li>
<li>The face cream contains white lily essential oil</li>
<li>Official UK partner of Vilvah, shipped from the UK</li>
<li>Full ingredient list on the Ingredients tab</li>
<li>Pairs well with: <a href="/products/milk-drops-brightening-serum-40-ml-rice-milk-alpha-arbutin-skin-brightening-treatment-for-dark-spots-uneven-skin-tone">Vilvah Milk Drops Serum</a> before the cream</li></ul>
<p>More in our guide: <a href="/blogs/journal/under-eye-cream-guide">how to choose and apply an eye cream</a>.</p>""",
"vilvah-pore-minimising-kit": """<p>The Vilvah Pore Minimising Kit is a two-step set: the Milk Powder Face Wash and the Milk Face Toner. It suits oily and combination skin that likes a light routine.</p>
<h3>What's in the kit</h3><ul>
<li>Milk Powder Face Wash: a powder that foams with water, made with corn starch, mild cleansers (sodium cocoyl isethionate, sodium lauryl sarcosinate), rice powder, rice milk extract, oat flour, papain (a papaya enzyme) and saffron extract</li>
<li>Milk Face Toner: a watery toner with earth marine water, glycerin, rice milk extract and a little glycolic acid</li></ul>
<h3>How to use</h3><ul>
<li>Tip a little face wash powder into wet palms, work it into a lather and massage over damp skin, then rinse.</li>
<li>Sweep the toner over the face with a cotton pad, avoiding the eyes, then follow with moisturiser.</li>
<li>The toner contains glycolic acid: start with a few evenings a week and wear sunscreen in the day.</li>
<li>Patch test before first use.</li></ul>
<h3>Good to know</h3><ul>
<li>Two products: powder face wash and toner</li>
<li>Suits oily and combination skin</li>
<li>Official UK partner of Vilvah, shipped from the UK</li>
<li>Full ingredient list on the Ingredients tab</li>
<li>Pairs well with: <a href="/products/vilvah-skin-finish-sunscreen-spf-50-pa">Vilvah Skin Finish Sunscreen SPF 50 PA+++</a> for the daytime</li></ul>
<p>More in our guides: <a href="/blogs/journal/face-wash-for-your-skin-type">face wash for your skin type</a> and <a href="/blogs/journal/toner-for-dry-skin">how to choose a toner</a>.</p>""",
"vilvah-natural-under-eye-cream-for-dark-circles-puffiness-under-eye-dark-circle-control-cream-bamboo-goji-berry-dipalmitoyl-hydroxyproline-20-ml": """<p>Vilvah Natural Under Eye Cream is a 20ml eye cream with a short ingredient list: witch hazel extract, shea butter and sunflower oil, with bamboo, goji berry and other plant extracts, dipalmitoyl hydroxyproline and cardamom extract.</p>
<h3>Key ingredients</h3><ul>
<li>Witch hazel extract: a plant extract long used in skincare</li>
<li>Shea butter and sunflower seed oil: give the cream its soft, cushioning feel</li>
<li>Bamboo and goji berry extracts: part of the plant extract blend</li>
<li>Dipalmitoyl hydroxyproline: a skin-conditioning ingredient</li></ul>
<h3>How to use</h3>
<p>After cleansing, take a small amount on your ring finger and pat it gently around the eye area, keeping clear of the lash line and the eye itself. Use morning and night, with sunscreen in the day. Patch test before first use. If the skin around your eyes changes colour or swells, speak to a pharmacist or GP.</p>
<h3>Good to know</h3><ul>
<li>Size: 20ml</li>
<li>Suits sensitive skin</li>
<li>Official UK partner of Vilvah, shipped from the UK</li>
<li>Full ingredient list on the Ingredients tab</li>
<li>Pairs well with: <a href="/products/vilvah-ultra-moisturising-cream-anti-aging-hydration-for-fine-lines-wrinkles-50ml">Vilvah Ultra Moisturising Cream</a> for the rest of the face</li></ul>
<p>More in our guide: <a href="/blogs/journal/under-eye-cream-guide">how to choose and apply an eye cream</a>.</p>""",
"vilvah-tinted-lip-balm-kit": """<p>The Vilvah Tinted Lip Balm Kit holds two tinted lip balms: Cream Bun and Mango Milkshake. Both are made with sunflower oil, shea butter, castor oil, almond oil, coconut milk extract and beeswax, and each gives a sheer tint.</p>
<h3>What's in the kit</h3><ul>
<li>Cream Bun Lip Balm: with avocado and mowrah butters, vanilla oil and maple syrup extract</li>
<li>Mango Milkshake Lip Balm: with mango seed butter and Alphonso mango pulp extract</li></ul>
<h3>How to use</h3>
<p>Smooth over lips whenever they feel dry, and add a second layer for a little more colour. Use after a lip scrub on dry, flaky days. Patch test before first use.</p>
<h3>Good to know</h3><ul>
<li>Two tinted lip balms</li>
<li>Contains beeswax, so it is not vegan, and almond oil (a nut oil)</li>
<li>Official UK partner of Vilvah, shipped from the UK</li>
<li>Full ingredient list on the Ingredients tab</li>
<li>Pairs well with: <a href="/products/vilvah-natural-lip-scrub-10-g-lemon-shea-butter-exfoliator-for-pigmented-dry-chapped-lips-gentle-sugar-polish-for-soft-even-lips">Vilvah Lip Scrub</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/lip-balm-guide">SPF, tinted or natural lip balm: how to choose</a>.</p>""",
}

SW_A = {
"deyga-rose-geranium-body-butter-40g": ["A 40g body butter of shea butter, almond oil and jojoba oil with vitamin E, scented with rose and geranium essential oils.",
    "Shea butter: a rich plant butter. Rose and geranium essential oils give the scent. The full ingredient list is printed on the pack.",
    "Warm a little between your palms and massage into slightly damp skin after bathing. Patch test before first use.",
    "It is a rich butter, good for dry skin. It contains essential oils and almond oil, so patch test before first use."],
"deyga-mint-lip-scrub-16g": ["A 16g sugar lip scrub with avocado oil, almond oil, shea butter, beeswax and mint essential oil.",
    "Sugar: fine grains that buff away dry flakes. Shea butter, avocado and almond oils: leave lips feeling soft. The full ingredient list is printed on the pack.",
    "Massage gently over dry lips for 20 to 30 seconds, wipe off and follow with a lip balm. Use once or twice a week.",
    "Keep it gentle and skip it on cracked or irritated lips. It contains mint essential oil, so patch test before first use."],
"hugo-boss-bottled-eau-de-parfum-200ml-for-men": ["It opens with apple and citrus, settles into warm spices, and dries down to woody, earthy notes."],
"vilvah-face-lift-kit": ["Ultra Moisturising Cream and Under Eye Cream (Advanced), two Vilvah creams for face and eyes.",
    "Face cream: glycerine, olive squalane, bamboo and goji extracts. Eye cream: shea butter, niacinamide, bakuchiol, ceramides, hyaluronic acid. The full ingredient list is printed on the pack.",
    "After cleansing, pat on the eye cream, then smooth the face cream over face and neck, morning and evening. Patch test 24 hours before first use.",
    "If your skin is sensitive, patch test 24 hours before first use; the face cream contains white lily essential oil."],
"vilvah-pore-minimising-kit": ["Milk Powder Face Wash and Milk Face Toner, a two-step cleanse-and-tone set.",
    "Face wash: rice powder, oat flour, papain and mild cleansers. Toner: earth marine water, rice milk extract and glycolic acid. The full ingredient list is printed on the pack.",
    "Lather the powder with water and rinse, then sweep on the toner. Start the toner a few evenings a week and wear sunscreen by day. Patch test 24 hours before first use.",
    "It suits oily and combination skin. If your skin is sensitive, patch test before first use; the toner contains glycolic acid."],
"vilvah-natural-under-eye-cream-for-dark-circles-puffiness-under-eye-dark-circle-control-cream-bamboo-goji-berry-dipalmitoyl-hydroxyproline-20-ml": ["A 20ml eye cream with witch hazel extract, shea butter, sunflower oil and bamboo and goji berry extracts.",
    "Shea butter: rich and cushioning. Witch hazel: a plant extract long used in skincare. The full ingredient list is printed on the pack.",
    "Pat a small amount around the eye area with your ring finger, morning and night, keeping clear of the lash line. Patch test before first use.",
    "It suits sensitive skin. Patch test before first use, and see a pharmacist or GP if the eye area changes colour or swells."],
"vilvah-tinted-lip-balm-kit": ["Two Vilvah tinted lip balms, Cream Bun and Mango Milkshake, each with a sheer tint.",
    "Shea butter, sunflower, castor and almond oils, coconut milk extract and beeswax in both balms. The full ingredient list is printed on the pack.",
    "Smooth over lips whenever they feel dry; add a second layer for more colour. Patch test before first use.",
    "Both contain beeswax and almond oil. If your lips are sensitive, patch test before first use."],
}
PDP = {
"deyga-rose-geranium-body-butter-40g": ("A 40g body butter of shea butter, almond and jojoba oils, scented with rose and geranium.",
    ["Body butter", "Rose and geranium", "Six ingredients"],
    ["Massage a little into slightly damp skin after bathing."]),
"deyga-mint-lip-scrub-16g": ("A 16g sugar lip scrub with plant oils, shea butter and mint essential oil.",
    ["Lip scrub", "Sugar", "Mint"],
    ["Massage over dry lips for 20 to 30 seconds, wipe off, then add a lip balm."]),
"hugo-boss-bottled-eau-de-parfum-200ml-for-men": ("A men's eau de parfum of apple and citrus, warm spices and woody, earthy notes, in a 200ml bottle.",
    None, None),
"vilvah-face-lift-kit": ("A Vilvah face cream and eye cream, used together after cleansing.",
    ["Face cream + eye cream", "Squalane", "Ceramides"],
    ["Pat on the eye cream, then smooth the face cream over face and neck, morning and evening."]),
"vilvah-pore-minimising-kit": ("Milk Powder Face Wash and Milk Face Toner, a two-step cleanse-and-tone set.",
    ["Face wash + toner", "Rice milk", "Glycolic acid"],
    ["Lather the powder and rinse, then sweep on the toner a few evenings a week."]),
"vilvah-natural-under-eye-cream-for-dark-circles-puffiness-under-eye-dark-circle-control-cream-bamboo-goji-berry-dipalmitoyl-hydroxyproline-20-ml": ("A 20ml eye cream with witch hazel, shea butter and bamboo and goji extracts.",
    ["Eye cream", "Witch hazel", "Shea butter"],
    ["Pat a small amount around the eye area with your ring finger, morning and night."]),
"vilvah-tinted-lip-balm-kit": ("Two tinted lip balms, Cream Bun and Mango Milkshake, with shea butter and plant oils.",
    ["Two lip balms", "Sheer tint", "Shea butter"],
    ["Smooth over lips whenever they feel dry; layer for more colour."]),
}
HB_NOTES = {"top": "Apple, Citrus Accords", "heart": "Warm Spices", "base": "Woody Notes, Earthy Accords"}

def main():
    mf = json.load(open(sys.argv[1])); live = json.load(open(sys.argv[2]))
    out = []
    for n in mf:
        h = n["handle"]; body = live[h]
        qa = re.match(r'<p class="sw-qa">.*?</p>', body, re.S).group(0)
        sw = n["sw"]; pdp = n["pdp"]
        sw2 = dict(sw, a=SW_A[h])
        if h.startswith("hugo-boss"): sw2["n"] = HB_NOTES
        ben, chips, how = PDP[h]
        pdp2 = dict(pdp, ben=ben)
        if chips is not None: pdp2["chips"] = chips
        if how is not None: pdp2["how"] = how
        after = qa + BODY[h].replace("\n", "")
        txt = re.sub(r"<[^>]+>", " ", re.sub(r'href="[^"]*"', "", BODY[h])) + " " + " ".join(SW_A[h]) + " " + ben + " " + " ".join(pdp2["chips"] + pdp2["how"])
        hits = BAN.findall(NAMES.sub("", txt))
        assert not hits, (h, hits)
        print(h[:45], len(re.sub(r"<[^>]+>", " ", after).split()), "words")
        out.append({"id": n["id"], "handle": h,
                    "before": {"body": body, "sw": sw, "pdp": pdp, "seo": n["seo"]},
                    "after": {"body": after, "sw": sw2, "pdp": pdp2, "seo": n["seo"]}})
    json.dump(out, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()

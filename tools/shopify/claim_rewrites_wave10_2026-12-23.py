"""Claim-free rewrites of the nine descriptions left under the wave-10 quick answers
(user, 23 Dec 2026: 'Yes, rewrite those descriptions without the claims'):
Game of Spades Rouge + Royale, Vilvah Skin Radiance Large Kit, Signature Blue, Givenchy Amarige,
Carolina Herrera Bad Boy Extreme, DKNY Be Tempted, Chloé Nomade Jasmin Naturel Intense, Deyga Rose & Mulethi pack.
Quick answer kept; body, custom.sw answers and custom.pdp ben/chips/how rewritten from each product's stored
notes / INCI only. SEO titles unchanged (title freeze); SEO descriptions rewritten on 4 (Rouge + Royale named a
family their notes do not support, the two skincare ones said 'for dull skin' / 'Skin Brightening').

Usage: python3 tools/shopify/claim_rewrites_wave10_2026-12-23.py <mf.json> <live.json> <out json>
  mf.json   = Admin read of id, handle, seo, sw, pdp (objects)
  live.json = {handle: live storefront description} read just before writing
"""
import json, re, sys

BAN = re.compile(r"long[- ]lasting|lasting|all[- ]day|iconic|timeless|powerful|luxur|premium|renowned|captivating|"
                 r"sensual|seductive|linger|oriental|bright|radian|glow|dull|\beven\b|even-looking|all skin|"
                 r"all types|chemical|repair|heal|soothe|calm|pigment|dark spot|tan\b|toning|natural formula|"
                 r"anti-|perfect|best", re.I)
NAMES = re.compile(r"Skin Radiance Large Kit|Skin Radiance Kit|Rose Glow Serum|Skin Brightening Pack", re.I)

GOS_GUIDE = '<a href="/blogs/journal/game-of-spades-perfume-guide">Game of Spades guide</a>'

BODY = {
"game-of-spades-rouge-eau-de-parfum-100ml-long-lasting-luxury-unisex-perfume-for-men-women": """<p>Game of Spades Rouge is a unisex eau de parfum from the Jo Milano Paris Game of Spades collection, made for men and women alike and sold in a 100ml bottle.</p>
<h3>Fragrance notes</h3>
<p>Jo Milano has not given us a note list for Rouge yet. If you would like to know how it smells before you buy, message us and we will tell you what we know.</p>
<h3>How to wear it</h3>
<p>Spray onto the wrists and neck from a short distance. As an eau de parfum it holds more fragrance oil than an eau de toilette.</p>
<h3>Good to know</h3><ul>
<li>100ml spray</li>
<li>Eau de parfum, unisex</li>
<li>Part of the Jo Milano Paris Game of Spades collection</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/game-of-spades-jackpot-eau-de-parfum-100ml">Game of Spades Jackpot</a></li></ul>
<p>Every scent in the range is compared in our GOSGUIDE.</p>""",
"game-of-spades-royale-eau-de-parfum-100ml-long-lasting-luxury-perfume-for-men-women": """<p>Game of Spades Royale is a unisex eau de parfum from the Jo Milano Paris Game of Spades collection, made to be worn by men and women alike. It comes in a 100ml bottle in gift-ready packaging.</p>
<h3>Fragrance notes</h3>
<p>Jo Milano describes Royale as fresh and woody, with a warmer, richer side underneath. It has not given us a detailed note list yet, so message us if you would like more detail before you buy.</p>
<h3>How it wears</h3>
<p>The fresh start suits daytime plans, and the warmer side carries it into the evening. It is a sensible pick when two people want to share one bottle, or when you are buying for someone and are not sure which way their taste leans.</p>
<h3>Good to know</h3><ul>
<li>100ml spray</li>
<li>Eau de parfum, unisex</li>
<li>Part of the Jo Milano Paris Game of Spades collection</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/game-of-spades-high-roller-eau-de-parfum-100ml-luxury-unisex-fragrance-citrus-spice-patchouli-powerhouse">Game of Spades High Roller</a></li></ul>
<p>Every scent in the range is compared in our GOSGUIDE.</p>""",
"vilvah-skin-radiance-large-kit": """<p>The Vilvah Skin Radiance Large Kit puts three full-size Vilvah products together for a simple daily face routine: a powder face wash, a water-based serum and a face sunscreen.</p>
<h3>What's in the kit</h3><ul>
<li>Milk Powder Face Wash: a powder cleanser with corn starch, rice powder, rice milk extract, oat flour and mild cleansing agents; mix a little with water in your palm</li>
<li>Milk Drops serum: a light serum with aloe vera juice, glycerin, hyaluronic acid, alpha arbutin and rice milk extract</li>
<li>Skin Finish Sunscreen SPF 50 PA+++: a face sunscreen with titanium dioxide among its UV filters, plus niacinamide and ceramides</li></ul>
<h3>How to use</h3>
<p>Morning: cleanse with the face wash, press in two or three drops of Milk Drops, then apply the sunscreen generously as the last step and reapply through the day when you are outdoors. Evening: face wash and serum, then your moisturiser. Patch test each product before first use and keep them away from the eyes.</p>
<h3>Good to know</h3><ul>
<li>Three full-size products</li>
<li>Official UK partner of Vilvah, shipped from the UK</li>
<li>Full ingredient lists on the Ingredients tab</li>
<li>The sunscreen is also sold on its own: <a href="/products/vilvah-skin-finish-sunscreen-spf-50-pa">Vilvah Skin Finish Sunscreen SPF 50</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/vilvah-milk-drops-serum">Vilvah Milk Drops: what is in it and how to use it</a>.</p>""",
"signature-blue-100ml-edp": """<p>Signature Blue is a fresh, woody eau de parfum from Signature D'orient in a 100ml bottle. Citrus and marine notes open it, aromatic notes and soft spices sit in the heart, and amber, musk and woods make a smooth base.</p>
<h3>Fragrance notes</h3><ul>
<li>Top notes: Citrus accords, marine notes</li>
<li>Heart notes: Aromatic notes, soft spices</li>
<li>Base notes: Amber, musk, woody notes</li></ul>
<h3>How it wears</h3>
<p>The citrus and sea notes make it a clean, easy everyday scent for work and weekends, and the amber and woods give it enough warmth for the evening. We list it in our fresh family.</p>
<h3>Good to know</h3><ul>
<li>100ml spray</li>
<li>Eau de parfum, unisex</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/al-haramain-l-aventure-eau-de-parfum-100ml-men-s-fresh-woody-fragrance">Al Haramain L'Aventure</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/fumeri-signature-dorient-guide">Fumeri and Signature D'orient compared by notes</a>.</p>""",
"givenchy-amarige-eau-de-toilette-100ml-women-s-floral-fragrance": """<p>Givenchy Amarige Eau de Toilette is a rich white floral for women in a 100ml spray. Orange blossom, peach and plum open it, a full bouquet of gardenia, tuberose, jasmine and ylang-ylang fills the heart, and sandalwood, amber and vanilla make a smooth, warm base.</p>
<h3>Fragrance notes</h3><ul>
<li>Top notes: Orange blossom, peach, plum, mandarin orange, neroli, rosewood</li>
<li>Heart notes: Gardenia, tuberose, ylang-ylang, jasmine, mimosa, carnation, rose, orchid</li>
<li>Base notes: Sandalwood, amber, vanilla, musk, cedarwood, tonka bean</li></ul>
<h3>How it wears</h3>
<p>The white flowers make it a generous scent for celebrations, dinners and spring evenings. As an eau de toilette it is a lighter concentration than an eau de parfum, so this full bouquet also works by day. It suits someone who loves classic florals.</p>
<h3>Good to know</h3><ul>
<li>100ml spray</li>
<li>Eau de toilette, for women</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/calvin-klein-eternity-eau-de-parfum-women-s-classic-floral-fragrance">Calvin Klein Eternity for women</a> or <a href="/products/lalique-lamour-eau-de-parfum-100ml">Lalique L'Amour</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/womens-perfume-under-50">women's perfume by mood</a>.</p>""",
"carolina-herrera-bad-boy-extreme-eau-de-parfum-men-s-warm-spicy-amber-fragrance": """<p>Carolina Herrera Bad Boy Extreme is a warm, sweet-spiced eau de parfum for men. Ginger and bergamot open it, cacao and vetiver form the heart, and patchouli and tonka bean make a deep, smooth base.</p>
<h3>Fragrance notes</h3><ul>
<li>Top notes: Ginger, bergamot</li>
<li>Heart notes: Cacao, vetiver</li>
<li>Base notes: Patchouli, tonka bean</li></ul>
<h3>How it wears</h3>
<p>With cacao and tonka at its centre, this is a dark, sweet-spiced scent for evenings, dates and nights out. It feels most at home in autumn and winter, and the ginger keeps the opening lively. As an eau de parfum it is a higher concentration than an eau de toilette.</p>
<h3>Good to know</h3><ul>
<li>Listed in 10ml, 50ml and 100ml: check the size options above for what is in stock</li>
<li>Eau de parfum, for men</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/carolina-herrera-212-sexy-men-eau-de-toilette-100ml-men-s-warm-spicy-fragrance">Carolina Herrera 212 Sexy Men</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/carolina-herrera-perfume-guide">Carolina Herrera perfume compared</a>.</p>""",
"dkny-be-tempted-eau-de-parfum-100ml-women-s-fruity-floral-gourmand-fragrance": """<p>DKNY Be Tempted is a fruity, sweet eau de parfum for women in a 100ml spray. Red berries, apple and lemon open it with a hint of liquorice, rose, violet and orange blossom form the floral heart, and vanilla, patchouli and myrrh make a warm base.</p>
<h3>Fragrance notes</h3><ul>
<li>Top notes: Red berries, apple, lemon, liquorice</li>
<li>Heart notes: Rose, violet, orange blossom</li>
<li>Base notes: Vanilla, patchouli, myrrh</li></ul>
<h3>How it wears</h3>
<p>Be Tempted has a playful sweetness that suits nights out, parties and the run-up to Christmas. The myrrh and patchouli add depth beneath the fruit, so it feels richer than a simple fruity floral and sits well on cool evenings.</p>
<h3>Good to know</h3><ul>
<li>100ml spray</li>
<li>Eau de parfum, for women</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/dkny-be-delicious-orchard-street-eau-de-parfum-100ml-women-s-fruity-floral-fragrance">DKNY Be Delicious Orchard Street</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/womens-perfume-under-50">women's perfume by mood</a>.</p>""",
"chloe-nomade-jasmin-naturel-intense-eau-de-parfum-50ml-women-s-floral-woody-fragrance": """<p>Chloé Nomade Jasmin Naturel Intense is a floral woody eau de parfum for women, built around Egyptian jasmine. Mirabelle plum and date open it with a honeyed sweetness, and vanilla, sandalwood and patchouli make a creamy, warm base.</p>
<h3>Fragrance notes</h3><ul>
<li>Top notes: Mirabelle plum, date</li>
<li>Heart notes: Egyptian jasmine</li>
<li>Base notes: Vanilla, sandalwood, patchouli</li></ul>
<h3>How it wears</h3>
<p>The jasmine is the centre of the scent, with vanilla and sandalwood making it creamy and patchouli adding an earthy note. It suits evenings, celebrations and cooler days, and it is a deeper, more floral take on the original Nomade.</p>
<h3>Good to know</h3><ul>
<li>Available in 50ml and 75ml</li>
<li>Eau de parfum, for women</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/chloe-nomade-eau-de-parfum-50ml-women-s-floral-chypre-fragrance">Chloé Nomade Eau de Parfum</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/chloe-perfume-guide">Chloé perfume compared</a>.</p>""",
"deygas-rose-mulethi-skin-brightening-pack-100-g-natural-herbal-face-pack-for-radiant-even-skin": """<p>This Deyga face pack is a 50 g powder made from three ingredients: dried native rose petals, mulethi (liquorice root) and oatmeal. You mix it with a liquid of your choice into a fresh paste, and the fine oatmeal gives a gently grainy feel as you rinse it off.</p>
<h3>Key ingredients</h3><ul>
<li>Rose petal powder (Satapatrika): dried native rose with a soft floral scent</li>
<li>Mulethi (liquorice root) powder: a root used in traditional Indian face packs</li>
<li>Oatmeal: finely ground oats that make the paste creamy</li></ul>
<h3>How to use</h3>
<p>Mix a teaspoon of powder with rose water, plain yoghurt or water into a smooth paste. Apply a thin layer to clean skin, avoiding the eye area. Leave for 15 to 20 minutes, then rinse with lukewarm water while massaging gently. Use once or twice a week, then follow with your moisturiser. Patch test before first use and do not use on broken skin.</p>
<h3>Good to know</h3><ul>
<li>Size: 50 g</li>
<li>Three ingredients, no added fragrance</li>
<li>Official UK partner of Deyga, shipped from the UK</li>
<li>Pairs well with: <a href="/products/deyga-pure-rose-water-toner-100-ml">Deyga Pure Rose Water Toner</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/face-mask-guide">face masks and face packs, and how to use them</a>.</p>""",
}

SW_A = {
"game-of-spades-rouge-eau-de-parfum-100ml-long-lasting-luxury-unisex-perfume-for-men-women":
 ["Jo Milano has not given us a note list for Game of Spades Rouge yet. Message us and we will tell you what we know."],
"game-of-spades-royale-eau-de-parfum-100ml-long-lasting-luxury-perfume-for-men-women":
 ["Jo Milano describes it as fresh and woody with a warmer side; no detailed note list is published yet. Message us for more detail."],
"vilvah-skin-radiance-large-kit": [
 "Three full-size Vilvah products: Milk Powder Face Wash, Milk Drops serum and Skin Finish Sunscreen SPF 50 PA+++.",
 "Key ingredients include rice milk extract and oat flour (face wash), hyaluronic acid and alpha arbutin (serum), and titanium dioxide, niacinamide and ceramides (sunscreen). Full lists are on the Ingredients tab.",
 "Morning: face wash, serum, then sunscreen as the last step. Evening: face wash and serum, then moisturiser.",
 "Patch test each product before first use and keep them away from the eyes."],
"signature-blue-100ml-edp":
 ["It opens with citrus and marine notes, settles into aromatic notes and soft spices, and dries down to amber, musk and woods."],
"givenchy-amarige-eau-de-toilette-100ml-women-s-floral-fragrance":
 ["It opens with orange blossom, peach and plum, settles into gardenia, tuberose, jasmine and ylang-ylang, and dries down to sandalwood, amber, vanilla and musk."],
"carolina-herrera-bad-boy-extreme-eau-de-parfum-men-s-warm-spicy-amber-fragrance":
 ["It opens with ginger and bergamot, settles into cacao and vetiver, and dries down to patchouli and tonka bean."],
"dkny-be-tempted-eau-de-parfum-100ml-women-s-fruity-floral-gourmand-fragrance":
 ["It opens with red berries, apple, lemon and liquorice, settles into rose, violet and orange blossom, and dries down to vanilla, patchouli and myrrh."],
"chloe-nomade-jasmin-naturel-intense-eau-de-parfum-50ml-women-s-floral-woody-fragrance":
 ["It opens with mirabelle plum and date, settles into Egyptian jasmine, and dries down to vanilla, sandalwood and patchouli."],
"deygas-rose-mulethi-skin-brightening-pack-100-g-natural-herbal-face-pack-for-radiant-even-skin": [
 "A 50 g powder face pack made from rose petal powder, mulethi (liquorice root) powder and oatmeal.",
 "Three ingredients: dried native rose (Satapatrika), mulethi root and oatmeal. No added fragrance.",
 "Mix a teaspoon with rose water, yoghurt or water, apply to clean skin avoiding the eyes, leave 15 to 20 minutes, then rinse.",
 "Patch test before first use and do not use on broken skin."],
}

# (benefit line, chips or None, how or None)
PDP = {
"game-of-spades-rouge-eau-de-parfum-100ml-long-lasting-luxury-unisex-perfume-for-men-women":
 ("A unisex eau de parfum from the Jo Milano Game of Spades collection, in a 100ml bottle.", ["Unisex", "Eau de parfum", "Game of Spades"], None),
"game-of-spades-royale-eau-de-parfum-100ml-long-lasting-luxury-perfume-for-men-women":
 ("A fresh, woody unisex eau de parfum from the Jo Milano Game of Spades collection.", ["Unisex", "Eau de parfum", "Game of Spades"], None),
"vilvah-skin-radiance-large-kit":
 ("Three full-size Vilvah products for a daily face routine: face wash, serum and SPF 50 sunscreen.",
  ["Face wash + serum + SPF", "Hyaluronic acid", "Morning routine"],
  ["Morning: face wash, two or three drops of serum, then sunscreen as the last step.",
   "Evening: face wash and serum, then your moisturiser."]),
"signature-blue-100ml-edp":
 ("A fresh, woody unisex eau de parfum with citrus, marine notes, soft spices and amber.", None, None),
"givenchy-amarige-eau-de-toilette-100ml-women-s-floral-fragrance":
 ("A rich white floral eau de toilette for women with gardenia, tuberose, peach and vanilla.", None, None),
"carolina-herrera-bad-boy-extreme-eau-de-parfum-men-s-warm-spicy-amber-fragrance":
 ("A warm, sweet-spiced eau de parfum for men with ginger, cacao and tonka bean.", ["Amber family", "For him", "Eau de parfum"], None),
"dkny-be-tempted-eau-de-parfum-100ml-women-s-fruity-floral-gourmand-fragrance":
 ("A fruity, sweet eau de parfum for women with red berries, rose and vanilla.", ["Floral family", "For her", "Eau de parfum"], None),
"chloe-nomade-jasmin-naturel-intense-eau-de-parfum-50ml-women-s-floral-woody-fragrance":
 ("A floral woody eau de parfum for women with Egyptian jasmine, date and sandalwood.", ["Floral family", "For her", "Eau de parfum"], None),
"deygas-rose-mulethi-skin-brightening-pack-100-g-natural-herbal-face-pack-for-radiant-even-skin":
 ("A three-ingredient powder face pack with rose petals, mulethi and oatmeal.",
  ["Rose", "Mulethi", "Weekly face pack"],
  ["Mix a teaspoon with rose water, yoghurt or water, apply to clean skin, leave 15 to 20 minutes, then rinse."]),
}

SEO_DESC = {
"game-of-spades-rouge-eau-de-parfum-100ml-long-lasting-luxury-unisex-perfume-for-men-women":
 "Buy Game of Spades Rouge Unisex Eau de Parfum 100ml from Jo Milano at Swansura UK. 100% authentic, fast UK delivery, free over £40.",
"game-of-spades-royale-eau-de-parfum-100ml-long-lasting-luxury-perfume-for-men-women":
 "Buy Game of Spades Royale Unisex Eau de Parfum 100ml at Swansura UK. A fresh, woody unisex scent. 100% authentic, free UK delivery over £40.",
"vilvah-skin-radiance-large-kit":
 "Buy the Vilvah Skin Radiance Large Kit: face wash, Milk Drops serum and SPF 50 sunscreen. Official UK partner, free UK delivery over £40.",
"deygas-rose-mulethi-skin-brightening-pack-100-g-natural-herbal-face-pack-for-radiant-even-skin":
 "Buy Deyga Rose and Mulethi face pack, a 50 g powder of rose petals, mulethi and oatmeal. Official UK partner, free UK delivery over £40.",
}


def main():
    mf = json.load(open(sys.argv[1])); live = json.load(open(sys.argv[2]))
    out = []
    for n in mf:
        h = n["handle"]; body = live[h]
        qa = re.match(r'<p class="sw-qa">.*?</p>', body, re.S).group(0)
        sw = n["sw"]; pdp = n["pdp"]
        sw2 = dict(sw, a=SW_A[h])
        ben, chips, how = PDP[h]
        pdp2 = dict(pdp, ben=ben)
        if chips is not None: pdp2["chips"] = chips
        if how is not None: pdp2["how"] = how
        seo2 = dict(n["seo"])
        if h in SEO_DESC:
            seo2["description"] = SEO_DESC[h]
            assert len(SEO_DESC[h]) <= 150 and "'" not in SEO_DESC[h], (h, len(SEO_DESC[h]))
        new = BODY[h].replace("GOSGUIDE", GOS_GUIDE).replace("\n", "")
        after = qa + new
        txt = " ".join([re.sub(r"<[^>]+>", " ", re.sub(r'href="[^"]*"', "", new))] + SW_A[h] + [ben] + pdp2["chips"] + pdp2["how"] + [seo2["description"]])
        hits = BAN.findall(NAMES.sub("", txt))
        assert not hits, (h, hits)
        print(h[:45], len(re.sub(r"<[^>]+>", " ", after).split()), "words")
        out.append({"id": n["id"], "handle": h,
                    "before": {"body": body, "sw": sw, "pdp": pdp, "seo": n["seo"]},
                    "after": {"body": after, "sw": sw2, "pdp": pdp2, "seo": seo2}})
    json.dump(out, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()

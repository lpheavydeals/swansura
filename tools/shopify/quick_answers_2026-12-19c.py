"""Quick answers, third wave: the next 50 product pages by Search Console impressions (8 Dec export),
skipping waves 1-2, Full House, retired duplicates and sold-out / photo-less products (user, 19 Dec 2026:
'Add quick answers to the next 50 products'). Same rules as quick_answers_2026-12-19.py.

Usage: python3 tools/shopify/quick_answers_2026-12-19c.py -> docs/seo/quick_answers_2026-12-19c.{json,md}
"""
import json, re, sys
sys.path.insert(0, "tools/shopify")
from quick_answers_2026_12_19_common import BANNED  # noqa: E402

QA = [
('marc-jacobs-daisy-love-glow-limited-edition-eau-de-toilette-50ml-women-s-floral-fragrance', 'Marc Jacobs Daisy Love Glow 50ml',
 'A citrus floral eau de toilette for women: lemon, cloudberry and bergamot, then jasmine, lemon blossom and a little clove, on cashmere musk and patchouli. It comes in a 50ml spray and suits warm days, holidays and relaxed afternoons.'),
('maison-alhambra-philos-opus-noir-eau-de-parfum-100ml', 'Maison Alhambra Philos Opus Noir',
 'A spiced rose eau de parfum for men and women: Turkish rose, then ylang-ylang, amber, leather and nutmeg, on cedarwood, vanilla, musk, vetiver and patchouli. It comes in a 100ml spray and suits autumn, winter and evenings out.'),
('gucci-flora-gorgeous-orchid-eau-de-parfum-10ml-miniature-women-s-floral-gourmand-fragrance', 'Gucci Flora Gorgeous Orchid 10ml',
 'A 10ml miniature of Flora Gorgeous Orchid, a creamy floral eau de parfum for women built on vanilla and vanilla orchid with a light, airy ozonic accord. It fits a handbag, suits cosy evenings and is an easy small gift.'),
('franck-olivier-magic-blossom-collection-privee-le-parfum-100ml', 'Franck Olivier Magic Blossom',
 'A fruity floral parfum for men and women: blackcurrant, peach and bergamot, then jasmine, ylang-ylang and a little patchouli, on vanilla and white musk. It comes in a 100ml spray and suits evenings, celebrations and cooler months.'),
('burberry-my-burberry-eau-de-parfum-50ml-women-s-floral-fragrance', 'Burberry My Burberry 50ml',
 'A floral eau de parfum for women: sweet pea and bergamot, then geranium leaf, golden quince and freesia, on patchouli and two roses. It comes in a 50ml spray and suits the office, weekends and weddings, especially in spring and autumn.'),
('attar-collection-the-persian-gold-eau-de-parfum-100ml', 'Attar Collection The Persian Gold',
 'A sweet rose eau de parfum for men and women: powdery notes and tea rose, then rose syrup and caramel, on nutmeg, vanilla and patchouli. It comes in a 100ml spray and suits evenings, celebrations and the colder months.'),
('guess-sexy-skin-metallique-rose-body-mist-250ml', 'Guess Sexy Skin Metallique Rose Body Mist',
 'A fruity floral body mist for women: red apple, clementine and raspberry, then pink magnolia, jasmine and freesia, on sugared moss, sandalwood and amber woods. It is a 250ml spray, lighter than an eau de toilette, for skin and clothes.'),
('guess-love-sunkissed-flirtation-body-mist-250ml', 'Guess Love Sunkissed Flirtation Body Mist',
 'A fruity floral body mist for women: apricot, wild cherry and cassis, then lily, freesia and blackberry, on amber, sandalwood and sugared vanilla. It is a 250ml spray for skin and clothes and suits summer days, holidays and weekends.'),
('game-of-spades-high-roller-eau-de-parfum-100ml-luxury-unisex-fragrance-citrus-spice-patchouli-powerhouse', 'Game Of Spades High Roller',
 'A citrus and spice eau de parfum for men and women from Jo Milano: grapefruit, bergamot and black currant, then ginger, cinnamon, cardamom and citron, on pink pepper and patchouli. It comes in a 100ml spray and suits cold evenings and nights out.'),
('fun-basics-funtastic-woman-eau-de-parfum-100ml', 'Fun & Basics Funtastic Woman',
 'A zesty, lightly spiced eau de parfum for women: lemon, grapefruit, bergamot, mint and pink pepper, then melon, jasmine, ginger and nutmeg, on sandalwood, patchouli, cedarwood, amber and incense. It comes in a 100ml spray for day and evening.'),
('franck-olivier-sun-java-intense-men-eau-de-parfum-75ml', 'Franck Olivier Sun Java Intense Men',
 'An aromatic eau de parfum for men: mandarin, bergamot and mint, then lavender, geranium and spices, on amber, woods and musk. It comes in a 75ml spray and works for the office, warmer days and evenings out.'),
('deygas-hair-growth-oil-100-ml-natural-blend-of-coconut-amla-hibiscus-stronger-hair', 'Deyga Hair Growth Oil 100ml',
 'Deyga Hair Growth Oil is a 100 ml pre-wash oil of virgin coconut, almond, castor and sunflower oils infused with amla, hibiscus, fenugreek and bhringraj, with an applicator tip for the partings. Leave it on for an hour or overnight, then shampoo out.'),
('armaf-miss-armaf-attitude-eau-de-parfum-100ml', 'Armaf Miss Armaf Attitude',
 'A white floral eau de parfum for women with a touch of coffee: bergamot, almond, rose and jasmine, then tuberose, coffee, orange blossom and narcissus, on tonka bean, vanilla, amber, sandalwood and cedar. It comes in a 100ml spray for evenings and cooler days.'),
('guess-girl-belle-eau-de-toilette-100ml', 'Guess Girl Belle',
 'A fruity floral eau de toilette for women: wild berries and a champagne note, then peony, jasmine and violet, on musk, sandalwood and vanilla. It comes in a 100ml spray and is easy to wear by day, at brunches and summer parties.'),
('deygas-rice-water-shampoo-220ml-natural-hair-care-for-smooth-nourished-hair', 'Deyga Rice Water Shampoo',
 'A lightweight shampoo with rice water as its first ingredient and mild coconut- and sugar beet-derived cleansers such as cocamidopropyl betaine and decyl glucoside. It comes in 220 ml and 50 ml bottles; follow with conditioner on the mid-lengths and ends.'),
('deyga-hair-removal-powder-100g', 'Deyga Hair Removal Powder 100g',
 'Deyga Hair Removal Powder is a 100g powder for the body, for men and women. Mix it with water or a toner into a paste, spread it evenly, leave it to dry for 15 to 20 minutes, then wipe off with a wet cloth. Patch test first.'),
('bvlgari-splendida-tubereuse-mystique-eau-de-parfum-100ml-luxury-women-s-floral-fragrance', 'Bvlgari Splendida Tubereuse Mystique',
 'A rich tuberose eau de parfum for women: blackcurrant and davana, then creamy tuberose, on vanilla absolute and myrrh. It comes in a 100ml spray and suits evenings, dinners and special occasions, especially in autumn and winter.'),
('burberry-my-burberry-black-parfum-90ml-women-s-rich-floral-amber-fragrance', 'Burberry My Burberry Black 90ml',
 'A floral amber parfum for women: jasmine, then peach nectar and candied rose, on amber and patchouli. This is the larger 90ml spray; the parfum strength makes it one for winter evenings, celebrations and nights out.'),
('marc-jacobs-daisy-love-eau-de-toilette-10ml-miniature-women-s-floral-fruity-fragrance', 'Marc Jacobs Daisy Love 10ml',
 'A 10ml miniature of Daisy Love, a fruity floral eau de toilette for women: cloudberry, then daisy, on cashmere musk and driftwood. It is light and cheerful for daytime and warm weather, and fits a handbag or a stocking.'),
('jaguar-ultimate-power-eau-de-toilette-100ml', 'Jaguar Ultimate Power',
 'A fresh aromatic eau de toilette for men: bergamot, lemon and mint, then apple, green leaves and ginger, on moss, patchouli and white woods. It comes in a 100ml spray and suits the office, weekends, spring and summer.'),
('imperial-moisturiser', 'Highborn London Imperial Moisturiser',
 'A rich face cream from Highborn London, made in England, for dry, tight-feeling skin. It comes in a 50ml size: smooth it over face and neck after cleansing and any serum, then follow with sunscreen in the morning. Patch test before first use.'),
('game-of-spades-opal-eau-de-parfum-100ml', 'Game of Spades Opal',
 "An eau de parfum for men and women from Jo Milano's Game of Spades collection: bergamot, lemon, pear and raspberry, then rose, jasmine and peony, on amber, sandalwood, cedar and musk. It comes in a 100ml spray in a white bottle with a gold spade."),
('charcoal-bath-bar-130-g-deygas-natural-activated-charcoal-soap-for-all-skin-types-deep-cleansing-body-bar', 'Deyga Charcoal Bath Bar 130g',
 'A handmade 130 g soap for face and body with activated charcoal, extra virgin coconut oil, olive oil and unrefined shea butter. Tea tree hydrosol and tea tree oil give it a fresh scent, and the charcoal makes it black. Keep it away from the eyes.'),
('guess-sexy-skin-metallique-champagne-body-mist-250ml', 'Guess Sexy Skin Metallique Champagne Body Mist',
 'A creamy, sweet body mist for women: blood orange, bergamot, cardamom and blackcurrant, then peony and almond cream, on benzoin, tonka bean, vanilla, milk and musk. It is a 250ml spray for skin and clothes, and suits winter days and parties.'),
('fun-basics-be-fun-women-eau-de-toilette-100ml', 'Fun & Basics Be Fun Women',
 'A fruity floral eau de toilette for women: Amalfi lemon, peach and red apple, then violet and jasmine, on woody accords and amber. It comes in a 100ml spray and is relaxed enough for the office, school runs and weekend lunches.'),
('franck-olivier-giorgia-women-eau-de-parfum-75ml', 'Franck Olivier Giorgia Women',
 'A fruity floral eau de parfum for women: pomegranate, yuzu and bergamot, then peony, magnolia and lotus, on musk, amber and mahogany. It comes in a 75ml spray and suits spring mornings, the office and dinners out.'),
('franck-olivier-bella-women-eau-de-parfum-75ml', 'Franck Olivier Bella Women',
 'A fruity floral eau de parfum for women: lemon, lychee and raspberry, then lily and rose, on ambergris, vetiver, cedar and musk. It comes in a 75ml spray and is an easy everyday scent for spring and summer.'),
('bvlgari-man-terrae-essence-eau-de-parfum-gift-set-100ml-15ml-new-pack-men-s-fragrance-set', 'Bvlgari Man Terrae Essence Gift Set',
 "A men's gift set with Bvlgari Man Terrae Essence Eau de Parfum in 100ml and 15ml. The scent is woody and earthy: citron and calamansi, then vetiver and orris, on a terrae accord and styrax. The 15ml fits a jacket pocket."),
('armand-basi-in-red-eau-de-parfum-100ml', 'Armand Basi In Red',
 'A floral eau de parfum for women: ginger, cardamom, bergamot and mandarin, then jasmine, rose, violet leaf and lily of the valley, on woody notes and white musk. It comes in a 100ml spray and suits the office, daytime events and spring weddings.'),
('armaf-club-de-nuit-womens-parfum-gift-set-woman-intense-woman-milestone-3-x-30ml', "Armaf Club de Nuit Women's Parfum Gift Set",
 "A women's gift set of three 30ml parfums: Club de Nuit Woman (orange, rose, jasmine, patchouli), Club de Nuit Intense Woman (rose, saffron, oud, vanilla) and Milestone (sea notes, red fruits, violet, ambroxan). A way to try three scents or share them."),
('versace-eros-pour-femme-eau-de-toilette-miniature-5ml', 'Versace Eros Pour Femme EDT 5ml',
 'A 5ml miniature of Eros Pour Femme Eau de Toilette, a fruity floral for women: lemon, mandarin, raspberry sorbet and white currant, then freesia, magnolia and jasmine, on ambrox, white patchouli and musk. It suits daytime and fits a handbag or a stocking.'),
('lattafa-maahir-black-edition-eau-de-parfum-100ml', 'Lattafa Maahir Black Edition',
 'A dark, smoky eau de parfum for men and women: black and pink pepper with saffron, then labdanum, cade oil and rhubarb, on leather, cedarwood, guaiac wood, patchouli, musk and moss. It comes in a 100ml spray for autumn and winter evenings.'),
('guess-sexy-skin-tropical-breeze-body-mist-250ml', 'Guess Sexy Skin Tropical Breeze Body Mist',
 'A fruity floral body mist for women: pineapple, dewberry and cassis bud, then violet, lily and jasmine, on amber, musk and peach. It is a 250ml spray for skin and clothes, and suits warm weather, holidays and weekends.'),
('guess-sexy-skin-metallique-martini-body-mist-250ml', 'Guess Sexy Skin Metallique Martini Body Mist',
 'A fruity floral body mist for women: passion fruit, tangerine and cotton flower, then aquatic notes, freesia and peony, on blue cedar, musk and coconut wood. It is a 250ml spray for skin and clothes, and suits summer, holidays and nights out.'),
('game-of-spades-bid-eau-de-parfum-100ml-men', 'Game of Spades Bid',
 "An eau de parfum for men from Jo Milano's Game of Spades collection, in a 100ml green bottle with a gold spade. Jo Milano describes it as a fresh citrus opening, a spicy-woody heart and a warm amber base; we have no detailed note list yet."),
('franck-olivier-tribal-collection-privee-le-parfum-100ml', 'Franck Olivier Tribal',
 'A fruity woody parfum for men and women: blackcurrant, bergamot and pineapple, then pink pepper, patchouli and vetiver, on ambroxan and musk. It comes in a 100ml spray and suits someone who finds sweet ambers too heavy, from spring days to autumn nights.'),
('franck-olivier-nature-women-eau-de-parfum-75ml', 'Franck Olivier Nature Women',
 'A fruity floral eau de parfum for women: litchi, peach and bergamot, then rose, jasmine and lily of the valley, on musk, cedarwood and amber. It comes in a 75ml spray and sits easily in everyday routines, from the school run to the desk.'),
('azzaro-the-most-wanted-eau-de-toilette-intense-gift-set-100ml-2x10ml-men-s-fragrance-set', 'Azzaro The Most Wanted EDT Intense Gift Set',
 "A men's gift set with The Most Wanted Eau de Toilette Intense in a 100ml bottle and two 10ml travel sprays. The scent is a fougère: bergamot essence, then lavender, on a moss liquor accord. The travel sprays suit a gym bag or desk drawer."),
('attar-collection-azalea-eau-de-parfum-100ml', 'Attar Collection Azalea',
 'A creamy floral eau de parfum for men and women: ylang-ylang, orchid and lemon zest, then heliotrope, marzipan, vanilla and rose, on myrrh, white musk and sandalwood. It comes in a 100ml spray and suits cool days, cosy evenings and dinners.'),
('shiseido-ultimune-power-infusing-concentrate-face-serum-30ml-anti-aging-hydrating-serum', 'Shiseido Ultimune Power Infusing Concentrate',
 "A 30 ml face serum from Shiseido's Ultimune line with a light, fluid texture for morning and evening. Press one or two pumps into face and neck after cleansing, before moisturiser, and finish with sunscreen in the morning. Patch test before first use."),
('maison-alhambra-jean-lowe-fraiche-eau-de-parfum-100ml', 'Maison Alhambra Jean Lowe Fraiche',
 'A spicy woody eau de parfum for men: labdanum, patchouli and sandalwood, then melon, jasmine, ginger and nutmeg, on cedarwood and amber. It comes in a 100ml spray and suits autumn, winter, evenings and smart occasions.'),
('jimmy-choo-i-want-choo-forever-eau-de-parfum-4-5ml-miniature-women-s-floral-gourmand-fragrance', 'Jimmy Choo I Want Choo Forever 4.5ml',
 'A 4.5ml miniature of I Want Choo Forever, a floral gourmand eau de parfum for women: rose and bitter almond, then cherry, jasmine and vetiver, on vanilla, tonka bean, amber and oakmoss. It suits evenings and date nights, and fits a pocket or clutch.'),
('inaaya-sameer-eau-de-parfum-100ml', 'Inaaya Sameer',
 'A honeyed tobacco eau de parfum for men and women: bergamot, mandarin, spiced honey and cardamom, then lavender, orange blossom and tobacco leaf, on vanilla, tonka bean, sandalwood, musk and amber. It comes in a 100ml spray for evenings and cooler months.'),
('guess-uomo-gift-set-100ml-170g', 'Guess Uomo Gift Set',
 "A men's gift set with Guess Uomo Eau de Toilette 100ml, a 170g body spray, a shower gel and a pouch. The scent is aromatic and woody: grapefruit, cardamom and lavender, then sage, saffron and geranium, on benzoin, amberwood and vetiver."),
('game-of-spades-yellow-sapphire-eau-de-parfum-100ml-fresh-luxury-unisex-perfume-designer-fragrance', 'Game of Spades Yellow Sapphire',
 "An eau de parfum for men and women from Jo Milano's Game of Spades range, in a 100ml spray. Jo Milano describes it as fresh, woody and oriental: light at the start and warmer as it settles. We have no detailed note list yet, so message us with questions."),
('antonio-banderas-her-secret-temptation-eau-de-toilette-80ml-women-s-floral-gourmand-fragrance', 'Antonio Banderas Her Secret Temptation',
 'A sweet floral eau de toilette for women: pink pepper and neroli, then rose, jasmine and iris, on sugar cane, vanilla, amber and musk. It comes in an 80ml spray and suits date nights, parties and the festive season.'),
('akragas-extrait-de-parfum-100ml-classic-collection-unisex-niche-perfume', 'Tiziana Terenzi Akragas',
 'A marine, aromatic extrait de parfum for men and women from the Classic Collection: myrtle, seaweed, grapefruit and neroli, then Sicilian salt, cedar, red thyme and geranium, on musk, benzoin, patchouli and vanilla. It comes in a 100ml spray for summer and warm days.'),
('vilvah-milk-lip-balm-spf-30-pa-natural-uv-protection-hydrating-lip-care-for-all-skin-types', 'Vilvah Milk Lip Balm SPF 30 PA+++',
 'A daily lip balm with zinc oxide and titanium dioxide as its mineral UV filters, plus soy milk extract and shea, soy and kokum butters, with a soft vanilla scent. Apply before going outside, reapply often and after eating, drinking or swimming.'),
('tiziana-terenzi-chimaera-anniversary-extrait-de-parfum-100ml-unisex-luxury-niche-perfume', 'Tiziana Terenzi Chimaera Anniversary',
 'A spicy, smoky extrait de parfum for men and women: black pepper, lemon, saffron and leather, then iris, peony, magnolia and rose, on oud, tobacco, patchouli, caramel and vanilla. It comes in a 100ml spray for winter nights and formal dinners.'),
('natural-by-woods-north-star-eau-de-parfum-with-travel-atomiser-100ml-5ml', 'Natural By Woods North Star',
 'A fresh marine eau de parfum for men and women: bergamot, lemon, grapefruit and a marine accord, then cedarwood, labdanum, nutmeg, ginger and jasmine, on frankincense, sandalwood and amberwood. You get a 100ml bottle plus a 5ml travel atomiser, for warmer days and the office.'),
]

def main():
    rows = []
    for h, name, txt in QA:
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": BANNED.findall(txt),
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    json.dump(rows, open("docs/seo/quick_answers_2026-12-19c.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers, wave 3 (19 Dec 2026)", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-19c.md", "w").write("\n".join(md))
    print(len(rows), "notes;", min(r["words"] for r in rows), "-", max(r["words"] for r in rows), "words; flagged:",
          [(r["name"], r["flags"]) for r in rows if r["flags"]])

if __name__ == "__main__":
    main()

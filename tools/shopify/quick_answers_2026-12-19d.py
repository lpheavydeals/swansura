"""Quick answers, fourth wave: the next 50 product pages by Search Console impressions (8 Dec export),
skipping waves 1-3, Full House, retired duplicates and sold-out / photo-less products (user, 19 Dec 2026:
'Add quick answers to the next 50 products'). Same rules as quick_answers_2026-12-19.py.

Usage: python3 tools/shopify/quick_answers_2026-12-19d.py -> docs/seo/quick_answers_2026-12-19d.{json,md}
"""
import json, re, sys
sys.path.insert(0, "tools/shopify")
from quick_answers_2026_12_19_common import BANNED  # noqa: E402

QA = [
('natural-by-woods-flame-eau-de-parfum-with-travel-atomiser-100ml-15ml', 'Natural By Woods Flame',
 'A citrus and amber eau de parfum for men and women: lemon zest and bitter orange blossom, then spices and amber, on amber, woods and musk. You get a 100ml bottle plus a larger 15ml travel atomiser, and it suits cooler days and evenings.'),
('imperial-eye-gel', 'Highborn London Imperial Eye Gel',
 'A light, cooling eye gel from Highborn London with glycerin, a form of hyaluronic acid, and argan, avocado and sunflower oils. Pat a little around the eye contour morning and evening, avoiding the eyes. It comes in 10ml, 15ml and 30ml jars and contains fragrance.'),
('guess-love-sheer-attraction-body-mist-250ml', 'Guess Love Sheer Attraction Body Mist',
 'A tropical fruity floral body mist for women: mango and pear, then peach blossom, tiare flower and frangipani, on amber and vanilla. It is a 250ml spray for skin and clothes, and suits summer days, holidays and weekends.'),
('guess-1981-body-mist-250ml', 'Guess 1981 Body Mist',
 'A soft, woody floral body mist for women: violet and ambrette, then pear, jasmine and sandalwood, on musk, cedar and amber. It is a 250ml spray for skin and clothes, warm and skin-like rather than sugary, for everyday wear.'),
('fumeri-elixir-unisex-eau-de-parfum-100ml', 'Fumeri Elixir',
 'A warm, spiced eau de parfum for men and women: spiced citrus and aromatic notes, then amber and smoky woods, on vanilla, musk and sandalwood. It comes in a 100ml spray and suits evenings, cooler months and dinners out.'),
('deyga-sunscreen-50ml', 'Deyga Sunscreen 50ml',
 'A 50ml mineral sunscreen with zinc oxide as its UV filter, in a base of raspberry seed, carrot seed and sunflower oils, shea butter and vitamin E. Choose SPF 30 or SPF 50. Apply 20 minutes before going out and reapply through the day.'),
('vilvah-rose-milk-lip-balm-10g', 'Vilvah Rose Milk Lip Balm',
 'A 10g tinted lip balm inspired by the rose milk drink, with paneer rose extract, olive squalane, avocado butter, shea butter and vitamin E. It leaves a soft pink tint, so it suits everyday wear when you want a light hint of colour.'),
('vilvah-milk-body-lotion-250ml-vegan-paraben-free-with-oat-milk-ceramides-olive-squalane-deep-moisturizing-for-dry-sensitive-skin-non-greasy-fast-absorbing-formula', 'Vilvah Milk Body Lotion 250ml',
 'A light body lotion for dry skin with oat milk, ceramide NP, olive squalane, jojoba and coconut oils and glycerin. It sinks in quickly without feeling sticky; massage it in after a shower or bath. 250ml bottle, vegan, made without parabens or silicones.'),
('franck-olivier-in-pink-women-eau-de-parfum-75ml', 'Franck Olivier In Pink',
 'A fruity floral eau de parfum for women: Italian lemon and black currant, then white lily, white peach, cyclamen and Moroccan rose, on cedar, white musk and amber. It comes in a 75ml spray and suits spring, summer and everyday wear.'),
('franck-olivier-bamboo-women-deodorant-spray-250ml', 'Franck Olivier Bamboo Women Deodorant',
 'A 250ml deodorant spray for women with a floral scent: blackcurrant, violet leaf and ivy, then lily, rose, ylang-ylang and freesia, on musk, cedarwood and vetiver. Use it on the underarms and body as part of your morning routine.'),
('chopard-black-incense-malaki-eau-de-parfum-80ml-luxury-unisex-incense-fragrance', 'Chopard Black Incense Malaki',
 'A deep, smoky eau de parfum for men and women: incense and spices, then oud and leather, on amber, woods and resins. It comes in an 80ml spray and suits autumn and winter evenings and smart occasions.'),
('chloe-nomade-eau-de-parfum-50ml-women-s-floral-chypre-fragrance', 'Chloé Nomade 50ml',
 'A floral chypre eau de parfum for women built on three notes: mirabelle plum, freesia and oakmoss. It comes in a 50ml spray and works for the office, weekends and dinners, from spring through autumn.'),
('vilvah-goat-milk-hair-mask-200g-deep-conditioning-treatment-for-frizz-flyaway-control-curl-definition-moisture-repair-mask', 'Vilvah Goat Milk Hair Mask 200g',
 'A 200g conditioning hair mask with goat milk, ceramides, argan oil, vitamin E and a seaweed extract (Pelvetia canaliculata). Use it after shampoo as a mask or conditioner, then rinse. Suits straight, wavy, curly and colour-treated hair; contains goat milk, so it is not vegan.'),
('moistureburst-hydrating-glow-ceramide-serum', 'Highborn London MOISTUREBURST Hydrating Glow Ceramide Serum',
 'A lightweight ceramide serum from Highborn London for dry, dehydrated and mature skin. Smooth a little over face and neck after cleansing, then follow with moisturiser, morning and evening. It comes in 30ml and 50ml and is vegan-friendly and cruelty-free.'),
('maison-alhambra-your-touch-eau-de-parfum-100ml', 'Maison Alhambra Your Touch',
 'A warm, spiced eau de parfum for women: pink pepper, juniper and violet, then toffee, cinnamon, lavender and sage, on vanilla, tonka bean, amber and suede. It comes in a 100ml spray and suits autumn, winter and evenings out.'),
('inaaya-ghali-eau-de-parfum-100ml', 'Inaaya Ghali',
 'A nutty, creamy eau de parfum for men and women: cardamom, almond, hazelnut and bergamot, then pear, freesia, peony and jasmine, on nougat, cocoa, cream, vanilla and tonka bean. It comes in a 100ml spray and suits cosy evenings and cooler months.'),
('guess-seductive-body-mist', 'Guess Seductive Body Mist',
 'A fruity floral body mist for women: bergamot, black currant and pear, then jasmine, orange flower and orris, on vanilla, cashmere wood and olibanum. Choose 125ml or 250ml; spray it on skin and clothes for a light, everyday scent.'),
('guess-girl-belle-body-mist-250ml', 'Guess Girl Belle Body Mist',
 'A fruity floral body mist for women: wild berries and a champagne note, then peony, jasmine and violet, on musk, sandalwood and vanilla. It is a 250ml spray, lighter than the eau de toilette, for skin and clothes.'),
('fumeri-wild-unisex-eau-de-parfum-100ml', 'Fumeri Wild',
 'A spiced, smoky eau de parfum for men and women: aromatic spices and bergamot, then smoky woods and an amber accord, on vanilla, musk and vetiver. It comes in a 100ml spray and suits autumn, winter and nights out.'),
('fumeri-orpheon-unisex-eau-de-parfum-100ml', 'Fumeri Orpheon',
 'A woody, powdery eau de parfum for men and women: juniper berry, bergamot and aromatic notes, then jasmine, powdery notes and cedarwood, on musk, amber and tonka bean. It comes in a 100ml spray and is easy to wear at the office and in the evening.'),
('deyga-wild-berry-body-wash-220ml', 'Deyga Wild Berry Body Wash',
 'A 220ml shower gel with juniper berry and grapefruit hydrosols, a mild coconut-derived cleanser (decyl glucoside), glycerin and betaine, with a light fruity berry scent. It is made without sulphates or parabens; lather on wet skin and rinse.'),
('bakuchiol-youth-elixir', 'Highborn London Bakuchiol Youth Elixir',
 'Highborn London Bakuchiol Youth Elixir is a face serum built on bakuchiol, a plant-derived ingredient, made in England for mature and sensitive skin. Use it morning or evening on clean skin before moisturiser, and follow with sunscreen in the daytime.'),
('azzaro-chrome-legend-eau-de-toilette-75ml-men-s-fresh-aromatic-fragrance', 'Azzaro Chrome Legend 75ml',
 'A fresh, fruity aromatic eau de toilette for men: green apple, tea and bitter orange, then moss and tonka bean, on cedarwood and musk. It comes in a 75ml spray and suits the office, weekends, spring and summer.'),
('armaf-club-de-nuit-private-key-to-my-soul-extrait-de-parfum-100ml', 'Armaf Club de Nuit Private Key To My Soul',
 'A citrus and herbal extrait de parfum for men and women: grapefruit and mandarin, then sage and lavender, on vanilla. It comes in a 100ml spray, finishes sweet rather than heavy, and works by day and in the evening.'),
('10-vitamin-c-face-serum-20ml-deygas-natural-brightening-even-skin-tone-dark-spots-suitable-for-all-skin-types', 'Deyga 10% Vitamin C Face Serum 20ml',
 'A 20ml face serum with ascorbyl glucoside, a stable form of vitamin C, plus citrus fruit extracts, glycerine and a cooling menthol ingredient. It also contains added fragrance. Use a few drops on clean skin before moisturiser, and wear sunscreen in the daytime.'),
('vilvah-ultra-moisturising-cream-anti-aging-hydration-for-fine-lines-wrinkles-50ml', 'Vilvah Ultra Moisturising Cream 50ml',
 'A rich face cream for dry skin with olive squalane, vegetable glycerine and bamboo, goji berry and pyracantha extracts, lightly scented with white lily essential oil. It comes in a 50ml pack and suits evenings or skin that feels tight after cleansing.'),
('the-woods-collection-twilight-eau-de-parfum-100ml', 'The Woods Collection Twilight',
 'A warm woody eau de parfum for men and women: aromatic notes and soft spices, then warm woods and amber, on musk, creamy woods and smoky notes. It comes in a 100ml spray and suits evenings and the cooler half of the year.'),
('support-eau-de-parfum-travel-10ml', 'anatomē Support 10ml',
 'A 10ml travel spray of anatomē Support, a green, herbal eau de parfum: watermint, peppermint, parsley and coriander, then sage, rosemary, cardamom and basil, on oakmoss, cedar and tree moss. It fits a handbag for commuting and travel.'),
('night-elixir', 'Highborn London Night Elixir',
 'A rich night cream from Highborn London for dry skin, made in England. After cleansing and any serum, smooth it over face and neck as the last step before bed. It comes in 50ml and 10ml sizes. Patch test before first use.'),
('marc-jacobs-perfect-eau-de-parfum-50ml-women-s-floral-fragrance', 'Marc Jacobs Perfect 50ml',
 'A soft floral eau de parfum for women: rhubarb and narcissus, then almond milk, on cedarwood and cashmeran. It comes in a 50ml spray and is gentle enough for everyday wear, the office and weekends.'),
('hermes-un-jardin-a-cythere-eau-de-toilette-15ml-miniature-unisex-fragrance', 'Hermès Un Jardin à Cythère 15ml',
 'A 15ml miniature of Un Jardin à Cythère, a citrus-woody eau de toilette for men and women with fresh pistachio, grasses and olive wood. It is light and airy for warm days, travel and trying the scent before a larger bottle.'),
('guess-seductive-noir-eau-de-toilette-75ml', 'Guess Seductive Noir EDT',
 'A floral eau de toilette for women: bergamot, sage and peony, then iris, jasmine and lily of the valley, on vanilla, vetiver and white suede. It comes in a 75ml spray and suits daytime, the office and evenings out.'),
('guess-dare-eau-de-toilette-100ml', 'Guess Dare',
 'A fruity floral eau de toilette for women: kumquat, lemon blossom and pear blossom, then cactus flower, jasmine and wild rose, on musk, woody notes and coconut. It comes in a 100ml spray and suits spring, summer and holidays.'),
('franck-olivier-eau-de-passion-intense-men-eau-de-parfum-75ml', 'Franck Olivier Eau de Passion Intense Men',
 'An aromatic woody eau de parfum for men: bergamot, lemon, mandarin and mint, then lavender, geranium, sage and spices, on amber, musk and woods. It comes in a 75ml spray for daily wear or as a gift.'),
('dkny-be-delicious-be-delicious-fresh-blossom-eau-de-parfum-gift-set-2x30ml-women-s-fragrance-duo', 'DKNY Be Delicious Gift Set 2x30ml',
 "A women's gift set of two 30ml eau de parfums: Be Delicious (green apple, grapefruit, cucumber, magnolia, rose, sandalwood) and Be Delicious Fresh Blossom (grapefruit, cassis, apricot, rose, jasmine, musk). A way to switch between two everyday scents."),
('deygas-under-eye-cream-15-g-natural-organic-eye-brightening-moisturizer-for-dark-circles-puffiness', 'Deyga Under Eye Cream 15g',
 'A light eye cream in a 15 g jar with aloe vera, cucumber hydrosol, almond oil and vitamin E. It feels cool, absorbs quickly and can sit under make-up. Pat a little around the eye area morning and evening, avoiding the eyes; patch test first.'),
('classic-goatmilk-soap-bar-115g', 'Vilvah Classic Goat Milk Soap',
 'A 115g handmade bar for face and body with goat milk and extra virgin olive, coconut and castor oils, lightly scented with lavender essential oil. It gives a creamy lather; contains goat milk, so it is not vegan.'),
('balance-eau-de-parfum-travel-10ml', 'anatomē Balance 10ml',
 'A 10ml travel spray of anatomē Balance, a soft, velvety eau de parfum for men and women. It fits a handbag or washbag, suits quiet evenings and travel, and is an easy way to try the scent before the 100ml bottle.'),
('adi-guru-soul-eau-de-parfum-100ml', 'Adi Guru Soul',
 'A leathery, woody eau de parfum for men and women: juniper berries and black violet, then a leather accord and blonde woods, on vetiver and raspberry. It comes in a 100ml spray and suits autumn, winter and evenings.'),
('adi-guru-sensation-eau-de-parfum-100ml', 'Adi Guru Sensation',
 'A warm tobacco eau de parfum for men and women: tobacco leaf and spices, then tonka bean, tobacco blossom, vanilla and cacao pod, on dried fruits and woods. It comes in a 100ml spray for cold evenings and special occasions.'),
('vilvah-lip-nourishing-kit-grapefruit-lip-balm-lip-scrub-exfoliates-hydrates-softens-natural-tint-shea-butter-graperfruit-avocado-oil', 'Vilvah Lip Nourishing Kit',
 'Two Vilvah lip products: a sugar lip scrub with shea butter, avocado and almond oils, scented with lemon and spearmint, and a tinted grapefruit lip balm with shea butter and beeswax. Buff with the scrub, wipe away, then apply the balm.'),
('thomas-kosmala-no-4-apres-lamour-parfum-hair-mist-travel-kit-30ml-30ml', "Thomas Kosmala No. 4 Après l'Amour Travel Kit",
 'A travel kit with a 30ml parfum and a 30ml hair mist in the same unisex amber scent: petitgrain, then spices, on amber, musk and vanilla absolute. A simple way to wear one scent on skin and hair.'),
('sleep-oil-for-restless-sleep-roman-chamomile-cornish-lavender-anatome', 'anatomē Roman Chamomile & Cornish Lavender Sleep Oil',
 'anatomē Roman Chamomile & Cornish Lavender Sleep Oil is a scented oil for the evening, with three lavenders, Roman and German chamomile, rose absolute and clary sage. Apply two drops to the wrists, neck and chest before bed. 15ml or 30ml; patch test first.'),
('signature-jade-100ml-edp-15ml-travel-spray', 'Signature Jade 100ml + 15ml',
 'A fresh, woody eau de parfum: citrus and aromatic notes, then soft florals and amber, on musk, creamy woods and sandalwood. You get a 100ml bottle plus a 15ml travel spray, and it suits daytime, the office and warmer weather.'),
('saiph-extrait-de-parfum-100ml-luna-stars-gold-luxury-unisex-perfume', 'Tiziana Terenzi Saiph',
 'A bright extrait de parfum for men and women: lemon, bergamot and rose, then iris, green notes, cedar and passion fruit, on patchouli, vanilla, musk, vetiver and amber. It comes in a 100ml spray and suits spring, summer and day-to-evening wear.'),
('revive-and-defy-starter-set', 'Highborn London Revive and Defy Starter Set',
 'Highborn London Revive and Defy Starter Set pairs a 30ml Pre-Eminent Beauty Serum with a 15ml jar of Imperial Eye Gel. Use the serum on face and neck before moisturiser, and pat the eye gel around the eye contour. A neat gift or a way to try both.'),
('organic-hydration-gel', 'Highborn London Organic Hydration Gel',
 'A light gel moisturiser from Highborn London for dry skin, in a 100ml squeeze tube. Smooth a little over clean skin on its own or under moisturiser, whenever skin feels dry, avoiding the eyes. The brand describes it as organic, vegan and cruelty-free.'),
('natural-luminosity-body-butter', 'Highborn London Natural Luminosity Body Butter',
 'A rich body butter from Highborn London for dry skin, in a 220ml glass jar. Smooth it over the body, and the face if you like, after a bath or shower. It is made without parabens or sulphates and never tested on animals.'),
('natural-by-woods-earth-eau-de-parfum-with-travel-atomiser-100ml-5ml', 'Natural By Woods Earth',
 'A woody, mossy eau de parfum for men and women: bergamot, pink pepper and cardamom, then patchouli, cedarwood and vetiver, on amber, sandalwood, oakmoss and musk. You get a 100ml bottle plus a 5ml travel atomiser, for autumn and everyday wear.'),
('mercedes-benz-man-private-eau-de-parfum-100ml', 'Mercedes-Benz Man Private',
 'An aromatic woody eau de parfum for men: cardamom, cypress and artemisia, then lavender, labdanum and ambroxan, on cashmere wood, cedar and patchouli. It comes in a 100ml spray and suits the office, evenings and cooler months.'),
]

def main():
    rows = []
    for h, name, txt in QA:
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": BANNED.findall(txt),
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    json.dump(rows, open("docs/seo/quick_answers_2026-12-19d.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers, wave 4 (19 Dec 2026)", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-19d.md", "w").write("\n".join(md))
    print(len(rows), "notes;", min(r["words"] for r in rows), "-", max(r["words"] for r in rows), "words; flagged:",
          [(r["name"], r["flags"]) for r in rows if r["flags"]])

if __name__ == "__main__":
    main()

"""Quick answers, thirteenth wave: the next 50 product pages without a note (user, 23 Dec 2026: 'Add quick answers to the
next 50 products'). In-stock, photographed products without a `sw-qa` note, read from the live storefront (115 were left),
ranked by Semrush UK volume where the ranked sheet of 10 Nov has the product (main, then second keyword), then by title.
Facts from each live description, or the stored INCI where the description is claim bullets (Deyga foot soak, setting
powder, neem & turmeric bar, neem seed oil, orange & almond pack, under eye mask, spirulina/tea tree combo).
Claim-named products are named by type or contents only (no 'acne' / 'glow').

Usage: python3 tools/shopify/quick_answers_2026-12-23c.py -> docs/seo/quick_answers_2026-12-23c.{json,md}
"""
import json, sys
sys.path.insert(0, "tools/shopify")
from quick_answers_2026_12_19_common import BANNED  # noqa: E402

QA = [
('vilvah-cookie-n-cream-body-mask-200ml-natural-tan-removal-dark-spot-treatment-even-skin-tone-hydrating-almond-milk-coffee-vegan-cruelty-free', 'Vilvah Cookie N Cream Body Mask',
 'A 200ml kaolin clay mask for the body from Vilvah, made with almond milk extract, coffee extract, niacinamide and glycerin. Spread it over clean, dry skin, leave for 10 to 15 minutes before it dries completely, then rinse and moisturise. Use once or twice a week.'),
('vilvah-mens-neem-wood-comb-natural-detangling-comb-for-hair-beard-eco-friendly-anti-static-frizz-free-grooming-tool-set-of-2', "Vilvah Men's Neem Wood Comb",
 'A pack of two wide-tooth combs made from Indian neem wood, for hair and beard. The spaced teeth move through knots without snagging; comb beards in the direction the hair grows. Keep one by the basin and one in a wash or gym bag, and let them dry if wet.'),
('deyga-acne-relief-combo', 'Deyga spirulina face pack and tea tree toner combo',
 'A Deyga pair for the face: a Spirulina & Matcha Face Pack powder with neem, moringa and aloe, and a Tea Tree Facial Toner of tea tree, mulethi and distilled water. Use the toner after cleansing and the pack once or twice a week. Patch test first.'),
('deyga-best-selling-face-care-kit', 'Deyga Best Selling Face Care Kit',
 'A Deyga duo for face and lips: the Charcoal Face Wash, a gel with activated charcoal and tea tree hydrosol, and the Beetroot Lip Balm Classic, a rosy-tinted shea and plant-oil balm. The balm contains almond oil and beeswax, so it is not vegan. Patch test first.'),
('daily-use-healthy-hair-combo-deygas-natural-hair-care-set-with-shampoo-conditioner-nourishing-and-strengthening-routine', 'Deyga Daily Use Healthy Hair Kit',
 'A Deyga wash set of Rice Water Shampoo and Soy Milk Conditioner, in a 50ml or 220ml size. The shampoo uses coconut- and corn-derived cleansers; the conditioner adds soybean extract, argan oil and panthenol. Condition mid-lengths to ends for two to three minutes, then rinse.'),
('deyga-foot-soak-powder-160g', 'Deyga Foot Soak Powder',
 'A 160g foot soak from Deyga made with sea salt, Himalayan pink salt, rose petals, tanner’s cassia, lemon and peppermint oil. Dissolve a couple of spoonfuls in a bowl of warm water and soak your feet for 10 to 15 minutes before a scrub. Not for broken skin.'),
('deyga-healthy-glow-kit', 'Deyga rose face pack and rose water toner kit',
 'A Deyga rose routine of two: a Rose & Mulethi face pack powder made from rose petals, liquorice root and oatmeal, and a Pure Rose Water Toner of rose and distilled water. Use the toner after cleansing; mix the pack with toner once or twice a week. Patch test first.'),
('deyga-mini-foot-spa-combo', 'Deyga Mini Foot Spa Combo',
 'A three-step home pedicure from Deyga: a salt foot soak with rose and peppermint, a sugar foot scrub with coconut oil, almond oil and shea butter, and a beeswax foot butter. Soak, scrub once or twice a week, then rub in the butter at night. Contains almond oil.'),
('deyga-natural-loose-setting-powder-15g', 'Deyga Natural Loose Setting Powder',
 'A 15g loose setting powder from Deyga made with arrowroot, aloe powder, corn starch, bentonite and kaolin clays, with vanilla essential oil. Dust a little over foundation or concealer with a fluffy brush or puff to set makeup and soften shine on the skin’s surface.'),
('deyga-neem-turmeric-bath-bar-100g', 'Deyga Neem & Turmeric Bath Bar',
 'A 100g handmade soap from Deyga with neem hydrosol and turmeric in a base of extra virgin coconut, olive, sunflower and castor oils with raw shea butter. Lather between wet hands, massage over damp skin and rinse well. Turmeric can tint pale towels, so rinse thoroughly.'),
('deyga-neem-seed-oil-30ml', 'Deyga Neem Seed Oil',
 'A 30ml bottle of a single ingredient: cold-pressed neem seed oil, which has a strong, earthy smell. It is usually mixed with a lighter carrier oil, such as coconut, before going on the scalp or skin. Patch test first, keep it away from the eyes, and wash hands after use.'),
('deyga-orange-almond-face-pack-powder-100g', 'Deyga Orange & Almond Face Pack Powder',
 'A 100g face pack powder from Deyga with just three ingredients: sun-dried orange pulp and zest, almond meal and turmeric. Mix a spoonful with water or rose water into a paste, smooth over clean skin avoiding the eyes, leave for 10 to 15 minutes and rinse. Contains almond.'),
('deyga-organic-loofah-for-body-exfoliation', 'Deyga Organic Loofah',
 'A natural plant-fibre loofah from Deyga for the shower or bath. Soak it in warm water until soft, add body wash, and move it over the body in light circles; avoid the face and broken skin. Rinse and hang it to dry after each use, and replace it regularly.'),
('deyga-rose-pink-clay-bath-bar-100g', 'Deyga Rose Pink Clay Bath Bar',
 'A 100g handmade soap from Deyga with rose hydrosol, pink kaolin clay and raw shea butter, in a base of extra virgin coconut, olive and castor oils. It gives a creamy lather for everyday use in the shower or bath. Keep it on a draining dish so it lasts.'),
('deyga-shea-saffron-bath-bar-100g', 'Deyga Shea Saffron Bath Bar',
 'A 100g handmade soap from Deyga made with saffron and raw shea butter in a base of extra virgin coconut, olive, sunflower and castor oils. A richer bar for dry and sensitive skin; follow with a body butter or lotion while skin is slightly damp.'),
('click-to-see-full-view-deyga-spinach-cucumber-bath-bar-100g', 'Deyga Spinach & Cucumber Bath Bar',
 'A green 100g handmade soap from Deyga with cucumber hydrosol, spirulina, matcha and raw shea butter, in a base of coconut, olive and castor oils. Its colour comes from the spirulina and matcha. A fresh daily wash for face or body; follow with a lotion.'),
('deyga-tangerine-cleansing-balm-for-makeup-removal-30g', 'Deyga Tangerine Cleansing Balm',
 'A 30g oil-based cleansing balm from Deyga with tangerine butter, citron, extra virgin coconut oil, almond oil and vitamin E. Massage over a dry face to dissolve makeup and sunscreen, add water to turn it milky, rinse, then follow with a face wash. Contains almond oil.'),
('deyga-under-eye-mask-15g', 'Deyga Under Eye Mask',
 'A 15g balm for the under-eye area from Deyga, made with kalonji, hemp seed, almond, carrot seed and rosehip seed oils set with beeswax. Pat a small amount around the eyes at night with your ring finger, keeping it out of the eyes. Contains almond oil and beeswax.'),
('deygas-soy-milk-conditioner-220-ml-vegan-protein-enriched-hair-conditioner-smooth-soft-frizz-free-hair', 'Deyga Soy Milk Conditioner',
 'A light everyday conditioner from Deyga in 50ml or 220ml, made with soybean extract, argan oil, panthenol and vitamin E. After shampooing, smooth it through mid-lengths and ends, leave for two to three minutes, comb through and rinse. Pairs with the Rice Water Shampoo.'),
('salvatore-ferragamo-tuscan-creations-bianco-di-carrara-eau-de-parfum-100ml', 'Ferragamo Tuscan Creations Bianco di Carrara',
 'A soft, powdery unisex eau de parfum in a 100ml spray: ambrette, bergamot and white pepper, then iris, heliotrope and violet, on white suede, tonka bean and amber. Calm rather than loud, it suits the office, quiet dinners and wear all year.'),
('salvatore-ferragamo-tuscan-creations-la-corte-eau-de-parfum-100ml', 'Ferragamo Tuscan Creations La Corte',
 'A creamy white floral eau de parfum for men and women in a 100ml spray: jasmine, almond milk, freesia and white lily, then more jasmine and lily, on white amber, cashmere wood and vanilla. It suits spring and summer, weddings and daytime occasions.'),
('salvatore-ferragamo-tuscan-creations-rinascimento-eau-de-parfum-100ml', 'Ferragamo Tuscan Creations Rinascimento',
 'A green floral eau de parfum for men and women in a 100ml spray: mandarin, basil and green pepper, then lily, tuberose and iris, on sandalwood, vetiver and a woody amber note. Fresh at first and powdery later, it suits the office, lunches and spring evenings.'),
('salvatore-ferragamo-tuscan-creations-vendemmia-eau-de-parfum-100ml', 'Ferragamo Tuscan Creations Vendemmia',
 'A fruity unisex eau de parfum in a 100ml spray: citrus, bergamot and peach, then mandarin, jasmine and fig, on ambrox, sandalwood and tonka bean. Ripe and cheerful, it suits summer days, garden parties and relaxed weekends into early autumn.'),
('salvatore-ferragamo-tuscan-creations-viola-essenziale-eau-de-parfum-100ml', 'Ferragamo Tuscan Creations Viola Essenziale',
 'A soft, powdery unisex eau de parfum in a 100ml spray: mimosa, peach and lychee, then iris, heliotrope and lily, on vetiver, patchouli and vanilla. Calm rather than loud, it suits the office, daytime plans and spring, with enough warmth for a quiet dinner.'),
('adi-guru-elegance-eau-de-parfum-100ml', 'Adi Guru Elegance Eau de Parfum',
 'A crisp, herbal unisex eau de parfum in a 100ml spray: lemon, bergamot, rosemary and cumin, then basil, petitgrain, carnation, jasmine and orris, on oakmoss, vetiver, sandalwood, amber and musk. Classic and clean-cut, it suits the office and cooler months.'),
('adi-guru-harmony-eau-de-parfum-100ml', 'Adi Guru Harmony Eau de Parfum',
 'A unisex eau de parfum in a 100ml spray that moves from fresh to sweet: lemon, mandarin and sea notes, then rosemary, thyme, white flowers and tonka bean, on vanilla, patchouli and amber. Bright enough for holidays, with enough vanilla for evenings.'),
('antonio-banderas-diavolo-eau-de-toilette-100ml-men-s-warm-spicy-woody-fragrance', 'Antonio Banderas Diavolo Eau de Toilette',
 'A warm, spicy eau de toilette for men in 100ml or 200ml: bergamot, mandarin and green notes, then pepper, geranium and patchouli, on leather, sandalwood and musk. Fresh at the start and darker later, it suits evenings, nights out and cooler weather.'),
('armaf-club-de-nuit-woman-eau-de-parfum-travel-set-2-x-12ml', 'Armaf Club de Nuit Woman Travel Set',
 'Two 12ml sprays of Armaf Club de Nuit Woman, a fruity floral eau de parfum: bergamot, grapefruit, peach and orange, then geranium, jasmine, litchi and rose, on musk, patchouli, vanilla and vetiver. One for a handbag, one for home or a weekend bag.'),
('armaf-miss-armaf-grandeur-eau-de-parfum-100ml', 'Armaf Miss Armaf Grandeur Eau de Parfum',
 'A rose and fruit eau de parfum for women in a 100ml spray: bergamot, rose and floral notes, then peach and fruity notes, on amber, musk and patchouli. More classic than sugary, it suits evenings, celebrations and cooler days, and soft daytime wear.'),
('armaf-miss-armaf-voce-viva-eau-de-parfum-100ml', 'Armaf Miss Armaf Voce Viva Eau de Parfum',
 'A white floral eau de parfum for women in a 100ml spray: mandarin, pear and pink pepper, then orange blossom, jasmine and heliotrope, on cedarwood, sandalwood and musk. Clean and smooth rather than sweet, it suits office days, relaxed evenings and spring.'),
('azzaro-chrome-legend-eau-de-toilette-125ml-men-s-fresh-aromatic-fragrance', 'Azzaro Chrome Legend Eau de Toilette 125ml',
 'A fresh, fruity eau de toilette for men in a 125ml spray: green apple, tea and bitter orange, then moss and tonka bean, on cedarwood and musk. Relaxed and uncomplicated, it suits the gym bag, the office and warm summer weekends. A 75ml size is also listed.'),
('balance-eau-de-parfum-centre-the-mind-restore-calm-100ml', 'anatomē Balance Eau de Parfum',
 'A soft, warm eau de parfum from anatomē in 10ml, 50ml or 100ml, made with botanically derived ingredients: damask rose and saffron, then amber and patchouli, with cypress, black spruce and Calabrian cedar. Spray on the wrists and neck, or lightly over clothes.'),
('bentley-for-men-azure-eau-de-toilette-100ml-men-s-fresh-aquatic-woody-fragrance', 'Bentley For Men Azure Eau de Toilette',
 'A fresh eau de toilette for men in a 100ml spray: bergamot, tangerine, pineapple and violet leaf, then lavender, tea, paprika and clary sage, on cashmere wood, tonka bean and a woody amber note. Juicy and clean, it suits daytime, the office and warmer weather.'),
('bentley-infinite-eau-de-toilette-100ml-men-s-fresh-woody-aromatic-fragrance', 'Bentley Infinite Eau de Toilette',
 'A fresh, aromatic eau de toilette for men in a 100ml spray: grapefruit, cedar leaf and cardamom, then lavender, geranium and vetiver, on patchouli, cedarwood and amber. A versatile everyday scent for the office, weekends away and smarter occasions.'),
('boucheron-patchouli-d-angkor-eau-de-parfum-125ml-luxury-unisex-woody-amber-fragrance', "Boucheron Patchouli d'Angkor Eau de Parfum",
 'An earthy unisex eau de parfum in a 125ml spray: bergamot, pear and jasmine, then patchouli and Bourbon pepper, on guaiac wood, musk and amber. The pear softens the start before the patchouli arrives. It suits the office in autumn and winter, and cool evenings.'),
('calvin-klein-defy-eau-de-parfum-10ml-miniature-men-s-fresh-woody-fragrance', 'Calvin Klein Defy Eau de Parfum 10ml',
 'A 10ml miniature of Calvin Klein Defy Eau de Parfum for men: mandarin and black pepper, then lavender and leather, on vetiver and amber. Fresh at first and warmer underneath, it works for daytime and the office, and fits a pocket or gym bag.'),
('calvin-klein-defy-parfum-10ml-miniature-men-s-warm-woody-fragrance', 'Calvin Klein Defy Parfum 10ml',
 'A 10ml miniature of Calvin Klein Defy Parfum, the deeper version of Defy for men: mandarin and pink pepper, then lavender and a suede accord, on vetiver, amber and woods. Smoother and warmer than the eau de parfum, it suits evenings and cooler weather.'),
('calvin-klein-eternity-aromatic-essence-parfum-intense-10ml-miniature-men-s-aromatic-woody-fragrance', 'Calvin Klein Eternity Aromatic Essence for Men 10ml',
 'A 10ml miniature of Eternity Aromatic Essence Parfum Intense for men: juniper berry and fresh aromatic notes, then lavender and a coconut accord, on cardamom, woods and amber. Crisp yet softly creamy, it is an easy way to try the scent or carry it when travelling.'),
('calvin-klein-eternity-aromatic-essence-parfum-intense-10ml-miniature-women-s-aromatic-floral-fragrance', 'Calvin Klein Eternity Aromatic Essence for Women 10ml',
 'A 10ml miniature of Eternity Aromatic Essence Parfum Intense for women: lavender and fresh aromatic notes, then a floral accord and coconut, on amber, woods and musk. Herbal at first and creamy later, it fits a handbag and is a simple way to try the scent.'),
('calvin-klein-eternity-eau-de-parfum-women-s-classic-floral-fragrance', 'Calvin Klein Eternity Eau de Parfum for Women',
 'A classic floral eau de parfum for women in 30ml or 100ml: freesia, mandarin, sage and citrus, then lily, carnation, violet, jasmine and rose, on sandalwood, amber, musk and patchouli. Clean and easy to like, it suits the office and weekend lunches all year.'),
('calvin-klein-eternity-parfum-10ml-miniature-men-s-warm-aromatic-fragrance', 'Calvin Klein Eternity Parfum for Men 10ml',
 'A 10ml miniature of Calvin Klein Eternity Parfum for men, a warmer take on Eternity: lavender and rum, then warm spices and aromatic notes, on vanilla, woods and amber. Cosy and gently sweet, it suits evenings, autumn and winter, and fits a jacket pocket.'),
('carolina-herrera-bad-boy-le-parfum-eau-de-parfum-10ml-men-s-woody-aromatic-fragrance', 'Carolina Herrera Bad Boy Le Parfum 10ml',
 'A 10ml spray of Carolina Herrera Bad Boy Le Parfum for men: grapefruit and hemp, then black pepper and geranium, on leather and vetiver. Sharp and citrusy at first, then smoky, it suits evenings, autumn and winter, and fits a pocket or wash bag. A 150ml size is also listed.'),
('charcoal-goatmilk-soap-bar-115g', 'Vilvah Charcoal Goat Milk Soap',
 'A 115g handmade soap from Vilvah that pairs activated charcoal with goat milk, so it is not vegan. Lather between wet hands, massage over the face or body avoiding the eyes, and rinse. Use morning or evening, follow with a moisturiser, and keep it on a draining dish.'),
('chloe-nomade-nuit-d-egypte-eau-de-parfum-50ml-women-s-warm-spicy-floral-fragrance', "Chloé Nomade Nuit d'Égypte Eau de Parfum",
 'A warm, spicy eau de parfum for women in a 50ml spray: myrrh, ginger, cinnamon, broom flower, cypriol and opopanax, then orange blossom, on vanilla. Dark and resinous rather than bright, it suits cooler evenings, dinners and the autumn and winter months.'),
('chloe-women-s-miniature-eau-de-parfum-gift-set-chloe-edp-20ml-nomade-edp-20ml', 'Chloé Eau de Parfum and Nomade 20ml Gift Set',
 'Two 20ml women’s eau de parfum sprays: Chloé, a rosy floral of peony, lychee, freesia, rose and magnolia on cedarwood and amber, and Nomade, a fruitier, woodier scent with mirabelle plum, freesia and oakmoss. A handbag-friendly way to try both.'),
('cucumber-curd-mint-soap-bar-115g', 'Vilvah Cucumber, Curd & Mint Soap',
 'A 115g handmade soap from Vilvah with cucumber juice, curd and mint leaves in olive, coconut, castor and rice bran oils, scented with spearmint, lemon and bergamot. It contains curd rather than goat milk, so it is not vegan. A refreshing bar for a morning shower.'),
('davidoff-champion-eau-de-toilette-90ml-men-s-fresh-woody-aromatic-fragrance', 'Davidoff Champion Eau de Toilette',
 'A fresh, sporty eau de toilette for men in a 90ml spray: lemon and bergamot, then clary sage and galbanum, on cedarwood and oakmoss. Crisp and uncomplicated, it suits weekday mornings, the gym bag and the office, with enough depth for cooler days.'),
('deyga-foot-scrub-100-g', 'Deyga Foot Scrub',
 'A 100g sugar scrub for feet from Deyga made with virgin coconut oil, almond oil and shea butter, coloured with spirulina and matcha. Massage over wet heels, soles and toes in slow circles, then rinse. Use once or twice a week, not on broken skin. Contains almond oil.'),
('energy-eau-de-parfum-enhance-endurance-sharpen-clarity-100ml', 'anatomē Energy Eau de Parfum',
 'A fresh, bright eau de parfum from anatomē in 10ml, 50ml or 100ml, made with botanically derived ingredients: Calabrian lemon and peppermint at the start, with neroli and tobacco leaf underneath. It suits daytime, work, travel and time outdoors.'),
('expression-eau-de-parfum-open-the-breath-support-expression-10ml', 'anatomē Expression Eau de Parfum Travel 10ml',
 'A 10ml unisex eau de parfum travel spray from anatomē, inspired by waterfalls and coastal landscapes for an open, airy feel. anatomē has not given us a full note list for this size, so message us if you want one. It slips easily into a wash bag or carry-on.'),
]

def main():
    rows = []
    for h, name, txt in QA:
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": BANNED.findall(txt),
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    assert len(rows) == 50 and len({r["handle"] for r in rows}) == 50
    json.dump(rows, open("docs/seo/quick_answers_2026-12-23c.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers, wave 13 (23 Dec 2026)", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-23c.md", "w").write("\n".join(md))
    print(len(rows), "notes;", min(r["words"] for r in rows), "-", max(r["words"] for r in rows), "words; flagged:",
          [(r["name"], r["flags"]) for r in rows if r["flags"]])
    print([(r["name"], r["words"]) for r in rows if not 35 <= r["words"] <= 50])

if __name__ == "__main__":
    main()

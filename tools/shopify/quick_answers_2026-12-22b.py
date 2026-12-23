"""Quick answers, tenth wave: the next 50 product pages without a note (user, 22 Dec 2026: 'Add quick answers to the
next 50 products'). Same picking as wave 9 (quick_answers_2026-12-22.py): in-stock, photographed products without a
note, ranked by Semrush UK volume (ranked sheet of 10 Nov, matched by title), skipping wave 9. Claim-named products
are named by type or contents only (no 'glow' / 'brightening' / sleep claims).

Usage: python3 tools/shopify/quick_answers_2026-12-22b.py -> docs/seo/quick_answers_2026-12-22b.{json,md}
"""
import json, re, sys
sys.path.insert(0, "tools/shopify")
from quick_answers_2026_12_19_common import BANNED  # noqa: E402

QA = [
('the-gift-of-good-sleep-somali-frankincense', 'anatomē The Gift of Good Sleep (Somali Frankincense)',
 'A bedtime gift set from anatomē with two full-size products in the same Somali Frankincense scent: a 50ml pillow spray to mist over your linen and a 30ml body oil for the wrists, neck and behind the ears. The scent is dry, airy and resinous.'),
('givenchy-amarige-eau-de-toilette-100ml-women-s-floral-fragrance', 'Givenchy Amarige Eau de Toilette',
 'A rich white floral eau de toilette for women: peach, plum and orange blossom, then gardenia, tuberose, jasmine and ylang-ylang, on sandalwood, amber and vanilla. It comes in a 100ml spray and suits celebrations, dinners and spring evenings, or a classic floral by day.'),
('ralph-lauren-polo-red-parfum-75ml', 'Ralph Lauren Polo Red Parfum',
 'A parfum for men in a 75ml bottle: bergamot, blood orange and pink pepper, then a herbal heart of orris, absinthe and lavender, on musk, cedar and opoponax. It is denser than the Polo Red eau de toilette and suits cooler days, smart events and evenings.'),
('michael-kors-pour-homme-eau-de-parfum-miniature-5ml', 'Michael Kors Pour Homme Eau de Parfum Miniature',
 'A 5ml miniature of an aromatic eau de parfum for men: bergamot, lavender and pink pepper, then sea notes, geranium and sage, on ambergris, vetiver and patchouli. A small, simple way to try the scent, and an easy stocking filler or washbag size.'),
('guerlain-oud-essentiel-eau-de-parfum-125ml-luxury-unisex-oud-woody-fragrance', 'Guerlain Oud Essentiel Eau de Parfum',
 'A deep unisex eau de parfum with oud at its heart: saffron and pelargonium open it, rose, oud and cedarwood follow, and leather, frankincense and guaiac wood form the base. It comes in a 125ml spray and suits evenings, weddings and the colder months.'),
('natural-luminosity-scrub', 'Highborn London Natural Luminosity Scrub',
 'A body scrub from Highborn London in a large 220ml glass jar. Massage a small handful over damp skin in circular movements, rinse with warm water, then follow with a body butter. Use it as a weekly step, and keep it away from broken or irritated skin.'),
('guerlain-habit-rouge-eau-de-parfum-100ml-luxury-men-s-amber-woody-fragrance', 'Guerlain Habit Rouge Eau de Parfum',
 'A classic eau de parfum for men in a 100ml spray: lemon, bergamot, orange and lime, then rose, patchouli and cinnamon, on leather, vanilla, amber, benzoin and labdanum. A polished amber woody scent for dinners, special occasions and autumn and winter evenings.'),
('armaf-club-de-nuit-intense-eau-de-parfum-105ml', 'Armaf Club de Nuit Intense Eau de Parfum 105ml',
 'This 105ml listing is the women\u2019s Club de Nuit Intense: a spiced rose eau de parfum with saffron and geranium, then nutmeg, pepper and violet, on patchouli, agarwood, vanilla and amber. A deep, warm evening floral for winter, weddings and parties.'),
('24k-gold-hydrating-face-mask', 'Swansura Selection 24K Gold Hydrating Face Mask',
 'A face mask from Swansura Selection with 24K gold, hyaluronic acid and polyglutamic acid, plus ceramides, shea butter and plant extracts such as centella and edelweiss. Apply to clean, dry skin as the pack directs, avoiding the eyes, then follow with a moisturiser. Patch test first.'),
('carolina-herrera-212-vip-men-eau-de-toilette-100ml-men-s-aromatic-woody-fragrance', 'Carolina Herrera 212 VIP Men Eau de Toilette',
 'A party-style eau de toilette for men in a 100ml spray: lime, passion fruit, pepper and ginger, then vodka, gin and mint notes, on amber, leather and woods. Zesty and cool at first, warmer as it settles, it suits nights out, weekends and summer evenings.'),
('carolina-herrera-bad-boy-extreme-eau-de-parfum-men-s-warm-spicy-amber-fragrance', 'Carolina Herrera Bad Boy Extreme Eau de Parfum',
 'A dark, sweet-spiced eau de parfum for men: ginger and bergamot, then cacao and vetiver, on patchouli and tonka bean. The 10ml spray is in stock (the 50ml and 100ml are sold out at the moment), and it suits evenings, dates and autumn and winter.'),
('dkny-be-tempted-eau-de-parfum-100ml-women-s-fruity-floral-gourmand-fragrance', 'DKNY Be Tempted Eau de Parfum',
 'A fruity, sweet eau de parfum for women in a 100ml spray: red berries, apple, lemon and a hint of liquorice, then rose, violet and orange blossom, on vanilla, patchouli and myrrh. Playful and warm, it suits nights out, parties and the run-up to Christmas.'),
('acqua-di-parma-sakura-edp-20ml-unisex', 'Acqua di Parma Sakura Eau de Parfum 20ml',
 'A light citrus floral eau de parfum for men and women, inspired by cherry blossom: bergamot, yellow mandarin and pink pepper, then cherry blossom and jasmine sambac, on a clean musk. The 20ml size suits a handbag or travel, or trying the scent first.'),
('vilvah-skin-radiance-large-kit', 'Vilvah Skin Radiance Large Kit',
 'A Vilvah face kit of three full products for a simple daily routine: the Milk Powder Face Wash to cleanse, Milk Drops serum, and Skin Finish Sunscreen SPF 50 PA+++ as the last morning step. Patch test each product before first use; ingredients are on the Ingredients tab.'),
('deyga-rose-glow-serum-30ml', 'Deyga rose face oil serum, 30ml',
 'A 30ml face oil from Deyga made with native rose and saffron (kumkuma) in coconut, pomegranate seed, rosehip seed, almond and jojoba oils, with a light rose and rosemary scent. Press two or three drops into clean skin at night or under moisturiser. Contains almond oil.'),
('deygas-rose-mulethi-skin-brightening-pack-100-g-natural-herbal-face-pack-for-radiant-even-skin', 'Deyga Rose & Mulethi face pack, 50 g',
 'A 50 g powder face pack from Deyga with three ingredients: rose petal powder, mulethi (liquorice root) and fine oatmeal. Mix a teaspoon with rose water or yoghurt, apply to clean skin avoiding the eyes, leave 15 to 20 minutes and rinse. Use once or twice a week.'),
('lancome-idole-nectar-eau-de-parfum-25ml-women-s-floral-gourmand-fragrance', 'Lancôme Idôle Nectar Eau de Parfum',
 'A sweet rose eau de parfum for women: fresh rose and Turkish rose, a toasty popcorn accord in the heart and a soft vanilla base. The 25ml spray fits a handbag and suits weekends, date nights and cooler days, or a small gift for a rose lover.'),
('estee-lauder-spellbound-eau-de-parfum-50ml-women-s-warm-spicy-floral-fragrance', 'Estée Lauder SpellBound Eau de Parfum',
 'A warm, spicy floral eau de parfum for women in a 50ml spray: rose, lily, citrus and cardamom, then jasmine, narcissus, carnation and tuberose, on amber, vanilla, sandalwood and vetiver. A classic statement scent for formal evenings, the theatre and winter occasions.'),
('issey-miyake-a-drop-dissey-eau-de-parfum-fraiche-90ml', "Issey Miyake A Drop d'Issey Eau de Parfum Fraîche",
 'A soft, airy floral eau de parfum for women in a 90ml spray: a rain accord opens it, lilac and Damask rose follow, and sandalwood and musk make a clean base. Built on water and flowers rather than sweetness, it suits spring, summer, the office and weekends.'),
('roberto-cavalli-uomo-parfum-100ml', 'Roberto Cavalli Uomo Parfum',
 'A woody parfum for men in a 100ml bottle: bergamot and citron, then black pepper, saffron and violet, on ambroxan, musk and woods. The citrus start makes it easy for work, while the spice and parfum strength suit evenings, dates and smart occasions.'),
('acqua-di-parma-colonia-pura-eau-de-cologne-20ml-unisex', 'Acqua di Parma Colonia Pura Eau de Cologne 20ml',
 'A fresh citrus eau de cologne for men and women: Italian bergamot, orange and petitgrain, then jasmine sambac, narcissus and coriander, on musk, cedarwood and patchouli. Light and easy for everyday wear, and the 20ml bottle suits a bag or travel.'),
('narciso-rodriguez-for-him-bleu-noir-eau-de-toilette-50ml', 'Narciso Rodriguez For Him Bleu Noir Eau de Toilette',
 'A dark, polished woody eau de toilette for men in a 50ml bottle: cardamom and nutmeg, then musk, on vetiver, cedarwood, ebony wood and amber. Tailored rather than sweet, it suits the office, evenings out and the cooler months.'),
('lattafa-yara-candy-eau-de-parfum-100ml', 'Lattafa Yara Candy Eau de Parfum',
 'A sweet, playful eau de parfum for women in a 100ml spray: green mandarin and black currant, then a strawberry fizz candy accord with gardenia, on vanilla syrup, musk, sandalwood and amber. Fun for casual days, parties and weekends, and a cheerful gift for a sweet-scent lover.'),
('sleep-oil-for-an-overactive-mind-somali-frankincense-anatome', 'anatomē Somali Frankincense Sleep Oil',
 'A body oil from anatomē made from a 16-ingredient essential oil blend built around Somali Frankincense, with a dry, airy scent of citrus over a peppery, resinous base. Apply a drop or two to the wrists, neck and behind the ears in the evening. Comes in 15ml or 30ml.'),
('cleanse-and-tone-pack', 'Highborn London Cleanse and Tone Pack',
 'A two-step set from Highborn London with a face cleanser and a face toner, the first two steps of a daily routine. Cleanse the face and neck, apply the toner with a cotton pad or your hands, then follow with serum and moisturiser, morning and night.'),
('narciso-rodriguez-pure-musc-for-her-eau-de-parfum-10ml', 'Narciso Rodriguez Pure Musc For Her Eau de Parfum 10ml',
 'A clean musk eau de parfum for women in a 10ml size: jasmine and orange blossom, then musk, on a soft cashmeran base. Gentle enough for every day and every season, it slips into a bag or travel kit and makes a thoughtful small gift.'),
('carolina-herrera-212-sexy-men-eau-de-toilette-100ml-men-s-warm-spicy-fragrance', 'Carolina Herrera 212 Sexy Men Eau de Toilette',
 'A warm, spicy eau de toilette for men in a 100ml spray: mandarin, bergamot and green notes, then cardamom and pepper, on vanilla, sandalwood, guaiac wood, musk and amber. Creamy and woody as it settles, it suits evenings, nights out and the cooler months.'),
('shiseido-zen-eau-de-parfum-100ml-women-s-floral-woody-fragrance', 'Shiseido Zen Eau de Parfum',
 'A floral woody eau de parfum for women in a 100ml spray, in the new packaging: grapefruit, bergamot and pineapple, then freesia, lotus, gardenia and lily of the valley, on patchouli, cedarwood, amber, musk and incense. It moves easily from day into evening.'),
('paco-rabanne-olympea-flora-eau-de-parfum-intense-80ml', 'Paco Rabanne Olympéa Flora Eau de Parfum Intense',
 'A fruity floral eau de parfum intense for women in an 80ml spray: black currant, sorbet and pink pepper, then rose and peony, on patchouli, cashmere wood, vanilla and a touch of salt. Romantic but not too sweet, it suits dates, evenings and special days.'),
('guess-seductive-red-eau-de-toilette-75ml', 'Guess Seductive Red Eau de Toilette',
 'A sweet, fruity floral eau de toilette for women in a 75ml spray: cherry, almond and pink pepper, then cherry blossom, violet and magnolia, on vanilla, tonka bean and sandalwood. Dessert-like and warm, it suits autumn and winter evenings, birthdays and festive nights.'),
('organic-age-defying-facial-oil', 'Highborn London Organic Facial Oil',
 'A 30ml face oil from Highborn London made with a blend of organic botanical oils, with a light texture that sinks in quickly. Warm a few drops between your fingertips and press into clean skin as the last evening step, or under moisturiser in the morning.'),
('signature-blue-100ml-edp', "Signature D'orient Signature Blue Eau de Parfum",
 'A fresh, woody eau de parfum in a 100ml bottle: citrus and marine notes open it, aromatic notes and soft spices follow, and amber, musk and woods make the base. Clean and easy, it suits everyday wear, from daytime at work into the evening.'),
('roberto-cavalli-paradiso-assoluto-eau-de-parfum-100ml', 'Roberto Cavalli Paradiso Assoluto Eau de Parfum',
 'A lush floral eau de parfum for women in a 100ml spray: wisteria, pink pepper and citrus, then wild jasmine, red lily and passionfruit, on vanilla, cashmeran, sandalwood and patchouli. A fuller floral for evenings, celebrations and spring and summer nights.'),
('al-haramain-l-aventure-intense-eau-de-parfum-100ml-men-s-fresh-woody-fragrance', "Al Haramain L'Aventure Intense Eau de Parfum",
 'A fresh woody eau de parfum for men in a 100ml spray: elemi, lemon and bergamot, then jasmine and lily of the valley, on patchouli, amber and musk. The citrus start suits daytime and warmer weather, while the warmer base works for an evening out.'),
('guess-girl-body-mist-250ml', 'Guess Girl Body Mist 250ml',
 'A fruity floral body mist for women in a 250ml spray: raspberry, melon and bergamot, then orchid, acacia and lily, on vanilla and sandalwood. Lighter than an eau de toilette, it can be sprayed over skin and clothes on warm days, holidays or after a shower.'),
('chloe-nomade-eau-de-parfum-gift-set-75ml-20ml-travel-spray-women-s-floral-chypre-fragrance-set', 'Chloé Nomade Eau de Parfum Gift Set',
 'A gift set of Chloé Nomade, a floral chypre eau de parfum for women: a 75ml full-size bottle and a 20ml travel spray of the same scent. Mirabelle plum, freesia and oakmoss give a soft, grown-up character that moves from the office to an evening out.'),
('guerlain-epices-exquises-eau-de-parfum-125ml-luxury-unisex-spicy-woody-fragrance', 'Guerlain Épices Exquises Eau de Parfum',
 'A spicy woody eau de parfum for men and women, inspired by cardamom coffee: cardamom, pink pepper and angelica, then black pepper and coffee, on sandalwood, oud and patchouli. It comes in a 125ml spray and suits autumn and winter, dinners and evenings.'),
('mugler-alien-goddess-supra-florale-eau-de-parfum', 'Mugler Alien Goddess Supra Florale Eau de Parfum',
 'A sunny floral eau de parfum for women with three notes: a cactus flower accord, jasmine grandiflorum and everlasting flower (immortelle). It comes in 10ml, 60ml and 90ml, all in stock, and suits warm days, weekends and summer evenings.'),
('chloe-rose-naturelle-intense-eau-de-parfum-50ml-women-s-floral-woody-fragrance', 'Chloé Rose Naturelle Intense Eau de Parfum',
 'A floral woody eau de parfum for women in a 50ml spray: bergamot and neroli, then rose and oakwood, on sandalwood and vanilla. Fresh and polished rather than sweet, it suits the office and spring mornings, and warms up enough for dinner or a weekend out.'),
('hollister-festival-vibes-for-him-eau-de-toilette-100ml-men-s-aromatic-fougere-fragrance', 'Hollister Festival Vibes for Him Eau de Toilette',
 'A fresh, upbeat eau de toilette for men in a 100ml spray: sea notes, pineapple and birch leaf, then ginger, bay leaf and green notes, on ambergris, oakmoss and tonka bean. Easy for warm days, holidays and casual weekends, and light enough for the gym bag.'),
('seven-phase-collection', 'Highborn London Seven Phase Collection',
 'A skincare set from Highborn London with seven products covering a full daily routine: cleansing, toning, face and neck care, eye care, a daytime step, lip care and night-time moisture. Follow the directions on each product, and patch test before first use.'),
('al-haramain-l-aventure-femme-eau-de-parfum-100ml-women-s-fruity-floral-fragrance', "Al Haramain L'Aventure Femme Eau de Parfum",
 'A fruity floral eau de parfum for women in a 100ml spray: bergamot, blackcurrant, pink berries and pineapple, then rose, freesia and cedarwood, on sandalwood, patchouli, musk and amber. Fun for parties and summer nights, with enough warmth for winter dinners.'),
('game-of-spades-royale-eau-de-parfum-100ml-long-lasting-luxury-perfume-for-men-women', 'Jo Milano Game of Spades Royale Eau de Parfum',
 'A unisex eau de parfum from the Jo Milano Game of Spades collection, in a 100ml bottle with gift-ready packaging. The brand describes it as fresh and woody with a warmer side; no detailed note list is published yet, so message us if you need one.'),
('dkny-be-delicious-orchard-street-eau-de-parfum-100ml-women-s-fruity-floral-fragrance', 'DKNY Be Delicious Orchard Street Eau de Parfum',
 'A fruity floral eau de parfum for women in a 100ml spray: apple, pink grapefruit and blackcurrant, then jasmine, rose and peony, on musk, cedarwood and amber. Bright and easy for everyday wear, work and lunch with friends, especially in spring and summer.'),
('lalique-lamour-eau-de-parfum-100ml', "Lalique L'Amour Eau de Parfum",
 'A white floral eau de parfum for women in a 100ml spray: bergamot, neroli and rosebuds, then gardenia, tuberose and jasmine, on musk, cedarwood and sandalwood. Romantic and clean, it suits weddings, evenings out and summer occasions, and is easy to wear by day too.'),
('guess-1981-indigo-body-mist-250ml', 'Guess 1981 Indigo Body Mist 250ml',
 'A cool, airy body mist for women in a 250ml spray: fig, sea notes and lilac, then iris, blue lotus and narcissus, on red wine, cedar and vetiver notes. Lighter than an eau de toilette, it suits spring and summer, holidays and relaxed daytime wear.'),
('chloe-nomade-jasmin-naturel-intense-eau-de-parfum-50ml-women-s-floral-woody-fragrance', 'Chloé Nomade Jasmin Naturel Intense Eau de Parfum',
 'A rich floral woody eau de parfum for women: mirabelle plum and date, then Egyptian jasmine, on vanilla, sandalwood and patchouli. A deeper, more floral take on Nomade, available in 50ml or 75ml, for evenings, celebrations and the cooler days.'),
('game-of-spades-rouge-eau-de-parfum-100ml-long-lasting-luxury-unisex-perfume-for-men-women', 'Jo Milano Game of Spades Rouge Eau de Parfum',
 'A unisex eau de parfum from the Jo Milano Game of Spades collection, made for men and women, in a 100ml bottle. Jo Milano has not given us a detailed note list for Rouge yet, so message us before buying if you want to know how it smells.'),
('lalique-satine-eau-de-parfum-100ml', 'Lalique Satine Eau de Parfum',
 'A creamy floral eau de parfum for women in a 100ml spray: jasmine, gardenia and heliotrope, then vanilla, tonka bean and pink peppercorn, on patchouli, sandalwood and vetiver. Comforting and a little dressed up, it suits evenings, date nights and colder months.'),
('dunhill-desire-black-eau-de-toilette-100ml-men-s-spicy-woody-fragrance', 'Dunhill Desire Black Eau de Toilette',
 'A spicy woody eau de toilette for men in a 100ml spray: black pepper, bergamot and grapefruit, then cypress, saffron and rose, on vetiver, olibanum (frankincense) and amber. Bright enough for work, warm enough for an evening out, and at home in autumn and winter.'),
]

def main():
    rows = []
    for h, name, txt in QA:
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": BANNED.findall(txt),
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    json.dump(rows, open("docs/seo/quick_answers_2026-12-22b.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers, wave 10 (22 Dec 2026)", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-22b.md", "w").write("\n".join(md))
    print(len(rows), "notes;", min(r["words"] for r in rows), "-", max(r["words"] for r in rows), "words; flagged:",
          [(r["name"], r["flags"]) for r in rows if r["flags"]])

if __name__ == "__main__":
    main()

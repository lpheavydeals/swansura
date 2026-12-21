"""Quick answers, seventh wave: the next 50 product pages by Search Console impressions (8 Dec export),
skipping pages that already carry a note, retired duplicates and sold-out / photo-less products (user, 20 Dec 2026:
'Add quick answers to the next 50 products'). Same rules as quick_answers_2026-12-19.py.

Usage: python3 tools/shopify/quick_answers_2026-12-20b.py -> docs/seo/quick_answers_2026-12-20b.{json,md}
"""
import json, re, sys
sys.path.insert(0, "tools/shopify")
from quick_answers_2026_12_19_common import BANNED  # noqa: E402

QA = [
('vilvah-face-brightening-kit-large', 'Vilvah Face Brightening Kit Large',
 'A two-step Vilvah kit: Milk Powder Face Wash, a powder that foams with water (rice complex, hyaluronic acid, papain), and the full-size 40ml Milk Drops Serum with rice milk extract, aloe and hyaluronic acid. Cleanse, then pat on two or three drops, morning and evening.'),
('elie-saab-nuit-noor-eau-de-parfum-90ml-women-s-amber-floral-fragrance', 'Elie Saab Nuit Noor',
 'A dark floral eau de parfum for women: black pepper and spices, then rose, jasmine and a thread of incense, on patchouli, amber, musk and woods. It comes in a 90ml spray and suits parties, evening dates and special occasions through autumn and winter.'),
('maison-alhambra-philos-pura-eau-de-parfum-100ml', 'Maison Alhambra Philos Pura',
 'A bright citrus eau de parfum for men and women: orange, bergamot and lemon, then fruity notes, on white musk, amber and Madagascar vanilla. It comes in a 100ml spray, an easy everyday choice for the office, warm weather and relaxed evenings.'),
('vilvah-herbal-shampoo-for-dandruff-control-500ml-natural-anti-dandruff-shampoo-with-neem-tea-tree-rosemary-black-pepper-paraben-sls-free-suitable-for-all-hair-types', 'Vilvah Herbal Shampoo',
 'A herbal shampoo with neem leaf extract, tea tree oil, rosemary floral water, black pepper seed oil and amla, with mild coconut-derived cleansers and panthenol. It comes in 200ml, 250ml and 500ml. Massage into wet scalp, rinse, then condition the lengths.'),
('scrub-and-glow-luminosity-set', 'Highborn London Scrub and Glow Luminosity Set',
 'A Highborn London set of two products for face and body, used one after the other: an exfoliating step, then a moisturising step. The listing does not name each item, so see the product photos or message us for the contents. A neat gift for Highborn fans.'),
('thomas-kosmala-star-chaser-eau-de-parfum-100ml', 'Thomas Kosmala Star Chaser',
 'A fresh-to-woody eau de parfum for men and women: green apple, neroli and sea notes, then dry wood and tonka bean, on sandalwood and labdanum. It comes in a 100ml spray and works at the office by day and at dinner, especially in spring and autumn.'),
('boucheron-rose-d-isparta-eau-de-parfum-125ml-luxury-unisex-rose-amber-fragrance', "Boucheron Rose d'Isparta",
 'A spiced rose eau de parfum for men and women: ginger, incense and ambrette, then Turkish rose, cinnamon and saffron, on amber, sandalwood, tonka bean and musk. It comes in a 125ml spray for evenings, celebrations and cold-weather days.'),
('burberry-my-burberry-black-parfum-50ml-women-s-rich-floral-amber-fragrance', 'Burberry My Burberry Black Parfum 50ml',
 'The darker, sweeter side of My Burberry, a parfum for women: jasmine, then peach nectar and candied rose, on amber and patchouli. It comes in a 50ml spray and suits evenings, colder weather and dressed-up occasions.'),
('anna-sui-sky-eau-de-toilette-30ml-women-s-fruity-floral-gourmand-fragrance', 'Anna Sui Sky',
 'A playful fruity floral eau de toilette for women: pear, bergamot and pink peppercorn, then lily of the valley, rose and lotus, on musk, vanilla and a popcorn accord. It comes in a 30ml spray for college, the office and weekend lunches in spring and summer.'),
('ariana-grande-thank-u-next-eau-de-parfum-100ml-women-s-fruity-floral-gourmand-fragrance', 'Ariana Grande Thank U, Next',
 'A sweet, fruity eau de parfum for women: white pear and wild raspberry, then coconut and pink rose, on macarons and musk. It comes in a 100ml spray and suits weekends, casual days and nights out with friends, all year round.'),
('armaf-hunter-eau-de-parfum-100ml-men-s-fresh-woody-aromatic-fragrance', 'Armaf Hunter',
 'A fresh woody eau de parfum for men: grapefruit, mandarin, rosemary and cardamom, then tuberose, olibanum and ylang-ylang, on cedarwood, vetiver and musk. It comes in a 100ml spray for the working week and evenings out, in any season.'),
('burberry-my-burberry-eau-de-parfum-90ml-women-s-floral-fragrance', 'Burberry My Burberry 90ml',
 'A dewy floral eau de parfum for women: sweet pea and bergamot, then geranium leaf, golden quince and freesia, on patchouli, damask and centifolia rose. It comes in a 90ml spray for everyday wear, from the working week to a garden party, in spring and milder months.'),
('classic-rose-goat-milk-soap-bar-125g', 'Vilvah Classic Rose Goat Milk Soap',
 'A 125g Vilvah soap bar for face and body, made with goat milk, rose petals, French pink clay, shea butter and rice bran oil, scented with rose and geranium essential oils. Lather in wet hands, wash and rinse. Contains goat milk, so it is not vegan.'),
('davidoff-indigo-eau-de-toilette-110ml-men-s-aromatic-fougere-fragrance', 'Davidoff Indigo',
 'A fresh aromatic eau de toilette for men with three clear notes: peppermint, then lavender, on sandalwood. It comes in a 110ml spray, a light, uncomplicated choice for spring and summer, the gym bag and the working week.'),
('dolce-gabbana-the-one-for-men-eau-de-parfum-intense-100ml-luxury-men-s-fragrance', 'Dolce & Gabbana The One for Men EDP Intense',
 'A deep, warm eau de parfum intense for men: neroli, cardamom and cypress, then cashmeran, benzoin and clary sage, on leather, labdanum and patchouli. It comes in a 100ml spray for cold weather, dinners, events and smart occasions.'),
('dunhill-signature-collection-agar-wood-eau-de-parfum-100ml-men-s-woody-spicy-fragrance', 'Dunhill Signature Collection Agar Wood',
 'An oud eau de parfum for men: pink pepper, ginger and bergamot, then agarwood (oud), saffron and black iris, on tobacco and suede. It comes in a 100ml spray for evenings, colder weather and occasions you have dressed up for.'),
('ecstasy-extrait-de-parfum-100ml-luxury-unisex-niche-perfume', 'Tiziana Terenzi Ecstasy',
 'A smoky, resinous extrait de parfum for men and women: pine, spruce and a stone powder note, then incense, patchouli and rose, on sandalwood, amber, tonka bean, labdanum and musk. It comes in a 100ml spray for cold days and evening events.'),
('elie-saab-le-parfum-eau-de-parfum-50ml-women-s-floral-amber-fragrance', 'Elie Saab Le Parfum 50ml',
 'A white floral eau de parfum for women: orange blossom, then two kinds of jasmine, on cedarwood, patchouli, honey and rose. It comes in a 50ml spray and suits daytime, the office, weddings and spring days, with enough warmth for the evening.'),
('elie-saab-le-parfum-lumiere-eau-de-parfum-gift-set-90ml-10ml-body-lotion-75ml-women-s-fragrance-set', 'Elie Saab Le Parfum Lumière Gift Set',
 'A women’s gift set with Le Parfum Lumière eau de parfum 90ml, a 10ml travel spray and a 75ml body lotion. The scent: mandarin, orange blossom and ylang-ylang, then jasmine and tuberose, on patchouli, amber and musk. Suits evenings and celebrations.'),
('expression-eau-de-parfum-open-the-breath-support-expression-100ml', 'anatomē Expression',
 'A fresh, oceanic eau de parfum from anatomē: sea salt, sea moss and cedarwood, then cypress, camphor and hinoki for a clean, woody depth. It comes in 10ml, 50ml and 100ml sprays and is easy to wear every day.'),
('franck-olivier-bella-in-paris-women-eau-de-parfum-75ml', 'Franck Olivier Bella In Paris',
 'A fruity floral eau de parfum for women: peach, pear and orange, then Turkish rose, magnolia and iris, on sandalwood, cedarwood and musk. It comes in a 75ml spray for daytime, the office and spring or summer, and smart enough for an evening out.'),
('franck-olivier-pure-addiction-eau-de-parfum-100ml', 'Franck Olivier Pure Addiction',
 'A warm amber and woody eau de parfum for men and women: orange, then saffron, marigold and jasmine, on white amber, praline, moss and white cedar. It comes in a 100ml spray for autumn and winter, evenings out and smarter occasions.'),
('gucci-flora-gorgeous-gardenia-eau-de-parfum-50ml-women-s-floral-fragrance', 'Gucci Flora Gorgeous Gardenia',
 'A bright white floral eau de parfum for women: pear blossom, white gardenia and jasmine grandiflorum, softened by a brown sugar accord. It comes in a 50ml spray and suits sunny days, brunch and the office alike.'),
('gucci-intense-oud-eau-de-parfum-90ml-luxury-unisex-oud-fragrance', 'Gucci Intense Oud',
 'A deep, smoky eau de parfum for men and women: black pepper and olibanum, then amber woods, sandalwood and cedarwood, on leather, patchouli, gurjun balsam and an oud accord. It comes in a 90ml spray for evenings and winter.'),
('guess-1981-los-angeles-body-mist-250ml', 'Guess 1981 Los Angeles Body Mist',
 'A sweet fruity floral body mist for women: red currant, mandarin and pear, then peony, jasmine and orange blossom, on vanilla, praline and musk. It comes in a 250ml spray for skin and clothes, lighter than an eau de toilette, for weekends and evenings out.'),
('moschino-i-love-love-eau-de-toilette-miniature-4-9ml', 'Moschino I Love Love Miniature',
 'A 4.9ml miniature of a bright citrus eau de toilette for women: grapefruit, orange, lemon and red currant, then sugar cane, lily of the valley, tea rose and cinnamon, on musk, cedar and thanaka wood. A handbag or stocking-filler size for sunny days.'),
('narciso-rodriguez-narciso-cristal-eau-de-parfum-10ml', 'Narciso Rodriguez Narciso Cristal 10ml',
 'A clean floral eau de parfum for women in a 10ml spray: freesia, orange blossom and bergamot, then rose, jasmine and musk, on cashmeran, cedar, benzoin and amber. A handbag and travel size for spring and summer days, the office and evenings.'),
('rasasi-hawas-elixir-eau-de-parfum-100ml', 'Rasasi Hawas Elixir',
 'A herbal and sweet eau de parfum for men: mugwort, bergamot and mint, then dark chocolate, lavender and benzoin, on vanilla, tonka bean and white musk. It comes in a 100ml spray for cooler months, evenings out and special occasions.'),
('s-t-dupont-pure-bloom-eau-de-parfum-100ml-women-s-floral-fruity-fragrance', 'S.T. Dupont Pure Bloom',
 'A fruity floral eau de parfum for women: fruity accords and citrus, then rose and jasmine, on musk, amber and woods. It comes in a 100ml spray, fresh and easy to wear for daytime in spring and summer as well as dinners out.'),
('the-woods-collection-sunrise-eau-de-parfum-100ml', 'The Woods Collection Sunrise',
 'A bright citrus eau de parfum for men and women: citrus and aromatic accords, then soft florals and smooth woods, on amber, musk and creamy woods. It comes in a 100ml spray, a clean, easy choice for mornings, the office and warmer days.'),
('trussardi-pure-jasmine-lifestyle-mini-gift-set-eau-de-parfum-60ml-10ml-7ml', 'Trussardi Pure Jasmine Lifestyle Set',
 'A women’s set of Trussardi Pure Jasmine eau de parfum: a 60ml bottle plus 10ml and 7ml miniatures. The scent: bergamot, pistachio and neroli, then jasmine and champaca, on vanilla, sandalwood and patchouli. Good as a gift or for travel.'),
('vera-wang-embrace-green-tea-and-pear-blossom-eau-de-toilette-30ml', 'Vera Wang Embrace Green Tea and Pear Blossom',
 'A light floral eau de toilette for women: pear blossom, green tea and bergamot, then freesia, orange blossom and peony, on sandalwood, cedar and musk. It comes in a 30ml spray for the office, weekends and warmer weather.'),
('vilvah-face-brightening-kit-milk-powder-face-wash-milk-drops-brightening-serum-duo-milky-cleanse-radiance-boost-evens-skin-tone-fades-dark-spots', 'Vilvah Face Brightening Kit',
 'A two-step Vilvah duo: Milk Powder Face Wash, a powder that foams with water (rice powder, oat flour, papain), and Milk Drops Serum, a light gel with aloe vera, hyaluronic acid and rice milk extract. Cleanse, pat on the serum, then moisturise.'),
('vilvah-neem-wood-comb-fine-wide-tooth-eco-friendly-anti-static-anti-frizz-anti-breakage-gentle-detangling-comb-for-all-hair-types-handcrafted-from-100-herbal-indian-neem-wood-set-of-2', 'Vilvah Neem Wood Comb (Fine & Wide Tooth)',
 'A set of two neem wood combs from Vilvah, each with a wide-tooth side for working through knots and a fine-tooth side for smoothing and parting. Comb from the ends up to the roots, then wipe clean and let it dry.'),
('al-haramain-amber-oud-extreme-gold-edition-extrait-de-parfum-luxury-unisex-fruity-amber-fragrance', 'Al Haramain Amber Oud Extreme Gold',
 'A sweet, fruity extrait de parfum for men and women: bergamot and green notes, then melon, pineapple and amber, on vanilla, musk and woody notes. It comes in 60ml and 100ml sprays for evenings, celebrations and colder months.'),
('dunhill-signature-collection-valensole-lavender-eau-de-parfum-100ml-men-s-aromatic-fougere-fragrance', 'Dunhill Signature Collection Valensole Lavender',
 'A lavender eau de parfum for men in the aromatic fougère style: lavender and fresh aromatic notes, then herbs and spices, on amber, woods and musk. It comes in a 100ml spray for warm days, after the gym or a relaxed summer dinner.'),
('elie-saab-la-collection-des-essences-no-1-rose-eau-de-parfum-100ml-luxury-unisex-rose-fragrance', 'Elie Saab No. 1 Rose',
 'A rose eau de parfum for men and women from Elie Saab La Collection des Essences: rose and soft floral accords, on amber, woods and musk. It comes in a 100ml spray and suits daytime, the office and spring weddings, with a warm base for the evening.'),
('hair-care-set-deygas-rice-water-shampoo-soy-milk-conditioner-hair-growth-oil-set-for-strong-smooth-frizz-tamed-hair', 'Deyga Hair Care Kit',
 'A Deyga wash-day kit in 50ml or 220ml sizes: Rice Water Shampoo, Soy Milk Conditioner (soy, argan oil, panthenol) and Deyga Hair Growth Oil (coconut, almond and castor oils with amla and hibiscus). Oil before washing, then shampoo and condition.'),
('hemel-dorado-eau-de-parfum-100ml-luxury-unisex-leather-amber-fragrance', 'Hemel Dorado',
 'A spiced leather eau de parfum for men and women: saffron and pink pepper, then leather, rose petal and winter jasmine, on musk, sandalwood, cedarwood, vetiver and white amber. It comes in a 100ml spray for evenings, dinners and cooler months.'),
('hugo-boss-boss-the-scent-eau-de-toilette-100ml-tester-men-s-warm-spicy-fragrance', 'Hugo Boss BOSS The Scent Tester',
 'A warm, spicy eau de toilette for men, sold as a 100ml tester: ginger, mandarin and bergamot, then maninka fruit and lavender, on leather. It suits evenings, dinners and cooler months, and is easy enough for the office too.'),
('lalique-amethyst-eau-de-parfum-100ml', 'Lalique Amethyst',
 'A berry floral eau de parfum for women: blackcurrant, blackberry, blueberry, mulberry and strawberry, then peony, rose, ylang-ylang and pepper, on musk, woods and Bourbon vanilla. It comes in a 100ml spray for autumn evenings and the festive season.'),
('mugler-angel-elixir-eau-de-parfum-refillable-star', 'Mugler Angel Elixir',
 'A warm floral eau de parfum for women in the refillable star bottle: pink pepper, then ylang-ylang, orange blossom, jasmine and sandalwood, on Bourbon vanilla and amber. It comes in 50ml and 100ml for autumn and winter evenings and special occasions.'),
('natural-by-woods-dawn-eau-de-parfum-with-travel-atomiser-100ml-5ml', 'Natural By Woods Dawn',
 'A unisex eau de parfum with a short note list: pear, then jasmine and amber, on patchouli. It comes as a 100ml bottle with a 5ml travel atomiser for your bag, an easy everyday scent for work, weekends and autumn days.'),
('order-eau-de-parfum-clarify-the-mind-expand-thought-100ml', 'anatomē Order',
 'A clean, minimal eau de parfum that anatomē describes as a blank canvas: clean top and heart notes over warm base notes, quiet and close to the skin. It comes in 10ml, 50ml and 100ml, easy to wear on its own every day.'),
('salvatore-ferragamo-tuscan-creations-terra-rossa-eau-de-parfum-100ml', 'Ferragamo Tuscan Creations Terra Rossa',
 'An earthy eau de parfum for men and women from Ferragamo Tuscan Creations: bergamot, bitter orange and rose, then cypress, labdanum and patchouli, on amber and tonka bean. It comes in a 100ml spray for autumn, cooler evenings and smart occasions.'),
('signature-sapphire-eau-de-parfum-100ml-15ml-funnel-unisex', 'Signature Sapphire',
 'A fresh citrus and woody eau de parfum for men and women: citrus and fresh fruity notes, then soft florals and amber, on musk, vanilla and creamy woods. The set holds a 100ml bottle, a 15ml travel bottle and a funnel, for everyday wear.'),
('fumeri-peach-unisex-eau-de-parfum-100ml', 'Fumeri Peach',
 'A soft peach eau de parfum for men and women: peach, citrus and red fruits, then white florals and soft woods, on vanilla, amber and musk. It comes in a 100ml spray, sweet but easy to wear, for daytime and relaxed evenings.'),
('salvatore-ferragamo-signorina-eau-de-toilette-100ml', 'Salvatore Ferragamo Signorina EDT',
 'A soft, milky floral eau de toilette for women: lychee and grapefruit, then rice and rose, on milk mousse and cashmeran. It comes in a 100ml spray, light enough for daytime, the office and spring or summer.'),
('salvatore-ferragamo-signorina-ribelle-eau-de-parfum', 'Salvatore Ferragamo Signorina Ribelle',
 'A sweet, creamy floral eau de parfum for women: pink pepper and mandarin, then frangipani and ylang-ylang, on an ice cream accord, coconut milk and vanilla. It comes in 10ml, 20ml and 100ml for nights out, parties and cooler evenings.'),
('versace-eros-pour-femme-eau-de-parfum-100ml', 'Versace Eros Pour Femme EDP',
 'A bright citrus floral eau de parfum for women: Sicilian lemon, Calabrian bergamot and pomegranate, then lemon flower, jasmine sambac and peony, on sandalwood, amber and musk. It comes in a 100ml spray for spring and summer days, weddings and dinners.'),

]

def main():
    rows = []
    for h, name, txt in QA:
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": BANNED.findall(txt),
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    json.dump(rows, open("docs/seo/quick_answers_2026-12-20b.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers, wave 7 (20 Dec 2026)", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-20b.md", "w").write("\n".join(md))
    print(len(rows), "notes;", min(r["words"] for r in rows), "-", max(r["words"] for r in rows), "words; flagged:",
          [(r["name"], r["flags"]) for r in rows if r["flags"]])

if __name__ == "__main__":
    main()

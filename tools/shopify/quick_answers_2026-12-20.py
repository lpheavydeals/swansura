"""Quick answers, sixth wave: the next 50 product pages by Search Console impressions (8 Dec export),
skipping pages that already carry a note, retired duplicates and sold-out / photo-less products (user, 20 Dec 2026:
'Add quick answers to the next 50 products'). Same rules as quick_answers_2026-12-19.py.

Usage: python3 tools/shopify/quick_answers_2026-12-20.py -> docs/seo/quick_answers_2026-12-20.{json,md}
"""
import json, re, sys
sys.path.insert(0, "tools/shopify")
from quick_answers_2026_12_19_common import BANNED  # noqa: E402

QA = [
('caput-mundi-extrait-de-parfum-100ml-luxury-unisex-oud-perfume', 'Tiziana Terenzi Caput Mundi',
 'A rich rose and oud extrait de parfum for men and women: Bulgarian rose, iris and lily of the valley, then saffron, Indian oud, patchouli and sandalwood, on ambergris, Cambodian oud and cashmere wood. It comes in a 100ml spray for evenings and colder months.'),
('signature-discovery-set-10x10ml', 'Signature Discovery Set 10 x 10ml',
 "A set of ten 10ml sprays from Signature D’orient, covering fresh and citrus scents, woody and musky blends, and soft floral and amber ones. The set does not name each scent, so message us for the line-up. Good for travel or for trying the range."),
('signature-musk-eau-de-parfum-100ml-15ml-funnel-unisex', 'Signature Musk',
 'A clean white musk eau de parfum for men and women: fresh, airy notes, then white musk and soft florals, on creamy woods, amber and musk. The set holds a 100ml bottle, a 15ml travel bottle and a funnel to fill it, for everyday wear.'),
('unlimited-passion-eau-de-parfum-100ml', 'Unlimited Passion',
 'A white floral eau de parfum for women: tuberose and green tomato leaf, then jasmine, ylang-ylang and a touch of vanilla, on earthy patchouli and oakmoss. It comes in a 100ml spray and suits evenings, dinners, cooler months and spring days.'),
('strawberry-lip-scrub-16g-deygas-natural-exfoliating-lip-care-avocado-almond-oils-shea-butter-and-vitamin-e-hydrates-softens-smooths-lips', 'Deyga Strawberry Lip Scrub',
 'A 16g sugar lip scrub with avocado oil, almond oil, shea butter and vitamin E, scented with strawberry essential oil. Rub a pea-sized amount over dry lips for about 30 seconds, two or three times a week, then wipe off and follow with a balm.'),
('foot-butter-40-g-deygas-deep-moisture-butter-for-dry-cracked-heels-rough-feet', 'Deyga Foot Butter',
 'A 40g foot balm of virgin coconut oil, olive oil and beeswax with vitamin E and a soft vanilla scent. Massage it into clean, dry heels, soles and toes, ideally after a bath or foot scrub; at night, cotton socks on top give a richer finish.'),
('jo-milano-blind-bid-p-100-ml-unisex', 'Jo Milano Blind Bid',
 'A unisex Jo Milano perfume in a 100ml spray, described by the brand as fresh, spicy and woody. Jo Milano has not given us a full note list, so message us if you would like more detail before you buy. It suits men and women alike.'),
('ralph-lauren-polo-red-eau-de-toilette-refillable-125ml', 'Ralph Lauren Polo Red EDT',
 'A fruity, spicy eau de toilette for men: cranberry, grapefruit and Italian lemon, then saffron and sage, on amber, coffee and woods. It comes in a 125ml refillable bottle, light enough for daytime and weekends, with autumn evenings in mind too.'),
('franck-olivier-black-touch-eau-de-toilette-deodorant-gift-set-100ml-250ml', 'Franck Olivier Black Touch Gift Set',
 'A gift set with Black Touch eau de toilette 100ml and a 250ml deodorant spray, for men and women: cardamom, spices, bergamot and grapefruit, then orange blossom, jasmine and magnolia, on vetiver, patchouli, musk, vanilla and cedar.'),
('vilvah-natural-lemon-lip-balm-10g-deep-hydration-pigmentation-reduction-with-shea-butter-avocado-oil-vitamin-e', 'Vilvah Natural Lemon Lip Balm',
 'A 10g lip balm of organic shea butter, avocado oil and almond oil set with unrefined beeswax and scented with lemon essential oil. Smooth it over dry lips through the day and before bed. It contains beeswax and almond oil, so it is not vegan.'),
('guess-ibiza-radiant-shimmer-body-mist-250ml', 'Guess Ibiza Radiant Shimmer',
 'A fruity floral body mist for women with a light shimmer: citrus, litsea cubeba and cherry, then jasmine, honeysuckle and white flowers, on vanilla, sandalwood and musk. It comes in a 250ml spray for holidays, beach days and summer evenings.'),
('maison-alhambra-jean-lowe-matiere-eau-de-parfum-100ml', 'Maison Alhambra Jean Lowe Matière',
 'A fruity floral eau de parfum with a dark base, for men and women: blackcurrant syrup and watery notes, then rose, cyclamen, narcissus and jasmine, on oud, patchouli, incense and benzoin. It comes in a 100ml spray for evenings and colder months.'),
('vilvah-cream-conditioner-250ml', 'Vilvah Cream Conditioner 250ml',
 'A 250ml rinse-out conditioner with tucuma butter, hydrolysed pea protein, aloe vera and broccoli seed oil, lightly scented with citrus and rosemary oils. Work it through the mid-lengths and ends after shampooing, leave two to three minutes, then rinse.'),
('guess-seductive-homme-red-eau-de-toilette-100ml', 'Guess Seductive Homme Red',
 'A warm, spicy eau de toilette for men: cinnamon, lemon zest and fig, then kumquat, orange blossom and geranium, on vanilla, amber and sandalwood. It comes in a 100ml spray and suits autumn, winter, date nights and the run-up to Christmas.'),
('acqua-di-parma-rosa-nobile-edp-20ml-for-women', 'Acqua di Parma Rosa Nobile 20ml',
 'A rose eau de parfum for women in a 20ml size: bergamot, mandarin and pepper, then Italian rose, lily of the valley, peony and violet, on ambergris and Virginia cedarwood. Handy for a handbag or travel, or for trying the scent before a larger bottle.'),
('dolce-gabbana-k-eau-de-parfum-gift-set-50ml-5ml-men-s-fragrance-set', 'Dolce & Gabbana K Gift Set',
 'A gift set with K eau de parfum 50ml and a 5ml miniature, for men: blood orange, Sicilian lemon and juniper, then clary sage, lavender and fig, on cedarwood, vetiver and patchouli. Bright enough for the office, with a woody base for evenings.'),
('dolce-gabbana-the-one-for-men-eau-de-parfum-100ml-luxury-men-s-fragrance', 'Dolce & Gabbana The One for Men EDP',
 'A warm, spicy eau de parfum for men: grapefruit, coriander and basil, then cardamom, ginger and orange blossom, on tobacco, amber and cedarwood. It comes in a 100ml spray and suits cooler days, evenings and a smart day at work.'),
('gucci-women-s-miniature-perfume-set-4x5ml-bloom-edp-flora-gorgeous-gardenia-edp', 'Gucci Women’s Miniature Set 4 x 5ml',
 'A women’s set of four 5ml eau de parfum minis: two Gucci Bloom (jasmine bud, tuberose, Rangoon creeper) and two Flora Gorgeous Gardenia (pear blossom, red berries, gardenia, brown sugar, patchouli). A ready gift, or a way to try both scents.'),
('mugler-les-exceptions-wonder-bouquet-eau-de-parfum-80ml', 'Mugler Wonder Bouquet',
 'A rich floral eau de parfum for men and women from Mugler Les Exceptions: shiso, orange and tangerine, then brioche, jasmine sambac, tuberose and rose, on beeswax, hazelnut, vanilla and cashmeran. It comes in an 80ml spray for evenings and celebrations.'),
('armaf-club-de-nuit-precieux-extrait-de-parfum-55ml', 'Armaf Club de Nuit Precieux',
 'A sweet amber woody extrait de parfum for men and women: pineapple, caramel, pear and pink pepper, then oakmoss, white wood, jasmine and anise, on ambergris, vanilla, leather, cedar and white musk. It comes in a 55ml spray for evenings and cooler months.'),
('franck-olivier-giorgia-limperatrice-deodorant-spray-250ml', "Franck Olivier Giorgia L'Imperatrice Deodorant",
 'A 250ml deodorant spray for men and women with a juicy floral scent: pomegranate, yuzu and bergamot, then peony, magnolia and lotus, on musk, amber and mahogany. Spray it lightly over the body after washing; it suits spring and summer days.'),
('game-of-spades-boston-eau-de-parfum-100ml-men', 'Game of Spades Boston',
 'An eau de parfum for men from Jo Milano’s Game of Spades collection, in the matte black bottle with a teal spade: a fresh citrus top, a spicy heart and a woody amber base. No detailed note list is published yet. 100ml spray.'),
('game-of-spades-emerald-edp-100ml-long-lasting-luxury-unisex-perfume-for-men-women', 'Game of Spades Emerald',
 'A unisex eau de parfum from Jo Milano’s Game of Spades collection that balances a fresh side with a deeper one, for the working week and evenings out. Jo Milano has not published a note list, so message us for more detail. 100ml spray.'),
('al-haramain-l-aventure-eau-de-parfum-100ml-men-s-fresh-woody-fragrance', "Al Haramain L'Aventure",
 'A fresh, woody eau de parfum for men: lemon, bergamot and elemi, then jasmine, lily of the valley and woody notes, on patchouli, amber and musk. It comes in a 100ml spray, clean rather than loud, for work, weekends, travel and warm weather.'),
('elie-saab-le-parfum-eau-de-parfum-intense-90ml-women-s-floral-amber-fragrance', 'Elie Saab Le Parfum Intense',
 'A warmer, deeper version of Elie Saab Le Parfum for women: orange blossom, then ylang-ylang and rose, on honey, amber and patchouli. It comes in a 90ml spray and suits evenings, dinners, special occasions and the colder months.'),
('franck-olivier-bella-women-eau-de-parfum-deodorant-gift-set-75ml-250ml', 'Franck Olivier Bella Women Gift Set',
 'A gift set with Bella Women eau de parfum 75ml and a 250ml deodorant, for women: lemon, lychee and raspberry, then lily and rose, on ambergris, vetiver, cedar and musk. A fruity floral for daytime, work and warmer months; a ready birthday or Christmas gift.'),
('franck-olivier-red-addict-collection-privee-le-parfum-100ml', 'Franck Olivier Red Addict',
 'A warm, nutty amber parfum for men and women: orange, marigold and bitter almond, then jasmine and saffron, on white amber, praline, oakmoss and cashmere wood. It comes in a 100ml spray and suits autumn and winter nights, dinners and the festive season.'),
('deyga-pure-rose-water-toner-100-ml', 'Deyga Pure Rose Water Toner',
 'A 100ml alcohol-free face mist with just two ingredients: distilled rose (Rosa centifolia) and water. Spritz it over face and neck after cleansing, morning and evening, then apply serum and moisturiser while the skin still feels damp.'),
('calvin-klein-defy-parfum-men-s-warm-woody-fragrance', 'Calvin Klein Defy Parfum',
 'The parfum version of Calvin Klein Defy for men: mandarin and pink pepper, then lavender and a suede accord, on vetiver, amber and woods. It comes in a 200ml spray and suits evenings, autumn, winter and smart occasions as well as everyday wear.'),
('gucci-bloom-eau-de-toilette-10ml-miniature-women-s-floral-perfume', 'Gucci Bloom EDT 10ml',
 'A lighter eau de toilette version of Gucci Bloom for women, in a 10ml miniature: neroli, bergamot and mandarin, then jasmine, tuberose and Rangoon creeper, on musk and sandalwood. Easy for daytime and the office, and sized for a handbag.'),
('franck-olivier-excellence-deodorant-spray-250ml', 'Franck Olivier Excellence Deodorant',
 'A 250ml deodorant spray for men and women with a soft, creamy scent: blackcurrant, coconut and mandarin, then iris, rose and sandalwood, on vanilla, musk and amber. Mist it over the body after a shower; it feels cosy in autumn and winter.'),
('franck-olivier-green-deodorant-spray-250ml', 'Franck Olivier Green Deodorant',
 'A 250ml deodorant spray for men and women with a crisp green scent: lemon, mandarin, bergamot and pink pepper, then melon, galbanum, sage and vetiver, on oakmoss, musk and amber. It suits warm weather, sport and the working day.'),
('hermes-un-jardin-en-mediterranee-eau-de-toilette-15ml-miniature-unisex-fragrance', 'Hermès Un Jardin en Méditerranée 15ml',
 'A fresh fig eau de toilette for men and women from the Hermès Jardins collection, in a 15ml miniature: fig and citrus notes with soft florals over a woody base. Handy for travel or a gift, and an easy way to try the scent.'),
('franck-olivier-passion-extreme-women-eau-de-parfum-75ml', 'Franck Olivier Passion Extreme Women',
 'A fruity floral eau de parfum for women with a balsamic base: blackcurrant, peach and bergamot, then freesia, magnolia, lily of the valley and Turkish rose, on musk, vanilla, sandalwood, vetiver and Peru balsam. It comes in a 75ml spray for evenings and cooler months.'),
('natural-by-woods-sun-eau-de-parfum-with-travel-atomiser-100ml-5ml', 'Natural By Woods Sun',
 'A citrus and incense eau de parfum for men and women: citrus, orange and ginger, then cedarwood, olibanum and rose, on amber, spices and vanilla. You get a 100ml bottle and a 5ml travel atomiser, for daytime, the office and autumn evenings.'),
('korloff-paris-discovery-set-eau-de-parfum-3x10ml', 'Korloff Discovery Set 3 x 10ml',
 'A women’s set of three 10ml eau de parfum sprays from Korloff: Miss (fresh and fruity), Lady (floral) and Korlove (soft and warm). The brand gives a mood for each rather than a note list. Good for trying the house, for travel or as a small gift.'),
('maison-alhambra-love-spark-eau-de-parfum-80ml', 'Maison Alhambra Love Spark',
 'A fruity, musky eau de parfum for men and women: cherry and ginger, then jasmine sambac, on musk, pink pepper and ambrettolide. It comes in an 80ml spray, playful and clean rather than heavy, for daytime, spring, summer and casual evenings.'),
('mancera-black-noir-eau-de-parfum-120ml-luxury-unisex-oud-tobacco-fragrance', 'Mancera Black Noir',
 'A dark, smoky eau de parfum for men and women: pink pepper, black pepper and lavender, then Cambodian oud, tobacco leaves, patchouli and tiare, on tonka bean, vanilla, grey amber and vetiver. It comes in a 120ml spray for cool evenings, dinners and nights out.'),
('thomas-kosmala-no-12-oud-douze-eau-de-parfum-100ml', 'Thomas Kosmala No. 12 Oud Douze',
 'A warm oud eau de parfum for men and women: saffron flower and rose, then sandalwood, cashmere, amber and patchouli leaf, on oud, vanilla and musk. It comes in a 100ml spray and suits evenings, autumn, winter, weddings and dinners.'),
('versace-man-eau-fraiche-eau-de-toilette-miniature-5ml', 'Versace Man Eau Fraîche 5ml',
 'A crisp citrus eau de toilette for men in a 5ml miniature: white lemon, rosewood and star fruit, then tarragon, cedar leaves and clary sage, on musk, amber and sycamore wood. Made for hot days and holidays, and small enough for a pocket.'),
('vilvah-mango-shake-lip-balm-10g', 'Vilvah Mango Shake Lip Balm',
 'A 10g tinted lip balm with Alphonso mango pulp extract, mango butter, coconut milk, olive squalane, shea butter and sweet almond oil. It leaves a reddish-orange tint with a glazed finish; add a second coat for more colour. Contains almond oil.'),
('jean-paul-gaultier-scandal-gold-eau-de-parfum-80ml-luxury-women-s-chypre-fragrance', 'Jean Paul Gaultier Scandal Gold',
 'A rich honey and spice eau de parfum for women: honey, saffron and cardamom, then cypriol, jasmine sambac and rose, on leather, patchouli and sandalwood. It comes in an 80ml spray and suits dinners, celebrations and the colder months.'),
('game-of-spades-jackpot-eau-de-parfum-100ml', 'Game of Spades Jackpot',
 'A unisex eau de parfum from Jo Milano’s Game of Spades collection, in the polished gold bottle with a black spade: a citrus top, a floral and spicy heart and a woody amber base. No detailed note list is published yet. 100ml spray.'),
('signature-le-femme-gold-100ml-edp-spray', 'Signature Le Femme Gold',
 'A fruity floral eau de parfum for women from Signature D’orient: fruity accords and soft citrus, then white florals, on amber, vanilla and musk. It comes in a 100ml spray, warm and sweet, for evenings, dinners and cooler months.'),
('deyga-2-hyaluronic-acid-serum-20ml', 'Deyga 2% Hyaluronic Acid Serum',
 'A 20ml water-based serum with sodium hyaluronate (hyaluronic acid), glycerine, panthenol, aloe and centella asiatica, with no added fragrance. Press a few drops into damp skin after cleansing, morning and evening, then follow with moisturiser.'),
('thomas-kosmala-no-1-a-never-ending-love-eau-de-parfum-100ml', 'Thomas Kosmala No. 1 A Never Ending Love',
 'A rose eau de parfum for men and women: white rose and bergamot, then white flowers, orange blossom and musk, on dry amber, white patchouli and rose absolute. It comes in a 100ml spray, clean and polished, for weddings, dinners and spring days.'),
('vilvah-neem-wood-comb-with-handle-eco-friendly-anti-frizz-anti-static-detangling-for-healthy-hair-all-hair-types-gentle-scalp-care-set-of-2', 'Vilvah Neem Wood Comb',
 'A set of two handcrafted neem wood combs with handles from Vilvah. Wood is a plastic-free choice for everyday combing; work through the ends first, then up to the roots, on dry or damp hair. Wipe clean and let it dry after use.'),
('deyga-premature-greying-hair-oil-100ml', 'Deyga Premature Greying Hair Oil',
 'Deyga Premature Greying Hair Oil is a 100ml blend of virgin coconut oil with amla, bakuchi, bhringaraj, haritaki, liquorice, bibhitaki, henna and moringa. Massage a little into the scalp and lengths before washing, then shampoo it out.'),
('energy-eau-de-parfum-travel-10ml', 'anatomē Energy Travel 10ml',
 'A bright citrus and soft blossom eau de parfum for men and women from anatomē, in a 10ml travel spray. It is light and airy rather than sweet, for mornings, warm weather and weekends outdoors, and small enough for a gym bag or pocket.'),
('attar-collection-crystal-love-eau-de-parfum-for-men-100ml', 'Attar Collection Crystal Love for Men',
 'A citrus to sweet and spicy eau de parfum for men: bergamot, Moroccan orange and citrus, then cinnamon, rose and an ice cream accord, on ambergris, patchouli and leather. It comes in a 100ml spray for evenings, dates and autumn or winter nights.'),
]

def main():
    rows = []
    for h, name, txt in QA:
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": BANNED.findall(txt),
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    json.dump(rows, open("docs/seo/quick_answers_2026-12-20.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers, wave 6 (20 Dec 2026)", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-20.md", "w").write("\n".join(md))
    print(len(rows), "notes;", min(r["words"] for r in rows), "-", max(r["words"] for r in rows), "words; flagged:",
          [(r["name"], r["flags"]) for r in rows if r["flags"]])

if __name__ == "__main__":
    main()

"""Answer-first 'Quick answer' notes for the top 48 products (user, 19 Dec 2026, SEO list point 6).

Picked from paid orders 20 Oct–18 Dec 2026 (incl. ChatGPT / Google / Bing landings) and the product pages
with the most impressions in the GSC export of 8 Dec (docs/seo/gsc_performance_7d_2026-12-08.xlsx);
sold-out products left out (Jimmy Choo 5x4.5ml set, Maison de Milan Valiant).
Facts only from each product's stored description, custom.sw notes and variants (Admin read 19 Dec 2026).
No prices, no longevity / projection, no skin-effect claims.

The note goes at the very top of the product description as
<p class="sw-qa"><strong>Quick answer:</strong> …</p>

Usage: python3 tools/shopify/quick_answers_2026-12-19.py  -> docs/seo/quick_answers_2026-12-19.{json,md}
"""
import json, re

QA = [
# --- fragrance, from orders ---
("mercedes-benz-club-black-eau-de-parfum-100ml", "Mercedes-Benz Club Black Eau de Parfum 100ml",
 "A warm, smoky-sweet eau de parfum for men: bergamot first, then incense and jasmine, settling on vanilla, benzoin and woods. It comes in a 100ml spray and suits evenings, colder months and nights out."),
("al-haramain-amber-oud-gold-edition-eau-de-parfum-luxury-unisex-fruity-amber-fragrance", "Al Haramain Amber Oud Gold Edition",
 "A sweet, fruity amber eau de parfum for men and women: melon and pineapple over amber, with vanilla and musk underneath. Choose 60ml, 100ml or 200ml. It is rich, so it suits evenings, parties and cooler weather."),
("al-haramain-amber-oud-ruby-edition-eau-de-parfum-luxury-unisex-amber-floral-fragrance", "Al Haramain Amber Oud Ruby Edition",
 "A spiced amber floral for men and women: saffron and bitter almond open it, jasmine and cedarwood follow, and ambergris and musk finish it. It comes in 100ml, 120ml and 200ml, and suits evenings, special occasions and autumn and winter."),
("al-haramain-amber-oud-tobacco-edition-eau-de-parfum-60ml-luxury-unisex-spicy-tobacco-fragrance", "Al Haramain Amber Oud Tobacco Edition 60ml",
 "A spicy, sweet tobacco eau de parfum for men and women, with cinnamon, pepper and ginger over vanilla, cacao and tonka. It comes in a 60ml spray and is made for cold evenings and festive gatherings."),
("al-haramain-amber-oud-eau-de-parfum-60ml-luxury-unisex-amber-woody-fragrance", "Al Haramain Amber Oud 60ml",
 "The original Amber Oud is a warm, sweet eau de parfum for men and women: bergamot, then melon, pineapple and amber, then vanilla, musk and woods. It comes in a 60ml spray and suits cool evenings and celebrations."),
("al-haramain-amber-oud-carbon-edition-eau-de-parfum-men-s-fresh-woody-fragrance", "Al Haramain Amber Oud Carbon Edition",
 "A fresh, herbal eau de parfum for men: lavender, rosemary and bergamot, then sage and cedarwood, with vetiver, moss and a little amber at the base. Choose 60ml, 100ml or 200ml. It is an easy everyday and office scent from spring to autumn."),
("chopard-oud-malaki-eau-de-parfum-80ml-luxury-men-s-oud-fragrance", "Chopard Oud Malaki 80ml",
 "A rich oud eau de parfum for men: grapefruit and lavender open it, tobacco, spice and leather follow, and oud, ambergris and dark woods form the base. It comes in an 80ml spray and suits autumn, winter and formal evenings."),
("chopard-amber-malaki-eau-de-parfum-80ml-luxury-unisex-amber-fragrance", "Chopard Amber Malaki 80ml",
 "A warm amber and incense eau de parfum for men and women: orange blossom and frankincense, then amber and papyrus, with labdanum and Bourbon vanilla underneath. It comes in an 80ml spray and suits colder months, dinners and the festive season."),
("natural-by-woods-dusk-eau-de-parfum-with-travel-atomiser-100ml-5ml", "Natural By Woods Dusk",
 "A woody eau de parfum for men and women with a peppery start: bergamot and pink pepper, then patchouli and cedarwood, then amber, vetiver and musk. You get a 100ml bottle plus a 5ml travel atomiser. It suits autumn and winter, after work and evening plans."),
("product-title-dkny-women-s-miniature-eau-de-parfum-set-4x7ml-be-delicious-golden-delicious-be-extra-delicious-be-100-delicious", "DKNY Women's Miniature Set 4x7ml",
 "Four 7ml DKNY eaux de parfum for women in one box: Be Delicious, Golden Delicious, Be Extra Delicious and Be 100% Delicious, 28ml in total. They range from green apple and cucumber to pear, caramel and pistachio, so it works as a gift, for travel or to find a favourite."),
("dolce-gabbana-men-s-miniature-fragrance-set-devotion-k-edt-k-edp-the-one-light-blue-pour-homme", "Dolce & Gabbana Men's Miniature Set",
 "Five Dolce & Gabbana men's scents in travel sizes: Devotion, K Eau de Toilette, K Eau de Parfum and The One (5ml each) plus Light Blue Pour Homme (4.5ml). Light Blue and K are the fresher picks for day; Devotion and The One are warmer for evenings. A good gift for someone who likes to rotate scents."),
("dolce-gabbana-women-s-miniature-fragrance-set-devotion-q-blue-jasmine-the-one-light-blue", "Dolce & Gabbana Women's Miniature Set",
 "Five Dolce & Gabbana women's perfumes in small sizes: Devotion, Q, Blue Jasmine and The One (5ml each) plus Light Blue (4.5ml). Light Blue and Blue Jasmine are bright and summery; Devotion and The One are warmer, with vanilla and amber. It fits in a handbag and makes an easy gift."),
("carolina-herrera-bad-boy-le-parfum-eau-de-parfum-150ml-men-s-woody-aromatic-fragrance", "Carolina Herrera Bad Boy Le Parfum 150ml",
 "A spicy, leathery eau de parfum for men: grapefruit and hemp, then black pepper and geranium, with leather and vetiver at the base. This is the large 150ml bottle, for someone who wears it most days; a 10ml size is also listed. It suits cool nights, dinners and smarter events."),
("thomas-kosmala-no-10-desire-du-coeur-eau-de-parfum-100ml", "Thomas Kosmala No. 10 Desire du Coeur",
 "A sweet, fruity floral eau de parfum for men and women, with vanilla from top to base, blackcurrant, peach, coconut, rose and jasmine. It comes in a 100ml spray and suits autumn and winter, date nights and celebrations."),
("salvatore-ferragamo-tuscan-creations-arte-orafa-eau-de-parfum-100ml", "Ferragamo Tuscan Creations Arte Orafa",
 "A warm woody eau de parfum for men and women from Ferragamo's Tuscan Creations: bergamot, lemon and cardamom, then raspberry, orange blossom and olibanum, with oud, opoponax and vetiver at the base. It comes in a 100ml spray and suits evenings and special occasions."),
("mercedes-benz-intense-eau-de-toilette-120ml", "Mercedes-Benz Intense 120ml",
 "A woody aromatic eau de toilette for men: citrus and violet leaf, then pepper, nutmeg and galbanum, drying down to vetiver, cedar and patchouli. It comes in a 120ml spray and works for the office, meetings and evenings through most of the year."),
("dunhill-signature-collection-moroccan-amber-eau-de-parfum-100ml-men-s-amber-spicy-fragrance", "Dunhill Moroccan Amber",
 "A warm, spicy amber eau de parfum for men: citrus and spices, then amber and resins, with woods and musk underneath. It comes in a 100ml spray and is a cold-weather scent for evenings and the festive season."),
("dunhill-signature-collection-nordic-fougere-eau-de-parfum-100ml-men-s-aromatic-woody-fragrance", "Dunhill Nordic Fougère",
 "A clean lavender and herb eau de parfum for men, in the classic fougère style, with woods, musk and a little amber at the base. It comes in a 100ml spray and is an easy everyday choice for work and weekends most of the year."),
("dunhill-signature-collection-amalfi-citrus-eau-de-parfum-100ml-men-s-citrus-aromatic-fragrance", "Dunhill Amalfi Citrus",
 "A bright citrus eau de parfum for men: lemon, bergamot and mandarin, then rosemary and green notes, with vetiver, cedarwood and musk at the base. It comes in a 100ml spray and is made for warm days, holidays and the office."),
("dunhill-signature-collection-indian-sandalwood-eau-de-parfum-100ml-men-s-woody-spicy-fragrance", "Dunhill Indian Sandalwood",
 "A soft, creamy sandalwood eau de parfum for men with a lightly spiced start and amber, musk and resins at the base. It comes in a 100ml spray and suits cooler days, work and quiet evenings, for anyone who prefers woods to citrus."),
("maison-alhambra-pacific-blue-porto-neroli-eau-de-parfum-80ml", "Maison Alhambra Pacific Blue (Porto Neroli)",
 "A fresh citrus and orange blossom eau de parfum for men and women: bergamot, mandarin and lemon with lavender and rosemary, then neroli and jasmine, on a soft amber base. It comes in an 80ml spray and suits warm days, holidays and the office."),
("lalique-perles-eau-de-parfum-100ml", "Lalique Perles 100ml",
 "A powdery rose eau de parfum for women: Bulgarian rose and orris, a peppery patchouli heart, and cashmere wood and tonka at the base. It comes in a 100ml spray and works at the office, at lunch or in the evening, especially in autumn and winter."),
("attar-collection-crystal-love-eau-de-parfum-for-women-100ml", "Attar Collection Crystal Love for Women",
 "A sweet, gourmand eau de parfum for women: fruits and rose, then milk chocolate, nutmeg and white musk, with Bourbon vanilla and tonka at the base. It comes in a 100ml spray and suits chilly days, evening plans and the festive season."),
("versace-eros-eau-de-toilette-200ml", "Versace Eros Eau de Toilette 200ml",
 "A fresh-and-sweet eau de toilette for men: mint, lemon and candied apple, then geranium and clary sage, with cedarwood, vetiver and vanilla at the base. This is the large 200ml bottle for everyday wear; it suits nights out and dates and is light enough for the day."),
("fomo-envy-le-parfum-100ml", "Fomo Envy le Parfum",
 "A warm amber and wood parfum for men and women with a peppery citrus start: grapefruit, black pepper and clove, then sandalwood, cedar and carnation, then amber, labdanum, tonka and vanilla. It comes in a 100ml spray and suits cooler months, evenings out and dinners."),
("acqua-di-parma-blu-mediterraneo-discovery-set-3x12ml", "Acqua di Parma Blu Mediterraneo Discovery Set",
 "Three Acqua di Parma Blu Mediterraneo scents for men and women in 12ml travel sizes: Mirto di Panarea (woody aromatic), Arancia di Capri (citrus) and Fico di Amalfi (fruity floral). It is a good way to try the line, to travel with or to give as a gift."),
("acqua-di-parma-zafferano-edp-20ml-unisex", "Acqua di Parma Zafferano EDP 20ml",
 "A saffron eau de parfum for men and women: bergamot, bitter orange and coriander, then saffron with jasmine, rose and orange blossom, on tonka, vanilla and woods. The 20ml size fits a bag, suits travel and lets you try it before a bigger bottle."),
("franck-olivier-parisian-oud-collection-privee-le-parfum-100ml", "Franck Olivier Parisian Oud",
 "A rose and oud parfum for men and women: spiced rose, then oud wood and incense, softened by a honeyed accord, amber woods and musk. It comes in a 100ml spray, suits evenings, winter weekends and special occasions, and is an easy first oud."),
("arabiyat-prestige-nyla-eau-de-parfum-80ml", "Arabiyat Prestige Nyla",
 "A fruity floral eau de parfum for women: coconut, peach and mandarin, then tiare, jasmine and rose, on white musk and patchouli. It comes in an 80ml spray and suits warm weather, holidays, daytime and the office."),
("arabiyat-prestige-nyla-vani-elle-eau-de-parfum-80ml", "Arabiyat Prestige Nyla Vani-elle",
 "A sweet vanilla eau de parfum for women: vanilla bean and jasmine, then caramel and amber, then vanilla, tonka and musk. It comes in an 80ml spray and suits autumn and winter, evenings in and relaxed weekends. For a fruitier style, see Nyla."),
("gucci-bloom-eau-de-parfum-gift-set-100ml-10ml-body-lotion-100ml-women-s-fragrance-set", "Gucci Bloom Gift Set",
 "A white floral gift set for women: Gucci Bloom Eau de Parfum 100ml, a 10ml travel spray and a 100ml body lotion. Bloom is built around jasmine, tuberose and Rangoon Creeper. It is ready to give, and the lotion lets you layer the same scent."),
("tiziana-terenzi-casanova-anniversary-extrait-de-parfum-100ml-unisex-luxury-niche-perfume", "Tiziana Terenzi Casanova Anniversary",
 "A rich amber and woody extrait de parfum for men and women: powdery notes, fig leaf and bergamot, then myrrh, leather and cardamom, then musk, amber, tonka and oakmoss. It comes in a 100ml spray; an extrait is the most concentrated style, so keep it for evenings, celebrations and colder months."),
("mugler-alien-man-eau-de-toilette-body-shampoo-travel-set-100ml-50ml", "Mugler Alien Man Travel Set",
 "A men's set with Alien Man Eau de Toilette 100ml (refillable) and a 50ml body shampoo. Alien Man moves from herbs and citrus to leather and pepper, then white amber and vanilla. It suits autumn and winter evenings and makes a ready-made gift."),
# --- fragrance, from Search Console impressions ---
("game-of-spades-full-house-eau-de-parfum-100ml-long-lasting-luxury-unisex-perfume-for-men-women", "Game of Spades Full House",
 "Game of Spades Full House is a unisex eau de parfum from Jo Milano in a 100ml bottle, listed in our amber family. We do not have a published note list for it yet, so message us if you would like to know more before you buy."),
("game-of-spades-wildcard-eau-de-parfum-100ml-long-lasting-luxury-unisex-perfume-woody-amber-vanilla-fragrance-for-men-women", "Game of Spades Wildcard",
 "A unisex eau de parfum from Jo Milano: bergamot and coriander, then apple, ambroxan and vanilla, with tonka, ambergris and woods at the base. It comes in a 100ml spray and suits evenings, nights out and cooler weather."),
("burberry-women-s-miniature-perfume-set-4x5ml-her-london-dream-her-edt-her-edp", "Burberry Her Miniature Set 4x5ml",
 "Four 5ml Burberry Her minis for women: Her London Dream Eau de Parfum, Her Eau de Toilette and two Her Eau de Parfum, 20ml in total. The scents run from lemon, ginger and rose to red berries and blackcurrant. A good gift, or a way to try the Her line."),
("franck-olivier-ambre-gold-collection-privee-le-parfum-100ml", "Franck Olivier Ambre Gold",
 "A warm amber parfum for men and women: bergamot, lemon and coconut, then rose, orange blossom and sandalwood, with amber, musk and vanilla at the base. It comes in a 100ml spray and suits evenings, dinners and colder months."),
("maison-alhambra-pink-velvet-rose-petals-eau-de-parfum-80ml", "Maison Alhambra Pink Velvet (Rose Petals)",
 "A spiced rose eau de parfum for men and women: Sichuan pepper and turmeric, then three roses, on patchouli and tonka. It comes in an 80ml spray and suits autumn, dinners and special occasions, for anyone who wants rose with more spice than sugar."),
("inaaya-nawaal-eau-de-parfum-100ml", "Inaaya Nawaal",
 "A spiced, fruity eau de parfum for men and women: cardamom and pink pepper, then pineapple and sage, with vanilla and amber at the base. It comes in a 100ml spray and is easy to wear to the office or on a day out, in any season."),
("unlimited-attitude-eau-de-parfum-100ml", "Unlimited Attitude",
 "A fresh citrus and lavender eau de parfum for men and women: citrus and bergamot, then lavender and jasmine, with musk and cedarwood at the base. It comes in a 100ml spray and is an easy everyday scent for work and spring or summer."),
("fomo-fraglovers-tea-extrait-de-parfum-100ml", "Fomo Fraglover's Tea",
 "A tea-led extrait de parfum for men and women: tea, bergamot and cardamom, then fig, jasmine and osmanthus, with tobacco, tonka and sandalwood at the base. It comes in a 100ml spray and suits autumn afternoons, weekends and relaxed dinners."),
("paco-rabanne-mens-miniature-set-phantom-invictus-1-million-elixir-1-million-4-x-5ml", "Paco Rabanne Men's Miniature Set 4x5ml",
 "Four Paco Rabanne men's minis in one box: Phantom, Invictus, 1 Million Elixir and 1 Million, 5ml each. Invictus is the fresh one, Phantom is lavender and lemon, and the two 1 Million scents are warmer and sweeter. A good gift for someone who has not chosen a favourite yet."),
# --- skincare, from orders ---
("vilvah-milk-mud-mask-50ml-de-tan-brightening-face-mask-with-oat-milk-saffron-kaolin-clay-natural-tan-removal-oil-control-radiant-glow-for-all-skin-types", "Vilvah Milk Mud Mask 50ml",
 "A creamy kaolin clay face mask with oat milk, saffron and liquorice root extracts, with no added fragrance. Apply a thin layer once or twice a week, leave it for about 10 minutes and rinse before it dries. It comes in a 50ml tube; patch test before first use."),
("vilvah-store-milk-powder-face-wash-50g-brightening-powder-to-foam-cleanser-with-rice-complex-hyaluronic-acid-papain-for-normal-to-oily-skin-fragrance-talc-free", "Vilvah Milk Powder Face Wash 50g",
 "A powder face wash that turns into a soft foam with a little water, made with rice powder, rice milk extract, hyaluronic acid and papain. It is fragrance-free and talc-free, suits oily skin and can be used morning and evening. The 50g pot needs about half a teaspoon per wash."),
("beetroot-lip-balm-stick-natural-tinted-balm-for-dry-lips-100-organic-ingredients-plant-based-cruelty-free-5-5-g", "Deyga Beetroot Lip Balm Stick 5.5g",
 "A twist-up tinted lip balm with a sheer rosy colour from beetroot extract, made with shea butter and almond, avocado and jojoba oils. It is a 5.5g stick, sold singly or as a pack of 2, and contains beeswax. It has the same formula as the Classic pot."),
("deygas-beetroot-lip-balm-classic-10-g-100-natural-no-harsh-chemicals", "Deyga Beetroot Lip Balm Classic 10g",
 "A tinted lip balm in a 10g pot, with a sheer pink tint from beetroot extract and almond, avocado and jojoba oils with shea butter. It is sold singly or as a pack of 2 and contains beeswax. For a twist-up version of the same formula, see the 5.5g stick."),
("vilvah-am-pm-serum-kit", "Vilvah AM PM Serum Kit",
 "Two Vilvah face serums for a morning and evening routine: Milk Drops, a light water-based serum with aloe, hyaluronic acid and rice milk extract for the morning, and a creamier evening serum with bakuchiol, ceramides, niacinamide and squalane. Patch test both before first use."),
("shiseido-complete-cleansing-microfoam-180ml-gentle-foaming-face-cleanser", "Shiseido Complete Cleansing Microfoam 180ml",
 "A cream-to-foam face cleanser from Shiseido that whips into a fine, dense foam and rinses off lightly. It is gentle enough for a morning and evening wash and comes in a 180ml tube; a pea-sized amount is enough each time."),
]

BANNED = re.compile(r"long[- ]lasting|all day|hours|projection|sillage|best|perfect|luxur|£|\bheal|brighten|anti-|acne|repair|wrinkle|dark spot|pigment|tan\b|glow|clinically|guarantee", re.I)

def main():
    rows = []
    for h, name, txt in QA:
        bad = BANNED.findall(txt)
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": bad,
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    json.dump(rows, open("docs/seo/quick_answers_2026-12-19.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers – draft for review (19 Dec 2026)", "",
          "Goes at the top of each product description as **Quick answer:** … . Facts only from each product's own notes, sizes and description. No prices, no longevity, no skin claims.", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-19.md", "w").write("\n".join(md))
    print(len(rows), "notes;", "words", min(r["words"] for r in rows), "-", max(r["words"] for r in rows),
          "; flagged:", [(r["name"], r["flags"]) for r in rows if r["flags"]])

if __name__ == "__main__":
    main()

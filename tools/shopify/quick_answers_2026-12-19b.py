"""Quick answers, second wave: the next 50 product pages by Search Console impressions (8 Dec export),
skipping the first 48, retired duplicates and sold-out / photo-less products (user, 19 Dec 2026:
'Add quick answers to the next 50 products'). Same rules as quick_answers_2026-12-19.py.

Usage: python3 tools/shopify/quick_answers_2026-12-19b.py -> docs/seo/quick_answers_2026-12-19b.{json,md}
"""
import json, re, sys
sys.path.insert(0, "tools/shopify")
from quick_answers_2026_12_19_common import BANNED  # noqa: E402

QA = [
("game-of-spades-rouge-extrait-de-parfum-100ml", "Game of Spades Rouge Extrait de Parfum",
 "Game of Spades Rouge is an extrait de parfum for men and women from Jo Milano's Game of Spades collection, in a 100ml spray. We do not have a published note list for it yet, so message us if you would like to know more before you buy."),
("vilvah-night-repair-kit-better-ageing-serum-under-eye-cream-targets-fine-lines-wrinkles-dark-circles-natural-bakuchiol-peptides-bamboo-extract-goji-berry", "Vilvah Night Repair Kit",
 "Two Vilvah products for an evening routine: a face serum with bakuchiol, hyaluronic acid, ceramides and niacinamide, and an under eye cream with shea butter, bamboo and goji berry extracts. Neither has added synthetic fragrance. Patch test both before first use."),
("botanical-balm", "anatomē Botanical Balm 50ml",
 "A cleansing balm for the face from anatomē: massage it onto dry skin to melt make-up, then remove with a warm, damp cloth and rinse. It is the first step of an evening routine and comes in a 50ml size."),
("maison-alhambra-rose-seduction-vip-pour-femme-eau-de-parfum-100ml", "Maison Alhambra Rose Seduction VIP Pour Femme",
 "A fruity rose eau de parfum for women: champagne rosé, pink pepper and fruit, then rose and peach blossom, on musk, amber and cedarwood. It comes in a 100ml spray and suits daytime plans, dinners out and celebrations."),
("escada-magnetic-dream-eau-de-parfum-75ml-women-s-fruity-floral-fragrance", "Escada Magnetic Dream 75ml",
 "A fruity floral eau de parfum for women: blackcurrant, pear and mandarin, then peony, magnolia and jasmine, on vanilla, musk and sandalwood. It comes in a 75ml spray and is an easy everyday choice for brunch, shopping or the office."),
("maison-alhambra-narissa-ambre-eau-de-parfum-100ml", "Maison Alhambra Narissa Ambre",
 "A warm floral eau de parfum for women: frangipani and ylang-ylang, then amber and musk, on cashmeran, cedarwood and vanilla. It comes in a 100ml spray and suits everyday wear in cooler weather and evenings out."),
("franck-olivier-night-touch-eau-de-toilette-100ml", "Franck Olivier Night Touch",
 "A spicy, aromatic eau de toilette for men and women: bergamot, cardamom and pineapple, then nutmeg, geranium and jasmine, on musk, patchouli, vetiver and amber. It comes in a 100ml spray and is light enough for daytime and the office."),
("signature-santal-eau-de-parfum-100ml-15ml-unisex", "Signature Santal 100ml + 15ml",
 "A creamy sandalwood eau de parfum for men and women, with soft spices at the start and musk and amber at the base. You get a 100ml bottle plus a 15ml travel size, so it suits anyone who likes quiet, woody scents."),
("jaguar-classic-eau-de-toilette-shower-gel-gift-set-100ml-200ml", "Jaguar Classic Gift Set",
 "A gift set with Jaguar Classic Eau de Toilette 100ml and a 200ml shower gel. The scent opens with basil, lavender, mandarin and bergamot, moves to lotus, orange blossom and ginger, and settles on sandalwood, benzoin and white musk."),
("gucci-flora-gorgeous-miniature-perfume-set-3x5ml-gardenia-magnolia-orchid", "Gucci Flora Gorgeous Miniature Set 3x5ml",
 "Three 5ml Gucci Flora Gorgeous perfumes for women: Gardenia (pear blossom, gardenia, brown sugar), Magnolia (dewberries, coconut, magnolia) and Orchid (vanilla orchid). A good way to try the line, to travel with or to give as a gift."),
("guess-sexy-skin-sweet-sugar-body-mist-250ml", "Guess Sexy Skin Sweet Sugar Body Mist",
 "A sweet body mist for women: orange blossom, bergamot and pink berries, then crystal sugar, almond and jasmine, on vanilla, sandalwood and musk. It is a 250ml spray, lighter than an eau de toilette, for skin and clothes."),
("guess-miami-vibes-shimmer-body-mist-250ml", "Guess Miami Vibes Shimmer Body Mist",
 "A fruity, shimmering body mist for women: red currant, pink grapefruit and raspberry, then hibiscus, rose and jasmine, on musk, amber and vanilla. It is a 250ml spray for skin, hair ends and clothes, and suits hot days and weekends."),
("guess-sexy-skin-solar-warmth-body-mist-250ml", "Guess Sexy Skin Solar Warmth Body Mist",
 "A sunny body mist for women: orange and coconut, then peach blossom and orange hibiscus, on sandalwood and vanilla orchid. It is a 250ml spray, lighter than an eau de toilette, and made for summer days and holidays."),
("viktor-rolf-good-fortune-eau-de-parfum-10ml-miniature-women-s-floral-fragrance", "Viktor & Rolf Good Fortune 10ml",
 "A 10ml miniature of Good Fortune, a warm floral eau de parfum for women: fennel and gentian, then jasmine, on Bourbon vanilla. It fits a handbag, suits evenings and cooler months, and is a simple small gift."),
("kirke-extrait-de-parfum-100ml-luxury-unisex-fruity-niche-perfume", "Tiziana Terenzi Kirke",
 "A sweet, fruity extrait de parfum for men and women: passion fruit, peach, pear and raspberry, then lily of the valley, on musk, sandalwood, vanilla and patchouli. It comes in a 100ml spray and suits spring and summer evenings, weekends and celebrations."),
("guess-sexy-skin-wild-flower-body-mist-250ml", "Guess Sexy Skin Wild Flower Body Mist",
 "A floral body mist for women with a sweet finish: pink grapefruit, red berries and water mint, then orange blossom, almond milk and tuberose, on sandalwood, caramel and rum. It is a 250ml spray for skin and clothes."),
("unlimited-courage-eau-de-parfum-100ml", "Unlimited Courage",
 "A flower-led eau de parfum for men: tuberose and tomato leaf, then jasmine, ylang-ylang and vanilla, on patchouli and oakmoss. It comes in a 100ml spray and suits evenings, special occasions and cooler weather."),
("inaaya-amal-eau-de-parfum-100ml", "Inaaya Amal",
 "A sweet, fruity eau de parfum for men and women: lemon, strawberry and marshmallow, then coconut, nectarine blossom and sugar, on musk, ambroxan and vanilla. It comes in a 100ml spray and suits weekends, holidays and summer evenings."),
("philipp-plein-no-limits-deodorant-stick-75g-men-s-fragranced-deodorant", "Philipp Plein No Limits Deodorant Stick 75g",
 "A men's deodorant stick carrying the No Limits scent: spicy citrus, then leather and dark woods, with amber, vanilla and musk. It is a 75g stick, not a perfume, for use after a shower; the No Limits after shave balm is also listed."),
("escada-party-love-eau-de-parfum-100ml-women-s-fruity-gourmand-fragrance", "Escada Party Love 100ml",
 "A sweet, fruity eau de parfum for women: cherry and pear, then soft florals, on vanilla, musk and creamy woods. It comes in a 100ml spray and suits nights out, parties, holidays and summer weekends."),
("vilvah-goat-milk-body-wash-200ml-moisturizing-body-wash-with-vanilla-extract-virgin-coconut-oil-acai-oil-gentle-cleanser-for-dry-sensitive-skin-ph-5-5", "Vilvah Goat Milk Body Wash 200ml",
 "A low-foam body wash with goat milk, virgin coconut oil and acai oil, scented with vanilla. It comes in a 200ml bottle and is made for everyday use by anyone in the family. Patch test before first use."),
("nina-ricci-nina-precious-gold-eau-de-parfum-50ml-women-s-floral-gourmand-fragrance", "Nina Ricci Nina Precious Gold 50ml",
 "A sweet floral eau de parfum for women: fruit and citrus, then jasmine and soft florals, on vanilla, amber, musk and woods. It comes in a 50ml spray and suits evenings out, festive gatherings and autumn and winter."),
("armaf-miss-armaf-magnifiq-eau-de-parfum-100ml", "Miss Armaf Magnifiq",
 "A citrus floral eau de parfum for women: orange, mandarin and bergamot, then rose, jasmine, mimosa and ylang-ylang, on patchouli, musk, vetiver, vanilla and tonka. It comes in a 100ml spray and suits work and weekends from spring to early autumn."),
("unlimited-desire-eau-de-parfum-100ml", "Unlimited Desire",
 "A fresh, fruity eau de parfum for men: lemon, orange blossom and crisp apple, then patchouli, woods and a lemony rose, on vanilla and musk. It comes in a 100ml spray and works for everyday wear, the office and relaxed evenings."),
("guess-seductive-blue-fragrance-mist", "Guess Seductive Blue Fragrance Mist",
 "A soft floral mist for women: pear and bergamot, then peony, rosewater, freesia and cyclamen, on plum, musk, amber and patchouli. Choose 125ml or 250ml. It is lighter than an eau de toilette and suits office days and weekends."),
("maison-alhambra-narissa-ruby-eau-de-parfum-100ml", "Maison Alhambra Narissa Ruby",
 "A powdery rose and iris eau de parfum for men and women, with orange blossom and tuberose in the heart and sandalwood, tonka, vanilla and vetiver at the base. It comes in a 100ml spray and suits the office, dinners and celebrations."),
("guess-seductive-red-body-mist", "Guess Seductive Red Body Mist",
 "A sweet body mist for women: cherry, almond and pink pepper, then cherry blossom, violet and magnolia, on vanilla, tonka and sandalwood. Choose 125ml or 250ml. It is lighter than an eau de toilette and suits cold days, parties and nights in."),
("guess-bella-vita-body-mist-250ml", "Guess Bella Vita Body Mist",
 "A sweet, fruity floral body mist for women: black cherry, lemon and cassis, then jasmine, tuberose and vanilla orchid, on tonka, praline and musk. It is a 250ml spray for skin and clothes and suits weekends and cooler days."),
("guerlain-mon-guerlain-miniature-perfume-gift-set-4x5ml-women-s-fragrance-collection", "Mon Guerlain Miniature Set 4x5ml",
 "Four 5ml Mon Guerlain minis for women: two Mon Guerlain Eau de Parfum, one Mon Guerlain Florale Eau de Parfum and one Bloom of Rose Eau de Toilette, 20ml in total. All share lavender, vanilla and sandalwood. A good gift or travel set."),
("attar-collection-floral-musk-eau-de-parfum-100ml", "Attar Collection Floral Musk",
 "A floral musk eau de parfum for men and women: tagetes and jasmine, then amber, caramel and white musk, on sandalwood and myrrh. It comes in a 100ml spray and suits work, weekend lunches and evenings out."),
("vilvah-goat-milk-shampoo-500-ml-intense-moisturisation-pea-protein-jasmine-for-frizz-control-shine", "Vilvah Goat Milk Shampoo",
 "A creamy everyday shampoo with goat milk, jasmine flower water and hydrolysed pea protein, with a light jasmine scent. Choose 200ml, 250ml or 500ml. It suits dry hair and a sensitive scalp; follow with conditioner on the lengths."),
("marc-jacobs-perfect-eau-de-toilette-10ml-miniature-women-s-floral-fragrance", "Marc Jacobs Perfect EDT 10ml",
 "A 10ml miniature of Marc Jacobs Perfect Eau de Toilette for women: rhubarb and pink pepper, then narcissus, on cedarwood. It suits daytime, spring and summer, fits a handbag and lets you try the scent before a full bottle."),
("maison-alhambra-baroque-la-rouge-extreme-eau-de-parfum-100ml", "Maison Alhambra Baroque la Rouge Extreme",
 "A sweet saffron and amber eau de parfum for men and women: bitter almond and saffron, then jasmine and cedar, on ambergris, woods and musk. It comes in a 100ml spray and suits winter nights and celebrations."),
("guess-seductive-noir-eau-de-toilette-gift-set-75ml-100ml-15ml", "Guess Seductive Noir Gift Set",
 "A women's gift set with Guess Seductive Noir Eau de Toilette 75ml, a 15ml travel spray, a 100ml body lotion and a black pouch. The scent moves from bergamot, sage and peony to iris and jasmine, then vanilla, vetiver and suede."),
("guess-mykonos-breeze-shimmer-body-mist-250ml", "Guess Mykonos Breeze Shimmer Body Mist",
 "A fruity, watery body mist for women: pear, mandarin and citrus, then salt, watermelon and an aquatic note, on amber, musk and praline. It is a 250ml spray for skin and clothes and suits warm weather, beach days and holidays."),
("guess-love-romantic-blush-body-mist-250ml", "Guess Love Romantic Blush Body Mist",
 "An airy floral body mist for women: sea salt, apple blossom and quince, then wild berry, peony and freesia, on hibiscus, tonka and musk. It is a 250ml spray, lighter than an eau de toilette, for skin and clothes."),
("formula-1-carbon-reign-race-vial-eau-de-toilette-1-5ml", "Formula 1 Carbon Reign Race Vial 1.5ml",
 "A 1.5ml sample vial of Carbon Reign, an eau de toilette for men and women: pink and timut pepper, then geranium and lavender, on vetiver, patchouli and amber. It is a simple way to try the scent before a full bottle."),
("guess-bella-vita-rosa-shimmer-body-mist-250ml", "Guess Bella Vita Rosa Shimmer Body Mist",
 "A fruity floral body mist for women with a fine shimmer: lemon, blackcurrant and quince, then jasmine, magnolia and freesia, on amber, orris, moss and sandalwood. It is a 250ml spray and suits work days and summer evenings."),
("game-of-spades-king-eau-de-parfum-100ml", "Game of Spades King",
 "Game of Spades King is an eau de parfum for men and women from Jo Milano, in the golden Game of Spades bottle. It has citrus top notes, a fruity heart and an amber-vanilla base, and comes in a 100ml spray."),
("fomo-essence-of-the-other-world-extrait-de-parfum-100ml", "Fomo Essence of The Other World",
 "A floral extrait de parfum for men and women that turns warm and resinous: jasmine, neroli, eucalyptus and anise, then amber, rose and heliotrope, on myrrh, vanilla, patchouli and cedar. It comes in a 100ml spray and suits winter evenings."),
("charcoal-face-wash-100ml-natural-deep-cleansing-for-all-skin-types-deygas", "Deyga Charcoal Face Wash 100ml",
 "A face wash with activated charcoal from coconut shell in a tea tree hydrosol base, with mild coconut-derived cleansers. It comes in a 100ml bottle, singly or as a pack of 2, and suits oily skin; use morning and evening."),
("gold-rose-oudh-extrait-de-parfum-100ml-luxury-unisex-oud-perfume", "Tiziana Terenzi Gold Rose Oudh",
 "A rose and oud extrait de parfum for men and women: bergamot, fir and a smoky touch, then Bulgarian rose, patchouli and black pepper, on oud, amber, sandalwood, musk and honey. It comes in a 100ml spray and suits cool evenings and special occasions."),
("vilvah-deo-shot-kit-pocket-size-solid-deodorant-bundle-rose-vanilla-lavender-sage-natural-butters-essential-oils-for-day-to-night-freshness", "Vilvah Deo Shot Kit",
 "Two solid balm deodorants in pocket-size tins, Rose & Vanilla and Lavender & Sage, made with shea butter, coconut oil, jojoba oil and cocoa butter. They contain essential oils, so patch test first and avoid freshly shaved skin."),
("milk-drops-brightening-serum-40-ml-rice-milk-alpha-arbutin-skin-brightening-treatment-for-dark-spots-uneven-skin-tone", "Vilvah Milk Drops Serum",
 "A light, water-based face serum with aloe vera juice, hyaluronic acid and rice milk extract. Choose 20ml or 40ml. Press two or three drops onto damp skin after toning, then moisturise, and finish with sunscreen in the morning."),
("armaf-miss-armaf-chic-eau-de-parfum-100ml", "Miss Armaf Chic",
 "A fruity floral eau de parfum for women: raspberry, strawberry, pear and citrus, then jasmine, peony and orange blossom, on patchouli, cedarwood, musk and vanilla. It comes in a 100ml spray and suits summer days, holidays and casual plans."),
("armaf-miss-armaf-mystique-eau-de-parfum-100ml", "Miss Armaf Mystique",
 "A sweet fruity floral eau de parfum for women: bergamot, pear and tangerine, then strawberry, vanilla, rose and jasmine, on coffee, tonka, vetiver and patchouli. It comes in a 100ml spray and suits autumn and winter and evenings out."),
("fumeri-oud-saffron-for-men-eau-de-parfum-100ml", "Fumeri Oud Saffron for Men",
 "A warm oud eau de parfum for men: saffron and aromatic notes first, then oud and smooth woods, with amber, leather and musk at the base. It comes in a 100ml spray and suits evenings and colder months."),
("draconis-extrait-de-parfum-100ml-luxury-unisex-niche-perfume", "Tiziana Terenzi Draconis",
 "A fresh citrus extrait de parfum for men and women: bergamot, lemon, grapefruit and neroli, then geranium, jasmine and lavender, on amber, musk, patchouli and vetiver. It comes in a 100ml spray and suits spring, summer and the office."),
("vilvah-better-ageing-serum-20ml-natural-anti-ageing-firming-wrinkle-reducing-face-serum-with-organic-botanicals", "Vilvah Better Ageing Serum 20ml",
 "A 20ml evening face serum with bakuchiol, hyaluronic acid, two ceramides, niacinamide and pomegranate seed oil. Smooth two or three drops over face and neck before your moisturiser; if you use it in the morning, finish with sunscreen."),
("sap-oud-leopard-fr-extrait-de-parfum-100ml", "SAP Oud Leopard FR",
 "A dark, spicy oud extrait de parfum: spices and smoky notes first, then oud, leather and warm woods, with amber, musk and a little vanilla at the base. It comes in a 100ml spray and suits evenings and colder seasons."),
]

def main():
    rows = []
    for h, name, txt in QA:
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": BANNED.findall(txt),
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    json.dump(rows, open("docs/seo/quick_answers_2026-12-19b.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers, wave 2 (19 Dec 2026)", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-19b.md", "w").write("\n".join(md))
    print(len(rows), "notes;", min(r["words"] for r in rows), "-", max(r["words"] for r in rows), "words; flagged:",
          [(r["name"], r["flags"]) for r in rows if r["flags"]])

if __name__ == "__main__":
    main()

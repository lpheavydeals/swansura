"""Quick answers, ninth wave: the next 50 product pages without a note (user, 22 Dec 2026: 'Add quick answers to the
next 50 products'). The 8 Dec Search Console export had no eligible pages left, so all 50 are the in-stock, photographed
products without a note that rank highest by Semrush UK volume (ranked sheet of 10 Nov, matched by title). Same rules
as quick_answers_2026-12-19.py; claim-named kits are described by their contents only.

Usage: python3 tools/shopify/quick_answers_2026-12-22.py -> docs/seo/quick_answers_2026-12-22.{json,md}
"""
import json, re, sys
sys.path.insert(0, "tools/shopify")
from quick_answers_2026_12_19_common import BANNED  # noqa: E402

QA = [
('narciso-rodriguez-for-her-eau-de-parfum', 'Narciso Rodriguez For Her Eau de Parfum',
 'A soft floral musk eau de parfum for women: rose and peach, then musk and amber, on patchouli and sandalwood. The 10ml spray is in stock (the 50ml is sold out at the moment), a handy size for a handbag or for trying the scent.'),
('vilvah-cookie-n-cream-body-polish-200ml', 'Vilvah Cookie N Cream Body Polish',
 'A 200ml creamy coffee body scrub from Vilvah: ground coffee and tagua seed powder in a soft base of shea butter, olive and argan oils. Massage over damp skin in the shower two or three times a week, rinse, then follow with a body lotion.'),
('deyga-body-scrub-100g', 'Deyga Body Scrub',
 'A 100g powder body scrub from Deyga made from papaya, pineapple, pomegranate rind, lemon and purple rice. Mix a teaspoon or two with water into a fresh paste, massage over damp skin and rinse. Use once or twice a week, then follow with a body butter.'),
('vilvah-skin-finish-sunscreen-spf-50-pa', 'Vilvah Skin Finish Sunscreen SPF 50 PA+++',
 'A lightweight face sunscreen from Vilvah, SPF 50 PA+++, with titanium dioxide among its UV filters plus niacinamide, ceramides and hyaluronic acid. Apply generously as the last step of your morning routine, and reapply often in the sun and after swimming or towelling.'),
('paco-rabanne-invictus-eau-de-toilette-200ml', 'Paco Rabanne Invictus Eau de Toilette 200ml',
 'A fresh, woody eau de toilette for men: grapefruit, mandarin and sea notes, then bay leaf and jasmine, on ambergris, guaiac wood, oakmoss and patchouli. It comes in a large 200ml bottle, a sensible size for an everyday scent for work, the gym bag and summer days.'),
('tom-ford-noir-extreme-parfum-100ml-for-men', 'Tom Ford Noir Extreme Parfum',
 'A warm, spiced vanilla parfum for men: cardamom, nutmeg, saffron and mandarin, then rose, jasmine and a milky kulfi accord, on vanilla, amber and sandalwood. It comes in a 100ml spray and suits evenings, special occasions and the colder months.'),
('vilvah-lavender-sage-deo-shot-20g-natural-deodorant-for-men-women-chemical-free-long-lasting-odour-protection', 'Vilvah Lavender & Sage Deo Shot',
 'A 20g solid cream deodorant from Vilvah, made with virgin coconut oil, shea and cocoa butters, arrowroot powder and kaolin clay, with a herbal lavender and sage scent. Smooth a pea-sized amount over clean, dry underarms. It contains beeswax and essential oils.'),
('vilvah-deo-shot-rose-vanilla-20g-natural-deodorant-cream-for-women-men-24-hour-odour-protection-skin-soothing-paraben-sulphate-free', 'Vilvah Deo Shot Rose & Vanilla',
 'A 20g solid deodorant balm from Vilvah with a soft rose and vanilla scent, made with shea butter, virgin coconut oil, jojoba oil, beeswax and arrowroot powder. It melts on warm skin: smooth a pea-sized amount over clean, dry underarms. Not for freshly shaved skin.'),
('mugler-alien-eau-de-parfum-refillable', 'Mugler Alien Eau de Parfum Refillable',
 'A warm, woody floral eau de parfum for women built on three notes: jasmine sambac, cashmeran wood and white amber. The 90ml refillable spray is in stock (the 30ml is sold out at the moment), and it suits evenings, celebrations and colder weather.'),
('deyga-chocolate-body-butter-100g', 'Deyga Chocolate Body Butter',
 'A rich 100g body butter from Deyga with cocoa butter, cocoa powder and shea butter, plus almond and jojoba oils and a light chocolate scent. Massage into slightly damp skin after a bath or shower, with extra on elbows, knees and heels. Contains almond oil.'),
('deyga-rose-geranium-body-butter-40g', 'Deyga Rose & Geranium Body Butter',
 'A 40g Deyga body butter with a short ingredient list: shea butter, almond oil, jojoba oil and vitamin E, scented with rose and geranium essential oils. Warm a little between your palms and massage into slightly damp skin after bathing. Contains almond oil and essential oils.'),
('paco-rabanne-fame-eau-de-parfum-refillable-80ml', 'Paco Rabanne Fame Eau de Parfum Refillable',
 'A floral eau de parfum for women: mango and bergamot, then jasmine and olibanum, on vanilla and sandalwood. It comes in an 80ml refillable bottle, so you can refill it rather than buy a new one, and it moves easily from daytime into the evening.'),
('vilvah-natural-lip-scrub-10-g-lemon-shea-butter-exfoliator-for-pigmented-dry-chapped-lips-gentle-sugar-polish-for-soft-even-lips', 'Vilvah Lip Scrub',
 'A 10g sugar lip scrub from Vilvah with organic sugar, organic shea butter, avocado and almond oils, and a fresh lemon and spearmint scent. Massage over clean lips for 30 seconds, wipe off and follow with a lip balm. Use two or three times a week.'),
('vilvah-foot-care-cream-100ml-moisturising-treatment-for-cracked-heels-dry-calloused-feet-enriched-with-peppermint-argan-kalonji-oils-shea-mango-avocado-butters-unisex-all-skin-types', 'Vilvah Foot Care Cream',
 'A rich 100ml foot cream from Vilvah made with shea, mango, avocado and cocoa butters, sunflower, argan and kalonji oils, and a cool peppermint scent. Massage into dry heels and soles after a bath, ideally at bedtime under cotton socks. Keep away from broken skin.'),
('deyga-mint-lip-scrub-16g', 'Deyga Mint Lip Scrub',
 'A 16g lip scrub from Deyga: granulated sugar in avocado oil, almond oil, shea butter and beeswax, with mint essential oil for a fresh feel. Massage gently over lips for 20 to 30 seconds, wipe off, then add a lip balm. Use once or twice a week.'),
('calvin-klein-eternity-for-men-eau-de-toilette-100ml-men-s-fresh-aromatic-fragrance', 'Calvin Klein Eternity for Men',
 'A fresh aromatic eau de toilette for men: mandarin, lavender, bergamot and lemon, then sage, juniper, basil and geranium, on sandalwood, vetiver, musk and amber. It comes in a 100ml spray, an easy everyday choice for work, daytime and warmer weather.'),
('hugo-boss-bottled-eau-de-parfum-200ml-for-men', 'Hugo Boss Bottled Eau de Parfum 200ml',
 'A men’s eau de parfum with apple and citrus at the top, warm spices in the heart and woody, earthy notes in the base. It comes in a large 200ml bottle, a sensible size for a daily scent that moves from work into the evening.'),
('youthboost-anti-ageing-peptide-serum', 'Highborn London YOUTHBOOST Peptide Serum',
 'A lightweight peptide serum from Highborn London with four peptide ingredients: Matrixyl 3000, Argireline, Tripeptide-5 and Copper Tripeptide-1. Apply a few drops after cleansing and toning, then moisturise, morning or evening, with sunscreen in the day. Vegan-friendly and cruelty-free.'),
('vilvah-face-lift-kit', 'Vilvah Face Lift Kit',
 'A Vilvah kit of two creams: the Ultra Moisturising Cream, with olive squalane, glycerine and bamboo and goji extracts, and the Under Eye Cream (Advanced), with shea butter, niacinamide, bakuchiol, ceramides and hyaluronic acid. Use both after cleansing, morning and evening. Patch test first.'),
('vilvah-pore-minimising-kit', 'Vilvah Pore Minimising Kit',
 'A two-step Vilvah kit: the Milk Powder Face Wash, a powder with rice, oat flour and papain that foams with water, and the Milk Face Toner, with earth marine water, rice milk extract and glycolic acid. Start the toner a few evenings a week; wear SPF by day.'),
('vilvah-goat-milk-shampoo-250ml', 'Vilvah Goat Milk Shampoo 250ML',
 'A creamy 250ml shampoo from Vilvah made with goat milk, hydrolysed keratin, panthenol, pea protein and jojoba oil, with a soft jasmine scent. Work a little into wet hair and scalp, rinse well and follow with conditioner. Suits dry hair; contains goat milk, so it is not vegan.'),
('vilvah-lip-lightening-kit-lip-scrub-lemon-lip-balm-reduces-pigmentation-exfoliates-hydrates-natural-lip-care-for-soft-even-toned-lips', 'Vilvah lip scrub + lemon balm kit',
 'A two-step Vilvah lip set: a sugar Lip Scrub and a Lemon Lip Balm, both made with organic shea butter, avocado and almond oils and lemon essential oil; the balm adds beeswax. Scrub two or three times a week, then smooth on the balm whenever lips feel dry.'),
('mugler-angel-eau-de-parfum-25ml', 'Mugler Angel Eau de Parfum 25ml',
 'A sweet gourmand eau de parfum for women: cotton candy, coconut and red fruits, then honey, plum and peach, on patchouli, chocolate, caramel and vanilla. It comes in a 25ml spray, a smaller size for trying it, and suits winter nights, parties and special occasions.'),
('moschino-toy-boy-eau-de-parfum', 'Moschino Toy Boy Eau de Parfum',
 'A spicy, woody eau de parfum for men with a floral side: pink pepper, pear and nutmeg, then rose, clove and magnolia, on vetiver, cashmeran, sandalwood and amber. The 5ml is in stock (the 100ml is sold out at the moment), a good way to try it.'),
('paloma-picasso-eau-de-toilette-100ml-women-s-chypre-floral-fragrance', 'Paloma Picasso Eau de Toilette',
 'A classic chypre floral eau de toilette for women: coriander, bergamot and lemon, then jasmine, hyacinth, ylang-ylang and carnation, on patchouli, oakmoss, sandalwood and musk. It comes in a 100ml spray and suits the office, dinners out and autumn and winter.'),
('vilvah-natural-under-eye-cream-for-dark-circles-puffiness-under-eye-dark-circle-control-cream-bamboo-goji-berry-dipalmitoyl-hydroxyproline-20-ml', 'Vilvah Natural Under Eye Cream',
 'A 20ml eye cream from Vilvah made with witch hazel, shea butter and sunflower oil, plus bamboo, goji berry and other plant extracts, dipalmitoyl hydroxyproline and cardamom extract. Pat a small amount around the eye area with your ring finger, morning and night. Patch test first.'),
('deyga-deep-moisturising-face-cream-30g', 'Deyga Deep Moisturising Face Cream',
 'A richer 30g face cream for dry skin from Deyga, made with shea butter, marula and almond oils in a water and glycerine base, with centella and cardamom seed. Press a pea-sized amount over face and neck morning and evening, with sunscreen by day. Contains almond oil.'),
('issey-miyake-le-sel-dissey-eau-de-toilette-10ml', "Issey Miyake Le Sel d'Issey 10ml",
 'A fresh eau de toilette for men in a 10ml spray: sea salt and ginger, then vetiver, on cedarwood and oakmoss. The small size suits a gym kit, a bag or travel, or trying the scent before a larger bottle, and it works for warm days and the office.'),
('natural-hair-care-duo-deygas-nourishing-hair-oil-gentle-shampoo-for-smooth-strong-and-healthy-looking-hair', 'Deyga Natural Hair Care Kit',
 'A Deyga wash-day kit of two: a hair oil to massage into the scalp and lengths before washing, and a mild shampoo to wash it out. Leave the oil on for about 30 minutes or overnight, then shampoo. Message us for the exact items in the kit.'),
('deyga-light-moisturising-face-cream-30g', 'Deyga Light Moisturising Face Cream',
 'A light, fast-absorbing 30g face cream from Deyga for oily and normal skin, with rosehip seed oil, avocado oil and ectoin in a water and glycerine base, and a hint of vanilla essential oil. Use morning and night after cleansing, with sunscreen in the day.'),
('bvlgari-man-in-black-eau-de-parfum-100ml-luxury-men-s-fragrance', 'Bvlgari Man in Black',
 'A warm, spicy leather eau de parfum for men: rum, spices and tobacco, then leather, tuberose and iris, on guaiac wood, benzoin and tonka bean. It comes in a 100ml spray and suits evenings, colder weather and occasions that call for something deeper.'),
('gucci-guilty-pour-homme-eau-de-toilette-90ml-men-s-woody-aromatic-fragrance', 'Gucci Guilty Pour Homme',
 'A fresh, aromatic woody eau de toilette for men: Italian lemon and pink pepper, then orange blossom, neroli and French lavender, on patchouli and cedarwood. It comes in a 90ml spray, an easy choice for the office, weekends and warmer days.'),
('deyga-oat-milk-face-wash-100-ml', 'Deyga Oat Milk Face Wash',
 'A 100ml cream face wash from Deyga made with oat milk, mild coconut-derived cleansers, provitamin B5 and a little kaolin clay. Lather a small amount, massage over damp skin for 30 seconds and rinse, morning and evening. Suits dry and sensitive skin; contains added fragrance.'),
('deygas-anti-dandruff-shampoo-220-ml-scalp-soothing-flake-control-hair-cleanser', 'Deyga dandruff shampoo 220ml',
 'A 220ml Deyga shampoo with a rosemary leaf hydrosol base, ginger extract and yeast ferment extract, and mild coconut-derived cleansers. Work it into a wet scalp, let the lather run through the lengths, rinse well and follow with conditioner. Gentle enough for frequent washing.'),
('vilvah-milk-face-kit-milk-mud-mask-milk-drops-brightening-serum-de-tans-brightens-clears-skin-oatmilk-saffron-rice-milk-extracts', 'Vilvah Milk Face Kit',
 'A two-step Vilvah kit for dry skin: the Milk Mud Mask, a kaolin clay mask with oat milk, saffron and liquorice root extracts, and the Milk Drops Serum, with aloe vera, hyaluronic acid and rice milk extract. Mask once or twice a week; serum morning and evening.'),
('vilvah-skin-hydration-kit-milk-face-toner-milk-drops-brightening-serum-hydrate-minimize-pores-brighten-skin-naturally', 'Vilvah Skin Hydration Kit',
 'A toner and serum pair from Vilvah for dry skin: the Milk Face Toner, with earth marine water, rice milk extract and a little glycolic acid, and the Milk Drops Serum, with aloe vera and hyaluronic acid. Layer after cleansing, then moisturise, and wear SPF in the day.'),
('vilvah-milk-body-kit-goat-milk-body-wash-milk-body-lotion-deep-hydration-skin-softening-nourishment-oat-milk-olive-squalane-coconut-oil-vanilla-scent', 'Vilvah Milk Body Kit',
 'A shower-to-moisturiser pair from Vilvah: Goat Milk Body Wash, with coconut-derived cleansers and a soft vanilla scent, and Milk Body Lotion, with oat milk, ceramide NP and olive squalane. Wash, pat skin almost dry, then smooth on the lotion. The wash contains goat milk.'),
('deyga-activated-charcoal-body-wash-220ml', 'Deyga Activated Charcoal Body Wash',
 'A 220ml shower gel from Deyga with activated charcoal from coconut shell, cucumber and vetiver hydrosols and mild coconut- and corn-derived cleansers. Lather on a loofah or your palm over damp skin and rinse well; it suits mornings and after exercise. Keep away from the eyes.'),
('deyga-natural-vanilla-lip-balm-8g', 'Deyga Shea Butter Lip Balm',
 'An 8g everyday lip balm from Deyga, in Vanilla or Shea butter, made with almond oil, jojoba oil, shea butter and beeswax. Smooth over lips whenever they feel dry, add a thicker layer at bedtime, and use it after a lip scrub. Contains almond oil and beeswax.'),
('superior-lip-butter-15ml', 'Highborn London Superior Lip Butter 15ml',
 'A small 15ml jar of lip butter from Highborn London, made with RSPO-certified organic palm oil. Smooth a little over your lips with a clean fingertip whenever they feel dry, as part of your daily routine. A larger 50ml jar is also available.'),
('somali-frankincense-sleep-pillow-spray-overactive-mind-anatome', 'anatomē Somali Frankincense Pillow Spray',
 'An anatomē pillow spray centred on Somali frankincense, blended with 28 botanical extracts including Cornish lavender, clary sage, rose absolute and blue tansy, for a warm, resinous, herbal scent. Mist lightly over pillows and bed linen before bedtime, not on the skin. Comes in 30ml and 50ml.'),
('vilvah-tinted-lip-balm-kit', 'Vilvah Tinted Lip Balm Kit',
 'A Vilvah kit of two tinted lip balms, Cream Bun and Mango Milkshake, made with sunflower oil, shea butter, castor oil, almond oil, coconut milk extract and beeswax, each with a sheer tint. Smooth over lips whenever they feel dry. Contains almond oil and beeswax.'),
('vilvah-grape-fruit-lip-balm-10g', 'Vilvah Grape Fruit Lip Balm',
 'A 10g tinted lip balm from Vilvah with six ingredients: organic shea butter, avocado and almond oils, unrefined beeswax, red iron oxide for a sheer tint and grapefruit essential oil for a fresh scent. Smooth over lips whenever they feel dry, and before bed.'),
('nourished-lip-care-kit-deygas-strawberry-lip-scrub-beetroot-lip-balm-set-for-soft-smooth-hydrated-lips', 'Deyga Nourished Lip Care Kit',
 'A two-step Deyga lip set: a Strawberry Lip Scrub, with sugar in avocado and almond oils and shea butter, and the Classic Beetroot Lip Balm, with beetroot extract and jojoba oil. Scrub gently once or twice a week, then smooth on the balm whenever lips feel dry.'),
('deygas-beetroot-lip-balm-stick-strawberry-lip-scrub-combo-natural-tinted-lip-care-duo-for-soft-smooth-lips', 'Deyga Nourished Lips Stick Kit',
 'A Deyga lip set of a Strawberry Lip Scrub and a Tinted Beetroot Lip Balm in a slim stick, with a hint of rosy colour from beetroot extract. Scrub gently once or twice a week, then swipe on the balm whenever you like. Handy for a bag or pocket.'),
('narciso-rodriguez-all-of-me-eau-de-parfum-90ml', 'Narciso Rodriguez All of Me',
 'A soft, clean floral eau de parfum for women: magnolia, then rose and geranium Bourbon, on musk and sandalwood. It comes in a 90ml spray, an easy everyday scent that moves from morning meetings to dinner and suits every season.'),
('davidoff-the-game-eau-de-toilette-100ml-men-s-woody-aromatic-fragrance', 'Davidoff The Game',
 'An aromatic woody eau de toilette for men built on three notes: juniper berries, iris and ebony wood. It comes in a 100ml spray, a lively everyday choice for the office and warmer days, with a polished finish that also works for dinner.'),
('dolce-gabbana-the-one-for-men-eau-de-parfum-150ml-luxury-men-s-fragrance', 'Dolce & Gabbana The One for Men 150ml',
 'A spicy amber eau de parfum for men: grapefruit, coriander and basil, then cardamom, ginger and orange blossom, on tobacco, amber and cedarwood. It comes in a large 150ml spray in the newer packaging and suits autumn, winter, dinners and nights out.'),
('vilvah-milk-face-toner-100ml-earth-marine-water-rice-milk-glycolic-acid-pore-minimizer-hydrating-brightening-toner', 'Vilvah Milk Face Toner',
 'A watery 100ml face toner from Vilvah with earth marine water, rice milk extract, glycerin and a little glycolic acid. Sweep over the face after cleansing, avoiding the eyes, then add serum and moisturiser. Start with two or three evenings a week and wear SPF by day.'),
('the-little-gift-of-good-sleep-frankincense-overactive-mind', 'anatomē The Little Gift of Good Sleep',
 'A small anatomē bedtime set centred on Somali frankincense: a 10ml roller-ball oil for pulse points and a 10ml pillow spray, both blended with 28 botanicals including rose absolute, Roman chamomile and Cornish lavender. A neat travel-sized gift. Patch test the oil first.'),
]

def main():
    rows = []
    for h, name, txt in QA:
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": BANNED.findall(txt),
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    json.dump(rows, open("docs/seo/quick_answers_2026-12-22.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers, wave 9 (22 Dec 2026)", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-22.md", "w").write("\n".join(md))
    print(len(rows), "notes;", min(r["words"] for r in rows), "-", max(r["words"] for r in rows), "words; flagged:",
          [(r["name"], r["flags"]) for r in rows if r["flags"]])

if __name__ == "__main__":
    main()

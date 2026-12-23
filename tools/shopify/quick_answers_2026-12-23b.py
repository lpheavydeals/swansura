"""Quick answers, twelfth wave: the next 50 product pages without a note (user, 23 Dec 2026: 'Add quick answers to the
next 50 products'). Same picking as wave 9 (quick_answers_2026-12-22.py): in-stock, photographed products without a
note, ranked by Semrush UK volume (ranked sheet of 10 Nov, matched by title), skipping waves 9, 10 and 11. Claim-named products
are named by type or contents only (no 'glow' / 'brightening' / sleep claims).

Usage: python3 tools/shopify/quick_answers_2026-12-23b.py -> docs/seo/quick_answers_2026-12-23b.{json,md}
"""
import json, re, sys
sys.path.insert(0, "tools/shopify")
from quick_answers_2026_12_19_common import BANNED  # noqa: E402

QA = [
('etienne-aigner-no-1-intense-eau-de-toilette-100ml-men-s-woody-spicy-fragrance', 'Etienne Aigner No. 1 Intense Eau de Toilette',
 'A spicy, woody eau de toilette for men in a 100ml spray: citrus and aromatic spices, then herbal accords and warm spices, on amber, musk and woods. Fresh at first with more depth underneath, it suits work, daytime and autumn evenings.'),
('davidoff-cool-water-reborn-intense-eau-de-parfum-50ml-women-s-fresh-floral-fragrance', 'Davidoff Cool Water Reborn Intense Eau de Parfum',
 'A fresh, green floral eau de parfum for women in a 50ml spray: bergamot and green notes, then rose and a floral accord, on vetiver, woody notes and musk. Crisp enough for warm days and the office, it is easy to wear all year.'),
('diamond-toner-100ml', 'Highborn London Diamond Toner',
 'A 100ml moisturising face toner from Highborn London, the second step of its routine after Crystal Cleanser. Sweep it over the face and neck with a cotton pad, or press it in with your hands, then follow with serum and moisturiser. Avoid the eyes and patch test first.'),
('antonio-banderas-power-of-seduction-eau-de-toilette-50ml-men-s-fresh-aromatic-fragrance', 'Antonio Banderas Power of Seduction Eau de Toilette',
 'A fresh, aromatic eau de toilette for men in a 50ml spray: bergamot and apple, then lavender, clary sage and artemisia, on patchouli, moss, amber and woods. Clean and modern, it suits the office, weekends and spring and summer days.'),
('antonio-banderas-her-secret-desire-eau-de-toilette-80ml-women-s-fruity-floral-gourmand-fragrance', 'Antonio Banderas Her Secret Desire Eau de Toilette',
 'A sweet, fruity floral eau de toilette for women in an 80ml spray: raspberry, bergamot and mandarin, then jasmine, iris and neroli, on vanilla, sandalwood and benzoin. Cheerful for daytime and spring, with a cosy vanilla side for evenings.'),
('abercrombie-fitch-first-instinct-together-eau-de-parfum-100ml-women-s-fruity-floral-fragrance', 'Abercrombie & Fitch First Instinct Together Eau de Parfum',
 'A bright fruity floral eau de parfum for women in a 100ml spray: red currant and pineapple, then peony and lily of the valley, on musk and sandalwood. Light and pretty, it suits college, work and sunny days, and makes an easy first perfume.'),
('philipp-plein-no-limits-super-fresh-eau-de-toilette-50ml-men-s-fresh-woody-leather-fragrance', 'Philipp Plein No Limits Super Fresh Eau de Toilette',
 'A men’s eau de toilette in a 50ml spray that pairs sea notes, blackcurrant, black fig and lavender with black pepper, cardamom and ginger, on leather, vanilla, white chocolate and woods. Cool at first and sweeter later, it suits daytime and evenings out.'),
('hemel-patchouli-for-all-eau-de-parfum-100ml-luxury-unisex-woody-patchouli-fragrance', 'Hemel Patchouli For All Eau de Parfum',
 'A woody unisex eau de parfum in a 100ml spray built around patchouli: bergamot and spices, then patchouli, rose and cedarwood, on amber, musk, sandalwood and vanilla. Earthy and warm, it suits autumn and winter and cool evenings out.'),
('al-haramain-l-aventure-gold-eau-de-parfum-100ml-women-s-floral-fruity-fragrance', "Al Haramain L'Aventure Gold Eau de Parfum",
 'A green, fruity floral eau de parfum for women in a 100ml spray: bergamot, blackcurrant and green leaves, then jasmine, rose, lily of the valley, plum and orchid, on musk, vanilla and sandalwood. It suits weddings, celebrations, evenings and long spring days.'),
('al-haramain-amber-oud-white-edition-eau-de-parfum-luxury-women-s-floral-oriental-fragrance', 'Al Haramain Amber Oud White Edition Eau de Parfum',
 'A floral eau de parfum for women in 60ml, 100ml or 200ml: bergamot and orange, then jasmine, rose and freesia, on musk, vanilla and patchouli. Its listed notes include no oud. Soft rather than sharp, it suits daytime, family gatherings and spring evenings.'),
('al-haramain-amber-oud-black-edition-eau-de-parfum-100ml-luxury-unisex-woody-amber-fragrance', 'Al Haramain Amber Oud Black Edition Eau de Parfum',
 'A dark, resinous unisex eau de parfum in a 100ml spray: cardamom, grapefruit and lavender, then leather, amber and orange blossom, on benzoin, ambergris and vetiver. Its listed notes include no oud. It suits evenings out, formal events and the colder months.'),
('dolce-gabbana-q-eau-de-parfum-100ml-luxury-women-s-fruity-floral-fragrance', 'Dolce & Gabbana Q Eau de Parfum',
 'A fruity floral eau de parfum for women in a 100ml spray: Sicilian lemon, blood orange and jasmine, then cherry and heliotrope, on cedarwood and musk. Lively at first and smoother later, it suits nights out, parties and weekend lunches.'),
('chopard-imperiale-iris-malika-eau-de-parfum-100ml-luxury-women-s-floral-fragrance', 'Chopard Imperiale Iris Malika Eau de Parfum',
 'A powdery iris eau de parfum for women in a 100ml spray: spices and red berries, then iris and jasmine, on vanilla, benzoin and woods. Soft and polished rather than sweet, it suits the office, dinners and autumn and winter evenings.'),
('the-woods-collection-eden-eau-de-parfum-100ml', 'The Woods Collection Eden Eau de Parfum',
 'A unisex eau de parfum in a 100ml spray with a short, clear note list: bergamot, then rose, on moss, patchouli and musk. Fresh at the start and earthy underneath, it suits everyday wear, the office and spring and autumn days.'),
('the-woods-collection-pure-shine-eau-de-parfum-100ml', 'The Woods Collection Pure Shine Eau de Parfum',
 'A clean unisex eau de parfum in a 100ml spray: citrus accords and aromatic notes, then soft florals and smooth woods, on musk, amber and creamy woods. Fresh and simple, it suits the office, daytime plans and anyone who likes understated scents.'),
('the-woods-collection-wild-roses-eau-de-parfum-100ml', 'The Woods Collection Wild Roses Eau de Parfum',
 'A rose eau de parfum for men and women in a 100ml spray: fresh floral accords and fruity notes, then rose petals and soft florals, on amber, musk and creamy woods. A modern rose with a warm base, it suits dinners, evenings and cooler days.'),
('signature-aura-edp-100ml-15ml-refillable-travel-spray', 'Signature Aura Eau de Parfum 100ml + 15ml',
 'A soft fruity floral eau de parfum in a 100ml bottle with a 15ml refillable travel spray: citrus and fruity notes, then soft florals and amber, on vanilla, musk and creamy woods. Clean and sweet, it suits everyday wear, and the small spray fits a bag.'),
('signature-opal-100ml-15ml-eau-de-parfum', 'Signature Opal Eau de Parfum 100ml + 15ml',
 'A sweet, woody eau de parfum in a 100ml bottle with a 15ml travel spray: citrus and fruity notes, then soft florals and amber, on vanilla, musk and smooth woods. Its listed notes match Signature Aura, Diamond and Paradiso, so message us to compare them.'),
('korloff-royal-rose-eau-de-parfum-88ml', 'Korloff Royal Rose Eau de Parfum',
 'A smoky rose eau de parfum in an 88ml spray: bergamot, mandarin and pink pepper, then rose, elemi and incense, on woody notes, sandalwood and patchouli. A classic rose with a resinous edge, it suits evenings, dinners and the cooler months.'),
('korloff-in-white-eau-de-toilette-88ml', 'Korloff In White Eau de Toilette',
 'A fresh, aromatic eau de toilette for men in an 88ml spray: bergamot, cardamom and violet leaf, then lavender, sage and orange blossom, on cedarwood, tonka bean and musk. Clean and polished, it suits weekdays, work and smart-casual plans.'),
('korloff-cuir-mythique-eau-de-parfum-100ml', 'Korloff Cuir Mythique Eau de Parfum',
 'A smoky leather eau de parfum for men and women in a 100ml spray: juniper, pine and mandarin, then iris, galbanum and ginger, on leather, smoky notes and ink. Cold and resinous at first, then powdery, it suits winter, evenings and leather lovers.'),
('sap-le-roi-extrait-de-parfum-100ml', 'SAP Le Roi Extrait de Parfum',
 'A fruity, smoky unisex extrait de parfum in a 100ml spray: pineapple, bergamot, blackcurrant and apple, then birch, patchouli and Moroccan rose, on musk, oakmoss, ambergris and vanilla. Fresh at the start and darker underneath, it suits evenings and dressier plans.'),
('sap-saffron-oud-extrait-de-parfum-100ml', 'SAP Saffron Oud Extrait de Parfum',
 'A spiced oud extrait de parfum in a 100ml spray: saffron and warm spices, then oud, cedarwood and smoky woods, on amber, leather and musk. Rich and resinous, it suits evenings, special occasions and the colder months, and anyone who likes Arabian-style scents.'),
('sap-patchouli-intense-extrait-de-parfum-100ml', 'SAP Patchouli Intense Extrait de Parfum',
 'An earthy patchouli extrait de parfum in a 100ml spray: spiced citrus and aromatic notes, then patchouli, cedarwood and smoky woods, on amber, vanilla and musk. Deep and warm with a little sweetness, it suits autumn and winter evenings.'),
('caviar-serum-with-24k-gold', 'Swansura Selection Caviar Serum with 24K Gold',
 'A lightweight face serum with sodium hyaluronate, tremella polysaccharide, beta-glucan, aloe vera and oat kernel extract, finished with flakes of 24K gold leaf for looks. Smooth two or three drops over face and neck after cleansing, then moisturise, with SPF by day.'),
('lacoste-lhomme-lacoste-deodorant-stick-70g', "Lacoste L'Homme Lacoste Deodorant Stick",
 'A 70g men’s deodorant stick in the L’Homme Lacoste scent: mandarin, sweet orange, quince and rhubarb, then black pepper, ginger and jasmine, on vanilla, cedar, musk and amber. Glide onto clean, dry underarms; a handy piece for a gym bag or bathroom shelf.'),
('roberto-cavalli-just-cavalli-eau-de-toilette-for-her-30ml', 'Roberto Cavalli Just Cavalli Eau de Toilette for Her',
 'A light floral eau de toilette for women in a 30ml spray, built on three notes: neroli, Tahitian tiare flower and palisander rosewood. Sunny and creamy rather than sweet, it suits warm days, holidays and weekends, and the small bottle makes an easy gift.'),
('narciso-rodriguez-narciso-ambree-eau-de-parfum-10ml', 'Narciso Rodriguez Narciso Ambrée Eau de Parfum 10ml',
 'A creamy floral amber eau de parfum for women in a 10ml spray: frangipani, ylang-ylang and white flowers, then musk and amber, on cashmeran, cedar and vanilla. Warm and soft, it suits cooler months, dinners and evenings, and the small size fits a handbag.'),
('thomas-kosmala-no-4-candy-eau-de-parfum-100ml', 'Thomas Kosmala No. 4 Candy Eau de Parfum',
 'A sweet gourmand eau de parfum for men and women in a 100ml spray: red fruits and cherry, then raspberry blossom and tiare flowers, on vanilla, cotton candy and caramel. Fun and dessert-like, it suits parties, weekends and cold-weather evenings.'),
('maison-alhambra-pink-shimmer-secret-eau-de-parfum-100ml', 'Maison Alhambra Pink Shimmer Secret Eau de Parfum',
 'A fruity floral unisex eau de parfum in a 100ml spray: grapefruit, pineapple and strawberry, then red berries, peony, orchid, jasmine and lily, on oakmoss, woody notes and musk. Sweet and cheerful, it suits spring and summer days, brunch and parties.'),
('maison-alhambra-baroque-la-rouge-eau-de-parfum-100ml', 'Maison Alhambra Baroque la Rouge Eau de Parfum',
 'A warm amber woody eau de parfum for men and women in a 100ml spray: saffron and jasmine, then amberwood and ambergris, on fir resin and cedar. Smooth and airy rather than heavy, it suits evenings, special occasions and the colder months.'),
('guess-sexy-skin-metallique-mojito-body-mist-250ml', 'Guess Sexy Skin Metallique Mojito Body Mist',
 'A cool, fresh body mist for women in a 250ml spray: sparkling pear, mandarin and calone, then jasmine, waterlily and mint tea, on ambrette, cedarwood and sandalwood. Lighter than an eau de toilette, it suits hot days, holidays and after the gym.'),
('armaf-miss-armaf-catwalk-eau-de-parfum-100ml', 'Armaf Miss Armaf Catwalk Eau de Parfum',
 'A fruity floral eau de parfum for women in a 100ml spray: mandarin, orange and citrus notes, then peach, jasmine and lily, on vanilla, musk and ambroxan. Sunny and easy to like, it suits work, weekends and spring and summer days.'),
('franck-olivier-sunrise-men-deodorant-spray-250ml', 'Franck Olivier Sunrise Men Deodorant Spray',
 'A 250ml men’s deodorant spray with an aromatic scent: lavender, bergamot and myrtle, then clary sage, violet leaf and jasmine, on amber, sandalwood and tonka bean. Spray on underarms and body after a shower; herbal and neat for weekday mornings.'),
('crystal-cleanser-100ml', 'Highborn London Crystal Cleanser',
 'A 100ml face cleanser from Highborn London with co-enzyme Q10, for morning and night and the first step of its routine. Massage a little over face and neck, then rinse or remove with a warm cloth and follow with Diamond Toner. Avoid the eyes; patch test first.'),
('bath-shower-oil-somali-frankincense', 'anatomē Bath & Shower Oil Somali Frankincense',
 'A 150ml bath and shower oil from anatomē with jojoba, coconut and sunflower oils, scented with Somali frankincense, clary sage and rose damascena extract. Smooth over damp skin as the last step in the shower, or add to running bath water. Patch test first.'),
('hemel-valley-of-diamond-eau-de-parfum-100ml-luxury-unisex-floral-woody-fragran', 'Hemel Valley of Diamond Eau de Parfum',
 'A floral woody unisex eau de parfum in a 100ml spray: bergamot, lemon and fruity notes, then jasmine, rose and violet, on amber, musk, sandalwood and cedarwood. Polished rather than heavy, it moves easily from a spring workday to an evening out.'),
('hemel-favourite-black-eau-de-parfum-100ml-luxury-unisex-leather-amber-fragrance', 'Hemel Favourite Black Eau de Parfum',
 'A leather and amber unisex eau de parfum in a 100ml spray: juniper, bergamot, lemon, orange and incense, then mate, tonka bean, patchouli and labdanum, on leather, amber, white musk and oakmoss. Zesty then dark, it suits evenings, autumn and winter.'),
('al-haramain-l-aventure-blanche-eau-de-parfum-100ml-fresh-floral-woody-fragrance', "Al Haramain L'Aventure Blanche Eau de Parfum",
 'A fresh floral eau de parfum for women in a 100ml spray: lavender, bergamot, lemon and rose, then blackcurrant, orris, jasmine and lily of the valley, on sandalwood and amber. Clean and powdery, it suits the office, daytime plans and warm weather.'),
('acqua-di-parma-holiday-discovery-set-edp-3x12ml', 'Acqua di Parma Holiday Discovery Set 3 x 12ml',
 'A unisex set of three 12ml Acqua di Parma eau de parfum sprays: Osmanthus, a warm floral built around osmanthus; Yuzu, a tart citrus; and Lily of the Valley, a fresh green floral. A simple way to try three scents, or a ready-made gift or travel set.'),
('signature-diamond-100ml-15ml-eau-de-parfum-set', 'Signature Diamond Eau de Parfum 100ml + 15ml',
 'A clean, sweet eau de parfum in a 100ml bottle with a 15ml spray: citrus and fruity notes, then soft florals and amber, on vanilla, musk and creamy woods. Its listed notes match Signature Aura, Opal and Paradiso, so message us if you want to compare them.'),
('signature-paradiso-edp-100ml-15ml-refillable-travel-spray', 'Signature Paradiso Eau de Parfum 100ml + 15ml',
 'A fruity, woody eau de parfum in a 100ml bottle with a 15ml refillable travel spray: citrus and fruity notes, then soft florals and amber, on vanilla, musk and creamy woods. Easy for everyday wear; message us to compare it with Signature Aura and Opal.'),
('sap-vert-club-extrait-de-parfum-100ml', 'SAP Vert Club Extrait de Parfum',
 'A green, woody extrait de parfum in a 100ml spray: bergamot, a citrus accord and aromatic greens, then green notes, cedarwood and soft spices, on amber, musk and vetiver. Fresh but with depth, it suits daytime, the office and spring and summer evenings.'),
('fumeri-style-33-unisex-eau-de-parfum-100ml', 'Fumeri Style 33 Unisex Eau de Parfum',
 'A unisex eau de parfum in a 100ml spray: bergamot, a citrus accord and aromatic notes, then soft spices, cedarwood and amber, on musk, sandalwood and vanilla. Fresh at the start and creamy later, it moves easily from daytime to evening.'),
('vilvah-tan-protection-kit', 'Vilvah sunscreen and face mask kit',
 'A Vilvah kit of two products: Skin Finish Sunscreen SPF 50 PA+++, a water-based face sunscreen with titanium dioxide among its filters plus niacinamide and ceramides, and the Milk Mud Mask, a kaolin clay mask with liquorice root, oat milk and saffron. Patch test first.'),
('vilvah-everyday-care-milk-kit', 'Vilvah Everyday Care Milk Kit',
 'A Vilvah kit of three: Milk Face Toner (rice milk, glycolic acid), Milk Drops serum (aloe vera, hyaluronic acid, alpha arbutin, rice milk) and Melt-in-Milk Sunscreen SPF 50 (soy milk, carrot seed). Toner and serum by day, sunscreen last; use SPF with the glycolic toner.'),
('vilvah-oil-control-kit', 'Vilvah face wash and clay mask kit',
 'A Vilvah kit of two products: the Milk Powder Face Wash, a powder cleanser with corn starch, rice powder, rice milk and oat flour, and the Milk Mud Mask, a kaolin clay mask with liquorice root, oat milk and saffron. Use the mask once or twice a week.'),
('vilvah-goat-milk-hair-kit', 'Vilvah Goat Milk Hair Kit',
 'A Vilvah wash-day kit for dry hair: Goat Milk Shampoo with jasmine flower water and pea protein, and Goat Milk Hair Mask with argan oil, ceramides and vitamin E. Shampoo every wash; use the mask on mid-lengths and ends once or twice a week. Contains goat milk.'),
('vilvah-sun-protection-kit-spf-50-face-sunscreen-spf-30-lip-balm-lightweight-hydrating-sun-care-soy-milk-nourishing-oils', 'Vilvah Sun Protection Kit',
 'A Vilvah sun care kit of two: a water-based SPF 50 face sunscreen with soy milk, carrot seed and apricot extracts, and Milk Lip Balm SPF 30 PA+++ with zinc oxide and plant butters. Apply both as the last morning step and reapply through the day.'),
('vilvah-bestseller-hair-kit-goat-milk-shampoo-200ml-cream-conditioner-200ml-nourishing-frizz-control-sulfate-free-hair-care-set', 'Vilvah shampoo and conditioner kit',
 'A two-step Vilvah wash kit: Goat Milk Shampoo with jasmine flower water and pea protein, and Cream Conditioner with tucuma butter, broccoli seed oil and aloe vera. Shampoo, then leave the conditioner on mid-lengths and ends for two to three minutes. Contains goat milk.'),
]

def main():
    rows = []
    for h, name, txt in QA:
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": BANNED.findall(txt),
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    json.dump(rows, open("docs/seo/quick_answers_2026-12-23b.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers, wave 12 (23 Dec 2026)", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-23b.md", "w").write("\n".join(md))
    print(len(rows), "notes;", min(r["words"] for r in rows), "-", max(r["words"] for r in rows), "words; flagged:",
          [(r["name"], r["flags"]) for r in rows if r["flags"]])

if __name__ == "__main__":
    main()

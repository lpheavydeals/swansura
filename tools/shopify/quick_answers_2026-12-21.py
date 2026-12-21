"""Quick answers, eighth wave: the next 50 product pages without a note (user, 21 Dec 2026: 'Add quick answers to the
next 50 products'). 46 from the 8 Dec Search Console export by impressions (skipping pages with a note, sold out,
photo-less, retired), plus 4 by Semrush volume (Deyga Charcoal Detox mask, Tom Ford Black Orchid + Oud Wood,
Paco 1 Million 200ml), because the export had no more eligible pages. Same rules as quick_answers_2026-12-19.py.

Usage: python3 tools/shopify/quick_answers_2026-12-21.py -> docs/seo/quick_answers_2026-12-21.{json,md}
"""
import json, re, sys
sys.path.insert(0, "tools/shopify")
from quick_answers_2026_12_19_common import BANNED  # noqa: E402

QA = [
('inaaya-jasim-eau-de-parfum-100ml', 'Inaaya Jasim',
 'A warm, spiced amber eau de parfum for men and women: pink pepper, chestnut and clove, then amber and sage, on tonka bean and vanilla. It comes in a 100ml spray and suits crisp autumn days, weekend dinners and the festive season.'),
('lattafa-khamrah-qahwa-eau-de-parfum-100ml', 'Lattafa Khamrah Qahwa',
 'A sweet, spiced coffee eau de parfum for men and women: cinnamon, cardamom and ginger, then praline, candied fruits and white flowers, on coffee, vanilla, tonka bean, benzoin and musk. It comes in a 100ml spray for autumn, winter and evenings.'),
('mugler-cologne-fly-away-eau-de-toilette-10ml', 'Mugler Cologne Fly Away',
 'A bright, green eau de toilette for men and women in a pocket-sized 10ml spray: grapefruit, then a leafy cannabis note (a scent note only), on dry vetiver. It suits warm weather, daytime plans and the office, and slips easily into a bag.'),
('inaaya-shajah-eau-de-parfum-100ml', 'Inaaya Shajah',
 'A soft, fruity floral eau de parfum for men and women: mandarin, heliotrope and orchid, then tropical fruits and white flowers, on vanilla, musk, sandalwood and amber. It comes in a 100ml spray for everyday wear, relaxed weekends and cooler days.'),
('paco-rabanne-miniature-eau-de-parfum-set-8-x-2ml', 'Paco Rabanne Miniature Set 8 x 2ml',
 'A set of eight 2ml Paco Rabanne eau de parfum minis for men and women: Mesh Metal, Silver Skin, Midnight Sex, Rose 1969, Night Soul, Armure Mara, After Club and Oud Montaigne. A handy way to try the range, and a neat gift.'),
('bath-shower-oil-with-roman-chamomile-cornish-lavender', 'anatomē Bath & Shower Oil',
 'A 150ml anatomē oil for the bath or shower, with jojoba, coconut and sunflower oils and a soft herbal and floral scent of Roman chamomile, lavender, clary sage and rose. Smooth over damp skin after showering, or add to running bath water.'),
('etienne-aigner-first-class-explorer-eau-de-toilette-100ml-men-s-woody-aromatic-fragrance', 'Etienne Aigner First Class Explorer',
 'A woody aromatic eau de toilette for men: citrus and aromatic herbs, then spices and woods, on amber, musk and woods. It comes in a 100ml spray, an easy choice for the office, weekends and warmer days, with enough warmth for a cooler evening.'),
('fumeri-blue-for-men-eau-de-parfum-100ml', 'Fumeri Blue For Men',
 'A fresh aromatic eau de parfum for men: bergamot, grapefruit and a marine accord, then lavender, ginger and aromatic spices, on amber, cedarwood and musk. It comes in a 100ml spray, a clean everyday choice for work, weekends and warmer months.'),
('chopard-gardens-of-paradise-discovery-set-4x10ml-luxury-unisex-eau-de-parfum-gift-set', 'Chopard Gardens of Paradise Discovery Set',
 'A discovery set of four 10ml Chopard eau de parfum sprays for men and women: Orange Mauresque, Miel d’Arabie, Jasmin Moghol and Rose Seljuke, 40ml in all. A good way to try the whole Gardens of Paradise collection, for travel or as a gift.'),
('deyga-tea-tree-facial-toner-100ml', 'Deyga Tea Tree Facial Toner',
 'A 100ml Deyga face toner with a short ingredient list: distilled water, tea tree and mulethi (liquorice root). After cleansing, mist or sweep it over the face with a cotton pad, then follow with serum and moisturiser. Patch test first, as it contains tea tree.'),
('franck-olivier-one-kiss-women-eau-de-parfum-75ml', 'Franck Olivier One Kiss',
 'A sweet floral eau de parfum for women: mandarin and pear, then jasmine and lily of the valley, on vanilla and praline. It comes in a 75ml spray and suits date nights, celebrations and cooler months, while staying bright enough for daytime.'),
('signature-ambre-eau-de-parfum-100ml-15ml-funnel-unisex', 'Signature Ambre',
 'A warm amber eau de parfum for men and women: citrus and soft spices, then amber and woody notes, on musk and warm woods. The set holds a 100ml bottle, a 15ml travel bottle and a funnel, for cooler months, evenings and smart occasions.'),
('signature-onyx-eau-de-parfum-100ml-15ml-funnel-unisex', 'Signature Onyx',
 'A smoky, woody eau de parfum for men and women: aromatic notes and fresh citrus, then amber, soft spices and smoky woods, on vanilla, musk and sandalwood. The set holds a 100ml bottle, a 15ml travel bottle and a funnel, for evenings and colder weather.'),
('sleep-pillow-spray-roman-chamomile-28-botanical-extracts-anatome', 'anatomē Roman Chamomile Pillow Spray',
 'A pillow spray from anatomē with Roman chamomile and 28 botanical extracts, including lavender, sage, rose and blue tansy, for a soft herbal and floral scent. Mist lightly over pillows and bed linen before bedtime, not on the skin. Comes in 30ml and 50ml.'),
('superior-lip-butter-large-50ml', 'Highborn London Superior Lip Butter 50ml',
 'A rich Highborn London lip butter in a large 50ml jar, made with RSPO-certified organic palm oil. Smooth a little over the lips as part of your daily routine and again whenever they feel dry, so they feel soft and conditioned. A smaller 15ml jar is also available.'),
('abercrombie-fitch-naturally-fierce-eau-de-parfum-50ml-women-s-floral-woody-fragrance', 'Abercrombie & Fitch Naturally Fierce',
 'A fresh floral woody eau de parfum for women: cactus water, agave and sunflower, then frangipani, orange blossom and coconut, on sandalwood, moss and vetiver. It comes in a 50ml spray for the office, weekend lunches and spring and summer days.'),
('calvin-klein-my-euphoria-eau-de-parfum-10ml-miniature-women-s-floral-gourmand-fragrance', 'Calvin Klein My Euphoria 10ml',
 'A sweet, fruity floral eau de parfum for women in a 10ml miniature: blackcurrant and pink pepper, then orchid, rose and jasmine, on vanilla, amber and woods. It suits evenings and cooler months, and the small bottle makes a handy stocking filler.'),
('deyga-spirulina-matcha-face-pack-150g', 'Deyga Spirulina Matcha Face Pack',
 'A 150g green powder face pack from Deyga, blended from spirulina, matcha, neem and moringa leaf and aloe vera powder. Mix one or two teaspoons with water or rose water, leave on clean skin for 10 to 15 minutes, then rinse. Use once or twice a week.'),
('deyga-vitamin-c-daily-glow-combo', 'Deyga Vitamin C combo',
 'A two-step Deyga kit: the Vitamin C Foaming Face Wash and the 10% Vitamin C Face Serum, both made with ascorbyl glucoside (a vitamin C form) and citrus extracts. Cleanse, then apply the serum, followed by moisturiser and sunscreen by day. Both contain added fragrance.'),
('elie-saab-la-collection-des-essences-no-4-oud-eau-de-parfum-100ml-luxury-unisex-oud-fragrance', 'Elie Saab No. 4 Oud',
 'A rich oud eau de parfum for men and women from Elie Saab’s La Collection des Essences: oud with spices and woody accords, on amber, resins and musk. It comes in a 100ml spray and suits autumn, winter and evening dinners, and makes a gentle first oud.'),
('glowguard-spf30-anti-ageing-moisturiser', 'Highborn London SPF 30 Moisturiser',
 'A daily Highborn London face moisturiser with SPF 30 and non-nano zinc oxide as its UV filter, plus niacinamide, aloe, glycerin and plant oils. Apply about 3ml to face and neck before going out in the sun and reapply through the day. Comes in 30ml and 50ml; vegan.'),
('hugo-boss-hugo-man-eau-de-toilette-125ml-for-men', 'Hugo Boss HUGO Man',
 'A fresh, green eau de toilette for men: green apple and citrus, then herbal notes, on woody notes. It comes in a 125ml spray in the newer packaging, an easy everyday choice for work, the gym bag and casual weekends, especially in spring and summer.'),
('lattafa-teriaq-eau-de-parfum-100ml', 'Lattafa Teriaq',
 'A sweet but dark eau de parfum for men and women: caramel, bitter almond, pink pepper and apricot, then honey, rhubarb, rose and white flowers, on leather, vanilla, musk, vetiver and labdanum. It comes in a 100ml spray for evenings and colder weather.'),
('maison-alhambra-coral-blush-eau-de-parfum-80ml', 'Maison Alhambra Coral Blush',
 'A fruity, boozy eau de parfum for men: peach, blood orange, cardamom and heliotrope, then rum, cognac, davana and jasmine, on patchouli, vanilla, sandalwood, tonka bean and resins. It comes in an 80ml spray for cold weather, evenings and special occasions.'),
('mercedes-benz-trio-nomade-eau-de-parfum-set-land-sea-air-3-x-30ml', 'Mercedes-Benz Trio Nomade Set',
 'A men’s set of three 30ml Mercedes-Benz eau de parfum sprays, Land, Sea and Air, in a leather case. We do not have a note list for each scent, so message us if you want to know more. A smart gift for travel or for trying all three.'),
('signature-rose-100ml-edp-15ml-travel-spray', 'Signature Rose',
 'A rose eau de parfum for women: fresh floral accords and soft citrus, then rose petals and white florals, on musk, amber and creamy woods. It comes as a 100ml bottle with a 15ml travel spray, for daytime, the office and special occasions.'),
('thomas-kosmala-no-4-sport-eau-de-parfum-100ml', 'Thomas Kosmala No. 4 Sport',
 'A crisp citrus eau de parfum for men and women: bergamot, grapefruit and lemon, then agave, melon and pineapple, on ozonic notes and seawater. It comes in a 100ml spray, an easy pick after the gym, on summer walks and on busy weekdays.'),
('vilvah-foot-cream-body-lotion-kit', 'Vilvah Foot Cream & Body Lotion Kit',
 'A Vilvah kit for dry skin: Foot Care Cream 100ml with shea, mango, avocado and cocoa butters and peppermint oil, plus Milk Body Lotion 250ml with oat milk, ceramide and olive squalane. Lotion after showering, foot cream on clean feet before bed.'),
('yves-saint-laurent-yvresse-eau-de-toilette-w-80ml', 'Yves Saint Laurent Yvresse',
 'A fruity chypre eau de toilette for women: litchi and nectarine, then rose and violet, on patchouli. It comes in an 80ml spray, a classic scent that works for daytime as well as celebrations and special occasions, in any season.'),
('afnan-tribute-blue-eau-de-parfum-100ml', 'Afnan Tribute Blue',
 'A dry, spicy woody eau de parfum for men and women: bergamot, pimento and nutmeg, then cashmere wood and amber, on vetiver, incense and musk. It comes in a 100ml spray for autumn, winter, evenings out and smart occasions, and fresh enough for the office.'),
('coach-green-shower-gel-100ml-men-s-fresh-aromatic-body-wash', 'Coach Green Shower Gel',
 'A 100ml men’s shower gel scented to match Coach Green: kiwi and bergamot, then rosemary and geranium, on cedarwood and moss. Lather on wet skin and rinse; it suits mornings before work or the gym, and the small tube fits a wash bag.'),
('deyga-soft-lip-combo', 'Deyga Soft Lip Combo',
 'A Deyga lip set: a Mint Lip Scrub with sugar, plant oils and shea butter, and the Classic Beetroot Lip Balm with beetroot extract, jojoba oil, shea butter and beeswax. Scrub gently once or twice a week, then apply the balm whenever lips feel dry.'),
('franck-olivier-in-black-men-eau-de-toilette-75ml', 'Franck Olivier In Black Men',
 'A woody aromatic eau de toilette for men: mandarin, lemon, bergamot and sage, then pineapple and jasmine, on cedarwood, sandalwood and amber. It comes in a 75ml spray, a tidy choice from morning meetings to dinner, and in cooler months too.'),
('franck-olivier-sun-royal-oud-eau-de-parfum-75ml', 'Franck Olivier Sun Royal Oud',
 'A woody eau de parfum for men and women: lemon, then patchouli, rose and white woods, on vanilla. Despite the name, its listed notes include no oud. It comes in a 75ml spray for cooler months, evenings and relaxed weekends.'),
('gucci-bloom-profumo-di-fiori-eau-de-parfum-10ml-pen-spray-women-s-floral-fragrance', 'Gucci Bloom Profumo di Fiori 10ml',
 'A lush white floral eau de parfum for women in a slim 10ml pen spray: jasmine sambac and Rangoon creeper, then tuberose and ylang-ylang, on sandalwood, benzoin, orris and musk. It suits evenings, weddings and summer nights, and fits a clutch bag.'),
('philipp-plein-no-limits-after-shave-balm-150ml-men-s-grooming-fragrance-care', 'Philipp Plein No Limits After Shave Balm',
 'A 150ml men’s after shave balm scented to match Philipp Plein No Limits: spicy citrus and aromatic notes, then leather and dark woods, on amber, vanilla and musk. After shaving, warm a little between your palms and smooth over the face and neck.'),
('roberto-cavalli-florence-eau-de-parfum', 'Roberto Cavalli Florence',
 'A bright, fruity floral eau de parfum for women: black currant and tangerine, then orange, grapefruit and hibiscus seed blossoms, on patchouli, musk and amber. It comes in 50ml and 75ml sprays for spring and summer days, lunches and holidays.'),
('tous-touch-the-luminous-gold-eau-de-toilette-50ml', 'Tous Touch The Luminous Gold',
 'A bright floral eau de toilette for women: lemon and pink pepper, then jasmine and tuberose, on amber, musk and patchouli. It comes in a 50ml spray, a sunny everyday choice for work and spring or summer days, and polished enough for an evening out.'),
('acqua-di-parma-colonia-essenza-deodorant-stick-75ml', 'Acqua di Parma Colonia Essenza Deodorant Stick',
 'A 75ml men’s deodorant stick with the citrus aromatic scent of Colonia Essenza: lemon, orange, bergamot and petitgrain, then rosemary, rose and clove, on patchouli, white musk and amber. Use daily, alone or alongside the Colonia Essenza fragrance.'),
('de-tan-pigmentation-combo-natural-deygas-skincare-set-with-vitamin-c-exfoliator-charcoal-bath-bar-brightening-even-tone-duo', 'Deyga Face & Body Exfoliator + Charcoal Bath Bar kit',
 'A Deyga kit of two: the Face & Body Exfoliator, a herbal powder of lemon, neem, matcha and black rice that you mix into a paste, and the Charcoal Bath Bar with coconut oil, shea butter and activated charcoal. Use the paste two or three times a week.'),
('dolce-gabbana-devotion-eau-de-parfum-gift-set-50ml-10ml-women-s-fragrance-set', 'Dolce & Gabbana Devotion Gift Set',
 'A women’s gift set with Devotion eau de parfum in two sizes, 50ml and a 10ml travel spray. The scent is sweet and gourmand: candied citrus, then orange blossom, on Madagascar vanilla. It suits cooler months, dinners out and evenings.'),
('jean-paul-gaultier-classique-perfumed-shower-gel-200ml-women-s-body-wash', 'Jean Paul Gaultier Classique Shower Gel',
 'A 200ml women’s shower gel scented with Jean Paul Gaultier Classique: orange blossom and ginger with a powdery accord and vanilla. Lather on wet skin and rinse. It makes a soft first step before the perfume, or a lighter scent on its own.'),
('vilvah-charcoal-face-mask-100ml-activated-charcoal-aloe-vera-tea-tree-hydrosol-for-acne-dark-spots-pore-minimising-natural-skincare-for-oily-acne-prone-skin', 'Vilvah Charcoal Face Mask',
 'A 100ml rinse-off Vilvah face mask with activated charcoal, aloe vera and tea tree hydrosol, for oily and combination skin. Spread a thin layer on clean skin, leave for about 10 minutes, rinse and follow with toner and moisturiser. Use once or twice a week.'),
('vilvah-herbal-shampoo-250ml', 'Vilvah Herbal Shampoo 250ML',
 'The Vilvah Herbal Shampoo in a 250ml bottle, with coconut-derived cleansers, basil leaf water, neem leaf extract, tangerine oil, keratin and panthenol. Work into a wet scalp, run the lather through to the ends, rinse well and condition if your lengths feel dry.'),
('dolce-gabbana-devotion-eau-de-parfum-100ml-luxury-women-s-gourmand-fragrance', 'Dolce & Gabbana Devotion 100ml',
 'A sweet gourmand eau de parfum for women with three clear notes: candied citrus, then orange blossom, on Madagascar vanilla. It comes in a 100ml spray and suits autumn, winter, evenings and celebrations, and makes an easy gift for vanilla lovers.'),
('vilvah-am-brightening-kit', 'Vilvah AM Brightening Kit',
 'A Vilvah morning kit of two: Milk Drops Serum, with aloe, hyaluronic acid and rice milk extract, and Skin Finish Sunscreen SPF 50 PA+++. Pat a few drops of serum onto clean skin, then apply the sunscreen as the last step, and reapply it through the day.'),
('deyga-charcoal-detox-face-mask-100g', 'Deyga Charcoal Detox Face Mask',
 'A 100g wash-off Deyga face mask with activated charcoal, tea tree and jasmine hydrosols, guar gum and glycerine, for oily and combination skin. Smooth a thin layer over clean, damp skin, rinse before it dries completely and follow with moisturiser, once or twice a week.'),
('tom-ford-black-orchid-parfum-100ml-unisex', 'Tom Ford Black Orchid Parfum',
 'A deep, dark parfum for men and women: truffle and plum, then rum, ylang-ylang and black orchid, on patchouli. It comes in a 100ml spray, stronger than the eau de parfum, and suits evenings, special occasions and autumn and winter.'),
('tom-ford-oud-wood-eau-de-parfum-50ml-unisex', 'Tom Ford Oud Wood',
 'A smooth, smoky woody eau de parfum for men and women: oud wood with rosewood and cardamom, softened by sandalwood, vetiver, tonka bean and amber. Listed in 30ml and 50ml sprays, it is quiet enough for work and suits dinners and cool weather.'),
('paco-rabanne-1-million-eau-de-toilette-200ml', 'Paco Rabanne 1 Million 200ml',
 'A spicy, warm eau de toilette for men: blood mandarin, grapefruit and mint, then cinnamon and rose, on amber, leather, woods and Indian patchouli. It comes in a large 200ml bottle and suits nights out, parties and colder weather, and works by day too.'),
]

def main():
    rows = []
    for h, name, txt in QA:
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": BANNED.findall(txt),
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    json.dump(rows, open("docs/seo/quick_answers_2026-12-21.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers, wave 8 (21 Dec 2026)", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-21.md", "w").write("\n".join(md))
    print(len(rows), "notes;", min(r["words"] for r in rows), "-", max(r["words"] for r in rows), "words; flagged:",
          [(r["name"], r["flags"]) for r in rows if r["flags"]])

if __name__ == "__main__":
    main()

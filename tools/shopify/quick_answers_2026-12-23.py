"""Quick answers, eleventh wave: the next 50 product pages without a note (user, 23 Dec 2026: 'Add quick answers to the
next 50 products'). Same picking as wave 9 (quick_answers_2026-12-22.py): in-stock, photographed products without a
note, ranked by Semrush UK volume (ranked sheet of 10 Nov, matched by title), skipping waves 9 and 10. Claim-named products
are named by type or contents only (no 'glow' / 'brightening' / sleep claims).

Usage: python3 tools/shopify/quick_answers_2026-12-23.py -> docs/seo/quick_answers_2026-12-23.{json,md}
"""
import json, re, sys
sys.path.insert(0, "tools/shopify")
from quick_answers_2026_12_19_common import BANNED  # noqa: E402

QA = [
('elie-saab-le-parfum-bridal-eau-de-parfum-90ml-women-s-floral-amber-fragrance', 'Elie Saab Le Parfum Bridal Eau de Parfum',
 'A white floral eau de parfum for women in a 90ml spray: orange blossom, neroli and mandarin, then gardenia, ylang-ylang and vanilla, on musk, amber and benzoin. Inspired by Elie Saab bridal couture, it suits weddings, celebrations and spring or summer occasions.'),
('maison-alhambra-leonie-libbra-eau-de-parfum-100ml', 'Maison Alhambra Leonie (Libbra) Eau de Parfum',
 'A unisex eau de parfum in a 100ml spray that pairs lavender with orange blossom: mandarin, black currant and petitgrain open it, jasmine follows, and vanilla, musk, cedar and ambergris make a soft base. Clean but warm, it works for the office and evenings alike.'),
('afnan-supremacy-gold-eau-de-parfum-100ml', 'Afnan Supremacy Gold Eau de Parfum',
 'A warm, spiced unisex eau de parfum in a 100ml spray: nutmeg, cumin, violet and peach blossom, then iris and patchouli, on amber, vanilla, agarwood (oud) and benzoin. Cosy and rich, it suits autumn and winter, evenings and dressed-up occasions.'),
('thomas-kosmala-no-4-neon-eau-de-parfum-100ml', 'Thomas Kosmala No. 4 Neon Eau de Parfum',
 'A fruity citrus eau de parfum for men and women in a 100ml spray: yuzu and mandarin, then melon, mango and green galbanum, on ozonic, solar notes and aldehydes. Sunny and modern rather than sweet, it suits warm days, holidays and casual weekends.'),
('issey-miyake-leau-dissey-pure-petale-de-nectar-eau-de-toilette-90ml', "Issey Miyake L'Eau d'Issey Pure Pétale de Nectar",
 'A soft fruity floral eau de toilette for women in a 90ml spray: pear and honey, then rose and peony, on cashmeran, white musk and sandalwood. Gentle and honeyed, it suits daytime, the office, brunch and spring and summer days.'),
('armaf-miss-armaf-dazzling-eau-de-parfum-100ml', 'Armaf Miss Armaf Dazzling Eau de Parfum',
 'A fruity floral eau de parfum for women in a 100ml spray: pear, pineapple, citrus, bergamot and rose, then jasmine, gardenia and pink pepper, on vetiver, amber, vanilla, sandalwood and patchouli. Cheerful for spring and summer days, with enough body for an evening out.'),
('guess-bella-vita-rosa-body-mist-250ml', 'Guess Bella Vita Rosa Body Mist',
 'A floral body mist for women in a 250ml spray: Italian lemon, blackcurrant and quince, then jasmine, magnolia, freesia and plum skin, on orris, moss, sandalwood and vetiver. Drier and mossier than most mists, it suits the office, daytime plans and milder weather.'),
('game-of-spades-diamond-eau-de-parfum-100ml', 'Jo Milano Game of Spades Diamond Eau de Parfum',
 'A unisex eau de parfum from the Jo Milano Game of Spades collection, in a 100ml black bottle with a crystal-set silver spade. Jo Milano has not given us a note list for Diamond yet, so message us before buying if you want to know how it smells.'),
('chloe-women-s-miniature-perfume-set-4x5ml-nomade-edt-rose-tangerine-edt-chloe-edp-nomade-edp', "Chloé Women's Miniature Perfume Set 4x5ml",
 'A set of four 5ml Chloé miniatures for women: Nomade eau de toilette, Rose Tangerine eau de toilette, the signature Chloé eau de parfum and Nomade eau de parfum. A simple way to try several Chloé scents, and an easy gift or travel set.'),
('salvatore-ferragamo-tuscan-creations-la-commedia-eau-de-parfum-100ml', 'Ferragamo Tuscan Creations La Commedia Eau de Parfum',
 'A spicy woody unisex eau de parfum in a 100ml spray: bitter orange, grapefruit and cardamom, then akigalawood, nutmeg and chilli pepper, on tonka bean, amber wood, vetiver and leather. Fresh enough for daytime, with enough depth for dinners in autumn and winter.'),
('salvatore-ferragamo-signorina-eleganza-eau-de-parfum-100ml', 'Salvatore Ferragamo Signorina Eleganza Eau de Parfum',
 'A fruity floral eau de parfum for women in a 100ml spray: pear and grapefruit, then osmanthus and almond, on patchouli and leather. A little richer than a typical fruity floral, it suits evenings out, work events and the cooler half of the year.'),
('salvatore-ferragamo-pour-femme-eau-de-parfum-100ml', 'Salvatore Ferragamo Pour Femme Eau de Parfum',
 'A spicy floral eau de parfum for women in a 100ml spray: grapefruit, bergamot, cassia, star anise and green leaves, then rose, peony, carnation, iris and pepper, on sandalwood, cedar, vetiver, musk and sweet almond. It suits office days, dinners and cooler weather.'),
('ralph-lauren-polo-cologne-intense-59ml', 'Ralph Lauren Polo Cologne Intense',
 'A fresh, herbal cologne for men in a 59ml spray: basil, mint and grapefruit, then clary sage, violet leaf and thyme, on patchouli, ambroxan and vetiver. Clean rather than sweet, it suits warm weather, the office, the gym bag and smart-casual spring evenings.'),
('narciso-rodriguez-musc-noir-rose-for-her-eau-de-parfum-10ml', 'Narciso Rodriguez Musc Noir Rose For Her Eau de Parfum 10ml',
 'A rich musky floral eau de parfum for women in a 10ml spray: bergamot and pink peppercorn, then tuberose and musk, on vanilla, patchouli and suede leather. An evening floral for dinners, parties and the colder months, in a size that fits a bag.'),
('mugler-les-exceptions-mystic-aromatic-eau-de-parfum-80ml', 'Mugler Les Exceptions Mystic Aromatic Eau de Parfum',
 'A herbal woody unisex eau de parfum from Mugler Les Exceptions, in an 80ml spray: thyme, basil, clary sage and fig leaf, then grey amber, on Peru balsam and cedarwood. Green and savoury rather than sweet, it suits spring and autumn, workdays and dinners.'),
('lalique-de-lalique-eau-de-parfum-100ml', 'Lalique de Lalique Eau de Parfum',
 'A floral eau de parfum for women in a 100ml bottle: jasmine, rose, clove flower and orris root, then blackberry, pear and blackcurrant leaves, on sandalwood, vanilla and white musk. A soft, fruity floral for everyday wear, dinners and gifting.'),
('lalique-amethyst-eclat-eau-de-parfum-100ml', 'Lalique Amethyst Éclat Eau de Parfum',
 'A fruity floral eau de parfum for women in a 100ml spray: raspberry, blackcurrant and pear, then peony, rose and magnolia, on blackberry, musk and violet woodsorrel. Playful and colourful rather than heavy, it suits daytime, everyday wear and parties.'),
('maison-alhambra-salvo-eau-de-parfum-100ml', 'Maison Alhambra Salvo Eau de Parfum',
 'A peppery aromatic woody eau de parfum for men in a 100ml spray: Calabrian bergamot and pepper, then Sichuan and pink pepper, lavender, geranium, vetiver and elemi, on ambroxan, cedar and labdanum. Lively and crisp, it suits daytime, the office or a night out.'),
('guess-pink-body-mist', 'Guess Pink Body Mist',
 'A sweet, fresh body mist for women in 125ml or 250ml: strawberry, green apple, bergamot and mandarin, then peach, freesia, jasmine, magnolia and peony, on ambergris, cedarwood, oakmoss and musk. Light enough to spray over skin and clothes on everyday spring and summer days.'),
('guess-love-passion-kiss-body-mist-250ml', 'Guess Love Passion Kiss Body Mist',
 'A sweet, playful body mist for women in a 250ml spray: raspberry, orange and grapefruit, then jasmine, plumeria and nectarine, on musk, violet and vanilla. Lighter than an eau de toilette, it suits warm summer days, weekends and spraying after a shower.'),
('relax-sleep-chamomile-bath-salts', 'anatomē Chamomile Bath Salts',
 'A 480g blend of natural salts and organic botanicals from anatomē, with chamomile named on the pack, sold in a jar for the bathroom shelf or a pouch for gifting and topping up. Scatter a handful into a warm running bath and swirl to dissolve. Patch test first.'),
('thomas-kosmala-wild-stride-eau-de-parfum-100ml', 'Thomas Kosmala Wild Stride Eau de Parfum',
 'A green, earthy eau de parfum for men and women in a 100ml spray: bergamot and galbanum, then pineapple and woody notes, on oakmoss, olibanum (frankincense) and patchouli. Leafy and mossy rather than sweet, it suits daytime, the office and cooler evenings.'),
('thomas-kosmala-no-9-bukhoor-elixir-de-parfum-100ml', 'Thomas Kosmala No. 9 Bukhoor Elixir de Parfum',
 'A smoky, woody amber elixir de parfum for men and women in a 100ml spray: woody notes, then smoke, on agarwood (oud), amber and musk. Dark and resinous with an incense feel, it suits cool evenings, autumn and winter, long dinners and special occasions.'),
('thomas-kosmala-exsupero-eau-de-parfum-100ml', 'Thomas Kosmala Exsupero Eau de Parfum',
 'A green, woody unisex eau de parfum in a 100ml spray: orange, pink pepper and vetiver, then grass and green notes, on sandalwood, musk and patchouli. Crisp and outdoorsy, like cut grass with a citrus edge, it suits daytime, the office and the warmer months.'),
('salvatore-ferragamo-signorina-in-fiore-eau-de-toilette-100ml', 'Salvatore Ferragamo Signorina In Fiore Eau de Toilette',
 'A light fruity floral eau de toilette for women in a 100ml spray: nashi pear sorbet and pomegranate, then cherry blossom and jasmine, on white musk and sandalwood. Crisp and airy, it suits spring, summer, daytime plans and casual weekends, or a first perfume.'),
('salvatore-ferragamo-incanto-shine-eau-de-toilette-50ml', 'Salvatore Ferragamo Incanto Shine Eau de Toilette',
 'A juicy fruity floral eau de toilette for women in a 50ml spray: pineapple, passionfruit and bergamot, then peach, pink peony and freesia, on musk, cedar and amber. Cheerful and easy, it suits warm days, holidays, weekends and daytime wear.'),
('salvatore-ferragamo-intense-leather-eau-de-parfum-gift-set-100ml-10ml-100ml', 'Salvatore Ferragamo Intense Leather Gift Set',
 'A gift set for men with Intense Leather eau de parfum 100ml, a 10ml travel spray and a 100ml shampoo and shower gel. The scent: mandarin, pink pepper and sage, then apple and orris, on oakmoss, leather and musk. Suits cooler months and dressier evenings.'),
('mugler-cologne-love-you-all-eau-de-toilette-10ml', 'Mugler Cologne Love You All Eau de Toilette 10ml',
 'A soft unisex eau de toilette in a 10ml spray, built on three notes: blue licorice, white amber and musk. Slightly sweet and skin-like rather than citrusy, it suits everyday wear and the office, layers under a heavier evening scent and fits a bag or desk drawer.'),
('mugler-cologne-heal-your-mind-eau-de-toilette-10ml', 'Mugler Cologne lavender eau de toilette 10ml',
 'A men\u2019s eau de toilette in a 10ml spray from the Mugler Cologne line, built on three notes: lavender, hazelnut and vanilla. Herbal at first, then toasted and smooth, it suits cooler months and evenings, and is light enough for daytime too.'),
('mugler-cologne-blow-it-up-eau-de-toilette-10ml', 'Mugler Cologne Blow It Up Eau de Toilette 10ml',
 'A fresh, fruity unisex eau de toilette in a 10ml spray, built on three notes: sorbet, vetiver and black currant. Icy and sweet at first, then grassy with a tart berry finish, it suits hot days, after the gym and casual weekends, for men and women.'),
('issey-miyake-leau-dissey-eau-magnolia-eau-de-toilette-intense', "Issey Miyake L'Eau d'Issey Eau & Magnolia Eau de Toilette Intense",
 'A fresh, airy floral for women in 50ml or 100ml: bergamot, then magnolia and rose, on sandalwood and musk. A short, clear note list keeps the magnolia at the centre, and it suits the office, spring mornings, warm afternoons and quiet dinners.'),
('maison-alhambra-pink-shimmer-secret-intense-eau-de-parfum-100ml', 'Maison Alhambra Pink Shimmer Secret Intense Eau de Parfum',
 'A sweet unisex eau de parfum in a 100ml spray, built on three notes: cherry, red peony and vanilla. Fruity and creamy rather than smoky, it suits casual days, weekends and relaxed evenings, and the vanilla keeps it cosy in spring and autumn.'),
('maison-alhambra-galatea-eau-de-parfum-100ml', 'Maison Alhambra Galatea Eau de Parfum',
 'A herbal, leathery unisex eau de parfum in a 100ml spray: fruits, mate, cypress, thyme and green notes, then rose, orris and jasmine, on leather, Virginia cedar, vetiver, vanilla and amber. It moves easily from daytime plans to dinner and suits autumn.'),
('maison-alhambra-como-moiselle-eau-de-parfum-100ml', 'Maison Alhambra Como Moiselle Eau de Parfum',
 'A sunny floral eau de parfum for women in a 100ml spray: orange, mandarin, bergamot and orange blossom, then Turkish rose, jasmine, mimosa and ylang-ylang, on patchouli, white musk, vanilla and tonka bean. It suits spring days, brunch, the office and evenings.'),
('maison-alhambra-athena-eau-de-parfum-100ml', 'Maison Alhambra Athena Eau de Parfum',
 'A herbal, leathery unisex eau de parfum in a 100ml spray: yerba mate, cypress, thyme, saffron and fruits, then jasmine, iris and rose, on amber, leather, vanilla, musk, vetiver and cedarwood. Balanced for daily wear, with depth for autumn evenings.'),
('armaf-club-de-nuit-private-key-to-my-success-extrait-de-parfum-100ml', 'Armaf Club de Nuit Private Key To My Success Extrait de Parfum',
 'A spicy, woody extrait de parfum for men and women in a 100ml spray: ginger, bergamot and red chilli pepper, then spices and lavender, on akigalawood and vetiver. Clean and peppery rather than sweet, it suits the office, meetings and cooler days.'),
('armaf-club-de-nuit-private-key-to-my-love-extrait-de-parfum-100ml', 'Armaf Club de Nuit Private Key To My Love Extrait de Parfum',
 'A fruity, musky extrait de parfum for men and women in a 100ml spray: peach, pear, passionfruit and cassis, then lily of the valley, white wood and amberwood, on musk, sandalwood, patchouli and vanilla. It suits spring and summer days, dates and weekends away.'),
('armaf-club-de-nuit-private-key-to-my-life-extrait-de-parfum-100ml', 'Armaf Club de Nuit Private Key To My Life Extrait de Parfum',
 'A fruity floral, woody extrait de parfum for men and women in a 100ml spray: grapefruit, bergamot, pink and black pepper, melon and pineapple, then rose, jasmine, freesia and magnolia, on white musk, patchouli, amber and leather. It suits everyday wear and gifting.'),
('armaf-club-de-nuit-private-key-to-my-dreams-extrait-de-parfum-100ml', 'Armaf Club de Nuit Private Key To My Dreams Extrait de Parfum',
 'A spicy, aromatic extrait de parfum for men and women in a 100ml spray: pink and black pepper, cardamom and pineapple leaf, then lavender, orange blossom, geranium and apple, on leather, vanilla, cedarwood and vetiver. It suits cool evenings and smart occasions.'),
('guess-love-nirvana-dream-body-mist-250ml', 'Guess Love Nirvana Dream Body Mist',
 'A fruity floral body mist for women in a 250ml spray: plum, raspberry and apple, then violet, freesia and jasmine, on sandalwood, ambergris and vanilla. Lighter than an eau de toilette, it suits weekends, warm days and relaxed plans, and makes a cheerful gift.'),
('guess-amore-venezia-eau-de-toilette-100ml', 'Guess Amore Venezia Eau de Toilette',
 'A powdery floral unisex eau de toilette in a 100ml spray: Calabrian bergamot, pink pepper and juniper berry, then orris, rose and peony, on olibanum, suede and vanilla. Crisp at first and velvety later, it suits the office, daytime plans and evenings out.'),
('franck-olivier-sun-java-rose-oud-eau-de-parfum-75ml', 'Franck Olivier Sun Java Rose Oud Eau de Parfum',
 'A rose and oud unisex eau de parfum in a 75ml spray: bergamot, orange and blackcurrant, then rose, jasmine and ylang-ylang, on oud, amber, sandalwood and vanilla. Bright at first and warm later, it suits evenings, special occasions and cooler weather.'),
('nina-ricci-nina-illusion-eau-de-parfum-50ml-women-s-floral-fruity-fragrance', 'Nina Ricci Nina Illusion Eau de Parfum',
 'A fruity floral eau de parfum for women in a 50ml spray: citrus, apple and fruity accords, then jasmine and floral accords, on vanilla, musk and woods. Sweet but not heavy, it suits brunch, shopping trips and nights out, and makes an easy gift.'),
('trussardi-pure-jasmine-eau-de-parfum-90ml-women-s-floral-fragrance', 'Trussardi Pure Jasmine Eau de Parfum',
 'A white floral eau de parfum for women in a 90ml spray: bergamot, pistachio and neroli, then jasmine and champaca, on vanilla, sandalwood and patchouli. Polished with a warm base, it suits spring and summer evenings, dinners and weddings.'),
('lancome-idole-now-eau-de-parfum-florale-50ml-women-s-floral-fragrance', 'Lancôme Idôle Now Eau de Parfum Florale',
 'A floral eau de parfum for women in a 50ml spray, built on three notes: rose, orchid and vanilla. Clean and easy to read, it suits work, weekends and spring and summer plans, and the vanilla gives it enough warmth for evenings.'),
('kenneth-cole-moonlight-blue-eau-de-toilette-100ml-men-s-fresh-woody-fragrance', 'Kenneth Cole Moonlight Blue Eau de Toilette',
 'A fresh, woody eau de toilette for men in a 100ml spray: citrus and fresh aromatic notes, then herbs, spices and a floral thread, on woods, musk and amber. Easy and uncomplicated, it suits the office, weekends and warmer weather, or a first signature scent.'),
('givenchy-gentleman-originale-eau-de-toilette-100ml-men-s-woody-aromatic-fragrance', 'Givenchy Gentleman Originale Eau de Toilette',
 'A classic woody aromatic eau de toilette for men in a 100ml spray: bergamot, tarragon and cinnamon, then patchouli, vetiver and cedarwood, on leather, oakmoss and musk. Tailored and traditional, it goes well with a suit, smart evenings and autumn and winter.'),
('dunhill-signature-collection-mongolian-cashmere-eau-de-parfum-100ml-men-s-woody-amber-fragrance', 'Dunhill Signature Collection Mongolian Cashmere',
 'A soft, woody amber eau de parfum for men in a 100ml spray: aromatic spices and fresh accords, then cashmere wood, cedarwood and warm spices, on amber, musk and resins. Cosy and easy-going, it suits winter weekends, chilly commutes and relaxed evenings.'),
('dunhill-desire-silver-eau-de-toilette-100ml-men-s-fresh-woody-fragrance', 'Dunhill Desire Silver Eau de Toilette',
 'A fresh, clean eau de toilette for men in a 100ml spray: citrus and fresh aromatic notes, then spices and herbal accords, on musk, amber and woods. The fresh side of Desire, it suits office days, spring and summer, and smart daytime plans.'),
('dunhill-desire-gold-eau-de-toilette-100ml-men-s-woody-spicy-fragrance', 'Dunhill Desire Gold Eau de Toilette',
 'A warm, spicy eau de toilette for men in a 100ml spray: citrus and spices, then aromatic accords and woods, on amber, musk and woody notes. The warmer take on Desire, it suits autumn and winter, evenings out, weekends and casual days.'),
]

def main():
    rows = []
    for h, name, txt in QA:
        rows.append({"handle": h, "name": name, "text": txt, "words": len(txt.split()), "flags": BANNED.findall(txt),
                     "html": f'<p class="sw-qa"><strong>Quick answer:</strong> {txt.replace("&", "&amp;")}</p>'})
    json.dump(rows, open("docs/seo/quick_answers_2026-12-23.json", "w"), ensure_ascii=False, indent=1)
    md = ["# Quick answers, wave 11 (22 Dec 2026)", ""]
    for i, r in enumerate(rows, 1):
        md += [f"**{i}. {r['name']}** ({r['words']} words){'  ⚠ ' + ', '.join(r['flags']) if r['flags'] else ''}", "", r["text"], ""]
    open("docs/seo/quick_answers_2026-12-23.md", "w").write("\n".join(md))
    print(len(rows), "notes;", min(r["words"] for r in rows), "-", max(r["words"] for r in rows), "words; flagged:",
          [(r["name"], r["flags"]) for r in rows if r["flags"]])

if __name__ == "__main__":
    main()

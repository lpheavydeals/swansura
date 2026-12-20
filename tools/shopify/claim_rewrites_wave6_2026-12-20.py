"""Rewrite the eight wave-6 descriptions that still carried claims under the quick answer (user, 20 Dec 2026:
'Yes, rewrite those nine descriptions without the claims'; the list held eight products).
Usage: python3 claim_rewrites_wave6_2026-12-20.py <mf.json> <out.json>
Bodies = 'after' of docs/backups/quick_answers_before_2026-12-20.json. mf.json = {handle: {id, sw, pdp}}.
Keeps the sw-qa paragraph; rewrites claim text in custom.sw / custom.pdp."""
import json, re, sys
G = '<h3>Good to know</h3><ul>'
COMB = '/products/vilvah-neem-wood-comb-with-handle-eco-friendly-anti-frizz-anti-static-detangling-for-healthy-hair-all-hair-types-gentle-scalp-care-set-of-2'
BODY = {
'deyga-2-hyaluronic-acid-serum-20ml':
 '<p>Deyga 2% Hyaluronic Acid Serum is a 20ml water-based serum built around sodium hyaluronate, the salt form of hyaluronic acid, with glycerine, panthenol, aloe and centella asiatica. It has a light, fluid texture and no added fragrance.</p>'
 '<h3>Key ingredients</h3><ul><li>Sodium hyaluronate (hyaluronic acid): holds water, so skin feels hydrated</li><li>Glycerine and butylene glycol: humectants that help keep skin feeling moist</li><li>Panthenol (pro-vitamin B5): a common conditioning ingredient</li><li>Aloe barbadensis (Kanya) leaf juice and centella asiatica (Mandukaparni) extract</li></ul>'
 '<h3>How to use</h3><p>After cleansing and toning, press a few drops into skin that is still slightly damp, morning and evening. Follow with moisturiser, and sunscreen in the day. Patch test before first use and do not use on broken skin.</p>'
 + G + '<li>20ml bottle</li><li>No added fragrance in the ingredient list</li><li>Official UK partner of Deyga, shipped from the UK</li><li>Full ingredient list on the Ingredients tab</li><li>Pairs well with: <a href="/products/deyga-pure-rose-water-toner-100-ml">Deyga Pure Rose Water Toner</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/face-serum-guide">face serums and how to layer them</a>.</p>',
'deyga-premature-greying-hair-oil-100ml':
 '<p>Deyga Premature Greying Hair Oil is a 100ml herbal hair oil: virgin coconut oil infused with amla, bakuchi, bhringaraj, haritaki, liquorice, bibhitaki, henna and moringa, herbs long used in Indian hair oiling.</p>'
 '<h3>Key ingredients</h3><ul><li>Virgin coconut oil: the base oil</li><li>Amla (Indian gooseberry), haritaki and bibhitaki: the three fruits of the classic triphala blend</li><li>Bhringaraj and bakuchi: herbs used in traditional hair oils</li><li>Henna and moringa leaf, with liquorice root</li></ul>'
 '<h3>How to use</h3><p>Warm a little oil between your palms and massage it into the scalp, then smooth the rest through the lengths. Leave it on before washing, then shampoo it out; you may need to shampoo twice. Patch test 24 hours before first use, as henna can stain light fabrics and very light hair.</p>'
 + G + '<li>100ml bottle</li><li>Coconut oil base</li><li>Official UK partner of Deyga, shipped from the UK</li><li>Full ingredient list on the Ingredients tab</li><li>Pairs well with: <a href="' + COMB + '">Vilvah Neem Wood Comb</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/hair-oil-guide">hair oils explained</a>.</p>',
'vilvah-neem-wood-comb-with-handle-eco-friendly-anti-frizz-anti-static-detangling-for-healthy-hair-all-hair-types-gentle-scalp-care-set-of-2':
 '<p>The Vilvah Neem Wood Comb comes as a set of two handcrafted combs with handles, made from neem wood. A wooden comb is a plastic-free alternative for everyday combing and detangling.</p>'
 '<h3>How to use</h3><p>Start at the ends and work up towards the roots, holding the hair above any knot so you are not pulling at the scalp. It works on dry or damp hair. Wipe it clean and let it dry fully; do not leave it soaking in water.</p>'
 + G + '<li>Set of 2 combs with handles</li><li>Neem wood</li><li>Official UK partner of Vilvah, shipped from the UK</li><li>Pairs well with: <a href="/products/vilvah-cream-conditioner-250ml">Vilvah Cream Conditioner 250ML</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/frizzy-hair-serum-oil-mask">serum, oil or mask for dry, frizzy hair</a>.</p>',
'caput-mundi-extrait-de-parfum-100ml-luxury-unisex-oud-perfume':
 '<p>Tiziana Terenzi Caput Mundi is an extrait de parfum for men and women that pairs rose with oud. Bulgarian rose and iris open it, saffron and Indian oud fill the heart, and ambergris, Cambodian oud and woods form the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Bulgarian Rose, Iris, Lily of the Valley, Cabreuva</li><li>Heart notes: Saffron, Indian Oud, Patchouli, Sandalwood, Orris</li><li>Base notes: Ambergris, Cambodian Oud, Agarwood, Cashmere Wood, Cedar</li></ul>'
 '<h3>How it wears</h3><p>The rose and iris keep the start soft and powdery before the saffron and oud take over. As an extrait it holds a higher share of perfume oil than an eau de parfum, and the dark, woody base suits evenings, special occasions and the colder months.</p>'
 + G + '<li>100ml spray</li><li>Extrait de parfum, unisex</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="/products/mancera-black-noir-eau-de-parfum-120ml-luxury-unisex-oud-tobacco-fragrance">Mancera Black Noir</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/tiziana-terenzi-perfume-guide">Tiziana Terenzi perfume compared</a>.</p>',
'signature-le-femme-gold-100ml-edp-spray':
 '<p>Signature Le Femme Gold is a women’s eau de parfum from Signature D’orient. Fruity accords and soft citrus open it, white florals form the heart, and amber, vanilla and musk give it a warm, sweet base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Fruity Accords, Soft Citrus</li><li>Heart notes: White Florals, Floral Bouquet</li><li>Base notes: Amber, Vanilla, Musk</li></ul>'
 '<h3>How it wears</h3><p>Bright and fruity at first, it settles into a soft floral middle and a vanilla and amber finish. It suits evenings, dinners and cooler months, and is easy enough for everyday wear.</p>'
 + G + '<li>100ml spray</li><li>Eau de parfum, for women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="/products/signature-musk-eau-de-parfum-100ml-15ml-funnel-unisex">Signature Musk</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/fumeri-signature-dorient-guide">Fumeri and Signature D’orient compared</a>.</p>',
'elie-saab-le-parfum-eau-de-parfum-intense-90ml-women-s-floral-amber-fragrance':
 '<p>Elie Saab Le Parfum Eau de Parfum Intense is a warmer, deeper version of Le Parfum for women. Orange blossom opens it, ylang-ylang and rose form the heart, and honey, amber and patchouli give it a golden base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Orange Blossom</li><li>Heart notes: Ylang-Ylang, Rose</li><li>Base notes: Honey, Amber, Patchouli</li></ul>'
 '<h3>How it wears</h3><p>Ylang-ylang makes the flowers creamy, and the honey and amber base gives the whole scent a warm, rounded feel. It suits evenings, dinners, special occasions and the colder months. If the original feels too light for you, this is the richer choice.</p>'
 + G + '<li>90ml spray</li><li>Eau de parfum intense, for women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="/products/elie-saab-le-parfum-eau-de-parfum-50ml-women-s-floral-amber-fragrance">Elie Saab Le Parfum</a> or <a href="/products/elie-saab-elixir-eau-de-parfum-50ml-women-s-floral-amber-fragrance">Elie Saab Elixir</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/elie-saab-perfume-guide">Elie Saab perfume compared</a>.</p>',
'jean-paul-gaultier-scandal-gold-eau-de-parfum-80ml-luxury-women-s-chypre-fragrance':
 '<p>Jean Paul Gaultier Scandal Gold is a women’s eau de parfum built on honey and spice. Honey, saffron and cardamom open it, cypriol, jasmine sambac and rose form the heart, and leather, patchouli and sandalwood make the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Honey, Saffron, Cardamom</li><li>Heart notes: Cypriol, Jasmine Sambac, Rose</li><li>Base notes: Leather, Patchouli, Sandalwood</li></ul>'
 '<h3>How it wears</h3><p>With honey, spice and leather together, this is a rich scent rather than a light one. The florals keep it from reading as purely sweet. It suits dinners, celebrations and the colder months.</p>'
 + G + '<li>80ml spray</li><li>Eau de parfum, for women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="/products/abercrombie-fitch-naturally-fierce-eau-de-parfum-50ml-women-s-floral-woody-fragrance">Abercrombie &amp; Fitch Naturally Fierce</a></li></ul>',
'korloff-paris-discovery-set-eau-de-parfum-3x10ml':
 '<p>The Korloff Discovery Set holds three 10ml eau de parfum sprays for women, so you can try three of the house’s scents before choosing a full bottle.</p>'
 '<h3>What’s in the set</h3><ul><li>Miss: described by Korloff as fresh, fruity and light</li><li>Lady: described as floral</li><li>Korlove: described as soft and warm</li></ul>'
 '<p>Korloff gives a mood for each scent rather than a note list, so message us if you would like more detail.</p>'
 + G + '<li>3 x 10ml eau de parfum sprays</li><li>For women</li><li>A handy size for travel or a small gift</li><li>100% authentic, shipped from the UK</li><li>More from <a href="/collections/korloff">Korloff</a></li></ul>',
}
HA, GR, CB = 'deyga-2-hyaluronic-acid-serum-20ml', 'deyga-premature-greying-hair-oil-100ml', 'vilvah-neem-wood-comb-with-handle-eco-friendly-anti-frizz-anti-static-detangling-for-healthy-hair-all-hair-types-gentle-scalp-care-set-of-2'
SW = {HA: {0: 'A 20ml water-based serum with sodium hyaluronate (hyaluronic acid), glycerine, panthenol, aloe and centella asiatica, with no added fragrance.',
           2: 'Press a few drops into damp skin after cleansing, morning and evening, then follow with moisturiser.',
           3: 'If your skin is sensitive, patch test before first use and do not use on broken skin.'},
      GR: {0: 'A 100ml virgin coconut oil infused with amla, bakuchi, bhringaraj, haritaki, liquorice, bibhitaki, henna and moringa.',
           1: 'Coconut oil: the base oil. Amla, haritaki and bibhitaki: the triphala fruits. Bhringaraj and henna: herbs used in Indian hair oils. Full list on the Ingredients tab.',
           2: 'Massage into the scalp and lengths before washing, then shampoo out. Patch test 24 hours before first use.',
           3: 'Patch test before first use; henna can stain light fabrics and very light hair.'},
      CB: {0: 'A set of two handcrafted neem wood combs with handles from Vilvah.', 1: 'The combs are made from neem wood; there is no ingredient list.', 2: 'Comb from the ends up to the roots, on dry or damp hair. Wipe clean and let it dry.',
           3: 'Wood is a plastic-free choice for everyday combing.'},
      'korloff-paris-discovery-set-eau-de-parfum-3x10ml': {0: 'Three 10ml eau de parfum sprays: Miss (fresh and fruity), Lady (floral) and Korlove (soft and warm), as Korloff describes them.'}}
SWG = {GR: ['Coconut oil', 'Amla', 'Bhringraj']}
PDP = {HA: {'ben': 'A 20ml water-based serum with hyaluronic acid, glycerine, panthenol and centella asiatica, with no added fragrance.', 'chips': ['Hyaluronic acid', 'Water-based', 'No added fragrance'], 'how': ['Press a few drops into damp skin after cleansing, morning and evening, then follow with moisturiser.']},
       GR: {'ben': 'A 100ml herbal hair oil of virgin coconut oil with amla, bhringaraj, henna and moringa.', 'chips': ['Hair oil', 'Coconut oil base', 'Pre-wash oil'], 'how': ['Massage into the scalp and lengths before washing, then shampoo out.']},
       CB: {'ben': 'A set of two handcrafted neem wood combs with handles, a plastic-free choice for everyday combing.', 'chips': ['Neem wood', 'Set of 2']},
       'caput-mundi-extrait-de-parfum-100ml-luxury-unisex-oud-perfume': {'ben': 'An extrait de parfum for men and women: Bulgarian rose and iris, saffron and oud, on ambergris and woods.'},
       'signature-le-femme-gold-100ml-edp-spray': {'ben': 'A women’s eau de parfum: fruity accords and soft citrus, white florals, on amber, vanilla and musk.'},
       'elie-saab-le-parfum-eau-de-parfum-intense-90ml-women-s-floral-amber-fragrance': {'ben': 'A warmer version of Elie Saab Le Parfum for women: orange blossom, ylang-ylang and rose, on honey, amber and patchouli.', 'chips': ['Floral family', 'For her', 'Eau de parfum']},
       'jean-paul-gaultier-scandal-gold-eau-de-parfum-80ml-luxury-women-s-chypre-fragrance': {'ben': 'A women’s eau de parfum of honey and spice: saffron and cardamom, jasmine and rose, on leather, patchouli and sandalwood.'},
       'korloff-paris-discovery-set-eau-de-parfum-3x10ml': {'ben': 'Three 10ml Korloff eau de parfum sprays for women: Miss, Lady and Korlove.'}}
SEO = {'korloff-paris-discovery-set-eau-de-parfum-3x10ml': 'Buy Korloff Paris Discovery Set Eau De Parfum 3x10ML at Swansura UK. Three women’s eaux de parfum. 100% authentic, free UK delivery over £40.'}
mf = json.load(open(sys.argv[1]))
bk = {r['handle']: r for r in json.load(open('docs/backups/quick_answers_before_2026-12-20.json'))}
out = []
for h, body in BODY.items():
    cur = bk[h]['after']; qa = re.match(r'<p class="sw-qa">.*?</p>', cur).group(0)
    sw = json.loads(mf[h]['sw']); pdp = json.loads(mf[h]['pdp'])
    sw2 = dict(sw); a = list(sw.get('a', []))
    for i, t in SW.get(h, {}).items(): a[i] = t
    sw2['a'] = a
    if h in SWG: sw2['g'] = SWG[h]
    pdp2 = dict(pdp); pdp2.update(PDP.get(h, {}))
    out.append({'id': mf[h]['id'], 'handle': h, 'before': {'body': cur, 'sw': sw, 'pdp': pdp, 'seo': mf[h].get('seo')},
                'after': {'body': qa + body, 'sw': sw2, 'pdp': pdp2, 'seo': SEO.get(h)}})
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)

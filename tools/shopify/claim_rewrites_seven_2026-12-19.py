"""Rewrite 7 descriptions that still carried claims under their quick answers (19 Dec 2026).
Usage: python3 claim_rewrites_seven_2026-12-19.py <admin_nodes.json> <out.json>
Keeps each product's <p class="sw-qa"> note, replaces the rest; also plain custom.sw / custom.pdp text."""
import json, re, sys

GTK = '<h3>Good to know</h3><ul>'
def notes(t, h, b):
    return f'<h3>Fragrance notes</h3><ul><li>Top notes: {t}</li><li>Heart notes: {h}</li><li>Base notes: {b}</li></ul>'

BODY = {
'deyga-sunscreen-50ml':
 '<p>Deyga Sunscreen is a 50ml mineral sunscreen for the face and body, in SPF 30 or SPF 50. Zinc oxide is its UV filter, set in a cream base of raspberry seed, carrot seed and sunflower oils with shea butter, glycerine and vitamin E.</p>'
 '<h3>Key ingredients</h3><ul><li>Zinc oxide: the mineral UV filter</li><li>Raspberry seed, carrot seed and sunflower oils</li><li>Shea butter and glycerine</li><li>Vitamin E (tocopherol)</li></ul>'
 '<h3>How to use</h3><p>Smooth a generous layer over the face, neck and any skin left uncovered, about 20 minutes before going out. Reapply through the day, and after swimming, sweating or towelling. Use it as the last step of your morning routine, after moisturiser. Patch test before first use and keep it away from the eyes.</p>'
 + GTK + '<li>50ml, in SPF 30 or SPF 50</li><li>No added fragrance in its ingredient list</li><li>Sunscreen is one part of sun care: shade, clothing and a hat help too</li><li>Official UK partner of Deyga, shipped from the UK</li><li>Pairs well with: <a href="/products/vilvah-milk-lip-balm-spf-30-pa-natural-uv-protection-hydrating-lip-care-for-all-skin-types">Vilvah Milk Lip Balm SPF 30 PA+++</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/moisturiser-for-your-skin-type">Moisturiser for your skin type</a>.</p>',
'10-vitamin-c-face-serum-20ml-deygas-natural-brightening-even-skin-tone-dark-spots-suitable-for-all-skin-types':
 '<p>Deyga 10% Vitamin C Face Serum is a light 20ml serum built around ascorbyl glucoside, a stable form of vitamin C. Two citrus fruit extracts (Citrus medica and Citrus aurantium), glycerine and a cooling menthol ingredient complete it, and it contains added fragrance. Choose a single bottle or a pack of two.</p>'
 '<h3>Key ingredients</h3><ul><li>Ascorbyl glucoside: a stable form of vitamin C</li><li>Citrus medica and Citrus aurantium fruit extracts</li><li>Glycerine</li><li>Menthone glycerin acetal and menthol, for a cool feel</li></ul>'
 '<h3>How to use</h3><p>Smooth a few drops over clean, dry skin in the morning or evening, then follow with moisturiser. In the daytime finish with sunscreen. Patch test 24 hours before first use, keep it away from the eyes and do not use it on broken skin.</p>'
 + GTK + '<li>20ml dropper bottle; single or pack of two</li><li>Contains added fragrance and citrus extracts: skip it if they do not agree with you</li><li>Official UK partner of Deyga, shipped from the UK</li><li>Pairs well with: <a href="/products/deyga-sunscreen-50ml">Deyga Sunscreen</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/face-serum-guide">Face serum guide: vitamin C, hyaluronic acid and niacinamide</a>.</p>',
'vilvah-goat-milk-hair-mask-200g-deep-conditioning-treatment-for-frizz-flyaway-control-curl-definition-moisture-repair-mask':
 '<p>Vilvah Goat Milk Hair Mask is a 200g conditioning mask for dry, frizzy hair. Goat milk leads the list, with ceramides, argan oil, vitamin E, glycerin and a seaweed extract (Pelvetia canaliculata) in a creamy conditioning base. It can be used as a mask, as a conditioner or in a small amount as a leave-in styling aid.</p>'
 '<h3>Key ingredients</h3><ul><li>Goat milk</li><li>Ceramides 2 and 3</li><li>Argan oil and vitamin E</li><li>Pelvetia canaliculata seaweed extract with glycerin</li></ul>'
 '<h3>How to use</h3><p>After shampoo, squeeze out the water and work the mask through the lengths and ends. Leave it for a few minutes, then rinse well. As a leave-in, smooth a small amount over damp ends and style as usual. Keep it away from the eyes.</p>'
 + GTK + '<li>200g tub</li><li>For straight, wavy, curly and colour-treated hair; the brand says it is for ages 13 and over</li><li>Contains goat milk, so it is not vegan</li><li>Official UK partner of Vilvah, shipped from the UK</li><li>Pairs well with: <a href="/products/vilvah-goat-milk-shampoo-250ml">Vilvah Goat Milk Shampoo 250ML</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/frizzy-hair-serum-oil-mask">Frizzy hair: serum, oil or mask?</a></p>',
'fumeri-elixir-unisex-eau-de-parfum-100ml':
 '<p>Fumeri Elixir is a warm, spiced eau de parfum for men and women. Spiced citrus and aromatic notes open it, amber and smoky woods form the heart, and vanilla, musk and sandalwood sit at the base. It comes in a 100ml spray.</p>'
 + notes('Spiced Citrus, Aromatic Accords', 'Amber, Smoky Woods', 'Vanilla, Musk, Sandalwood') +
 '<h3>How it wears</h3><p>The spice and citrus give a bright, warm start, then the amber and smoky woods take over, and vanilla and sandalwood make the finish soft and creamy. It suits evenings, dinners out and the cooler months.</p>'
 + GTK + '<li>100ml spray</li><li>Eau de parfum</li><li>Unisex, for men and women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="/products/fumeri-oud-saffron-for-men-eau-de-parfum-100ml">Fumeri Oud Saffron For Men Eau De Parfum 100ML</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/fumeri-signature-dorient-guide">Fumeri and Signature D’orient guide</a>.</p>',
'the-woods-collection-twilight-eau-de-parfum-100ml':
 '<p>The Woods Collection Twilight is a warm, woody eau de parfum for men and women, named after the evening hours. Aromatic notes and soft spices open it, warm woods and amber form the heart, and musk, creamy woods and smoky notes sit at the base. It comes in a 100ml spray.</p>'
 + notes('Aromatic Notes, Soft Spices', 'Warm Woods, Amber Accords', 'Musk, Creamy Woods, Smoky Notes') +
 '<h3>How it wears</h3><p>A gentle, spiced start moves into a heart of warm woods and amber, and musk with a touch of smoke keeps the finish soft rather than sharp. It suits evenings and the cooler half of the year.</p>'
 + GTK + '<li>100ml spray</li><li>Eau de parfum</li><li>Unisex, for men and women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="/products/the-woods-collection-mirage-eau-de-parfum-100ml">The Woods Collection Mirage Eau De Parfum 100ML</a></li></ul>'
 '<p>More from the house: <a href="/collections/the-woods-collection">The Woods Collection</a>.</p>',
'signature-jade-100ml-edp-15ml-travel-spray':
 '<p>Signature Jade is a fresh, woody eau de parfum for men and women from Signature D’orient. Citrus and aromatic notes open it, soft florals and amber form the heart, and musk, creamy woods and sandalwood sit at the base. You get a 100ml bottle plus a 15ml travel spray.</p>'
 + notes('Citrus Accords, Aromatic Notes', 'Soft Florals, Amber', 'Musk, Creamy Woods, Sandalwood') +
 '<h3>How it wears</h3><p>A clean, citrus start leads into a light floral heart warmed by amber, and musk and sandalwood keep the finish smooth. It suits daytime, the office and warmer weather, and the 15ml spray fits a bag for travel.</p>'
 + GTK + '<li>100ml spray plus a 15ml travel spray</li><li>Eau de parfum</li><li>Unisex, for men and women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="/products/signature-musk-eau-de-parfum-100ml-15ml-funnel-unisex">Signature Musk Eau De Parfum 100ml+15ml+Funnel (UNISEX)</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/fumeri-signature-dorient-guide">Fumeri and Signature D’orient guide</a>.</p>',
'fumeri-orpheon-unisex-eau-de-parfum-100ml':
 '<p>Fumeri Orpheon is a woody, powdery eau de parfum for men and women. Juniper berry, bergamot and aromatic notes open it, jasmine, powdery notes and cedarwood form the heart, and musk, amber and tonka bean sit at the base. It comes in a 100ml spray.</p>'
 + notes('Juniper Berry, Bergamot, Aromatic Accords', 'Jasmine, Powdery Notes, Cedarwood', 'Musk, Amber, Tonka Bean') +
 '<h3>How it wears</h3><p>Juniper and bergamot give a crisp start, jasmine and cedar bring a soft, powdery heart, and tonka and amber warm the finish. It is easy to wear at the office and in the evening.</p>'
 + GTK + '<li>100ml spray</li><li>Eau de parfum</li><li>Unisex, for men and women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="/products/fumeri-elixir-unisex-eau-de-parfum-100ml">Fumeri Elixir Unisex EDP 100ML</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/fumeri-signature-dorient-guide">Fumeri and Signature D’orient guide</a>.</p>',
}

# plain metafield text (sw answers by index, pdp fields)
SW = {
 'deyga-sunscreen-50ml': {0: 'A 50ml mineral sunscreen in SPF 30 or SPF 50, with zinc oxide as its UV filter.', 1: 'Zinc oxide is the UV filter, in a base of raspberry seed, carrot seed and sunflower oils with shea butter. The full ingredient list is on the Ingredients tab.', 2: 'Apply about 20 minutes before going out and reapply through the day, and after swimming, sweating or towelling.', 3: 'If your skin is sensitive, patch test before first use.'},
 '10-vitamin-c-face-serum-20ml-deygas-natural-brightening-even-skin-tone-dark-spots-suitable-for-all-skin-types': {0: 'A 20ml face serum with ascorbyl glucoside, a stable form of vitamin C, and citrus fruit extracts.', 1: 'Vitamin C as ascorbyl glucoside, with citrus extracts and glycerine; it contains added fragrance. The full ingredient list is on the Ingredients tab.', 2: 'Use a few drops on clean skin before moisturiser, and wear sunscreen in the daytime. Patch test 24 hours before first use.', 3: 'It contains added fragrance and citrus extracts, so patch test before first use if your skin is sensitive.'},
 'vilvah-goat-milk-hair-mask-200g-deep-conditioning-treatment-for-frizz-flyaway-control-curl-definition-moisture-repair-mask': {0: 'A 200g conditioning hair mask with goat milk, ceramides, argan oil and vitamin E.', 2: 'After shampoo, work it through the lengths and ends, leave for a few minutes and rinse; or use a little on damp ends as a leave-in.', 3: 'Made for dry, frizzy hair. Contains goat milk, so it is not vegan.'},
}
PDP = {
 'deyga-sunscreen-50ml': {'ben': 'A 50ml mineral sunscreen in SPF 30 or SPF 50, with zinc oxide as its UV filter.', 'chips': ['Daily SPF', 'Mineral filter'], 'how': ['Apply about 20 minutes before going out, then reapply through the day and after swimming, sweating or towelling.']},
 '10-vitamin-c-face-serum-20ml-deygas-natural-brightening-even-skin-tone-dark-spots-suitable-for-all-skin-types': {'ben': 'A 20ml face serum with ascorbyl glucoside, a stable form of vitamin C, and citrus fruit extracts.', 'chips': ['Vitamin C', 'Contains fragrance'], 'how': ['Use a few drops on clean skin before moisturiser.', 'Wear sunscreen in the daytime.']},
 'vilvah-goat-milk-hair-mask-200g-deep-conditioning-treatment-for-frizz-flyaway-control-curl-definition-moisture-repair-mask': {'ben': 'A 200g conditioning hair mask with goat milk, ceramides, argan oil and vitamin E.', 'how': ['After shampoo, work through the lengths and ends.', 'Leave for a few minutes, then rinse well.']},
 'fumeri-elixir-unisex-eau-de-parfum-100ml': {'ben': 'A warm, spiced eau de parfum for men and women, with amber and smoky woods on vanilla, musk and sandalwood.'},
 'the-woods-collection-twilight-eau-de-parfum-100ml': {'ben': 'A warm, woody eau de parfum for men and women, with soft spices, amber and a smoky, musky base.'},
 'signature-jade-100ml-edp-15ml-travel-spray': {'ben': 'A fresh, woody eau de parfum for men and women, with a 100ml bottle and a 15ml travel spray.'},
 'fumeri-orpheon-unisex-eau-de-parfum-100ml': {'ben': 'A woody, powdery eau de parfum for men and women, with juniper, jasmine, cedarwood and tonka bean.'},
}

nodes = json.load(open(sys.argv[1]))
out = []
for n in nodes:
    h = n['handle']
    qa = re.match(r'<p class="sw-qa">.*?</p>', n['descriptionHtml'], re.S).group(0)
    rec = {'id': n['id'], 'handle': h, 'before': n['descriptionHtml'], 'after': qa + BODY[h]}
    sw = json.loads(n["sw"]["value"]) if n.get("sw") else None
    for i, a in SW.get(h, {}).items(): sw["a"][i] = a
    pdp = json.loads(n['pdp']['value']); 
    pdp.update(PDP.get(h, {}))
    rec.update(sw_before=n['sw']['value'] if sw else None, sw_after=json.dumps(sw, ensure_ascii=False) if (sw and h in SW) else None,
               pdp_before=n['pdp']['value'], pdp_after=json.dumps(pdp, ensure_ascii=False))
    out.append(rec)
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
BAN = r'long-lasting|lasting|linger|addictive|luxur|sensual|premature|ag(e|ing)\b|sun damage|harsh|all skin types|brighten|dark spot|pigment|repair|breakage|strengthen|pregnan|100% natural|protects? |restore|barrier|heal|sooth|magnetic|seductive'
for r in out:
    t = re.sub('<[^>]+>', ' ', r['after'] + (r['sw_after'] or '') + r['pdp_after'])
    print(r['handle'][:40], len(re.sub('<[^>]+>', ' ', r['after']).split()), re.findall(BAN, t, re.I))

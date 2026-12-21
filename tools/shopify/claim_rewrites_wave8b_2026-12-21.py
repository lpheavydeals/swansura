"""Rewrite the ten wave-8 perfume / deodorant descriptions that still carried sales claims under the quick answer
(user, 21 Dec 2026: 'Yes, rewrite those perfume descriptions without the claims').
Usage: python3 claim_rewrites_wave8b_2026-12-21.py <mf.json> <live.json> <out.json>
mf.json = Admin nodes {id, handle, sw{value}, pdp{value}, seo{title,description}}; live.json = {handle: {body}} read
from the storefront just before writing (= before). The quick-answer paragraph comes from
docs/seo/quick_answers_2026-12-21.json; the rest of the body is replaced (Black Orchid: one sentence only)."""
import json, re, sys
G = '<h3>Good to know</h3><ul>'
P = '/products/'
SIG = '<p>More in our guide: <a href="/blogs/journal/fumeri-signature-dorient-guide">Fumeri and Signature D’orient compared</a>.</p>'
BODY = {
'fumeri-blue-for-men-eau-de-parfum-100ml':
 '<p>Fumeri Blue is a men’s eau de parfum in the fresh family. Bergamot, grapefruit and a marine accord open it, lavender, ginger and aromatic spices form the heart, and amber, cedarwood and musk make the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Bergamot, Grapefruit, Marine Accord</li><li>Heart notes: Lavender, Ginger, Aromatic Spices</li><li>Base notes: Amber, Cedarwood, Musk</li></ul>'
 '<h3>How it wears</h3><p>Citrus and sea air come first, then lavender and ginger give it an aromatic middle before cedarwood and amber settle it. It is an easy pick for the office, weekends and warmer months.</p>'
 + G + '<li>100ml spray</li><li>Eau de parfum, for men</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'fumeri-victorious-for-men-eau-de-parfum-100ml">Fumeri Victorious</a></li></ul>' + SIG,
'signature-ambre-eau-de-parfum-100ml-15ml-funnel-unisex':
 '<p>Signature Ambre is a unisex eau de parfum from Signature D’orient, built around amber. Citrus and soft spices open it, amber and woody notes form the heart, and musk and warm woods make the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Citrus, Soft Spices</li><li>Heart notes: Amber, Woody Notes</li><li>Base notes: Musk, Warm Woods</li></ul>'
 '<h3>How it wears</h3><p>A short, bright citrus start gives way to warm amber and woods, with musk keeping the finish soft. It suits cooler months, evenings and smart occasions, and the 15ml travel bottle in the set goes in a bag.</p>'
 + G + '<li>100ml spray, 15ml travel bottle and a funnel to fill it</li><li>Eau de parfum, unisex</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'signature-onyx-eau-de-parfum-100ml-15ml-funnel-unisex">Signature Onyx</a></li></ul>' + SIG,
'signature-onyx-eau-de-parfum-100ml-15ml-funnel-unisex':
 '<p>Signature Onyx is a unisex eau de parfum from Signature D’orient that pairs smoky woods with amber. Aromatic notes and fresh citrus open it, amber, soft spices and smoky woods form the heart, and vanilla, musk and sandalwood make the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Aromatic Notes, Fresh Citrus Accords</li><li>Heart notes: Amber, Soft Spices, Smoky Woods</li><li>Base notes: Vanilla, Musk, Sandalwood</li></ul>'
 '<h3>How it wears</h3><p>It starts fresh, then turns darker as the smoky woods and spices come through, and vanilla and sandalwood round off the base. It suits evenings and colder weather, and the 15ml travel bottle means you can carry it with you.</p>'
 + G + '<li>100ml spray, 15ml travel bottle and a funnel to fill it</li><li>Eau de parfum, unisex</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'signature-ambre-eau-de-parfum-100ml-15ml-funnel-unisex">Signature Ambre</a></li></ul>' + SIG,
'signature-rose-100ml-edp-15ml-travel-spray':
 '<p>Signature Rose is a women’s eau de parfum from Signature D’orient, built around rose. Fresh floral accords and soft citrus open it, rose petals and white florals form the heart, and musk, amber and creamy woods make the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Fresh Floral Accords, Soft Citrus</li><li>Heart notes: Rose Petals, White Florals</li><li>Base notes: Musk, Amber, Creamy Woods</li></ul>'
 '<h3>How it wears</h3><p>A light, fresh start opens into a full rose heart, and musk and creamy woods make the finish soft and warm. It suits daytime, the office and special occasions, and the 15ml travel spray fits a handbag.</p>'
 + G + '<li>100ml spray and a 15ml travel spray</li><li>Eau de parfum, for women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'signature-le-femme-gold-100ml-edp-spray">Signature Le Femme Gold</a></li></ul>' + SIG,
'hugo-boss-hugo-man-eau-de-toilette-125ml-for-men':
 '<p>Hugo Boss HUGO Man is a men’s eau de toilette with a green, fresh character, here in a 125ml bottle in the newer packaging. Green apple and citrus open it, herbal notes form the heart, and woody notes make the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Green Apple, Citrus Accords</li><li>Heart notes: Herbal Notes</li><li>Base notes: Woody Notes</li></ul>'
 '<h3>How it wears</h3><p>Crisp apple and citrus come first, the herbal heart adds a slightly spicy edge, and a light woody base keeps it simple. It suits work, the gym bag and casual weekends, especially in spring and summer.</p>'
 + G + '<li>125ml spray (newer packaging)</li><li>Eau de toilette, for men</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'hugo-boss-bottled-eau-de-parfum-200ml-for-men">Hugo Boss Bottled Eau de Parfum 200ml</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/hugo-boss-perfume-guide">Hugo Boss perfume compared</a>.</p>',
'yves-saint-laurent-yvresse-eau-de-toilette-w-80ml':
 '<p>Yves Saint Laurent Yvresse is a women’s eau de toilette in the fruity chypre style. Litchi and nectarine open it, rose and violet form the heart, and patchouli makes the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Litchi, Nectarine</li><li>Heart notes: Rose, Violet</li><li>Base notes: Patchouli</li></ul>'
 '<h3>How it wears</h3><p>Juicy fruit comes first, then a soft rose and violet heart, and the patchouli base gives it an earthy, rounded finish. It suits daytime as well as celebrations, in any season.</p>'
 + G + '<li>80ml spray</li><li>Eau de toilette, for women</li><li>100% authentic, shipped from the UK</li></ul>'
 '<p>More: <a href="/collections/perfume-for-women">perfume for women</a>.</p>',
'acqua-di-parma-colonia-essenza-deodorant-stick-75ml':
 '<p>The Acqua di Parma Colonia Essenza Deodorant Stick is a 75ml men’s deodorant stick scented with Colonia Essenza, a citrus aromatic fragrance.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Lemon, Orange, Bergamot, Grapefruit, Mandarin, Petitgrain</li><li>Heart notes: Rosemary, Rose, Jasmine, Lily of the Valley, Clove</li><li>Base notes: Patchouli, White Musk, Amber</li></ul>'
 '<h3>How to use</h3><p>Apply to clean, dry underarms. Do not use on broken or irritated skin. It can be worn alone or alongside a Colonia fragrance.</p>'
 + G + '<li>75ml stick</li><li>Deodorant, for men</li><li>Full ingredient list on the pack</li><li>100% authentic, shipped from the UK</li><li>Pairs well with: <a href="' + P + 'acqua-di-parma-colonia-pura-eau-de-cologne-20ml-unisex">Acqua di Parma Colonia Pura 20ml</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/acqua-di-parma-guide">Acqua di Parma compared</a>.</p>',
'chopard-gardens-of-paradise-discovery-set-4x10ml-luxury-unisex-eau-de-parfum-gift-set':
 '<p>This Chopard discovery set holds all four eaux de parfum from the Gardens of Paradise collection in 10ml sprays, so you can try each scent before choosing one.</p>'
 '<h3>What’s in the set</h3><ul><li>Orange Mauresque Eau de Parfum 10ml</li><li>Miel d’Arabie Eau de Parfum 10ml</li><li>Jasmin Moghol Eau de Parfum 10ml</li><li>Rose Seljuke Eau de Parfum 10ml</li></ul>'
 '<h3>How to use it</h3><p>Wear one scent at a time over a few days to see how each sits on your skin. The 10ml sprays travel well, and the box makes the set an easy gift. We do not have a separate note list for each scent, so message us if you want to know more.</p>'
 + G + '<li>4 x 10ml sprays, 40ml in total</li><li>Eau de parfum, unisex</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'chopard-amber-malaki-eau-de-parfum-80ml-luxury-unisex-amber-fragrance">Chopard Amber Malaki</a></li></ul>'
 '<p>More from <a href="/collections/chopard">Chopard</a>.</p>',
'mercedes-benz-trio-nomade-eau-de-parfum-set-land-sea-air-3-x-30ml':
 '<p>The Mercedes-Benz Trio Nomade set holds three men’s eaux de parfum, Land, Sea and Air, in 30ml sprays, presented in a leather case.</p>'
 '<h3>What’s in the set</h3><ul><li>Mercedes-Benz Land Eau de Parfum 30ml</li><li>Mercedes-Benz Sea Eau de Parfum 30ml</li><li>Mercedes-Benz Air Eau de Parfum 30ml</li><li>Leather case</li></ul>'
 '<h3>Fragrance notes</h3><p>Mercedes-Benz has not given us a note list for each scent. Message us if you want to know more before you buy.</p>'
 + G + '<li>3 x 30ml sprays, 90ml in total</li><li>Eau de parfum, for men</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'mercedes-benz-club-black-eau-de-parfum-100ml">Mercedes-Benz Club Black</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/mercedes-benz-jaguar-bentley-perfume-guide">Mercedes-Benz, Jaguar and Bentley perfume compared</a>.</p>',
}
BEN = {
'fumeri-blue-for-men-eau-de-parfum-100ml': 'A men’s eau de parfum: bergamot, grapefruit and a marine accord, lavender and ginger, on amber, cedarwood and musk.',
'signature-ambre-eau-de-parfum-100ml-15ml-funnel-unisex': 'A unisex eau de parfum built around amber: citrus and soft spices, amber and woods, on musk and warm woods.',
'signature-onyx-eau-de-parfum-100ml-15ml-funnel-unisex': 'A unisex eau de parfum: aromatic citrus, amber and smoky woods, on vanilla, musk and sandalwood.',
'signature-rose-100ml-edp-15ml-travel-spray': 'A women’s eau de parfum built around rose, with white florals and a musk, amber and creamy woods base.',
'hugo-boss-hugo-man-eau-de-toilette-125ml-for-men': 'A men’s eau de toilette: green apple and citrus, herbal notes, on woody notes.',
'yves-saint-laurent-yvresse-eau-de-toilette-w-80ml': 'A women’s fruity chypre eau de toilette: litchi and nectarine, rose and violet, on patchouli.',
'acqua-di-parma-colonia-essenza-deodorant-stick-75ml': 'A 75ml men’s deodorant stick scented with Colonia Essenza, a citrus aromatic fragrance.',
'chopard-gardens-of-paradise-discovery-set-4x10ml-luxury-unisex-eau-de-parfum-gift-set': 'All four Chopard Gardens of Paradise eaux de parfum in 10ml sprays.',
'mercedes-benz-trio-nomade-eau-de-parfum-set-land-sea-air-3-x-30ml': 'Three men’s eaux de parfum, Land, Sea and Air, in 30ml sprays in a leather case.',
'tom-ford-black-orchid-parfum-100ml-unisex': 'A unisex parfum: truffle and plum, rum, ylang-ylang and black orchid, on patchouli.',
}
SW_A = {
'chopard-gardens-of-paradise-discovery-set-4x10ml-luxury-unisex-eau-de-parfum-gift-set':
 ['Four 10ml eaux de parfum: Orange Mauresque, Miel d’Arabie, Jasmin Moghol and Rose Seljuke. Message us for the notes of each scent.'],
'mercedes-benz-trio-nomade-eau-de-parfum-set-land-sea-air-3-x-30ml':
 ['Three 30ml eaux de parfum, Land, Sea and Air. Mercedes-Benz has not given us a note list for each, so message us if you want to know more.'],
'acqua-di-parma-colonia-essenza-deodorant-stick-75ml':
 ['A 75ml men’s deodorant stick scented with Colonia Essenza: citrus top notes, rosemary, rose and clove, on patchouli, white musk and amber.',
  'It carries the Colonia Essenza scent. The full ingredient list is printed on the pack.',
  'Apply to clean, dry underarms. Do not use on broken or irritated skin.',
  'If your skin is sensitive, check the ingredient list on the pack first.'],
}
SEO = {
'chopard-gardens-of-paradise-discovery-set-4x10ml-luxury-unisex-eau-de-parfum-gift-set': 'Buy the Chopard Gardens of Paradise Discovery Set at Swansura UK: four unisex eaux de parfum in 10ml sprays. 100% authentic, free UK delivery over £40.',
'signature-rose-100ml-edp-15ml-travel-spray': 'Buy Signature Rose Edp 100ml at Swansura UK. A floral women’s eau de parfum. 100% authentic, fast UK delivery, free over £40.',
'acqua-di-parma-colonia-essenza-deodorant-stick-75ml': 'Buy Acqua di Parma Colonia Essenza Deodorant Stick 75ml at Swansura UK. A men’s citrus deodorant stick. 100% authentic, free UK delivery over £40.',
'mercedes-benz-trio-nomade-eau-de-parfum-set-land-sea-air-3-x-30ml': 'Buy Mercedes-Benz Trio Nomade Eau de Parfum Set (Land, Sea & Air) 3 x 30ml at Swansura UK. A men’s eau de parfum gift set. 100% authentic.',
}
BO = 'tom-ford-black-orchid-parfum-100ml-unisex'
BAN = re.compile(r'long[- ]lasting|lasting|luxur|sensual|iconic|linger|timeless|regulat|perspiration|powerful|addictive|leather-woody|varies', re.I)
def main(mf, live, out):
    nodes = {n['handle']: n for n in json.load(open(mf))['data']['nodes']}
    qa = {r['handle']: r['html'] for r in json.load(open('docs/seo/quick_answers_2026-12-21.json'))}
    lv = json.load(open(live))
    rows = []
    for h, n in nodes.items():
        sw, pdp = json.loads(n['sw']['value']), json.loads(n['pdp']['value'])
        sw2, pdp2 = json.loads(n['sw']['value']), json.loads(n['pdp']['value'])
        before = lv[h]['body']
        if h == BO:
            old = 'It is an amber floral with a sensual character.'
            assert before.count(old) == 1
            body = before.replace(old, 'We list it in our amber family.')
        else:
            body = qa[h] + BODY[h]
        pdp2['ben'] = BEN[h]
        if sw2.get('n'):
            sw2['n'] = {k: v.replace(' •', '').strip() for k, v in sw2['n'].items()}
            sw2['a'] = [a.replace(' •', '') for a in sw2['a']]
        if h in SW_A:
            sw2['a'] = SW_A[h]
        if h == 'chopard-gardens-of-paradise-discovery-set-4x10ml-luxury-unisex-eau-de-parfum-gift-set':
            pdp2['chips'] = ['Discovery set', 'Unisex', 'Eau de parfum']
        if h == 'mercedes-benz-trio-nomade-eau-de-parfum-set-land-sea-air-3-x-30ml':
            pdp2['chips'] = ['Gift set', 'For men', 'Eau de parfum']
        if h == 'acqua-di-parma-colonia-essenza-deodorant-stick-75ml':
            pdp2['chips'] = ['Deodorant stick', 'For him', 'Citrus aromatic']
        tail = re.sub(r'<p class="sw-qa">.*?</p>', '', body)
        assert not BAN.search(re.sub(r'<[^>]+>', ' ', tail)), (h, BAN.findall(tail))
        assert not BAN.search(pdp2['ben'] + ' '.join(sw2['a'])), h
        row = {'id': n['id'], 'handle': h,
               'before': {'body': before, 'sw': sw, 'pdp': pdp, 'seo': n['seo']},
               'after': {'body': body, 'sw': sw2, 'pdp': pdp2,
                         'seo': {'title': n['seo']['title'], 'description': SEO.get(h, n['seo']['description'])}}}
        assert len(row['after']['seo']['description']) <= 160, h
        rows.append(row)
    json.dump(rows, open(out, 'w'), ensure_ascii=False, indent=1)
    print(len(rows))
if __name__ == '__main__':
    main(*sys.argv[1:])

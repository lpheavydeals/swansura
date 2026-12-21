"""Rewrite the seven wave-7 descriptions that still carried claims under the quick answer (user, 21 Dec 2026:
'Yes, rewrite those seven descriptions without the claims').
Usage: python3 claim_rewrites_wave7_2026-12-21.py <mf.json> <out.json>
mf.json = Admin nodes {id, handle, sw{value}, pdp{value}, seo{title,description}}. The quick-answer paragraph comes
from docs/seo/quick_answers_2026-12-20b.json; the rest of the body is replaced. Before = live bodies in
docs/backups/quick_answers_before_2026-12-20b.json ('after')."""
import json, sys
G = '<h3>Good to know</h3><ul>'
P = '/products/'
BODY = {
'the-woods-collection-sunrise-eau-de-parfum-100ml':
 '<p>The Woods Collection Sunrise is a unisex eau de parfum with a bright, citrus start. Citrus and aromatic accords open it, soft florals and smooth woods sit in the heart, and amber, musk and creamy woods make the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Citrus Accords, Aromatic Notes</li><li>Heart notes: Soft Florals, Smooth Woods</li><li>Base notes: Amber, Musk, Creamy Woods</li></ul>'
 '<h3>How it wears</h3><p>Fresh at first, it turns softer and warmer as the woods and amber come through. It is an easy pick for mornings, the office and warmer days, and the creamy base keeps it suitable for a relaxed evening too.</p>'
 + G + '<li>100ml spray</li><li>Eau de parfum, unisex</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'the-woods-collection-twilight-eau-de-parfum-100ml">The Woods Collection Twilight</a> or <a href="' + P + 'the-woods-collection-eden-eau-de-parfum-100ml">Eden</a></li></ul>'
 '<p>More from <a href="/collections/the-woods-collection">The Woods Collection</a>.</p>',
'signature-sapphire-eau-de-parfum-100ml-15ml-funnel-unisex':
 '<p>Signature Sapphire is a unisex eau de parfum from Signature D’orient. Citrus and fresh fruity notes open it, soft florals and amber form the heart, and musk, vanilla and creamy woods make the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Citrus Accords, Fresh Fruity Notes</li><li>Heart notes: Soft Florals, Amber</li><li>Base notes: Musk, Vanilla, Creamy Woods</li></ul>'
 '<h3>How it wears</h3><p>It starts clean and bright, then the amber and vanilla bring a soft warmth. It suits everyday wear, from the office to weekends, and the 15ml travel bottle in the set means you can carry it with you.</p>'
 + G + '<li>100ml spray, 15ml travel bottle and a funnel to fill it</li><li>Eau de parfum, unisex</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'signature-musk-eau-de-parfum-100ml-15ml-funnel-unisex">Signature Musk</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/fumeri-signature-dorient-guide">Fumeri and Signature D’orient compared</a>.</p>',
'fumeri-peach-unisex-eau-de-parfum-100ml':
 '<p>Fumeri Peach is a unisex eau de parfum built around ripe peach. Peach, a citrus accord and red fruits open it, white florals and soft woods form the heart, and vanilla, amber and musk make the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Peach, Citrus Accord, Red Fruits</li><li>Heart notes: White Florals, Soft Woods</li><li>Base notes: Vanilla, Amber, Musk</li></ul>'
 '<h3>How it wears</h3><p>Juicy and sweet at first, it softens into white flowers and a warm vanilla base. It suits daytime, weekends and relaxed evenings, and is easy to share between men and women.</p>'
 + G + '<li>100ml spray</li><li>Eau de parfum, unisex</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'fumeri-adore-unisex-eau-de-parfum-100ml">Fumeri Adore</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/fumeri-signature-dorient-guide">Fumeri and Signature D’orient compared</a>.</p>',
'elie-saab-nuit-noor-eau-de-parfum-90ml-women-s-amber-floral-fragrance':
 '<p>Elie Saab Nuit Noor is a women’s eau de parfum that pairs dark florals with amber, incense and woods. Black pepper and spices open it, rose and jasmine with a thread of incense form the heart, and patchouli, amber, musk and woods make the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Black Pepper, Spices</li><li>Heart notes: Rose, Jasmine, Incense</li><li>Base notes: Patchouli, Amber, Musk, Woods</li></ul>'
 '<h3>How it wears</h3><p>Spice and incense give it a dressed-up character, and patchouli and amber make the base warm and rounded. It suits parties, evening dates and special occasions through autumn and winter.</p>'
 + G + '<li>90ml spray</li><li>Eau de parfum, for women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'elie-saab-elixir-eau-de-parfum-50ml-women-s-floral-amber-fragrance">Elie Saab Elixir</a> or <a href="' + P + 'elie-saab-le-parfum-eau-de-parfum-50ml-women-s-floral-amber-fragrance">Elie Saab Le Parfum</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/elie-saab-perfume-guide">Elie Saab perfume compared</a>.</p>',
'vilvah-face-brightening-kit-large':
 '<p>This Vilvah kit pairs the Milk Powder Face Wash with the full-size Milk Drops Serum 40ml, for a simple two-step cleanse-then-serum routine.</p>'
 '<h3>In this kit</h3><ul><li>Milk Powder Face Wash: a powder that foams when mixed with water, with a rice complex, hyaluronic acid and papain</li><li>Milk Drops Serum 40ml: a light serum with rice milk extract, aloe vera and hyaluronic acid</li></ul>'
 '<h3>How to use</h3><p>Morning and evening, mix a little powder with water in your palm, massage it over damp skin and rinse. Then pat two or three drops of serum onto clean skin and follow with moisturiser, and sunscreen in the day. Patch test before first use and keep away from the eyes.</p>'
 + G + '<li>Face wash plus a 40ml serum</li><li>Suits oily and combination skin</li><li>Official UK partner of Vilvah, shipped from the UK</li><li>Full ingredient list on the Ingredients tab</li><li>Pairs well with: <a href="' + P + 'vilvah-skin-finish-sunscreen-spf-50-pa">Vilvah Skin Finish Sunscreen SPF 50 PA+++</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/vilvah-milk-drops-serum">Vilvah Milk Drops serum explained</a>.</p>',
'trussardi-pure-jasmine-lifestyle-mini-gift-set-eau-de-parfum-60ml-10ml-7ml':
 '<p>The Trussardi Pure Jasmine Lifestyle Mini Gift Set holds the women’s eau de parfum in three sizes: a 60ml bottle, a 10ml spray and a 7ml miniature. The scent is a jasmine floral with a soft, woody base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Bergamot, Pistachio, Neroli</li><li>Heart notes: Jasmine, Champaca, Mugane</li><li>Base notes: Vanilla, Sandalwood, Patchouli</li></ul>'
 '<h3>What’s in the set</h3><ul><li>1 x 60ml Trussardi Pure Jasmine eau de parfum</li><li>1 x 10ml eau de parfum</li><li>1 x 7ml eau de parfum miniature</li></ul>'
 '<h3>How it wears</h3><p>Bergamot and pistachio give a bright, slightly nutty start before the jasmine opens up, and vanilla and sandalwood keep the finish soft. The smaller sprays go in a handbag or travel bag, which makes the set a practical gift.</p>'
 + G + '<li>60ml, 10ml and 7ml (77ml in total)</li><li>Eau de parfum, for women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'trussardi-pure-jasmine-eau-de-parfum-90ml-women-s-floral-fragrance">Trussardi Pure Jasmine 90ml</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/perfume-gift-sets-under-30">perfume gift sets under £30</a>.</p>',
'burberry-my-burberry-black-parfum-50ml-women-s-rich-floral-amber-fragrance':
 '<p>Burberry My Burberry Black is a parfum for women, the darker, sweeter side of My Burberry. Jasmine opens it, peach nectar and candied rose form the heart, and amber and patchouli make the base.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Jasmine</li><li>Heart notes: Peach Nectar, Candied Rose</li><li>Base notes: Amber, Patchouli</li></ul>'
 '<h3>How it wears</h3><p>Jammy rose and ripe peach sit over an earthy patchouli and amber base, so it reads warm and sweet rather than fresh. Parfum is the most concentrated of the usual strengths. It suits evenings, colder weather and dressed-up occasions.</p>'
 + G + '<li>50ml spray</li><li>Parfum, for women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="' + P + 'burberry-my-burberry-black-parfum-90ml-women-s-rich-floral-amber-fragrance">My Burberry Black 90ml</a> or <a href="' + P + 'burberry-my-burberry-eau-de-parfum-50ml-women-s-floral-fragrance">My Burberry Eau de Parfum 50ml</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/burberry-perfume-guide">Burberry perfume compared</a>.</p>',
}
BEN = {
'the-woods-collection-sunrise-eau-de-parfum-100ml': 'A unisex eau de parfum: citrus and aromatic accords, soft florals and smooth woods, on amber, musk and creamy woods.',
'signature-sapphire-eau-de-parfum-100ml-15ml-funnel-unisex': 'A unisex eau de parfum: citrus and fruity notes, soft florals and amber, on musk, vanilla and creamy woods.',
'fumeri-peach-unisex-eau-de-parfum-100ml': 'A unisex eau de parfum built around ripe peach, with white florals and a vanilla, amber and musk base.',
'elie-saab-nuit-noor-eau-de-parfum-90ml-women-s-amber-floral-fragrance': 'A women’s eau de parfum: black pepper and spices, rose, jasmine and incense, on patchouli, amber and woods.',
'trussardi-pure-jasmine-lifestyle-mini-gift-set-eau-de-parfum-60ml-10ml-7ml': 'Trussardi Pure Jasmine eau de parfum for women in three sizes: 60ml, 10ml and 7ml.',
'burberry-my-burberry-black-parfum-50ml-women-s-rich-floral-amber-fragrance': 'A women’s parfum: jasmine, peach nectar and candied rose, on amber and patchouli.',
'vilvah-face-brightening-kit-large': 'Milk Powder Face Wash plus the full-size Milk Drops Serum 40ml for a cleanse-then-serum routine.',
}
KIT = 'vilvah-face-brightening-kit-large'
SEO = {
KIT: 'Buy the Vilvah Face Brightening Kit Large: Milk Powder Face Wash and Milk Drops Serum 40ml, a two-step duo. Official UK partner, free UK delivery over £40.',
'the-woods-collection-sunrise-eau-de-parfum-100ml': 'Buy The Woods Collection Sunrise Eau De Parfum 100ml at Swansura UK. A woody unisex eau de parfum. 100% authentic, fast UK delivery, free over £40.',
'signature-sapphire-eau-de-parfum-100ml-15ml-funnel-unisex': 'Buy Signature Sapphire Eau De Parfum 100ml at Swansura UK. A floral unisex eau de parfum. 100% authentic, fast UK delivery, free over £40.',
'trussardi-pure-jasmine-lifestyle-mini-gift-set-eau-de-parfum-60ml-10ml-7ml': 'Buy Trussardi Pure Jasmine Lifestyle Mini Gift Set at Swansura UK. A floral women’s eau de parfum set. 100% authentic, fast UK delivery, free over £40.',
}
def main(mf, out):
    nodes = {n['handle']: n for n in json.load(open(mf))['data']['nodes']}
    qa = {r['handle']: r['html'] for r in json.load(open('docs/seo/quick_answers_2026-12-20b.json'))}
    live = {r['handle']: r['after'] for r in json.load(open('docs/backups/quick_answers_before_2026-12-20b.json'))}
    rows = []
    for h, body in BODY.items():
        n = nodes[h]; sw = json.loads(n['sw']['value']); pdp = json.loads(n['pdp']['value'])
        sw2, pdp2 = json.loads(n['sw']['value']), json.loads(n['pdp']['value'])
        pdp2['ben'] = BEN[h]
        if h == KIT:
            sw2['a'][0] = 'Milk Powder Face Wash and Milk Drops Serum 40ml: a two-step cleanse-then-serum routine.'
            pdp2['chips'] = ['Face wash + serum', 'Hyaluronic acid']
        row = {'id': n['id'], 'handle': h,
               'before': {'body': live[h], 'sw': sw, 'pdp': pdp, 'seo': n['seo']},
               'after': {'body': qa[h] + body, 'sw': sw2, 'pdp': pdp2,
                         'seo': {'title': n['seo']['title'], 'description': SEO.get(h, n['seo']['description'])}}}
        assert len(row['after']['seo']['description']) <= 160, h
        rows.append(row)
    json.dump(rows, open(out, 'w'), ensure_ascii=False, indent=1)
    print(len(rows))
if __name__ == '__main__':
    main(*sys.argv[1:])

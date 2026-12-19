"""Rewrite the six wave-5 descriptions that still carried claims under the quick answer.
Usage: python3 claim_rewrites_six_wave5_2026-12-19.py <mf.json> <out.json>
Bodies = 'after' of docs/backups/quick_answers_before_2026-12-19e.json (live since wave 5).
mf.json = {handle: {id, sw, pdp}} (json strings as read from Admin).
Keeps the sw-qa paragraph, replaces the rest; rewrites claim text in custom.sw a / custom.pdp."""
import json, re, sys
GOOD = '<h3>Good to know</h3><ul>'
BODY = {
'deyga-vitamin-c-foaming-face-wash-100ml':
 '<p>Deyga Vitamin C Foaming Face Wash is a 100ml gel cleanser that lathers into a light foam. It pairs mild coconut-derived cleansers with ascorbyl glucoside, a form of vitamin C, plus citrus extracts and lemon hydrosol, and glycerine to keep the wash from feeling tight.</p>'
 '<h3>Key ingredients</h3><ul><li>Decyl glucoside and disodium cocoyl glutamate: mild cleansers made from coconut and sugar</li><li>Ascorbyl glucoside: a stable form of vitamin C</li><li>Citrus medica (Matulanga) and Citrus aurantium (Naranga) extracts, with lemon hydrosol</li><li>Glycerine and propanediol: help hold water in the formula</li><li>Fragrance: listed on the ingredient list</li></ul>'
 '<h3>How to use</h3><p>Wet your face, work a small amount into a lather between your palms and massage over the skin for 30 to 60 seconds, avoiding the eyes. Rinse with lukewarm water and pat dry. Use morning and evening, then follow with your moisturiser and, in the day, sunscreen. Patch test before first use and do not use on broken skin.</p>'
 + GOOD + '<li>100ml tube</li><li>Contains added fragrance, so if fragrance bothers your skin, choose a fragrance-free wash</li><li>Official UK partner of Deyga, shipped from the UK</li><li>Full ingredient list on the Ingredients tab</li><li>Pairs well with: <a href="/products/deyga-sunscreen-50ml">Deyga Sunscreen</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/face-wash-for-your-skin-type">face wash for your skin type</a>.</p>',
'signature-black-pour-homme-100ml-edp':
 '<p>Signature Black Pour Homme is a woody eau de parfum for men from Signature D’orient. It opens with citrus and aromatic notes, moves into warm spices and smoky woods, and settles on amber, musk and creamy woods.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Citrus Accords, Aromatic Notes</li><li>Heart notes: Warm Spices, Smoky Woods</li><li>Base notes: Amber, Musk, Creamy Woods</li></ul>'
 '<h3>How it wears</h3><p>The first minutes are fresh and citrusy; the spice and smoke come through as it settles, and the amber and musk give a soft, warm finish. It leans towards evenings and the cooler months, and is easy to wear to the office or out to dinner.</p>'
 + GOOD + '<li>100ml spray</li><li>Eau de parfum, for men</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="/products/signature-musk-eau-de-parfum-100ml-15ml-funnel-unisex">Signature Musk</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/fumeri-signature-dorient-guide">Fumeri and Signature D’orient compared</a>.</p>',
'vilvah-filter-kaapi-lip-balm-10g':
 '<p>Vilvah Filter Kaapi Lip Balm is a 10g lip balm inspired by South Indian filter coffee. It is made with Annapoorna coffee extract and coffee oil in a base of shea butter, coconut milk, olive squalane and sweet almond oil, and gives lips a subtle brown tint.</p>'
 '<h3>Key ingredients</h3><ul><li>Annapoorna coffee extract and coffee oil</li><li>Shea butter and coconut milk</li><li>Olive squalane</li><li>Sweet almond oil</li><li>Vitamin E oil (1%)</li></ul>'
 '<h3>How to use</h3><p>Smooth over clean lips whenever they feel dry, and before bed. The tint is subtle, so it works on its own or under lipstick. Do not use on broken or cracked skin.</p>'
 + GOOD + '<li>10g</li><li>Contains sweet almond oil: avoid if you have a nut allergy</li><li>Official UK partner of Vilvah, shipped from the UK</li><li>Full ingredient list on the Ingredients tab</li><li>Pairs well with: the <a href="/products/vilvah-x-annapoorna-gift-box">Vilvah x Annapoorna Gift Box</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/lip-balm-guide">lip balm for dry lips</a>.</p>',
'guerlain-samsara-eau-de-parfum-75ml-luxury-women-s-floral-woody-fragrance':
 '<p>Guerlain Samsara eau de parfum is a women’s fragrance where florals meet creamy sandalwood. Bergamot and peach open beside ylang-ylang, a heart of jasmine, rose, narcissus and orris follows, and the base settles on sandalwood, vanilla, amber, tonka bean and musk.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Bergamot, Peach, Ylang-Ylang</li><li>Heart notes: Jasmine, Rose, Narcissus, Orris</li><li>Base notes: Sandalwood, Vanilla, Amber, Tonka Bean, Musk</li></ul>'
 '<h3>How it wears</h3><p>Samsara is soft and rounded rather than sharp. The sandalwood and vanilla give it a warm, creamy feel that suits evening plans, celebrations and the colder months, and it is a good pick for someone who likes a fuller floral.</p>'
 + GOOD + '<li>75ml spray</li><li>Eau de parfum, for women</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="/products/guerlain-l-instant-de-guerlain-eau-de-parfum-75ml-luxury-women-s-floral-amber-fragrance">L’Instant de Guerlain</a> or the <a href="/products/guerlain-mon-guerlain-miniature-perfume-gift-set-4x5ml-women-s-fragrance-collection">Mon Guerlain miniature set</a></li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/guerlain-perfume-guide">Guerlain perfume compared</a>.</p>',
'acqua-di-parma-sandalo-edp-20ml-unisex':
 '<p>Acqua di Parma Sandalo is a woody aromatic eau de parfum for men and women, built around sandalwood. This is the 20ml bottle, a handy size for a bag or for trying the scent before a larger one.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Calabrian Bergamot, Lemon, Orange, Petitgrain</li><li>Heart notes: Cardamom, Lavender</li><li>Base notes: Sandalwood, Amber, Tonka Bean</li></ul>'
 '<h3>How it wears</h3><p>It opens bright with Italian citrus, then cardamom and lavender add an aromatic warmth before the creamy sandalwood, amber and tonka bean come through. It works for everyday wear as well as evenings, all year round.</p>'
 + GOOD + '<li>20ml spray</li><li>Eau de parfum, unisex</li><li>100% authentic, shipped from the UK</li></ul>'
 '<p>More in our guide: <a href="/blogs/journal/acqua-di-parma-guide">Acqua di Parma compared</a>.</p>',
'al-haramain-amber-musk-eau-de-parfum-100ml-luxury-unisex-amber-musk-fragrance':
 '<p>Al Haramain Amber Musk Eau de Parfum is a unisex fragrance that wraps amber in soft musk and woody notes, with vanilla and resins underneath for a gentle sweetness. It is made to be worn by men and women alike.</p>'
 '<h3>Fragrance notes</h3><ul><li>Top notes: Amber, Floral Notes</li><li>Heart notes: Musk, Woody Notes</li><li>Base notes: Vanilla, Resinous Notes</li></ul>'
 '<h3>How it wears</h3><p>Think of it as a smooth, warm skin scent. The amber and vanilla feel most at home in autumn and winter, on cool evenings or at dinner, while the musk keeps it soft enough for daytime too.</p>'
 + GOOD + '<li>100ml spray</li><li>Eau de parfum, unisex</li><li>100% authentic, shipped from the UK</li><li>Also try: <a href="/products/chopard-amber-malaki-eau-de-parfum-80ml-luxury-unisex-amber-fragrance">Chopard Amber Malaki</a></li></ul>',
}
SW = {'deyga-vitamin-c-foaming-face-wash-100ml': {0: 'A foaming gel face wash with mild coconut-derived cleansers, ascorbyl glucoside (a form of vitamin C), citrus extracts and glycerine.',
        1: 'Vitamin C here is ascorbyl glucoside, a stable form of vitamin C. The full ingredient list is on the Ingredients tab.',
        2: 'Its ingredient list includes fragrance, glycerine and plant-derived cleansers. If fragrance bothers your skin, choose a fragrance-free wash.',
        3: 'If your skin is sensitive, patch test before first use and do not use on broken skin.'},
      'vilvah-filter-kaapi-lip-balm-10g': {0: 'A 10g tinted lip balm with coffee extract, coffee oil, shea butter, coconut milk, olive squalane and sweet almond oil.'}}
PDP = {'deyga-vitamin-c-foaming-face-wash-100ml': {'ben': 'A foaming gel face wash with ascorbyl glucoside (a form of vitamin C), citrus extracts and mild coconut-derived cleansers.', 'chips': ['Vitamin C', 'Foaming gel', 'Contains fragrance'], 'how': ['Lather a small amount on wet skin, massage for 30 to 60 seconds avoiding the eyes, then rinse. Use morning and evening.']},
       'vilvah-filter-kaapi-lip-balm-10g': {'ben': 'A 10g lip balm with coffee extract, shea butter and coconut milk, and a subtle brown tint.', 'chips': ['Lip care', 'Coffee extract', 'Brown tint']},
       'signature-black-pour-homme-100ml-edp': {'ben': 'A woody eau de parfum for men: citrus and aromatic notes, warm spices and smoky woods, on amber, musk and creamy woods.'},
       'guerlain-samsara-eau-de-parfum-75ml-luxury-women-s-floral-woody-fragrance': {'ben': 'A floral woody eau de parfum for women: peach and ylang-ylang, jasmine, rose and orris, on sandalwood, vanilla and tonka bean.'},
       'acqua-di-parma-sandalo-edp-20ml-unisex': {'ben': 'A woody aromatic eau de parfum for men and women: Italian citrus, cardamom and lavender, on sandalwood, amber and tonka bean.'},
       'al-haramain-amber-musk-eau-de-parfum-100ml-luxury-unisex-amber-musk-fragrance': {'ben': 'A unisex eau de parfum of amber and soft musk with woody notes, vanilla and resins.'}}
mf = json.load(open(sys.argv[1]))
bk = {r['handle']: r for r in json.load(open('docs/backups/quick_answers_before_2026-12-19e.json'))}
out = []
for h, body in BODY.items():
    cur = bk[h]['after']; qa = re.match(r'<p class="sw-qa">.*?</p>', cur).group(0)
    sw = json.loads(mf[h]['sw']); pdp = json.loads(mf[h]['pdp'])
    sw2 = dict(sw); a = list(sw.get('a', []))
    for i, t in SW.get(h, {}).items(): a[i] = t
    sw2['a'] = a; pdp2 = dict(pdp); pdp2.update(PDP.get(h, {}))
    out.append({'id': mf[h]['id'], 'handle': h, 'before': {'body': cur, 'sw': sw, 'pdp': pdp}, 'after': {'body': qa + body, 'sw': sw2, 'pdp': pdp2}})
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)

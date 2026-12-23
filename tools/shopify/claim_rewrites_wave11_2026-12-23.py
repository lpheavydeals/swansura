"""Claim-free rewrites of the five descriptions left under the wave-11 quick answers
(user, 23 Dec 2026: 'Yes, rewrite those descriptions without the claims'):
Elie Saab Le Parfum Bridal ('radiant'), Chloé women's miniature set 4x5ml ('luxury mini set' + a Barcode line,
the barcode is already on the variant), Armaf Club de Nuit Private Key To My Life ('all-gender', 'refined finish',
'amber-woody' against a citrus / white-floral note list), Game of Spades Diamond and Lalique de Lalique (thin text).
Quick answer kept; body, custom.sw answers and custom.pdp ben/chips rewritten from each product's stored notes only.
SEO titles unchanged (title freeze); SEO descriptions rewritten on 2 (Chloé set said 'eau de parfum', Armaf said 'amber').

Usage: python3 tools/shopify/claim_rewrites_wave11_2026-12-23.py <mf.json> <live.json> <out json>
  mf.json   = Admin read of id, handle, seo, sw, pdp (objects)
  live.json = {handle: live storefront description} read just before writing
"""
import json, re, sys

BAN = re.compile(r"long[- ]lasting|lasting|all[- ]day|all-gender|iconic|timeless|powerful|luxur|premium|renowned|"
                 r"captivating|sensual|seductive|linger|oriental|radian|glow|refined|elegant|\bbarcode\b|perfect|best", re.I)
NAMES = re.compile(r"$^")

GOS_GUIDE = '<a href="/blogs/journal/game-of-spades-perfume-guide">Game of Spades guide</a>'

H_ES = "elie-saab-le-parfum-bridal-eau-de-parfum-90ml-women-s-floral-amber-fragrance"
H_GD = "game-of-spades-diamond-eau-de-parfum-100ml"
H_CH = "chloe-women-s-miniature-perfume-set-4x5ml-nomade-edt-rose-tangerine-edt-chloe-edp-nomade-edp"
H_LL = "lalique-de-lalique-eau-de-parfum-100ml"
H_AR = "armaf-club-de-nuit-private-key-to-my-life-extrait-de-parfum-100ml"

BODY = {
H_ES: """<p>Elie Saab Le Parfum Bridal is a white floral eau de parfum for women, inspired by Elie Saab bridal couture and sold in a 90ml bottle. Orange blossom, neroli and mandarin open it, gardenia, ylang-ylang and vanilla make up a creamy heart, and musk, amber and benzoin settle underneath.</p>
<h3>Fragrance notes</h3><ul>
<li>Top notes: Orange Blossom, Neroli, Mandarin Orange</li>
<li>Heart notes: Ylang-Ylang, Gardenia, Vanilla</li>
<li>Base notes: Musk, Amber, Benzoin</li></ul>
<h3>How it wears</h3>
<p>White flowers lead, with vanilla adding a soft, creamy feel and the amber and benzoin giving the base some warmth. It is a natural choice for weddings, celebrations and spring or summer occasions, and the warmer base also suits cooler evenings. As an eau de parfum it carries more fragrance oil than an eau de toilette.</p>
<h3>Good to know</h3><ul>
<li>90ml spray</li>
<li>Eau de parfum, made for women</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/elie-saab-le-parfum-eau-de-parfum-50ml-women-s-floral-amber-fragrance">Elie Saab Le Parfum</a> or <a href="/products/elie-saab-elixir-eau-de-parfum-50ml-women-s-floral-amber-fragrance">Elie Saab Elixir</a></li></ul>
<p>Every Elie Saab scent we stock is compared in our <a href="/blogs/journal/elie-saab-perfume-guide">Elie Saab perfume guide</a>.</p>""",
H_GD: """<p>Game of Spades Diamond is a unisex eau de parfum from the Jo Milano Paris Game of Spades collection, made for men and women alike. It comes in a 100ml black Game of Spades bottle with a crystal-set silver spade and a ribbed silver cap.</p>
<h3>Fragrance notes</h3>
<p>Jo Milano has not given us a note list for Diamond yet. If you would like to know how it smells before you buy, message us on WhatsApp or Instagram and we will tell you what we know.</p>
<h3>How to wear it</h3>
<p>Spray from 15 to 20 cm onto the neck, inner wrists and inner elbows, and do not rub the wrists together. As an eau de parfum it holds more fragrance oil than an eau de toilette. Patch test first if your skin is sensitive.</p>
<h3>Good to know</h3><ul>
<li>100ml spray</li>
<li>Eau de parfum, unisex</li>
<li>Part of the Jo Milano Paris Game of Spades collection</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/game-of-spades-opal-eau-de-parfum-100ml">Game of Spades Opal</a> or <a href="/products/game-of-spades-jackpot-eau-de-parfum-100ml">Game of Spades Jackpot</a></li></ul>
<p>Every scent in the range is compared in our GOSGUIDE.</p>""",
H_CH: """<p>The Chloé women’s miniature perfume set holds four 5ml bottles: two eaux de toilette and two eaux de parfum, so you can try several Chloé scents before choosing a full bottle, or keep them in a bag for travel.</p>
<h3>What's in the set</h3><ul>
<li>Chloé Nomade Eau de Toilette 5ml: lychee, freesia, oakmoss</li>
<li>Chloé Rose Tangerine Eau de Toilette 5ml: tangerine, rose, blackcurrant, cedarwood</li>
<li>Chloé Eau de Parfum 5ml: peony, lychee, freesia, rose, magnolia, cedarwood, amber</li>
<li>Chloé Nomade Eau de Parfum 5ml: mirabelle plum, freesia, oakmoss</li></ul>
<h3>How it wears</h3>
<p>The two Nomade bottles share freesia and oakmoss, so you can compare the eau de toilette with the fuller eau de parfum side by side. Rose Tangerine is the fresh, fruity one for warm days, and the signature Chloé eau de parfum is the soft rose and peony floral of the set. Eaux de toilette are lighter than eaux de parfum.</p>
<h3>Good to know</h3><ul>
<li>4 x 5ml, 20ml in total</li>
<li>Two eaux de toilette and two eaux de parfum, made for women</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/chloe-nomade-eau-de-parfum-50ml-women-s-floral-chypre-fragrance">Chloé Nomade Eau de Parfum 50ml</a> or <a href="/products/chloe-women-s-miniature-eau-de-parfum-gift-set-chloe-edp-20ml-nomade-edp-20ml">the Chloé 20ml duo</a></li></ul>
<p>More in our <a href="/blogs/journal/chloe-perfume-guide">Chloé perfume guide</a> and our <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a>.</p>""",
H_LL: """<p>Lalique de Lalique is a fruity floral eau de parfum for women in a 100ml bottle. Jasmine, rose, clove flower and orris root open it, blackberry, pear and blackcurrant leaves bring a juicy heart, and sandalwood, vanilla and white musk give it a soft, creamy base.</p>
<h3>Fragrance notes</h3><ul>
<li>Top notes: Jasmine, Rose, Clove Flower, Orris Root</li>
<li>Heart notes: Blackberry, Pear, Blackcurrant Leaves</li>
<li>Base notes: Sandalwood, Vanilla, White Musk</li></ul>
<h3>How it wears</h3>
<p>The flowers come first, with clove flower adding a lightly spiced edge and orris a powdery touch. Dark berries and pear then make it fruitier, before vanilla and sandalwood round it off. It suits everyday wear, dinners and gifting, and sits comfortably through spring and autumn. As an eau de parfum it carries more fragrance oil than an eau de toilette.</p>
<h3>Good to know</h3><ul>
<li>100ml spray</li>
<li>Eau de parfum, made for women</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/lalique-amethyst-eclat-eau-de-parfum-100ml">Lalique Amethyst Éclat</a> or <a href="/products/lalique-amethyst-eau-de-parfum-100ml">Lalique Amethyst</a></li></ul>
<p>Every Lalique scent we stock is compared in our <a href="/blogs/journal/lalique-perfume-guide">Lalique perfume guide</a>.</p>""",
H_AR: """<p>Armaf Club de Nuit Private Key To My Life is a unisex extrait de parfum from Armaf's Club de Nuit Private Key range, in a 100ml bottle. A long citrus and fruit opening of grapefruit, bergamot, lemon, lime, orange, tangerine, melon, pineapple and plum, sharpened with pink and black pepper, leads into white flowers and a musky, woody base.</p>
<h3>Fragrance notes</h3><ul>
<li>Top notes: Pink Pepper, Grapefruit, Bergamot, Lemon, Lime, Black Pepper, Orange, Melon, Pineapple, Tangerine, Plum</li>
<li>Heart notes: White Flowers, Lily of the Valley, Freesia, Rose, Jasmine, Geranium, Magnolia</li>
<li>Base notes: White Musk, Woody Notes, Patchouli, Amber, Leather</li></ul>
<h3>How it wears</h3>
<p>The fruit and pepper make the start fresh and juicy, then rose, jasmine and lily of the valley turn it floral. White musk, patchouli and a touch of leather give the base some depth. It works for daytime, weekends and gifting, and men and women can both wear it. An extrait de parfum is the most concentrated style of fragrance.</p>
<h3>Good to know</h3><ul>
<li>100ml spray</li>
<li>Extrait de parfum, unisex</li>
<li>100% authentic, shipped from the UK</li>
<li>Also try: <a href="/products/armaf-club-de-nuit-private-key-to-my-love-extrait-de-parfum-100ml">Private Key To My Love</a></li></ul>
<p>The whole range is compared in our <a href="/blogs/journal/armaf-club-de-nuit-guide">Armaf Club de Nuit guide</a>.</p>""",
}

SW_A = {
H_ES: ["It opens with orange blossom, neroli and mandarin, settles into ylang-ylang, gardenia and vanilla, and dries down to musk, amber and benzoin."],
H_GD: ["Jo Milano has not given us a note list for Diamond yet. Message us and we will tell you what we know."],
H_CH: ["Four 5ml Chloé scents: Nomade EDT (lychee, freesia, oakmoss), Rose Tangerine EDT (tangerine, rose, blackcurrant), Chloé EDP (peony, rose, magnolia) and Nomade EDP (mirabelle plum, freesia, oakmoss)."],
H_LL: ["It opens with jasmine, rose, clove flower and orris root, settles into blackberry, pear and blackcurrant leaves, and dries down to sandalwood, vanilla and white musk."],
H_AR: ["It opens with citrus, fruit and pepper, settles into rose, jasmine, lily of the valley and other white flowers, and dries down to white musk, woods, patchouli, amber and leather."],
}

PDP = {
H_ES: ("A white floral eau de parfum for women with orange blossom, gardenia and vanilla.", ["Floral family", "For her", "Eau de parfum"], None),
H_GD: ("A unisex eau de parfum from the Jo Milano Game of Spades collection, in a 100ml bottle.", ["Unisex", "Eau de parfum", "Game of Spades"], None),
H_CH: ("Four 5ml Chloé miniatures: Nomade EDT and EDP, Rose Tangerine EDT and Chloé EDP.", ["Floral family", "For her", "Mini set"], None),
H_LL: ("A fruity floral eau de parfum for women with jasmine, rose, blackberry and vanilla.", None, None),
H_AR: ("A fruity floral unisex extrait de parfum with citrus, white flowers and white musk.", None, None),
}

SEO_DESC = {
H_CH: "Buy the Chloé women’s miniature perfume set, 4 x 5ml: Nomade, Rose Tangerine and Chloé. 100% authentic, free UK delivery over £40.",
H_AR: "Buy Armaf Club de Nuit Private Key To My Life Extrait de Parfum 100ml at Swansura UK. A fruity floral unisex extrait. 100% authentic.",
}


def main():
    mf = json.load(open(sys.argv[1])); live = json.load(open(sys.argv[2]))
    out = []
    for n in mf:
        h = n["handle"]; body = live[h]
        qa = re.match(r'<p class="sw-qa">.*?</p>', body, re.S).group(0)
        sw = n["sw"]; pdp = n["pdp"]
        sw2 = dict(sw, a=SW_A[h])
        ben, chips, how = PDP[h]
        pdp2 = dict(pdp, ben=ben)
        if chips is not None: pdp2["chips"] = chips
        if how is not None: pdp2["how"] = how
        seo2 = dict(n["seo"])
        if h in SEO_DESC:
            seo2["description"] = SEO_DESC[h]
            assert len(SEO_DESC[h]) <= 150 and "'" not in SEO_DESC[h], (h, len(SEO_DESC[h]))
        new = BODY[h].replace("GOSGUIDE", GOS_GUIDE).replace("\n", "")
        after = qa + new
        txt = " ".join([re.sub(r"<[^>]+>", " ", re.sub(r'href="[^"]*"', "", new))] + SW_A[h] + [ben] + pdp2["chips"] + pdp2["how"] + [seo2["description"]])
        hits = BAN.findall(NAMES.sub("", txt))
        assert not hits, (h, hits)
        print(h[:45], len(re.sub(r"<[^>]+>", " ", after).split()), "words")
        out.append({"id": n["id"], "handle": h,
                    "before": {"body": body, "sw": sw, "pdp": pdp, "seo": n["seo"]},
                    "after": {"body": after, "sw": sw2, "pdp": pdp2, "seo": seo2}})
    json.dump(out, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()

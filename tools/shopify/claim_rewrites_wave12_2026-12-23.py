"""Claim-free rewrites of the descriptions left under the wave-12 quick answers
(user, 23 Dec 2026: 'Yes, rewrite those descriptions without the claims'): 20 products.
Supplier text with 'long-lasting' / 'luxury' / 'sensual' / 'timeless' / 'lingers': The Woods Eden / Pure Shine /
Wild Roses, Signature Aura / Opal / Diamond / Paradiso (identical note lists: said so), Korloff Royal Rose +
Cuir Mythique, SAP Le Roi / Saffron Oud / Patchouli Intense / Vert Club, Fumeri Style 33; ADP Holiday set
('luxurious', guessed custom.sw answer); anatomē Somali Frankincense bath oil ('suitable for all skin types');
Hemel Patchouli For All ('oriental'); Vilvah Tan Protection / Everyday Care Milk / Oil Control kits (claims;
named by contents only, from the stored INCI).
Quick answer kept; body, custom.sw answers and custom.pdp ben (+ chips/how where they carried claims) rewritten.
SEO titles unchanged (title freeze); SEO descriptions rewritten where the family / gender was wrong or claims sat.

Usage: python3 tools/shopify/claim_rewrites_wave12_2026-12-23.py <mf.json> <live.json> <out json>
"""
import json, re, sys

BAN = re.compile(r"long[- ]lasting|lasting|all[- ]day|all-gender|iconic|timeless|powerful|luxur|premium|renowned|"
                 r"captivating|sensual|seductive|linger|oriental|radian|glow|refined|elegant|\bbarcode\b|perfect|best|"
                 r"bright(en|er)|dull|\beven\b|all skin|all types|chemical|repair|heal|soothe|calm|pigment|dark spot|"
                 r"\btan(ning)?\b|toning|natural formula|anti-|oil control|control excess|shine|texture|protect", re.I)
NAMES = re.compile(r"Tan Protection Kit|Oil Control Kit|Pure Shine", re.I)

AUTH = "<li>100% authentic, shipped from the UK</li>"
SIG_GUIDE = '<p>Every Signature and Fumeri scent we stock is compared in our <a href="/blogs/journal/fumeri-signature-dorient-guide">Fumeri and Signature D’orient guide</a>.</p>'
FUM_GUIDE = SIG_GUIDE
WOODS = '<p>See every scent in <a href="/collections/the-woods-collection">The Woods Collection</a>.</p>'
UNI = '<p>More shared scents by mood in our <a href="/blogs/journal/unisex-perfume-under-50">unisex perfume guide</a>.</p>'
SAP_C = '<p>See all four <a href="/collections/sap">SAP extraits</a>.</p>'
VPART = "<li>Official UK partner of Vilvah, shipped from the UK</li>"

def perfume(intro, notes, wears, good, tail):
    n = "".join(f"<li>{k} notes: {v}</li>" for k, v in notes)
    g = "".join(f"<li>{x}</li>" for x in good)
    return (f"<p>{intro}</p><h3>Fragrance notes</h3><ul>{n}</ul><h3>How it wears</h3><p>{wears}</p>"
            f"<h3>Good to know</h3><ul>{g}{AUTH}</ul>{tail}")

def L(h, t): return f'<a href="/products/{h}">{t}</a>'

SIGNOTES = [("Top", "Citrus Accords, Fruity Notes"), ("Heart", "Soft Florals, Amber"), ("Base", "Vanilla, Musk, Creamy Woods")]
SIGSAME = ("Signature lists the same notes for Aura, Opal, Diamond and Paradiso, so if you are choosing between them, "
           '<a href="/pages/contact">message us</a> and we will help.')

H = {}
BODY, SW_A, PDP, SEO_DESC = {}, {}, {}, {}

h = "hemel-patchouli-for-all-eau-de-parfum-100ml-luxury-unisex-woody-patchouli-fragrance"
BODY[h] = perfume(
 "Hemel Patchouli For All is a unisex eau de parfum that puts earthy patchouli at its centre, framed by woods and amber. Bergamot and spices give it a peppery start before the patchouli comes through with rose and cedarwood, and the drydown turns soft with sandalwood, musk and a little vanilla.",
 [("Top", "Bergamot, Spices"), ("Heart", "Patchouli, Rose, Cedarwood"), ("Base", "Amber, Musk, Sandalwood, Vanilla")],
 "This is a deep, woody scent with a warm amber edge, so it feels most at home in autumn and winter, or on cool evenings out. As an eau de parfum it carries a higher share of fragrance oil than an eau de toilette. The name says it plainly: it is made to be worn by anyone.",
 ["100ml spray", "Eau de parfum", "Unisex",
  "Also try: " + L("hemel-plateado-eau-de-parfum-100ml-luxury-unisex-spicy-woody-fragrance", "Hemel Plateado") + " or " + L("sap-patchouli-intense-extrait-de-parfum-100ml", "SAP Patchouli Intense")],
 UNI)
SW_A[h] = ["It opens with bergamot and spices, settles into patchouli, rose and cedarwood, and dries down to amber, musk, sandalwood and vanilla."]
PDP[h] = ("A woody unisex eau de parfum built around patchouli, with rose, cedarwood, amber and sandalwood.", None, None)

h = "the-woods-collection-eden-eau-de-parfum-100ml"
BODY[h] = perfume(
 "The Woods Collection Eden is a unisex eau de parfum with a short, clear note list: bergamot to open, rose at the heart, and moss, patchouli and musk underneath. It sits between fresh and earthy, with the rose keeping it soft.",
 [("Top", "Bergamot"), ("Heart", "Rose"), ("Base", "Moss, Patchouli, Musk")],
 "The bergamot gives a clean first spray, the rose takes over, and the moss and patchouli bring a green, earthy finish. It suits daytime wear all year and anyone who likes rose without much sweetness.",
 ["100ml spray", "Eau de parfum", "Unisex",
  "Also try: " + L("the-woods-collection-wild-roses-eau-de-parfum-100ml", "The Woods Collection Wild Roses") + " or " + L("hemel-patchouli-for-all-eau-de-parfum-100ml-luxury-unisex-woody-patchouli-fragrance", "Hemel Patchouli For All")],
 WOODS)
SW_A[h] = ["It opens with bergamot, settles into rose, and dries down to moss, patchouli and musk."]
PDP[h] = ("A unisex eau de parfum of bergamot, rose, moss, patchouli and musk: fresh at first, earthy underneath.", None, None)
SEO_DESC[h] = "Buy The Woods Collection Eden Eau De Parfum 100ml at Swansura UK. A woody unisex eau de parfum. 100% authentic, free UK delivery over £40."

h = "the-woods-collection-pure-shine-eau-de-parfum-100ml"
BODY[h] = perfume(
 "The Woods Collection Pure Shine is a clean unisex eau de parfum. Citrus accords and aromatic notes open it, soft florals and smooth woods form the heart, and musk, amber and creamy woods make up the base.",
 [("Top", "Citrus Accords, Aromatic Notes"), ("Heart", "Soft Florals, Smooth Woods"), ("Base", "Musk, Amber, Creamy Woods")],
 "It starts crisp and citrusy, then moves to a soft floral-woody middle and a warm, musky finish. The brand describes its notes as accords rather than single ingredients, so think of it as a clean, easy scent for work and daytime rather than a bold one.",
 ["100ml spray", "Eau de parfum", "Unisex",
  "Also try: " + L("the-woods-collection-eden-eau-de-parfum-100ml", "The Woods Collection Eden") + " or " + L("fumeri-style-33-unisex-eau-de-parfum-100ml", "Fumeri Style 33")],
 WOODS)
SW_A[h] = ["It opens with citrus accords and aromatic notes, settles into soft florals and smooth woods, and dries down to musk, amber and creamy woods."]
PDP[h] = ("A clean unisex eau de parfum: citrus and aromatic notes over soft florals, woods and musk.", None, None)
SEO_DESC[h] = "Buy The Woods Collection Pure Shine Eau De Parfum 100ml at Swansura UK. A woody unisex eau de parfum. 100% authentic, free UK delivery over £40."

h = "the-woods-collection-wild-roses-eau-de-parfum-100ml"
BODY[h] = perfume(
 "The Woods Collection Wild Roses is a rose eau de parfum for men and women. Fresh floral accords and fruity notes open it, rose petals and soft florals fill the heart, and amber, musk and creamy woods warm the base.",
 [("Top", "Fresh Floral Accords, Fruity Notes"), ("Heart", "Rose Petals, Soft Florals"), ("Base", "Amber, Musk, Creamy Woods")],
 "Rose is the centre of it from start to finish, with a fruity lift at first and a warmer, woody base as it settles. A good pick for rose lovers who want something softer than a dark, incense-led rose.",
 ["100ml spray", "Eau de parfum", "Unisex",
  "Also try: " + L("korloff-royal-rose-eau-de-parfum-88ml", "Korloff Royal Rose") + " or " + L("the-woods-collection-eden-eau-de-parfum-100ml", "The Woods Collection Eden")],
 WOODS)
SW_A[h] = ["It opens with fresh floral accords and fruity notes, settles into rose petals and soft florals, and dries down to amber, musk and creamy woods."]
PDP[h] = ("A unisex rose eau de parfum: fruity florals, rose petals, then amber, musk and creamy woods.", None, None)
SEO_DESC[h] = "Buy The Woods Collection Wild Roses Eau De Parfum 100ml at Swansura UK. A floral unisex eau de parfum. 100% authentic, free UK delivery over £40."

SIG = {
 "signature-aura-edp-100ml-15ml-refillable-travel-spray": ("Signature Aura", "a soft fruity floral eau de parfum for women", "100ml bottle with a 15ml refillable travel spray", "Eau de parfum, made for women",
   "Buy Signature Aura EDP 100ml at Swansura UK. A floral eau de parfum for women with a 15ml travel spray. 100% authentic, free UK delivery over £40.",
   ("signature-rose-100ml-edp-15ml-travel-spray", "Signature Rose")),
 "signature-opal-100ml-15ml-eau-de-parfum": ("Signature Opal", "a sweet, woody unisex eau de parfum", "100ml bottle with a 15ml travel spray", "Eau de parfum, unisex",
   "Buy Signature Opal 100ml at Swansura UK. A floral unisex eau de parfum with a 15ml travel spray. 100% authentic, free UK delivery over £40.",
   ("signature-santal-eau-de-parfum-100ml-15ml-unisex", "Signature Santal")),
 "signature-diamond-100ml-15ml-eau-de-parfum-set": ("Signature Diamond", "a clean, sweet unisex eau de parfum", "100ml bottle with a 15ml spray", "Eau de parfum, unisex",
   "Buy Signature Diamond 100ml at Swansura UK. A floral unisex eau de parfum with a 15ml spray. 100% authentic, free UK delivery over £40.",
   ("signature-musk-eau-de-parfum-100ml-15ml-funnel-unisex", "Signature Musk")),
 "signature-paradiso-edp-100ml-15ml-refillable-travel-spray": ("Signature Paradiso", "a fruity, woody unisex eau de parfum", "100ml bottle with a 15ml refillable travel spray", "Eau de parfum, unisex",
   "Buy Signature Paradiso EDP 100ml at Swansura UK. A floral unisex eau de parfum with a 15ml travel spray. 100% authentic, free UK delivery over £40.",
   ("signature-charm-edp-100ml-15ml-refillable-travel-spray", "Signature Charm")),
}
for h, (nm, kind, size, conc, seo, alt) in SIG.items():
    BODY[h] = perfume(
     f"{nm} is {kind} from Signature D’orient, sold as a {size}. Citrus and fruity notes open it, soft florals and amber make up the heart, and vanilla, musk and creamy woods sit in the base.",
     SIGNOTES,
     "It starts fresh and fruity, then turns softer and warmer as the amber and vanilla come through. The travel spray makes it easy to carry a little with you. " + SIGSAME,
     [size[0].upper() + size[1:], conc, "Also try: " + L(alt[0], alt[1])],
     SIG_GUIDE)
    SW_A[h] = ["It opens with citrus accords and fruity notes, settles into soft florals and amber, and dries down to vanilla, musk and creamy woods."]
    PDP[h] = (f"{nm}: citrus and fruity notes, soft florals and amber, then vanilla, musk and creamy woods, with a 15ml spray.", None, None)
    SEO_DESC[h] = seo

h = "korloff-royal-rose-eau-de-parfum-88ml"
BODY[h] = perfume(
 "Korloff Royal Rose is a unisex rose eau de parfum with a smoky side. Bergamot, mandarin and pink pepper open it, rose meets elemi and incense at the heart, and woody notes, sandalwood and patchouli settle underneath.",
 [("Top", "Bergamot, Mandarin, Pink Pepper"), ("Heart", "Rose, Elemi, Incense"), ("Base", "Woody Notes, Sandalwood, Patchouli")],
 "The citrus and pepper give a crisp start, then the incense and elemi add a resinous edge to the rose. It suits cooler months and evenings, and anyone who likes rose with some smoke rather than sweetness.",
 ["88ml spray", "Eau de parfum", "Unisex",
  "Also try: " + L("royal-oud-korloff-paris-eau-de-parfum-88ml", "Korloff Royal Oud") + " or " + L("the-woods-collection-wild-roses-eau-de-parfum-100ml", "The Woods Collection Wild Roses")],
 '<p>See every <a href="/collections/korloff">Korloff</a> scent we stock.</p>')
SW_A[h] = ["It opens with bergamot, mandarin and pink pepper, settles into rose, elemi and incense, and dries down to woody notes, sandalwood and patchouli."]
PDP[h] = ("A unisex rose eau de parfum with incense and elemi, on sandalwood and patchouli.", None, None)

h = "korloff-cuir-mythique-eau-de-parfum-100ml"
BODY[h] = perfume(
 "Korloff Cuir Mythique is a unisex leather eau de parfum. Juniper, pine and mandarin give it a cold, green opening, iris, galbanum and ginger form the heart, and leather, smoky notes and an ink accord make up the base.",
 [("Top", "Juniper, Pine, Mandarin Orange"), ("Heart", "Iris, Galbanum, Ginger"), ("Base", "Leather, Smoky Notes, Ink")],
 "It starts fresh and resinous, softens with powdery iris and ginger, and finishes dark and smoky. Leather scents like this suit autumn and winter, and anyone who wants something unusual rather than sweet.",
 ["100ml spray", "Eau de parfum", "Unisex",
  "Also try: " + L("fumeri-smokey-leather-unisex-eau-de-parfum-100ml", "Fumeri Smokey Leather") + " or " + L("korloff-royal-rose-eau-de-parfum-88ml", "Korloff Royal Rose")],
 '<p>See every <a href="/collections/korloff">Korloff</a> scent we stock.</p>')
SW_A[h] = ["It opens with juniper, pine and mandarin, settles into iris, galbanum and ginger, and dries down to leather, smoky notes and ink."]
PDP[h] = ("A unisex leather eau de parfum: juniper and pine, iris and ginger, then smoky leather.", None, None)
SEO_DESC[h] = "Buy Korloff Cuir Mythique Eau De Parfum 100ml at Swansura UK. A smoky leather unisex eau de parfum. 100% authentic, free UK delivery over £40."

h = "sap-le-roi-extrait-de-parfum-100ml"
BODY[h] = perfume(
 "SAP Le Roi is a unisex extrait de parfum that pairs a fruity opening with smoke and moss. Pineapple, bergamot, blackcurrant and apple open it, birch, patchouli and Moroccan rose form the heart, and musk, oakmoss, ambergris and vanilla sit in the base.",
 [("Top", "Pineapple, Bergamot, Blackcurrant, Apple"), ("Heart", "Birch, Patchouli, Moroccan Rose"), ("Base", "Musk, Oakmoss, Ambergris, Vanilla")],
 "The fruit comes first, then smoky birch and patchouli take over, and the oakmoss and vanilla give a soft, mossy finish. As an extrait it holds a higher share of fragrance oil than an eau de parfum, so start with a spray or two.",
 ["100ml spray", "Extrait de parfum", "Unisex",
  "Also try: " + L("sap-vert-club-extrait-de-parfum-100ml", "SAP Vert Club") + " or " + L("sap-patchouli-intense-extrait-de-parfum-100ml", "SAP Patchouli Intense")],
 SAP_C)
SW_A[h] = ["It opens with pineapple, bergamot, blackcurrant and apple, settles into birch, patchouli and Moroccan rose, and dries down to musk, oakmoss, ambergris and vanilla."]
PDP[h] = ("A unisex extrait: pineapple and blackcurrant, then smoky birch and patchouli, on oakmoss and vanilla.", None, None)
SEO_DESC[h] = "Buy Sap Le Roi Extrait De Parfum 100ml at Swansura UK. A fruity, woody unisex extrait de parfum. 100% authentic, free UK delivery over £40."

h = "sap-saffron-oud-extrait-de-parfum-100ml"
BODY[h] = perfume(
 "SAP Saffron Oud is a unisex extrait de parfum built on saffron and oud. Saffron and warm spices open it, oud, cedarwood and smoky woods form the heart, and amber, leather and musk make up the base.",
 [("Top", "Saffron, Warm Spices"), ("Heart", "Oud, Cedarwood, Smoky Woods"), ("Base", "Amber, Leather, Musk")],
 "Spice leads, then the oud and smoky woods come through, with leather and amber warming the finish. It is a scent for cooler weather and evenings. As an extrait it holds a higher share of fragrance oil than an eau de parfum, so start with a spray or two.",
 ["100ml spray", "Extrait de parfum", "Unisex",
  "Also try: " + L("sap-oud-leopard-fr-extrait-de-parfum-100ml", "SAP Oud Leopard") + " or " + L("fumeri-oud-saffron-for-men-eau-de-parfum-100ml", "Fumeri Oud Saffron")],
 '<p>More oud scents in our <a href="/blogs/journal/oud-perfume-under-60">oud perfume under £60 guide</a>.</p>')
SW_A[h] = ["It opens with saffron and warm spices, settles into oud, cedarwood and smoky woods, and dries down to amber, leather and musk."]
PDP[h] = ("A unisex oud extrait: saffron and spice, then oud and smoky woods, on amber, leather and musk.", None, None)

h = "sap-patchouli-intense-extrait-de-parfum-100ml"
BODY[h] = perfume(
 "SAP Patchouli Intense is a unisex extrait de parfum built around patchouli. Spiced citrus and aromatic notes open it, patchouli, cedarwood and smoky woods form the heart, and amber, vanilla and musk soften the base.",
 [("Top", "Spiced Citrus, Aromatic Notes"), ("Heart", "Patchouli, Cedarwood, Smoky Woods"), ("Base", "Amber, Vanilla, Musk")],
 "The citrus is brief; the earthy patchouli and smoky woods are the main part of it, with vanilla and amber rounding off the finish. It suits autumn and winter. As an extrait it holds a higher share of fragrance oil than an eau de parfum, so start with a spray or two.",
 ["100ml spray", "Extrait de parfum", "Unisex",
  "Also try: " + L("hemel-patchouli-for-all-eau-de-parfum-100ml-luxury-unisex-woody-patchouli-fragrance", "Hemel Patchouli For All") + " or " + L("sap-le-roi-extrait-de-parfum-100ml", "SAP Le Roi")],
 SAP_C)
SW_A[h] = ["It opens with spiced citrus and aromatic notes, settles into patchouli, cedarwood and smoky woods, and dries down to amber, vanilla and musk."]
PDP[h] = ("A unisex patchouli extrait with cedarwood and smoky woods, on amber, vanilla and musk.", None, None)

h = "sap-vert-club-extrait-de-parfum-100ml"
BODY[h] = perfume(
 "SAP Vert Club is a green, woody unisex extrait de parfum. Bergamot, a citrus accord and aromatic greens open it, green notes, cedarwood and soft spices form the heart, and amber, musk and vetiver make up the base.",
 [("Top", "Bergamot, Citrus Accord, Aromatic Greens"), ("Heart", "Green Notes, Cedarwood, Soft Spices"), ("Base", "Amber, Musk, Vetiver")],
 "It starts crisp and green, turns woody with cedar, and finishes with earthy vetiver and a little amber. The freshest of the SAP extraits we stock, it works for daytime and warmer weather. As an extrait it holds a higher share of fragrance oil than an eau de parfum, so start with a spray or two.",
 ["100ml spray", "Extrait de parfum", "Unisex",
  "Also try: " + L("sap-le-roi-extrait-de-parfum-100ml", "SAP Le Roi") + " or " + L("fumeri-style-33-unisex-eau-de-parfum-100ml", "Fumeri Style 33")],
 SAP_C)
SW_A[h] = ["It opens with bergamot, a citrus accord and aromatic greens, settles into green notes, cedarwood and soft spices, and dries down to amber, musk and vetiver."]
PDP[h] = ("A green, woody unisex extrait: bergamot and greens, cedarwood and spice, then vetiver and amber.", None, None)
SEO_DESC[h] = "Buy Sap Vert Club Extrait De Parfum 100ml at Swansura UK. A green, woody unisex extrait de parfum. 100% authentic, free UK delivery over £40."

h = "fumeri-style-33-unisex-eau-de-parfum-100ml"
BODY[h] = perfume(
 "Fumeri Style 33 is a unisex eau de parfum that moves from fresh to warm. Bergamot, a citrus accord and aromatic notes open it, soft spices, cedarwood and amber form the heart, and musk, sandalwood and vanilla make up the base.",
 [("Top", "Bergamot, Citrus Accord, Aromatic Notes"), ("Heart", "Soft Spices, Cedarwood, Amber"), ("Base", "Musk, Sandalwood, Vanilla")],
 "A clean citrus start gives way to gentle spice and cedar, then a soft, creamy sandalwood and vanilla finish. Easy to wear for work and daytime, and warm enough for evenings.",
 ["100ml spray", "Eau de parfum", "Unisex",
  "Also try: " + L("fumeri-gris-unisex-eau-de-parfum-100ml", "Fumeri Gris") + " or " + L("sap-vert-club-extrait-de-parfum-100ml", "SAP Vert Club")],
 FUM_GUIDE)
SW_A[h] = ["It opens with bergamot, a citrus accord and aromatic notes, settles into soft spices, cedarwood and amber, and dries down to musk, sandalwood and vanilla."]
PDP[h] = ("A unisex eau de parfum: bergamot and citrus, soft spice and cedar, then sandalwood and vanilla.", None, None)
SEO_DESC[h] = "Buy Fumeri Style 33 Unisex Eau De Parfum 100ml at Swansura UK. A woody unisex eau de parfum. 100% authentic, free UK delivery over £40."

h = "acqua-di-parma-holiday-discovery-set-edp-3x12ml"
BODY[h] = ("<p>The Acqua di Parma Holiday Discovery Set holds three 12ml eau de parfum sprays, so you can try three different scents before choosing a full bottle, or give them as a gift.</p>"
 "<h3>What's in the set</h3><ul><li>Osmanthus Eau de Parfum 12ml: a warm floral built around osmanthus</li>"
 "<li>Yuzu Eau de Parfum 12ml: a fresh, tart citrus scent built around yuzu</li>"
 "<li>Lily of the Valley Eau de Parfum 12ml: a fresh, green floral</li></ul>"
 "<h3>How to wear it</h3><p>Each spray is small enough for a handbag or travel bag. Try one at a time on skin rather than on a paper strip, and give each a few hours to settle before deciding. The yuzu suits warm days, the osmanthus cooler ones.</p>"
 "<h3>Good to know</h3><ul><li>3 x 12ml sprays</li><li>Eau de parfum, unisex</li>"
 "<li>Also try: " + L("acqua-di-parma-blu-mediterraneo-discovery-set-3x12ml", "Acqua di Parma Blu Mediterraneo Discovery Set") + "</li>" + AUTH + "</ul>"
 '<p>Every Acqua di Parma scent we stock is compared in our <a href="/blogs/journal/acqua-di-parma-guide">Acqua di Parma guide</a>.</p>')
SW_A[h] = ["Three 12ml eau de parfum sprays: Osmanthus (a warm floral), Yuzu (a tart citrus) and Lily of the Valley (a fresh, green floral)."]
PDP[h] = ("Three 12ml Acqua di Parma eau de parfum sprays: Osmanthus, Yuzu and Lily of the Valley.", ["Discovery set", "Unisex", "Eau de parfum"], None)
SEO_DESC[h] = "Buy Acqua di Parma Holiday Discovery Set EDP 3x12ml at Swansura UK: Osmanthus, Yuzu and Lily of the Valley. Free UK delivery over £40."

h = "bath-shower-oil-somali-frankincense"
BODY[h] = ("<p>anatomē Bath &amp; Shower Oil Somali Frankincense is a 150ml oil for the bath or the shower. Jojoba, coconut and sunflower oils leave skin feeling moisturised, and Somali frankincense, clary sage and Rose Damascena extract give it a resinous, softly floral scent.</p>"
 "<h3>Key ingredients</h3><ul><li>Jojoba, coconut and sunflower oils, the plant-oil base</li><li>Somali frankincense, a dry, resinous note</li>"
 "<li>Clary sage, a green, herbal note</li><li>Rose Damascena extract, a subtle rose scent</li></ul>"
 "<h3>How to use</h3><p>Smooth over damp skin as the last step in your shower, or add to running bath water. Oil can make the bath or shower floor slippery, so take care. Patch test before first use, and do not use on broken or irritated skin.</p>"
 "<h3>Good to know</h3><ul><li>Size: 150ml</li><li>Contains essential oils; if your skin is sensitive, patch test first</li>" + AUTH +
 "<li>Pairs well with: " + L("bath-shower-oil-with-roman-chamomile-cornish-lavender", "anatomē Roman Chamomile &amp; Cornish Lavender Bath &amp; Shower Oil") + "</li></ul>"
 '<p>More on the range in our <a href="/blogs/journal/anatome-guide">anatomē guide</a>.</p>')
SW_A[h] = ["anatomē Bath & Shower Oil Somali Frankincense is a 150ml oil for the bath or the shower, scented with Somali frankincense, clary sage and rose.",
           "Jojoba, coconut and sunflower oils form the base, with Somali frankincense, clary sage and Rose Damascena extract for the scent. The full ingredient list is printed on the pack.",
           "Smooth over damp skin at the end of a shower, or add to running bath water. Patch test 24 hours before first use.",
           "It contains essential oils, so if your skin is sensitive, patch test 24 hours before first use."]
PDP[h] = ("A 150ml bath and shower oil of jojoba, coconut and sunflower oils, scented with Somali frankincense, clary sage and rose.",
          ["Bath & shower oil", "Plant oils", "Frankincense scent"], None)

h = "vilvah-tan-protection-kit"
BODY[h] = ("<p>This Vilvah kit pairs two products: Skin Finish Sunscreen SPF 50 PA+++ for the morning and the Milk Mud Mask for once or twice a week.</p>"
 "<h3>What's in the kit</h3><ul>"
 "<li>Skin Finish Sunscreen SPF 50 PA+++: a water-based face sunscreen whose filters include titanium dioxide, with glycerin, niacinamide, sodium hyaluronate and ceramides</li>"
 "<li>Milk Mud Mask: a kaolin clay mask with licorice root extract, glycerin, oat milk extract and saffron extract</li></ul>"
 "<h3>How to use</h3><p>Sunscreen: apply generously as the last step of your morning routine and reapply through the day when you are outdoors. Mask: spread a thin layer over clean, dry skin, avoiding the eyes, leave it for the time on the pack, then rinse with lukewarm water. Patch test each product 24 hours before first use.</p>"
 "<h3>Good to know</h3><ul><li>Two full-size products</li><li>Full ingredient lists on the Ingredients tab</li>" + VPART +
 "<li>Pairs well with: " + L("milk-drops-brightening-serum-40-ml-rice-milk-alpha-arbutin-skin-brightening-treatment-for-dark-spots-uneven-skin-tone", "Vilvah Milk Drops serum") + "</li></ul>"
 '<p>How clay masks fit into a routine: our <a href="/blogs/journal/face-mask-guide">face mask guide</a>.</p>')
SW_A[h] = ["A Vilvah kit of Skin Finish Sunscreen SPF 50 PA+++ and the Milk Mud Mask, a kaolin clay mask with oat milk and saffron extracts.",
           None, "Use the sunscreen as the last morning step and reapply outdoors; use the mask once or twice a week on clean skin and rinse off. Patch test 24 hours before first use.",
           "If your skin is sensitive, patch test each product 24 hours before first use."]
PDP[h] = ("A Vilvah kit of Skin Finish Sunscreen SPF 50 PA+++ and the Milk Mud Mask, a kaolin clay face mask.",
          ["Sunscreen + mask", "SPF 50", "Kaolin clay"], None)
SEO_DESC[h] = "Vilvah kit: Skin Finish Sunscreen SPF 50 PA+++ and the Milk Mud Mask. Official UK partner: 100% authentic, free UK delivery over £40."

h = "vilvah-everyday-care-milk-kit"
BODY[h] = ("<p>This Vilvah kit brings together three products for a simple morning routine: a toner, a serum and a face sunscreen. It does not include a cleanser, so use your usual face wash first.</p>"
 "<h3>What's in the kit</h3><ul>"
 "<li>Milk Face Toner: earth marine water, glycerin, rice milk extract and glycolic acid</li>"
 "<li>Milk Drops serum: aloe vera juice, betaine, glycerin, hyaluronic acid, alpha arbutin and rice milk extract</li>"
 "<li>Melt-in-Milk Sunscreen SPF 50: UV filters including Tinosorb M, Tinosorb S and zinc oxide, with carrot seed, apricot, basil and soy milk extracts</li></ul>"
 "<h3>How to use</h3><p>After cleansing, sweep the toner over the face, then press in a few drops of serum, and finish with sunscreen as the last morning step, reapplying when you are outdoors. The toner contains glycolic acid, so start with a few times a week and always wear sunscreen during the day. Patch test each product 24 hours before first use.</p>"
 "<h3>Good to know</h3><ul><li>Three products: toner, serum, sunscreen</li><li>Full ingredient lists on the Ingredients tab</li>" + VPART +
 "<li>Pairs well with: " + L("vilvah-store-milk-powder-face-wash-50g-brightening-powder-to-foam-cleanser-with-rice-complex-hyaluronic-acid-papain-for-normal-to-oily-skin-fragrance-talc-free", "Vilvah Milk Powder Face Wash") + "</li></ul>"
 '<p>More on the brand in our <a href="/blogs/journal/vilvah-uk">Vilvah in the UK guide</a>.</p>')
SW_A[h] = ["A Vilvah kit of Milk Face Toner, Milk Drops serum and Melt-in-Milk Sunscreen SPF 50 for a morning routine. It has no cleanser.",
           None, "After cleansing: toner, then a few drops of serum, then sunscreen as the last morning step. The toner contains glycolic acid, so wear sunscreen in the day. Patch test 24 hours before first use.",
           "If your skin is sensitive, patch test each product 24 hours before first use; start the glycolic toner a few times a week."]
PDP[h] = ("A Vilvah kit of Milk Face Toner, Milk Drops serum and Melt-in-Milk Sunscreen SPF 50 for the morning.",
          ["Toner + serum + SPF", "Rice milk", "Morning routine"], None)

h = "vilvah-oil-control-kit"
BODY[h] = ("<p>This Vilvah kit pairs two products: the Milk Powder Face Wash for everyday cleansing and the Milk Mud Mask for once or twice a week. The brand made it with oily and combination skin in mind.</p>"
 "<h3>What's in the kit</h3><ul>"
 "<li>Milk Powder Face Wash: a powder cleanser that foams with water, with corn starch, rice powder, rice milk extract, oat flour, hyaluronic acid, papain and saffron extract</li>"
 "<li>Milk Mud Mask: a kaolin clay mask with licorice root extract, glycerin, oat milk extract and saffron extract</li></ul>"
 "<h3>How to use</h3><p>Face wash: tip a little powder into wet palms, work it into a foam and massage over damp skin, then rinse. Mask: spread a thin layer over clean, dry skin, avoiding the eyes, leave it for the time on the pack, then rinse with lukewarm water. Patch test each product 24 hours before first use.</p>"
 "<h3>Good to know</h3><ul><li>Two full-size products</li><li>Full ingredient lists on the Ingredients tab</li>" + VPART +
 "<li>Pairs well with: " + L("vilvah-milk-face-toner-100ml-earth-marine-water-rice-milk-glycolic-acid-pore-minimizer-hydrating-brightening-toner", "Vilvah Milk Face Toner") + "</li></ul>"
 '<p>Choosing a cleanser for your skin type: our <a href="/blogs/journal/face-wash-for-your-skin-type">face wash guide</a>.</p>')
SW_A[h] = ["A Vilvah kit of the Milk Powder Face Wash and the Milk Mud Mask, made with oily and combination skin in mind.",
           None, "Use the face wash daily (mix the powder with water to a foam) and the mask once or twice a week on clean skin, then rinse. Patch test 24 hours before first use.",
           "Made with oily and combination skin in mind. If your skin is sensitive, patch test each product 24 hours before first use."]
PDP[h] = ("A Vilvah kit of the Milk Powder Face Wash and the Milk Mud Mask, a kaolin clay face mask.",
          ["Face wash + mask", "Kaolin clay", "Powder cleanser"], None)

def main():
    mf = json.load(open(sys.argv[1])); live = json.load(open(sys.argv[2]))
    out = []
    for n in mf:
        h = n["handle"]; body = live[h]
        qa = re.match(r'<p class="sw-qa">.*?</p>', body, re.S).group(0)
        sw = n["sw"]; pdp = n["pdp"]
        a = [x if x is not None else sw["a"][i] for i, x in enumerate(SW_A[h])]
        sw2 = dict(sw, a=a)
        ben, chips, how = PDP[h]
        pdp2 = dict(pdp, ben=ben)
        if chips is not None: pdp2["chips"] = chips
        if how is not None: pdp2["how"] = how
        seo2 = dict(n["seo"])
        if h in SEO_DESC:
            seo2["description"] = SEO_DESC[h]
            assert len(SEO_DESC[h]) <= 150 and "'" not in SEO_DESC[h], (h, len(SEO_DESC[h]))
        new = BODY[h].replace("\n", "")
        after = qa + new
        txt = " ".join([re.sub(r"<[^>]+>", " ", re.sub(r'href="[^"]*"', "", new))] + a + [ben] + pdp2["chips"] + pdp2["how"] + [seo2["description"]])
        hits = BAN.findall(NAMES.sub("", txt))
        assert not hits, (h, hits)
        print(h[:45], len(re.sub(r"<[^>]+>", " ", after).split()), "words")
        out.append({"id": n["id"], "handle": h,
                    "before": {"body": body, "sw": sw, "pdp": pdp, "seo": n["seo"]},
                    "after": {"body": after, "sw": sw2, "pdp": pdp2, "seo": seo2}})
    assert len(out) == len(BODY) == 20
    json.dump(out, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()

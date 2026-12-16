"""Valentine's Day gifts collection (user, 16 Dec 2026: 'Create the Valentine's Day collection page too').
Manual collection 'valentines-day-gifts': the in-stock products of the two Valentine guides (her first, then him),
same metafields as the 9 Nov gift pages (custom.h1/eyebrow/seo_heading/seo_copy/faq/related), published to the same 5
publications as perfume-gift-sets-for-her. NO PRICES (only £40 / £70 thresholds). No order-by dates.
Usage: python3 tools/shopify/valentines_collection_2026-12-16.py <allp_map.json>  ->  docs/seo/valentines_collection_2026-12-16.json
"""
import json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
ALL = json.load(open(sys.argv[1]))
avail = lambda h: any(v["available"] for v in ALL[h]["variants"])

HER = [
    "gucci-bloom-eau-de-parfum-gift-set-100ml-10ml-body-lotion-100ml-women-s-fragrance-set",
    "elie-saab-le-parfum-lumiere-eau-de-parfum-gift-set-90ml-10ml-body-lotion-75ml-women-s-fragrance-set",
    "dolce-gabbana-devotion-eau-de-parfum-gift-set-50ml-10ml-women-s-fragrance-set",
    "lalique-perles-eau-de-parfum-100ml",
    "thomas-kosmala-no-10-desire-du-coeur-eau-de-parfum-100ml",
    "narciso-rodriguez-musc-noir-for-her-eau-de-parfum",
    "mugler-angel-elixir-eau-de-parfum-refillable-star",
    "trussardi-ruby-red-eau-de-parfum-gift-set-60ml-stardust-body-emulsion-125ml-women-s-fragrance-set",
    "chloe-nomade-eau-de-parfum-gift-set-75ml-20ml-travel-spray-women-s-floral-chypre-fragrance-set",
    "roberto-cavalli-paradiso-assoluto-eau-de-parfum-100ml",
    "lalique-satine-eau-de-parfum-100ml",
    "lattafa-yara-candy-eau-de-parfum-100ml",
    "maison-alhambra-narissa-ruby-eau-de-parfum-100ml",
    "calvin-klein-my-euphoria-eau-de-parfum-10ml-miniature-women-s-floral-gourmand-fragrance",
]
HIM = [
    "tom-ford-noir-extreme-parfum-100ml-for-men",
    "dolce-gabbana-the-one-for-men-eau-de-parfum-100ml-luxury-men-s-fragrance",
    "bvlgari-man-in-black-eau-de-parfum-100ml-luxury-men-s-fragrance",
    "guerlain-habit-rouge-eau-de-parfum-100ml-luxury-men-s-amber-woody-fragrance",
    "versace-eros-parfum",
    "dolce-gabbana-k-eau-de-parfum-gift-set-50ml-5ml-men-s-fragrance-set",
    "azzaro-the-most-wanted-eau-de-toilette-intense-gift-set-100ml-2x10ml-men-s-fragrance-set",
    "salvatore-ferragamo-intense-leather-eau-de-parfum-gift-set-100ml-10ml-100ml",
    "bvlgari-man-terrae-essence-eau-de-parfum-gift-set-100ml-15ml-new-pack-men-s-fragrance-set",
    "joop-homme-le-parfum-75ml-men-s-warm-spicy-amber-fragrance",
    "paco-rabanne-1-million-eau-de-toilette-200ml",
    "mugler-alien-man-eau-de-toilette-body-shampoo-travel-set-100ml-50ml",
    "paco-rabanne-mens-miniature-set-phantom-invictus-1-million-elixir-1-million-4-x-5ml",
    "chopard-oud-malaki-eau-de-parfum-80ml-luxury-men-s-oud-fragrance",
]
SHARE = ["tom-ford-black-orchid-parfum-100ml-unisex"]
PRODUCTS = HER + HIM + SHARE
for h in PRODUCTS:
    assert h in ALL and avail(h), h

VH, VM = "/blogs/journal/valentines-day-perfume-for-her", "/blogs/journal/valentines-day-aftershave-for-him"
A = lambda u, t: f'<a href="{u}">{t}</a>'
P = lambda h, t: A("/products/" + h, t)
COPY = (
    f"<p>Valentine’s Day gifts that say you know them: a perfume in the mood they already love, a gift set with a travel spray or body lotion, or a miniature set when you are not sure. Everything on this page is 100% authentic and ships from the UK. For ideas grouped by mood with the notes in each, read our {A(VH, 'Valentine’s Day perfume for her')} and {A(VM, 'Valentine’s Day aftershave for him')} guides.</p>"
    f"<h3>For her</h3><p>For romantic florals, {P(HER[3], 'Lalique Perles')} pairs rose and orris with a touch of pepper, and the {P(HER[0], 'Gucci Bloom gift set')} adds a travel spray and body lotion to a white floral. If she likes sweet scents, the {P(HER[2], 'Dolce &amp; Gabbana Devotion gift set')} is candied citrus over vanilla, and {P(HER[4], 'Thomas Kosmala No. 10 Desire du Coeur')} brings vanilla, peach and rose. For something soft and close to the skin, {P(HER[5], 'Narciso Rodriguez Musc Noir For Her')} is plum, musk and suede.</p>"
    f"<h3>For him</h3><p>Warm and spicy picks include {P(HIM[0], 'Tom Ford Noir Extreme Parfum')} and {P(HIM[1], 'Dolce &amp; Gabbana The One for Men')}. For something fresh, try {P(HIM[4], 'Versace Eros Parfum')}; for leather and woods, {P(HIM[2], 'Bvlgari Man in Black')} or {P(HIM[3], 'Guerlain Habit Rouge')}. Not sure of his taste? The {P(HIM[12], 'Paco Rabanne men’s miniature set')} holds four scents to try.</p>"
    f"<h3>To share</h3><p>{P(SHARE[0], 'Tom Ford Black Orchid Parfum')} is unisex: truffle, plum, rum and black orchid over patchouli. More ideas are in {A('/collections/perfume-gift-sets-for-her', 'perfume gift sets for her')} and {A('/collections/aftershave-gift-sets-for-him', 'aftershave gift sets for him')}.</p>"
    "<p>Orders placed before 1pm on a working day usually ship the same or next working day, and you choose Standard, Two-day or Next-day delivery at checkout. UK delivery is free on orders over £40, and orders over £70 get £5 off with code SAVE5.</p>"
)
FAQ = [
    ["What is a good Valentine’s Day gift?", "A perfume in the mood they already wear: a rose or white floral, a sweet vanilla scent or a warm, musky one for her; warm and spicy, fresh, or leather and woods for him. Our Valentine’s Day guides group the picks on this page by mood."],
    ["What if I don’t know their perfume?", "Choose a gift set with a travel spray, or a miniature set such as the Paco Rabanne men’s miniature set, so they can try several scents."],
    ["Are the perfumes genuine?", "Yes. Every product at Swansura is 100% authentic and ships from the UK."],
    ["How does delivery work?", "Orders before 1pm on a working day usually ship the same or next working day. Choose Standard, Two-day or Next-day delivery at checkout. UK delivery is free on orders over £40, and unopened items can be returned within 14 days."],
]
EXPLORE = [["All products", "/collections/all"], ["Fragrance", "/collections/fragrance"], ["Gifts & Sets", "/collections/sets-combos"],
           ["Skincare", "/collections/skincare"], ["Bath & Body", "/collections/bodycare"], ["Gucci", "/collections/gucci"],
           ["Tom Ford", "/collections/tom-ford"], ["Lalique", "/collections/lalique"], ["Dolce & Gabbana", "/collections/dolce-gabbana"]]
CHIPS = [["Perfume gift sets for her", "/collections/perfume-gift-sets-for-her"], ["Aftershave gift sets for him", "/collections/aftershave-gift-sets-for-him"],
         ["Perfume for women", "/collections/perfume-for-women"], ["Perfume for men", "/collections/perfume-for-men"],
         ["Unisex perfume", "/collections/unisex-perfume"], ["Travel size & mini perfumes", "/collections/travel-size-minis"],
         ["Gifts under £50", "/collections/gifts-under-50"], ["Luxury gifts over £50", "/collections/gifts-over-50"]]
mt = "Valentine’s Day Gifts UK 2027: For Her & Him | Swansura"
md = "Valentine’s Day gifts in stock now: perfume and aftershave for her and him, gift sets and minis. 100% authentic, free UK delivery over £40."
assert len(mt) <= 60 and len(md) <= 150, (len(mt), len(md))
mf = lambda k, t, v: {"namespace": "custom", "key": k, "type": t, "value": v}
out = {
    "input": {"title": "Valentine's Day Gifts", "handle": "valentines-day-gifts", "sortOrder": "MANUAL",
              "seo": {"title": mt, "description": md},
              "products": [f"gid://shopify/Product/{ALL[h]['id']}" for h in PRODUCTS],
              "metafields": [mf("h1", "single_line_text_field", "Valentine’s Day Gifts: Perfume for Her and Him"),
                             mf("eyebrow", "single_line_text_field", "Valentine’s Day 2027"),
                             mf("seo_heading", "single_line_text_field", "Valentine’s Day gifts for her and him"),
                             mf("seo_copy", "multi_line_text_field", COPY),
                             mf("faq", "json", json.dumps(FAQ, ensure_ascii=False)),
                             mf("related", "json", json.dumps({"facet_label": "", "facet": [], "chips": CHIPS, "explore": EXPLORE}, ensure_ascii=False))]},
    "products": PRODUCTS,
    "publications": ["gid://shopify/Publication/311889527171", "gid://shopify/Publication/311889592707", "gid://shopify/Publication/348448522627",
                     "gid://shopify/Publication/349824680323", "gid://shopify/Publication/350578442627"],
}
p = ROOT / "docs/seo/valentines_collection_2026-12-16.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(len(PRODUCTS), "products;", len(re.sub(r"<[^>]+>", " ", COPY).split()), "words;", len(mt), len(md), "->", p)

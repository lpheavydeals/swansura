"""Claim-free rewrites of the three skincare descriptions left under the wave-8 quick answers
(user, 21 Dec 2026: 'Yes, rewrite the three skincare descriptions'): Deyga Tea Tree Facial Toner,
Deyga Vitamin C Daily Glow Combo, Vilvah AM Brightening Kit. Quick answer kept; body, custom.sw answers
and custom.pdp ben/chips/how rewritten from each product's stored INCI only; SEO description of the AM kit
reworded (titles frozen, resent unchanged).

Usage: python3 tools/shopify/claim_rewrites_wave8_2026-12-21.py <admin nodes json> <out json>
"""
import json, re, sys

BAN = re.compile(r"acne|blemish|pore|oil control|sebum|brighten|radian|dark spot|pigment|anti-?ageing|ageing|"
                 r"glow(?!guard)|dull|even[- ]?(skin )?tone|soothe|heal|repair|all skin types|chemical|clearer|protects? against", re.I)

BODY = {
"deyga-tea-tree-facial-toner-100ml": """<p>Deyga Tea Tree Facial Toner is a 100ml face toner with a very short ingredient list: distilled water with tea tree and mulethi (liquorice root). Use it after cleansing, before your serum and moisturiser, as a light watery step.</p>
<h3>Key ingredients</h3><ul>
<li>Tea tree (Melaleuca alternifolia): a herbal leaf with a fresh, sharp scent</li>
<li>Mulethi (Glycyrrhiza glabra, liquorice root): a root long used in Indian skincare</li>
<li>Distilled water: the base of the toner</li></ul>
<h3>How to use</h3>
<p>After cleansing, mist over the face or sweep it on with a cotton pad, avoiding the eyes. Let it settle, then follow with serum and moisturiser. Use morning and evening. Patch test before first use, as tea tree does not suit everyone, and skip broken or irritated skin.</p>
<h3>Good to know</h3><ul>
<li>Size: 100ml</li>
<li>Three ingredients, no added alcohol listed</li>
<li>Official UK partner of Deyga, shipped from the UK</li>
<li>Full ingredient list on the Ingredients tab</li>
<li>Pairs well with: <a href="/products/deyga-oat-milk-face-wash-100-ml">Deyga Oat Milk Face Wash</a> or <a href="/products/deyga-light-moisturising-face-cream-30g">Deyga Light Moisturising Face Cream</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/toner-for-dry-skin">how to choose a toner</a>.</p>""",
"deyga-vitamin-c-daily-glow-combo": """<p>This Deyga combo pairs two vitamin C products for a simple routine: the Vitamin C Foaming Face Wash and the 10% Vitamin C Face Serum. Both use ascorbyl glucoside, a stable form of vitamin C, with citrus extracts.</p>
<h3>What's in the kit</h3><ul>
<li>Vitamin C Foaming Face Wash: a gel wash with mild coconut-derived cleansers (decyl glucoside, disodium cocoyl glutamate), ascorbyl glucoside, citrus extracts, lemon hydrosol and glycerine</li>
<li>10% Vitamin C Face Serum: a water-based serum with ascorbyl glucoside, citrus extracts, glycerine and a cooling menthol complex</li></ul>
<h3>How to use</h3><ul>
<li>Massage a little face wash over damp skin and rinse.</li>
<li>Apply a few drops of serum to clean, dry skin and let it absorb.</li>
<li>Follow with moisturiser, and sunscreen in the day.</li>
<li>Patch test before first use and keep away from the eyes; the serum contains menthol.</li></ul>
<h3>Good to know</h3><ul>
<li>Two products: face wash and serum</li>
<li>Both contain added fragrance</li>
<li>Official UK partner of Deyga, shipped from the UK</li>
<li>Full ingredient list on the Ingredients tab</li>
<li>Pairs well with: <a href="/products/deyga-light-moisturising-face-cream-30g">Deyga Light Moisturising Face Cream</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/face-serum-guide">vitamin C, hyaluronic acid and how to layer serums</a>.</p>""",
"vilvah-am-brightening-kit": """<p>The Vilvah AM Brightening Kit is a two-step morning routine: Milk Drops Serum followed by Skin Finish Sunscreen SPF 50 PA+++.</p>
<h3>What's in the kit</h3><ul>
<li>Milk Drops Serum: a light water-based serum with aloe vera juice, betaine, glycerin, hyaluronic acid, alpha arbutin and rice milk extract; no added fragrance listed</li>
<li>Skin Finish Sunscreen SPF 50 PA+++: a daily sunscreen with UV filters including titanium dioxide, plus niacinamide, sodium hyaluronate, panthenol and ceramides</li></ul>
<h3>How to use</h3><ul>
<li>After cleansing, pat two or three drops of serum onto the face.</li>
<li>Once it has absorbed, apply the sunscreen generously as the last step of your morning routine.</li>
<li>Reapply the sunscreen through the day, especially after sweating or towel-drying.</li>
<li>Patch test before first use.</li></ul>
<h3>Good to know</h3><ul>
<li>Two products: serum and SPF 50 sunscreen</li>
<li>Official UK partner of Vilvah, shipped from the UK</li>
<li>Full ingredient list on the Ingredients tab</li>
<li>The sunscreen is also sold on its own: <a href="/products/vilvah-skin-finish-sunscreen-spf-50-pa">Vilvah Skin Finish Sunscreen SPF 50 PA+++</a></li></ul>
<p>More in our guide: <a href="/blogs/journal/vilvah-milk-drops-serum">Vilvah Milk Drops serum explained</a>.</p>""",
}

SW_A = {
"deyga-tea-tree-facial-toner-100ml": ["A 100ml face toner of distilled water, tea tree and mulethi (liquorice root), used after cleansing.",
    "Tea tree: a herbal leaf with a fresh scent. Mulethi: liquorice root. The full ingredient list is printed on the pack.",
    "After cleansing, mist or sweep over the face with a cotton pad, then apply serum and moisturiser. Patch test before first use.",
    "It is a light, watery toner. Tea tree does not suit everyone, so patch test before first use, especially on sensitive skin."],
"deyga-vitamin-c-daily-glow-combo": ["Vitamin C Foaming Face Wash and 10% Vitamin C Face Serum, both with ascorbyl glucoside and citrus extracts.",
    "Ascorbyl glucoside: a stable form of vitamin C. Both products contain added fragrance; the serum also contains menthol. The full ingredient list is printed on the pack.",
    "Cleanse with the face wash, then apply a few drops of serum, followed by moisturiser and sunscreen in the day. Patch test before first use.",
    "If your skin is sensitive, patch test before first use; both products contain fragrance."],
"vilvah-am-brightening-kit": ["Milk Drops Serum and Skin Finish Sunscreen SPF 50 PA+++, a two-step morning routine.",
    "Milk Drops: aloe, hyaluronic acid, alpha arbutin and rice milk extract. Skin Finish: SPF 50 UV filters with niacinamide and ceramides. The full ingredient list is printed on the pack.",
    "Pat on the serum after cleansing, then apply the sunscreen as the last step and reapply through the day. Patch test 24 hours before first use.",
    "If your skin is sensitive, patch test 24 hours before first use."],
}
PDP = {
"deyga-tea-tree-facial-toner-100ml": ("A 100ml toner of distilled water, tea tree and mulethi, for after cleansing.",
    ["Tea tree", "Three ingredients", "Toner"],
    ["After cleansing, mist or sweep over the face, then follow with serum and moisturiser."]),
"deyga-vitamin-c-daily-glow-combo": ("Vitamin C face wash and 10% vitamin C serum, both with ascorbyl glucoside.",
    ["Vitamin C", "Face wash + serum", "Contains fragrance"],
    ["Cleanse, apply a few drops of serum, then moisturiser and sunscreen by day."]),
"vilvah-am-brightening-kit": ("Milk Drops Serum plus Skin Finish Sunscreen SPF 50 PA+++ for the morning.",
    ["Serum + SPF 50", "Hyaluronic acid", "Morning routine"],
    ["Pat on the serum after cleansing, then apply the sunscreen last and reapply through the day."]),
}
SEO_D = {"vilvah-am-brightening-kit": "Vilvah AM Brightening Kit: Milk Drops Serum and Skin Finish Sunscreen SPF 50 PA+++, a two-step morning duo. Official UK partner, free delivery over £40."}

def main():
    nodes = json.load(open(sys.argv[1]))
    nodes = nodes.get("data", nodes).get("nodes", nodes) if isinstance(nodes, dict) else nodes
    out = []
    for n in nodes:
        h = n["handle"]; body = n["descriptionHtml"]
        qa = re.match(r'<p class="sw-qa">.*?</p>', body, re.S).group(0)
        sw = json.loads(n["sw"]["value"]); pdp = json.loads(n["pdp"]["value"])
        sw2 = dict(sw, a=SW_A[h]); ben, chips, how = PDP[h]; pdp2 = dict(pdp, ben=ben, chips=chips, how=how)
        seo2 = dict(n["seo"]); seo2["description"] = SEO_D.get(h, n["seo"]["description"])
        after = qa + BODY[h].replace("\n", "")
        txt = re.sub(r"<[^>]+>", " ", BODY[h]) + " " + " ".join(SW_A[h]) + " " + ben + " " + " ".join(chips + how) + " " + seo2["description"]
        hits = [m for m in BAN.findall(re.sub(r"AM Brightening Kit|Daily Glow Combo", "", txt))]
        assert not hits, (h, hits)
        assert len(seo2["description"]) <= 160, h
        print(h, len(re.sub(r"<[^>]+>", " ", after).split()), "words")
        out.append({"id": n["id"], "handle": h,
                    "before": {"body": body, "sw": sw, "pdp": pdp, "seo": n["seo"]},
                    "after": {"body": after, "sw": sw2, "pdp": pdp2, "seo": seo2}})
    json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()

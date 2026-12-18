"""Back-links wave 26 (18 Dec 2026): links to the 6 product-focused guides published 18 Dec (from the 1-18 Dec organic orders):
Natural By Woods Dusk, Amber Oud Ruby vs Gold vs Tobacco, Ferragamo Arte Orafa, Dunhill Signature Collection,
Dolce & Gabbana miniature sets, Carolina Herrera Bad Boy Le Parfum.
One sentence in each parent brand guide + brand collection custom.seo_copy, and a 'More in our guide' line at the
end of each product's description (so buyers who land on the product can reach the guide).
Also drops the 'spray or two' line in al-haramain-amber-oud-editions (longevity-hint rule).
Usage: python3 journal_backlinks_wave26.py <admin.json>  -> docs/seo/journal_backlinks_wave26_2026-12-18.json (before/after = undo)
"""
import json, sys, os
G = "/blogs/journal/"
L = {
    "dusk": f'<a href="{G}natural-by-woods-dusk-guide">Natural By Woods Dusk guide</a>',
    "amber": f'<a href="{G}al-haramain-amber-oud-ruby-vs-gold-vs-tobacco">Amber Oud Ruby vs Gold vs Tobacco guide</a>',
    "arte": f'<a href="{G}ferragamo-arte-orafa-guide">Arte Orafa guide</a>',
    "dunhill": f'<a href="{G}dunhill-signature-collection-guide">Dunhill Signature Collection guide</a>',
    "dg": f'<a href="{G}dolce-gabbana-miniature-sets-guide">Dolce &amp; Gabbana miniature sets guide</a>',
    "badboy": f'<a href="{G}carolina-herrera-bad-boy-le-parfum-guide">Bad Boy Le Parfum guide</a>',
}
ART = {
    "natural-by-woods-perfume-guide": [("but it is not so heavy that it cannot be worn by day.</li>",
        f"but it is not so heavy that it cannot be worn by day. Our {L['dusk']} has more on it.</li>")],
    "al-haramain-amber-oud-editions": [
        ("<strong>You want something warm for winter:</strong> Tobacco Edition or Ruby Edition.</li>",
         f"<strong>You want something warm for winter:</strong> Tobacco Edition or Ruby Edition. Our {L['amber']} compares those two with Gold side by side.</li>"),
        ("so start with a spray or two on the neck and wrists rather than a cloud.",
         "so start light on the neck and wrists rather than a cloud.")],
    "ferragamo-tuscan-creations-guide": [("<strong>Oud:</strong> Orto delle Spezie, or Arte Orafa for a fruitier take.</li>",
        f"<strong>Oud:</strong> Orto delle Spezie, or Arte Orafa for a fruitier take; our {L['arte']} looks at it in detail.</li>")],
    "dunhill-perfume-guide": [("so the name is the best guide to their character.</p>",
        f"so the name is the best guide to their character. Our {L['dunhill']} groups them by mood and helps you choose more than one.</p>")],
    "dolce-gabbana-perfume-guide": [("which are also the easiest way to try the range:</p>",
        f"which are also the easiest way to try the range (our {L['dg']} lists every mini with its notes):</p>")],
    "carolina-herrera-perfume-guide": [("then turns smoky as the pepper and leather come through.</p>",
        f"then turns smoky as the pepper and leather come through. Our {L['badboy']} compares the sizes and Bad Boy Extreme.</p>")],
}
COLL = {
    "natural-by-woods": f" Our {L['dusk']} looks at Dusk in detail.",
    "al-haramain": f" Our {L['amber']} compares three of them side by side.",
    "salvatore-ferragamo": f" Our {L['arte']} looks at one of them in detail.",
    "dunhill": f" Our {L['dunhill']} compares the Signature scents and how to choose more than one.",
    "dolce-gabbana": f" Our {L['dg']} lists what is in the men's and women's sets.",
    "carolina-herrera": f" Our {L['badboy']} compares the 150ml, the 10ml and Bad Boy Extreme.",
}
def plink(k): return f"<p>More in our guide: {L[k]}.</p>"
PROD = {
    "natural-by-woods-dusk-eau-de-parfum-with-travel-atomiser-100ml-5ml": "dusk",
    "al-haramain-amber-oud-ruby-edition-eau-de-parfum-luxury-unisex-amber-floral-fragrance": "amber",
    "al-haramain-amber-oud-gold-edition-eau-de-parfum-luxury-unisex-fruity-amber-fragrance": "amber",
    "al-haramain-amber-oud-tobacco-edition-eau-de-parfum-60ml-luxury-unisex-spicy-tobacco-fragrance": "amber",
    "salvatore-ferragamo-tuscan-creations-arte-orafa-eau-de-parfum-100ml": "arte",
    "dolce-gabbana-women-s-miniature-fragrance-set-devotion-q-blue-jasmine-the-one-light-blue": "dg",
    "dolce-gabbana-men-s-miniature-fragrance-set-devotion-k-edt-k-edp-the-one-light-blue-pour-homme": "dg",
    "carolina-herrera-bad-boy-le-parfum-eau-de-parfum-150ml-men-s-woody-aromatic-fragrance": "badboy",
    "carolina-herrera-bad-boy-le-parfum-eau-de-parfum-10ml-men-s-woody-aromatic-fragrance": "badboy",
    "carolina-herrera-bad-boy-extreme-eau-de-parfum-men-s-warm-spicy-amber-fragrance": "badboy",
}
d = json.load(open(sys.argv[1]))["data"]
out = {"articles": [], "collections": [], "products": []}
for a in d["articles"]["nodes"]:
    new = a["body"]
    for anc, rep in ART[a["handle"]]:
        assert new.count(anc) == 1, (a["handle"], anc); new = new.replace(anc, rep)
    out["articles"].append({"id": a["id"], "handle": a["handle"], "before": a["body"], "after": new})
for c in d["collections"]["nodes"]:
    v = c["seo_copy"]["value"]; i = v.find("</p>")
    out["collections"].append({"id": c["id"], "handle": c["handle"], "before": v, "after": v[:i] + COLL[c["handle"]] + v[i:]})
for p in d["products"]["nodes"]:
    h = p["handle"]
    k = PROD.get(h) or ("dunhill" if h.startswith("dunhill-signature") and "egyptian-smoke" not in h else None)
    if not k: continue
    assert "/blogs/journal/" not in p["descriptionHtml"], h
    out["products"].append({"id": p["id"], "handle": h, "before": p["descriptionHtml"], "after": p["descriptionHtml"] + plink(k)})
assert len(out["articles"]) == 6 and len(out["collections"]) == 6, (len(out["articles"]), len(out["collections"]))
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../docs/seo/journal_backlinks_wave26_2026-12-18.json")
json.dump(out, open(p, "w"), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in out.items()})

"""Back-links to the 5 guides published 10 Dec 2026 (user, 10 Dec 2026: 'Add the back-links').
One sentence each, nothing else changed. Azzaro has no seo_copy, so no collection link there.

Usage: python3 tools/shopify/journal_backlinks_wave22.py <admin.json>
  admin.json = {"data":{"articles":{"nodes":[{id,handle,body}]},"collections":{"nodes":[{id,handle,copy:{value}}]}}}
Output: docs/seo/journal_backlinks_wave22_2026-12-10.json (before/after = undo)
"""
import json, sys, pathlib
RC = '<a href="/blogs/journal/roberto-cavalli-moschino-perfume-guide">Roberto Cavalli and Moschino guide</a>'
MC = '<a href="/blogs/journal/classic-mens-aftershave-guide">classic men’s aftershave guide</a>'
WC = '<a href="/blogs/journal/classic-womens-perfume-guide">classic women’s perfume guide</a>'
TK = '<a href="/blogs/journal/thomas-kosmala-perfume-guide">Thomas Kosmala guide</a>'
LM = '<a href="/blogs/journal/last-minute-christmas-gifts">last-minute Christmas gifts guide</a>'
ART = {
    "aftershave-under-50": [
        ('then clary sage and galbanum, over cedarwood and oakmoss.</li>',
         f'then clary sage and galbanum, over cedarwood and oakmoss. Our {MC} compares Davidoff, Azzaro, Antonio Banderas and Ralph Lauren Polo.</li>'),
        ('then black pepper, saffron and violet, over ambroxan, musk and woods.</li>',
         f'then black pepper, saffron and violet, over ambroxan, musk and woods. Our {RC} covers the rest of the range.</li>')],
    "womens-perfume-under-50": [
        ('then jasmine, over cypress, pine and laurel.</li>',
         f'then jasmine, over cypress, pine and laurel. Our {RC} compares it with Paradiso Assoluto and Florence.</li>'),
        ('then jasmine, ylang-ylang, violet and iris, over sandalwood, musk, cedarwood and amber.</li>',
         f'then jasmine, ylang-ylang, violet and iris, over sandalwood, musk, cedarwood and amber. Our {WC} covers Nina Ricci, Trussardi, Korloff, Chopard and Hermès.</li>')],
    "unisex-perfume-under-50": [
        ('<a href="/blogs/journal/anatome-guide">anatomē guide</a>.</p>',
         f'<a href="/blogs/journal/anatome-guide">anatomē guide</a>. Every Thomas Kosmala scent is made to share: see our {TK}.</p>')],
    "oud-perfume-guide": [
        ('Tiziana Terenzi perfume guide</a>.</li>\n</ul>',
         f'Tiziana Terenzi perfume guide</a>.</li>\n<li>Thomas Kosmala No. 12 Oud Douze and No. 9 Bukhoor both list oud in their base: see our {TK}.</li>\n</ul>')],
    "best-perfume-gift-sets-uk-2026": [
        ('stocking fillers for her under £25</a>.</p>',
         f'stocking fillers for her under £25</a>. Short on time? Our {LM} explains how dispatch and next-day delivery work.</p>'),
        ('three women’s scents, from fresh and fruity to soft and warm.</li>',
         f'three women’s scents, from fresh and fruity to soft and warm. Our {WC} describes each Korloff scent.</li>')],
    "christmas-gift-guide": [
        ('<a href="/collections/christmas-gifts">Christmas gifts</a> collection.</p>',
         f'<a href="/collections/christmas-gifts">Christmas gifts</a> collection. Short on time? See our {LM}.</p>')],
    "stocking-fillers-for-her-under-25": [
        ('or the <a href="/blogs/journal/christmas-gift-guide">Christmas gift guide</a>.</p>',
         f'or the <a href="/blogs/journal/christmas-gift-guide">Christmas gift guide</a>. Ordering late? Our {LM} explains dispatch and delivery times.</p>')],
}
COL = {
    "roberto-cavalli": f" For every Cavalli scent with its notes, read our {RC}.",
    "moschino": f" For Toy Boy and I Love Love with their notes, read our {RC}.",
    "davidoff": f" To compare Davidoff with Azzaro, Antonio Banderas and Ralph Lauren Polo, read our {MC}.",
    "antonio-banderas": f" To compare the men’s scents with Davidoff, Azzaro and Polo, read our {MC}.",
    "ralph-lauren": f" To compare Polo with Davidoff, Azzaro and Antonio Banderas, read our {MC}.",
    "nina-ricci": f" To compare Nina Ricci with Trussardi, Korloff, Chopard and Hermès, read our {WC}.",
    "trussardi": f" To compare Trussardi with Nina Ricci, Korloff, Chopard and Hermès, read our {WC}.",
    "korloff": f" For each Korloff scent with its notes, read our {WC}.",
    "chopard": f" For Iris Malika and the Gardens of Paradise set, read our {WC}.",
    "hermes": f" For the notes of each Jardins miniature, read our {WC}.",
    "thomas-kosmala": f" For every scent grouped by style, read our {TK}.",
    "christmas-gifts": f" Short on time? Read our {LM}.",
}
NEW = ["roberto-cavalli-moschino-perfume-guide", "classic-mens-aftershave-guide", "classic-womens-perfume-guide", "thomas-kosmala-perfume-guide", "last-minute-christmas-gifts"]
def addfirst(copy, s):
    i = copy.find("</p>"); assert i > 0
    return copy[:i] + s + copy[i:]
d = json.load(open(sys.argv[1]))["data"]
arts = {n["handle"]: n for n in d["articles"]["nodes"]}
cols = {n["handle"]: n for n in d["collections"]["nodes"]}
out = {"articles": [], "collections": []}
for h, reps in ART.items():
    b = arts[h]["body"]; a = b
    assert not any(x in b for x in NEW), h
    for old, new in reps:
        assert a.count(old) == 1, (h, old); a = a.replace(old, new)
    out["articles"].append({"id": arts[h]["id"], "handle": h, "before": b, "after": a})
for h, s in COL.items():
    c = cols[h]["copy"]["value"]
    assert not any(x in c for x in NEW), h
    out["collections"].append({"id": cols[h]["id"], "handle": h, "before": c, "after": addfirst(c, s)})
p = pathlib.Path(__file__).resolve().parents[2] / "docs/seo/journal_backlinks_wave22_2026-12-10.json"
json.dump(out, open(p, "w"), ensure_ascii=False, indent=1)
print("articles", len(out["articles"]), "collections", len(out["collections"]))

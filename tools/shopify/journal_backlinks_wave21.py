"""Back-links to the 5 guides published 5 Dec 2026 (user, 5 Dec 2026: 'Add the back-links').
One sentence each, nothing else changed.

Usage: python3 tools/shopify/journal_backlinks_wave21.py <admin.json>
  admin.json = {"data":{"articles":{"nodes":[{id,handle,body}]},"collections":{"nodes":[{id,handle,copy:{value}}]}}}
Output: docs/seo/journal_backlinks_wave21_2026-12-05.json (before/after = undo)
"""
import json, sys, pathlib
DU = '<a href="/blogs/journal/dunhill-perfume-guide">Dunhill perfume guide</a>'
TT = '<a href="/blogs/journal/tiziana-terenzi-perfume-guide">Tiziana Terenzi perfume guide</a>'
HB = '<a href="/blogs/journal/highborn-london-skincare-guide">Highborn London skincare guide</a>'
AN = '<a href="/blogs/journal/anatome-guide">anatomē guide</a>'
FS = '<a href="/blogs/journal/fumeri-signature-dorient-guide">Fumeri and Signature D’orient guide</a>'
ART = {
    "aftershave-under-50": [
        ('then lotus and marine notes, over amber, musk and woods.</li>',
         f'then lotus and marine notes, over amber, musk and woods. Our {DU} compares the rest of the Desire and Signature range.</li>')],
    "oud-perfume-guide": [
        ('Ferragamo Tuscan Creations guide</a>.</li>\n</ul>',
         f'Ferragamo Tuscan Creations guide</a>.</li>\n<li>Tiziana Terenzi Gold Rose Oudh, Caput Mundi and Chimaera Anniversary are extraits with oud in their notes: see our {TT}.</li>\n</ul>')],
    "extrait-vs-eau-de-parfum": [
        ('brings rose and oud together.</p>',
         f'brings rose and oud together. Our {TT} compares every one we stock.</p>')],
    "peptide-bakuchiol-serum-guide": [
        ('for mature and sensitive skin, for morning or evening use.</li>',
         f'for mature and sensitive skin, for morning or evening use. The rest of the range is in our {HB}.</li>')],
    "unisex-perfume-under-50": [
        ('then leather, cedarwood and amber, over musk, dark woods and sandalwood.</li>',
         f'then leather, cedarwood and amber, over musk, dark woods and sandalwood. Every Fumeri scent is in our {FS}.</li>'),
        ('Prefer oud? See our <a href="/blogs/journal/oud-perfume-under-60">oud perfume under £60 guide</a>.</p>',
         f'Prefer oud? See our <a href="/blogs/journal/oud-perfume-under-60">oud perfume under £60 guide</a>. For botanical unisex scents built on herbs, woods and sea salt, see our {AN}.</p>')],
    "oud-perfume-under-60": [
        ('Fumeri Oud Saffron for Men</a> (100ml): saffron and spices, then oud, cedarwood and smoky woods, over amber, leather and musk.</li>',
         f'Fumeri Oud Saffron for Men</a> (100ml): saffron and spices, then oud, cedarwood and smoky woods, over amber, leather and musk. Our {FS} compares the rest of the range.</li>'),
        ('then agarwood, saffron and black iris, over tobacco and suede.</li>',
         f'then agarwood, saffron and black iris, over tobacco and suede. Our {DU} covers the whole Signature Collection.</li>')],
}
COL = {
    "dunhill": f" For every Desire and Signature Collection scent with its notes, read our {DU}.",
    "tiziana-terenzi": f" For every extrait we stock, grouped by mood, read our {TT}.",
    "highborn-london": f" For the range in routine order, read our {HB}.",
    "anatome": f" For every product by its notes and ingredients, read our {AN}.",
    "fumeri": f" For every scent compared with Signature D’orient, read our {FS}.",
    "signature-dorient": f" For every scent compared with Fumeri, read our {FS}.",
}
NEW = ["dunhill-perfume-guide", "tiziana-terenzi-perfume-guide", "highborn-london-skincare-guide", "anatome-guide", "fumeri-signature-dorient-guide"]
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
p = pathlib.Path(__file__).resolve().parents[2] / "docs/seo/journal_backlinks_wave21_2026-12-05.json"
json.dump(out, open(p, "w"), ensure_ascii=False, indent=1)
print("articles", len(out["articles"]), "collections", len(out["collections"]))

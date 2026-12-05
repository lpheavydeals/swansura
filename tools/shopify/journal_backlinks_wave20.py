"""Back-links to the 5 guides published 4 Dec 2026 (user, 5 Dec 2026: 'Add the back-links').
One sentence each, nothing else changed.

Usage: python3 tools/shopify/journal_backlinks_wave20.py <admin.json>
  admin.json = {"data":{"articles":{"nodes":[{id,handle,body}]},"collections":{"nodes":[{id,handle,copy:{value}}]}}}
Output: docs/seo/journal_backlinks_wave20_2026-12-05.json (before/after = undo)
"""
import json, sys, pathlib
FO = '<a href="/blogs/journal/franck-olivier-collection-privee-guide">Franck Olivier Collection Privée guide</a>'
GU = '<a href="/blogs/journal/guess-body-mist-guide">Guess body mist guide</a>'
AH = '<a href="/blogs/journal/maison-alhambra-inaaya-attar-collection-guide">Maison Alhambra, Inaaya and Attar Collection guide</a>'
CB = '<a href="/blogs/journal/mercedes-benz-jaguar-bentley-perfume-guide">Mercedes-Benz, Jaguar and Bentley guide</a>'
TC = '<a href="/blogs/journal/ferragamo-tuscan-creations-guide">Ferragamo Tuscan Creations guide</a>'
ART = {
    "oud-perfume-under-60": [
        ('A floral rose with oud in the base.</li>',
         f'A floral rose with oud in the base. The rest of the range is in our {FO}.</li>')],
    "aftershave-under-50": [
        ('Smoky-sweet.</li>',
         f'Smoky-sweet. Our {CB} compares it with the other car-brand scents.</li>')],
    "stocking-fillers-for-her-under-25": [
        ('Our <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a> lists what is inside each set.</p>',
         f'Our <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a> lists what is inside each set. For a lighter all-over spray, see our {GU}.</p>')],
    "lattafa-khamrah-qahwa-arabian-perfume": [
        ('adds a wide range of floral, fruity and woody eau de parfums at friendly prices.</p>',
         f'adds a wide range of floral, fruity and woody eau de parfums at friendly prices. Our {AH} compares its best-known scents.</p>')],
    "oud-perfume-guide": [
        ('and this one is made for women.</li>\n</ul>',
         f'and this one is made for women.</li>\n<li>Ferragamo Tuscan Creations Orto delle Spezie and Arte Orafa also carry oud: see our {TC}.</li>\n</ul>')],
}
COL = {
    "franck-olivier": f" For every Collection Privée scent with its notes, read our {FO}.",
    "guess": f" For the body mists by family, read our {GU}.",
    "maison-alhambra": f" To compare it with Inaaya and Attar Collection, read our {AH}.",
    "inaaya": f" To compare it with Maison Alhambra and Attar Collection, read our {AH}.",
    "attar-collection": f" To compare it with Maison Alhambra and Inaaya, read our {AH}.",
    "mercedes-benz": f" For Club Black and the other scents compared, read our {CB}.",
    "jaguar": f" To compare them with Mercedes-Benz and Bentley, read our {CB}.",
    "bentley": f" To compare them with Mercedes-Benz and Jaguar, read our {CB}.",
    "salvatore-ferragamo": f" For all twelve Tuscan Creations by mood, read our {TC}.",
}
NEW = ["franck-olivier-collection-privee-guide", "guess-body-mist-guide", "maison-alhambra-inaaya-attar-collection-guide",
       "mercedes-benz-jaguar-bentley-perfume-guide", "ferragamo-tuscan-creations-guide"]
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
p = pathlib.Path(__file__).resolve().parents[2] / "docs/seo/journal_backlinks_wave20_2026-12-05.json"
json.dump(out, open(p, "w"), ensure_ascii=False, indent=1)
print("articles", len(out["articles"]), "collections", len(out["collections"]))

"""Back-links to the 6 guides published 13 Dec 2026 (user, 13 Dec 2026: 'Write all the 6 and publish on your own.
Then add the back-links'). One sentence each, nothing else changed.

Usage: python3 tools/shopify/journal_backlinks_wave23.py <admin.json>
  admin.json = {"data":{"articles":{"nodes":[{id,handle,body}]},"collections":{"nodes":[{id,handle,copy:{value}}]}}}
Output: docs/seo/journal_backlinks_wave23_2026-12-13.json (before/after = undo)
"""
import json, sys, pathlib
PH = '<a href="/blogs/journal/paco-rabanne-gift-sets-for-him">Paco Rabanne for him guide</a>'
PF = '<a href="/blogs/journal/paco-rabanne-perfume-for-her">Paco Rabanne perfume for her guide</a>'
VE = '<a href="/blogs/journal/vilvah-under-eye-cream-night-cream">Vilvah Under Eye Cream and night cream guide</a>'
MM = '<a href="/blogs/journal/how-to-use-vilvah-milk-mud-mask">guide to the Milk Mud Mask and Milk Powder Face Wash</a>'
DH = '<a href="/blogs/journal/deyga-hair-care-guide">Deyga hair care guide</a>'
MUM = '<a href="/blogs/journal/christmas-gifts-for-mum">Christmas gifts for mum</a>'
ART = {
    "paco-rabanne-perfume-guide": [
        ('aftershave gift sets for him</a>.</p>',
         f'aftershave gift sets for him</a>. Buying a gift? Our {PH} and {PF} pick by style and show what is in stock now.</p>')],
    "mini-perfume-sets-guide": [
        ('aftershave miniatures guide</a>.</p>',
         f'aftershave miniatures guide</a>. Our {PH} and {PF} compare the Paco Rabanne minis with the full bottles.</p>')],
    "aftershave-miniatures-mini-sets-guide": [
        ('A good stocking filler.</li>',
         f'A good stocking filler. Our {PH} compares 1 Million, Invictus and Phantom.</li>')],
    "best-perfume-gift-sets-uk-2026": [
        ('A creamy white floral of jasmine and tuberose.</li>',
         f'A creamy white floral of jasmine and tuberose. For more sets grouped by the scent she likes, see {MUM}.</li>')],
    "last-minute-christmas-gifts": [
        ('our <a href="/blogs/journal/christmas-gift-guide">Christmas gift guide</a>.</p>',
         f'our <a href="/blogs/journal/christmas-gift-guide">Christmas gift guide</a>. Buying for your mum? Read {MUM}.</p>')],
    "under-eye-cream-guide": [
        ('At night you can use a richer cream or balm.',
         f'At night you can use a richer cream or balm. Our {VE} sets out a simple Vilvah evening routine.')],
    "vilvah-uk": [
        ('Milk Body Lotion</a>.</li>',
         f'Milk Body Lotion</a>. Our {MM} explains how to use the mask.</li>')],
    "face-mask-guide": [
        ('Vilvah suggests using it two or three times a week.</p>',
         f'Vilvah suggests using it two or three times a week. For a step-by-step on the Milk Mud Mask, read our {MM}.</p>')],
    "vilvah-milk-drops-serum": [
        ('oat milk and saffron extracts.</li>',
         f'oat milk and saffron extracts. Our {MM} explains how to use it.</li>')],
    "deyga-organics-uk": [
        ('natural shampoo guide</a> explain how to use them.</p>',
         f'natural shampoo guide</a> explain how to use them, and our {DH} compares the three Deyga hair kits.</p>')],
    "natural-shampoo-guide": [
        ('A light, everyday shampoo for all hair types.</li>',
         f'A light, everyday shampoo for all hair types. Our {DH} explains the Deyga wash-day routine and kits.</li>')],
}
COL = {
    "paco-rabanne": f" Buying a gift? Read our {PH} and {PF}.",
    "vilvah": f" For an evening routine read our {VE}, and for the clay mask our {MM}.",
    "deyga": f" For the shampoo, conditioner and hair oil kits, read our {DH}.",
    "perfume-gift-sets-for-her": f" Buying for your mum? Read {MUM}.",
}
NEW = ["paco-rabanne-gift-sets-for-him", "paco-rabanne-perfume-for-her", "vilvah-under-eye-cream-night-cream",
       "how-to-use-vilvah-milk-mud-mask", "deyga-hair-care-guide", "christmas-gifts-for-mum"]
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
p = pathlib.Path(__file__).resolve().parents[2] / "docs/seo/journal_backlinks_wave23_2026-12-13.json"
json.dump(out, open(p, "w"), ensure_ascii=False, indent=1)
print("articles", len(out["articles"]), "collections", len(out["collections"]))

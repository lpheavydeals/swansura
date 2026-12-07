"""Back-links to the new aftershave miniatures guide + aftershave-gift-sets-for-him copy fix (user, 8 Dec 2026:
GSC report, 'make changes'). The collection copy led with 2 sold-out sets (Dior Sauvage, Bvlgari Wood Essence) and
said the D&G men's set has four scents (it has five). Usage: python3 <this> <admin.json> ->
docs/seo/aftershave_minis_backlinks_2026-12-08.json (before/after = undo)."""
import json, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = '<a href="/blogs/journal/aftershave-miniatures-mini-sets-guide">'
REP = {
    "gid://shopify/Collection/714711794051": [
        ('<p><a href="/products/dior-sauvage-eau-de-parfum-100ml-10ml-men-s-gift-set">Dior Sauvage Eau de Parfum 100ml + 10ml</a> is the classic choice. <a href="/products/bvlgari-man-wood-essence-eau-de-parfum-gift-set-100ml-15ml-soft-box-men-s-fragrance-set">Bvlgari Man Wood Essence 100ml + 15ml</a>, ',
         '<p><a href="/products/bvlgari-man-terrae-essence-eau-de-parfum-gift-set-100ml-15ml-new-pack-men-s-fragrance-set">Bvlgari Man Terrae Essence 100ml + 15ml</a>, '),
        ('brings four scents in one box, and single 10ml minis such as <a href="/products/calvin-klein-defy-parfum-10ml-miniature-men-s-warm-woody-fragrance">CK Defy Parfum</a> suit a stocking.</p>',
         'brings five scents in one box, and single 10ml minis such as <a href="/products/calvin-klein-defy-parfum-10ml-miniature-men-s-warm-woody-fragrance">CK Defy Parfum</a> suit a stocking. Our ' + G + 'aftershave miniatures guide</a> compares every men’s mini set and travel spray we stock.</p>'),
    ],
    "gid://shopify/Article/1005662372227": [
        ('see our <a href="/blogs/journal/paco-rabanne-perfume-guide">Paco Rabanne perfume guide</a>.</p>',
         'see our <a href="/blogs/journal/paco-rabanne-perfume-guide">Paco Rabanne perfume guide</a>. Every men’s mini set and 10ml spray we stock is in our ' + G + 'aftershave miniatures guide</a>.</p>'),
    ],
    "gid://shopify/Article/1005932216707": [
        ('<a href="/blogs/journal/unisex-perfume-under-50">unisex perfume under £50 guide</a>. ',
         '<a href="/blogs/journal/unisex-perfume-under-50">unisex perfume under £50 guide</a>; to let him try several first, see our ' + G + 'aftershave miniatures guide</a>. '),
    ],
}
d = json.load(open(sys.argv[1]))["data"]
cur = {"gid://shopify/Collection/714711794051": d["c"]["sc"]["value"]}
cur.update({n["id"]: n["body"] for n in d["nodes"]})
out = []
for gid, reps in REP.items():
    b = a = cur[gid]
    for old, new in reps:
        assert a.count(old) == 1, (gid, old[:60]); a = a.replace(old, new)
    out.append({"id": gid, "before": b, "after": a})
(ROOT / "docs/seo/aftershave_minis_backlinks_2026-12-08.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(json.dumps({o["id"].split("/")[-1]: o["after"] for o in out}, ensure_ascii=False))

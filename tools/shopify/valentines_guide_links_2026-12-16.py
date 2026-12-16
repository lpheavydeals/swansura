"""Add one link to /collections/valentines-day-gifts in both Valentine guides.
Usage: python3 tools/shopify/valentines_guide_links_2026-12-16.py <admin.json>
admin.json = {"a":{"body":..},"b":{"body":..}} read from Admin (a = for her, b = for him).
Writes docs/seo/valentines_guide_links_2026-12-16.json (before/after = undo)."""
import json, sys
d = json.load(open(sys.argv[1]))
L = ' All our picks for her and him are on one page: <a href="/collections/valentines-day-gifts">Valentine\'s Day gifts</a>.'
SPEC = {
 "gid://shopify/Article/1006475051395": (d["a"]["body"], 'Valentine\'s Day aftershave for him</a> guide.'),
 "gid://shopify/Article/1006475084163": (d["b"]["body"], 'Valentine\'s Day perfume for her</a> guide.'),
}
out = []
for aid, (body, anchor) in SPEC.items():
    assert body.count(anchor) == 1, aid
    after = body.replace(anchor, anchor + L)
    out.append({"id": aid, "before": body, "after": after})
json.dump(out, open("docs/seo/valentines_guide_links_2026-12-16.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(out))

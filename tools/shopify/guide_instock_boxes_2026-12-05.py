"""'In stock now' box under the intro of the top Journal guides (user, 3 Dec 2026:
'Add in-stock boxes to the other top guides too'; 5 Dec 2026: 'Add in-stock boxes to the next
top guides', 8 more guides). Same box as the Sauvage guide.

Usage: python3 tools/shopify/guide_instock_boxes_2026-12-05.py <admin_articles.json> <availability.json>
  admin_articles.json = Admin articles query {data:{articles:{nodes:[{id,handle,body}]}}}
  availability.json   = {handle: [available, title]} from /products/<h>.js (storefront, 3 Dec 2026)
Writes docs/seo/guide_instock_boxes_2026-12-05.json (id, handle, before, after = undo).
Box: up to 6 in-stock products linked in the guide, in order of appearance; sold-out ones
named with 'Notify me when back'. No prices. Claim-named products (hair growth / greying /
dandruff / acne) are left out of the box (named once rule).
More than 4 sold-out products: the first 3 are named and the rest counted.
"""
import json, re, sys, html

SKIP = {"deygas-hair-growth-oil-100-ml-natural-blend-of-coconut-oil-castor-oil-bhringraj-for-stronger-thicker-hair",
        }
SKIP_WORDS = ("hair-growth", "greying", "dandruff")
SKIP_TITLE = ("acne",)  # claim-named titles (handles of other products can carry the word)
NAME = {  # short names where the store title needs it
    "calvin-klein-eternity-aromatic-essence-parfum-intense-10ml-miniature-men-s-aromatic-woody-fragrance":
        "Calvin Klein Eternity Aromatic Essence Parfum Intense 10ml (men's)",
    "calvin-klein-eternity-aromatic-essence-parfum-intense-10ml-miniature-women-s-aromatic-floral-fragrance":
        "Calvin Klein Eternity Aromatic Essence Parfum Intense 10ml (women's)",
}
FIX = {}
BOX_STYLE = ("border:1px solid #E3DACD;border-left:4px solid #1B4D3E;border-radius:12px;"
             "background:#F4F8F6;padding:16px 20px;margin:20px 0")


def name(h, title):
    if h in NAME:
        return NAME[h]
    t = title.split(" – ")[0]
    return re.sub(r"\s+", " ", t).strip()


def skip(h, av):
    return any(w in h for w in SKIP_WORDS) or any(w in av[h][1].lower() for w in SKIP_TITLE)


def box(handles, av):
    ins = [h for h in handles if av[h][0] and not skip(h, av)][:6]
    out = [h for h in handles if av[h][0] is False and not skip(h, av)]
    parts = [f'<div style="{BOX_STYLE}">', "<p><strong>In stock at Swansura now (December 2026)</strong></p>"]
    lead = "Quick links to the ones in this guide you can order today:"
    if out:
        names = [f'<a href="/products/{h}">{html.escape(name(h, av[h][1]), quote=False)}</a>' for h in out]
        if len(names) > 4:  # long lists: name 3, count the rest
            names = names[:3] + [f"{len(names) - 3} more products in this guide"]
        sold = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
        verb = "is" if len(names) == 1 else "are"
        parts.append(f"<p>{sold} {verb} sold out at the moment: tap <em>Notify me when back</em> on "
                     f"{'its page' if len(names) == 1 else 'their pages'} and we will email you. {lead}</p>")
    else:
        parts.append(f"<p>{lead}</p>")
    parts.append("<ul>")
    parts += [f'<li><a href="/products/{h}">{html.escape(name(h, av[h][1]), quote=False)}</a></li>' for h in ins]
    parts += ["</ul>", "</div>"]
    return "\n".join(parts) + "\n", ins, out


arts = json.load(open(sys.argv[1], encoding="utf-8"))["data"]["articles"]["nodes"]
av = json.load(open(sys.argv[2], encoding="utf-8"))
res = []
for a in arts:
    b = a["body"]
    hs = []
    for h in re.findall(r'href="/products/([^"#?]+)"', b):
        if h not in hs:
            hs.append(h)
    bx, ins, out = box(hs, av)
    i = b.index("</p>") + len("</p>")
    after = b[:i] + "\n" + bx + b[i:].lstrip("\n")
    for old, new in FIX.get(a["handle"], []):
        assert after.count(old) == 1, (a["handle"], old)
        after = after.replace(old, new)
    res.append({"id": a["id"], "handle": a["handle"], "in_stock": ins, "sold_out": out,
                "before": b, "after": after})
    print(a["handle"], len(ins), "in stock,", len(out), "sold out")
json.dump(res, open("docs/seo/guide_instock_boxes_2026-12-05.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

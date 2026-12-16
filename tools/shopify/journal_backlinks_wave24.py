"""Back-links wave 24 (user, 16 Dec 2026: 'Write and publish all 6, then add the back-links') to the 6 guides of 16 Dec:
natural-by-woods-perfume-guide, valentines-day-perfume-for-her, valentines-day-aftershave-for-him, winter-perfume-guide,
natural-deodorant-guide, chopard-malaki-guide. One sentence each, nothing else changed. Every anchor must occur once.
Usage: python3 tools/shopify/journal_backlinks_wave24.py <admin.json>
admin.json = {"data":{"articles":{"nodes":[{id,handle,body}]},"collections":{"nodes":[{id,handle,copy:{value}}]}}}
Output docs/seo/journal_backlinks_wave24_2026-12-16.json (before/after = undo).
"""
import json, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
J = "/blogs/journal/"
NBW, VH, VM, WP, ND, CM = (J + h for h in ["natural-by-woods-perfume-guide", "valentines-day-perfume-for-her",
                                          "valentines-day-aftershave-for-him", "winter-perfume-guide",
                                          "natural-deodorant-guide", "chopard-malaki-guide"])
A = lambda u, t: f'<a href="{u}">{t}</a>'

ART = [
    ("unisex-perfume-under-50", "over amber, woods and resins.</li>",
     f"over amber, woods and resins. Our {A(CM, 'Chopard Malaki guide')} compares it with Amber and Oud Malaki.</li>"),
    ("unisex-perfume-under-50", "Resins, smoke and woods. For evenings, winter and special occasions.</p>",
     f"Resins, smoke and woods. For evenings, winter and special occasions. Our {A(WP, 'winter perfume guide')} has more warm scents.</p>"),
    ("oud-perfume-under-60", "The most polished of the darker ones here.</li>",
     f"The most polished of the darker ones here. Our {A(CM, 'Chopard Malaki guide')} compares the range.</li>"),
    ("oud-perfume-guide", "Warm and spicy:</strong> Chopard Oud Malaki.</li>",
     f"Warm and spicy:</strong> Chopard Oud Malaki; our {A(CM, 'Chopard Malaki guide')} compares it with Amber and Black Incense Malaki.</li>"),
    ("guerlain-perfume-guide", "It is a different perfume, not a copy.</p>",
     f"It is a different perfume, not a copy. Our {A(CM, 'Chopard Malaki guide')} has more.</p>"),
    ("womens-perfume-under-50", "For a scent you can share",
     f"Shopping for 14 February? Our {A(VH, 'Valentine’s Day perfume for her')} guide groups ideas by mood. For a scent you can share"),
    ("womens-perfume-under-50", "Elie Saab Nuit Noor or Paco Rabanne Ultraviolet.</li>",
     f"Elie Saab Nuit Noor or Paco Rabanne Ultraviolet; see also our {A(WP, 'winter perfume guide')}.</li>"),
    ("aftershave-under-50", "For a scent he can share",
     f"Shopping for 14 February? Our {A(VM, 'Valentine’s Day aftershave for him')} guide groups ideas by mood. For a scent he can share"),
    ("best-perfume-gift-sets-uk-2026", "Christmas gifts for mum</a>.</li>",
     f"Christmas gifts for mum</a>, or for 14 February our {A(VH, 'Valentine’s Day perfume for her')} guide.</li>"),
    ("best-perfume-gift-sets-uk-2026", "groups men’s fragrances by scent type.</p>",
     f"groups men’s fragrances by scent type, and our {A(VM, 'Valentine’s Day aftershave for him')} guide has ideas for 14 February.</p>"),
    ("christmas-gifts-for-mum", "Gift sets sell out quickly in December, so check the page before you plan around one.",
     f"Gift sets sell out quickly in December, so check the page before you plan around one. Looking ahead to 14 February? See our {A(VH, 'Valentine’s Day perfume for her')} guide."),
    ("paco-rabanne-gift-sets-for-him", "Paco Rabanne perfume for her</a>.</p>",
     f"Paco Rabanne perfume for her</a>. For 14 February, see our {A(VM, 'Valentine’s Day aftershave for him')} guide.</p>"),
    ("classic-mens-aftershave-guide", "mini perfume sets guide</a>.</p>",
     f"mini perfume sets guide</a>. Buying for 14 February? See our {A(VM, 'Valentine’s Day aftershave for him')} guide.</p>"),
    ("layer-oud-with-body-butter", "oud perfume guide</a>.</p>",
     f"oud perfume guide</a>. For warm amber, vanilla and incense scents beyond oud, see our {A(WP, 'winter perfume guide')}.</p>"),
    ("vilvah-uk", "holds two solid balm deodorants made without aluminium.",
     f"holds two solid balm deodorants made without aluminium; our {A(ND, 'natural deodorant guide')} explains how to switch."),
    ("natural-body-wash-guide", "so they stay firm and last longer.</li>",
     f"so they stay firm and last longer.</li>\n<li>\n<strong>Switching to a natural deodorant?</strong> Our {A(ND, 'natural deodorant guide')} explains what aluminium-free means.</li>"),
]
COL = {
    "natural-by-woods": f" Our {A(NBW, 'Natural By Woods guide')} compares every scent by its notes.",
    "perfume-gift-sets-for-her": f" For 14 February, read our {A(VH, 'Valentine’s Day perfume for her')} guide.",
    "perfume-for-women": f" Shopping for Valentine’s Day? Read our {A(VH, 'Valentine’s Day perfume for her')} guide.",
    "aftershave-gift-sets-for-him": f" For 14 February, read our {A(VM, 'Valentine’s Day aftershave for him')} guide.",
    "perfume-for-men": f" Shopping for Valentine’s Day? Read our {A(VM, 'Valentine’s Day aftershave for him')} guide.",
    "scent-amber": f" Our {A(WP, 'winter perfume guide')} groups warm amber, vanilla, spice and incense scents by mood.",
    "deodrants": f" Our {A(ND, 'natural deodorant guide')} explains what aluminium-free means and how to switch.",
    "chopard": f" Our {A(CM, 'Chopard Malaki guide')} compares Amber, Oud and Black Incense Malaki.",
}

d = json.load(open(sys.argv[1]))["data"]
arts = {a["handle"]: a for a in d["articles"]["nodes"]}
out = {"articles": {}, "collections": {}}
for h, anc, new in ART:
    a = arts[h]
    cur = out["articles"].get(h, {"id": a["id"], "before": a["body"], "after": a["body"]})
    assert cur["after"].count(anc) == 1, (h, anc)
    cur["after"] = cur["after"].replace(anc, new)
    out["articles"][h] = cur
for c in d["collections"]["nodes"]:
    if c["handle"] not in COL:
        continue
    v = c["copy"]["value"]
    i = v.index("</p>")
    out["collections"][c["handle"]] = {"id": c["id"], "before": v, "after": v[:i] + COL[c["handle"]] + v[i:]}
assert set(out["collections"]) == set(COL), set(COL) - set(out["collections"])
p = ROOT / "docs/seo/journal_backlinks_wave24_2026-12-16.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(len(out["articles"]), "articles,", len(out["collections"]), "collections ->", p)

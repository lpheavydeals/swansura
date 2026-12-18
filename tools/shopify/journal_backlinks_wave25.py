"""Back-links wave 25 (18 Dec 2026): one sentence each to the 6 guides published 18 Dec
(DKNY/Escada/Ariana Grande, Afnan/Fomo/Unlimited, Hermès Jardins, New Year's Eve perfume,
Vilvah lip balms, skincare routine for beginners).

Usage: python3 journal_backlinks_wave25.py <admin.json>
  admin.json = Admin query result {data:{articles:{nodes:[{id,handle,body}]},
               collections:{nodes:[{id,handle,seo_copy:{id,value}}]}}}
Writes docs/seo/journal_backlinks_wave25_2026-12-18.json (before/after = undo).
Every anchor must occur exactly once.
"""
import json, sys, os

G = "/blogs/journal/"
DKNY = f'<a href="{G}dkny-escada-ariana-grande-perfume-guide">DKNY, Escada and Ariana Grande guide</a>'
AFN = f'<a href="{G}afnan-fomo-unlimited-perfume-guide">Afnan, Fomo and Unlimited guide</a>'
HER = f'<a href="{G}hermes-jardins-perfume-guide">Hermès Jardins guide</a>'
NYE = f'<a href="{G}new-years-eve-perfume">New Year’s Eve perfume guide</a>'
VLB = f'<a href="{G}vilvah-lip-balm-guide">Vilvah lip balm guide</a>'
RTN = f'<a href="{G}skincare-routine-for-beginners">skincare routine for beginners</a>'

# (anchor, replacement) per article: replacement = anchor with the sentence added
ART = {
    "womens-perfume-under-50": [(
        "over musk, cedarwood and amber.</li>",
        f"over musk, cedarwood and amber. Our {DKNY} compares more sweet, fruity scents.</li>")],
    "mini-perfume-sets-guide": [
        ("Be Extra Delicious and Be 100% Delicious.</li>",
         f"Be Extra Delicious and Be 100% Delicious. Our {DKNY} has the notes of each.</li>"),
        ("Le Jardin de Monsieur Li and Un Jardin sur la Lagune.</p>",
         f"Le Jardin de Monsieur Li and Un Jardin sur la Lagune. Our {HER} compares the 15ml Jardins miniatures.</p>")],
    "unisex-perfume-under-50": [(
        "over patchouli, ginger and sandalwood.</li>",
        f"over patchouli, ginger and sandalwood. Our {AFN} compares it with Fomo and Unlimited.</li>")],
    "winter-perfume-guide": [(
        "sets out a simple routine.</li>",
        f"sets out a simple routine.</li>\n<li>Dressing up for 31 December? Our {NYE} picks party and evening scents.</li>"),
        # also drop a spray-count line (longevity-hint rule)
        ("Warm scents are fuller than fresh ones; one or two sprays on the neck or wrists is a good start, and you can add more.",
         "Warm scents are fuller than fresh ones, so start light on the neck or wrists and build up if you want more.")],
    "carolina-herrera-perfume-guide": [(
        "it is made for parties and weekends.</p>",
        f"it is made for parties and weekends. Our {NYE} pairs it with other evening scents.</p>")],
    "lip-balm-guide": [(
        "grapefruit essential oil for a zesty scent.</li>",
        f"grapefruit essential oil for a zesty scent.</li>\n<li>Our {VLB} compares every Vilvah balm, its tint and its ingredients.</li>")],
    "vilvah-uk": [(
        'Compare them in our <a href="/blogs/journal/lip-balm-guide">lip balm guide</a>.</p>',
        f'Compare them in our <a href="/blogs/journal/lip-balm-guide">lip balm guide</a>, or see every Vilvah balm in our {VLB}.</p>')],
    "how-to-use-lip-scrub": [(
        "brings two tinted balms together.</p>",
        f"brings two tinted balms together. Our {VLB} compares them all.</p>")],
    "face-wash-for-your-skin-type": [(
        "and how to cleanse.</p>",
        f"and how to cleanse. New to skincare? Our {RTN} shows where cleansing fits.</p>")],
    "moisturiser-for-your-skin-type": [(
        "how to choose a moisturiser for your skin type.</p>",
        f"how to choose a moisturiser for your skin type. New to skincare? Our {RTN} sets out every step in order.</p>")],
    "winter-skincare-dry-skin": [(
        "with what is in each product.</p>",
        f"with what is in each product. New to skincare altogether? Start with our {RTN}.</p>")],
}

COLL_SENT = {
    "dkny": f" Our {DKNY} compares them by their notes.",
    "escada": f" Our {DKNY} compares them by their notes.",
    "ariana-grande": f" Our {DKNY} compares it with other sweet, fruity scents.",
    "afnan": f" Our {AFN} compares them by their notes.",
    "fomo": f" Our {AFN} compares them by their notes.",
    "unlimited": f" Our {AFN} compares them by their notes.",
    "hermes": f" Our {HER} compares the three miniatures and the set.",
    "lip-balm": f" Our {VLB} compares every Vilvah balm.",
}


def main():
    d = json.load(open(sys.argv[1]))["data"]
    out = {"articles": [], "collections": []}
    for a in d["articles"]["nodes"]:
        if a["handle"] not in ART:
            continue
        b = a["body"]
        new = b
        for anc, rep in ART[a["handle"]]:
            assert new.count(anc) == 1, (a["handle"], anc, new.count(anc))
            new = new.replace(anc, rep)
        out["articles"].append({"id": a["id"], "handle": a["handle"], "before": b, "after": new})
    assert len(out["articles"]) == len(ART), [a["handle"] for a in out["articles"]]
    for c in d["collections"]["nodes"]:
        if c["handle"] not in COLL_SENT:
            continue
        v = c["seo_copy"]["value"]
        i = v.find("</p>")
        assert i > 0
        new = v[:i] + COLL_SENT[c["handle"]] + v[i:]
        out["collections"].append({"id": c["id"], "handle": c["handle"], "before": v, "after": new})
    assert len(out["collections"]) == len(COLL_SENT)
    p = os.path.join(os.path.dirname(__file__), "../../docs/seo/journal_backlinks_wave25_2026-12-18.json")
    json.dump(out, open(p, "w"), ensure_ascii=False, indent=1)
    print(len(out["articles"]), "articles,", len(out["collections"]), "collections")


if __name__ == "__main__":
    main()

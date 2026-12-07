"""GSC 29 Nov–5 Dec fixes (user, 8 Dec 2026: 'Recent GSC report ... make changes, we need more purchases
organically with AI and Google'). Guides rank 5–9 but get <1% CTR; titles now use the searchers' own wording
and the two biggest comparison guides get an answer-first 'Quick answer' block (for Google snippets / AI answers).
Usage: python3 gsc_ctr_fixes_2026-12-08.py <admin_before.json>   (admin_before = {article gid: {body, mt, md}})
Writes docs/seo/gsc_ctr_fixes_2026-12-08.json (before/after = undo).
"""
import json, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
A = "gid://shopify/Article/"
SEO = {  # gid: (title <=60, description <=155)
    A+"1005468418435": ("Dior Sauvage EDT vs EDP vs Parfum: Differences Explained",
        "Sauvage EDT is the freshest, the EDP softer and warmer with vanilla, the Parfum the richest. The three compared side by side, with notes and how to choose."),
    A+"1005468483971": ("Is CK Eternity for Men or Women? Both Versions Compared",
        "Calvin Klein Eternity comes in two scents: a floral eau de parfum for women and an aromatic eau de toilette for men. Notes, differences and the minis."),
    A+"1005695500675": ("Vilvah Milk Drops: Ingredients, How to Use, 20ml vs 40ml",
        "Vilvah Milk Drops serum explained: the full ingredient list, how to use it morning and night, 20ml vs 40ml, and Milk Drops vs Better Ageing Serum."),
    A+"1005663584643": ("Al Haramain Amber Oud: Gold vs Extreme vs Ruby vs Tobacco",
        "Which Al Haramain Amber Oud is best for you? Gold, Extreme Gold, Ruby, Tobacco, Black, Bleu, Carbon and White compared by notes and size."),
    A+"1005802488195": ("Hugo Boss Perfume Notes: Bottled vs The Scent vs HUGO Man",
        "Hugo Boss perfume notes compared: BOSS Bottled Eau de Parfum, BOSS The Scent, HUGO Man and the Alive set, and which Hugo Boss scent to choose."),
    A+"1005509214595": ("Tom Ford Perfume: Black Orchid vs Noir Extreme vs Oud Wood",
        "Tom Ford perfume compared: Black Orchid, Noir Extreme, Neroli Portofino, Ébène Fumé and Oud Wood. The notes, when to wear each and which suits you."),
    A+"1005802389891": ("Marc Jacobs Daisy vs Perfect vs Honey: Notes Compared",
        "Marc Jacobs Daisy, Daisy Love, Perfect EDP and Elixir and Honey compared by notes, plus the Daisy mini set, so you can choose the right one."),
    A+"1005468254595": ("Lattafa Khamrah Qahwa Notes: What It Smells Like | Swansura",
        "Lattafa Khamrah Qahwa notes explained: coffee, cinnamon, praline and vanilla, how many sprays to use, and other Arabian perfumes to try."),
    A+"1005799080323": ("Dolce & Gabbana The One, K, Devotion & Q: Notes Compared",
        "How many Dolce & Gabbana The One versions are there? The One EDP, Intense and Gold, K, Devotion, Q and Light Blue compared by notes and size."),
    A+"1005690487171": ("Mugler Angel vs Alien: Scent Profiles Compared | Swansura",
        "Mugler Angel vs Alien compared: Angel, Angel Elixir, Angel Nova, Alien and Alien Goddess by notes, plus Les Exceptions and the Mugler minis."),
    A+"1005932216707": ("Best Aftershave Under £50 UK: Men’s Scents by Type",
        "The best men’s aftershave under £50 in the UK, grouped fresh, woody, warm and leather: Azzaro, Davidoff, Calvin Klein, Mercedes-Benz and more."),
}
QUICK = {
    A+"1005468418435": (
        "Here is what each label means, what is in the <strong>Dior Sauvage eau de parfum</strong>, and how to choose.</p>",
        """<div style="border:1px solid #E3DACD;border-radius:12px;padding:16px 20px;margin:20px 0">
<p><strong>Quick answer:</strong> the three are reworked formulas, not one scent at three strengths. The <strong>EDT</strong> is the freshest and brightest (bergamot and pepper up front), the <strong>EDP</strong> is softer and warmer, with lavender, star anise and vanilla, and the <strong>Parfum</strong> is the richest and sits closest to the skin.</p>
<ul>
<li><strong>Sauvage EDT:</strong> typically 5–15% perfume oil. Fresh and peppery. Best for daytime, work and summer.</li>
<li><strong>Sauvage EDP:</strong> typically 15–20%. Rounder and warmer with vanilla. Best for every day and evenings.</li>
<li><strong>Sauvage Parfum:</strong> typically 20–40%. The deepest and smoothest. Best for evenings and cold weather.</li>
</ul>
<p>Sauvage Elixir is a separate scent in the range, not another name for the Parfum.</p>
</div>"""),
    A+"1005468483971": (
        "Here is what is in each one, how the strengths compare, and how to choose, whether for yourself or as a gift.</p>",
        """<div style="border:1px solid #E3DACD;border-radius:12px;padding:16px 20px;margin:20px 0">
<p><strong>Quick answer: is CK Eternity for men or women?</strong> Both, but they are two different perfumes. <strong>Eternity for women</strong> is a floral eau de parfum (freesia, mandarin, lily, rose and carnation over sandalwood and musk). <strong>Eternity for men</strong> is a fresh aromatic eau de toilette (mandarin, lavender and bergamot, then sage and juniper over sandalwood and vetiver). They share mandarin, sage, sandalwood, amber and musk, and anyone can wear either one.</p>
</div>"""),
}
def main():
    before = json.load(open(sys.argv[1]))
    out = []
    for gid, b in before.items():
        a = {"mt": b["mt"], "md": b["md"], "body": b["body"]}
        if gid in SEO:
            a["mt"], a["md"] = SEO[gid]
            assert len(a["mt"]) <= 60 and len(a["md"]) <= 155, (gid, len(a["mt"]), len(a["md"]))
        if gid in QUICK:
            anchor, box = QUICK[gid]
            assert b["body"].count(anchor) == 1 and "Quick answer" not in b["body"], gid
            # anchor = end of the intro paragraph; the box goes right after it
            i = b["body"].index("</p>") + 4
            assert b["body"][:i].endswith(anchor), gid
            a["body"] = b["body"][:i] + "\n" + box + b["body"][i:]
        out.append({"id": gid, "before": b, "after": a})
    (ROOT / "docs/seo/gsc_ctr_fixes_2026-12-08.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    for o in out: print(o["id"][-13:], len(o["after"]["mt"]), len(o["after"]["md"]), o["after"]["body"] != o["before"]["body"])
main()

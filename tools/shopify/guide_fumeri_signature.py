"""Journal guide 'Fumeri and Signature D'orient: every scent compared by notes' (user, 5 Dec 2026: 'Write and Publish All').
Why: two budget Arabian-style houses, 18 Fumeri + 16 Signature in stock; Signature/Fumeri search orders + landings.
Facts = 'Fragrance notes' / 'Olfactive Notes' in each live description. Aura, Diamond set, Opal and Paradiso list
identical notes (said plainly); the Discovery Set names no scents ('ask us'). NO PRICES.
Usage: python3 tools/shopify/guide_fumeri_signature.py <allp_map.json>
"""
import json, sys
from journal_lib import build, ROOT
F = "fumeri-"
A = {
    "title": "Fumeri and Signature D’orient: every scent compared by notes",
    "handle": "fumeri-signature-dorient-guide",
    "tag": "Scent Studio",
    "summary": "Fumeri’s 18 eaux de parfum and Signature D’orient’s range, grouped by mood with the notes of each, including which Signature scents share the same note list.",
    "mt": "Fumeri & Signature D’orient Perfume Compared | Swansura",
    "md": "Fumeri Oud Saffron, Smokey Leather, Angel, Flirt and Signature Charm, Onyx, Rose, Blue and more compared by notes, grouped by mood.",
    "pick": {
        "oud": F + "oud-saffron-for-men-eau-de-parfum-100ml",
        "smokey": F + "smokey-leather-unisex-eau-de-parfum-100ml",
        "amber": F + "amber-night-unisex-eau-de-parfum-100ml",
        "elixir": F + "elixir-unisex-eau-de-parfum-100ml",
        "wild": F + "wild-unisex-eau-de-parfum-100ml",
        "gris": F + "gris-unisex-eau-de-parfum-100ml",
        "f540": F + "540-unisex-eau-de-parfum-100ml",
        "style": F + "style-33-unisex-eau-de-parfum-100ml",
        "blue": F + "blue-for-men-eau-de-parfum-100ml",
        "vict": F + "victorious-for-men-eau-de-parfum-100ml",
        "orph": F + "orpheon-unisex-eau-de-parfum-100ml",
        "angel": F + "angel-for-women-eau-de-parfum-100ml",
        "flirt": F + "flirt-eau-de-parfum-100ml",
        "peach": F + "peach-unisex-eau-de-parfum-100ml",
        "orchid": F + "orchid-noir-for-women-eau-de-parfum-100ml",
        "gab": F + "gabriella-eau-de-parfum-100ml",
        "rosev": F + "rose-vetiver-for-women-eau-de-parfum-100ml",
        "adore": F + "adore-unisex-eau-de-parfum-100ml",
        "charm": "signature-charm-edp-100ml-15ml-refillable-travel-spray",
        "onyx": "signature-onyx-eau-de-parfum-100ml-15ml-funnel-unisex",
        "sblack": "signature-black-pour-homme-100ml-edp",
        "santal": "signature-santal-eau-de-parfum-100ml-15ml-unisex",
        "sambre": "signature-ambre-eau-de-parfum-100ml-15ml-funnel-unisex",
        "sblue": "signature-blue-100ml-edp",
        "jade": "signature-jade-100ml-edp-15ml-travel-spray",
        "musk": "signature-musk-eau-de-parfum-100ml-15ml-funnel-unisex",
        "srose": "signature-rose-100ml-edp-15ml-travel-spray",
        "gold": "signature-le-femme-gold-100ml-edp-spray",
        "sapph": "signature-sapphire-eau-de-parfum-100ml-15ml-funnel-unisex",
        "aura": "signature-aura-edp-100ml-15ml-refillable-travel-spray",
        "diamond": "signature-diamond-100ml-15ml-eau-de-parfum-set",
        "opal": "signature-opal-100ml-15ml-eau-de-parfum",
        "para": "signature-paradiso-edp-100ml-15ml-refillable-travel-spray",
        "disc": "signature-discovery-set-10x10ml",
    },
    "titles": {},
    "shop": ["oud", "smokey", "angel", "flirt", "charm", "onyx", "srose", "sblue"],
    "body": """<p>Fumeri and Signature D’orient both make warm, bold eaux de parfum in the Arabian style, mostly in 100ml bottles, and most Signature bottles come with a 15ml travel size as well. Neither house is widely known in the UK, so this guide does the comparing for you: every scent we stock, grouped by mood, with the notes listed on its product page.</p>

<h2>Fumeri: warm, smoky and oud</h2>
<ul>
<li><strong>[[oud|Oud Saffron]]</strong> (for men): saffron and aromatic spices, then oud, cedarwood and smoky woods, over amber, leather and musk. See our <a href="/blogs/journal/oud-perfume-guide">oud perfume guide</a> for more on oud.</li>
<li><strong>[[smokey|Smokey Leather]]</strong>: warm spices and smoky accords, then leather, cedarwood and amber, over musk, dark woods and sandalwood.</li>
<li><strong>[[amber|Ambre Night]]</strong>: warm spices and bergamot, an amber and smoky-wood heart, then vanilla, musk and sandalwood.</li>
<li><strong>[[elixir|Elixir]]</strong>: spiced citrus, then amber and smoky woods, over vanilla, musk and sandalwood. Very close to Ambre Night on paper.</li>
<li><strong>[[wild|Wild]]</strong>: aromatic spices and bergamot, smoky woods and amber, then vanilla, musk and vetiver.</li>
<li><strong>[[gris|Gris]]</strong>: bergamot and soft spices, then amber, cedarwood and smoky woods, over musk, vetiver and sandalwood.</li>
<li><strong>[[f540|540]]</strong>: saffron and jasmine, then amberwood and ambergris, over cedarwood and fir resin.</li>
</ul>

<h2>Fumeri: fresh and aromatic</h2>
<ul>
<li><strong>[[blue|Blue]]</strong> (for men): bergamot, grapefruit and a marine accord, then lavender, ginger and spices, over amber, cedarwood and musk.</li>
<li><strong>[[vict|Victorious]]</strong> (for men): bergamot, marine accord and grapefruit, then spices, lavender and cedarwood, over amber, musk and vetiver.</li>
<li><strong>[[style|Style 33]]</strong>: bergamot and citrus with aromatic notes, then soft spices, cedarwood and amber, over musk, sandalwood and vanilla.</li>
<li><strong>[[orph|Orpheon]]</strong>: juniper berry and bergamot, then jasmine, powdery notes and cedarwood, over musk, amber and tonka.</li>
</ul>

<h2>Fumeri: sweet, fruity and floral</h2>
<ul>
<li><strong>[[angel|Angel]]</strong> (for women): bergamot and red fruits, then jasmine, honey and caramel, over vanilla, patchouli and musk.</li>
<li><strong>[[flirt|Flirt]]</strong>: pink grapefruit, peach and red berries, then peony, jasmine and orange blossom, over vanilla, musk and amber.</li>
<li><strong>[[peach|Peach]]</strong>: peach, citrus and red fruits, then white florals and soft woods, over vanilla, amber and musk.</li>
<li><strong>[[orchid|Orchid Noir]]</strong> (for women): blackcurrant, bergamot and soft spices, then orchid, jasmine and white florals, over vanilla, amber, sandalwood and musk.</li>
<li><strong>[[gab|Gabriella]]</strong>: mandarin and pink pepper, then jasmine petals and tuberose, over sandalwood, vanilla and musk.</li>
<li><strong>[[rosev|Rose Vetiver]]</strong> (for women): bergamot and pink pepper, then rose petals and soft florals, over vetiver, amber, musk and cedarwood.</li>
<li><strong>[[adore|Adore]]</strong>: bergamot and citrus, then white florals and soft spices, over amber, sandalwood, musk and vanilla.</li>
</ul>

<h2>Signature D’orient: warm and woody</h2>
<ul>
<li><strong>[[charm|Charm]]</strong>: fig, jasmine and pepper, then orris, amberwood and moss, over vanilla, tonka and sandalwood. The most specific note list in the range.</li>
<li><strong>[[onyx|Onyx]]</strong>: aromatic notes and fresh citrus, then amber, soft spices and smoky woods, over vanilla, musk and sandalwood.</li>
<li><strong>[[sblack|Black Pour Homme]]</strong>: citrus and aromatic notes, then warm spices and smoky woods, over amber, musk and creamy woods.</li>
<li><strong>[[santal|Santal]]</strong>: soft spices and aromatic notes, a sandalwood heart, then amber, musk and warm woods.</li>
<li><strong>[[sambre|Ambre]]</strong>: citrus and soft spices, amber and woody notes, then musk and warm woods.</li>
</ul>

<h2>Signature D’orient: fresh, floral and musky</h2>
<ul>
<li><strong>[[sblue|Blue]]</strong>: citrus and marine notes, then aromatic notes and soft spices, over amber, musk and woods.</li>
<li><strong>[[jade|Jade]]</strong>: citrus and aromatic notes, then soft florals and amber, over musk, creamy woods and sandalwood.</li>
<li><strong>[[musk|Musk]]</strong>: fresh, airy accords, then white musk and soft florals, over creamy woods, amber and musk.</li>
<li><strong>[[srose|Rose]]</strong>: fresh floral accords and soft citrus, then rose petals and white florals, over musk, amber and creamy woods.</li>
<li><strong>[[gold|Le Femme Gold]]</strong>: fruity accords and soft citrus, then white florals, over amber, vanilla and musk.</li>
</ul>

<h2>Four Signature scents with the same notes</h2>
<p>[[aura|Aura]], [[diamond|Diamond]], [[opal|Opal]] and [[para|Paradiso]] all list exactly the same notes: citrus and fruity notes, then soft florals and amber, over vanilla, musk and creamy woods. [[sapph|Sapphire]] is very close. The note lists alone will not tell them apart, so if you want to compare these, the [[disc|Signature Discovery Set]] (10 x 10ml) is a good place to start; its product page does not name the ten scents, so message us if you want to check what is inside before you order.</p>

<h2>How to choose</h2>
<ul>
<li><strong>If you like oud and leather:</strong> Fumeri Oud Saffron or Smokey Leather.</li>
<li><strong>For a sweet, gourmand scent:</strong> Fumeri Angel.</li>
<li><strong>For a fresh, everyday scent:</strong> Fumeri Blue, Victorious or Signature Blue.</li>
<li><strong>For a soft rose:</strong> Signature Rose or Fumeri Rose Vetiver.</li>
<li><strong>For something different:</strong> Signature Charm, with fig and orris.</li>
</ul>

<h2>Buying Fumeri and Signature at Swansura</h2>
<p>Every bottle is 100% authentic and ships from the UK, with free UK delivery over £40. See all scents on our <a href="/collections/fumeri">Fumeri page</a> and <a href="/collections/signature-dorient">Signature D’orient page</a>, or compare more <a href="/blogs/journal/oud-perfume-under-60">oud perfume under £60</a>.</p>
""",
    "faq": [
        ["Which Fumeri perfume has oud?", "Fumeri Oud Saffron: saffron and aromatic spices, then oud, cedarwood and smoky woods, over amber, leather and musk."],
        ["What is the difference between Signature Aura, Diamond, Opal and Paradiso?", "Their product pages list the same notes: citrus and fruity notes, soft florals and amber, then vanilla, musk and creamy woods. The note lists alone do not separate them; the Discovery Set is a way to compare."],
        ["Do Signature D’orient perfumes come with a travel spray?", "Most do: Aura, Charm, Diamond, Jade, Opal, Paradiso, Rose, Ambre, Musk, Onyx, Santal and Sapphire come as 100ml plus a 15ml size, and Ambre, Musk, Onyx and Sapphire also include a funnel. Blue, Black Pour Homme and Le Femme Gold are 100ml only."],
        ["Are Fumeri and Signature perfumes at Swansura genuine?", "Yes. Every bottle we sell is 100% authentic and ships from the UK, with free UK delivery on orders over £40."],
    ],
}
o = build(A, json.load(open(sys.argv[1])), "guide_fumeri_signature_2026-12-05.jsonl")
o["isPublished"] = True
open(ROOT / "docs/seo/guide_fumeri_signature_2026-12-05.jsonl", "w").write(json.dumps(o, ensure_ascii=False) + "\n")

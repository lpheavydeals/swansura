"""Journal guide 'Afnan, Fomo and Unlimited perfume compared' (user, 18 Dec 2026).
Why: Fomo Envy sold #1043; afnan 9am dive ~480 UK searches/mo; no guide for the three houses (all in stock).
Facts = live descriptions (18 Dec). NO PRICES. Usage: python3 tools/shopify/guide_afnan_fomo_unlimited.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Afnan, Fomo and Unlimited perfume: 9am Dive, Envy, Fraglover's Tea and more compared",
    "handle": "afnan-fomo-unlimited-perfume-guide",
    "tag": "Scent Studio",
    "summary": "Afnan, Fomo and Unlimited compared by their notes: Afnan 9am Dive, Supremacy Gold and Tribute Blue, Fomo Envy, Gary's Den, Fraglover's Tea and Essence of The Other World, and the four Unlimited scents.",
    "mt": "Afnan, Fomo & Unlimited Perfume Compared | Swansura",
    "md": "Afnan 9am Dive, Supremacy Gold and Tribute Blue, Fomo Envy, Gary’s Den and Fraglover’s Tea, and the Unlimited scents, compared by their notes.",
    "pick": {
        "dive": "afnan-9am-dive-eau-de-parfum-100ml",
        "gold": "afnan-supremacy-gold-eau-de-parfum-100ml",
        "blue": "afnan-tribute-blue-eau-de-parfum-100ml",
        "envy": "fomo-envy-le-parfum-100ml",
        "gary": "fomo-garys-den-le-parfum-100ml",
        "tea": "fomo-fraglovers-tea-extrait-de-parfum-100ml",
        "essence": "fomo-essence-of-the-other-world-extrait-de-parfum-100ml",
        "attitude": "unlimited-attitude-eau-de-parfum-100ml",
        "desire": "unlimited-desire-eau-de-parfum-100ml",
        "courage": "unlimited-courage-eau-de-parfum-100ml",
        "passion": "unlimited-passion-eau-de-parfum-100ml",
    },
    "titles": {},
    "shop": ["dive", "envy", "gold", "tea", "blue", "gary", "essence", "attitude"],
    "body": """<p><strong>Quick answer:</strong> for a fresh, citrus-and-mint scent, choose <strong>Afnan 9am Dive</strong>. For warm amber and spice, <strong>Fomo Envy</strong> or <strong>Afnan Supremacy Gold</strong>. For something calm and unusual, <strong>Fomo Fraglover's Tea</strong>, built on tea, fig and tobacco. Unlimited covers a clean citrus-lavender scent (<strong>Attitude</strong>) and two rich white florals. All the notes below come from our product pages.</p>

<h2>Afnan</h2>
<ul>
<li><strong>[[dive|Afnan 9am Dive]]:</strong> lemon, mint, pink pepper and blackcurrant, then apple, incense and cedarwood, over patchouli, ginger, jasmine and sandalwood. Bright and cool at first, with incense and woods underneath. Unisex.</li>
<li><strong>[[gold|Afnan Supremacy Gold]]:</strong> nutmeg, cumin, violet and peach blossom, then iris and patchouli, over amber, vanilla, agarwood (oud) and benzoin. Warm, spiced and powdery, for autumn and winter evenings. Unisex.</li>
<li><strong>[[blue|Afnan Tribute Blue]]:</strong> bergamot, pimento and nutmeg, then cashmere wood and amber, over vetiver, incense and musk. Dry and slightly smoky rather than sweet. Unisex.</li>
</ul>

<h2>Fomo</h2>
<ul>
<li><strong>[[envy|Fomo Envy le Parfum]]:</strong> grapefruit, bergamot, black pepper, clove and mandarin, then sandalwood, carnation, cedar, violet and rose, over patchouli, amber, labdanum, tonka, vetiver, musk and vanilla. A peppery start and a warm, resinous finish. Unisex.</li>
<li><strong>[[gary|Fomo Gary's Den le Parfum]]:</strong> lavender and bergamot, then iris, labdanum, cardamom and coriander, over vanilla, patchouli, cedarwood, vetiver, amber and musk. Aromatic at first, then dark and smooth. Unisex.</li>
<li><strong>[[tea|Fomo Fraglover's Tea]]:</strong> tea, bergamot and cardamom, then fig, jasmine and osmanthus, over tobacco, tonka bean and sandalwood. Calm and spiced, like a cup of spiced tea. Unisex extrait de parfum.</li>
<li><strong>[[essence|Fomo Essence of The Other World]]:</strong> jasmine, neroli, eucalyptus and anise, then amber, rose, white flowers and heliotrope, over myrrh, vanilla, patchouli and cedar. Fresh and herbal at first, then powdery and smoky. Unisex extrait de parfum.</li>
</ul>
<p>Envy and Gary's Den are labelled le parfum; Fraglover's Tea and Essence of The Other World are extraits de parfum, the most concentrated style. Our guide to <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a> explains the labels.</p>

<h2>Unlimited</h2>
<ul>
<li><strong>[[attitude|Unlimited Attitude]]:</strong> fresh citrus and bergamot, then lavender and jasmine, over musk and cedarwood. Clean and easy, for every day. Unisex.</li>
<li><strong>[[desire|Unlimited Desire]]:</strong> lemon, orange blossom and crisp apple, then patchouli, woods and a lemony rose, over vanilla and musk. For men.</li>
<li><strong>[[passion|Unlimited Passion]]</strong> (for women) and <strong>[[courage|Unlimited Courage]]</strong> (for men) list the same notes on our pages: tuberose and tomato leaf, then jasmine, ylang-ylang and vanilla, over patchouli and oakmoss. A rich white floral with a green, mossy edge.</li>
</ul>

<h2>Which one should you choose?</h2>
<ul>
<li><strong>Fresh, for the office and warm days:</strong> Afnan 9am Dive or Unlimited Attitude.</li>
<li><strong>Warm amber and spice:</strong> Fomo Envy, Fomo Gary's Den or Afnan Supremacy Gold.</li>
<li><strong>Dry, smoky woods:</strong> Afnan Tribute Blue.</li>
<li><strong>Something different:</strong> Fomo Fraglover's Tea or Essence of The Other World.</li>
<li><strong>Rich white flowers:</strong> Unlimited Passion or Courage.</li>
</ul>

<h2>Good to know</h2>
<ul>
<li>Most scents here are unisex, which makes them easy gifts; our <a href="/blogs/journal/unisex-perfume-under-50">unisex perfume guide</a> has more ideas by mood.</li>
<li>For more Arabian-style houses, read our <a href="/blogs/journal/maison-alhambra-inaaya-attar-collection-guide">Maison Alhambra, Inaaya and Attar Collection guide</a> and our <a href="/blogs/journal/lattafa-khamrah-qahwa-arabian-perfume">Lattafa guide</a>.</li>
<li>Every bottle is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop <a href="/collections/afnan">Afnan</a>, <a href="/collections/fomo">Fomo</a> and <a href="/collections/unlimited">Unlimited</a>.</p>""",
    "faq": [
        ["What does Afnan 9am Dive smell like?", "Lemon, mint, pink pepper and blackcurrant, then apple, incense and cedarwood, over patchouli, ginger, jasmine and sandalwood: fresh at first, with incense and woods underneath."],
        ["Are Fomo perfumes unisex?", "Yes. Envy, Gary's Den, Fraglover's Tea and Essence of The Other World are all listed as unisex."],
        ["What is the difference between Unlimited Passion and Courage?", "Our pages list the same notes for both: tuberose and tomato leaf, then jasmine, ylang-ylang and vanilla, over patchouli and oakmoss. Passion is listed for women and Courage for men."],
        ["Which Afnan perfume is the warmest?", "Supremacy Gold: nutmeg and cumin, then iris and patchouli, over amber, vanilla, agarwood and benzoin."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_afnan_fomo_unlimited_2026-12-18.jsonl")

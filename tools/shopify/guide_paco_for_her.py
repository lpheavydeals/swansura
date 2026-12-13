"""Journal guide 'Paco Rabanne perfume for her: Fame, Fame Intense, Lady Million, Olympéa Flora and Ultraviolet' (user, 12 Dec 2026).
Why: Google Trends UK (3 months) rising: 'paco rabanne perfume for her' +70%, 'fame intense' +70%, 'fame 100ml' +60%,
'olympea solar' +140%, 'paco rabanne gift set' +80%; top queries fame, olympea. Facts = 'Fragrance notes' / set lists
in each live description. We sell Fame in 80ml (refillable), not 100ml: said plainly. NO PRICES.
Usage: python3 tools/shopify/guide_paco_for_her.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Paco Rabanne perfume for her: Fame, Fame Intense, Lady Million, Olympéa Flora and Ultraviolet",
    "handle": "paco-rabanne-perfume-for-her",
    "tag": "Gift guide",
    "summary": "Paco Rabanne women’s perfumes side by side: Fame, Fame Eau de Parfum Intense and Fame Parfum, Lady Million, Olympéa Flora and Ultraviolet, with the women’s miniature set as a Christmas gift.",
    "mt": "Paco Rabanne Perfume for Her: Fame, Lady Million | Swansura",
    "md": "Fame, Fame Intense, Lady Million, Olympéa Flora and Ultraviolet compared by notes, plus the Paco Rabanne women’s mini set as a gift for her.",
    "pick": {
        "fame80": "paco-rabanne-fame-eau-de-parfum-refillable-80ml",
        "fame30": "paco-rabanne-fame-eau-de-parfum-intense-30ml",
        "fame10": "paco-rabanne-fame-parfum-10ml",
        "lm15": "paco-rabanne-lady-million-eau-de-parfum-15ml",
        "olympea": "paco-rabanne-olympea-flora-eau-de-parfum-intense-80ml",
        "uv": "paco-rabanne-ultraviolet-eau-de-parfum-80ml",
        "wset": "paco-rabanne-womens-miniature-set-lady-million-olympea-fame-5ml-6ml-4ml-4ml",
        "set8": "paco-rabanne-miniature-eau-de-parfum-set-8-x-2ml",
        "famegift": "paco-rabanne-fame-eau-de-parfum-gift-set-50ml-10ml",
        "royal": "paco-rabanne-lady-million-royal-eau-de-parfum-30ml",
        "w4x10": "paco-rabanne-womens-miniature-eau-de-parfum-gift-set-lady-million-olympea-4-x-10ml",
        "devotion": "dolce-gabbana-devotion-eau-de-parfum-gift-set-50ml-10ml-women-s-fragrance-set",
        "nuit": "chloe-nomade-nuit-d-egypte-eau-de-parfum-50ml-women-s-warm-spicy-floral-fragrance",
        "lumiere": "elie-saab-le-parfum-lumiere-eau-de-parfum-gift-set-90ml-10ml-body-lotion-75ml-women-s-fragrance-set",
    },
    "soldout": ["famegift", "royal", "w4x10"],
    "titles": {},
    "shop": ["fame80", "olympea", "wset", "uv", "set8", "devotion", "lumiere", "nuit"],
    "body": """<p><strong>Quick answer:</strong> for her, <strong>Fame</strong> is the fruity, creamy one (mango, jasmine and vanilla), <strong>Lady Million</strong> the bright honeyed floral, <strong>Olympéa Flora</strong> the fruity rose with a hint of salt, and <strong>Ultraviolet</strong> the spicy, powdery one. If you are buying a gift and are not sure which she likes, the [[wset|Paco Rabanne Women’s Miniature Set]] holds Lady Million, Olympéa, Fame eau de parfum and Fame parfum. The notes below come from our product pages.</p>

<h2>Fame, Fame Intense or Fame Parfum?</h2>
<p>Fame comes in three strengths, and each smells a little different:</p>
<ul>
<li><strong>[[fame80|Fame Eau de Parfum]]</strong>: mango and bergamot, then jasmine and olibanum, over vanilla and sandalwood. Fruity at first, creamy rather than sweet at the end. We stock it in the 80ml refillable bottle, which can be refilled rather than replaced. If you were looking for Fame 100ml, the 80ml is the size we carry.</li>
<li><strong>[[fame30|Fame Eau de Parfum Intense]]</strong>: coconut water, pink pepper and bergamot, then jasmine, incense and ylang-ylang, over sandalwood, cedarwood and musk. Milky and warmer than the original, in a 30ml bottle.</li>
<li><strong>[[fame10|Fame Parfum]]</strong>: mango, pink pepper and bergamot, then jasmine, patchouli and frankincense, over benzoin, sandalwood and musk. The deepest of the three, in a 10ml handbag size.</li>
</ul>

<h2>Lady Million</h2>
<p>[[lm15|Lady Million Eau de Parfum 15ml]] opens with raspberry, neroli and Amalfi lemon, has a heart of jasmine, African orange flower and gardenia, and settles on white honey, patchouli and amber. It is a sunny, confident floral for parties and celebrations, and the 15ml spray is a neat stocking filler. [[royal|Lady Million Royal]] is sold out at the moment.</p>

<h2>Olympéa Flora Intense</h2>
<p>[[olympea|Olympéa Flora Eau de Parfum Intense]] starts with black currant, a cool sorbet note and pink pepper, blooms into rose and peony, and finishes on patchouli, cashmere wood, vanilla and salt. The salt balances the sweetness. The original Olympéa (water jasmine, green mandarin and ginger flower, then vanilla and salt, over ambergris, cashmere wood and sandalwood) is in the women’s miniature set.</p>

<h2>Ultraviolet</h2>
<p>[[uv|Ultraviolet Eau de Parfum 80ml]] is for someone who likes spice with her flowers: pepper, pimento, coriander, apricot and almond, then violet, osmanthus, rose and jasmine, over amber, vanilla, patchouli and cedar. Warm and powdery, a good winter scent.</p>

<h2>Which Paco Rabanne should I buy her?</h2>
<ul>
<li>She likes fruity and creamy: Fame.</li>
<li>She likes bright, sweet florals: Lady Million.</li>
<li>She likes rose and berries: Olympéa Flora.</li>
<li>She likes warm, spicy and powdery: Ultraviolet or Fame Intense.</li>
<li>You do not know: the [[wset|women’s miniature set]] (Lady Million 5ml, Olympéa 6ml, Fame eau de parfum 4ml and Fame parfum 4ml).</li>
</ul>
<p>The boxed [[famegift|Fame Eau de Parfum Gift Set]] and the [[w4x10|women’s 4 x 10ml set]] are sold out at the moment. For someone who already knows the classics, the [[set8|Miniature Eau de Parfum Set 8 x 2ml]] holds eight unisex scents from Paco Rabanne’s collection line, Rose 1969 among them.</p>

<h2>Other gifts for her in a similar mood</h2>
<p>Different perfumes, not copies, for someone who likes warm Paco Rabanne florals:</p>
<ul>
<li>[[devotion|Dolce &amp; Gabbana Devotion Eau de Parfum Gift Set]]: candied citrus, orange blossom and Madagascar vanilla, with a 10ml travel spray.</li>
<li>[[lumiere|Elie Saab Le Parfum Lumière Gift Set]]: mandarin, orange blossom and ylang-ylang, jasmine and tuberose, with a travel spray and body lotion.</li>
<li>[[nuit|Chloé Nomade Nuit d’Égypte]]: myrrh, ginger and cinnamon over orange blossom and vanilla.</li>
</ul>
<p>See every bottle on our <a href="/collections/paco-rabanne">Paco Rabanne page</a>, the full <a href="/blogs/journal/paco-rabanne-perfume-guide">Paco Rabanne perfume guide</a>, <a href="/collections/perfume-gift-sets-for-her">perfume gift sets for her</a> and our <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a>. Buying for him too? See <a href="/blogs/journal/paco-rabanne-gift-sets-for-him">Paco Rabanne for him</a>.</p>

<h2>Good to know</h2>
<p>Everything here is 100% authentic and ships from the UK, with free UK delivery on orders over £40. For delivery times before Christmas, see our <a href="/pages/shipping">shipping page</a>.</p>""",
    "faq": [
        ["What is the difference between Fame and Fame Intense?", "Fame eau de parfum opens with mango and bergamot and dries down to vanilla and sandalwood. Fame Eau de Parfum Intense swaps the mango for coconut water and pink pepper, and adds incense and ylang-ylang to the jasmine, over sandalwood, cedarwood and musk."],
        ["Do you sell Paco Rabanne Fame in 100ml?", "We stock Fame Eau de Parfum in the 80ml refillable bottle, plus Fame Eau de Parfum Intense 30ml and Fame Parfum 10ml."],
        ["What is in the Paco Rabanne women’s miniature set?", "Lady Million eau de parfum 5ml, Olympéa eau de parfum 6ml, Fame eau de parfum 4ml and Fame parfum 4ml."],
        ["Which Paco Rabanne perfume is best for a Christmas gift?", "If you know her taste, pick by style: Fame for fruity and creamy, Lady Million for honeyed florals, Olympéa Flora for rose and berries, Ultraviolet for spice. If you do not, the women’s miniature set lets her try four."],
    ],
}
build(A, json.load(open(sys.argv[1])), "guide_paco_for_her_2026-12-12.jsonl")

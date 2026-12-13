"""Journal guide 'Paco Rabanne for him: 1 Million, Invictus and Phantom gift sets and minis' (user, 12 Dec 2026).
Why: Google Trends UK (3 months) rising: 'phantom gift set' +200%, '1 million gift set' +60%, 'invictus 200ml' +50%,
'1 million black' +200%, 'paco rabanne gift set' +80%; GSC 29 Nov-5 Dec 'paco rabanne miniature set for him' pos 1,
'phantom vs 1 million', 'invictus million'. The boxed Invictus / Phantom gift sets are sold out, so the guide says
plainly what is in stock (200ml bottles, the 4 x 5ml and 3 x 4ml minis). Facts = 'Fragrance notes' / set lists in
each live description. NO PRICES. Usage: python3 tools/shopify/guide_paco_for_him.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Paco Rabanne for him: 1 Million, Invictus and Phantom gift sets and minis",
    "handle": "paco-rabanne-gift-sets-for-him",
    "tag": "Gift guide",
    "summary": "Which Paco Rabanne to buy him for Christmas: 1 Million, Invictus and Phantom compared by notes, the 200ml bottles, and the 4 x 5ml and 3 x 4ml miniature sets that are in stock now.",
    "mt": "Paco Rabanne Gifts for Him: 1 Million, Invictus | Swansura",
    "md": "1 Million, Invictus or Phantom? Paco Rabanne men’s scents compared by notes, plus the 200ml bottles and miniature gift sets in stock for Christmas.",
    "pick": {
        "m1": "paco-rabanne-1-million-eau-de-toilette-200ml",
        "inv": "paco-rabanne-invictus-eau-de-toilette-200ml",
        "set4": "paco-rabanne-mens-miniature-set-phantom-invictus-1-million-elixir-1-million-4-x-5ml",
        "set3": "paco-rabanne-mens-miniature-eau-de-toilette-set-1-million-invictus-phantom-3-x-4ml",
        "set8": "paco-rabanne-miniature-eau-de-parfum-set-8-x-2ml",
        "ph15": "paco-rabanne-phantom-parfum-spray-15ml",
        "xs": "paco-rabanne-xs-black-eau-de-toilette-100ml",
        "invset": "paco-rabanne-invictus-eau-de-toilette-gift-set-200ml-10ml",
        "phset": "paco-rabanne-phantom-eau-de-toilette-deodorant-gift-set-100ml-150ml-10ml",
        "victory": "paco-rabanne-invictus-victory-eau-de-parfum-extreme-100ml",
        "dgmen": "dolce-gabbana-men-s-miniature-fragrance-set-devotion-k-edt-k-edp-the-one-light-blue-pour-homme",
        "azzaro": "azzaro-the-most-wanted-eau-de-toilette-intense-gift-set-100ml-2x10ml-men-s-fragrance-set",
        "eros": "versace-eros-eau-de-toilette-200ml",
    },
    "soldout": ["invset", "phset", "victory"],
    "titles": {},
    "shop": ["set4", "m1", "inv", "set3", "set8", "dgmen", "azzaro", "eros"],
    "body": """<p><strong>Quick answer:</strong> for a Paco Rabanne gift for him this Christmas, pick <strong>1 Million</strong> if he likes warm, spicy scents, <strong>Invictus</strong> if he likes fresh, citrus and sea notes, and <strong>Phantom</strong> if he likes lavender and vanilla. If you are not sure, the [[set4|Paco Rabanne Men’s Miniature Set 4 x 5ml]] holds Phantom, Invictus, 1 Million Elixir and 1 Million, so he can try all of them. All the notes below come from our product pages.</p>

<h2>1 Million, Invictus or Phantom: what is the difference?</h2>
<ul>
<li><strong>[[m1|1 Million Eau de Toilette]]</strong>: blood mandarin, grapefruit and mint at the top, cinnamon and rose in the heart, amber, leather, woods and Indian patchouli in the base. Sweet and spiced, a favourite for nights out and winter. We stock the 200ml bottle.</li>
<li><strong>[[inv|Invictus Eau de Toilette]]</strong>: sea notes, grapefruit and mandarin orange, then bay leaf and jasmine, over ambergris, guaiac wood, oakmoss and patchouli. Fresh, salty and easy for the office and the gym bag. Also in a 200ml bottle.</li>
<li><strong>Phantom</strong>: the eau de toilette opens with lavender and lemon, has apple and a smoky, earthy heart, and dries down to vanilla, lavender and vetiver. The [[ph15|Phantom Parfum Spray 15ml]] is the richer parfum version (cardamom, bergamot, lemon and rhubarb, then lavender and geranium, over vanilla, tolu balsam and vetiver), in a pocket size.</li>
</ul>
<p>In short: Invictus is the freshest, 1 Million the warmest and sweetest, and Phantom sits between them with its lavender and vanilla.</p>

<h2>Paco Rabanne miniature sets for him</h2>
<p>Minis are the easiest way to give Paco Rabanne when you do not know his favourite, and they fit in a stocking.</p>
<ul>
<li><strong>[[set4|Men’s Miniature Set 4 x 5ml]]</strong>: Phantom eau de toilette, Invictus eau de toilette, 1 Million Elixir and 1 Million eau de toilette. 1 Million Elixir is the deepest of the four: apple and davana, then damask rose, osmanthus and cedar, over vanilla absolute, tonka bean and patchouli.</li>
<li><strong>[[set3|Men’s Miniature Eau de Toilette Set 3 x 4ml]]</strong>: 1 Million, Invictus and Phantom, all as eau de toilette. A smaller box with the three main lines.</li>
<li><strong>[[set8|Miniature Eau de Parfum Set 8 x 2ml]]</strong>: eight unisex scents from Paco Rabanne’s collection line (Mesh Metal, Silver Skin, Midnight Sex, Rose 1969, Night Soul, Armure Mara, After Club and Oud Montaigne). A discovery box for someone who already knows the classics.</li>
</ul>

<h2>Are the Paco Rabanne gift sets in stock?</h2>
<p>The boxed sets with a deodorant or a travel spray, such as the [[invset|Invictus Eau de Toilette Gift Set 200ml + 10ml]] and the [[phset|Phantom Eau de Toilette &amp; Deodorant Gift Set]], are sold out at the moment, and so is [[victory|Invictus Victory]]. Use <em>Notify me when back</em> on their pages for an email when they return. For a gift now, the 200ml bottles of 1 Million and Invictus and the two men’s miniature sets are in stock and ready to send.</p>
<p>[[xs|Paco Rabanne XS Black Eau de Toilette]] (mint, bergamot and lemon, then juniper berries, coriander and geranium, over oakmoss, sandalwood and rosemary) is also in stock, in small numbers.</p>

<h2>Is the 200ml bottle a good gift?</h2>
<p>If he already wears 1 Million or Invictus, yes: the 200ml bottle is the size to give someone who reaches for the same scent every day. If you are not sure which he wears, start with a miniature set and let him choose.</p>

<h2>Other men’s gift sets in a similar mood</h2>
<p>These are different perfumes, not copies, for a man who likes the Paco Rabanne style:</p>
<ul>
<li>[[dgmen|Dolce &amp; Gabbana Men’s Miniature Fragrance Set]]: Devotion, K eau de toilette, K eau de parfum, The One and Light Blue Pour Homme.</li>
<li>[[azzaro|Azzaro The Most Wanted Eau de Toilette Intense Gift Set]]: a 100ml bottle and two 10ml travel sprays, with bergamot, lavender and a moss liquor accord.</li>
<li>[[eros|Versace Eros Eau de Toilette 200ml]]: mint, Italian lemon and candied apple over cedarwood, vetiver and vanilla, for someone who likes 1 Million’s sweetness.</li>
</ul>
<p>See every bottle on our <a href="/collections/paco-rabanne">Paco Rabanne page</a>, the full line-by-line <a href="/blogs/journal/paco-rabanne-perfume-guide">Paco Rabanne perfume guide</a>, our <a href="/blogs/journal/aftershave-miniatures-mini-sets-guide">aftershave miniatures guide</a> and all <a href="/collections/aftershave-gift-sets-for-him">aftershave gift sets for him</a>. For her, see <a href="/blogs/journal/paco-rabanne-perfume-for-her">Paco Rabanne perfume for her</a>.</p>

<h2>Good to know</h2>
<p>Everything here is 100% authentic and ships from the UK, with free UK delivery on orders over £40. For delivery times before Christmas, see our <a href="/pages/shipping">shipping page</a>.</p>""",
    "faq": [
        ["Which is better for him, 1 Million or Invictus?", "It depends on taste. Invictus is fresh, with sea notes, grapefruit and mandarin over woods and oakmoss. 1 Million is warmer and sweeter, with cinnamon, rose, amber and leather. If you are not sure, the men’s miniature set holds both."],
        ["What is in the Paco Rabanne men’s miniature set?", "The 4 x 5ml set holds Phantom eau de toilette, Invictus eau de toilette, 1 Million Elixir and 1 Million eau de toilette. The 3 x 4ml set holds 1 Million, Invictus and Phantom eau de toilette."],
        ["Is the Phantom gift set available?", "The Phantom gift sets are sold out at the moment. You can ask for an email when they return with Notify me when back on their pages. The Phantom Parfum Spray 15ml and the miniature sets with Phantom are in stock."],
        ["Is Paco Rabanne at Swansura authentic?", "Yes. Every fragrance we sell is 100% authentic and ships from the UK, with free UK delivery on orders over £40."],
    ],
}
build(A, json.load(open(sys.argv[1])), "guide_paco_for_him_2026-12-12.jsonl")

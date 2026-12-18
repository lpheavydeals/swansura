"""Journal guide 'DKNY, Escada and Ariana Grande: sweet, fruity perfumes compared' (user, 18 Dec 2026).
Why: DKNY women's mini set sold twice in Dec (#1046 Bing, #1067 Google); no DKNY / Escada guide.
Facts = live descriptions (storefront dump 18 Dec). NO PRICES. Usage: python3 tools/shopify/guide_dkny_escada.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "DKNY, Escada and Ariana Grande perfume: sweet, fruity scents compared",
    "handle": "dkny-escada-ariana-grande-perfume-guide",
    "tag": "Scent Studio",
    "summary": "DKNY Be Delicious, Escada and Ariana Grande compared by their notes: the DKNY miniature set, Orchard Street and Be Tempted, Escada Party Love and Magnetic Dream, and Thank U, Next.",
    "mt": "DKNY, Escada & Ariana Grande Perfume Compared | Swansura",
    "md": "DKNY Be Delicious, Escada and Ariana Grande perfume compared by their notes: the DKNY mini set, Orchard Street, Party Love and Thank U, Next.",
    "pick": {
        "mini": "product-title-dkny-women-s-miniature-eau-de-parfum-set-4x7ml-be-delicious-golden-delicious-be-extra-delicious-be-100-delicious",
        "duo": "dkny-be-delicious-be-delicious-fresh-blossom-eau-de-parfum-gift-set-2x30ml-women-s-fragrance-duo",
        "orchard": "dkny-be-delicious-orchard-street-eau-de-parfum-100ml-women-s-fruity-floral-fragrance",
        "tempted": "dkny-be-tempted-eau-de-parfum-100ml-women-s-fruity-floral-gourmand-fragrance",
        "party": "escada-party-love-eau-de-parfum-100ml-women-s-fruity-gourmand-fragrance",
        "dream": "escada-magnetic-dream-eau-de-parfum-75ml-women-s-fruity-floral-fragrance",
        "magnetism": "escada-magnetism-eau-de-parfum-25ml-women-s-fruity-floral-fragrance",
        "ariana": "ariana-grande-thank-u-next-eau-de-parfum-100ml-women-s-fruity-floral-gourmand-fragrance",
        "juicy": "juicy-couture-viva-la-juicy-rose-eau-de-parfum-100ml-women-s-floral-fruity-fragrance",
        "instinct": "abercrombie-fitch-first-instinct-together-eau-de-parfum-100ml-women-s-fruity-floral-fragrance",
    },
    "titles": {},
    "soldout": ["magnetism", "juicy"],
    "shop": ["mini", "orchard", "tempted", "duo", "party", "dream", "ariana", "instinct"],
    "body": """<p><strong>Quick answer:</strong> for a fruity, easy everyday scent, choose <strong>DKNY Be Delicious Orchard Street</strong> (apple, grapefruit and blackcurrant over jasmine, rose and peony). For something sweeter for evenings, <strong>DKNY Be Tempted</strong> or <strong>Escada Party Love</strong>. For a creamy, dessert-like scent, <strong>Ariana Grande Thank U, Next</strong>. If you are buying a gift and are not sure, the <strong>DKNY miniature set</strong> holds four Be Delicious scents in 7ml bottles. All the notes below come from our product pages.</p>

<h2>The DKNY Be Delicious miniature set</h2>
<p>The [[mini|DKNY Women's Miniature Eau de Parfum Set]] holds four 7ml eaux de parfum, so you can try the range before choosing a full bottle:</p>
<ul>
<li><strong>Be Delicious:</strong> green apple, grapefruit and cucumber, then magnolia, tuberose, rose and lily of the valley, over sandalwood, amber and woods.</li>
<li><strong>Golden Delicious:</strong> golden apple, orange blossom and mirabelle plum, then white rose and vanilla orchid, over musk, sandalwood and teak wood.</li>
<li><strong>Be Extra Delicious:</strong> blackcurrant, pear, freesia, peony and gardenia, with caramel, raspberry and ambroxan.</li>
<li><strong>Be 100% Delicious:</strong> pear, mandarin and pistachio, then rose water and magnolia, over sandalwood and tonka bean.</li>
</ul>
<p>For two larger bottles, the [[duo|DKNY Be Delicious & Fresh Blossom Gift Set]] pairs 30ml of Be Delicious with 30ml of Be Delicious Fresh Blossom (grapefruit, cassis and apricot, then rose, jasmine and lily of the valley, over woods and musk). Our <a href="/blogs/journal/mini-perfume-sets-guide">mini perfume sets guide</a> compares other miniature sets.</p>

<h2>DKNY Be Delicious Orchard Street</h2>
<p>[[orchard|DKNY Be Delicious Orchard Street]] opens with apple, pink grapefruit and blackcurrant, softens into jasmine, rose and peony, and finishes on musk, cedarwood and amber. It is bright and easy, a good choice for work, weekends and spring days.</p>

<h2>DKNY Be Tempted</h2>
<p>[[tempted|DKNY Be Tempted]] is the sweeter, darker DKNY: red berries, apple, lemon and a touch of licorice, then rose, violet and orange blossom, over vanilla, patchouli and myrrh. The myrrh and patchouli give it depth, so it suits nights out and cooler evenings.</p>

<h2>Escada Party Love and Magnetic Dream</h2>
<ul>
<li><strong>[[party|Escada Party Love]]:</strong> cherry and pear with fruity accords, a soft floral heart, then vanilla, musk and creamy woods. Sweet, cheerful and playful.</li>
<li><strong>[[dream|Escada Magnetic Dream]]:</strong> blackcurrant, pear and mandarin, then peony, magnolia and jasmine, over vanilla, musk and sandalwood. Softer and creamier, an easy everyday scent.</li>
</ul>
<p>[[magnetism|Escada Magnetism]], richer again with caramel and amber in the base, is sold out at the moment; use Notify me when back on its page.</p>

<h2>Ariana Grande Thank U, Next</h2>
<p>[[ariana|Ariana Grande Thank U, Next]] opens with white pear and wild raspberry, then coconut and pink rose, over macarons and musk. It is the most dessert-like scent here: creamy, sweet and playful, for weekends and nights out with friends.</p>

<h2>Which one should you choose?</h2>
<ul>
<li><strong>Fresh and fruity, for every day:</strong> Orchard Street or Magnetic Dream.</li>
<li><strong>Sweet for evenings:</strong> Be Tempted or Party Love.</li>
<li><strong>Creamy and gourmand:</strong> Thank U, Next.</li>
<li><strong>Not sure yet:</strong> the DKNY miniature set.</li>
</ul>

<h2>A scent in a similar mood</h2>
<p>[[instinct|Abercrombie & Fitch First Instinct Together]] is a different perfume, not a copy, but it shares the fruity, floral style: red currant and pineapple, then peony and lily of the valley, over musk and sandalwood. [[juicy|Juicy Couture Viva La Juicy Rosé]] is sold out at the moment.</p>

<h2>Good to know</h2>
<ul>
<li>Every bottle here is an eau de parfum; our guide to <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a> explains the labels.</li>
<li>More ideas by mood are in our <a href="/blogs/journal/womens-perfume-under-50">women's perfume under £50 guide</a>.</li>
<li>Every bottle is 100% authentic and dispatched from the UK, with free UK delivery over £40.</li>
</ul>
<p>Shop <a href="/collections/dkny">DKNY</a>, <a href="/collections/escada">Escada</a> and <a href="/collections/ariana-grande">Ariana Grande</a>, or browse all <a href="/collections/perfume-for-women">perfume for women</a>.</p>""",
    "faq": [
        ["What is in the DKNY miniature set?", "Four 7ml eaux de parfum: Be Delicious, Golden Delicious, Be Extra Delicious and Be 100% Delicious."],
        ["Which DKNY perfume is the sweetest?", "Be Tempted: red berries, apple and licorice, then rose, violet and orange blossom, over vanilla, patchouli and myrrh."],
        ["What does Ariana Grande Thank U, Next smell like?", "White pear and wild raspberry, then coconut and pink rose, over macarons and musk: sweet and creamy."],
        ["What is the difference between Escada Party Love and Magnetic Dream?", "Party Love is sweeter, with cherry and pear over vanilla and creamy woods. Magnetic Dream is softer, with blackcurrant, pear and mandarin, then peony, magnolia and jasmine over vanilla, musk and sandalwood."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_dkny_escada_2026-12-18.jsonl")

"""Journal guide 'Valentine's Day perfume for her 2027' (user, 16 Dec 2026: 'Write and publish all 6').
Why: Valentine's Day (14 Feb) is the next gifting date after Christmas; published in December so it is indexed before
the January rise. In-stock women's scents + gift sets, grouped by mood. Facts = live descriptions (16 Dec).
NO PRICES, no order-by dates. Usage: python3 tools/shopify/guide_valentines_for_her.py <allp_map.json>
"""
import json, sys
from journal_lib import build
A = {
    "title": "Valentine's Day perfume for her 2027: romantic florals, sweet scents and gift sets",
    "handle": "valentines-day-perfume-for-her",
    "tag": "Gift guide",
    "summary": "Valentine's Day perfume ideas for her, grouped by mood: romantic florals, sweet and gourmand scents, warm and sensual perfumes, and gift sets with a travel spray or body lotion. Notes from our product pages.",
    "mt": "Valentine’s Day Perfume for Her 2027 | Swansura",
    "md": "Valentine’s Day perfume for her: romantic florals, sweet scents and perfume gift sets, grouped by mood with their notes. Free UK delivery over £40.",
    "pick": {
        "bloomset": "gucci-bloom-eau-de-parfum-gift-set-100ml-10ml-body-lotion-100ml-women-s-fragrance-set",
        "lumiere": "elie-saab-le-parfum-lumiere-eau-de-parfum-gift-set-90ml-10ml-body-lotion-75ml-women-s-fragrance-set",
        "devotion": "dolce-gabbana-devotion-eau-de-parfum-gift-set-50ml-10ml-women-s-fragrance-set",
        "ruby": "trussardi-ruby-red-eau-de-parfum-gift-set-60ml-stardust-body-emulsion-125ml-women-s-fragrance-set",
        "nomade": "chloe-nomade-eau-de-parfum-gift-set-75ml-20ml-travel-spray-women-s-floral-chypre-fragrance-set",
        "perles": "lalique-perles-eau-de-parfum-100ml",
        "satine": "lalique-satine-eau-de-parfum-100ml",
        "paradiso": "roberto-cavalli-paradiso-assoluto-eau-de-parfum-100ml",
        "kosmala": "thomas-kosmala-no-10-desire-du-coeur-eau-de-parfum-100ml",
        "musc": "narciso-rodriguez-musc-noir-for-her-eau-de-parfum",
        "angel": "mugler-angel-elixir-eau-de-parfum-refillable-star",
        "yara": "lattafa-yara-candy-eau-de-parfum-100ml",
        "narissa": "maison-alhambra-narissa-ruby-eau-de-parfum-100ml",
        "orchid": "tom-ford-black-orchid-parfum-100ml-unisex",
        "euphoria": "calvin-klein-my-euphoria-eau-de-parfum-10ml-miniature-women-s-floral-gourmand-fragrance",
    },
    "titles": {},
    "shop": ["bloomset", "lumiere", "devotion", "perles", "kosmala", "musc", "angel", "ruby"],
    "body": """<p><strong>Quick answer:</strong> the best <strong>Valentine's Day perfume for her</strong> is one that matches what she already wears. If she loves flowers, choose a rose or white floral such as Lalique Perles or the Gucci Bloom gift set; if she likes sweet scents, a vanilla perfume such as Dolce &amp; Gabbana Devotion; if she wears something warm and close to the skin, try Narciso Rodriguez Musc Noir For Her. A gift set adds a travel spray or a body lotion to the box. All the notes below come from our product pages.</p>

<h2>How to choose a Valentine's perfume for her</h2>
<ul>
<li><strong>Look at what she already wears.</strong> Check the bottle on her dressing table: is it fresh and citrusy, flowery, sweet or warm? Choose the same mood.</li>
<li><strong>Not sure? Choose a gift set or a small size.</strong> A set with a travel spray is a generous gift, and a 10ml spray is a low-risk way to try something new.</li>
<li><strong>Eau de parfum or eau de toilette?</strong> Our guide to <a href="/blogs/journal/extrait-vs-eau-de-parfum">extrait vs eau de parfum</a> explains the labels.</li>
</ul>

<h2>Romantic florals</h2>
<ul>
<li><strong>[[perles|Lalique Perles]]</strong>: Bulgarian rose and orris, then Bourbon pepper and patchouli, over cashmere wood and tonka bean. A powdery rose with a little spice.</li>
<li><strong>[[bloomset|Gucci Bloom Eau de Parfum Gift Set]]</strong>: 100ml eau de parfum, a 10ml travel spray and a 100ml body lotion. Jasmine bud, tuberose and Rangoon creeper: a full white floral.</li>
<li><strong>[[lumiere|Elie Saab Le Parfum Lumière Gift Set]]</strong>: 90ml eau de parfum, a 10ml spray and a 75ml body lotion. Orange blossom and ylang-ylang, then jasmine and tuberose, over patchouli, amber and musk.</li>
<li><strong>[[paradiso|Roberto Cavalli Paradiso Assoluto]]</strong>: wisteria, pink pepper and citrus, then wild jasmine, red lily and passionfruit, over vanilla, sandalwood and patchouli.</li>
<li><strong>[[nomade|Chloé Nomade Gift Set]]</strong>: a 75ml eau de parfum and a 20ml travel spray. Mirabelle plum, freesia and oakmoss.</li>
</ul>

<h2>Sweet and gourmand</h2>
<ul>
<li><strong>[[devotion|Dolce &amp; Gabbana Devotion Gift Set]]</strong>: 50ml eau de parfum with a 10ml travel spray. Candied citrus and orange blossom over Madagascar vanilla.</li>
<li><strong>[[kosmala|Thomas Kosmala No. 10 Desire du Coeur]]</strong>: its name means the heart's desire. Vanilla absolute and blackcurrant, then peach, rose, coconut and jasmine, over patchouli and amber.</li>
<li><strong>[[yara|Lattafa Yara Candy]]</strong>: green mandarin and blackcurrant, a strawberry candy and gardenia heart, over vanilla syrup, musk and amber. Playful and sweet.</li>
<li><strong>[[angel|Mugler Angel Elixir]]</strong>: pink pepper, then ylang-ylang, orange blossom, jasmine and sandalwood, over Bourbon vanilla and amber. Our <a href="/blogs/journal/mugler-perfume-guide">Mugler perfume guide</a> compares it with Angel and Alien.</li>
</ul>

<h2>Warm and sensual</h2>
<ul>
<li><strong>[[musc|Narciso Rodriguez Musc Noir For Her]]</strong>: plum, then musk and heliotrope, over suede. Soft and close to the skin. Our <a href="/blogs/journal/narciso-rodriguez-perfume-guide">Narciso Rodriguez guide</a> compares the range.</li>
<li><strong>[[satine|Lalique Satine]]</strong>: jasmine, gardenia and heliotrope, then vanilla, tonka bean and pink peppercorn, over patchouli, sandalwood and vetiver.</li>
<li><strong>[[narissa|Maison Alhambra Narissa Ruby]]</strong>: Bulgarian rose and iris, then orange blossom, musk and tuberose, over sandalwood, tonka bean and vanilla.</li>
<li><strong>[[orchid|Tom Ford Black Orchid Parfum]]</strong>: truffle and plum, then rum, ylang-ylang and black orchid, over patchouli. Dark and dramatic, and unisex, so you could share it.</li>
</ul>

<h2>A gift set with something extra</h2>
<p>Gift sets pair the perfume with a travel spray or a body lotion, so they feel generous to open. Beyond the sets above, the [[ruby|Trussardi Ruby Red Gift Set]] pairs a 60ml eau de parfum (fruity citrus, rose and jasmine over amber and vanilla) with a 125ml body emulsion. For a small extra, the [[euphoria|Calvin Klein My Euphoria 10ml]] spray fits in a handbag. More boxed sets are in <a href="/collections/perfume-gift-sets-for-her">perfume gift sets for her</a> and our <a href="/blogs/journal/best-perfume-gift-sets-uk-2026">perfume gift sets guide</a>.</p>

<h2>Good to know</h2>
<ul>
<li><strong>Order in good time.</strong> Orders before 1pm on a working day usually ship the same or next working day; choose Standard (3 to 4 business days), Two-day or Next-day delivery at checkout. Our <a href="/pages/shipping">delivery page</a> has the details.</li>
<li><strong>Every bottle is 100% authentic</strong> and dispatched from the UK, with free UK delivery over £40.</li>
<li><strong>Buying for him as well?</strong> Read our <a href="/blogs/journal/valentines-day-aftershave-for-him">Valentine's Day aftershave for him</a> guide.</li>
</ul>
<p>Browse every <a href="/collections/perfume-for-women">perfume for women</a>, or our <a href="/blogs/journal/womens-perfume-under-50">women's perfume under £50 guide</a> for more ideas.</p>""",
    "faq": [
        ["What is a good Valentine's Day perfume for her?", "Choose the mood she already wears: a rose or white floral such as Lalique Perles or Gucci Bloom, a sweet vanilla scent such as Dolce & Gabbana Devotion, or a soft musky one such as Narciso Rodriguez Musc Noir For Her."],
        ["What if I don't know her perfume?", "A gift set with a travel spray, or a 10ml spray such as Calvin Klein My Euphoria, is a low-risk choice. Miniature sets let her try several scents from one house."],
        ["Is a perfume gift set better than a bottle?", "A gift set adds a travel spray or a body lotion to the full bottle, so it is a more generous gift to open. A single bottle is simpler if she already has the scent's lotion."],
        ["How quickly can I get it before Valentine's Day?", "Orders before 1pm on a working day usually ship the same or next working day. Choose Standard, Two-day or Next-day delivery at checkout; UK delivery is free over £40."],
    ],
}
if __name__ == "__main__":
    ALL = json.load(open(sys.argv[1]))
    build(A, ALL, "guide_valentines_for_her_2026-12-16.jsonl")

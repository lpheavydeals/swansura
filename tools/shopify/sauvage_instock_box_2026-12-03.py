"""Add an 'in stock now' box under the intro of the Dior Sauvage guide (user, 3 Dec 2026).

Usage: python3 tools/shopify/sauvage_instock_box_2026-12-03.py <before_body.html>
Writes docs/seo/sauvage_instock_box_2026-12-03.json (id, before, after = undo).
No prices (Journal rule). Stock checked on the storefront 3 Dec 2026.
"""
import json, sys

ART = "gid://shopify/Article/1005468418435"
ANCHOR = "and how to choose.</p>\n"
BOX = (
    '<div style="border:1px solid #E3DACD;border-left:4px solid #1B4D3E;border-radius:12px;'
    'background:#F4F8F6;padding:16px 20px;margin:20px 0">\n'
    '<p><strong>In stock at Swansura now (December 2026)</strong></p>\n'
    '<p>Our <a href="/products/dior-sauvage-eau-de-parfum-100ml-10ml-men-s-gift-set">Dior Sauvage Eau de Parfum gift set</a> '
    'and the <a href="/products/dior-iconics-mini-perfume-discovery-set-5-x-5ml">Dior Iconics mini set</a> (with Sauvage EDT) '
    'are sold out at the moment: tap <em>Notify me when back</em> on either page and we will email you. '
    'Fresh, aromatic men\'s scents you can order today:</p>\n'
    '<ul>\n'
    '<li><a href="/products/versace-eros-eau-de-toilette-200ml">Versace Eros Eau de Toilette 200ml</a>: lemon, mandarin, mint and candied apple.</li>\n'
    '<li><a href="/products/paco-rabanne-invictus-eau-de-toilette-200ml">Paco Rabanne Invictus Eau de Toilette 200ml</a>: sea notes, grapefruit and mandarin.</li>\n'
    '<li><a href="/products/calvin-klein-eternity-for-men-eau-de-toilette-100ml-men-s-fresh-aromatic-fragrance">Calvin Klein Eternity for Men</a>: mandarin, lavender and bergamot over sandalwood.</li>\n'
    '<li><a href="/products/al-haramain-amber-oud-carbon-edition-eau-de-parfum-men-s-fresh-woody-fragrance">Al Haramain Amber Oud Carbon Edition</a>: lavender, rosemary and bergamot over vetiver and amber.</li>\n'
    '<li><a href="/products/armaf-hunter-eau-de-parfum-100ml-men-s-fresh-woody-aromatic-fragrance">Armaf Hunter</a>: grapefruit, mandarin, rosemary and cardamom.</li>\n'
    '<li>Want to try several first? The <a href="/products/paco-rabanne-mens-miniature-set-phantom-invictus-1-million-elixir-1-million-4-x-5ml">Paco Rabanne men\'s miniature set</a> holds Invictus, Phantom, 1 Million and 1 Million Elixir.</li>\n'
    '</ul>\n'
    '</div>\n'
)

before = open(sys.argv[1], encoding="utf-8").read()
assert before.count(ANCHOR) == 1, "anchor not unique"
after = before.replace(ANCHOR, ANCHOR + BOX)
json.dump({"id": ART, "before": before, "after": after},
          open("docs/seo/sauvage_instock_box_2026-12-03.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(before), len(after))

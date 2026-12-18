"""Build custom.guides (JSON list of up to 3 Journal article handles) for every product a published guide features or links.

Usage: python3 tools/shopify/product_guides_2026-12-18.py <dir with art/<handle>.html> <dir with pj*.json> <out.json> [batch_dir]
  art/<handle>.html = the live article pages (from sitemap_articles_1.xml); pj*.json = storefront /products.json pages.
Score per product + article: in 'Shop the story' (.astory) +3, linked in the body +2 (+0.5 per extra link, max 1.5),
product brand's first word in the article title +2. Best 3 kept, best first. Products in no article get nothing.
Writes <out.json> {generated, guides:{handle:[article handles]}, ids:{handle:product id}, titles:{article:title}}
and, with batch_dir, metafieldsSet variable files of 125 inputs (5 aliases x 25) for the connector.
Theme: snippets/sw-p-guides.liquid looks each handle up in blog 'journal' and shows it only while published.
"""
import collections, glob, html, json, os, re, sys, datetime

def main(artdir, pjdir, out, bdir=None):
    prods = {}
    for f in sorted(glob.glob(os.path.join(pjdir, 'pj*.json'))):
        for p in json.load(open(f))['products']:
            prods[p['handle']] = p
    arts = {}
    for f in glob.glob(os.path.join(artdir, 'art', '*.html')):
        h = os.path.basename(f)[:-5]
        s = open(f, encoding='utf-8').read()
        m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        a = s.find('<article class="abody')
        if not m or a < 0:
            continue
        reg = s[a:s.find('Keep reading', a)]
        st = reg.find('class="astory')
        story = reg[st:reg.find('abody', st + 10)] if st >= 0 else ''
        body = reg.replace(story, '') if story else reg
        arts[h] = {'title': html.unescape(m.group(1)).strip(),
                   'story': set(re.findall(r'href="/products/([a-z0-9\-]+)', story)),
                   'body': collections.Counter(re.findall(r'href="/products/([a-z0-9\-]+)', body))}
    score = collections.defaultdict(dict)
    for ah, a in arts.items():
        for ph in set(a['story']) | set(a['body']):
            if ph not in prods:
                continue
            n = a['body'][ph]
            sc = (3 if ph in a['story'] else 0) + (2 if n else 0) + min(n, 3) * 0.5
            if prods[ph]['vendor'].lower().split()[0] in a['title'].lower():
                sc += 2
            score[ph][ah] = sc
    guides = {ph: [a for a, _ in sorted(d.items(), key=lambda x: (-x[1], x[0]))[:3]] for ph, d in score.items()}
    rec = {'generated': datetime.date.today().isoformat(), 'articles': len(arts), 'guides': guides,
           'ids': {h: prods[h]['id'] for h in guides}, 'titles': {k: v['title'] for k, v in arts.items()}}
    json.dump(rec, open(out, 'w'), indent=1, ensure_ascii=False)
    print(len(arts), 'articles;', len(guides), 'products with guides')
    if bdir:
        os.makedirs(bdir, exist_ok=True)
        items = [{'ownerId': f'gid://shopify/Product/{rec["ids"][h]}', 'namespace': 'custom', 'key': 'guides',
                  'type': 'json', 'value': json.dumps(g, separators=(',', ':'))} for h, g in sorted(guides.items())]
        for i in range(0, len(items), 125):
            chunk = items[i:i + 125]
            v = {f'm{j}': chunk[j * 25:(j + 1) * 25] for j in range(5) if chunk[j * 25:(j + 1) * 25]}
            json.dump(v, open(os.path.join(bdir, f'b{i // 125:02d}.json'), 'w'), separators=(',', ':'))
        print('batches', (len(items) + 124) // 125)

if __name__ == '__main__':
    main(*sys.argv[1:])

"""Add 'Valentine's Day gifts' (/collections/valentines-day-gifts) to the Gifts & Sets
menus: sw-main 'By price & occasion' (first item) and sw-drawer 'By recipient & price'
(after Skincare gift sets). The menus below are the live state read from Admin on
16 Dec 2026 (all items type HTTP, ids kept). Writes docs/seo/valentines_menu_2026-12-16.json
with before (= undo) and after menuUpdate inputs."""
import json
P = 'gid://shopify/MenuItem/'
def it(i, t, u, kids=None):
    d = {'id': P + str(i), 'title': t, 'url': u, 'type': 'HTTP'}
    if kids is not None: d['items'] = kids
    return d
R = '/pages/rituals'
SC = '/collections/sets-combos'
main = [
 it(834005434755,'Skincare','/collections/skincare',[
  it(834005467523,'By type','/collections/skincare',[it(834005500291,'Serums','/collections/serum'),it(834005533059,'Moisturisers','/collections/moisturizers-gels'),it(834005565827,'Masks','/collections/face-mask-pack'),it(834005598595,'Toners','/collections/toner'),it(834005631363,'Cleansers','/collections/cleanser'),it(834005664131,'Kits & routines','/collections/skincare-tools-kits'),it(834005696899,'Sun care','/collections/sunscreen'),it(834005729667,'Lip care','/collections/lip-balm')]),
  it(834005762435,'By concern','/collections/skincare',[it(834005795203,'Acne & oil control','/collections/concern-acne'),it(834005827971,'Glow & even tone','/collections/concern-glow'),it(834005860739,'Deep hydration','/collections/concern-hydration'),it(834005893507,'Lip care','/collections/concern-lips'),it(834005926275,'Sun care','/collections/concern-sun')]),
  it(834005959043,'Most searched','/collections/skincare',[it(834005991811,'Moisturiser for dry skin','/collections/moisturiser-for-dry-skin'),it(834006024579,'Face wash for oily skin','/collections/face-wash-for-oily-skin'),it(834006057347,'Face wash for dry skin','/collections/face-wash-for-dry-skin'),it(834006090115,'Toner for dry skin','/collections/toner-for-dry-skin'),it(834006122883,'Lip balm for dry lips','/collections/lip-balm-for-dry-lips'),it(834006155651,'Natural sunscreen','/collections/natural-sunscreen')]),
  it(834006188419,'Brands','/collections/skincare',[it(834006221187,'Deyga','/collections/deyga'),it(834006253955,'Vilvah','/collections/vilvah'),it(834006286723,'Highborn London','/collections/highborn-london'),it(834006319491,'Swansura Selection','/collections/swansura-selection'),it(834006352259,'Shiseido','/collections/shiseido'),it(834006385027,'Coach','/collections/coach')])]),
 it(834006417795,'Haircare','/collections/haircare',[
  it(834006450563,'By type','/collections/haircare',[it(834006483331,'Hair oil','/collections/hair-oil'),it(834006516099,'Kits & routines','/collections/haircare-tools-kits'),it(834006548867,'Shampoo','/collections/shampoo'),it(834006581635,'Moisturisers','/collections/hair-styling-products'),it(834006614403,'Serums','/collections/hair-serum-for-frizzy-hair'),it(834006647171,'Masks','/collections/hair-mask'),it(834006679939,'Conditioner','/collections/conditioner')]),
  it(834006712707,'By concern','/collections/haircare',[it(834006745475,'Hair fall','/collections/concern-hairfall'),it(834006778243,'Dandruff','/collections/concern-dandruff'),it(834006811011,'Deep hydration','/collections/concern-hydration')]),
  it(834006843779,'Most searched','/collections/haircare',[it(834006876547,'Hair oil for dry hair','/collections/hair-oil-for-dry-hair'),it(834006909315,'Hair mask for dry hair','/collections/hair-mask-for-dry-hair'),it(834006942083,'Shampoo for dandruff','/collections/shampoo-for-dandruff'),it(834006974851,'Hair serum for frizzy hair','/collections/hair-serum-for-frizzy-hair'),it(834007007619,'Hair growth oil','/collections/hair-growth-oil'),it(834007040387,'Shampoo for hair loss','/collections/shampoo-for-hair-loss')]),
  it(834007073155,'Brands','/collections/haircare',[it(834007105923,'Deyga','/collections/deyga'),it(834007138691,'Vilvah','/collections/vilvah')])]),
 it(834007171459,'Bath & Body','/collections/bodycare',[]),
 it(834007204227,'Fragrance','/collections/fragrance',[
  it(834007236995,'For','/collections/fragrance',[it(834007269763,'For her','/collections/perfume-for-women'),it(834007302531,'For him','/collections/perfume-for-men'),it(834007335299,'Unisex','/collections/unisex-perfume'),it(834007368067,'Minis & sets','/collections/perfume-gift-sets')]),
  it(834007400835,'Scent family','/collections/fragrance',[it(834007433603,'Oud','/collections/scent-oud'),it(834007466371,'Amber','/collections/scent-amber'),it(834007499139,'Floral','/collections/scent-floral'),it(834007531907,'Woody','/collections/scent-woody'),it(834007564675,'Fresh','/collections/scent-fresh')]),
  it(834007597443,'Houses','/collections/fragrance',[it(834007630211,'anatomē','/collections/anatome'),it(834007662979,'Tiziana Terenzi','/collections/tiziana-terenzi'),it(834007695747,'Hemel','/collections/hemel'),it(834007728515,'Fumeri','/collections/fumeri'),it(834007761283,'Al Haramain','/collections/al-haramain'),it(834007794051,"Signature D'orient",'/collections/signature-dorient'),it(834007826819,'Gucci','/collections/gucci'),it(834007859587,'Jo Milano','/collections/jo-milano'),it(834007892355,'Dunhill','/collections/dunhill'),it(834007925123,'Dolce & Gabbana','/collections/dolce-gabbana'),it(835258777987,'Lattafa','/collections/lattafa'),it(835258810755,'Guess','/collections/guess'),it(834007957891,'All brands A–Z','/collections')])]),
 it(834007990659,'Routines',R,[
  it(834008023427,'Skincare routines',R,[it(834008056195,'Clear Skin Routine',R),it(834008088963,'Vitamin C Glow Routine',R),it(834008121731,'Deep Hydration Routine',R),it(834008154499,'Milk Glow Routine',R),it(834008187267,'Sensitive Skin Routine',R),it(834008220035,'Mature Skin Routine',R)]),
  it(834008252803,'Hair routines',R,[it(834008285571,'Hair Care Routine',R),it(834008318339,'Smooth & Shine Routine',R),it(834008351107,'Calm Scalp Duo',R)]),
  it(834008383875,'Body & bath',R,[it(834008416643,'Body Polish Ritual',R),it(834008449411,'Foot Spa at Home',R),it(834008482179,'Sleep Ritual',R),it(834008514947,'Lip Wardrobe',R)])]),
 it(834008547715,'Gifts & Sets',SC,[
  it(834008580483,'Christmas 2026',SC,[it(834008613251,'Advent calendars','/pages/advent'),it(834008646019,'Skin Studio Advent','/pages/advent#skin'),it(834008678787,'Scent Studio Advent','/pages/advent#scent'),it(834008711555,'Stocking fillers','/collections/stocking-fillers'),it(835559817603,'Christmas gifts','/collections/christmas-gifts'),it(835559850371,'Black Friday','/collections/black-friday')]),
  it(834008744323,'By recipient',SC,[it(834008777091,'Gifts for her','/collections/gifts-for-her'),it(834008809859,'Gifts for him','/collections/gifts-for-him'),it(835559883139,'Perfume gift sets for her','/collections/perfume-gift-sets-for-her'),it(835559915907,'Aftershave gift sets for him','/collections/aftershave-gift-sets-for-him'),it(835559948675,'Skincare gift sets','/collections/skincare-gift-sets'),it(834008842627,'Perfume gift sets','/collections/perfume-gift-sets'),it(834008875395,'All gift sets',SC)]),
  it(834008908163,'By price & occasion',SC,[it(834008940931,'Under £25','/collections/gifts-under-25'),it(835559981443,'Under £50','/collections/gifts-under-50'),it(834008973699,'£25 to £50','/collections/gifts-25-to-50'),it(834009006467,'Over £50','/collections/gifts-over-50'),it(834009039235,'Diwali gifts','/collections/diwali-gifts'),it(834009072003,'Ramadan & Eid gifts','/collections/ramadan-eid-gifts')])]),
 it(834009104771,'Advent','/pages/advent',[]),
 it(834009137539,'Brands','/collections',[
  it(834009170307,'Skin Studio','/collections',[it(834009203075,'Deyga · Official partner','/collections/deyga'),it(834009235843,'Vilvah · Official partner','/collections/vilvah'),it(834009268611,'Highborn London','/collections/highborn-london'),it(834009301379,'Swansura Selection','/collections/swansura-selection'),it(834009334147,'Shiseido','/collections/shiseido'),it(834009366915,'Coach','/collections/coach')]),
  it(834009399683,'Scent Studio','/collections',[it(834009432451,'anatomē','/collections/anatome'),it(834009465219,'Tiziana Terenzi','/collections/tiziana-terenzi'),it(834009497987,'Hemel','/collections/hemel'),it(834009530755,'Fumeri','/collections/fumeri'),it(834009563523,'Al Haramain','/collections/al-haramain'),it(834009596291,"Signature D'orient",'/collections/signature-dorient'),it(834009629059,'Gucci','/collections/gucci'),it(834009661827,'Jo Milano','/collections/jo-milano'),it(834009694595,'Dunhill','/collections/dunhill'),it(834009727363,'Dolce & Gabbana','/collections/dolce-gabbana')]),
  it(834009760131,'More houses','/collections',[it(834009792899,'Bentley','/collections/bentley'),it(834009825667,'The Woods Collection','/collections/the-woods-collection'),it(834009858435,'Calvin Klein','/collections/calvin-klein'),it(834009891203,'Elie Saab','/collections/elie-saab'),it(834009923971,'Acqua di Parma','/collections/acqua-di-parma'),it(834009956739,'Korloff','/collections/korloff'),it(834009989507,'Guerlain','/collections/guerlain'),it(834010022275,'Bvlgari','/collections/bvlgari'),it(835258843523,'Guess','/collections/guess'),it(835258876291,'Franck Olivier','/collections/franck-olivier'),it(834010120579,'All brands A–Z','/collections')]),
  it(835258909059,'Arabian houses','/collections/arabian-perfume',[it(835258941827,'Lattafa','/collections/lattafa'),it(835258974595,'Armaf','/collections/armaf'),it(835259007363,'Afnan','/collections/afnan'),it(835259040131,'Maison Alhambra','/collections/maison-alhambra'),it(835259072899,'Swiss Arabian','/collections/swiss-arabian'),it(835259105667,'Rasasi','/collections/rasasi'),it(835259138435,'Arabiyat Prestige','/collections/arabiyat-prestige')])]),
 it(834010153347,'Shop all','/collections/all',[]),
 it(834010186115,'Journal','/blogs/journal',[])]
drawer = [
 it(834003730819,'Skincare','/collections/skincare',[
  it(834003763587,'By concern','/collections/skincare',[it(834003796355,'Acne & oil control','/collections/concern-acne'),it(834003829123,'Glow & even tone','/collections/concern-glow'),it(834003861891,'Deep hydration','/collections/concern-hydration'),it(834003894659,'Lip care','/collections/concern-lips'),it(834003927427,'Sun care','/collections/concern-sun')]),
  it(834003960195,'Most searched','/collections/skincare',[it(834003992963,'Moisturiser for dry skin','/collections/moisturiser-for-dry-skin'),it(834004025731,'Face wash for oily skin','/collections/face-wash-for-oily-skin'),it(834004058499,'Face wash for dry skin','/collections/face-wash-for-dry-skin'),it(834004091267,'Natural sunscreen','/collections/natural-sunscreen')])]),
 it(834004124035,'Haircare','/collections/haircare',[
  it(834004156803,'By concern','/collections/haircare',[it(834004189571,'Hair fall','/collections/concern-hairfall'),it(834004222339,'Dandruff','/collections/concern-dandruff')]),
  it(834004255107,'Most searched','/collections/haircare',[it(834004287875,'Hair oil for dry hair','/collections/hair-oil-for-dry-hair'),it(834004320643,'Hair growth oil','/collections/hair-growth-oil'),it(834004353411,'Shampoo for dandruff','/collections/shampoo-for-dandruff'),it(834004386179,'Shampoo for hair loss','/collections/shampoo-for-hair-loss')])]),
 it(834004418947,'Bath & Body','/collections/bodycare',[]),
 it(834004451715,'Fragrance','/collections/fragrance',[
  it(834004484483,'Scent family','/collections/fragrance',[it(834004517251,'Oud','/collections/scent-oud'),it(834004550019,'Amber','/collections/scent-amber'),it(834004582787,'Floral','/collections/scent-floral'),it(834004615555,'Woody','/collections/scent-woody'),it(834004648323,'Fresh','/collections/scent-fresh')]),
  it(834004681091,'Houses','/collections/fragrance',[it(834004713859,'anatomē','/collections/anatome'),it(834004746627,'Tiziana Terenzi','/collections/tiziana-terenzi'),it(834004779395,'Hemel','/collections/hemel'),it(834004812163,'Fumeri','/collections/fumeri'),it(834004844931,'Al Haramain','/collections/al-haramain'),it(834004877699,"Signature D'orient",'/collections/signature-dorient'),it(835257500035,'Lattafa','/collections/lattafa'),it(835257532803,'Armaf','/collections/armaf')])]),
 it(834004910467,'Routines',R,[]),
 it(834004943235,'Offers','/pages/offers',[]),
 it(834004976003,'Gifts & Sets',SC,[
  it(834005008771,'Christmas 2026',SC,[it(834005041539,'Advent calendars','/pages/advent'),it(834005074307,'Stocking fillers','/collections/stocking-fillers'),it(835559555459,'Christmas gifts','/collections/christmas-gifts'),it(835559588227,'Black Friday','/collections/black-friday')]),
  it(834005107075,'By recipient & price',SC,[it(834005139843,'Gifts for her','/collections/gifts-for-her'),it(834005172611,'Gifts for him','/collections/gifts-for-him'),it(835559620995,'Perfume gift sets for her','/collections/perfume-gift-sets-for-her'),it(835559653763,'Aftershave gift sets for him','/collections/aftershave-gift-sets-for-him'),it(835559686531,'Skincare gift sets','/collections/skincare-gift-sets'),it(834005205379,'Gifts under £25','/collections/gifts-under-25'),it(835559719299,'Gifts under £50','/collections/gifts-under-50'),it(834005238147,'Gifts £25 to £50','/collections/gifts-25-to-50')])]),
 it(834005270915,'Advent calendars','/pages/advent',[]),
 it(834005303683,'Brands A–Z','/collections',[]),
 it(834005336451,'Journal','/blogs/journal',[])]
import copy
V = {'title': "Valentine's Day gifts", 'url': '/collections/valentines-day-gifts', 'type': 'HTTP'}
m2 = copy.deepcopy(main); d2 = copy.deepcopy(drawer)
gm = [x for x in m2 if x['title'] == 'Gifts & Sets'][0]
[x for x in gm['items'] if x['title'] == 'By price & occasion'][0]['items'].insert(0, dict(V))
gd = [x for x in d2 if x['title'] == 'Gifts & Sets'][0]
col = [x for x in gd['items'] if x['title'] == 'By recipient & price'][0]['items']
i = [n for n, x in enumerate(col) if x['title'] == 'Skincare gift sets'][0]
col.insert(i + 1, dict(V))
def count(items): return sum(1 + count(x.get('items', [])) for x in items)
print('sw-main', count(main), '->', count(m2), '| sw-drawer', count(drawer), '->', count(d2))
out = {'sw-main': {'id': 'gid://shopify/Menu/333156680067', 'title': 'Swansura main menu', 'before': main, 'after': m2},
       'sw-drawer': {'id': 'gid://shopify/Menu/333160219011', 'title': 'sw-drawer', 'before': drawer, 'after': d2}}
json.dump(out, open('docs/seo/valentines_menu_2026-12-16.json', 'w'), ensure_ascii=False, indent=1)

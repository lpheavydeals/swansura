# 6 Dec 2026 (user: 'Yes, go ahead'): one Vilvah-only Sales campaign, £25/day, all PAUSED.
# Broad UK, all genders, Advantage+ audience with a hard minimum age of 21 and a 22-55 suggestion,
# PURCHASE on the pixel, same placements as the Vilvah ad set (no FB Marketplace / Reels).
# 4 plain single-video kit ads (kits carry the margin), direct product links, no skin claims.
# Stop rules agreed: pause at £85 spent with 0 add-to-bags, or £175 with 0 purchases; no edits for 7 days.
import json,subprocess,os
G='https://graph.facebook.com/v23.0';ACT='act_1614052623400872'
F=os.path.dirname(os.path.abspath(__file__))+'/vilvah_kits_25_2026-12-06.json'
out=json.load(open(F)) if os.path.exists(F) else {}
def save(): json.dump(out,open(F,'w'),indent=1)
def call(method,path,**kw):
    a=['curl','-sg','-X',method,f'{G}/{path}']
    for k,v in kw.items(): a+=['--data-urlencode',f'{k}={v if isinstance(v,str) else json.dumps(v)}']
    r=json.JSONDecoder().raw_decode(subprocess.run(a,capture_output=True,text=True).stdout)[0];print(path,r);return r
S='https://www.swansura.com/products/'
P='Official UK partner of Vilvah · Free UK delivery over £40.'
U="\n\nNext-day UK delivery, no customs or import fees, VAT included. Extra 10% off Vilvah with code VD10.\n\n"+P
ADS=[('990666766968753','Vilvah AM PM Serum Kit | Creator | £25 test',S+'vilvah-am-pm-serum-kit',
      "Vilvah's AM PM Serum Kit, shipped from our UK stock 🌿 Milk Drops serum for the morning, Better Ageing Serum for the evening."+U),
     ('1883744626141972','Vilvah Face Brightening Kit | Creator | £25 test',
      S+'vilvah-face-brightening-kit-milk-powder-face-wash-milk-drops-brightening-serum-duo-milky-cleanse-radiance-boost-evens-skin-tone-fades-dark-spots',
      "Vilvah's Face Brightening Kit, shipped from our UK stock ✨ Milk Powder Face Wash, then a few drops of Milk Drops serum."+U),
     ('1597880338307876','Vilvah Milk Face Kit | Video | £25 test',
      S+'vilvah-milk-face-kit-milk-mud-mask-milk-drops-brightening-serum-de-tans-brightens-clears-skin-oatmilk-saffron-rice-milk-extracts',
      "Vilvah's Milk Face Kit, shipped from our UK stock 🥛 Milk Mud Mask once or twice a week, Milk Drops serum every day."+U),
     ('41021691504084746','Vilvah Face Lift Kit | Video | £25 test',S+'vilvah-face-lift-kit',
      "Vilvah's Face Lift Kit, shipped from our UK stock 🌿 Ultra Moisturising Cream for the face, Under Eye Cream for the eye area."+U)]
ADS+=[('1490945759637105','Vilvah AM PM Serum Kit | Creator 2 | £25 test',ADS[0][2],ADS[0][3]),
      ('1643892144100116','Vilvah Face Brightening Kit | Creator 2 | £25 test',ADS[1][2],ADS[1][3])]  # user, 6 Dec: add these two
if 'campaign' not in out:
    out['campaign']=call('POST',f'{ACT}/campaigns',name='SW | Sales | Vilvah Kits | UK',objective='OUTCOME_SALES',status='PAUSED',
        special_ad_categories=[],is_adset_budget_sharing_enabled='false')['id'];save()
if 'adset' not in out:
    T={'geo_locations':{'countries':['GB'],'location_types':['home','recent']},'age_min':21,'age_max':65,'age_range':[22,55],
       'targeting_automation':{'advantage_audience':1},'publisher_platforms':['facebook','instagram'],
       'facebook_positions':['feed','story','profile_feed'],
       'instagram_positions':['stream','story','reels','explore_home','profile_feed'],'device_platforms':['mobile','desktop']}
    r=call('POST',f'{ACT}/adsets',name='Vilvah kits | Adv+ UK 21+ all genders | Purchase',campaign_id=out['campaign'],status='PAUSED',
        daily_budget='2500',billing_event='IMPRESSIONS',optimization_goal='OFFSITE_CONVERSIONS',bid_strategy='LOWEST_COST_WITHOUT_CAP',
        promoted_object={'pixel_id':'1593636862064099','custom_event_type':'PURCHASE'},
        attribution_spec=[{'event_type':'CLICK_THROUGH','window_days':7},{'event_type':'VIEW_THROUGH','window_days':1}],targeting=T)
    if 'id' not in r: raise SystemExit
    out['adset']=r['id'];save()
for vid,nm,link,body in ADS:
    o=out.setdefault(vid,{'name':nm,'link':link})
    if 'thumb' not in o:
        th=call('GET',f'{vid}/thumbnails?fields=uri,is_preferred')['data']
        o['thumb']=(next((t for t in th if t.get('is_preferred')),th[0]))['uri'];save()
    if 'creative' not in o:
        vd={"video_id":vid,"image_url":o['thumb'],"message":body,"title":"Next-day UK delivery. UK's Official Partner",
            "link_description":"Extra 10% off Vilvah with code VD10",
            "call_to_action":{"type":"SHOP_NOW","value":{"link":link,"link_caption":"swansura.com"}}}
        c=call('POST',f'{ACT}/adcreatives',name=f'SW Vilvah £25 | {nm} | 6 Dec',
            object_story_spec={"page_id":"788176181050418","instagram_user_id":"17841477741370196","video_data":vd},
            url_tags='utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_content={{ad.name}}')
        if 'id' not in c: continue
        o['creative']=c['id'];save()
    if 'ad' not in o:
        a=call('POST',f'{ACT}/ads',name=nm,adset_id=out['adset'],creative={"creative_id":o['creative']},status='PAUSED',
            tracking_specs=[{"action.type":["offsite_conversion"],"fb_pixel":["1593636862064099"]}])
        if 'id' not in a: continue
        o['ad']=a['id'];save()

# 13 Dec 2026 (user: client says the Paco Rabanne Men's + Women's miniature sets are this month's best sellers; 'run 2 ads redirecting to this exact link').
# New campaign + ad set (£8/day, PURCHASE) + 2 plain single-image link ads (4:5), ALL PAUSED. Images: docs/ads/paco_minis_2026-12-13/ (build.js).
import json,subprocess,os
G='https://graph.facebook.com/v23.0';ACT='act_1614052623400872';PIX='1593636862064099'
H=os.path.dirname(os.path.abspath(__file__));F=H+'/paco_minis_2026-12-13.json';IMGD=H+'/../paco_minis_2026-12-13/'
out=json.load(open(F)) if os.path.exists(F) else {}
def save(): json.dump(out,open(F,'w'),indent=1)
def call(m,path,**kw):
    a=['curl','-sg','-X',m,f'{G}/{path}']
    for k,v in kw.items(): a+=['--form-string',f'{k}='+(v if isinstance(v,str) else json.dumps(v))]
    r=subprocess.run(a,capture_output=True,text=True).stdout;print(path,r[:300]);return json.loads(r)
UTM='utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_content={{ad.name}}'
ADS=[('mens',"Paco Rabanne Men's Miniature Set | Image | Christmas",
 'https://www.swansura.com/products/paco-rabanne-mens-miniature-set-phantom-invictus-1-million-elixir-1-million-4-x-5ml',
 "A Paco Rabanne gift for him, sorted. 🎁\n\nThe Men's Miniature Set: Phantom, Invictus, 1 Million Elixir and 1 Million, 4 x 5ml in the silver Rabanne gift box.\n\n✔ In UK stock, dispatched from the UK\n✔ Free standard UK delivery, next-day delivery available\n✔ 100% authentic, VAT included\n\n£46.99 at Swansura.",
 "Paco Rabanne Men's Miniature Set · £46.99","In UK stock · Free UK delivery"),
 ('womens',"Paco Rabanne Women's Miniature Set | Image | Christmas",
 'https://www.swansura.com/products/paco-rabanne-womens-miniature-set-lady-million-olympea-fame-5ml-6ml-4ml-4ml',
 "A Paco Rabanne gift for her, sorted. 🎁\n\nThe Women's Miniature Set: Lady Million, Olympéa, Fame and Fame Parfum, four minis in the gold Rabanne gift box.\n\n✔ In UK stock, dispatched from the UK\n✔ Free standard UK delivery, next-day delivery available\n✔ 100% authentic, VAT included\n\n£47.99 at Swansura.",
 "Paco Rabanne Women's Miniature Set · £47.99","In UK stock · Free UK delivery")]
if 'campaign' not in out:
    out['campaign']=call('POST',f'{ACT}/campaigns',name='SW | Sales | Paco Mini Sets | UK',objective='OUTCOME_SALES',status='PAUSED',
        special_ad_categories=[],is_adset_budget_sharing_enabled='false')['id'];save()
if 'adset' not in out:
    T={'geo_locations':{'countries':['GB'],'location_types':['home','recent']},'age_min':21,'age_max':65,
       'targeting_automation':{'advantage_audience':1},'publisher_platforms':['facebook','instagram'],
       'facebook_positions':['feed','story','profile_feed'],'instagram_positions':['stream','story','reels','explore_home','profile_feed'],
       'device_platforms':['mobile','desktop']}
    r=call('POST',f'{ACT}/adsets',name='Paco mini sets | Adv+ UK 21+ | Purchase',campaign_id=out['campaign'],status='PAUSED',
        daily_budget='800',billing_event='IMPRESSIONS',optimization_goal='OFFSITE_CONVERSIONS',bid_strategy='LOWEST_COST_WITHOUT_CAP',
        promoted_object={'pixel_id':PIX,'custom_event_type':'PURCHASE'},
        attribution_spec=[{'event_type':'CLICK_THROUGH','window_days':7},{'event_type':'VIEW_THROUGH','window_days':1}],targeting=T)
    if 'id' not in r: raise SystemExit
    out['adset']=r['id'];save()
for k,nm,link,body,title,desc in ADS:
    o=out.setdefault(k,{'name':nm,'link':link})
    if 'hash' not in o:
        r=subprocess.run(['curl','-s','-X','POST',f'{G}/{ACT}/adimages','-F',f'filename=@{IMGD}Paco_{k}_minis_4x5.jpg'],capture_output=True,text=True).stdout
        print(r[:200]);o['hash']=list(json.loads(r)['images'].values())[0]['hash'];save()
    if 'creative' not in o:
        ld={"link":link,"message":body,"name":title,"description":desc,"image_hash":o['hash'],
            "call_to_action":{"type":"SHOP_NOW","value":{"link":link}}}
        c=call('POST',f'{ACT}/adcreatives',name=f'SW Paco minis | {nm} | 13 Dec',
            object_story_spec={"page_id":"788176181050418","instagram_user_id":"17841477741370196","link_data":ld},url_tags=UTM)
        if 'id' not in c: continue
        o['creative']=c['id'];save()
    if 'ad' not in o:
        a=call('POST',f'{ACT}/ads',name=nm,adset_id=out['adset'],creative={"creative_id":o['creative']},status='PAUSED',
            tracking_specs=[{"action.type":["offsite_conversion"],"fb_pixel":[PIX]}])
        if 'id' in a: o['ad']=a['id'];save()

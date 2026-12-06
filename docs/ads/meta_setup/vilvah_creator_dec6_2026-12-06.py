# 6 Dec 2026 (user: 'can we add these vilvah creatives as well along with their relevant product'): 2 of the 5 Drive reels,
# cut in docs/ads/creator_cuts_2026-12-06/build.py, as plain single-video ads, PAUSED, in the live Vilvah kits ad set
# 120249705230300240. Not used: 2 Milk Drops reels (melasma/hyperpigmentation, 'proven to repair', dermatologist + pregnancy
# safety claims spoken throughout) and the Hair Growth Serum reel (not stocked, India prices/clinical claims).
import json,subprocess,os,time
G='https://graph.facebook.com/v23.0';ACT='act_1614052623400872';ADSET='120249705230300240'
D=os.path.dirname(os.path.abspath(__file__));F=D+'/vilvah_creator_dec6_2026-12-06.json';V=D+'/../creator_cuts_2026-12-06/'
out=json.load(open(F)) if os.path.exists(F) else {}
def save(): json.dump(out,open(F,'w'),indent=1)
def call(method,path,files=None,**kw):
    a=['curl','-sg','-X',method,f'{G}/{path}']
    opt='--form-string' if files else '--data-urlencode'
    for k,v in kw.items(): a+=[opt,f'{k}={v if isinstance(v,str) else json.dumps(v)}']
    for k,v in (files or {}).items(): a+=['-F',f'{k}=@{v}']
    r=json.JSONDecoder().raw_decode(subprocess.run(a,capture_output=True,text=True).stdout)[0];print(path,str(r)[:300]);return r
S='https://www.swansura.com/products/'
P='Official UK partner of Vilvah · Free UK delivery over £40.'
U="\n\nNext-day UK delivery, no customs or import fees, VAT included. Extra 10% off Vilvah with code VD10.\n\n"+P
ADS=[('Vilvah_RoseMilkLipBalm_Creator','Vilvah Rose Milk Lip Balm | Creator | £25 test',S+'vilvah-rose-milk-lip-balm-10g',
      "Vilvah's Rose Milk Lip Balm, shipped from our UK stock 🌹 A rosy tint and a glossy finish, in a squeeze tube for your bag."+U),
     ('Vilvah_GoatMilkHairMask_Creator','Vilvah Goat Milk Hair Mask | Creator | £25 test',
      S+'vilvah-goat-milk-hair-mask-200g-deep-conditioning-treatment-for-frizz-flyaway-control-curl-definition-moisture-repair-mask',
      "Vilvah's Goat Milk Hair Mask, shipped from our UK stock 🥛 Use it three ways: before shampoo, as a rinse-out conditioner, or as a curl cream."+U)]
for key,nm,link,body in ADS:
    o=out.setdefault(key,{'name':nm,'link':link})
    if 'video' not in o:
        r=call('POST',f'{ACT}/advideos',files={'source':V+key+'_9x16.mp4'},name=key)
        if 'id' not in r: continue
        o['video']=r['id'];save()
    for _ in range(40):
        st=call('GET',f"{o['video']}?fields=status")['status']
        if st.get('video_status')=='ready': break
        time.sleep(15)
    if 'thumb' not in o:
        th=call('GET',f"{o['video']}/thumbnails?fields=uri,is_preferred")['data']
        o['thumb']=(next((t for t in th if t.get('is_preferred')),th[0]))['uri'];save()
    if 'creative' not in o:
        vd={"video_id":o['video'],"image_url":o['thumb'],"message":body,"title":"Next-day UK delivery. UK's Official Partner",
            "link_description":"Extra 10% off Vilvah with code VD10",
            "call_to_action":{"type":"SHOP_NOW","value":{"link":link,"link_caption":"swansura.com"}}}
        c=call('POST',f'{ACT}/adcreatives',name=f'SW Vilvah £25 | {nm} | 6 Dec',
            object_story_spec={"page_id":"788176181050418","instagram_user_id":"17841477741370196","video_data":vd},
            url_tags='utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_content={{ad.name}}')
        if 'id' not in c: continue
        o['creative']=c['id'];save()
    if 'ad' not in o:
        a=call('POST',f'{ACT}/ads',name=nm,adset_id=ADSET,creative={"creative_id":o['creative']},status='PAUSED',
            tracking_specs=[{"action.type":["offsite_conversion"],"fb_pixel":["1593636862064099"]}])
        if 'id' not in a: continue
        o['ad']=a['id'];save()

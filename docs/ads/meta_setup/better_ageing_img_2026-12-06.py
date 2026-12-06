# 6 Dec 2026 (user: 'Add that better aging kit image to … the live ad set. Make it live'): plain single-image link ad
# (4:5, object_story_spec link_data; no placement rules, see the USP v5 lesson) in the Vilvah £25 ad set, ACTIVE.
import json,subprocess,os
G='https://graph.facebook.com/v23.0';ACT='act_1614052623400872';ADSET='120249705230300240'
H=os.path.dirname(os.path.abspath(__file__));F=H+'/better_ageing_img_2026-12-06.json'
out=json.load(open(F)) if os.path.exists(F) else {}
def save(): json.dump(out,open(F,'w'),indent=1)
def run(*a):
    r=subprocess.run(list(a),capture_output=True,text=True).stdout;print(r[:300]);return json.JSONDecoder().raw_decode(r)[0]
IMG=H+'/../better_ageing_2026-12-06/Vilvah_BetterAgeingKit_C_4x5.jpg'
LINK='https://www.swansura.com/products/vilvah-better-ageing-kit-face-serum-20-ml-ultra-moisturising-cream-50-g-natural-anti-aging-skincare-for-wrinkles-fine-lines-skin-elasticity'
BODY=("Already love Vilvah? You don't have to wait for a parcel from India anymore. 🌙\n\n"
      "The Better Ageing Kit is in our UK stock now: Better Ageing Serum with bakuchiol, then the Ultra Moisturising Cream with olive squalane.\n\n"
      "✔ Next-day UK delivery available, free standard delivery on this kit\n"
      "✔ VAT included, no customs or import fees at your door\n"
      "✔ £48.99, or £44.09 with code VD10\n\n"
      "Official UK partner of Vilvah.")
NAME='Vilvah Better Ageing Kit | Image UK stock vs India | £25 test'
if 'hash' not in out:
    out['hash']=list(run('curl','-s','-X','POST',f'{G}/{ACT}/adimages','-F',f'filename=@{IMG}')['images'].values())[0]['hash'];save()
if 'creative' not in out:
    ld={"link":LINK,"message":BODY,"name":"Better Ageing Kit · £44.09 with VD10","description":"In UK stock · No customs fees",
        "image_hash":out['hash'],"call_to_action":{"type":"SHOP_NOW","value":{"link":LINK}}}
    c=run('curl','-s','-X','POST',f'{G}/{ACT}/adcreatives','-F',f'name=SW Vilvah £25 | {NAME} | 6 Dec',
          '-F','object_story_spec='+json.dumps({"page_id":"788176181050418","instagram_user_id":"17841477741370196","link_data":ld}),
          '-F','url_tags=utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_content={{ad.name}}')
    out['creative']=c['id'];save()
if 'ad' not in out:
    a=run('curl','-s','-X','POST',f'{G}/{ACT}/ads','-F',f'name={NAME}','-F',f'adset_id={ADSET}','-F','creative='+json.dumps({"creative_id":out['creative']}),
          '-F','status=ACTIVE','-F','tracking_specs='+json.dumps([{"action.type":["offsite_conversion"],"fb_pixel":["1593636862064099"]}]))
    out['ad']=a['id'];save()
out['after']=run('curl','-sg',f"{G}/{out['ad']}?fields=status,effective_status,issues_info,adset{{status,effective_status}}");save()

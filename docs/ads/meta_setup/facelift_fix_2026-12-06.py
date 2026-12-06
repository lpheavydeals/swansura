# 6 Dec 2026 (user: 'Fix the Face Lift video now'): the Face Lift Kit video named shea butter for the Ultra Moisturising
# Cream (its INCI has none). Re-cut with 'olive squalane · goji berry · white lily oil', upload the 4:5 and swap it
# onto the live £25 Vilvah ad with the same copy, link and UTMs. old_creative = undo.
import json,subprocess,os,time
G='https://graph.facebook.com/v23.0';ACT='act_1614052623400872';AD='120249705231690240'
H=os.path.dirname(os.path.abspath(__file__));F=H+'/facelift_fix_2026-12-06.json'
out=json.load(open(F)) if os.path.exists(F) else {}
def save(): json.dump(out,open(F,'w'),indent=1)
def run(*a):
    r=subprocess.run(list(a),capture_output=True,text=True).stdout
    return json.JSONDecoder().raw_decode(r)[0]
V=H+'/../creatives_2026-11-12/Vilvah_FaceLiftKit_4x5.mp4'
if 'old_creative' not in out:
    out['old_creative']=run('curl','-sg',f'{G}/{AD}?fields=creative,status,effective_status')['creative']['id'];save()
old=run('curl','-sg',f"{G}/{out['old_creative']}?fields=object_story_spec,url_tags")
if 'video' not in out:
    out['video']=run('curl','-s','-X','POST',f'{G}/{ACT}/advideos','-F','name=SW Vilvah Face Lift Kit 4x5 fix 6 Dec','-F',f'source=@{V}')['id'];save()
for _ in range(80):
    st=run('curl','-s',f"{G}/{out['video']}?fields=status")['status']['video_status']
    if st=='ready': break
    time.sleep(15)
if 'thumb' not in out:
    th=run('curl','-sg',f"{G}/{out['video']}/thumbnails?fields=uri,is_preferred")['data']
    out['thumb']=next((t for t in th if t.get('is_preferred')),th[0])['uri'];save()
if 'creative' not in out:
    oss=old['object_story_spec'];vd=oss['video_data'];vd['video_id']=out['video'];vd['image_url']=out['thumb'];vd.pop('image_hash',None)
    oss={k:oss[k] for k in ('page_id','instagram_user_id','video_data') if k in oss}
    c=run('curl','-s','-X','POST',f'{G}/{ACT}/adcreatives','-F','name=SW Vilvah £25 | Vilvah Face Lift Kit | Video | fix 6 Dec',
          '-F','object_story_spec='+json.dumps(oss),'-F','url_tags='+old.get('url_tags',''))
    print(c);out['creative']=c['id'];save()
if 'swap' not in out:
    out['swap']=run('curl','-s','-X','POST',f'{G}/{AD}','-F','creative='+json.dumps({"creative_id":out['creative']}));save()
out['after']=run('curl','-sg',f'{G}/{AD}?fields=creative,status,effective_status,issues_info');save()
print(json.dumps(out,indent=1))

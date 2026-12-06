// Style C: 'from UK stock, not from India' comparison ad. node build_c.js
const {chromium}=require('playwright');const fs=require('fs');
const b64=(f,t)=>`data:${t||'image/jpeg'};base64,`+fs.readFileSync(f).toString('base64');
const T=(W,H)=>{const tl=H>1400;const pad=tl?250:0,bot=tl?340:0;const ph=tl?560:500;
return `<html><head><meta charset=utf-8><style>@font-face{font-family:PJS;src:url(pjs.woff2) format('woff2');font-weight:200 800}
*{margin:0;box-sizing:border-box}body{width:${W}px;height:${H}px;font-family:PJS;color:#1F1A17;background:#fff;position:relative;overflow:hidden}
.top{position:absolute;left:0;right:0;top:0;height:${pad+300}px;background:radial-gradient(120% 90% at 20% 10%,#2A6B57,#1B4D3E 45%,#133A2F);border-bottom:3px solid #B5843A}
.eb{position:absolute;left:64px;top:${pad+52}px;font-weight:700;font-size:18px;letter-spacing:.26em;color:#EACB8E}
.h{position:absolute;left:64px;right:64px;top:${pad+92}px;color:#fff;font-weight:800;font-size:66px;line-height:1.05;letter-spacing:-.02em}.h span{color:#EACB8E}
.logo{position:absolute;right:52px;top:${pad+36}px;width:96px;filter:brightness(0) invert(1)}
.ph{position:absolute;left:64px;top:${pad+340}px;width:${ph}px;height:${ph}px;border-radius:24px;overflow:hidden;border:2px solid #E3DACD}.ph img{width:100%;height:100%;object-fit:cover;object-position:52% 60%;transform:scale(1.25)}
.nm{position:absolute;left:64px;top:${pad+360+ph}px;width:${ph}px;font-size:25px;line-height:1.3}.nm b{font-weight:800;color:#1B4D3E;display:block;font-size:30px}
.cmp{position:absolute;left:${64+ph+36}px;right:56px;top:${pad+340}px}
.box{border-radius:18px;padding:22px 24px;margin-bottom:18px}.box h4{font-size:17px;letter-spacing:.2em;text-transform:uppercase;margin-bottom:12px}
.no{background:#F5F2ED;color:#5C4A39}.no h4{color:#8A2F2A}.yes{background:#E4EEE9;border:2px solid #1B4D3E}.yes h4{color:#1B4D3E}
.r{display:flex;gap:12px;font-size:23px;line-height:1.25;margin:8px 0;font-weight:500}.r i{font-style:normal;font-weight:800;width:24px;flex:none}.no i{color:#8A2F2A}.yes i{color:#1B4D3E}.yes .r{font-weight:700;color:#133A2F}
.bar{position:absolute;left:0;right:0;bottom:${bot}px;height:104px;background:linear-gradient(110deg,#1B4D3E,#133A2F 60%,#1B4D3E);border-top:2px solid #B5843A;color:#F4EEE4;display:flex;align-items:center;justify-content:space-between;padding:0 26px 0 64px}
.p{font-weight:800;font-size:40px}.p s{font-weight:500;font-size:.6em;opacity:.7;margin-right:10px}.p small{display:block;font-size:18px;font-weight:600;color:#EACB8E;letter-spacing:.06em}
.cta{height:66px;padding:0 32px;border-radius:999px;background:linear-gradient(135deg,#EACB8E,#C4924A);color:#0F2E25;display:flex;align-items:center;font-weight:800;font-size:26px}
.ing{position:absolute;left:64px;right:56px;top:${pad+360+ph+120}px;border-top:1px solid #E3DACD;padding-top:22px;display:flex;gap:28px}.ing div{flex:1;font-size:21px;line-height:1.35;color:#5C4A39}.ing b{display:block;font-size:15px;letter-spacing:.2em;color:#695541;margin-bottom:6px}
.ft{position:absolute;left:0;right:0;bottom:${bot+118}px;text-align:center;font-size:16px;color:#695541;font-weight:600;letter-spacing:.04em}
${tl?'.sw{position:absolute;left:0;right:0;bottom:0;height:340px;background:#133A2F}.sw div{text-align:center;color:#EACB8E;font-weight:700;font-size:26px;letter-spacing:.2em;padding-top:120px}':''}
</style></head><body>
<div class=top></div><img class=logo src="${b64('logo_e.svg','image/svg+xml')}">
<div class=eb>VILVAH · OFFICIAL UK PARTNER</div>
<div class=h>Your Vilvah night routine, <span>without the wait from India.</span></div>
<div class=ph><img src="${b64('k1.jpg')}"></div>
<div class=nm><b>Better Ageing Kit</b>Bakuchiol serum (20 ml) + Ultra Moisturising Cream</div>
<div class=cmp>
 <div class="box no"><h4>Ordering from India</h4><div class=r><i>✕</i>Ships from abroad</div><div class=r><i>✕</i>Import VAT and fees can be due at your door</div></div>
 <div class="box yes"><h4>From Swansura</h4><div class=r><i>✓</i>In UK stock now</div><div class=r><i>✓</i>Next-day UK delivery available</div><div class=r><i>✓</i>VAT included, no customs fees</div><div class=r><i>✓</i>Free UK delivery on this kit</div></div>
</div>
<div class=ing><div><b>STEP 1 · SERUM</b>Bakuchiol, blue pea flower, peptides, niacinamide. Retinol free, fragrance free.</div><div><b>STEP 2 · CREAM</b>Olive squalane, glycerine, goji berry and bamboo extracts, white lily oil.</div></div>
<div class=ft>Same Vilvah kit · Shipped from our UK stock · T&amp;Cs apply</div>
<div class=bar><div class=p><s>£48.99</s>£44.09<small>WITH CODE VD10</small></div><div class=cta>Shop now →</div></div>
${tl?'<div class=sw><div>SWANSURA.COM</div></div>':''}
</body></html>`};
(async()=>{const br=await chromium.launch();for(const [z,W,H] of [['4x5',1080,1350],['9x16',1080,1920]]){const p=await br.newPage({viewport:{width:W,height:H}});
fs.writeFileSync('t.html',T(W,H));await p.goto('file://'+process.cwd()+'/t.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
await p.screenshot({path:`Vilvah_BetterAgeingKit_C_${z}.jpg`,type:'jpeg',quality:92});await p.close()}await br.close()})();

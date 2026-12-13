// v2 (user, 13 Dec 2026: v1 'too professional, not compelling'): bolder gift-flyer style, 4:5. node build2.js
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const A=path.resolve(__dirname,'../../../theme/assets/plus-jakarta-sans-normal-latin.woff2');
const LOGO=path.resolve(__dirname,'../../brand/swansura-logo-white.svg');
const SETS=[
 {k:'mens',img:'mens.webp',sc:112,h1:"HIS CHRISTMAS<br>GIFT, SORTED.",line:"4 Paco Rabanne minis in one gift box",names:"Phantom · Invictus · 1 Million · 1 Million Elixir",price:"£46.99",tag:"In UK stock"},
 {k:'womens',img:'womens.webp',sc:140,h1:"HER CHRISTMAS<br>GIFT, SORTED.",line:"4 Paco Rabanne minis in one gift box",names:"Lady Million · Olympéa · Fame · Fame Parfum",price:"£47.99",tag:"Limited stock"}];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const font='data:font/woff2;base64,'+fs.readFileSync(A).toString('base64');
const logo='data:image/svg+xml;base64,'+fs.readFileSync(LOGO).toString('base64');
for(const s of SETS){
const img='data:image/webp;base64,'+fs.readFileSync(path.join(__dirname,s.img)).toString('base64');
await p.setContent(`<html><head><style>
@font-face{font-family:PJS;src:url(${font}) format('woff2');font-weight:200 800}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:PJS;position:relative;overflow:hidden;
background:radial-gradient(ellipse at 50% 55%,#2C6B57 0%,#1B4D3E 45%,#0F2E25 100%);color:#fff}
.dots{position:absolute;inset:0;background-image:radial-gradient(#E8C77F 1.6px,transparent 2px);background-size:46px 46px;opacity:.16}
.logo{position:absolute;top:44px;left:50%;transform:translateX(-50%);height:64px}
h1{position:absolute;top:140px;left:0;right:0;text-align:center;font-size:96px;line-height:1.0;font-weight:800;letter-spacing:-.01em;color:#fff}
.card{position:absolute;top:385px;left:90px;width:900px;height:640px;background:#EEF3F0;border-radius:36px;box-shadow:0 30px 60px rgba(0,0,0,.35)}
.pic{position:absolute;inset:0;background:url(${img}) center 52%/auto ${s.sc}% no-repeat;border-radius:36px}
.badge{position:absolute;top:340px;right:52px;width:250px;height:250px;border-radius:50%;background:#E8C77F;color:#0F2E25;
display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(8deg);box-shadow:0 14px 30px rgba(0,0,0,.35);z-index:3}
.badge small{font-size:26px;font-weight:700;letter-spacing:.06em}.badge b{font-size:68px;font-weight:800;line-height:1.05}
.tag{position:absolute;top:400px;left:70px;background:#C0392B;color:#fff;font-size:30px;font-weight:800;padding:12px 24px;border-radius:10px;transform:rotate(-4deg);z-index:3;letter-spacing:.02em}
.line{position:absolute;top:1050px;left:0;right:0;text-align:center;font-size:44px;font-weight:800}
.names{position:absolute;top:1112px;left:0;right:0;text-align:center;font-size:28px;color:#E8C77F;font-weight:600}
.cta{position:absolute;bottom:0;left:0;right:0;height:140px;background:#E8C77F;color:#0F2E25;display:flex;align-items:center;justify-content:center;
font-size:40px;font-weight:800;letter-spacing:.02em}
</style></head><body><div class="dots"></div>
<img class="logo" src="${logo}"><h1>${s.h1}</h1>
<div class="card"><div class="pic"></div></div>
<div class="tag">${s.tag}</div>
<div class="badge"><small>ONLY</small><b>${s.price}</b></div>
<div class="line">${s.line}</div><div class="names">${s.names}</div>
<div class="cta">ORDER NOW · NEXT-DAY UK DELIVERY</div>
</body></html>`);await p.waitForTimeout(500);
await p.screenshot({path:path.join(__dirname,`Paco_${s.k}_minis_4x5_v2.jpg`),type:'jpeg',quality:92});}
await b.close();})();

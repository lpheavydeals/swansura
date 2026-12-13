// Paco Rabanne mini set image ads, 4:5 (1080x1350). node build.js
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const A=path.resolve(__dirname,'../../../theme/assets/plus-jakarta-sans-normal-latin.woff2');
const LOGO=path.resolve(__dirname,'../../brand/swansura-logo-brown.svg');
const SETS=[
 {k:'mens',img:'mens.webp',t1:"Paco Rabanne",t2:"Men's Miniature Set",sub:"Phantom · Invictus · 1 Million Elixir · 1 Million",price:"£46.99",sc:118},
 {k:'womens',img:'womens.webp',t1:"Paco Rabanne",t2:"Women's Miniature Set",sub:"Lady Million · Olympéa · Fame · Fame Parfum",price:"£47.99",sc:150}];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const s of SETS){
const img='data:image/webp;base64,'+fs.readFileSync(path.join(__dirname,s.img)).toString('base64');
const logo='data:image/svg+xml;base64,'+fs.readFileSync(LOGO).toString('base64');
const font='data:font/woff2;base64,'+fs.readFileSync(A).toString('base64');
await p.setContent(`<html><head><style>
@font-face{font-family:PJS;src:url(${font}) format('woff2');font-weight:200 800}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#EEF3F0;font-family:PJS;position:relative;overflow:hidden;color:#1F1A17}
.top{position:absolute;top:56px;left:0;right:0;text-align:center}
.logo{height:86px}
.eb{margin-top:26px;font-size:24px;letter-spacing:.32em;color:#695541;font-weight:600;text-transform:uppercase}
.pic{position:absolute;top:220px;left:0;width:1080px;height:790px;background:url(${img}) center 55%/auto ${s.sc}% no-repeat}
.bot{position:absolute;left:0;right:0;bottom:0;height:330px;background:linear-gradient(135deg,#1B4D3E,#133A2F);color:#F4EEE4;text-align:center;padding-top:44px;border-top:4px solid #B5843A}
.t1{font-size:26px;letter-spacing:.3em;text-transform:uppercase;color:#D9B77A;font-weight:600}
.t2{font-size:58px;font-weight:700;margin-top:10px}
.sub{font-size:25px;margin-top:12px;opacity:.85}
.row{margin-top:26px;font-size:26px;font-weight:600}.row b{color:#fff;font-size:34px;font-weight:800;margin-right:14px}
</style></head><body>
<div class="top"><img class="logo" src="${logo}"><div class="eb">Christmas gifting</div></div>
<div class="pic"></div>
<div class="bot"><div class="t1">${s.t1}</div><div class="t2">${s.t2}</div><div class="sub">${s.sub}</div>
<div class="row"><b>${s.price}</b> In UK stock · Next-day delivery available</div></div>
</body></html>`);await p.waitForTimeout(500);
await p.screenshot({path:path.join(__dirname,`Paco_${s.k}_minis_4x5.jpg`),type:'jpeg',quality:92});}
await b.close();})();

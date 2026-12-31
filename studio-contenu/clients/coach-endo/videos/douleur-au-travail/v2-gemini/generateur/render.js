const fs=require('fs');const {chromium}=require('/opt/node-tools/node_modules/playwright');
const plans=JSON.parse(fs.readFileSync('plans.json'));
const f=n=>`url(data:font/woff2;base64,${fs.readFileSync(n).toString('base64')}) format('woff2')`;
const css=`
@font-face{font-family:Fig;font-weight:600;src:${f('figtree-latin-600-normal.woff2')}}
@font-face{font-family:Fig;font-weight:800;src:${f('figtree-latin-800-normal.woff2')}}
@font-face{font-family:Bri;font-weight:800;src:${f('bricolage-grotesque-latin-800-normal.woff2')}}
@font-face{font-family:Hand;src:${f('nothing-you-could-do-latin-400-normal.woff2')}}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Fig;color:#12301F}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.tag{position:absolute;top:96px;left:70px;font:800 30px Fig;letter-spacing:.09em;padding:16px 28px;border-radius:40px;box-shadow:0 8px 20px rgba(18,48,31,.25)}
.see{background:#FFD84A;color:#12301F}.live{background:#12301F;color:#FAF4E8;border:3px solid #CFE8D6}
.say{position:absolute;top:220px;transform:translateX(-50%);background:#FFFDF8;border:6px solid #12301F;border-radius:54px;padding:52px 56px 40px;font:800 62px/1.2 Fig;text-align:center;white-space:pre;box-shadow:0 16px 36px rgba(18,48,31,.28)}
.say .who{position:absolute;top:-30px;left:50%;transform:translateX(-50%);background:#1F7A4F;color:#FFFDF8;font:800 28px Fig;letter-spacing:.14em;padding:10px 28px;border-radius:30px;border:4px solid #12301F;text-transform:uppercase}
.say svg{position:absolute;bottom:-52px;left:50%;margin-left:-34px}
.think{position:absolute;top:196px;left:70px;right:70px;background:rgba(18,48,31,.92);border-radius:44px;padding:44px 40px 50px;font:400 74px/1.28 Hand;color:#FAF4E8;text-align:center;white-space:pre-line;-webkit-text-stroke:1.2px #FAF4E8;box-shadow:0 16px 36px rgba(0,0,0,.28)}
.dot{position:absolute;border-radius:50%;background:rgba(18,48,31,.92)}
.title{position:absolute;top:190px;left:70px;right:70px;text-align:center}
.title h1{display:inline-block;background:#FFD84A;font:800 112px/1 Bri;padding:30px 46px;border-radius:30px;box-shadow:0 16px 36px rgba(18,48,31,.28)}
.title p{display:inline-block;margin-top:30px;background:#FFFDF8;font:600 44px Fig;padding:20px 34px;border-radius:40px;border:5px solid #12301F}
.motto{position:absolute;top:150px;left:60px;right:60px;background:#FAF4E8;border-radius:48px;padding:54px 30px;font:800 68px/1.22 Bri;text-align:center;white-space:pre-line;box-shadow:0 16px 36px rgba(18,48,31,.3)}
.end{position:absolute;inset:0;background:#FAF4E8;display:flex;flex-direction:column;align-items:center;padding:230px 80px 0;text-align:center}
.end h2{font:800 66px/1.18 Bri;white-space:pre-line}
.end img{width:700px;height:700px;object-fit:cover;object-position:50% 46%;border-radius:50%;border:14px solid #CFE8D6;margin:80px 0}
.end p{font:600 46px/1.4 Fig}.end b{display:inline-block;margin-top:40px;background:#FFD84A;font:800 46px Fig;padding:26px 48px;border-radius:50px;border:5px solid #12301F}
`;
const b64=s=>'data:image/jpeg;base64,'+fs.readFileSync('../plans/'+s+'.jpg').toString('base64');
function overlay(p){
 let h='';
 if(p.tag)h+=`<div class="tag ${p.tag}">${p.tag==='see'?"CE QU'ILS VOIENT":'CE QUE JE VIS'}</div>`;
 if(p.type==='say')h+=`<div class="say" style="left:${50+(p.x-50)*0.4}%"><span class="who">${p.who}</span>${p.text}<svg width="68" height="56" viewBox="0 0 68 56"><path d="M2 0 L${34+(p.x-50)*1.2} 52 L66 0" fill="#FFFDF8" stroke="#12301F" stroke-width="6" stroke-linejoin="round"/><rect x="5" y="-4" width="58" height="8" fill="#FFFDF8"/></svg></div>`;
 if(p.type==='think')h+=`<div class="think">${p.text}<i class="dot" style="width:40px;height:40px;bottom:-50px;left:47%"></i><i class="dot" style="width:22px;height:22px;bottom:-84px;left:52%"></i></div>`;
 if(p.type==='title')h+=`<div class="title"><h1>${p.text}</h1><br><p>${p.sub}</p></div>`;
 if(p.type==='motto')h+=`<div class="motto">${p.text}</div>`;
 if(p.type==='end')h+=`<div class="end"><h2>${p.text}</h2><img src="${b64(p.src)}"><p>Le carrousel complet<br>+ le kit de poche</p><b>Lien en bio</b></div>`;
 return h;
}
(async()=>{
 const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
 fs.mkdirSync('frames',{recursive:true});fs.mkdirSync('text',{recursive:true});
 for(const p of plans){
  const id=String(p.n).padStart(2,'0');
  for(const full of [true,false]){
   await pg.setContent(`<style>${css}</style><body style="background:transparent">${full&&p.type!=='end'?`<img class="bg" src="${b64(p.src)}">`:''}${overlay(p)}</body>`);
   await pg.evaluate(()=>document.fonts.ready);
   await pg.screenshot(full?{path:`frames/${id}.jpg`,type:'jpeg',quality:90}:{path:`text/${id}.png`,omitBackground:true});
  }
 }
 // storyboard sheets: 8 / 8 / 5
 const groups=[[0,8],[8,16],[16,21]];let t=0;const tc=plans.map(p=>{const a=t;t+=p.d;return a});
 const sp=await br.newPage({viewport:{width:1840,height:1500}});
 for(const [k,[a,b]] of groups.entries()){
  const cells=plans.slice(a,b).map((p,i)=>`<figure><img src="data:image/jpeg;base64,${fs.readFileSync(`frames/${String(p.n).padStart(2,'0')}.jpg`).toString('base64')}"><figcaption><b>${p.n}. ${p.sc}</b>${p.shot}<em>${tc[a+i].toFixed(1).replace('.',',')} s → ${(tc[a+i]+p.d).toFixed(1).replace('.',',')} s</em></figcaption></figure>`).join('');
  await sp.setContent(`<style>${css} body{width:1840px;height:auto;overflow:visible;background:#FAF4E8;padding:50px 50px 40px}
  h3{font:800 44px Bri;margin-bottom:34px}main{display:grid;grid-template-columns:repeat(4,1fr);gap:40px 36px}
  figure img{width:100%;display:block;border-radius:18px;border:4px solid #12301F}figcaption{font:600 22px/1.45 Fig;padding-top:14px}figcaption b{display:block;font-weight:800;font-size:25px}figcaption em{display:block;font-style:normal;color:#1F7A4F;font-weight:800}</style>
  <body><h3>Douleur au travail · storyboard ${k+1}/3 · ${Math.round(t)} s · 9:16</h3><main>${cells}</main></body>`);
  await sp.evaluate(()=>document.fonts.ready);
  await sp.screenshot({path:`storyboard-${k+1}.jpg`,type:'jpeg',quality:90,fullPage:true});
 }
 await br.close();console.log('durée',t);
})();

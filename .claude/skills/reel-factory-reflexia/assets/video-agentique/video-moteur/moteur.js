/* Moteur commun des modèles vidéo Reflex IA. Tout est fonction du temps t : même t = même image. */
(()=>{
const M=window.M={alertes:[],T:0};
M.clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
M.lerp=(a,b,p)=>a+(b-a)*p;
M.seg=(t,a,b)=>M.clamp((t-a)/((b-a)||1e-6));
M.sortie=p=>1-Math.pow(1-p,3);M.entree=p=>p*p*p;M.io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
M.ressort=p=>p<=0?0:p>=1?1:1-Math.pow(2,-9*p)*Math.cos(p*9.5);      // léger dépassement
M.alea=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
M.mod=(a,n)=>((a%n)+n)%n;
M.hex=(h,a)=>{const n=parseInt(h.slice(1),16);return `rgba(${n>>16},${n>>8&255},${n&255},${a})`};
M.melange=(a,b,p)=>{const x=parseInt(a.slice(1),16),y=parseInt(b.slice(1),16);const f=s=>Math.round(M.lerp(x>>s&255,y>>s&255,p));return `rgb(${f(16)},${f(8)},${f(0)})`};
// ---- thèmes : fond, cartes, textes, deux accents, palette d'étapes ----
const PAL=['#4F8DFF','#FF8A3D','#3FD07A','#F5BF3F','#2FE0B5','#FF5FA8','#43C3FF','#A6EE3A','#FF5C5C','#E6E9F2'];
const PALC=['#2F6BFF','#EE6A1F','#12975A','#B7791F','#0C9C8B','#D63B86','#1787C9','#5E8F12','#D93A3A','#3A4154'];
M.THEMES={
 nuit:{fond:'#05070C',fond2:'#0B1220',carte:'#0E131D',trait:'#232B3A',texte:'#F5F7FB',doux:'#8C96A8',a1:'#4F8DFF',a2:'#FFB547',sura1:'#04070F',police:'Jakarta',pal:PAL,sombre:1},
 indigo:{fond:'#0E0B2B',fond2:'#2A1D63',carte:'#17133C',trait:'#373072',texte:'#F6F4FF',doux:'#A39DCB',a1:'#8F7BFF',a2:'#58C7FF',sura1:'#0E0B2B',police:'Jakarta',pal:PAL,sombre:1},
 encre:{fond:'#0B0B0C',fond2:'#1B1B1E',carte:'#151517',trait:'#2E2E33',texte:'#FAFAF7',doux:'#96969E',a1:'#FF6A4D',a2:'#FFFFFF',sura1:'#120502',police:'Schib',pal:PAL,sombre:1},
 papier:{fond:'#EFEEE9',fond2:'#F7F6F2',carte:'#FFFFFF',trait:'#D9D6CC',texte:'#17150F',doux:'#8D897C',a1:'#EE6A1F',a2:'#17150F',sura1:'#17150F',police:'Schib',pal:PALC},
 blanc:{fond:'#FFFFFF',fond2:'#F3F6FC',carte:'#FFFFFF',trait:'#CFD6E4',texte:'#10131F',doux:'#667085',a1:'#3D4FE0',a2:'#E0673A',sura1:'#FFFFFF',police:'Jakarta',pal:PALC},
 ciel:{fond:'#EAF2FD',fond2:'#FAFCFF',carte:'#FFFFFF',trait:'#BFD2EC',texte:'#131A2A',doux:'#64748F',a1:'#2F74D8',a2:'#E2583E',sura1:'#FFFFFF',police:'Jakarta',pal:PALC},
 corail:{fond:'#FDEEE9',fond2:'#FFF8F5',carte:'#FFFFFF',trait:'#F0CFC5',texte:'#2A1510',doux:'#97705F',a1:'#DD5A40',a2:'#2A1510',sura1:'#FFFFFF',police:'Schib',pal:PALC}};
M.theme=n=>{const t={...(typeof n=='object'?{...M.THEMES[n.base||'nuit'],...n}:M.THEMES[n]||M.THEMES.nuit)};M.th=t;const r=document.documentElement.style;
 for(const k of['fond','fond2','carte','trait','texte','doux','a1','a2','sura1','police'])r.setProperty('--'+k,t[k]);r.setProperty('--stfond',t.sombre?'#F5F7FB':'#14161C');r.setProperty('--sttexte',t.sombre?'#0A0D14':'#FFFFFF');return t};
M.coul=i=>M.th.pal[M.mod(i,M.th.pal.length)];
// ---- DOM ----
M.ech=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;');
// *mot* accent 1 · _mot_ accent 2 · [mot] boîte accent 1 · | retour ligne ; espace insécable avant ? ! : ;
M.riche=s=>M.ech(s).replace(/ ([?!:;»])/g,'\u00a0$1').replace(/« /g,'«\u00a0').replace(/\*([^*]+)\*/g,'<b class=a1>$1</b>').replace(/(^|[\s(])_([^_]+)_/g,'$1<b class=a2>$2</b>').replace(/\[([^\]]+)\]/g,'<b class=boite1>$1</b>').replace(/\|/g,'<br>');
M.nu=s=>String(s??'').replace(/[*_\[\]|]/g,m=>m=='|'?' ':'');
M.el=(p,css,html='',tag='div')=>{const e=document.createElement(tag);if(css)e.style.cssText=(/(^|;)\s*(left|top|right|bottom|inset):/.test(css)&&!/(^|;)\s*position:/.test(css)?'position:absolute;':'')+css;if(html!=='')e.innerHTML=html;p&&p.appendChild(e);return e};
const NS='http://www.w3.org/2000/svg';
M.s=(p,tag,a={})=>{const e=document.createElementNS(NS,tag);for(const k in a)e.setAttribute(k,a[k]);p&&p.appendChild(e);return e};
M.calque=(p,z=0,w=1080,h=1920)=>{const e=M.s(null,'svg',{viewBox:`0 0 ${w} ${h}`,width:w,height:h});e.style.cssText=`position:absolute;left:0;top:0;z-index:${z};overflow:visible;pointer-events:none`;p.appendChild(e);return e};
M.svgIcone=(n,t=40,c='currentColor',ep=2)=>{const k=n in ICONES?n:(M.alertes.push('icône inconnue : '+n),'circle');return `<svg width=${t} height=${t} viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${ep}" stroke-linecap="round" stroke-linejoin="round">${ICONES[k]}</svg>`};
M.svgLogo=(n,t=40)=>{const l=LOGOS[n];return l.replace('<svg',`<svg width=${t} height=${t}`)};
// pastille : logo réel si connu (sur blanc), sinon icône
M.pastille=(n,t,c,o={})=>{const rond=o.rond?'50%':'26%';if(n&&LOGOS[n])return `<span class=ico style="width:${t}px;height:${t}px;border-radius:${rond};background:#fff;${M.th.sombre?'':`box-shadow:inset 0 0 0 2px ${M.th.trait};`}color:#111">${M.svgLogo(n,t*.62)}</span>`;
 const plein=o.plein;return `<span class=ico style="width:${t}px;height:${t}px;border-radius:${rond};background:${plein?c:M.hex(c,M.th.sombre?.16:.12)};color:${plein?(M.th.sombre?'#07090F':'#fff'):c};${plein?'':`box-shadow:inset 0 0 0 2px ${M.hex(c,.45)};`}">${M.svgIcone(n||'circle',t*.56,'currentColor',2.2)}</span>`};
// réduit la taille du texte jusqu'à tenir ; alerte si le plancher est atteint
M.tenir=(e,w,h,min=24)=>{let f=parseFloat(getComputedStyle(e).fontSize);const r=document.createRange();const trop=()=>{r.selectNodeContents(e);const b=r.getBoundingClientRect();return b.width>w+1||(h&&b.height>h+1)};while(trop()&&f>min){f-=1;e.style.fontSize=f+'px'}if(trop())M.alertes.push(`texte trop long (${f}px) : ${e.textContent.slice(0,50)}`);return f};
M.montrer=(e,p,dy=22,o={})=>{const q=M.sortie(M.clamp(p));e.style.opacity=q;e.style.transform=`translateY(${(1-q)*dy}px)${o.sc?` scale(${M.lerp(o.sc,1,q)})`:''}`;e.style.filter=o.flou&&q<1?`blur(${(1-q)*o.flou}px)`:''};
// ---- L'INFLUX : la signature. Une impulsion parcourt le chemin et allume ce qu'elle touche. ----
M.influx=(cal,c,ep=9,n=16)=>{const g=M.s(cal,'g');g.style.mixBlendMode=M.th.sombre?'screen':'normal';const halo=M.s(g,'circle',{r:ep*3.4,fill:c,opacity:.22});halo.style.filter=`blur(${ep*1.3}px)`;const q=[];for(let i=n-1;i>=0;i--)q.push(M.s(g,'circle',{r:ep*(1-i/n*.75),fill:i==0?(M.th.sombre?'#fff':c):c,opacity:i==0?1:.62*Math.pow(1-i/n,1.6)}));
 return{g,poser(chemin,p,o={}){const L=chemin._L||(chemin._L=chemin.getTotalLength()),q0=o.queue??170;const vis=p>=0&&p<=1;g.style.opacity=vis?(o.op??1):0;if(!vis)return;q.forEach((e,k)=>{const i=n-1-k,d=M.clamp(p*L-i/n*q0,0,L),P=chemin.getPointAtLength(d);e.setAttribute('cx',P.x);e.setAttribute('cy',P.y);if(i==0){halo.setAttribute('cx',P.x);halo.setAttribute('cy',P.y)}})},coul(c){q.forEach((e,k)=>k<n-1&&e.setAttribute('fill',c));halo.setAttribute('fill',c)}}};
// ondes à l'arrivée de l'influx
M.onde=(cal,x,y,c)=>{const e=M.s(cal,'circle',{cx:x,cy:y,r:10,fill:'none',stroke:c,'stroke-width':5});return p=>{const v=p>0&&p<1;e.setAttribute('opacity',v?(1-p)*.9:0);e.setAttribute('r',10+70*M.sortie(M.clamp(p)))}};
// ---- fond ----
M.fond=(R,o={})=>{const th=M.th;const f=M.el(R,`inset:0;z-index:0;background:radial-gradient(1100px 900px at 15% 0%,${M.hex(th.fond2,1)} 0,transparent 70%),${th.fond}`);const teinte=M.el(f,`position:absolute;inset:0`);
 if(o.grille)M.el(f,`position:absolute;inset:0;background-image:linear-gradient(${M.hex(th.trait,.5)} 1px,transparent 1px),linear-gradient(90deg,${M.hex(th.trait,.5)} 1px,transparent 1px);background-size:72px 72px;opacity:.6`);
 return{teinter(c,a=.2){teinte.style.background=`radial-gradient(900px 800px at 100% 100%,${M.hex(c,th.sombre?a:a*.6)} 0,transparent 70%),radial-gradient(700px 600px at 0% 45%,${M.hex(c,th.sombre?a*.5:a*.3)} 0,transparent 70%)`}}};
// ---- sous-titres karaoké : 2 à 4 mots à la fois ----
M.soustitres=(R,y,B)=>{const e=M.el(R,`top:${y}px;z-index:60`);e.className='st';const G=[];B.liste.forEach(b=>{if(!b.voix)return;const mots=M.nu(b.texte||b.voix).replace(/ ([?!:;»])/g,'\u00a0$1').split(' ');const tot=mots.join('').length+mots.length*1.5;let x=b.a;const d=b.dv||b.d;let g=[];mots.forEach((m,i)=>{const dd=(m.length+1.5)/tot*d;g.push({m,a:x,b:x+dd});x+=dd;if(g.map(k=>k.m).join(' ').length>16||/[.?!,…]$/.test(m)||i==mots.length-1){G.push(g);g=[]}})});
 return t=>{let k=-1;for(let i=0;i<G.length;i++)if(t>=G[i][0].a-.03)k=i;const g=G[k];if(!g||t>g[g.length-1].b+.35){e.style.opacity=0;return}e.style.opacity=1;e.innerHTML='<span>'+g.map(m=>`<i class="${t>=m.a?'dit':''}">${M.ech(m.m)}</i>`).join(' ')+'</span>'}};
// ---- carte d'appel à l'action ----
M.carteCTA=(R,cta,y,h=176)=>{if(!cta)return null;const e=M.el(R,`left:48px;top:${y}px;width:984px;height:${h}px;border-radius:30px;background:${M.th.sombre?M.hex(M.th.a1,.14):'#fff'};box-shadow:inset 0 0 0 3px ${M.th.a1};display:flex;align-items:center;gap:30px;padding:0 34px;z-index:30`,`${M.pastille(cta.icone||'send',108,M.th.a1,{plein:1})}<div style="flex:1"><div style="font-size:31px;color:var(--doux);font-weight:700">${M.riche(cta.haut||'')}</div><div class=g style="font-size:47px;font-weight:800;line-height:1.12;margin-top:4px;white-space:nowrap">${M.riche(cta.texte)}</div></div>`);M.tenir(e.querySelector('.g'),780,0,30);return e};
// ---- caméra : image de la vidéo filmée à l'instant t (extraite par rendre.cjs) ----
M.camera=(p,css)=>{const e=M.el(p,css+';background:#23262E center/cover no-repeat;overflow:hidden');const im=M.el(e,'position:absolute;inset:0;width:100%;height:100%;object-fit:cover','','img');
 if(!window.CAMERA){im.remove();e.style.background='repeating-linear-gradient(135deg,#2A2E38 0 26px,#262A33 26px 52px)';M.el(e,'position:absolute;inset:0;display:grid;place-items:center;align-content:center;padding-bottom:'+(e.offsetHeight>1200?1000:0)+'px;text-align:center;color:#C9D0DD;font:800 44px Jakarta',`<div>${M.svgIcone('video',120,'#C9D0DD',1.6)}<div style="margin-top:16px">ta vidéo ici</div></div>`)}
 return{e,async image(t){if(!window.CAMERA)return;const n=Math.min(CAMERA.n,Math.max(1,Math.floor(t*30)+1));const u=CAMERA.dossier+'/'+String(n).padStart(5,'0')+'.jpg';if(im._u!=u){im._u=u;im.src=u;await im.decode().catch(()=>{})}}}};
// ---- montage ----
M.modele=d=>{M.def=d};
M.preparer=async(c)=>{const th=M.theme(c.theme||M.def.theme);await Promise.all(['Jakarta','Schib','Mono','Stylo','Feutre','Shantell','Archi'].map(f=>document.fonts.load(`800 40px ${f}`)));await document.fonts.ready;
 const bs=M.def.temps(c);let x=0;const liste=bs.map((b,i)=>{const v=(c.voix||{})[b.id];const dv=(c.durees||{})[b.id]||(v?M.nu(v).replace(/[^\p{L}\p{N} ]/gu,'').length/15.5:0);const d=Math.max(b.min,dv?dv+(b.apres??.28):0);const o={...b,i,a:x,b:x+d,d,dv,voix:v,texte:(c.sous_titres||{})[b.id]};x+=d;return o});
 const B={liste,total:x,de:id=>liste.find(b=>b.id==id),a:t=>liste.find(b=>t<b.b)||liste[liste.length-1]};M.B=B;M.T=x;M.c=c;const R=document.getElementById('R');await M.def.monter(c,R,B);await Promise.all([...R.querySelectorAll('img')].map(i=>i.decode().catch(()=>{})));if(c.soustitres!==false&&c.voix&&M.def.st)M._st=M.soustitres(R,M.def.st,B);return{total:x,temps:liste.map(b=>({id:b.id,a:+b.a.toFixed(3),b:+b.b.toFixed(3),voix:b.voix})),sons:M.def.sons?M.def.sons(c,B):[],alertes:M.alertes,boucle:!!M.def.boucle}};
M.aller=async t=>{await M.def.image(t,M.B,M.c);M._st&&M._st(t)};
})();

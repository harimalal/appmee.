/* Tout un sujet sur une page : l'arbre est déjà là, un surligneur l'allume ligne par ligne. (réf. 03) */
M.modele({nom:'une-page',theme:'papier',boucle:1,
temps(c){return[...c.sections.map((s,i)=>({id:s.id||'s'+(i+1),min:.16+s.points.length*(c.rythme||.44),k:i})),{id:'fin',min:c.voix?3:2.4,apres:.6}]},
monter(c,R,B){const th=M.th,s=this.s={};M.fond(R);const t=M.el(R,'left:48px;top:196px;width:984px;text-align:center;font-size:84px;font-weight:900;letter-spacing:-.045em;white-space:nowrap;line-height:1.15',M.riche(c.titre));M.tenir(t,980,0,46);
 const pts=c.sections.reduce((a,x)=>a+x.points.length,0),ns=c.sections.length,haut=348,bas=c.cta?1650:1720,g=14,pad=16;const rh=Math.min(74,(bas-haut-(ns-1)*g-ns*pad*2)/pts);const fs=Math.min(44,rh*.7);if(fs<27)M.alertes.push(`${pts} lignes : texte à ${fs.toFixed(0)}px, vise 26 lignes au plus`);
 const htot=pts*rh+(ns-1)*g+ns*pad*2,y0=haut+Math.max(0,(bas-haut-htot)/3),cy=y0+htot/2,cx=116,rr=74;
 s.cartes=[];const cal0=M.calque(R,2),cal=M.calque(R,5);let y=y0,gi=0;
 const larg=Math.max(...c.sections.map(x=>{const e=M.el(R,`font-size:${fs}px;font-weight:800;white-space:nowrap;visibility:hidden;position:absolute`,M.riche(x.titre));const w=e.offsetWidth;e.remove();return w}));const xt=262,xb=xt+Math.min(250,larg)+30,xi=xb+42;
 c.sections.forEach((x,i)=>{const k=c.une_couleur===false?M.coul(i):th.a1,h=x.points.length*rh+pad*2,yc=y+h/2;const carte=M.el(R,`left:226px;top:${y}px;width:806px;height:${h}px;border-radius:22px;background:${th.carte};z-index:1`);
  const ti=M.el(R,`left:${xt}px;top:${yc-fs*.62}px;font-size:${fs}px;font-weight:800;white-space:nowrap;z-index:3;line-height:1.24`,M.riche(x.titre));M.tenir(ti,250,0,24);
  const tronc=M.s(cal0,'path',{d:`M${cx} ${yc<cy?cy-rr:cy+rr}V${yc<cy?yc+24:yc-24}Q${cx} ${yc} ${cx+24} ${yc}H226`,fill:'none',stroke:th.trait,'stroke-width':5});
  if(Math.abs(yc-cy)<rr+26)tronc.setAttribute('d',`M${cx+rr} ${yc}H226`);const actif=M.s(cal0,'path',{d:tronc.getAttribute('d'),fill:'none',stroke:k,'stroke-width':6});const L=actif.getTotalLength();actif.style.strokeDasharray=`${L} ${L}`;
  M.s(cal0,'path',{d:`M${xb-14} ${yc}H${xb}`,stroke:th.trait,'stroke-width':4});
  const li=x.points.map((p,j)=>{const q=typeof p=='string'?{texte:p}:p,yl=y+pad+rh*(j+.5);const br=M.s(cal0,'path',{d:`M${xb} ${yc}V${yl}H${xi-14}`,fill:'none',stroke:th.trait,'stroke-width':4,'stroke-linejoin':'round'}),pt=M.s(cal0,'circle',{cx:xi-12,cy:yl,r:7,fill:th.trait});
   const e=M.el(R,`left:${xi}px;top:${yl-rh/2}px;height:${rh}px;display:flex;align-items:center;z-index:3;font-size:${fs}px;font-weight:700;white-space:nowrap`,`<span style="position:relative;padding:.04em .22em .1em"><i style="position:absolute;inset:0;background:${M.hex(k,th.sombre?.5:.42)};border-radius:.18em;transform-origin:left" class=hl></i><span style="position:relative" class=x>${M.riche(q.texte)}</span></span>`);M.tenir(e.querySelector('.x'),1012-xi,0,24);return{e,hl:e.querySelector('.hl'),br,pt,g:gi++}});
  s.cartes.push({carte,ti,actif,L,li,k,i});y+=h+g});
 const r=M.el(R,`left:${cx-rr}px;top:${cy-rr}px;width:${2*rr}px;height:${2*rr}px;border-radius:50%;background:${th.texte};color:${th.fond};display:grid;place-items:center;z-index:6;font-size:42px;font-weight:900;text-align:center;line-height:1;letter-spacing:-.03em`,c.racine.icone?(LOGOS[c.racine.icone]?M.pastille(c.racine.icone,100,th.a1,{rond:1}):M.svgIcone(c.racine.icone,82,th.fond,2)):M.riche(c.racine.texte));if(!c.racine.icone)M.tenir(r,124,120,24);s.r=r;
 s.inf=M.influx(cal,th.a1,10);
 if(c.cta){s.cta=M.el(R,`left:226px;top:${bas+20}px;width:806px;height:104px;border-radius:24px;background:${th.a1};color:${th.sura1};display:flex;align-items:center;justify-content:center;gap:20px;font-size:46px;font-weight:900;z-index:8;letter-spacing:-.03em`,`${M.svgIcone(c.cta.icone||'bookmark',52,'currentColor',2.4)}<span class=x style="white-space:nowrap">${M.riche(c.cta.texte.replace(/\*/g,''))}</span>`);M.tenir(s.cta.querySelector('.x'),680,0,30)}},
image(t,B,c){const s=this.s,th=M.th,f=B.de('fin'),b=B.a(t),bouc=M.seg(t,B.total-.4,B.total);// le retour au départ est fondu : la boucle ne se voit pas
 s.cartes.forEach((k,i)=>{const q=B.liste[i],x=t-q.a,act=t>=q.a&&t<q.b,fait=t>=q.b;const dt=(q.d-.16)/k.li.length;
  let al=act?M.sortie(M.seg(x,-.01,.14)):fait?1:0;if(i==0){if(t<q.b)al=1}else al*=1-bouc;const on=act||(i==0&&bouc>0);const cad=on?(i==0&&bouc>0?bouc:1):0;
  k.carte.style.opacity=M.lerp(.5,1,al);k.carte.style.boxShadow=cad?`inset 0 0 0 ${4*cad}px ${k.k},0 16px 40px ${M.hex(k.k,.18*cad)}`:'none';k.ti.style.opacity=M.lerp(.3,1,al);
  const pl=act?M.io(M.seg(x,-.01,.24)):0;k.actif.style.strokeDashoffset=k.L*(1-(i==0&&t<q.b?1:i==0&&bouc?bouc:pl));k.actif.style.opacity=on?1:0;
  k.li.forEach((l,j)=>{const a=.1+j*dt,p=act?M.seg(x,a,a+dt*.55):0,dit=act?(x>a?1:0):fait?1:0;let v=dit;if(i>0||j>0)v*=1-bouc;l.e.style.opacity=M.lerp(i==0||act?.5:.3,1,v);
   const off=act?M.seg(x,a+dt,a+dt+.18):1;l.hl.style.transform=`scaleX(${M.sortie(p)})`;l.hl.style.opacity=act?1-off:0;l.pt.setAttribute('fill',v>.5?k.k:th.trait);l.pt.setAttribute('r',act&&x>a&&x<a+dt?10:7)})});
 const act=s.cartes[b.k];if(act)s.inf.poser(act.actif,M.io(M.seg(t-b.a,.0,.3)),{queue:200,op:1-M.seg(t-b.a,.3,.45)});else s.inf.poser(s.cartes[0].actif,-1);
 const bat=act?Math.exp(-6*Math.max(0,t-b.a)):0;s.r.style.transform=`scale(${1+.1*bat})`;
 if(s.cta){const p=M.seg(t,f.a+.25,f.a+.6);s.cta.style.opacity=M.sortie(p)*(1-bouc);s.cta.style.transform=`scale(${M.lerp(.8,1,M.ressort(p))})`}},
sons(c,B){const o=[];B.liste.forEach((b,i)=>{if(b.k==null){o.push({t:b.a+.3,type:'carillon'});return}o.push({t:b.a,type:'influx',v:.8});const m=c.sections[i].points.length,dt=(b.d-.16)/m;for(let j=0;j<m;j++)o.push({t:b.a+.1+j*dt,type:'tic',v:.8})});return o}});

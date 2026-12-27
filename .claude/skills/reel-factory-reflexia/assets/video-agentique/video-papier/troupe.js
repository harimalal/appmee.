// Moteur des films en papier : un film = des papiers (papiers.html) + une liste de gestes (film.js). Tout dépend du temps, rien ne s'accumule.
import * as P from './papier.js';
import {THREE,cl,mix,seg,io,out,inn,pose,X,Y,Feuille,encre,trait,matiere} from './papier.js';
export * from './papier.js';
export const EZ={io,out,in:inn,pose,lin:x=>x,sec:x=>x>=1?1:0,rebond:x=>{const n=7.5625,d=2.75;return x<1/d?n*x*x:x<2/d?n*(x-=1.5/d)*x+.75:x<2.5/d?n*(x-=2.25/d)*x+.9375:n*(x-=2.625/d)*x+.984375}};
const O=[],SONS=[];export let CAM=[];let racine;
export const son=(t,nom,g=.5,pan=0)=>SONS.push([+t.toFixed(3),nom,g,pan]);
// état d'un objet au temps t : départ + gestes [début, durée, {propriétés}, allure]
function etat(o,t){const s={x:540,y:960,z:10,r:0,s:1,rx:0,ry:0,...o.d};for(const [a,d,v,e] of o.k){if(t<a)continue;const p=EZ[e||'io'](seg(t,a,a+Math.max(d,1e-6)));for(const n in v)s[n]=mix(s[n]??0,v[n],p)}return s}
const range=k=>k.map((g,i)=>[g,i]).sort((a,b)=>a[0][0]-b[0][0]||a[1]-b[1]).map(x=>x[0]);
// entre:[t, dx, dy, durée, son] lancé depuis le côté ; sort:[t, dx, dy, durée]
function gestes(o,q){o.d={};for(const n of ['x','y','z','r','s','rx','ry',...Object.keys(q.d||{})])if((q.d&&n in q.d)||q[n]!=null)o.d[n]=q.d&&n in q.d?q.d[n]:q[n];const f={x:540,y:960,z:10,r:0,...o.d};o.k=[...(q.k||[])];o.de=q.de??-1;o.a=q.a??1e9;
  if(q.entre){const [t,dx=0,dy=0,d=.42,sn='pose',g=.55]=q.entre;Object.assign(o.d,{x:f.x+dx,y:f.y+dy,z:f.z+620,r:f.r+9*(Math.sign(dx)||1)});o.k.push([t,d,{x:f.x,y:f.y,z:f.z},'out'],[t,d,{r:f.r},'pose']);o.de=t;if(sn)son(t+d*.55,sn,g,cl((f.x-540)/700,-.7,.7))}
  if(q.sort){const [t,dx=0,dy=0,d=.4,sn='papier']=q.sort;const fin=etat({d:o.d,k:range(o.k)},t);o.k.push([t,d,{x:fin.x+dx,y:fin.y+dy},'in']);o.a=t+d;if(sn)son(t,sn,.28,0)}
  o.k=range(o.k)}
export function obj(nom,q={}){const f=new Feuille(nom,{w:q.w,h:q.h,bombe:q.bombe??12,ajour:q.ajour,nx:q.nx,ny:q.ny,dos:q.dos,bosse:q.bosse,mat:{...(q.teinte?{color:q.teinte}:{}),...(q.mat||{})},parent:racine});if(q.lettres)encre(f,P.idx._e[nom]);if(q.ombre===false)f.m.castShadow=false;
  const o={f,rang:q.rang??5,fn:q.fn};gestes(o,q);o.pos=s=>{f.a(s.x,s.y,s.z,s.r,s.s);f.rotation.x=s.rx;f.rotation.y=s.ry;if(q.lettres)f.encre(s.p??1,1)};O.push(o);return o}
// aplat de papier de couleur
export function aplat(coul,w,h,q={}){const g=new THREE.PlaneGeometry(w,h,q.nx||1,q.ny||1);const m=new THREE.Mesh(g,matiere(null,{color:coul,wh:[w,h],ajour:false,bosse:q.bosse}));m.castShadow=!!q.ombre;m.receiveShadow=true;const G=new THREE.Group();G.add(m);racine.add(G);const o={f:G,m,rang:q.rang??0,fn:q.fn};gestes(o,q);o.pos=s=>{G.position.set(X(s.x),Y(s.y),s.z);G.rotation.set(s.rx,s.ry,s.r*Math.PI/180);G.scale.setScalar(Math.max(s.s,.001))};O.push(o);return o}
// la troupe : un objet sur deux jambes. Le pas vient de la distance parcourue, jamais d'une minuterie.
const PAS=150;
export function perso(nom,q={}){const G=new THREE.Group();racine.add(G);const c=new Feuille(nom,{w:q.w||360,bombe:10,mat:q.teinte?{color:q.teinte}:{},parent:G});const hj=q.hj||c.h*.62,e=q.ecart??q.w*.13,yb=-(c.h/2-(q.enfonce??c.h*.09));const kj=hj/744;
  const J=[-1,1].map(i=>{const p=new THREE.Group();const j=new Feuille('jambe',{w:262*kj,bombe:6,mat:q.jambe?{color:q.jambe}:{},parent:p});j.position.set(8*kj,-hj/2+18*kj,0);p.position.set(i*e,yb,i<0?-26:-14);G.add(p);return p});
  // le réveil a de vraies aiguilles : q.heure(t) rend l'angle de la grande, en tours
  const AIG=nom=='reveil'?[[.27,.034,12],[.19,.05,1]].map(([L,l,k],i)=>{const g=new THREE.PlaneGeometry(c.w*l,c.w*L);g.translate(0,c.w*L*.42,0);const m=new THREE.Mesh(g,matiere(null,{color:i?'#d97757':'#1e1a17',wh:[c.w*l,c.w*L],ajour:false}));m.castShadow=true;m.position.set(c.w*(q.cx??0),c.h*(q.cy??-.085),18+i*3);m.userData.k=k;c.add(m);return m}):[];
  c.position.z=6;const o={f:G,c,J,rang:q.rang??6,fn:q.fn,h:hj-18*kj-yb};if(q.sol!=null)q={...q,d:{sol:q.sol,...(q.d||{})}};gestes(o,q);
  o.pos=(s,t)=>{const b=etat(o,t-.034),v=(s.x-b.x)/.034,am=cl(Math.abs(v)/260)*(s.pas??1)*.52,ph=(s.x+(s.y0||0))/(q.pas||PAS)*Math.PI,sens=s.sens??(Math.abs(v)>8?Math.sign(v):o.sens0||1);
    const tr=s.trepigne||0,A=am+tr*.4,F=tr?t*22:ph;J[0].rotation.z=A*Math.sin(F);J[1].rotation.z=-A*Math.sin(F);J.forEach((j,i)=>{j.scale.x=sens<0?-1:1;j.position.y=yb+Math.max(0,(i?1:-1)*Math.cos(F))*A*34});
    const saut=Math.abs(Math.sin(F))*A*22,resp=Math.sin(t*2.6+(o.rang||0))*.7;c.position.y=saut;c.rotation.z=(resp+(am?Math.cos(F)*3.2*am*2:0)+(s.tete||0))*Math.PI/180;
    AIG.forEach(m=>m.rotation.z=-Math.PI*2*(q.heure?q.heure(t):-t*.9)*m.userData.k/12);
    const yy=q.sol!=null?(s.sol??q.sol)-o.h*s.s+(s.dy||0):s.y;G.position.set(X(s.x),Y(yy-(s.saut||0)),s.z);G.rotation.set(s.rx,s.ry,s.r*Math.PI/180);G.scale.setScalar(Math.max(s.s,.001))};O.push(o);
  // un bruit de pas à chaque demi-cycle, tant qu'il se voit
  o.bruits=T=>{let av=null;for(let t=Math.max(0,o.de);t<Math.min(T,o.a);t+=1/60){const s=etat(o,t),v=(etat(o,t+.02).x-s.x)/.02;if(Math.abs(v)<120||s.x<-260||s.x>1340){av=null;continue}const n=Math.floor(s.x/(q.pas||PAS));if(av!==null&&n!==av)son(t,'pas',.34*(q.volume??1),cl((s.x-540)/700,-.7,.7));av=n}};return o}
// fil de laine orange : relie des points, se tend de p=0 à 1
export function fil(pts,q={}){const c=new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(X(p[0]),Y(p[1]),p[2]||0)),false,'catmullrom',q.tension??.15);const N=q.n||140,g=new THREE.TubeGeometry(c,N,q.e||6,7,false);const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:q.col||'#d97757',roughness:.9}));m.castShadow=true;m.position.z=q.z??40;const G=new THREE.Group();G.add(m);racine.add(G);const o={f:G,rang:q.rang??8,fn:q.fn,c};gestes(o,{...q,x:540,y:960,z:0});o.pos=s=>{g.setDrawRange(0,Math.round(N*cl(s.p??0))*7*6);G.position.z=0};O.push(o);return o}
export const souligne=(pts,q={})=>{const G=new THREE.Group();racine.add(G);const m=trait(pts.map(p=>[X(p[0]),Y(p[1])]),q.e||10,G,q.z??60,q.col);const o={f:G,rang:q.rang??9,fn:q.fn};gestes(o,{...q,x:540,y:960,z:0});o.pos=s=>{m.trace(s.p??0);G.position.set(s.dx||0,-(s.dy||0),0)};O.push(o);return o};
export const libre=(G,q={})=>{racine.add(G);const o={f:G,rang:q.rang??5,fn:q.fn};gestes(o,q);o.pos=q.pos||(s=>{G.position.set(X(s.x),Y(s.y),s.z);G.rotation.set(s.rx,s.ry,s.r*Math.PI/180);G.scale.setScalar(Math.max(s.s,.001))});O.push(o);return o};
export const camera=k=>{CAM=range(k)};
let der='';
function sous(SUB,t){const s=SUB.find(s=>t>=s[0]&&t<s[1]);const h=s?s[2].split('|').map(l=>`<span class="l">${l.replace(/ ([?!:;»])/g,'\u202f$1').replace(/« /g,'«\u202f').replace(/\*(.+?)\*/g,'<b>$1</b>')}</span>`).join('<br>'):'';if(h!==der){const e=document.getElementById('sub');e.innerHTML=h;der=h}}
export async function jouer(film,T){const F=await import('/film.js');await document.fonts.load('50px Frappe');const liste=(await (await fetch('/liste.json')).json());
  await P.init(document.getElementById('c'),liste,F.fond||'#f6eedd');racine=new THREE.Group();P.scene.add(racine);F.default(T.S,T);for(const o of O)if(o.bruits)o.bruits(T.total);
  const etcam=t=>etat({d:{x:540,y:960,zoom:1,tilt:0,pan:0,roll:0},k:CAM},t);
  window.__etat=()=>({total:T.total,sons:SONS.sort((a,b)=>a[0]-b[0])});
  window.__setTime=t=>{for(const o of O){const v=t>=o.de&&t<o.a;o.f.visible=v;if(!v)continue;const s=etat(o,t);if(o.fn)o.fn(o,s,t);o.pos(s,t);o.f.userData.rang=o.rang}
    const c=etcam(t);P.soleilY(c.tilt>.05?mix(1900,-1300,cl(c.tilt/.66)):1900);P.cam(c.x,c.y,c.zoom,c.tilt,c.pan,c.roll*Math.PI/180);sous(T.SUB,t);P.rendre([racine])};
  window.__setTime(0);window.READY=true}

// Socle des films « styles animés » : tout dépend de t seul.
import {cl,mix,seg,io,out,inn,pose,rebond,son,fr,alea,film} from '/libre/libre.js';import {met,quand,secoue,flot} from '/libre/dom.js';import {titres} from './titres.js';
export {cl,mix,seg,io,out,inn,pose,rebond,son,fr,alea,film,met,quand,secoue,flot,titres};
export const E=(h='',s='',p=document.body,c='a')=>{const e=document.createElement('div');e.className=c;e.innerHTML=h;e.style.cssText=s;p.append(e);return e},$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
export const fond=(a,c,e)=>E('',`background:radial-gradient(1100px 1100px at 50% 40%,${a},${c} 60%,${e})`,document.body,'fd'),scn=(s='')=>E('',s,document.body,'scn');
export const on=(e,v)=>{e.style.display=v?'block':'none';return v};
// arrivée avec élan / départ, bosse 0→1→0
export const vi=(t,a,d=.42)=>t<a?0:pose(seg(t,a,a+d)),fin=(t,b,d=.25)=>inn(seg(t,b-d,b)),bos=(t,a,d=.4)=>Math.sin(Math.PI*seg(t,a,a+d));
// trait qui se dessine (path avec pathLength=1)
export const trace=(e,p)=>{e.style.strokeDasharray='1 1.02';e.style.strokeDashoffset=1-cl(p);e.style.visibility=p<=.002?'hidden':'visible'};
export const lettres=e=>{e.innerHTML=[...e.textContent].map(c=>`<span style="display:inline-block;white-space:pre">${c}</span>`).join('');return[...e.children]};
export const txt=(e,h)=>{if(e.v!==h){e.v=h;e.innerHTML=h}};
export const nb=(n,d=0)=>n.toFixed(d).replace('.',',').replace(/\B(?=(\d{3})+(?!\d))/g,'\u202f');
export const logo=(n,s=100)=>`<img src="/o/logos/${n}.svg" style="width:${s}px;height:${s}px;object-fit:contain;display:block">`;
export const pret=()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>console.error('image',i.src))));
// titres du film : tetes([[début, "ligne|*surlignée*"], …]) ; chaque titre tient jusqu'au suivant
export const tetes=(L,s='')=>{const h=document.createElement('h1');h.style.cssText=s;document.body.append(h);return titres(h,L.map((x,i)=>[i?x[0]-.05:0,(L[i+1]?.[0]??999)-.05,x[1]]))};
// appel à l'action commun : barre de commentaire tapée puis envoyée. appel(mot, x, y) → (t, début, envoi)
export const appel=(mot,y=640,c='#F2674E',p=document.body,s='')=>{const e=E(`<span style="flex:1;padding-left:20px;font:900 ${mot.length>9?78:92}px/1 'Inter Display';letter-spacing:-.05em;white-space:nowrap"></span><i style="width:138px;height:138px;border-radius:50%;background:${c};display:grid;place-items:center;flex:none"><svg style="position:static" width="74" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20V4M5 11l7-7 7 7"/></svg></i>`,`left:80px;top:${y}px;width:920px;height:190px;border-radius:95px;background:#fff;display:flex;align-items:center;padding:0 26px 0 40px;box-shadow:0 44px 60px -28px rgba(50,40,110,.5),inset 0 0 0 3px #fff;${s}`,p);
 e.r=(t,a,b)=>{const u=vi(t,a,.4),n=Math.round(mot.length*seg(t,a+.2,b-.12));txt(e.firstChild,mot.slice(0,n)+(Math.floor(t*4)%2&&t<b?'<span style="color:#b9bccd;font-weight:400">|</span>':''));met(e,{y:(1-u)*300,o:cl(u*2),s:1+.05*bos(t,b,.3)});e.lastChild.style.transform=`scale(${1-.2*bos(t,b-.04,.22)})`};return e};

// Boîte à outils d'un film libre : temps, allures, sous-titres, bruits. film.html importe ceci et appelle film({...}).
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>cl((t-a)/(b-a));
export const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,out=x=>1-Math.pow(1-x,3),inn=x=>x*x*x;
export const pose=x=>{const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
export const rebond=x=>x<=0?0:x>=1?1:1-Math.pow(2,-9*x)*Math.cos(x*13);
const AL={io,out,in:inn,pose,rebond,lin:x=>x};
// valeur qui suit des clés : suite(t, v0, [[t0, durée, v1, allure], …])
export const suite=(t,v0,k)=>{let v=v0;for(const[a,d,b,e]of k){if(t<a)break;v=mix(v,b,(AL[e]||io)(d?seg(t,a,a+d):1))}return v};
export const alea=s=>()=>((s=(s*16807)%2147483647)-1)/2147483646;
export const fr=s=>s.replace(/ ([?!;»])/g,'\u202f$1').replace(/ :/g,'\u00a0:').replace(/« /g,'«\u202f').replace(/(\d) €/g,'$1\u202f€').replace(/(\d) (\d{3})/g,'$1\u202f$2');
const SONS=[];export const son=(t,nom,volume=.6,pan=0)=>{SONS.push([t,nom,volume,pan])};
let T,der=null;
// sous-titres : « ligne|ligne », *mot fort*. Style à définir dans film.html (#sub, #sub .l, #sub b)
export const sousTitre=t=>{const s=T.SUB.find(s=>t>=s[0]&&t<s[1]);const h=s?s[2].split('|').map(l=>`<span class="l">${fr(l).replace(/\*(.+?)\*/g,'<b>$1</b>')}</span>`).join('<br>'):'';if(h!==der){const e=document.getElementById('sub');if(e)e.innerHTML=h;der=h}};
// film({prepare: async (S,T)=>{}, image:(t,S,T)=>{}}) ; S.scene / S.scene_f = début et fin de chaque phrase. image() doit dépendre de t seul (rendu dans le désordre).
export async function film({prepare,image,sous=true}){try{T=await(await fetch('/temps.json')).json();await document.fonts.ready;const f=[...document.fonts].map(x=>x.load().catch(()=>{}));await Promise.all(f);await prepare?.(T.S,T);
  window.__etat=()=>({total:T.total,sons:SONS.sort((a,b)=>a[0]-b[0])});window.__setTime=t=>{image(t,T.S,T);if(sous)sousTitre(t)};window.__setTime(0);window.READY=true}catch(e){console.error(e.stack);window.ERR=e.message}}

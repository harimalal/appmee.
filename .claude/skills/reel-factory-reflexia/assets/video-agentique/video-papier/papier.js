// Moteur papier : tout est une feuille (maillage plié, texture imprimée, ombre portée réelle). 1 unité = 1 px à l'écran quand z = 0.
import * as THREE from 'three';
export {THREE};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), mix=(a,b,t)=>a+(b-a)*t;
export const seg=(t,a,b)=>cl((t-a)/(b-a));
export const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, out=x=>1-Math.pow(1-x,3), inn=x=>x*x*x;
export const pose=x=>{const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
export const X=x=>x-540, Y=y=>960-y;            // pixels écran -> monde
export const FOV=24, DZ=960/Math.tan(FOV/2*Math.PI/180);
export let renderer,scene,camera,soleil,idx={},dec={};
let mini;const TX={},ld=new THREE.TextureLoader();
export async function init(canvas,noms,couleur='#f6eedd'){
  idx=await (await fetch('tex/index.json')).json();
  dec=await (await fetch('/moteur/troupe/decoupes.json')).json();
  renderer=new THREE.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true});
  renderer.setPixelRatio((+(new URLSearchParams(location.search).get('w')||1080))/1080);renderer.setSize(1080,1920,false);renderer.toneMapping=THREE.NoToneMapping;
  renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFShadowMap;
  scene=new THREE.Scene();scene.background=new THREE.Color(couleur);
  camera=new THREE.PerspectiveCamera(FOV,1080/1920,200,12000);
  const amb=new THREE.AmbientLight('#fffaf4',1.86);amb.layers.enableAll();scene.add(amb);
  soleil=new THREE.DirectionalLight('#fffaf2',1.86);soleil.position.set(-1500,1900,3000);soleil.castShadow=true;
  soleil.shadow.mapSize.set(3072,3072);Object.assign(soleil.shadow.camera,{left:-1150,right:1150,top:1500,bottom:-1500,near:200,far:7000});
  soleil.shadow.radius=3.4;soleil.shadow.bias=-.0006;soleil.shadow.normalBias=1.2;soleil.layers.enableAll();scene.add(soleil,soleil.target);renderer.autoClear=false;mini=new THREE.WebGLRenderTarget(8,8);
  const L=[...new Set([...noms,'bosse'])];
  await Promise.all(L.map(n=>new Promise(r=>ld.load(n in dec||n==='bosse'?`/moteur/troupe/${n}.png`:`tex/${n}.png`,t=>{t.anisotropy=8;if(n!=='bosse')t.colorSpace=THREE.SRGBColorSpace;else t.wrapS=t.wrapT=THREE.RepeatWrapping;TX[n]=t;r()},0,()=>{console.error('manque',n);r()}))));
}
export const tex=n=>TX[n];
export const taille=n=>idx[n]||[TX[n].image.width,TX[n].image.height];
export function matiere(n,o={}){
  const b=TX.bosse.clone();b.wrapS=b.wrapT=THREE.RepeatWrapping;const [w,h]=o.wh||taille(n);b.repeat.set(w/560,h/560);b.offset.set((w*7%97)/97,(h*3%89)/89);b.needsUpdate=true;
  return new THREE.MeshStandardMaterial({map:n?TX[n]:null,color:o.color||'#fff',roughness:.96,metalness:0,bumpMap:b,bumpScale:o.bosse??2.2,side:o.side??THREE.DoubleSide,
    ...(o.ajour===false?{}:{alphaTest:.5,alphaToCoverage:true}),...(o.mat||{})});
}
// feuille : w x h, ancrée au centre ; f.forme(fn) la plie : fn(x,y) -> [x,y,z]
export class Feuille extends THREE.Group{
  constructor(n,{w,h,nx=24,ny=24,dos=null,bombe=null,ajour,bosse,mat,parent}={}){super();
    const s=taille(n),q=dec[n];w??=s[0];this.ox=this.oy=0;if(q){const k=w/q.w;this.ox=q.dx*k;this.oy=-q.dy*k;w=s[0]*k}h??=w*s[1]/s[0];this.w=w;this.h=h;
    this.geo=new THREE.PlaneGeometry(w,h,nx,ny);this.geo.translate(this.ox,this.oy,0);this.base=this.geo.attributes.position.array.slice();
    this.m=new THREE.Mesh(this.geo,matiere(n,{ajour,bosse,mat,wh:[w,h],side:dos?THREE.FrontSide:THREE.DoubleSide}));
    this.m.castShadow=this.m.receiveShadow=true;this.m.material.shadowSide=THREE.DoubleSide;this.add(this.m);
    if(dos){const g=this.geo.clone();const u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setX(i,1-u.getX(i));this.geo2=g;this.d=new THREE.Mesh(g,matiere(dos,{ajour,bosse,wh:[w,h],side:THREE.BackSide}));this.d.receiveShadow=true;this.add(this.d)}
    if(bombe)this.bombe(bombe);(parent||scene).add(this);}
  forme(fn){const p=this.geo.attributes.position,b=this.base;for(let i=0;i<p.count;i++){const v=fn(b[i*3],b[i*3+1]);p.setXYZ(i,v[0],v[1],v[2])}p.needsUpdate=true;this.geo.computeVertexNormals();
    if(this.geo2){this.geo2.attributes.position.copy(p);this.geo2.attributes.position.needsUpdate=true;this.geo2.attributes.normal.copy(this.geo.attributes.normal);this.geo2.attributes.normal.needsUpdate=true}return this}
  // bords relevés, comme un papier à peine collé
  bombe(a,ph=0){const {w,h}=this;return this.forme((x,y)=>{const u=(x-this.ox)/w*2,v=(y-this.oy)/h*2;return[x,y,a*(.16+.55*Math.pow(Math.abs(u),3)*(1+.5*Math.sin(v*2+ph))+.6*Math.pow(Math.abs(v),3)*(1+.5*Math.sin(u*2.4+ph*1.7)))]})}
  // page qui tourne autour de son bord gauche, p de 0 à 1
  tourne(p,k=1.1){const {w,h}=this,N=40;const pr=[[0,0]];let x=0,z=0;for(let i=1;i<=N;i++){const d=i/N,ph=Math.PI*io(cl(p*(1+k)-k*(1-d)));x+=Math.cos(ph)*w/N;z+=Math.sin(ph)*w/N;pr.push([x,z])}
    return this.forme((X0,Y0)=>{const u=(X0+w/2)/w*N,i=Math.min(N-1,Math.floor(u)),f=u-i;return[-w/2+mix(pr[i][0],pr[i+1][0],f),Y0,mix(pr[i][1],pr[i+1][1],f)+.5]})}
  // pli accordéon : n volets, a = angle
  accordeon(n,a,axe='x'){const L=(axe==='x'?this.w:this.h),l=L/n,c=Math.cos(a),s=Math.sin(a);const f=t=>{const u=(t+L/2)/l,i=Math.min(n-1,Math.floor(u+1e-6)),r=u-i;return[(u-n/2)*l*c,(i%2?1-r:r)*l*s]};
    return this.forme((x,y)=>{if(axe==='x'){const q=f(x);return[q[0],y,q[1]]}const q=f(y);return[x,q[0],q[1]]})}
  a(x,y,z=0,r=0,s=1){this.position.set(X(x),Y(y),z);this.rotation.z=r*Math.PI/180;this.scale.setScalar(Math.max(s,.001));return this}
}
// voile : l'impression pâlit vers la couleur du papier, sous y0 (0 = bas de page, 1 = haut)
export function voile(f,hex,y0=1){const u={value:0},c={value:new THREE.Color(hex)};f.m.material.onBeforeCompile=s=>{s.uniforms.uV=u;s.uniforms.uC=c;s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uV;uniform vec3 uC;').replace('#include <map_fragment>',`#include <map_fragment>\ndiffuseColor.rgb=mix(diffuseColor.rgb,uC,uV*smoothstep(${(y0+.02).toFixed(3)},${y0.toFixed(3)},vMapUv.y));`)};f.m.material.customProgramCacheKey=()=>'voile'+y0;f.pale=v=>{u.value=v};return f}
// encre qui s'imprime lettre à lettre : L = bords droits de chaque lettre, ligne par ligne (0..1)
export function encre(f,L){const n=L.length,u={value:new THREE.Vector2()},z={value:0},tot=L.reduce((a,l)=>a+l.length,0);f.m.material.onBeforeCompile=s=>{s.uniforms.uP=u;s.uniforms.uZ=z;s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec2 uP;uniform float uZ;').replace('#include <map_fragment>',`#include <map_fragment>\n{float l=floor((1.-vMapUv.y)*${n.toFixed(1)});if(l>uP.x||(l==uP.x&&vMapUv.x>uP.y))diffuseColor.a=0.;else if(uZ>0.&&l==uP.x&&vMapUv.x>uP.y-uZ)diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.69,.18,.09),.9);}`)};f.m.castShadow=false;f.m.material.customProgramCacheKey=()=>'encre'+n;
  f.encre=(p,frais=0)=>{let k=Math.floor(cl(p)*tot),l=0;while(l<n-1&&k>=L[l].length){k-=L[l].length;l++}const x=k<=0?0:L[l][Math.min(k,L[l].length)-1]+.002;u.value.set(l,x);z.value=frais&&k>1?x-L[l][Math.min(k,L[l].length)-2]:0;return[(x-.5)*f.w,f.h*(.5-(l+.5)/n)]};return f}
// trait de crayon gras : se trace de p=0 à 1
export function trait(pts,larg,parent,z=36,col='#d97757'){const c=new THREE.CatmullRomCurve3(pts.map(q=>new THREE.Vector3(q[0],q[1],0))),N=90,P=[],I=[];
  for(let i=0;i<=N;i++){const t=i/N,a=c.getPoint(t),d=c.getTangent(t),w=larg*(.62+.38*Math.sin(t*3.1))*(1+.13*Math.sin(t*61)+.09*Math.sin(t*137))/2;P.push(a.x-d.y*w,a.y+d.x*w,0,a.x+d.y*w,a.y-d.x*w,0);if(i<N)I.push(2*i,2*i+1,2*i+2,2*i+1,2*i+3,2*i+2)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:col,side:THREE.DoubleSide}));m.position.z=z;parent.add(m);
  m.trace=p=>{m.visible=p>0;g.setDrawRange(0,6*Math.round(N*cl(p)))};return m}
export function cam(x,y,zoom=1,tilt=0,pan=0,roll=0){const d=DZ/zoom,cx=X(x),cy=Y(y);camera.position.set(cx+Math.sin(pan)*d*Math.cos(tilt),cy-Math.sin(tilt)*d,Math.cos(tilt)*Math.cos(pan)*d);camera.up.set(Math.sin(roll),Math.cos(roll),0);camera.lookAt(cx,cy,0);
  soleil.target.position.set(cx,cy,0);soleil.position.set(cx-1500,cy+jour,3000)}
// hauteur du soleil dans le plan : passe devant quand la caméra s'incline (sinon les faces verticales sont dans l'ombre)
let jour=1900;export const soleilY=v=>{jour=v};

// Ordre d'empilement explicite : chaque papier a un rang (userData.rang), chaque plan aussi (groupe.userData.plan).
// Les ombres viennent des vraies hauteurs ; l'affichage, lui, suit la pile. Un papier posé dessus ne peut plus être traversé par un papier du dessous.
export function rendre(groupes){
  const L=[];for(const g of groupes)if(g.visible)for(const o of g.children)if(o.visible)L.push([(g.userData.plan||0)*100+(o.userData.rang||0),o]);
  const R=[...new Set(L.map(x=>x[0]))].sort((a,b)=>a-b);if(R.length>31)throw new Error('trop de couches '+R.length);
  for(const [k,o] of L){const c=R.indexOf(k)+1;o.traverse(m=>m.layers.set(c))}
  const s=renderer.shadowMap;s.autoUpdate=false;s.needsUpdate=true;camera.layers.enableAll();renderer.setRenderTarget(mini);renderer.clear();renderer.render(scene,camera);
  renderer.setRenderTarget(null);const bg=scene.background;renderer.setClearColor(bg);renderer.clear();scene.background=null;
  R.forEach((_,i)=>{camera.layers.set(i+1);renderer.clearDepth();renderer.render(scene,camera)});scene.background=bg;camera.layers.enableAll()}

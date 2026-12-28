"""python3 decoupe.py (depuis src-images) -> ../troupe/*.png + decoupes.json. Photo sur fond vert -> découpe de journal : encre tramée sur papier blanc cassé, liseré blanc coupé aux ciseaux (facettes)."""
import cv2, numpy as np, os
from scipy import ndimage as ndi
INK=np.array([0x1e,0x1a,0x17],float); PAP=np.array([0xfb,0xf6,0xea],float)
OUT='../troupe'; os.makedirs(OUT,exist_ok=True)
def key(im):
    b,g,r=[im[...,i].astype(float) for i in range(3)]
    ex=g-np.maximum(r,b)
    a=np.clip(1-(ex-14)/22,0,1)
    return a
def halftone(g,cell=9,ang=45):
    h,w=g.shape; y,x=np.mgrid[0:h,0:w].astype(float); t=np.deg2rad(ang)
    u=(x*np.cos(t)+y*np.sin(t))*np.pi/cell; v=(-x*np.sin(t)+y*np.cos(t))*np.pi/cell
    s=(np.cos(u)*np.cos(v)+1)/2           # damier de points
    d=1-g
    # seuil doux : bord antialiase
    k=(s-(1-d))*cell/1.7
    return np.clip(k+.5,0,1)               # 1 = encre
def facette(mask,bord,eps):
    m=(ndi.distance_transform_edt(mask<.5)<bord).astype(np.uint8)
    m=ndi.binary_fill_holes(m).astype(np.uint8)
    n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(c,key=cv2.contourArea); p=cv2.approxPolyDP(c,eps,True)
    o=np.zeros((m.shape[0]*2,m.shape[1]*2),np.uint8); cv2.fillPoly(o,[p*2],255,cv2.LINE_AA)
    return cv2.resize(o,(m.shape[1],m.shape[0]),interpolation=cv2.INTER_AREA)/255.
META={}
def prolonge(im,a,axes,marge):
    # axes : liste de (x0,x1,(dx,dy)) = bande de départ et direction du bras vers l'extérieur ; marge = (gauche, haut, droite, bas)
    g,h,d,b=marge;H,W=a.shape;I=np.zeros((H+h+b,W+g+d,3),np.uint8);A=np.zeros((H+h+b,W+g+d));I[h:h+H,g:g+W]=im;A[h:h+H,g:g+W]=a
    yy,xx=np.mgrid[0:H+h+b,0:W+g+d];X=xx-g;Y=yy-h;dehors=(X<3)|(X>W-4)|(Y<3)|(Y>H-4)
    for x0,x1,(ux,uy) in axes:
        n=np.hypot(ux,uy);ux/=n;uy/=n;K=np.zeros(X.shape)
        lim=lambda v,u,m:np.where((v<3)&(u<0),(v-3)/u,np.where((v>m-4)&(u>0),(v-(m-4))/u,0))
        k=np.maximum(lim(X,ux,W),lim(Y,uy,H));z=dehors&(k>0)
        per=70.;r=np.abs((k%(2*per))-per);r=per-r                # aller-retour le long du bras : le tissu continue sans rayures
        def pr(c,m):return np.clip(np.rint(c),3,m-4).astype(int)
        bx=X-ux*k;by=Y-uy*k;ok=z&(bx>=2.5)&(bx<=W-3.5)&(by>=2.5)&(by<=H-3.5)&(bx>=x0)&(bx<=x1)
        ax,ay=pr(bx,W),pr(by,H);tx,ty=pr(bx-ux*r,W),pr(by-uy*r,H)
        A[ok]=a[ay,ax][ok];I[ok]=im[ty,tx][ok];mauvais=ok&(a[ty,tx]<.6);I[mauvais]=im[ay,ax][mauvais]
    return I,A
def go(src,nom,box=None,larg=1100,cell=9,bord=15,eps=3.2,gamma=1.0,trou='encre',masque=None,garde=False,bras=None,marge=(0,0,0,0)):
    im=cv2.imread(f'{src}.png'); a=key(im)
    if masque is not None: a=a*masque(im.shape[:2])
    n,l,st,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8))
    k=1+np.argmax(st[1:,4]); a=a*(ndi.binary_dilation(l==k,iterations=3))
    ys,xs=np.where(a>.5)
    if box is None: box=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    x0,y0,x1,y1=box; s=larg/(x1-x0); pad=int(bord*1.8); ORG=((x1-x0)*s+2*pad,(y1-y0)*s+2*pad,(x0+x1)/2,(y0+y1)/2)
    if bras:
        # la photo coupe le bras au bord : bords haut/bas de l'image source
        im,a=prolonge(im,a,bras,marge); ys,xs=np.where(a>.5); nb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
        ORG=ORG[:2]+(ORG[2]+marge[0],ORG[3]+marge[1]); x0,y0,x1,y1=nb; larg=int((x1-x0)*s)
    META[nom]=dict(w=ORG[0],dx=((x0+x1)/2-ORG[2])*s,dy=((y0+y1)/2-ORG[3])*s)
    im=im[y0:y1,x0:x1]; a=a[y0:y1,x0:x1]
    sz=(larg,int((y1-y0)*s)); im=cv2.resize(im,sz,interpolation=cv2.INTER_LANCZOS4); a=cv2.resize(a.astype(np.float32),sz,interpolation=cv2.INTER_CUBIC).clip(0,1)
    im=cv2.copyMakeBorder(im,pad,pad,pad,pad,cv2.BORDER_REPLICATE); a=cv2.copyMakeBorder(a,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=0)
    b,g,r=[im[...,i].astype(float) for i in range(3)]; Y=.35*r+.35*np.minimum(g,np.maximum(r,b))+.3*b
    val=Y[a>.6]; lo,hi=np.percentile(val,[1.5,98]); T=np.clip((Y-lo)/(hi-lo),0,1)
    fl=cv2.GaussianBlur(T,(0,0),ORG[0]/90); T=np.clip(T+.55*(T-fl),0,1)**gamma
    T=.04+.95*T
    plein=ndi.binary_fill_holes(a>.5); 
    if trou=='encre': T=np.where((a<.5)&plein,.06,T); a=np.maximum(a,plein*1.)
    ink=.72*halftone(T,cell)+.28*(1-T); ink*=a
    al=facette(a,bord,eps) if not garde else a
    if trou=='perce':
        tr=ndi.binary_fill_holes(a>.5)&(a<.5);n,l,st,_=cv2.connectedComponentsWithStats(tr.astype(np.uint8))
        for q in range(1,n):
            if st[q,4]>4000:
                d=ndi.distance_transform_edt(l==q);al=np.minimum(al,1-np.clip(d-9,0,1))
    rgb=PAP+(INK-PAP)*ink[...,None]
    out=np.dstack([rgb[...,::-1],al*255]).clip(0,255).astype(np.uint8)
    # couleur du liseré prolongée sous la transparence (pas de frange)
    out[al<=0,:3]=PAP[::-1]
    cv2.imwrite(f'{OUT}/{nom}.png',out); print(nom,out.shape)
    return out
go('jambe','jambe',larg=230,cell=7,bord=9,gamma=.62)
go('colis','colis',larg=900,cell=9,gamma=.9)
go('appareil','appareil',larg=900,cell=9,gamma=.75)
go('oeil','oeil',larg=900,cell=9,gamma=.95)
go('telephone','telephone',larg=900,cell=9,gamma=.7)
go('combine','combine',larg=1000,cell=9,gamma=.7)
go('portefeuille','portefeuille',larg=900,cell=9,gamma=.8)
go('piece','piece',larg=420,cell=7,bord=9,gamma=.9)
go('reveil','reveil',larg=900,cell=9,gamma=.9,trou='perce')
go('sac','sac',larg=900,cell=9,gamma=.95,trou='perce')
go('ordi','ordi',larg=1000,cell=9,gamma=1.5)
go('perroquet','perroquet',larg=900,cell=9,gamma=.8)
go('rouleau','rouleau',larg=900,cell=9,gamma=.85,trou='perce')
go('presse','presse',larg=900,cell=9,gamma=.65)
half=lambda g:(lambda sh:np.where(np.arange(sh[1])[None,:]<sh[1]/2,1,0)*np.ones(sh) if g else np.where(np.arange(sh[1])[None,:]>=sh[1]/2,1,0)*np.ones(sh))
go('mains','main_g',masque=half(True),larg=640,cell=10,bras=[(0,600,(-.33,1))],marge=(250,0,0,420))
go('mains','main_d',masque=half(False),larg=640,cell=10,bras=[(600,1200,(.33,1))],marge=(0,0,250,420))
go('doigt','doigt',larg=560,cell=10,gamma=.9,bras=[(0,896,(0,-1))],marge=(0,700,0,0))
go('geste','geste',larg=640,cell=10,gamma=.9,bras=[(0,896,(.2,1))],marge=(0,0,250,500))
go('tasse','tasse',larg=1500,cell=10,gamma=.9,bras=[(0,600,(-.62,.78)),(600,1200,(.62,.78))],marge=(420,0,420,520))
# ciseaux : deux branches autour de la vis (pivot dans l'image source)
im=cv2.imread('ciseaux.png'); H,W=im.shape[:2]
px,py=int(180/366*W),int(242/490*H)
def branche(k):
    P=lambda L:np.array([[x/366*W,y/490*H] for x,y in L],np.int32)
    def f(sh):
        m=np.zeros(sh,np.uint8)
        cv2.fillPoly(m,[P([[140,192],[215,192],[215,262],[140,262]])],1)   # charniere : dans les deux branches
        if k: cv2.fillPoly(m,[P([[0,0],[185,0],[186,195],[140,195]])],1); cv2.fillPoly(m,[P([[178,255],[366,230],[366,490],[205,490]])],1)
        else: cv2.fillPoly(m,[P([[186,0],[366,0],[230,195],[186,195]])],1); cv2.fillPoly(m,[P([[0,230],[178,255],[178,290],[190,490],[0,490]])],1)
        return m.astype(float)
    return f
box=(int(80/366*W),int(50/490*H),int(290/366*W),int(440/490*H))
go('ciseaux','cis_a',box=box,masque=branche(1),larg=560,cell=9,gamma=.8,trou='perce')
go('ciseaux','cis_b',box=box,masque=branche(0),larg=560,cell=9,gamma=.8,trou='perce')
print('pivot',px,py,box)

import json;json.dump(META,open(OUT+'/decoupes.json','w'))

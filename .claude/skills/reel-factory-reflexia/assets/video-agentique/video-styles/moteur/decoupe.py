"""Détoure les objets des feuilles sur fond vert → img/<nom>.png"""
import cv2,numpy as np,os,sys
D=os.path.abspath(sys.argv[1])+'/img/'  # decoupe.py <dossier du film> ; N = noms, dans l'ordre haut gauche, haut droite, bas gauche, bas droite
N={'a':['micro','chrono','levres','oreille'],'b':['machine','cornet','main','cassette']}
for f,n in N.items():
    im=cv2.imread(D+f'feuille-{f}.png').astype(np.float32);h,w=im.shape[:2];b,g,r=cv2.split(im);v=g-np.maximum(b,r)
    al=np.clip(1-(v-20)/70,0,1);g=np.minimum(g,np.maximum(b,r)+2);im=cv2.merge([b,g,r]);k,L,st,_=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8))
    for i in range(1,k):
        x,y,ww,hh,a=st[i]
        if a<h*w*.01: continue
        nom=n[(x+ww/2>w/2)+2*(y+hh/2>h/2)];m=cv2.dilate((L==i).astype(np.uint8),np.ones((5,5)));o=np.dstack([im,al*m*255])[max(0,y-3):y+hh+3,max(0,x-3):x+ww+3].copy()
        if nom=='machine': # marque effacée
            H,W=o.shape[:2];y0,y1,x0,x1=[int(q) for q in(.535*H,.60*H,.36*W,.68*W)];o[y0:y1,x0:x1,:3]=cv2.GaussianBlur(np.minimum(o[y0:y1,x0:x1,:3],46),(0,0),3)
        cv2.imwrite(D+nom+'.png',o.clip(0,255).astype(np.uint8));print(nom,o.shape)

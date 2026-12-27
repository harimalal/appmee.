"""Relief et grain du papier, raccordables. python3 grain.py"""
import numpy as np
from scipy import ndimage as ndi
from PIL import Image
r=np.random.default_rng(3);N=512
def n(s):x=ndi.gaussian_filter(r.standard_normal((N,N)),s,mode='wrap');return x/x.std()
h=.5*n(.8)+.8*n(2.2)+.5*n(6)
h=(h-h.min())/(h.max()-h.min());Image.fromarray((h*255).astype('uint8')).save('../troupe/bosse.png')
g=n(.6)*.6+n(3)*.5;a=np.clip(np.abs(g)*11,0,40).astype('uint8');c=np.where(g>0,255,40).astype('uint8');Image.fromarray(np.dstack([c,c,c,a])).save('../troupe/grain.png')

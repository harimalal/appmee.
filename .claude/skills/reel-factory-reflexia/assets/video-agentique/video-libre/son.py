"""Son d'un film en papier : voix + un bruit par geste, aucune musique, fin nette. python3 son.py <dossier film> <sortie.mp4>"""
import json,sys,subprocess,wave,re,numpy as np
from scipy.signal import butter,sosfilt,resample_poly
from scipy.io import wavfile
D,OUT=sys.argv[1:3];J=json.load(open(D+'/tex/sons.json'));SR=48000;N=int(SR*J['total']);r=np.random.default_rng(39);fx=np.zeros((N,2))
tt=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b,o=2):return sosfilt(butter(o,[a,min(b,23000)],'band',fs=SR,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
no=lambda d:r.standard_normal(int(d*SR))
def put(t,x,g=1,p=0,dst=None):
    dst=fx if dst is None else dst;i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];a=(p+1)*np.pi/4;dst[i:i+len(x),0]+=x*g*np.cos(a)*1.3;dst[i:i+len(x),1]+=x*g*np.sin(a)*1.3
nrm=lambda x:x/(np.abs(x).max()+1e-9)
def frappe(): # marteau sur papier + caisse
    t=tt(.13);f=r.uniform(.93,1.07);return nrm(bp(no(.13),1800,7000)*np.exp(-t*170)+.8*np.sin(2*np.pi*310*f*t)*np.exp(-t*70)+.55*np.sin(2*np.pi*128*f*t)*np.exp(-t*42)+.25*np.sin(2*np.pi*2450*f*t)*np.exp(-t*90))
def cloche(f=2350,d=1.1):
    t=tt(d);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,a,k in((1,1,4.2),(2.76,.45,8),(5.4,.2,14)))/1.6
def papier(d=.45,a=900,b=7000,froisse=.5): # feuille qui glisse : souffle + craquements
    t=tt(d);env=np.sin(np.pi*np.clip(t/d,0,1)**.7)**1.6;x=bp(no(d),a,b)*env
    c=np.zeros(len(t))
    for _ in range(int(d*70*froisse)):
        i=r.integers(0,max(1,len(t)-500));k=np.exp(-np.arange(500)/r.uniform(20,90));c[i:i+500]+=r.standard_normal(500)*k*r.uniform(.2,1)*env[i]
    return nrm(x*.8+bp(c,1800,11000)*1.3)
def pose(g=1): # papier plaqué sur la table
    t=tt(.22);return nrm(bp(no(.22),500,5200)*np.exp(-t*55)+.9*np.sin(2*np.pi*(95+70*np.exp(-t*60))*t)*np.exp(-t*26))
def tampon():
    t=tt(.4);return nrm(1.2*np.sin(2*np.pi*(58+90*np.exp(-t*40))*t)*np.exp(-t*13)+.6*bp(no(.4),200,2600)*np.exp(-t*50))
def snip():
    t=tt(.19);fr=bp(no(.19),3200,12000)*(np.clip(t/.11,0,1)**1.5)*(t<.115);cl=np.where(t>=.115,np.exp(-(t-.115)*110),0)
    return nrm(fr*.7+cl*(np.sin(2*np.pi*4100*t)+.7*np.sin(2*np.pi*6350*t)+bp(no(.19),3000,12000)))
def pli(): # carton plié
    d=.26;t=tt(d);c=np.zeros(len(t))
    for _ in range(26):
        i=int(abs(r.normal(.07,.05))*SR)%(len(t)-900);c[i:i+900]+=r.standard_normal(900)*np.exp(-np.arange(900)/110)*r.uniform(.3,1)
    return nrm(bp(c,350,4200)+.6*np.sin(2*np.pi*170*t)*np.exp(-t*34))
def touche(): 
    t=tt(.1);f=r.uniform(.8,1.3);return nrm(bp(no(.1),1200,5200)*np.exp(-t*110)+.8*np.sin(2*np.pi*620*f*t)*np.exp(-t*75)+.4*np.sin(2*np.pi*1380*f*t)*np.exp(-t*95))
def clac():
    t=tt(.3);return nrm(np.sin(2*np.pi*(120+130*np.exp(-t*55))*t)*np.exp(-t*20)+.8*bp(no(.3),900,5200)*np.exp(-t*85))
def porcelaine():
    t=tt(.7);return nrm(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in((1890,1,11),(3120,.6,15),(4870,.35,22)))+.3*bp(no(.7),400,2000)*np.exp(-t*60))

def crayon(d=.45):
    t=tt(d);return nrm(bp(no(d),1500,5200)*(.55+.45*np.sin(2*np.pi*r.uniform(17,24)*t))*np.sin(np.pi*np.clip(t/d,0,1))**.5)
def pas(): # semelle de cuir
    t=tt(.12);f=r.uniform(.85,1.15);return nrm(bp(no(.12),700,3600)*np.exp(-t*95)+.8*np.sin(2*np.pi*170*f*t)*np.exp(-t*60))
def dechire(d=.42):
    t=tt(d);x=bp(no(d),1400,9500);g=np.repeat(r.uniform(.25,1,int(d*160)+1),SR//160+1)[:len(t)];return nrm(x*g*np.clip(t/.03,0,1)*np.clip((d-t)/.08,0,1))
def pageqtourne():return papier(.26,1100,8500,.8)
def piece():
    f=r.uniform(.92,1.1);t=tt(.45);return nrm(sum(a*np.sin(2*np.pi*q*f*t)*np.exp(-t*k) for q,a,k in((3650,1,13),(5480,.6,17),(8120,.3,26)))+.25*bp(no(.45),2000,9000)*np.exp(-t*120))
def reveil():
    t=tt(.75);m=(np.sin(2*np.pi*19*t)>0)*.8+.2;return nrm(sum(a*np.sin(2*np.pi*q*t) for q,a in((1760,1),(2630,.7),(4210,.35)))*m*np.clip((.75-t)/.12,0,1))
def tictac():
    t=tt(.05);return nrm(bp(no(.05),2200,8000)*np.exp(-t*190)+.4*np.sin(2*np.pi*2100*t)*np.exp(-t*150))
def tele(): # sonnerie de téléphone ancien, deux coups courts
    t=tt(.9);m=(np.sin(2*np.pi*22*t)>-.2)*1.;e=((t<.38)|(t>.5))*1.;return nrm((np.sin(2*np.pi*1180*t)+.8*np.sin(2*np.pi*1490*t)+.3*np.sin(2*np.pi*2960*t))*m*e*np.clip((.9-t)/.1,0,1))
def rideau():return papier(.95,180,2600,.15)
def ruban():return papier(.7,900,5200,.35)
def imprime():
    t=tt(.55);g=(np.sin(2*np.pi*34*t)>0)*1.;return nrm(bp(no(.55),900,5200)*(g*.8+.1)*np.clip((.55-t)/.05,0,1))
def flash():
    t=tt(.35);return nrm(bp(no(.35),900,9000)*np.exp(-t*60)+.6*np.sin(2*np.pi*(2600+1400*t/.35)*t)*np.exp(-t*14)*.25)
def boing():
    t=tt(.35);return nrm(np.sin(2*np.pi*(240+150*np.sin(2*np.pi*9*t)*np.exp(-t*7))*t)*np.exp(-t*11))
def frappes(n=1):return frappe()
B={k:v for k,v in globals().items() if callable(v) and k in('frappe','cloche','papier','pose','tampon','snip','pli','touche','clac','porcelaine','crayon','pas','dechire','piece','reveil','tictac','tele','rideau','ruban','imprime','flash','boing')}
B['page']=pageqtourne
# bruits propres au film : <dossier>/sons.py définit des fonctions sans argument qui rendent un tableau (SR=48000), avec les outils ci-dessus
import os
if os.path.exists(D+'/sons.py'):
    g=dict(globals());avant=set(g);exec(open(D+'/sons.py').read(),g);B.update({k:v for k,v in g.items() if k not in avant and callable(v)})
for t,n,g,p in J['sons']:
    if t<J['total']-.05: put(t,B[n](),g,p)
q=int(.2*SR);fx[-q:]*=np.linspace(1,0,q)[:,None]
v=np.zeros(N)
for k,t,d in J['voix']:
    try:w=wave.open(f"{D}/contenu-voix/{k}.wav")
    except FileNotFoundError:continue
    x=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(float)/32768;x=resample_poly(x,SR,w.getframerate());a=int(.03*SR);x[-a:]*=np.linspace(1,0,a);x[:a//3]*=np.linspace(0,1,a//3);i=int(t*SR);x=x[:N-i];v[i:i+len(x)]+=x
fx=np.clip(fx/ max(1,np.abs(fx).max())*.8,-1,1)*float(json.load(open(D+'/contenu.json')).get('bruits',1)) # contenu.json : "bruits": 0.8 baisse tous les bruits du film
wavfile.write(D+'/tex/voix.wav',SR,(np.clip(v,-1,1)*32767).astype('int16'));wavfile.write(D+'/tex/bruits.wav',SR,(fx*32767).astype('int16'))
G="[0:a]highpass=f=80,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=140,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,pan=stereo|c0=c0|c1=c0,asplit=2[v][k1];[1:a]volume=.62[f];[f][k1]sidechaincompress=threshold=0.05:ratio=2.4:attack=6:release=160[fd];[v][fd]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.89[m]"
I=['-i',D+'/tex/voix.wav','-i',D+'/tex/bruits.wav'];L='loudnorm=I=-14:TP=-1.5:LRA=11'
o=subprocess.run(['ffmpeg','-hide_banner','-nostats',*I,'-filter_complex',G+f';[m]{L}:print_format=json[o]','-map','[o]','-f','null','-'],capture_output=True,text=True).stderr
m=json.loads(o[o.rindex('{'):o.rindex('}')+1]);A=f"{L}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg','-y','-loglevel','error',*I,'-i',D+'/tex/muet.mp4','-filter_complex',G+f';[m]{A},aresample=48000[o]','-map','2:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(J['total']),'-movflags','+faststart',OUT],check=True)
print('son',len(J['sons']),'bruits',OUT)

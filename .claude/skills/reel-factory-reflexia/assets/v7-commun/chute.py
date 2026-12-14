import wave,struct,math,sys,subprocess,os
p=sys.argv[1]; tmp='/tmp/chute-%d.wav'%os.getpid()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-ac','1','-ar','24000',tmp],check=True)
w=wave.open(tmp); sr=w.getframerate(); n=w.getnframes(); d=w.readframes(n); s=struct.unpack('<%dh'%(len(d)//2),d)
win=int(.02*sr); prev=None; bad=[]
for i in range(0,len(s)-win,win):
    seg=s[i:i+win]; db=20*math.log10(math.sqrt(sum(x*x for x in seg)/win)/32768+1e-9)
    if prev is not None and prev-db>40 and prev>-20: bad.append(round(i/sr,2))
    prev=db
print('chutes brutales :', bad)
sys.exit(1 if bad else 0)

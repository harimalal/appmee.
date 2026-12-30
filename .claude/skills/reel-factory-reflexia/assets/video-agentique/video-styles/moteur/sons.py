# Bruits communs du lot (copiés dans chaque film par produire.sh) : courts, sans note tenue
def _e(t,k):return np.exp(-t*k)
def clic():
    t=tt(.09);return nrm(bp(no(.09),1800,8000)*_e(t,190)+.6*np.sin(2*np.pi*900*t)*_e(t,130))
def pop():
    t=tt(.12);f=r.uniform(.9,1.15);return nrm(np.sin(2*np.pi*(260*f*t+3.2*(1-_e(t,40))))*_e(t,36)+.3*bp(no(.12),900,4200)*_e(t,130))
def clochette():
    t=tt(.5);return nrm(np.sin(2*np.pi*1560*t)*_e(t,9)+.5*np.sin(2*np.pi*2340*t)*_e(t,13))
def buzz():
    d=.3;t=tt(d);return nrm(np.sign(np.sin(2*np.pi*118*t))*.6*np.clip(t/.01,0,1)*np.clip((d-t)/.05,0,1)*(.6+.4*np.sin(2*np.pi*28*t))+.2*bp(no(d),300,1500)*_e(t,20))
def barre():
    d=.24;t=tt(d);return nrm(bp(no(d),1300,6500)*np.sin(np.pi*t/d)**.6)
def souffle():
    d=.34;t=tt(d);return nrm(bp(no(d),500,3600)*np.sin(np.pi*(t/d)**.7)**2)
def boum():
    t=tt(.4);return nrm(1.2*np.sin(2*np.pi*(56*t+3.4*(1-_e(t,30))))*_e(t,12)+.6*bp(no(.4),200,2400)*_e(t,50))
def tac():
    t=tt(.1);f=r.uniform(.85,1.2);return nrm(np.sin(2*np.pi*330*f*t)*_e(t,60)+.5*bp(no(.1),900,5000)*_e(t,120))
def gribouille():
    d=.5;t=tt(d);return nrm(bp(no(d),1500,5600)*(.5+.5*np.abs(np.sin(2*np.pi*7*t)))*np.sin(np.pi*t/d)**.5)

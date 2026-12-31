"""Bande-son : voix + ambiances et bruitages synthétisés (aucune banque de sons)."""
import wave, subprocess
import numpy as np
from film import START, DUR, LEAD, VOIX, TOTAL

SR = 48000; N = int(TOTAL*SR) + SR
rng = np.random.default_rng(5)
voix, amb, fx, mus = (np.zeros(N, np.float32) for _ in range(4))

def add(bus, sig, t, g=1.0):
    i = max(0, int(t*SR)); j = min(N, i+len(sig)); bus[i:j] += g*sig[:j-i]
def tt(d): return np.arange(int(d*SR), dtype=np.float32)/SR
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR)
    H = 1/(1+(f/hi)**4) * ((f/lo)**4/(1+(f/lo)**4) if lo > 0 else 1)
    return np.fft.irfft(X*H, len(x)).astype(np.float32)
def noise(d, lo, hi):
    x = band(rng.standard_normal(int(d*SR)).astype(np.float32), lo, hi); return x/(np.std(x)+1e-9)
def fade(x, a=0.15, b=0.15):
    x = x.copy(); na, nb = min(len(x), int(a*SR)), min(len(x), int(b*SR))
    x[:na] *= np.linspace(0, 1, na); x[-nb:] *= np.linspace(1, 0, nb); return x
def seg(a, b): return START[a], START[b]+DUR[b]-START[a]

# --- voix ---
for n, v in VOIX.items():
    with wave.open(f'voix/{n:02d}.wav') as f:
        x = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32)/32768
    x = band(x, 80, 11000); x *= 0.11/(np.sqrt(np.mean(x[np.abs(x) > 0.02]**2))+1e-9)
    t = START[n]+LEAD[n]; add(voix, x, t)
    if v['who'] == 'pensee':   # voix intérieure : un peu de halo
        for d, g in ((0.043, .22), (0.089, .14), (0.151, .08), (0.233, .04)): add(voix, band(x, 200, 5000), t+d, g)

# --- ambiances ---
def bureau(a, b, g=1.0):
    t0, d = seg(a, b)
    add(amb, fade(noise(d, 40, 350)), t0, 0.010*g)
    add(amb, fade(noise(d, 250, 900)*(0.6+0.4*np.sin(2*np.pi*0.23*tt(d))*np.sin(2*np.pi*0.41*tt(d)))), t0, 0.0045*g)
    t = 0.2
    while t < d:
        for k in range(int(rng.integers(2, 9))):
            add(amb, noise(0.02, 1500, 6500)*np.exp(-tt(0.02)*260), t0+t+k*rng.uniform(.07, .14), 0.010*g*rng.uniform(.5, 1))
        t += rng.uniform(0.9, 2.2)
def oiseaux(t0, d, g):
    t = 0.3
    while t < d:
        f0 = rng.uniform(2800, 4200)
        for k in range(int(rng.integers(2, 4))):
            x = tt(0.09); add(amb, np.sin(2*np.pi*(f0*x + 6000*x*x))*np.sin(np.pi*x/0.09)**2, t0+t+k*0.12, g)
        t += rng.uniform(0.8, 1.9)
for a, g in ((1, 1.0), (20, 0.8)):
    t0, d = seg(a, a); add(amb, fade(noise(d, 60, 700), .5, .5), t0, 0.012*g); oiseaux(t0, d, 0.022*g)
bureau(2, 2); bureau(3, 4, 0.35); bureau(5, 6); bureau(7, 7, 0.3); bureau(8, 9); bureau(10, 11, 0.45); bureau(12, 13); bureau(17, 19, 0.7)
t0, d = seg(14, 14); add(amb, fade(noise(d, 60, 500)), t0, 0.008)
t = 0.15
while t < d - 0.2:
    s = noise(0.14, 80, 1200)*np.exp(-tt(0.14)*38)
    for dl, g in ((0, 1), (0.09, .35), (0.18, .15)): add(fx, s, t0+t+dl, 0.045*g)
    t += 0.62
t0, d = seg(15, 16); add(amb, fade(noise(d, 50, 300), .4, .4), t0, 0.007); oiseaux(t0+0.3, d-0.5, 0.006)

# --- douleur : coeur, sifflement, souffle ---
def coeur(t0, d, g):
    t = 0.05
    while t < d:
        for off, a in ((0, 1.0), (0.2, 0.7)):
            x = tt(0.22); add(fx, np.sin(2*np.pi*(68*x - 70*x*x))*np.exp(-x*22), t0+t+off, g*a)
        t += 0.72
t0, d = seg(3, 4); coeur(t0, d, 0.22)
add(fx, fade(np.sin(2*np.pi*3150*tt(d)), .5, .8), t0+0.3, 0.006)
add(fx, fade(noise(d, 30, 140), .3, .4), t0, 0.030)
for n in (7, 10): coeur(START[n], DUR[n], 0.08)

# --- bruitages ---
def whoosh(t, g=0.035):
    x = noise(0.34, 500, 5000)*np.sin(np.pi*tt(0.34)/0.34)**3; add(fx, x, t-0.17, g)
def popsnd(t, f=620, g=0.09):
    x = tt(0.12); add(fx, np.sin(2*np.pi*(f*x + 2400*x*x))*np.exp(-x*34), t, g)
def ting(t, f, g=0.05):
    x = tt(0.9); add(fx, (np.sin(2*np.pi*f*x)+0.4*np.sin(2*np.pi*f*2.76*x))*np.exp(-x*6)*np.minimum(1, x*400), t, g)
w = lambda n, i: START[n]+LEAD[n]+VOIX[n]['words'][min(i, len(VOIX[n]['words'])-1)][0]
for t in (w(3,2), w(5,3), START[6]+LEAD[6]+0.55, w(9,1), w(10,3), w(12,2), w(16,5), w(17,5)): whoosh(t)
for n in (2, 3, 14, 15, 20, 21): whoosh(START[n], 0.022)
popsnd(w(8, 5)); popsnd(START[12]+0.35, 700); popsnd(START[12]+0.6, 520); popsnd(START[13]+LEAD[13]); popsnd(w(17, 4))
x = tt(0.45); add(fx, noise(0.45, 150, 1800)*np.sin(np.pi*x/0.45), START[11]+0.02, 0.020)   # tiroir
for i, f in enumerate((784, 988, 1175, 1319)): ting(START[11]+0.35+i*0.8, f, 0.035)
t = 0.1; step = 0.5
while t < DUR[10]-0.1:                       # horloge qui accélère
    add(fx, noise(0.03, 1800, 4800)*np.exp(-tt(0.03)*190), START[10]+t, 0.035); t += step; step = max(0.17, step*0.86)
x = tt(0.5); add(fx, np.sin(2*np.pi*(1900*x - 500*x*x))*np.exp(-x*9), START[6]+0.45, 0.012)  # goutte
for i, f in enumerate((1047, 1319, 1568)): ting(w(16,5)+i*0.09, f, 0.030)
for i, f in enumerate((784, 1047, 1319)): ting(START[19]+0.15+i*0.16, f, 0.028)
popsnd(START[21]+1.6, 660, 0.10); ting(START[21]+1.65, 1319, 0.035)

# --- nappe musicale très discrète ---
def nappe(a, b, notes, g):
    t0, d = seg(a, b); x = tt(d+0.8); s = np.zeros_like(x)
    for f in notes:
        for det in (0.997, 1.0, 1.004): s += np.sin(2*np.pi*f*det*x + rng.uniform(0, 6))
    s *= 1 + 0.12*np.sin(2*np.pi*0.3*x)
    add(mus, fade(s/len(notes)/3, 0.9, 0.9), t0-0.2, g)
nappe(1, 2, (261.6, 329.6, 392.0, 493.9), 0.030)
nappe(3, 7, (110.0, 164.8, 220.0, 261.6), 0.040)
nappe(8, 13, (146.8, 220.0, 261.6, 349.2), 0.030)
nappe(14, 16, (174.6, 261.6, 329.6, 440.0), 0.038)
nappe(17, 21, (261.6, 329.6, 392.0, 523.3), 0.042)

# --- mixage : les ambiances s'effacent sous la voix ---
k = int(0.12*SR)
act = (np.abs(voix) > 0.015).astype(np.float32)
c = np.concatenate(([0.0], np.cumsum(act, dtype=np.float64)))
env = np.clip(((c[np.minimum(np.arange(N)+k, N)] - c[np.maximum(np.arange(N)-k, 0)])/(2*k))*3, 0, 1).astype(np.float32)
mix = voix + (amb + mus)*(1 - 0.45*env) + fx*(1 - 0.25*env)
mix = mix[:int(TOTAL*SR)]
mix = np.tanh(mix*1.15)/1.15
with wave.open('mix.wav', 'wb') as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(mix, -1, 1)*32767).astype(np.int16).tobytes())
print('pic', round(float(np.abs(mix).max()), 2))

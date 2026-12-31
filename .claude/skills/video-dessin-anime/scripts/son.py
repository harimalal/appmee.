"""Bande-son d'un épisode : voix + ambiances, bruitages et nappe synthétisés (aucune banque de sons),
déduits des réglages de l'épisode. Usage : python3 son.py episode.json dossier_travail -> final.mp4"""
import subprocess, sys, wave
import numpy as np
from commun import Episode

E = Episode(sys.argv[1], sys.argv[2]); T = E.travail
SR = 48000; N = int(E.TOTAL*SR) + SR
rng = np.random.default_rng(5)
SOBRE = E.ep.get('sobre', False)      # voix sèche, pas de bruit d'air : les ambiances et transitions ne doivent pas passer pour un souffle
voix, amb, fx, mus = (np.zeros(N, np.float32) for _ in range(4))

def add(bus, sig, t, g=1.0):
    i = max(0, int(t*SR)); j = min(N, i+len(sig))
    if j > i: bus[i:j] += g*sig[:j-i]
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

def suites(cle):
    """Plans consécutifs de même valeur : (valeur, début, durée, premier plan)."""
    res = []
    for n, p in E.plans.items():
        v = p.get(cle)
        if res and res[-1][0] == v: res[-1][2] += E.DUR[n]
        else: res.append([v, E.START[n], E.DUR[n], n])
    return res

# --- voix ---
for n, p in E.plans.items():
    with wave.open(f'{T}/voix/{n:02d}.wav') as f:
        x = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32)/32768
    x = band(x, 80, 11000); x *= 0.11/(np.sqrt(np.mean(x[np.abs(x) > 0.02]**2))+1e-9)
    x = np.tanh(x*2.2)/2.2
    t = E.START[n]+E.LEAD[n]; add(voix, x, t)
    if p['repliques'].get('pensee'):   # voix intérieure : un peu de halo
        for d, g in ((0.043, .18), (0.089, .11), (0.151, .06)): add(voix, band(x, 200, 5000), t+d, g*(.35 if SOBRE else 1))

# --- ambiances ---
def oiseaux(t0, d, g):
    t = 0.3
    while t < d - 0.3:
        f0 = rng.uniform(2800, 4200)
        for k in range(int(rng.integers(2, 4))):
            x = tt(0.09); add(amb, np.sin(2*np.pi*(f0*x + 6000*x*x))*np.sin(np.pi*x/0.09)**2, t0+t+k*0.12, g)
        t += rng.uniform(0.8, 1.9)
def bureau(t0, d, g):
    add(amb, fade(noise(d, 40, 350)), t0, 0.010*g)
    add(amb, fade(noise(d, 250, 900)*(0.6+0.4*np.sin(2*np.pi*0.23*tt(d))*np.sin(2*np.pi*0.41*tt(d)))), t0, 0.0045*g)
    t = 0.2
    while t < d:
        for k in range(int(rng.integers(2, 9))):
            add(amb, noise(0.02, 1500, 6500)*np.exp(-tt(0.02)*260), t0+t+k*rng.uniform(.07, .14), 0.010*g*rng.uniform(.5, 1))
        t += rng.uniform(0.9, 2.2)
for v, t0, d, _ in suites('amb'):
    if v == 'rue': add(amb, fade(noise(d, 60, 700), .4, .4), t0, 0.012); oiseaux(t0, d, 0.020)
    elif v == 'bureau': bureau(t0, d, 1.0)
    elif v == 'bureau_sourd': bureau(t0, d, 0.35)
    elif v == 'couloir': add(amb, fade(noise(d, 60, 500)), t0, 0.008)
    elif v == 'train':
        add(amb, fade(noise(d, 35, 260), .3, .3), t0, 0.020)
        t = 0.3
        while t < d - 0.3:                    # joints de rail, très doux
            for dl in (0, 0.13): add(amb, noise(0.09, 60, 420)*np.exp(-tt(0.09)*45), t0+t+dl, 0.022)
            t += 1.15
    elif v == 'calme': add(amb, fade(noise(d, 50, 300), .4, .4), t0, 0.007); oiseaux(t0+0.3, d-0.5, 0.006)

# --- bruitages ---
def whoosh(t, g=0.035):
    if SOBRE: return
    add(fx, noise(0.34, 500, 5000)*np.sin(np.pi*tt(0.34)/0.34)**3, t-0.17, g)
def pop(t, f=620, g=0.09):
    x = tt(0.12); add(fx, np.sin(2*np.pi*(f*x + 2400*x*x))*np.exp(-x*34), t, g)
def ting(t, f, g=0.05):
    x = tt(0.9); add(fx, (np.sin(2*np.pi*f*x)+0.4*np.sin(2*np.pi*f*2.76*x))*np.exp(-x*6)*np.minimum(1, x*400), t, g)
def coeur(t0, d, g):
    t = 0.05
    while t < d:
        for off, a in ((0, 1.0), (0.2, 0.7)):
            x = tt(0.22); add(fx, np.sin(2*np.pi*(68*x - 70*x*x))*np.exp(-x*22), t0+t+off, g*a)
        t += 0.72

for v, t0, d, _ in suites('coeur'):
    if v:
        coeur(t0, d, v)
        if v > 0.15:                      # crise : sifflement et souffle grave
            add(fx, fade(np.sin(2*np.pi*3150*tt(d)), .5, .8), t0+0.3, 0.005)
            add(fx, fade(noise(d, 30, 140), .3, .4), t0, 0.028)
for _, t0, _, n in suites('musique')[1:]: whoosh(t0, 0.022)

for n, p in E.plans.items():
    t0, d = E.START[n], E.DUR[n]
    if p.get('saut') is not None: whoosh(t0 + E.instant(n, p['saut']))
    for i, b in enumerate(p.get('bulles', [])): pop(t0 + E.instant(n, b[3]), 700 - 180*(i % 2))
    for s in p.get('son', []):
        if s == 'tiroir': add(fx, noise(0.45, 150, 1800)*np.sin(np.pi*tt(0.45)/0.45), t0+0.02, 0.020)
        if s == 'tictac':
            t = 0.1; step = 0.45
            while t < d-0.1:
                add(fx, noise(0.03, 1800, 4800)*np.exp(-tt(0.03)*190), t0+t, 0.035); t += step; step = max(0.17, step*0.86)
        if s == 'pas':
            t = 0.15
            while t < d-0.2:
                pas = noise(0.14, 80, 1200)*np.exp(-tt(0.14)*38)
                for dl, g in ((0, 1), (0.09, .35), (0.18, .15)): add(fx, pas, t0+t+dl, 0.045*g)
                t += 0.6
    for nom, *a in p.get('effets', []):
        if nom == 'goutte': x = tt(0.5); add(fx, np.sin(2*np.pi*(1900*x - 500*x*x))*np.exp(-x*9), t0+0.45, 0.012)
        if nom == 'cercles':
            for i, f in enumerate((784, 988, 1175, 1319)[:len(a[0])]): ting(t0+0.2+i*(d-0.8)/len(a[0]), f, 0.035)
        if nom == 'rayons':
            for i, f in enumerate((1047, 1319, 1568)): ting(t0+E.instant(n, a[3])+i*0.09, f, 0.030)
        if nom == 'dorure':
            for i, f in enumerate((784, 1047, 1319)): ting(t0+0.1+i*0.16, f, 0.028)
    if p.get('fin'): pop(t0+1.4, 660, 0.10); ting(t0+1.45, 1319, 0.035)

# --- nappe musicale très discrète ---
ACCORDS = {'neutre': ((261.6, 329.6, 392.0, 493.9), 0.030), 'douleur': ((110.0, 164.8, 220.0, 261.6), 0.040),
           'tension': ((146.8, 220.0, 261.6, 349.2), 0.030), 'apaise': ((174.6, 261.6, 329.6, 440.0), 0.038),
           'chaud': ((261.6, 329.6, 392.0, 523.3), 0.042)}
for v, t0, d, _ in suites('musique'):
    notes, g = ACCORDS[v]; x = tt(d+0.8); s = np.zeros_like(x)
    for f in notes:
        for det in (0.997, 1.0, 1.004): s += np.sin(2*np.pi*f*det*x + rng.uniform(0, 6))
    s *= 1 + 0.12*np.sin(2*np.pi*0.3*x)
    add(mus, fade(s/len(notes)/3, 0.9, 0.9), t0-0.2, g)

# --- mixage : les ambiances s'effacent sous la voix ---
k = int(0.12*SR)
c = np.concatenate(([0.0], np.cumsum(np.abs(voix) > 0.015, dtype=np.float64)))
env = np.clip(((c[np.minimum(np.arange(N)+k, N)] - c[np.maximum(np.arange(N)-k, 0)])/(2*k))*3, 0, 1).astype(np.float32)
if SOBRE: amb *= .6
mix = voix + (amb + mus)*(1 - 0.45*env) + fx*(1 - 0.25*env)
mix = mix[:int(E.TOTAL*SR)]
mix = np.tanh(mix*1.15)/1.15
with wave.open(f'{T}/mix.wav', 'wb') as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(mix, -1, 1)*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{T}/muet.mp4', '-i', f'{T}/mix.wav', '-map', '0:v', '-map', '1:a',
                '-c:v', 'libx264', '-crf', '24', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11',
                '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-movflags', '+faststart', '-shortest', f'{T}/final.mp4'], check=True)
print('final.mp4', round(E.TOTAL, 1), 's')

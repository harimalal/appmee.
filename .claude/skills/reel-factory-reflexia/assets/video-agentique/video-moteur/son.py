"""Bande son d'un modèle : bruitages calés sur les événements, musique synthétisée, voix par temps, mixage à -14 LUFS.
python3 -I son.py plan.json video_muette.mp4 sortie.mp4      Rien n'est téléchargé : tout est synthétisé (aucun droit d'auteur)."""
import json, os, sys, subprocess, re, wave, zlib
import numpy as np
SR = 48000
P = json.load(open(sys.argv[1])); VID, OUT = sys.argv[2:4]; T = P['total']; N = int(T * SR) + SR // 2
rng = np.random.default_rng(zlib.crc32(P.get('seme', 'x').encode()))
def t(d): return np.arange(int(d * SR)) / SR
def env(d, a=.003, k=18): x = t(d); return np.minimum(1, x / a) * np.exp(-k * x)
def bruit(d): return rng.standard_normal(int(d * SR))
def passe(x, bas, haut):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(F * (1 / (1 + (bas / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / haut) ** 4)), len(x))
def tic(): x = t(.05); return np.sin(2 * np.pi * 2100 * x) * env(.05, .001, 95) * .5 + passe(bruit(.05), 2500, 9000) * env(.05, .001, 160) * .25
def pop(): x = t(.12); return np.sin(2 * np.pi * (380 * x + 900 * x * np.exp(-30 * x))) * env(.12, .002, 34) * .8
def valide(): x = t(.42); return (np.sin(2 * np.pi * 880 * x) * env(.42, .003, 14) + np.sin(2 * np.pi * 1318 * x) * np.roll(env(.42, .003, 11), int(.07 * SR)) * (x > .07)) * .4
def souffle(d=.42): x = t(d); return passe(bruit(d), 500, 5200) * np.sin(np.pi * x / d) ** 2 * .32
def impact(): x = t(.7); return np.sin(2 * np.pi * (52 * x + 26 * (1 - np.exp(-20 * x)))) * env(.7, .002, 7) * 1.0 + passe(bruit(.7), 200, 2600) * env(.7, .001, 40) * .25
def carillon(): x = t(1.3); return sum(np.sin(2 * np.pi * f * x) * np.exp(-3.4 * x) * np.minimum(1, x / .004) * (x > i * .06) for i, f in enumerate((1046, 1318, 1568, 2093))) * .16
def frappe(): return passe(bruit(.035), 1400, 6500) * env(.035, .001, 130) * .55
def crayon(d=.3): x = t(d); return passe(bruit(d), 1800, 7000) * (.55 + .45 * np.sin(2 * np.pi * 11 * x)) * np.sin(np.pi * x / d) * .2
def influx(): x = t(.3); return np.sin(2 * np.pi * (520 * x + 900 * x * x)) * np.sin(np.pi * x / .3) ** 2 * .2
# sans musique, aucune note tenue : le carillon et la note « valide » s'entendaient comme un fond musical sous la voix (Hari, 26/12/2026)
def clic(): x = t(.06); return np.sin(2 * np.pi * 620 * x) * env(.06, .001, 70) * .8 + passe(bruit(.06), 1500, 6000) * env(.06, .001, 120) * .4
if P.get('musique') in (None, 'aucune', False): carillon = clic; valide = clic; influx = clic
SONS = dict(tic=tic, pop=pop, valide=valide, souffle=souffle, impact=impact, carillon=carillon, frappe=frappe, crayon=crayon, influx=influx)
fx = np.zeros(N)
for e in P['sons']:
    s = SONS[e['type']](); i = int(e['t'] * SR)
    if 0 <= i < N: s = s[:N - i]; fx[i:i + len(s)] += s * e.get('v', 1) * (.92 + .16 * rng.random())
# musique : motif original tiré au sort par le nom du contenu (graine), 3 humeurs
def musique(h):
    m = np.zeros(N)
    if h in (None, 'aucune', False): return m
    bpm, racine, gamme, force = {'calme': (84, 57, (0, 3, 7, 10, 12, 15), .5), 'pouls': (112, 52, (0, 3, 5, 7, 10, 12), .8), 'vif': (124, 55, (0, 2, 4, 7, 9, 12), .85)}[h]
    b = 60 / bpm; hz = lambda n: 440 * 2 ** ((n - 69) / 12); acc = [0, rng.choice([-4, 5, 3]), rng.choice([-2, -5]), rng.choice([-4, 0, 5])]; motif = rng.choice(gamme, 8)
    def pose(s, at):
        i = int(at * SR)
        if i < N: s = s[:N - i]; m[i:i + len(s)] += s
    for k in range(int(T / b) + 1):
        a = acc[(k // 4) % 4]; x = t(b * 1.05)
        if force > .6 or k % 2 == 0: y = t(.22); pose(np.sin(2 * np.pi * (46 * y + 9 * (1 - np.exp(-32 * y)))) * env(.22, .002, 15) * .8 * force, k * b)
        if k % 2 and force > .6: pose(passe(bruit(.14), 900, 6500) * env(.14, .001, 30) * .3, k * b)
        for j in (0, .5): pose(passe(bruit(.04), 7000, 15000) * env(.04, .001, 90) * .16 * force, (k + j) * b)
        pose((np.sin(2 * np.pi * hz(racine + a - 12) * x) + .3 * np.sin(4 * np.pi * hz(racine + a - 12) * x)) * env(b * 1.05, .01, 2.6) * .3, k * b)
        for j in range(2):
            f = hz(racine + 12 + a + motif[(2 * k + j) % 8]); y = t(.5); pose((np.sin(2 * np.pi * f * y) + .35 * np.sin(4 * np.pi * f * y) + .12 * np.sin(6 * np.pi * f * y)) * env(.5, .004, 9) * .17, (k + j / 2) * b)
        if k % 4 == 0: y = t(4 * b); pose(sum(np.sin(2 * np.pi * hz(racine + a + q) * y + q) for q in (0, 7, 12)) * np.sin(np.pi * y / (4 * b)) * .055, k * b)
    f = min(int(.6 * SR), N); m[-f:] *= np.linspace(1, 0, f); return m
mus = musique(P.get('musique'))
def lire(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout; return np.frombuffer(r, np.float32).astype(float)
voix = np.zeros(N); ex = False
for b in P['temps']:
    f = os.path.join(P['voix_dossier'], b['id'] + '.wav')
    if os.path.exists(f): s = lire(f).copy(); k = min(int(.03 * SR), len(s)); s[-k:] *= np.linspace(1, 0, k); i = int(b['a'] * SR); s = s[:N - i]; voix[i:i + len(s)] += s; ex = True
if not ex and P.get('camera') and os.path.exists(P['camera']): s = lire(P['camera'])[:N]; voix[:len(s)] = s; ex = len(s) > 0
if ex:
    act = np.abs(voix); w = int(.12 * SR); lis = np.convolve(act, np.ones(w) / w, 'same'); voix *= .16 / (np.sqrt(np.mean(voix[act > .02] ** 2)) + 1e-9); duck = 1 - .62 * np.clip(lis / (lis.max() * .25 + 1e-9), 0, 1)
else: duck = 1
mix = voix + mus * duck * (.16 if ex else .5) + fx * (.2 if ex else .42)
mix = np.tanh(mix * 1.1) * .9; mix = mix[:int(T * SR)]; f = int(.02 * SR); mix[:f] *= np.linspace(0, 1, f); f = int(.12 * SR); mix[-f:] *= np.linspace(1, 0, f)
W = OUT + '.wav'
with wave.open(W, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
def mesure(f, filtre='anull'):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', filtre + ',ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])
gain = -14 - mesure(W)
for _ in range(9):   # limiteur : on ajuste le gain jusqu'à -14 LUFS, crête sous -1,5 dB
    filtre = 'aformat=channel_layouts=stereo,volume=%.2fdB,alimiter=limit=0.82:attack=4:release=50:level=false' % gain; d = -14 - mesure(W, filtre)
    if abs(d) < .15: break
    gain += d
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VID, '-i', W, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', filtre, '-ar', '48000', '-ac', '2', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', '%.3f' % T, OUT], check=True); os.remove(W)

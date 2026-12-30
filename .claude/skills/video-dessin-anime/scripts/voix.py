"""Voix d'un épisode (Gemini TTS, payant à l'appel, mis en cache) + minutage des mots.
Usage : python3 voix.py episode.json dossier_travail
        python3 voix.py casting dossier "texte" Voix1,Voix2"""
import difflib, hashlib, json, os, re, subprocess, sys, unicodedata, wave
import numpy as np
import gem

def nu(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    for a, b in (('16', 'seize'), ('10', 'dix'), ('5', 'cinq')): s = s.replace(a, b)
    return ' '.join(re.sub(r'[^a-z0-9]+', ' ', s).split())

def nettoie(src, dst, tempo):
    f = 'silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', f + f',atempo={tempo}', '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', dst], check=True)

def minutage(path, texte):
    """Instant de chaque mot, estimé : au prorata des lettres sur le temps réellement parlé."""
    with wave.open(path) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32); sr = w.getframerate()
    pas = sr//100; e = np.array([np.sqrt(np.mean(a[i:i+pas]**2)) for i in range(0, len(a)-pas, pas)])
    parle = np.cumsum(e > 0.08*np.percentile(e, 95))
    mots = [m for m in texte.split() if re.search(r'\w', m)]
    poids = np.array([len(nu(m)) + 1.5 for m in mots]); cum = np.concatenate(([0], np.cumsum(poids)))/poids.sum()*parle[-1]
    t = [float(np.searchsorted(parle, c + 0.5))/100 for c in cum[:-1]] + [len(a)/sr]
    return [[round(t[i], 2), round(max(0.08, t[i+1]-t[i]), 2), m] for i, m in enumerate(mots)], len(a)/sr

def main(ep_path, work):
    ep = json.load(open(ep_path)); os.makedirs(f'{work}/brut', exist_ok=True); os.makedirs(f'{work}/voix', exist_ok=True)
    res, alertes = [], []
    for n, plan in enumerate(ep['plans'], 1):
        r = plan['repliques']; p = ep['personnages'][r['qui']]; texte = ' '.join(r['st'])
        consigne = f"{p['jeu']}. Joue la réplique {r['jeu']}. Ne dis que la réplique : {texte}"
        h = hashlib.sha1(f"{ep['modele_voix']}|{p['voix']}|{consigne}".encode()).hexdigest()[:10]
        brut = f'{work}/brut/{n:02d}-{h}.wav'
        if not os.path.exists(brut):
            gem.tts(consigne, p['voix'], brut, ep['modele_voix'])
            entendu = gem.heard(brut)
            open(brut + '.txt', 'w').write(entendu)
        entendu = open(brut + '.txt').read()
        sim = difflib.SequenceMatcher(None, nu(texte), nu(entendu)).ratio()
        if sim < 0.85: alertes.append((n, round(sim, 2), entendu))
        out = f'{work}/voix/{n:02d}.wav'
        nettoie(brut, out, plan.get('tempo', ep.get('tempo', 1.0)))
        mots, dur = minutage(out, texte)
        res.append({'n': n, 'mots': mots, 'duree': round(dur, 2)})
        print(f'{n:02d} {dur:5.2f}s {entendu}', flush=True)
    json.dump(res, open(f'{work}/voix.json', 'w'), ensure_ascii=False)
    print('ALERTES (texte entendu différent) :', alertes or 'aucune')

if __name__ == '__main__':
    if sys.argv[1] == 'casting':
        _, _, d, texte, voix = sys.argv; os.makedirs(d, exist_ok=True)
        for v in voix.split(','):
            gem.tts(f'Jeune femme française, voix posée et chaleureuse, avec une belle intonation et de l\'émotion, débit naturel. Ne dis que la réplique : {texte}', v, f'{d}/{v}.wav')
            print(v, gem.heard(f'{d}/{v}.wav'))
    else: main(sys.argv[1], sys.argv[2])

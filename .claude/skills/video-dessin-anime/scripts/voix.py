"""Voix d'un épisode (Gemini TTS, payant à l'appel, mis en cache) + minutage des mots.
Usage : python3 voix.py episode.json dossier_travail
        python3 voix.py casting dossier "texte" Voix1,Voix2"""
import shutil, difflib, hashlib, json, os, re, subprocess, sys, unicodedata, wave
import numpy as np
import gem
from aligne import aligne

def nu(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    for a, b in (('16', 'seize'), ('10', 'dix'), ('5', 'cinq')): s = s.replace(a, b)
    return ' '.join(re.sub(r'[^a-z0-9]+', ' ', s).split())

def raccourcit_pauses(path, maxi):
    """Plafonne les silences au milieu d'une phrase (la synthèse en met parfois d'une seconde et plus)."""
    with wave.open(path) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16); sr = w.getframerate()
    pas = sr//100; e = np.array([np.sqrt(np.mean(a[i:i+pas].astype(np.float32)**2)) for i in range(0, len(a), pas)])
    muet = e < 0.025*np.percentile(e, 95); garde = np.ones(len(a), bool); i = 0
    while i < len(muet):
        j = i
        while j < len(muet) and muet[j]: j += 1
        if (j - i)*0.01 > maxi:
            d, f = i*pas + int(maxi*sr/2), j*pas - int(maxi*sr/2); garde[d:f] = False
        i = j + 1
    with wave.open(path, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(a[garde].tobytes())

SOBRES = ["{jeu}. Donne une information banale, voix claire et pleine, la phrase d'un trait, sans aucun effet. Ne dis que la réplique : {texte}",
          "{jeu}. Message vocal ordinaire à une amie, ton du quotidien, voix bien posée, sans dramatiser. Ne dis que la réplique : {texte}",
          "Lis cette phrase simplement, {voix}, ton de conversation, débit normal, sans émotion marquée ni souffle : {texte}"]

HOMMES = {'Puck', 'Orus', 'Charon', 'Zubenelgenubi', 'Algieba', 'Sadachbia', 'Umbriel', 'Fenrir', 'Enceladus', 'Iapetus',
          'Algenib', 'Achird', 'Schedar', 'Rasalgethi', 'Alnilam', 'Sadaltager'}     # le sexe vient de la voix choisie
FEMMES = {'Kore', 'Sulafat', 'Autonoe', 'Aoede', 'Leda', 'Gacrux', 'Zephyr'}

def hauteur(path):
    """Hauteur médiane de la voix en Hz (autocorrélation) : repère une voix de femme sur un homme, et l'inverse."""
    with wave.open(path) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32); sr = w.getframerate()
    n = int(sr*.04); r = []
    for i in range(0, len(a) - n, n//2):
        x = a[i:i+n] - a[i:i+n].mean()
        if np.sqrt((x**2).mean()) < 800: continue
        c = np.correlate(x, x, 'full')[n-1:]; lo, hi = sr//400, sr//60; k = lo + c[lo:hi].argmax()
        if c[k] > .45*c[0]: r.append(sr/k)
    return float(np.median(r)) if r else 0

def mauvais_sexe(voix, hz):
    return bool(hz) and (voix in HOMMES and hz > 175 or voix in FEMMES and hz < 145)

def nettoie(src, dst, tempo, pause_max=0.4):
    f = 'silenceremove=start_periods=1:start_threshold=-48dB,areverse,silenceremove=start_periods=1:start_threshold=-48dB,areverse'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', f + f',atempo={tempo}', '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', dst], check=True)
    raccourcit_pauses(dst, pause_max)

def minutage(path, texte):
    """Instant de chaque mot, estimé : au prorata des lettres sur le temps réellement parlé."""
    with wave.open(path) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32); sr = w.getframerate()
    pas = sr//100; e = np.array([np.sqrt(np.mean(a[i:i+pas]**2)) for i in range(0, len(a)-pas, pas)])
    parle = np.cumsum(e > 0.08*np.percentile(e, 95))
    mots = [m for m in texte.split() if re.search(r'\w', m)]
    poids = np.array([len(nu(m)) + 1.5 for m in mots]); cum = np.concatenate(([0], np.cumsum(poids)))/poids.sum()*parle[-1]
    cale = aligne(path, mots)                       # instants réels si l'alignement est installé
    if cale: return cale, len(a)/sr
    print('  (alignement indisponible : instants des mots estimés)', flush=True)
    t = [float(np.searchsorted(parle, c + 0.5))/100 for c in cum[:-1]] + [len(a)/sr]
    return [[round(t[i], 2), round(max(0.08, t[i+1]-t[i]), 2), m] for i, m in enumerate(mots)], len(a)/sr

def main(ep_path, work):
    ep = json.load(open(ep_path)); os.makedirs(f'{work}/brut', exist_ok=True); os.makedirs(f'{work}/voix', exist_ok=True)
    res, alertes, jeu = [], [], []
    for n, plan in enumerate(ep['plans'], 1):
        r = plan['repliques']; p = ep['personnages'][r['qui']]; texte = ' '.join(r['st'])
        consigne = f"{p['jeu']}. Joue la réplique {r['jeu']}. Ne dis que la réplique : {texte}"
        sobre = f"{p['jeu']}. Ton simple et parlé, comme dans une vraie conversation, sans marquer l'émotion. Ne dis que la réplique : {texte}"
        h = hashlib.sha1(f"{ep['modele_voix']}|{p['voix']}|{consigne}".encode()).hexdigest()[:10]
        out = f'{work}/voix/{n:02d}.wav'; prises = []
        garde = f'{work}/brut/{n:02d}-{h}-garde.wav'     # prise déjà retenue : on ne régénère pas (supprimer ce fichier pour refaire)
        for k in range(1 if os.path.exists(garde) else ep.get('prises', 1)):           # plusieurs prises : on garde la plus sobre et la plus fidèle
            brut = f'{work}/brut/{n:02d}-{h}' + (f'-{k+1}' if k else '') + '.wav'
            if os.path.exists(garde): brut = garde
            if not os.path.exists(brut): gem.tts(consigne if k == 0 else sobre if k < 5 else SOBRES[k % 3].format(jeu=p['jeu'], texte=texte, voix="voix claire d'homme français" if p['voix'] in HOMMES else 'voix claire de femme française'), p['voix'], brut, ep['modele_voix'])
            tmp = f'{work}/voix/{n:02d}-{k+1}.tmp.wav'
            nettoie(brut, tmp, plan.get('tempo', ep.get('tempo', 1.0)), plan.get('pause_max', ep.get('pause_max', 0.4)))
            cle = hashlib.sha1(open(tmp, 'rb').read()).hexdigest()[:10]; note = f'{brut}.{cle}.avis.json'
            if not os.path.exists(note):
                avis = [gem.juge(tmp) for _ in range(ep.get('avis', 1))]      # un seul avis est trop variable : 3 conseillés
                avis = [j[0] if isinstance(j, list) else j for j in avis]
                j = {**avis[0], **{c: round(sum(a[c] for a in avis)/len(avis), 1) for c in ('souffle', 'surjeu', 'naturel')}}
                json.dump({'entendu': gem.heard(tmp), **j}, open(note, 'w'), ensure_ascii=False)
            j = json.load(open(note)); entendu = j['entendu']
            sim = difflib.SequenceMatcher(None, nu(texte), nu(entendu)).ratio()
            ajout = len(set(nu(entendu).split()) & {'ah', 'oh', 'hein', 'hey', 'he', 'bah', 'ben'} - set(nu(texte).split()))
            with wave.open(tmp) as w: d = w.getnframes()/w.getframerate()
            lent = max(0, d/max(1, len(texte.split())) - 0.42)*20      # secondes par mot
            hz = hauteur(tmp); faux = mauvais_sexe(p['voix'], hz)
            note_ = j['souffle'] + 1.2*j['surjeu'] + 30*max(0, 0.95 - sim) + 6*ajout + lent + 100*faux
            prises.append((note_, k, tmp, j, sim, ajout, brut))
            if j['souffle'] <= 2.7 and j['surjeu'] <= 3 and sim > 0.93 and not ajout and lent < 1.5 and not faux: break
        note_, k, tmp, j, sim, ajout, brut = min(prises, key=lambda x: x[:2])
        if ep.get('prises', 1) > 1 and brut != garde:
            shutil.copy(brut, garde)
            json.dump(j, open(f"{garde}.{hashlib.sha1(open(tmp, 'rb').read()).hexdigest()[:10]}.avis.json", 'w'), ensure_ascii=False)
        os.replace(tmp, out); entendu = j['entendu']
        for x in prises:
            if os.path.exists(x[2]): os.remove(x[2])
        if sim < 0.85 or ajout: alertes.append((n, round(sim, 2), entendu))
        if mauvais_sexe(p['voix'], hauteur(out)): alertes.append((n, f"voix {r['qui']} à {hauteur(out):.0f} Hz : mauvais sexe, supprimer {os.path.basename(garde)} et relancer"))
        mots, dur = minutage(out, texte)
        res.append({'n': n, 'mots': mots, 'duree': round(dur, 2)})
        if j['souffle'] > 3 or j['surjeu'] > 3.5: jeu.append((n, j))
        print(f"{n:02d} prise {k+1}/{len(prises)} {dur:5.2f}s souffle {j['souffle']} surjeu {j['surjeu']} {hauteur(out):3.0f} Hz {r['qui']} | {entendu}", flush=True)
    json.dump(res, open(f'{work}/voix.json', 'w'), ensure_ascii=False)
    print('ALERTES (texte entendu différent) :', alertes or 'aucune')
    print('À RÉÉCOUTER (souffle ou surjeu) :', jeu or 'aucune')

if __name__ == '__main__':
    if sys.argv[1] == 'casting':
        _, _, d, texte, voix = sys.argv; os.makedirs(d, exist_ok=True)
        for v in voix.split(','):
            gem.tts(f'Jeune femme française, voix posée et chaleureuse, avec une belle intonation et de l\'émotion, débit naturel. Ne dis que la réplique : {texte}', v, f'{d}/{v}.wav')
            print(v, gem.heard(f'{d}/{v}.wav'))
    else: main(sys.argv[1], sys.argv[2])

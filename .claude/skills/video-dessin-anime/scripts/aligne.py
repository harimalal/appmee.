"""Instant réel de chaque mot dans une réplique (alignement forcé), pour les sous-titres qui défilent.
PocketSphinx et son modèle anglais, avec la prononciation française d'espeak-ng traduite en sons anglais :
les mots sont connus, seul leur emplacement est cherché. Rien à télécharger hors pip et apt.
Installer : pip install pocketsphinx ; apt-get install espeak-ng. Sans eux, voix.py estime au prorata des lettres."""
import re, subprocess, unicodedata
import numpy as np, wave

SONS = {'a': 'AA', 'ɑ': 'AA', 'e': 'EY', 'ɛ': 'EH', 'ə': 'AH', 'i': 'IY', 'o': 'OW', 'ɔ': 'AO', 'u': 'UW', 'y': 'UW',
        'ø': 'ER', 'œ': 'ER', 'p': 'P', 'b': 'B', 't': 'T', 'd': 'D', 'k': 'K', 'ɡ': 'G', 'g': 'G', 'f': 'F', 'v': 'V',
        's': 'S', 'z': 'Z', 'ʃ': 'SH', 'ʒ': 'ZH', 'm': 'M', 'n': 'N', 'ɲ': 'N Y', 'ŋ': 'NG', 'l': 'L', 'ʁ': 'R', 'r': 'R',
        'j': 'Y', 'w': 'W', 'ɥ': 'W'}

def phones(mot):
    ipa = subprocess.run(['espeak-ng', '-q', '--ipa', '-v', 'fr-fr', re.sub(r"[^\w'’-]", '', mot)],
                         capture_output=True, text=True, check=True).stdout
    ipa = re.sub(r'\([a-z-]+\)', '', ipa)      # changements de langue signalés par espeak : « (en) »
    return ' '.join(SONS[c] for c in unicodedata.normalize('NFD', ipa) if c in SONS)

def aligne(path, mots):
    """[[début, durée, mot], …] en secondes, ou None si l'alignement échoue."""
    try:
        from pocketsphinx import Decoder
        with wave.open(path) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16); sr = w.getframerate()
        pcm = subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 's16le', '-ar', str(sr), '-ac', '1', '-i', '-',
                              '-af', 'apad=pad_dur=0.3', '-ar', '16000', '-f', 's16le', '-'],
                             input=a.tobytes(), capture_output=True, check=True).stdout
        cles = [f'mot{i}x' for i in range(len(mots))]
        debuts = []
        for reglage in ({}, {'fsgusealtpron': False, 'fsgusefiller': False}):      # des faisceaux élargis coupaient la phrase
            d = Decoder(samprate=16000, lm=None, loglevel='FATAL', **reglage)
            for c, m in zip(cles, mots): d.add_word(c, phones(m) or 'AH', True)
            d.set_align_text(' '.join(cles))
            d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
            vus = {s.word.split('(')[0]: s.start_frame/100 for s in (d.seg() or [])}
            trouves = []
            for c in cles:                              # seulement le début de phrase réellement retrouvé
                if c not in vus: break
                trouves.append(vus[c])
            if len(trouves) > len(debuts): debuts = trouves
            if len(debuts) == len(mots): break
        fin, k = len(a)/sr, len(debuts)
        if k < len(mots)/2: return None
        if k < len(mots):                               # fin de phrase non trouvée : au prorata des lettres
            poids = np.array([len(re.sub(r'\W', '', m)) + 1.5 for m in mots[k-1:]])
            cum = np.cumsum(poids)/poids.sum()
            debuts += [debuts[-1] + float(c)*(fin - debuts[-1]) for c in cum[:-1]]
        t = debuts + [fin]
        return [[round(t[i], 2), round(max(0.06, t[i+1]-t[i]), 2), m] for i, m in enumerate(mots)]
    except (ImportError, FileNotFoundError, RuntimeError, subprocess.CalledProcessError):
        return None

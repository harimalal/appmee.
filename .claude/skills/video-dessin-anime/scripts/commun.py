"""Lecture d'un épisode et minutage, partagés par film.py et son.py."""
import json, os, re, unicodedata

FPS, W, H, K = 30, 1080, 1920, 2          # K : facteur de la base par rapport à l'image source


def nu(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    return ' '.join(re.sub(r'[^a-z0-9]+', ' ', s).split())


class Episode:
    def __init__(self, chemin, travail):
        self.ep = json.load(open(chemin))
        self.travail = travail
        self.images = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(chemin)), self.ep['images']))
        voix = {v['n']: v for v in json.load(open(f'{travail}/voix.json'))}
        self.plans = {n: p for n, p in enumerate(self.ep['plans'], 1)}
        self.voix = voix
        self.LEAD = {n: p.get('lead', 0.12) for n, p in self.plans.items()}
        self.DUR = {n: round((self.LEAD[n] + voix[n]['duree'] + p.get('queue', 0.2)) * FPS) / FPS for n, p in self.plans.items()}
        self.START, t = {}, 0
        for n in self.plans:
            self.START[n] = t
            t += self.DUR[n]
        self.TOTAL = t

    def image(self, nom):
        return f'{self.images}/{nom}.jpg'

    def instant(self, n, ref):
        """Instant dans le plan : un nombre (secondes après le début de la voix) ou le début d'un mot."""
        if isinstance(ref, (int, float)):
            return self.LEAD[n] + ref
        for t, _, mot in self.voix[n]['mots']:
            if nu(mot).startswith(nu(ref)):
                return self.LEAD[n] + t
        raise ValueError(f'plan {n} : mot « {ref} » introuvable dans la réplique')

    def qui(self, n):
        r = self.plans[n]['repliques']
        nom = self.ep['personnages'][r['qui']]['nom']
        return (nom + ' (pensée)' if r.get('pensee') else nom), r.get('pensee', False)

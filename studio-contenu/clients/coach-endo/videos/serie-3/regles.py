"""Écrit juste-les-regles/episode.json : mère et fille, plusieurs lieux, deux personnages par image, une image par plan.
Usage : python3 serie-3/regles.py   (depuis videos/) ; les repères des visages sont dans serie-3/visages-regles.json"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__)); VIDEOS = os.path.dirname(ICI)
V = json.load(open(f'{ICI}/visages-regles.json')) if os.path.exists(f'{ICI}/visages-regles.json') else {}
JEU = "naturel, parlé, débit vif, sans surjouer, sans souffle audible, sans ajouter un mot"
PERSOS = {
 'lea': {'nom': 'Léa', 'voix': 'Autonoe', 'jeu': "Jeune femme française, ton de conversation ordinaire, voix pleine et claire, sans soupir, sans chuchotement, sans jouer. N'ajoute aucun mot"},
 'mere': {'nom': 'Maman', 'voix': 'Gacrux', 'jeu': "Femme française de 55 ans, la mère, voix posée et chaleureuse, " + JEU},
 'sofia': {'nom': 'Sofia', 'voix': 'Kore', 'jeu': "Amie française de 30 ans, directe et bienveillante, " + JEU},
}
TABLE = dict(musique='tension', amb='calme', humeur={'vig': .08}); CRISE = dict(musique='douleur', amb='calme', humeur={'vig': .22})
BANC = dict(musique='douleur', amb='rue', humeur={'vig': .12}); NUIT = dict(musique='apaise', amb='calme', humeur={'vig': .12})
FIN = dict(musique='chaud', amb='calme', humeur={'vig': .05})
# (qui, jeu, ambiance, sous-titres)
PLANS = [
 ('mere', 'question simple à table, voix posée et grave', TABLE, ['Tu ne manges rien ?', "C'est ton plat préféré."]),
 ('lea', 'ton neutre et calme, un simple constat', CRISE, ["J'ai trop mal au ventre,", 'maman.']),
 ('mere', 'expéditive, sans méchanceté', TABLE, ["C'est juste les règles.", 'Prends sur toi.']),
 ('lea', 'ton ferme et agacé, plus fort, sans crier', CRISE, ['Ça fait des années', 'que je prends sur moi !']),
 ('mere', 'elle appelle quelqu\u2019un qui sort de la pièce, ton normal, voix portée', CRISE, ['Léa, attends !']),
 ('sofia', 'question simple entre amies', BANC, ['Tous les mois comme ça ?', 'Tu en as parlé ?']),
 ('lea', 'ton neutre, un simple constat', BANC, ['À quoi bon ?', "Chez nous, c'est normal."]),
 ('sofia', 'conseil simple, ton calme', BANC, ['Note les dates.', 'Et montre-les à un médecin.']),
 ('mere', 'ton calme, parlé', NUIT, ['Tu dors ?', "J'ai retrouvé ça."]),
 ('lea', 'question simple, ton normal', NUIT, ["C'est quoi,", 'toutes ces croix ?']),
 ('mere', 'ton neutre, un simple constat', NUIT, ['Mes mauvais jours.', 'Tous les mois.']),
 ('mere', 'ton calme et simple', NUIT, ["On m'a dit que c'était normal.", "J'ai répété."]),
 ('mere', 'ton assuré et chaleureux', FIN, ['Cette fois, on prend rendez-vous.', 'Ensemble.']),
 ('lea', 'ton calme, comme une pensée', FIN, ['Pour la première fois,', "je n'y vais pas seule."]),
]

SAUTS = {2: ('mal', (290, 640)), 4: ('moi', (320, 590)), 10: ('croix', (260, 690)), 12: ('répété', (540, 540)), 13: ('Ensemble', (520, 670))}

def plan(i, qui, jeu, amb, st):
    img = f'regles-{i:02d}'; v = V.get(img, {})
    r = {'qui': qui, 'jeu': jeu, 'st': st}
    if i == 14: r['pensee'] = True
    p = {'img': f'serie-3/images/plans/{img}', 'repliques': r, **amb, 'queue': .12 if i != 14 else .4}
    x, y = v.get('centre', [384, 640]); z = v.get('zoom', 1.14)
    # une poussée d'un plan à l'autre, puis un recul : les deux personnages restent dans le cadre
    p['cam'] = [[1.0, 384, 688], [z, x, y]] if i % 2 else [[z, x, y], [1.02, 384, 688]]
    for c in ('bouche', 'yeux', 'sourcils', 'trait', 'sous_y', 'clin'):
        if c in v: p[c] = v[c]
    if i == 14: p.pop('bouche', None)
    if i in (4, 5): p['secousse'] = True
    if i in SAUTS:                       # saut sur le visage de qui parle, au mot qui compte
        mot, (fx, fy) = SAUTS[i]; a, b = p['cam']
        p['cam'] = [a, b, [1.5, fx, fy], [1.6, fx, fy]]; p['saut'] = mot
    return p

if __name__ == '__main__':
    d = f'{VIDEOS}/juste-les-regles'; os.makedirs(d, exist_ok=True)
    plans = [plan(i, *q) for i, q in enumerate(PLANS, 1)]
    plans.append({'fin': True, 'musique': 'chaud', 'queue': 1.0, 'tempo': 1.12, 'repliques': {'qui': 'lea', 'jeu': 'simple et chaleureuse, comme un conseil',
                  'st': ['Le kit complet est en bio,', "pour mieux gérer l'endométriose au quotidien."]}})
    ep = {'titre': "C'est juste les règles", 'couleurs': {'fonce': [30, 40, 58], 'accent': [240, 208, 160], 'clair': [246, 243, 238]}, 'images': '..', 'pull': None, 'trait': 2.0,
          'accroche': "« C'est juste les règles. »|Ma mère dit ça depuis toujours.", 'modele_voix': 'gemini-3.1-flash-tts-preview', 'tempo': 1.06, 'prises': 11, 'avis': 3, 'sobre': True, 'sous_titres': 'defile', 'vif': 1.0,
          'personnages': PERSOS, 'carte_fin': {'image': 'serie-2/images/plans/kit', 'lignes': ['Endométriose', 'Kit complet en bio'], 'sous': 'Pour mieux gérer au quotidien', 'bouton': 'Lien en bio'},
          'plans': plans}
    json.dump(ep, open(f'{d}/episode.json', 'w'), ensure_ascii=False, indent=1)
    print(len(plans), 'plans')

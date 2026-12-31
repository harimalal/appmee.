"""Écrit c-est-pour-quand/episode.json : anniversaire de Mamie, le ventre gonflé de Sofia pris pour une grossesse.
Usage : python3 serie-3/cpq.py   (depuis videos/) ; les repères des visages sont dans serie-3/visages-cpq.json"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__)); VIDEOS = os.path.dirname(ICI)
V = json.load(open(f'{ICI}/visages-cpq.json')) if os.path.exists(f'{ICI}/visages-cpq.json') else {}
JEU = "ton de conversation ordinaire, voix pleine et claire, débit vif, sans jouer, sans monter dans l'aigu, sans soupir, sans souffle audible, sans ajouter un mot"
PERSOS = {
 'sofia': {'nom': 'Sofia', 'voix': 'Kore', 'jeu': "Jeune femme française, " + JEU},
 'josy': {'nom': 'Tante Josy', 'voix': 'Aoede', 'jeu': "Femme française de 55 ans, voix posée et plutôt grave, " + JEU},
 'patrick': {'nom': 'Oncle Patrick', 'voix': 'Achird', 'jeu': "Homme français de 60 ans, voix grave, " + JEU},
 'mamie': {'nom': 'Mamie', 'voix': 'Vindemiatrix', 'jeu': "Femme française de 80 ans, voix posée et douce, " + JEU},
 'ines': {'nom': 'Inès', 'voix': 'Leda', 'jeu': "Jeune femme française de 24 ans, voix posée, " + JEU},
}
FETE = dict(musique='chaud', amb='calme', humeur={'vig': .05}); EMBALLE = dict(musique='tension', amb='calme', humeur={'vig': .08})
BAIN = dict(musique='douleur', amb='calme', humeur={'vig': .22}); AVEU = dict(musique='apaise', amb='calme', humeur={'vig': .10})
SOIR = dict(musique='apaise', amb='calme', humeur={'vig': .12})
# (qui, jeu, ambiance, sous-titres, pensée)
PLANS = [
 ('sofia', 'pensée, ton calme et simple', EMBALLE, ['Pourvu que personne', 'ne regarde mon ventre.'], True),
 ('josy', 'question simple, ton normal ; le prénom est Sofia, qui finit par le son a', FETE, ['Sofia ! Oh, ce petit ventre…', "C'est pour quand ?"], False),
 ('patrick', 'comme un simple renseignement donné à table, sans crier', FETE, ['Un bébé ! Attendez,', 'je sors le champagne !'], False),
 ('mamie', 'ton neutre, un simple constat', FETE, ['Je le savais.', 'Je commence les chaussons ce soir.'], False),
 ('ines', 'ton neutre, une information simple', FETE, ["J'ai déjà prévenu", 'le groupe de famille !'], False),
 ('josy', 'ton normal à voix pleine, sans chuchoter', EMBALLE, ["Chut, ne dis rien !", "C'est encore secret."], False),
 ('sofia', 'pensée, ton neutre, un simple constat', BAIN, ['Mal au ventre, gonflée…', 'et il faudrait sourire.'], True),
 ('ines', 'ton neutre, question simple', BAIN, ['Pardon.', "J'ai parlé trop vite, c'est ça ?"], False),
 ('sofia', 'ton calme et simple, une explication à une cousine ; la réplique commence par les mots Pas de bébé, à bien articuler', AVEU, ['Pas de bébé. Mon ventre', 'gonfle certaines semaines.'], False),
 ('sofia', 'ton normal et assuré, une annonce simple', AVEU, ['Fausse alerte ! Ce n’est pas un bébé,', "c'est l'endométriose."], False),
 ('patrick', 'question simple, ton normal', FETE, ['Et… je fais quoi,', 'du champagne ?'], False),
 ('josy', 'ton neutre et calme', SOIR, ['Pardon. Cette question,', 'je ne la poserai plus.'], False),
 ('mamie', 'ton calme et simple, voix grave et posée de grand-mère', SOIR, ['Les chaussons ?', 'Ce sera une housse pour ta bouillotte.'], False),
]
# mot sur lequel la caméra saute au visage (coordonnées du visage qui parle)
SAUTS = {2: ('quand', (560, 420)), 3: ('bébé', (540, 560)), 6: ('secret', (470, 560)), 7: ('sourire', (390, 560)), 10: ("l'endométriose", (384, 560))}

def plan(i, qui, jeu, amb, st, pensee):
    img = f'cpq-{i:02d}'; v = V.get(img, {})
    r = {'qui': qui, 'jeu': jeu, 'st': st}
    if pensee: r['pensee'] = True
    p = {'img': f'serie-3/images/plans/{img}', 'repliques': r, **amb, 'queue': .12}
    x, y = v.get('centre', [384, 640]); z = v.get('zoom', 1.14)
    p['cam'] = [[1.0, 384, 688], [z, x, y]] if i % 2 else [[z, x, y], [1.02, 384, 688]]
    for c in ('bouche', 'yeux', 'sourcils', 'trait', 'sous_y', 'clin'):
        if c in v: p[c] = v[c]
    if pensee: p.pop('bouche', None)
    if i in (3, 5): p['secousse'] = True
    if i in SAUTS:
        mot, (fx, fy) = SAUTS[i]; fx, fy = v.get('saut', [fx, fy]); a, b = p['cam']
        p['cam'] = [a, b, [1.5, fx, fy], [1.6, fx, fy]]; p['saut'] = mot
    return p

if __name__ == '__main__':
    d = f'{VIDEOS}/c-est-pour-quand'; os.makedirs(d, exist_ok=True)
    plans = [plan(i, *q) for i, q in enumerate(PLANS, 1)]
    plans.append({'fin': True, 'musique': 'chaud', 'queue': 1.0, 'tempo': 1.12, 'repliques': {'qui': 'sofia', 'jeu': 'simple et chaleureuse, comme un conseil',
                  'st': ['Le kit complet est en bio,', "pour mieux gérer l'endométriose au quotidien."]}})
    ep = {'titre': "C'est pour quand ?", 'couleurs': {'fonce': [38, 44, 66], 'accent': [168, 214, 196], 'clair': [246, 244, 236]}, 'images': '..', 'pull': None, 'trait': 2.0,
          'accroche': "« C'est pour quand ? »|Je ne suis pas enceinte.", 'encart': 'noir', 'modele_voix': 'gemini-3.1-flash-tts-preview', 'tempo': 1.06, 'prises': 11, 'avis': 3, 'sobre': True, 'sous_titres': 'defile', 'vif': 1.0,
          'personnages': PERSOS, 'carte_fin': {'image': 'serie-2/images/plans/kit', 'lignes': ['Endométriose', 'Kit complet en bio'], 'sous': 'Pour mieux gérer au quotidien', 'bouton': 'Lien en bio'},
          'plans': plans}
    json.dump(ep, open(f'{d}/episode.json', 'w'), ensure_ascii=False, indent=1)
    print(len(plans), 'plans')

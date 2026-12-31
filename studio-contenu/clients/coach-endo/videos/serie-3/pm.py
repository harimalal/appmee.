"""Écrit promotion-manquee/episode.json : le poste de chef d'équipe va à Hugo, Léa est jugée « trop absente ».
Usage : python3 serie-3/pm.py   (depuis videos/) ; les repères des visages sont dans serie-3/visages-pm.json"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__)); VIDEOS = os.path.dirname(ICI)
V = json.load(open(f'{ICI}/visages-pm.json')) if os.path.exists(f'{ICI}/visages-pm.json') else {}
JEU = "ton de conversation ordinaire, voix pleine et claire, débit vif, sans jouer, sans monter dans l'aigu, sans soupir, sans souffle audible, sans ajouter un mot"
PERSOS = {
 'lea': {'nom': 'Léa', 'voix': 'Autonoe', 'jeu': "Jeune femme française, voix naturelle et sincère, " + JEU},
 'marc': {'nom': 'Marc', 'voix': 'Zubenelgenubi', 'jeu': "Responsable français de 40 ans, posé, " + JEU},
 'hugo': {'nom': 'Hugo', 'voix': 'Umbriel', 'jeu': "Homme français de 30 ans, " + JEU},
 'karim': {'nom': 'Karim', 'voix': 'Charon', 'jeu': "Homme français de 35 ans, voix grave, " + JEU},
}
ANNONCE = dict(musique='chaud', amb='bureau', humeur={'vig': .05}); CHOC = dict(musique='tension', amb='bureau', humeur={'vig': .14})
FACE = dict(musique='tension', amb='calme', humeur={'vig': .10}); SEULE = dict(musique='douleur', amb='calme', humeur={'vig': .22})
ACCORD = dict(musique='apaise', amb='calme', humeur={'vig': .06}); SOIR = dict(musique='apaise', amb='bureau', humeur={'vig': .10})
# (qui, jeu, ambiance, sous-titres, pensée)
PLANS = [
 ('lea', 'pensée, ton calme et simple', ANNONCE, ['Deux ans que j’attends ce poste.', "C'est aujourd'hui ?"], True),
 ('marc', 'une annonce simple, ton normal', ANNONCE, ["Le nouveau chef d'équipe,", "c'est… Hugo !"], False),
 ('hugo', 'ton content et simple', ANNONCE, ['Moi ? Sérieux ?', 'Demain, je paie les croissants !'], False),
 ('karim', 'ton neutre, à mi-voix mais timbrée', CHOC, ["J'aurais parié sur toi, Léa."], False),
 ('lea', 'pensée, ton neutre, un simple constat', CHOC, ['Souris. Applaudis.', 'Ne pleure pas ici.'], True),
 ('lea', 'question simple et posée', FACE, ['Tu as une minute ?', 'Pourquoi pas moi ?'], False),
 ('marc', 'ton neutre, un peu gêné', FACE, ['Franchement ?', 'Tu as souvent été absente.'], False),
 ('lea', 'pensée, ton neutre, un simple constat', SEULE, ['Absente ? J’ai fini le dossier Durand', 'depuis mon canapé.'], True),
 ('lea', 'ton calme et simple, une information', FACE, ["J'ai une endométriose.", 'Certains jours, la douleur me bloque.'], False),
 ('marc', 'ton calme et simple', ACCORD, ['Je ne savais pas.', 'Je te croyais moins motivée.'], False),
 ('lea', 'ton assuré et posé', ACCORD, ['Juge mon travail.', 'Les critères par écrit, et une date ?'], False),
 ('marc', 'ton calme, un engagement simple', ACCORD, ['Critères vendredi.', 'On en reparle en mars. Promis.'], False),
 ('lea', 'ton calme et confiant', SOIR, ['Pas cette fois, Karim.', "Mais j'ai une date."], False),
]
# mot sur lequel la caméra saute au visage
SAUTS = {2: ('Hugo', (384, 560)), 7: ('absente', (384, 560)), 9: ('endométriose', (384, 560)), 11: ('travail', (384, 560))}

def plan(i, qui, jeu, amb, st, pensee):
    img = f'pm-{i:02d}'; v = V.get(img, {})
    r = {'qui': qui, 'jeu': jeu, 'st': st}
    if pensee: r['pensee'] = True
    p = {'img': f'serie-3/images/plans/{img}', 'repliques': r, **amb, 'queue': .12}
    x, y = v.get('centre', [384, 640]); z = v.get('zoom', 1.14)
    p['cam'] = [[1.0, 384, 688], [z, x, y]] if i % 2 else [[z, x, y], [1.02, 384, 688]]
    for c in ('bouche', 'yeux', 'sourcils', 'trait', 'sous_y', 'clin'):
        if c in v: p[c] = v[c]
    if pensee: p.pop('bouche', None)
    if i == 2: p['secousse'] = True
    if i == 8: p['tag'] = 'vis'
    if i in SAUTS:
        mot, (fx, fy) = SAUTS[i]; fx, fy = v.get('saut', [fx, fy]); a, b = p['cam']
        p['cam'] = [a, b, [1.5, fx, fy], [1.6, fx, fy]]; p['saut'] = mot
    return p

if __name__ == '__main__':
    d = f'{VIDEOS}/promotion-manquee'; os.makedirs(d, exist_ok=True)
    plans = [plan(i, *q) for i, q in enumerate(PLANS, 1)]
    plans.append({'fin': True, 'musique': 'chaud', 'queue': 1.0, 'tempo': 1.12, 'repliques': {'qui': 'lea', 'jeu': 'simple et chaleureuse, comme un conseil',
                  'st': ['Le kit complet est en bio,', "pour mieux gérer l'endométriose au quotidien."]}})
    ep = {'titre': "La promotion, c'est pour Hugo", 'couleurs': {'fonce': [30, 40, 58], 'accent': [184, 214, 208], 'clair': [246, 243, 238]}, 'images': '..', 'pull': None, 'trait': 2.3,
          'accroche': "La promotion, c'est pour Hugo.|Moi, j'étais « trop absente ».", 'encart': 'noir', 'modele_voix': 'gemini-3.1-flash-tts-preview', 'tempo': 1.06, 'prises': 11, 'avis': 3, 'sobre': True, 'sous_titres': 'defile', 'vif': 1.0,
          'personnages': PERSOS, 'carte_fin': {'image': 'serie-2/images/plans/kit', 'lignes': ['Endométriose', 'Kit complet en bio'], 'sous': 'Pour mieux gérer au quotidien', 'bouton': 'Lien en bio'},
          'plans': plans}
    json.dump(ep, open(f'{d}/episode.json', 'w'), ensure_ascii=False, indent=1)
    print(len(plans), 'plans')

"""Écrit les episode.json de la série 3 (refuser-afterwork, dire-ou-taire, reprise-arret), avec le constructeur de plans de la série 2.
Usage : python3 serie-3/episodes.py   (depuis videos/)"""
import importlib.util, json, os
ICI = os.path.dirname(os.path.abspath(__file__)); VIDEOS = os.path.dirname(ICI)
spec = importlib.util.spec_from_file_location('s2', f'{VIDEOS}/serie-2/episodes.py'); s2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s2)
s2.V = json.load(open(f'{ICI}/visages.json')) if os.path.exists(f'{ICI}/visages.json') else {}
s2.I = 'serie-3/images/plans/'
P, m, DOUL, BUR, APAISE, CHAUD, VISAGE = s2.P, s2.m, s2.DOUL, s2.BUR, s2.APAISE, s2.CHAUD, s2.VISAGE

CALME = "d'un ton neutre et calme, comme un simple constat dit à une amie"
NAT = "naturel, débit vif, sans surjouer, sans souffle audible, sans ajouter un mot"
PERSOS = {
 'sofia': {'nom': 'Sofia', 'voix': 'Kore', 'jeu': "Jeune femme française qui raconte sa journée à une personne proche. Voix claire, naturelle et sincère, émotion juste et retenue, jamais théâtrale. Pas de soupir, pas de souffle audible, pas de chuchotement. N'ajoute aucun mot"},
 'thomas': {'nom': 'Thomas', 'voix': 'Sadachbia', 'jeu': "Collègue français de 28 ans, voix d'homme, chaleureux et insistant sans lourdeur, " + NAT},
 'hugo': {'nom': 'Hugo', 'voix': 'Umbriel', 'jeu': "Chef d'équipe français de 40 ans, voix d'homme grave, enthousiaste, un peu maladroit, " + NAT},
 'nadia': {'nom': 'Nadia', 'voix': 'Sulafat', 'jeu': "Femme française de 52 ans, comptable, posée et bienveillante, " + NAT},
}
def pense(img, jeu, *st, **k): return P(img, 'sofia', jeu, *st, pensee=True, tag=k.pop('tag', 'vis'), **k)
def dit(img, qui, jeu, *st, **k): return P(img, qui, jeu, *st, tag=k.pop('tag', 'voit'), **k)
CTA = P(None, 'sofia', 'simple et chaleureuse, comme un conseil', 'Le kit complet est en bio,', "pour mieux gérer l'endométriose au quotidien.")
RUE = dict(amb='rue')

PLANS = [
 pense('sofia-bureau', CALME, 'Quelle excuse je vais', 'encore pouvoir trouver ?', **m(DOUL, tag=None, amb='bureau')),
 dit('thomas-bureau', 'thomas', 'sympathique et enjoué', 'Sofia ! Afterwork à dix-neuf heures.', 'Tu viens, cette fois ?', **BUR),
 pense('sofia-bureau', CALME, '« Cette fois ».', "J'ai déjà dit non deux fois.", cadre=VISAGE, **m(DOUL, amb='bureau')),
 dit('sofia-bureau', 'sofia', 'hésitante, polie', 'Euh…', 'je vais voir.', **BUR),
 dit('hugo-rue', 'hugo', 'entraînant', 'Allez, un verre !', 'Ça soude une équipe.', **m(BUR, RUE)),
 dit('thomas-rue', 'thomas', 'étonné, sans reproche', "T'es jamais dispo,", 'en ce moment.', **m(BUR, RUE)),
 pense('sofia-rue', CALME, 'Ils croient que je les évite.', "J'ai juste mal.", **m(DOUL, RUE)),
 pense('sofia-rue', 'décidée, posée', "Cette fois, pas d'excuse inventée.", "Une phrase, c'est tout.", cadre=VISAGE, **m(APAISE, RUE)),
 dit('sofia-rue-decidee', 'sofia', 'claire, calme et souriante', 'Pas ce soir, merci.', 'Jeudi midi, je déjeune avec vous.', **m(APAISE, RUE, tag=None)),
 dit('nadia-rue', 'nadia', 'douce, sans poser de question', "D'accord.", 'Rentre bien, et prends soin de toi.', **m(CHAUD, RUE)),
 dit('thomas-bar', 'thomas', 'content, convivial', "Jeudi midi, c'est noté.", 'Je réserve pour quatre !', **CHAUD),
 pense('sofia-maison', 'soulagée, sincère', "J'ai dit non.", "Et personne ne m'en veut.", **CHAUD),
 CTA]

# ---- Épisode « Le dire ou non à son chef » (Léa et Marc, open space, un souvenir à la maison) ----
V_DT = {**json.load(open(f'{VIDEOS}/serie-2/visages.json')), **(json.load(open(f'{ICI}/visages.json')) if os.path.exists(f'{ICI}/visages.json') else {})}
SOUVENIR = dict(musique='douleur', amb='calme', humeur={'vig': .3, 'gris': .45})
L = lambda img, jeu, *st, **k: P(img, 'lea', jeu, *st, tag=k.pop('tag', 'voit'), **k)
M = lambda img, jeu, *st, **k: P(img, 'marc', jeu, *st, tag=k.pop('tag', 'voit'), **k)
NEUF = 'lea-bureau-ensemble'
DIRE = [
 s2.pense(NEUF, CALME, 'Je lui dis,', 'ou je me tais ?', **m(DOUL, tag=None, amb='bureau')),
 M('marc-parle', 'cordial, sans reproche', 'Léa, deux retards ce mois-ci.', 'Il se passe quelque chose ?', **BUR),
 s2.pense('lea-pensive', CALME, 'Si je dis tout,', 'il me verra autrement ?', cadre=VISAGE, **m(DOUL, amb='bureau')),
 L('lea-facade', 'polie, elle minimise', 'Non, non…', "c'est les transports.", **BUR),
 M('marc-parle', 'posé et ouvert', "D'accord.", "Si tu veux en parler, je t'écoute.", **BUR),
 s2.pense('lea-bord-lit', CALME, "Lundi, j'ai mis une heure", 'à me lever.', **SOUVENIR),
 s2.pense('lea-pensive', 'décidée, posée', "Je n'ai pas à donner un nom.", 'Juste mon besoin.', **m(APAISE, amb='bureau')),
 L('lea-parle', 'claire et calme', "Marc, j'ai un souci de santé", 'qui revient chaque mois.', **m(APAISE, tag=None)),
 L('lea-parle', 'simple, une vraie question', 'Ces matins-là,', 'je peux commencer de chez moi ?', cadre=VISAGE, **m(APAISE, tag=None)),
 M('marc-doux', 'simple, arrangeant', 'On essaie deux mois.', "Tu n'as pas à te justifier.", **CHAUD),
 M('marc-doux', 'comme une affirmation tranquille, la voix descend en fin de phrase, pas une question', 'Et la médecine du travail', 'peut nous aider.', **CHAUD),
 s2.pense('lea-apaisee', 'soulagée, sincère', "J'ai dit ce qu'il fallait.", 'Pas plus.', **CHAUD),
 s2.CTA]

# ---- Mise en scène BD (Hari, 31/12/2026) : coupes sur les mots, yeux en gros plan, décor éteint, onomatopées dessinées ----
def mise_en_scene():
    cam = lambda x, y, a, b=None: [[a, x, y], [b or a*1.06, x, y]]
    mot = lambda a, texte, xy, **k: dict(genre='mot', a=a, texte=texte, xy=list(xy), **k)
    obj = lambda a, genre, xy, **k: dict(genre=genre, a=a, xy=list(xy), **k)
    I2 = 'serie-2/images/plans/'
    q = lambda a, xy, corps=200, **k: mot(a, '?', xy, coul='jaune', corps=corps, anim='flotte', **k)
    etoiles = lambda a, *pts: [obj(a, 'etincelle', xy, anim='flotte', coul=c) for xy, c in zip(pts, ('jaune', 'blanc')*3)]
    return {
     1: dict(coupes=[dict(a='ou', cam=cam(214, 850, 2.7, 3.05), noir=.75, lignes=[214, 813], choc=True, flash=True)],
             bd=[q('ou', (165, 620)), q(.95, (915, 540), 150, angle=12), q(1.15, (890, 1130), 120, angle=-14)]),
     2: dict(cam=cam(396, 660, 1.12, 1.24),
             coupes=[dict(a='deux', cam=cam(396, 650, 1.45, 1.55), choc=True),
                     dict(a='Il', img=I2 + 'lea-pensive', cam=cam(378, 700, 2.3, 2.75), noir=.8, lignes=[378, 660], choc=True, flash=True)],
             bd=[mot(0, 'TOC TOC', (560, 330), coul='blanc', corps=140, anim='tremble', fin='deux'),
                 obj('deux', 'calendrier', (880, 440), titre='RETARDS', grand='×2', anim='bat', fin='Il', taille_ecran=.9),
                 mot('Il', 'GLOUPS', (700, 420), coul='bleu', corps=150, angle=9), obj('Il', 'goutte', (940, 700), anim='tombe')]),
     3: dict(coupes=[dict(a=0, cam=cam(378, 700, 2.4, 3.0), noir=.7, lignes=[378, 660]),
                     dict(a='il', cam=cam(378, 600, 1.15, 1.18), noir=.75, choc=True, flash=True)],
             bd=[obj('il', 'pensee', (540, 470), tete=I2 + 'lea-bord-lit', cadre=[215, 420, 545, 900], l=560, h=390, anim='flotte'),
                 dict(genre='tampon', a='autrement', texte='FRAGILE ?', xy=[760, 690], corps=80),
                 q('verra', (135, 800), 150)]),
     4: dict(cam=cam(395, 720, 1.18, 1.25),
             coupes=[dict(a="c'est", cam=cam(395, 690, 1.6, 1.75), choc=True)],
             bd=[mot(0, 'HUM…', (300, 390), coul='blanc', corps=112, anim='monte'), obj(.2, 'goutte', (880, 760), anim='tombe'),
                 obj('transports', 'train', (855, 420), anim='tremble'), q('transports', (170, 700), 130)]),
     5: dict(cam=cam(396, 660, 1.0, 1.12),
             coupes=[dict(a='Si', cam=cam(396, 650, 1.55, 1.72), choc=True)],
             bd=[obj('parler', 'oreille', (850, 430), anim='bat'), mot("t'écoute", '…', (200, 420), coul='blanc', corps=200)]),
     6: dict(coupes=[dict(a=0, cam=cam(378, 700, 1.15, 1.28), noir=.45, flash=True, fondu=False),
                     dict(a='une', cam=cam(380, 830, 1.65, 1.85), noir=.6, choc=True),
                     dict(a='lever', cam=cam(378, 640, 2.7, 3.0), noir=.7, lignes=[378, 610], choc=True, flash=True)],
             bd=[obj(.1, 'reveil', (860, 420), anim='tremble', fin='lever'),
                 mot(.15, 'DRIIING', (380, 330), coul='jaune', corps=140, anim='tremble', fin='une'),
                 mot('une', 'AÏE', (850, 1060), coul='orange', corps=170, fond='blanc', anim='bat', fin='lever'),
                 dict(genre='tampon', a='lever', texte='+1 H', xy=[800, 430], corps=110)]),
     7: dict(coupes=[dict(a=0, cam=cam(378, 700, 2.15, 2.6), noir=.8, lignes=[378, 660], flash=True),
                     dict(a='Juste', cam=cam(378, 690, 1.12, 1.24), choc=True, flash=True)],
             bd=[obj('nom', 'cadenas', (860, 450), anim='bat', fin='Juste'), mot('nom', 'CLIC', (240, 440), coul='jaune', corps=160, fin='Juste'),
                 obj('Juste', 'ampoule', (850, 390), anim='bat'), *etoiles('besoin', (130, 400), (90, 720), (980, 720))]),
     8: dict(cam=cam(389, 640, 1.08, 1.18),
             coupes=[dict(a='souci', img='serie-3/images/plans/' + NEUF, pull_zone=[0, 0, 400, 1376], trait=2.2, cam=cam(546, 690, 2.7, 3.0), noir=.6, choc=True),
                     dict(a='qui', cam=cam(389, 610, 1.4, 1.5), choc=True)],
             bd=[mot(0, 'BOUM', (230, 430), coul='orange', corps=130, anim='bat', fin='souci'),
                 mot(.35, 'BOUM', (850, 600), coul='orange', corps=110, anim='bat', angle=9, fin='souci'),
                 q('santé', (900, 430), 160, fin='qui'),
                 obj('revient', 'calendrier', (855, 430), titre='CHAQUE MOIS', anim='bat', taille_ecran=.95)]),
     9: dict(coupes=[dict(a=0, cam=cam(389, 540, 2.3, 2.5), noir=.55, lignes=[389, 496]),
                     dict(a='je', cam=cam(389, 640, 1.15, 1.28), choc=True, flash=True)],
             bd=[obj('chez', 'maison', (850, 420), anim='flotte'), q('moi', (190, 470), 170)]),
     10: dict(cam=cam(353, 720, 1.0, 1.08),
              coupes=[dict(a='Tu', img=I2 + 'lea-apaisee', cam=cam(344, 660, 2.0, 2.3), lignes=[344, 611], noir=.35, choc=True, flash=True),
                      dict(a='justifier', cam=cam(353, 760, 1.15, 1.22), choc=True)],
              bd=[mot('essaie', 'OK !', (780, 390), coul='jaune', corps=155, fond='blanc', anim='bat', fin='Tu'),
                  obj('deux', 'calendrier', (185, 480), titre='MOIS', grand='2', anim='flotte', fin='Tu', taille_ecran=.8),
                  mot('Tu', '!', (880, 450), coul='jaune', corps=260, anim='bat', fin='justifier'),
                  *etoiles('justifier', (110, 420), (960, 380), (970, 1150))]),
     11: dict(cam=cam(353, 740, 1.12, 1.2),
              coupes=[dict(a='peut', cam=cam(353, 690, 1.5, 1.62), choc=True)],
              bd=[obj('médecine', 'croix', (855, 430), anim='bat'), *etoiles('aider', (110, 420), (140, 1180))]),
     12: dict(coupes=[dict(a=0, cam=cam(344, 660, 2.2, 2.5), noir=.6),
                      dict(a='Pas', cam=cam(360, 700, 1.25, 1.05), flash=True, choc=True)],
              bd=[mot('Pas', 'OUF !', (540, 360), coul='vert', corps=170, anim='monte'),
                  *etoiles('Pas', (120, 500), (960, 540), (100, 1000), (980, 1040))]),
    }

BD_V3 = False   # version 3 (mise en scène BD) essayée et non retenue par Hari : gardée pour plus tard, pas appliquée

def ecrit_dire():
    ancien = s2.V, s2.I
    s2.V, s2.I = V_DT, 'serie-2/images/plans/'
    plans = [s2.plan(q, i) for i, q in enumerate(DIRE, 1)]
    plans[0]['img'] = 'serie-3/images/plans/' + NEUF
    plans[0]['pull_zone'] = [0, 0, 400, 1376]                  # la cravate de Marc reste bleu marine
    s2.V, s2.I = ancien
    for i, mise_ in (mise_en_scene().items() if BD_V3 else ()):
        plans[i-1].update(mise_); plans[i-1]['queue'] = .3 if i == 12 else .12   # moins de temps morts entre les répliques
    d = f'{VIDEOS}/dire-ou-taire'; os.makedirs(d, exist_ok=True)
    ep = {'titre': "Le dire ou non à son chef", 'couleurs': {'fonce': [30, 40, 58], 'accent': [184, 214, 208], 'clair': [246, 243, 238]}, 'images': '..', 'pull': [70, 108, 112], 'trait': 2.5,
          'accroche': "Deux retards ce mois-ci.|Mon chef veut comprendre.", 'modele_voix': 'gemini-3.1-flash-tts-preview', 'tempo': 1.06, 'prises': 11, 'avis': 3, 'sobre': True, 'sous_titres': 'defile', 'vif': 1.0,
          'personnages': {k: s2.PERSOS[k] for k in ('lea', 'marc')},
          'carte_fin': {'image': 'serie-2/images/plans/kit', 'lignes': ['Endométriose', 'Kit complet en bio'], 'sous': 'Pour mieux gérer au quotidien', 'bouton': 'Lien en bio'},
          'plans': plans}
    json.dump(ep, open(f'{d}/episode.json', 'w'), ensure_ascii=False, indent=1)
    print(len(plans), 'plans (dire-ou-taire)')

# ---- Épisode « Reprendre après un arrêt maladie » (Sofia, Marc, Thomas, open space, un souvenir à la maison) ----
S = lambda img, jeu, *st, **k: P(img, 'sofia', jeu, *st, tag=k.pop('tag', 'voit'), **k)
T = lambda img, jeu, *st, **k: P(img, 'thomas', jeu, *st, tag=k.pop('tag', 'voit'), **k)
RETOUR = 'sofia-bureau-retour'
REPRISE = [
 pense(RETOUR, CALME + ', voix basse et posée', 'Est-ce que je vais tenir,', 'ce premier jour ?', **m(DOUL, tag=None, amb='bureau')),
 T('thomas-bureau', 'chaleureux, ravi de la revoir', 'Sofia ! Alors, ça y est,', 'tout va mieux ?', **BUR),
 pense('sofia-bureau', CALME, 'Mieux, oui.', 'Guérie, non.', cadre=VISAGE, **m(DOUL, amb='bureau')),
 S('sofia-parle', "d'un ton neutre et posé, voix basse, sans monter dans les aigus", 'Oui, oui…', 'ça va.', **BUR),
 M('marc-parle', 'cordial et content, sans reproche', 'Parfait.', 'Je te rends tes cinq dossiers.', **BUR),
 pense('sofia-maison', CALME, 'Il y a trois jours,', 'je ne quittais pas ma bouillotte.', **SOUVENIR),
 pense('sofia-bureau', CALME, 'Si je dis oui à tout,', 'je ne tiendrai pas.', **m(DOUL, amb='bureau')),
 S('sofia-parle', 'claire et calme, en articulant bien chaque syllabe', 'Marc, cette semaine,', "j'en reprends deux. Pas cinq.", **m(APAISE, tag=None)),
 S('sofia-parle', 'simple, une vraie question', 'Et vendredi,', 'on fait le point ensemble ?', cadre=VISAGE, **m(APAISE, tag=None)),
 M('marc-doux', 'simple, arrangeant', 'Ça me va.', 'Lesquels tu gardes ?', **CHAUD),
 T('thomas-bureau', 'serviable et simple', "J'en prends un.", 'Montre-moi où tu en étais.', **CHAUD),
 pense('sofia-parle', 'soulagée, sincère', 'Je reviens.', 'Une marche à la fois.', **CHAUD),
 CTA]

def ecrit_reprise():
    ancien = s2.V, s2.I
    s2.V, s2.I = V_DT, ''
    plans = [s2.plan(q, i) for i, q in enumerate(REPRISE, 1)]
    s2.V, s2.I = ancien
    for p_ in plans:                                            # image de la série 3 si elle existe, sinon de la série 2
        if 'img' in p_:
            p_['img'] = ('serie-3' if os.path.exists(f"{VIDEOS}/serie-3/images/plans/{p_['img']}.jpg") else 'serie-2') + '/images/plans/' + p_['img']
    plans[0]['clin'] = False                                  # couverture : yeux ouverts
    plans[0]['sous_y'] = 1700                                 # le visage est bas : le sous-titre passe sous le menton
    plans[5]['trait'] = 1.2                                   # la maille de la bouillotte noircit avec un trait épais
    plans[11]['bouche'] = V_DT['sofia-parle']['bouche']; plans[11]['bouche_fermee'] = True   # pensée : bouche close
    d = f'{VIDEOS}/reprise-arret'; os.makedirs(d, exist_ok=True)
    ep = {'titre': "Reprendre après un arrêt maladie", 'couleurs': {'fonce': [30, 40, 58], 'accent': [198, 204, 234], 'clair': [246, 243, 238]}, 'images': '..', 'pull': None, 'trait': 2.5,
          'accroche': "Retour d'arrêt maladie.|On me croit guérie.", 'modele_voix': 'gemini-3.1-flash-tts-preview', 'tempo': 1.06, 'prises': 11, 'avis': 3, 'sobre': True, 'sous_titres': 'defile', 'vif': 1.0,
          'personnages': {'sofia': PERSOS['sofia'], 'thomas': PERSOS['thomas'], 'marc': s2.PERSOS['marc']},
          'carte_fin': {'image': 'serie-2/images/plans/kit', 'lignes': ['Endométriose', 'Kit complet en bio'], 'sous': 'Pour mieux gérer au quotidien', 'bouton': 'Lien en bio'},
          'plans': plans}
    json.dump(ep, open(f'{d}/episode.json', 'w'), ensure_ascii=False, indent=1)
    print(len(plans), 'plans (reprise-arret)')

if __name__ == '__main__':
    d = f'{VIDEOS}/refuser-afterwork'; os.makedirs(d, exist_ok=True)
    ep = {'titre': "Refuser l'afterwork sans s'excuser", 'couleurs': {'fonce': [30, 40, 58], 'accent': [236, 202, 168], 'clair': [246, 243, 238]}, 'images': '..', 'pull': None, 'trait': 2.5,
          'accroche': "Ils sortent.|J'ai mal au ventre.", 'modele_voix': 'gemini-3.1-flash-tts-preview', 'tempo': 1.06, 'prises': 11, 'avis': 3, 'sobre': True, 'sous_titres': 'defile', 'personnages': PERSOS,
          'carte_fin': {'image': 'serie-2/images/plans/kit', 'lignes': ['Endométriose', 'Kit complet en bio'], 'sous': 'Pour mieux gérer au quotidien', 'bouton': 'Lien en bio'},
          'plans': [s2.plan(q, i) for i, q in enumerate(PLANS, 1)]}
    json.dump(ep, open(f'{d}/episode.json', 'w'), ensure_ascii=False, indent=1)
    print(len(ep['plans']), 'plans')
    ecrit_dire()
    ecrit_reprise()

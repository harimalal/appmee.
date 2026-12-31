"""Écrit les episode.json de la série 3 (refuser-afterwork, dire-ou-taire), avec le constructeur de plans de la série 2.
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

def ecrit_dire():
    ancien = s2.V, s2.I
    s2.V, s2.I = V_DT, 'serie-2/images/plans/'
    plans = [s2.plan(q, i) for i, q in enumerate(DIRE, 1)]
    plans[0]['img'] = 'serie-3/images/plans/' + NEUF
    plans[0]['pull_zone'] = [0, 0, 400, 1376]                  # la cravate de Marc reste bleu marine
    s2.V, s2.I = ancien
    d = f'{VIDEOS}/dire-ou-taire'; os.makedirs(d, exist_ok=True)
    ep = {'titre': "Le dire ou non à son chef", 'couleurs': {'fonce': [30, 40, 58], 'accent': [184, 214, 208], 'clair': [246, 243, 238]}, 'images': '..', 'pull': [70, 108, 112], 'trait': 2.5,
          'accroche': "Deux retards ce mois-ci.|Mon chef veut comprendre.", 'modele_voix': 'gemini-3.1-flash-tts-preview', 'tempo': 1.06, 'prises': 11, 'avis': 3, 'sobre': True, 'sous_titres': 'defile', 'vif': 1.0,
          'personnages': {k: s2.PERSOS[k] for k in ('lea', 'marc')},
          'carte_fin': {'image': 'serie-2/images/plans/kit', 'lignes': ['Endométriose', 'Kit complet en bio'], 'sous': 'Pour mieux gérer au quotidien', 'bouton': 'Lien en bio'},
          'plans': plans}
    json.dump(ep, open(f'{d}/episode.json', 'w'), ensure_ascii=False, indent=1)
    print(len(plans), 'plans (dire-ou-taire)')

if __name__ == '__main__':
    d = f'{VIDEOS}/refuser-afterwork'; os.makedirs(d, exist_ok=True)
    ep = {'titre': "Refuser l'afterwork sans s'excuser", 'couleurs': {'fonce': [30, 40, 58], 'accent': [236, 202, 168], 'clair': [246, 243, 238]}, 'images': '..', 'pull': None, 'trait': 2.5,
          'accroche': "Ils sortent.|J'ai mal au ventre.", 'modele_voix': 'gemini-3.1-flash-tts-preview', 'tempo': 1.06, 'prises': 11, 'avis': 3, 'sobre': True, 'sous_titres': 'defile', 'personnages': PERSOS,
          'carte_fin': {'image': 'serie-2/images/plans/kit', 'lignes': ['Endométriose', 'Kit complet en bio'], 'sous': 'Pour mieux gérer au quotidien', 'bouton': 'Lien en bio'},
          'plans': [s2.plan(q, i) for i, q in enumerate(PLANS, 1)]}
    json.dump(ep, open(f'{d}/episode.json', 'w'), ensure_ascii=False, indent=1)
    print(len(ep['plans']), 'plans')
    ecrit_dire()

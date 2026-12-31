"""Écrit les 5 episode.json de la série 2 à partir des textes ci-dessous et des visages relevés (visages.json).
Usage : python3 serie-2/episodes.py   (depuis videos/)"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__)); VIDEOS = os.path.dirname(ICI)
V = json.load(open(f'{ICI}/visages.json')) if os.path.exists(f'{ICI}/visages.json') else {}
I = 'serie-2/images/plans/'

PERSOS = {
 'lea': {'nom': 'Léa', 'voix': 'Autonoe', 'jeu': "Jeune femme française qui raconte sa journée à une personne proche. Voix claire, bien timbrée, naturelle et sincère, intonations vivantes, émotion juste et retenue, jamais théâtrale, jamais surjouée. Débit naturel et allant. Pas de soupir, pas de souffle audible, pas de chuchotement. N'ajoute aucun mot, ni cri, ni rire"},
 'sofia': {'nom': 'Sofia', 'voix': 'Kore', 'jeu': "Collègue française, ton léger et familier, naturel, débit vif, sans surjouer, sans souffle audible"},
 'marc': {'nom': 'Marc', 'voix': 'Zubenelgenubi', 'jeu': "Responsable français, posé, sympathique, naturel, débit vif, sans surjouer, sans souffle audible"},
 'karim': {'nom': 'Karim', 'voix': 'Charon', 'jeu': "Collègue français, un peu taquin, naturel, débit vif, sans surjouer, sans souffle audible"},
 'docteur1': {'nom': 'Médecin', 'voix': 'Algieba', 'jeu': "Médecin français d'une soixantaine d'années, voix posée et naturelle, débit normal, sans surjouer, sans souffle audible"},
 'docteur2': {'nom': 'Médecin', 'voix': 'Gacrux', 'jeu': "Médecin française d'une quarantaine d'années, voix posée, chaleureuse et naturelle, débit normal, sans surjouer, sans souffle audible"},
}
LARGE, VISAGE = 'large', 'visage'
def P(img, qui, jeu, *st, **k): return dict(img=img, qui=qui, jeu=jeu, st=list(st), **k)
def pense(img, jeu, *st, **k): return P(img, 'lea', jeu, *st, pensee=True, tag=k.pop('tag', 'vis'), **k)
def dit(img, qui, jeu, *st, **k): return P(img, qui, jeu, *st, tag=k.pop('tag', 'voit'), **k)
CTA = P(None, 'lea', 'simple et chaleureuse, comme un conseil', 'Le kit complet est en bio,', "pour mieux gérer l'endométriose au quotidien.")
DOUL = dict(musique='douleur', amb='bureau_sourd', humeur={'vig': .22}); BUR = dict(musique='tension', amb='bureau', humeur={'vig': .06})
APAISE = dict(musique='apaise', amb='calme', humeur={'vig': .06}); CHAUD = dict(musique='chaud', amb='calme', humeur={'vig': .06})
MAISON = dict(musique='douleur', amb='calme', humeur={'vig': .2}); TRAIN = dict(amb='train')
def m(*d, **k):
    r = {}
    for x in d: r.update(x)
    r.update(k); return r

# couleurs d'habillage et tenue de Léa (le pull marine d'origine est reteinté) : elles changent d'un épisode à l'autre
EPISODES = {
 'fatigue': dict(titre="Quand ce n'est plus juste de la fatigue", accroche='10 h de sommeil.|Encore épuisée.', accent=[236, 214, 178], pull=None, plans=[
  pense('lea-bord-lit', 'd\'un ton neutre et calme, comme un simple constat dit à une amie', "J'ai dormi dix heures,", 'et je suis encore épuisée.', **m(MAISON, tag=None)),
  pense('lea-bord-lit', 'd\'un ton neutre et calme, comme un simple constat dit à une amie', 'Me lever, déjà,', "c'est un effort.", cadre=VISAGE, **MAISON),
  dit('karim-parle', 'karim', 'sympathique, sans arrière-pensée', "T'as l'air fatiguée.", 'Grosse soirée ?', **BUR),
  dit('lea-facade', 'lea', 'polie, elle minimise', 'Non, non.', 'Mal dormi, c\'est tout.', **BUR),
  pense('lea-pensive', 'd\'un ton neutre et calme, comme un simple constat dit à une amie', "Ce n'est pas vrai.", "J'ai très bien dormi.", **DOUL),
  pense('lea-reunion', 'lasse, factuelle', 'En réunion, je relis', 'trois fois la même phrase.', **DOUL),
  dit('marc-parle', 'marc', 'cordial, question de réunion', "Léa, t'en penses quoi ?", **BUR),
  pense('lea-reunion', 'gênée, sincère', "Je n'ai rien suivi.", 'Et personne ne sait pourquoi.', cadre=VISAGE, **DOUL),
  pense('lea-canape', 'simple, un peu triste', 'Le soir, je m\'endors', 'avec mon manteau.', **MAISON),
  pense('lea-ecrit', 'calme, décidée', 'Alors, je note les jours', 'où ça arrive.', **APAISE),
  pense('carnet', 'surprise, posée', 'Ça revient souvent', 'aux mêmes dates.', **APAISE),
  dit('lea-cabinet', 'lea', 'claire et calme', 'Docteur, ce n\'est pas', 'juste de la fatigue.', **m(APAISE, tag=None)),
  pense('lea-apaisee', 'soulagée, sincère', 'Je ne suis pas paresseuse.', "Je ne l'ai jamais été.", **CHAUD), CTA]),

 'cycle-planning': dict(titre='Cycle et planning', accroche='Pile la|mauvaise semaine.', accent=[190, 214, 230], pull=[104, 128, 150], plans=[
  pense('lea-agenda', 'inquiète, directe', 'Ma présentation tombe jeudi.', 'Pile la mauvaise semaine.', **m(DOUL, tag=None)),
  pense('calendrier', 'factuelle', 'Je le sais :', "tous les mois, c'est pareil.", **DOUL),
  dit('marc-parle', 'marc', 'cordial et pressé', 'Jeudi, neuf heures,', "devant le client. C'est bon ?", **BUR),
  dit('lea-facade', 'lea', 'polie, un peu trop vite', 'Oui, oui.', "C'est noté !", **BUR),
  pense('lea-pensive', 'regret simple', "J'aurais dû", 'dire quelque chose.', **DOUL),
  pense('lea-presente', 'd\'un ton neutre et calme, comme un simple constat dit à une amie', 'Le jour J, je tiens ma phrase.', 'Et je tiens la table.', **DOUL),
  dit('karim-parle', 'karim', 'attentionné, sans reproche', "T'étais plus à l'aise,", 'la dernière fois.', **BUR),
  pense('lea-pensive', 'lucide', 'La dernière fois,', "c'était une autre semaine.", cadre=VISAGE, **DOUL),
  pense('calendrier', 'calme, décidée', 'Alors maintenant, je regarde', 'mon cycle avant de dire oui.', cam='etoile', **APAISE),
  dit('lea-parle', 'lea', 'claire et calme', "Marc, le mardi d'après,", 'ça te va ?', **m(APAISE, tag=None)),
  dit('marc-doux', 'marc', 'simple, arrangeant', 'Mardi ?', 'Oui, ça marche aussi.', **CHAUD),
  pense('lea-apaisee', 'soulagée, sincère', 'Le même travail.', 'Juste la bonne semaine.', **CHAUD), CTA]),

 'deplacement-pro': dict(titre='Déplacement pro et douleur', accroche="Encore 2 h de train.|J'ai mal.", accent=[226, 200, 164], pull=[168, 134, 98], plans=[
  pense('lea-train-douleur', 'd\'un ton neutre et calme, comme un simple constat dit à une amie', 'Il reste deux heures de train,', "et j'ai mal au ventre.", **m(DOUL, TRAIN, tag=None)),
  pense('lea-train-douleur', 'factuelle', 'Je ne trouve', 'aucune position.', cadre=VISAGE, **m(DOUL, TRAIN)),
  dit('marc-parle', 'marc', 'cordial, au téléphone', 'Léa, tu relis le dossier', "avant d'arriver ?", **BUR),
  dit('lea-train-tel', 'lea', 'polie, elle assure', 'Oui,', 'je suis dessus !', **m(BUR, TRAIN)),
  pense('lea-train-douleur', 'honnête, à plat', "Le dossier, je ne l'ai", 'même pas ouvert.', **m(DOUL, TRAIN)),
  pense('lea-train-couloir', 'factuelle, elle confie', 'Je fais semblant de téléphoner.', 'En fait, je marche pour que ça passe.', **m(DOUL, TRAIN)),
  pense('lea-gare', 'découragée, simple', "J'arrive.", 'Et ma journée commence à peine.', **m(DOUL, amb='rue')),
  pense('kit', 'active, simple', "Maintenant, j'ai toujours ma trousse :", "bouillotte, eau, de quoi grignoter.", cam='trousse', **APAISE),
  dit('lea-parle', 'lea', 'claire et calme', 'Marc, la prochaine fois,', 'je pars la veille.', **m(APAISE, tag=None)),
  dit('marc-doux', 'marc', 'simple, arrangeant', "La veille ? D'accord.", 'On réserve comme ça.', **CHAUD),
  pense('lea-train-serein', 'soulagée, sincère', 'Le même trajet.', 'Mais plus la même journée.', **m(CHAUD, TRAIN)), CTA]),

 'open-space': dict(titre='Open space : se préserver', accroche='Mal au ventre.|En plein open space.', accent=[206, 210, 226], pull=[128, 126, 132], plans=[
  pense('lea-open-space', 'd\'un ton neutre et calme, comme un simple constat dit à une amie', "J'ai mal.", 'Et je suis au milieu de vingt personnes.', **m(DOUL, tag=None, amb='bureau')),
  pense('lea-open-space', 'concentrée', 'Alors je fixe mon écran,', "et j'attends que ça passe.", cadre=VISAGE, **m(DOUL, amb='bureau')),
  dit('sofia-parle', 'sofia', 'curieuse, amicale', 'Ça va ?', 'Tu fais la tête ?', **BUR),
  dit('lea-facade', 'lea', 'polie, elle esquive', 'Non, non,', 'je suis concentrée !', **BUR),
  pense('lea-pensive', 'd\'un ton neutre et calme, comme un simple constat dit à une amie', 'Concentrée, oui.', 'À ne rien laisser paraître.', **DOUL),
  pense('lea-bruit', 'tendue, sans crier', 'Le bruit, la lumière, les passages :', "aujourd'hui, c'est trop.", **m(DOUL, amb='bureau')),
  pense('lea-escalier', 'triste, simple', 'Le seul endroit calme,', "c'est l'escalier.", **m(DOUL, amb='couloir')),
  dit('marc-parle', 'marc', 'surpris, cordial', 'Ah, tu étais là ?', 'On te cherchait.', **BUR),
  dit('lea-parle', 'lea', 'claire et calme', 'Marc, certains jours,', "j'ai besoin d'un endroit calme.", **m(APAISE, tag=None)),
  dit('marc-doux', 'marc', 'simple, arrangeant', 'La petite salle est souvent libre.', 'Prends-la.', **CHAUD),
  pense('lea-petite-salle', 'soulagée, simple', "Rien d'extraordinaire.", 'Juste une porte qui ferme.', **CHAUD),
  pense('lea-apaisee', 'sincère', "Je n'ai plus besoin", 'de me cacher.', **CHAUD), CTA]),

 'on-ne-me-croit-pas': dict(titre='Quand on ne vous croit pas', accroche='3e médecin.|On va me croire ?', accent=[222, 206, 192], pull=[112, 84, 70], plans=[
  pense('lea-attente', 'anxieuse, directe', 'Troisième médecin.', "Est-ce qu'on va me croire, cette fois ?", **m(MAISON, tag=None)),
  dit('docteur-doute', 'docteur1', 'poli, un peu pressé', 'Vos examens sont normaux.', "C'est peut-être le stress.", **m(BUR, amb='calme')),
  pense('lea-pensive', 'd\'un ton neutre et calme, comme un simple constat dit à une amie', 'Tout est normal ?', 'Pourtant, chaque mois, je suis pliée en deux.', **DOUL),
  dit('karim-parle', 'karim', 'léger, sans méchanceté', 'En tout cas,', 'ça ne se voit pas !', **BUR),
  dit('lea-facade', 'lea', 'polie, elle encaisse', 'Oui…', 'je le cache bien.', **BUR),
  pense('lea-attente', 'fragile, sincère', 'À force,', "j'ai fini par douter de moi.", cadre=VISAGE, **MAISON),
  pense('lea-ecrit', 'calme, décidée', 'Alors cette fois,', "j'ai tout noté.", **APAISE),
  pense('carnet', 'd\'un ton neutre et calme, comme un simple constat dit à une amie', "J'ai écrit les jours, les heures,", "et ce que je n'ai pas pu faire.", **APAISE),
  dit('lea-cabinet', 'lea', 'un peu intimidée, claire', 'Voilà.', 'Ça fait six mois.', **m(APAISE, tag=None)),
  dit('docteur-ecoute', 'docteur2', 'attentive, simple, sans se presser', 'Je vous crois.', 'On va regarder ça ensemble.', **CHAUD),
  pense('lea-apaisee', 'd\'un ton neutre et calme, comme un simple constat dit à une amie', '« Je vous crois. »', "Ça fait des années que j'attends ça.", **CHAUD),
  dit('lea-parle', 'lea', "simple et sincère, elle s'adresse à la personne qui regarde", 'Si on ne te croit pas : note tout,', 'et demande un autre avis.', **m(CHAUD, tag=None)), CTA]),
}

CAMS = {'etoile': [[1.0, 384, 688], [1.5, 400, 760]], 'trousse': [[1.35, 384, 560], [1.35, 384, 820]]}

def plan(q, i):
    q = dict(q); r = {'qui': q.pop('qui'), 'jeu': q.pop('jeu'), 'st': q.pop('st')}
    if q.pop('pensee', False): r['pensee'] = True
    img, cam, cadre = q.pop('img'), q.pop('cam', None), q.pop('cadre', LARGE)
    if img is None: return {'fin': True, 'musique': 'chaud', 'queue': 1.0, 'tempo': 1.12, 'repliques': r}
    v = V.get(img, {}); p = {'img': I + img, 'repliques': r}
    x, y = v.get('visage', [384, 560])
    z = v.get('zoom', 1.35)
    if cam: p['cam'] = CAMS[cam]
    elif cadre == VISAGE: p['cam'] = [[z*1.12, x, y], [z*1.32, x, y]]
    elif i % 2: p['cam'] = [[1.0, 384, 688], [z, x, y]]
    else: p['cam'] = [[z*.98, x, y], [1.04, 384, 688]] if r.get('pensee') else [[1.08, 384, 660], [z, x, y]]
    if i == 1: p['cam'] = [[1.0, 384, 688], [max(1.12, z*.95), x, y]]; p['lead'] = .1
    if not r.get('pensee') and v.get('bouche'): p['bouche'] = v['bouche']
    for c in ('yeux', 'sourcils'):
        if v.get(c): p[c] = v[c]
    for c in ('pull_marge', 'trait', 'clin'):
        if c in v: p[c] = v[c]
    e = []
    if q.pop('choc', False): p['choc'] = True
    if q.pop('goutte', False) and v.get('goutte'): e.append(['goutte'] + v['goutte'])
    if q.pop('dorure', False): e.append(['dorure'])
    b = q.pop('batterie', None)
    if b: e.append(['batterie', b])
    q.pop('onde', None)
    if q.pop('tictac', False): p['son'] = ['tictac']
    if img == 'lea-douleur' and v.get('eclairs'): e.append(['eclairs', v['eclairs']])
    if e: p['effets'] = e
    p['queue'] = q.pop('queue', .22 if r['qui'] != 'lea' or not r.get('pensee') else .3)
    p.update({k: w for k, w in q.items() if w is not None}); return p

if __name__ == '__main__':
    for nom, e in EPISODES.items():
        d = f'{VIDEOS}/{nom}'; os.makedirs(d, exist_ok=True)
        utiles = {q['qui'] for q in e['plans']}
        ep = {'titre': e['titre'], 'couleurs': {'fonce': [30, 40, 58], 'accent': e['accent'], 'clair': [246, 243, 238]}, 'images': '..', 'pull': e['pull'], 'trait': 2.5, 'accroche': e['accroche'], 'modele_voix': 'gemini-3.1-flash-tts-preview', 'tempo': 1.06, 'prises': 11, 'avis': 3, 'sobre': True,
              'personnages': {k: v for k, v in PERSOS.items() if k in utiles},
              'carte_fin': {'image': I + 'kit', 'lignes': ['Endométriose', 'Kit complet en bio'], 'sous': 'Pour mieux gérer au quotidien', 'bouton': 'Lien en bio'},
              'plans': [plan(q, i) for i, q in enumerate(e['plans'], 1)]}
        json.dump(ep, open(f'{d}/episode.json', 'w'), ensure_ascii=False, indent=1)
        print(nom, len(ep['plans']), 'plans')

"""Légendes de la série 2, une par réseau. Écrit legendes.md (lecture) et, avec un fichier d'identifiants, les fiches Content Factory.
Usage : python3 legendes.py [medias.json dossier_sortie]"""
import json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
INFO = "Informations générales : elles ne remplacent pas un avis médical."
BIO = "Le kit complet est en bio, pour mieux gérer l'endométriose au quotidien."
COM = "Le lien du kit complet est dans le premier commentaire."
LIEN = "Le kit complet, pour mieux gérer l'endométriose au quotidien : [LIEN DU KIT À METTRE]"
YT = "Le kit complet : lien sur la page de la chaîne."
V = {
'fatigue': dict(titre="Quand ce n'est plus juste de la fatigue", pilier='Ce que vivent ces femmes',
 ig="""Dix heures de sommeil. Et déjà épuisée en se levant.

Au bureau, on répond « mal dormi, c'est tout ». C'est plus simple que d'expliquer.

Ce que fait Léa : elle note les jours où ça arrive. Au bout de quelques semaines, elle voit que ça revient souvent aux mêmes dates. Et elle a quelque chose de concret à montrer à son médecin.

Ce n'est pas de la paresse. Ça ne l'a jamais été.

Et vous, qu'est-ce que vous répondez quand on vous dit « t'as l'air fatiguée » ?""",
 ig_tags='#endometriose #fatiguechronique #maladieinvisible #femmesautravail #endowarrior',
 ig_com="Enregistrez cette vidéo pour la montrer à la personne qui vous dit « repose-toi un peu ».",
 fb="""« T'as l'air fatiguée. Grosse soirée ? »

Non. Dix heures de sommeil, et l'impression de ne pas avoir dormi.

Avec l'endométriose, la fatigue ne se voit pas, alors on finit par inventer une réponse. Léa, elle, a commencé à noter les jours où ça arrive. Ça l'a aidée à en parler à son médecin avec autre chose que « je suis fatiguée ».

Vous connaissez quelqu'un à qui cette vidéo parlerait ? Partagez-la.""", fb_tags='#endometriose #maladieinvisible',
 li="""Elle relit trois fois la même phrase en réunion. Personne ne sait pourquoi.

Léa a dormi dix heures. Elle est épuisée quand même.

Elle vit avec l'endométriose. Au travail, elle dit « mal dormi, c'est tout », parce que c'est plus rapide que d'expliquer.

Vu de l'extérieur, on pense : pas motivée, pas concentrée.
Vu de l'intérieur : une journée entière à tenir debout.

Deux choses qui aident :
→ côté salariée, noter les jours difficiles pour en parler avec des faits à un professionnel de santé ;
→ côté équipe, remplacer « t'as l'air fatiguée » par « est-ce que je peux t'aider sur quelque chose ? ».

Quelle phrase auriez-vous aimé entendre un jour comme celui-là ?""", li_tags='#endometriose #santeautravail #qvct',
 tt="Dormir 10 h et être encore épuisée : quand on a de l'endométriose, ce n'est pas « juste de la fatigue ». Notez les jours où ça arrive, puis parlez-en à votre médecin.",
 tt_tags='#endometriose #fatigue #maladieinvisible #viedebureau #endo',
 yt_titre="10 h de sommeil et encore épuisée : endométriose et fatigue #shorts",
 yt="""Léa dort dix heures et se lève épuisée. Au bureau, elle dit qu'elle a mal dormi. Elle commence alors à noter les jours où ça arrive, pour en parler à son médecin."""),
'cycle-planning': dict(titre='Cycle et planning', pilier='Ce que vivent ces femmes',
 ig="""Jeudi, neuf heures, devant le client. Pile la mauvaise semaine.

Léa le sait : tous les mois, c'est pareil. Et pourtant elle répond « oui, oui, c'est noté ».

Maintenant, elle regarde son cycle avant de dire oui. Et elle propose une autre date :
« Le mardi d'après, ça te va ? »

Pas besoin d'expliquer pourquoi. Le même travail, juste la bonne semaine.

Quand c'est possible, vous le faites déjà ? Racontez-nous.""",
 ig_tags='#endometriose #cyclemenstruel #organisation #maladieinvisible #femmesautravail',
 ig_com="La phrase à garder : « Le mardi d'après, ça te va ? » Une date, pas une justification.",
 fb="""Elle tient sa phrase. Et elle tient la table.

Ce jeudi-là, Léa présente devant un client, la semaine où elle a le plus mal. Elle le savait depuis un mois, mais elle a dit oui.

Depuis, elle regarde son cycle avant d'accepter une date. Et souvent, la réponse est simplement : « Mardi ? Oui, ça marche aussi. »

Et vous, est-ce que vous osez proposer une autre date ?""", fb_tags='#endometriose #travail',
 li="""« Jeudi, 9 h, devant le client. C'est bon ? »

Léa dit oui. Elle sait pourtant que ce sera la pire semaine du mois.

Le jour J, elle fait sa présentation en se tenant à la table. Un collègue lui dit : « T'étais plus à l'aise, la dernière fois. » La dernière fois, c'était une autre semaine.

Ce qu'elle a changé : elle regarde son cycle avant d'accepter une date, et elle propose une alternative précise.
« Le mardi d'après, ça te va ? »

Pas de justification médicale, pas de travail en moins. Seulement une date qui bouge, quand elle peut bouger.

Dans votre équipe, déplacer une réunion de quelques jours, c'est simple ou c'est toute une histoire ?""", li_tags='#endometriose #organisationdutravail #qvct',
 tt="La présentation tombe pile la mauvaise semaine. Avec l'endométriose, regarder son cycle avant de dire oui peut tout changer. Une autre date, et pas besoin de se justifier.",
 tt_tags='#endometriose #cycle #viedebureau #maladieinvisible #endo',
 yt_titre="Présentation la pire semaine du mois : endométriose au travail #shorts",
 yt="""Léa accepte une présentation la semaine où elle a le plus mal. Depuis, elle regarde son cycle avant de dire oui, et elle propose une autre date."""),
'deplacement-pro': dict(titre='Déplacement pro et douleur', pilier='Ce que vivent ces femmes',
 ig="""Encore deux heures de train. Aucune position ne va.

« Tu relis le dossier avant d'arriver ? » Oui, bien sûr. Le dossier n'est même pas ouvert.

Ce que Léa prépare maintenant avant chaque déplacement :
• une bouillotte
• de l'eau
• de quoi grignoter
• et, quand c'est possible, un départ la veille

Le même trajet. Mais plus la même journée.

Qu'est-ce qu'il y a dans votre trousse à vous ?""",
 ig_tags='#endometriose #deplacementprofessionnel #douleurchronique #maladieinvisible #femmesautravail',
 ig_com="Trousse de déplacement : bouillotte, eau, de quoi grignoter. Qu'est-ce que vous ajoutez ?",
 fb="""Elle fait semblant de téléphoner dans le couloir du train. En fait, elle marche pour que ça passe.

Un déplacement professionnel avec l'endométriose, c'est une journée de travail avant la journée de travail.

Léa a trouvé deux choses qui l'aident : une trousse toujours prête (bouillotte, eau, de quoi grignoter) et partir la veille quand c'est possible.

Et vous, quelle est votre astuce en voyage ?""", fb_tags='#endometriose #douleur',
 li="""« Tu relis le dossier avant d'arriver ? »
« Oui, je suis dessus ! »

Le dossier n'est pas ouvert. Léa est pliée en deux dans son siège, et il reste deux heures de train.

Quand elle arrive, sa journée commence à peine.

Elle n'a pas demandé à ne plus voyager. Elle a demandé une chose : « La prochaine fois, je pars la veille. » Réponse : « D'accord, on réserve comme ça. »

Une nuit d'hôtel, parfois, c'est ce qui fait la différence entre subir une journée et la travailler.

Dans votre entreprise, partir la veille se demande facilement ?""", li_tags='#endometriose #deplacementprofessionnel #qvct',
 tt="2 h de train avec une crise de douleur, et une journée de travail qui n'a pas commencé. La trousse de Léa : bouillotte, eau, de quoi grignoter. Et partir la veille quand c'est possible.",
 tt_tags='#endometriose #train #douleur #maladieinvisible #endo',
 yt_titre="Encore 2 h de train et j'ai mal : l'endométriose en déplacement #shorts",
 yt="""Léa part en déplacement professionnel avec la douleur. Sa trousse : bouillotte, eau, de quoi grignoter. Et une demande simple : partir la veille."""),
'open-space': dict(titre='Open space : se préserver', pilier='Ce que vivent ces femmes',
 ig="""Avoir mal au milieu de vingt personnes. Et ne rien laisser paraître.

« Tu fais la tête ? » Non. Je suis concentrée. À tenir.

Le bruit, la lumière, les passages : certains jours, c'est trop. Alors Léa se cache dans l'escalier.

Jusqu'à cette phrase, dite simplement :
« Certains jours, j'ai besoin d'un endroit calme. »

Rien d'extraordinaire. Juste une porte qui ferme.

Et vous, c'est où, votre escalier ?""",
 ig_tags='#endometriose #openspace #maladieinvisible #douleurchronique #femmesautravail',
 ig_com="La phrase à garder : « Certains jours, j'ai besoin d'un endroit calme. » Vous n'avez pas à en dire plus.",
 fb="""Le seul endroit calme, c'est l'escalier.

En plein open space, Léa a mal et fixe son écran en attendant que ça passe. On lui demande si elle fait la tête.

Un jour, elle a juste dit : « Certains jours, j'ai besoin d'un endroit calme. » La petite salle était libre. Il suffisait de demander, mais oser demander, ce n'est pas rien.

Vous vous êtes déjà cachée au travail pour laisser passer une crise ?""", fb_tags='#endometriose #openspace',
 li="""« Ah, tu étais là ? On te cherchait. »

Léa était dans l'escalier. C'est le seul endroit calme de l'étage.

Elle a mal, au milieu de vingt personnes. Le bruit, la lumière, les passages : ce jour-là, c'est trop.

Puis elle dit une phrase, sans détail médical :
« Certains jours, j'ai besoin d'un endroit calme. »

Son responsable répond : « La petite salle est souvent libre. Prends-la. »

Coût de l'aménagement : zéro. Effet : elle n'a plus besoin de se cacher.

Y a-t-il une porte qui ferme, dans vos bureaux ?""", li_tags='#endometriose #openspace #qvct',
 tt="Mal au ventre en plein open space, et tout le monde croit que tu fais la tête. Une phrase simple à dire à son responsable : « Certains jours, j'ai besoin d'un endroit calme. »",
 tt_tags='#endometriose #openspace #viedebureau #maladieinvisible #endo',
 yt_titre="Mal au ventre en plein open space : endométriose au travail #shorts",
 yt="""Léa a mal au milieu de vingt personnes et se cache dans l'escalier. Jusqu'au jour où elle demande simplement un endroit calme."""),
'on-ne-me-croit-pas': dict(titre='Quand on ne vous croit pas', pilier='Comment être accompagnée',
 ig="""Troisième médecin. « Vos examens sont normaux. C'est peut-être le stress. »

À force, on finit par douter de soi.

Alors Léa a tout noté, pendant six mois :
• les jours
• les heures
• ce qu'elle n'a pas pu faire

Et cette fois, elle a entendu : « Je vous crois. »

Si on ne vous croit pas : notez tout, et demandez un autre avis.

Combien de temps avez-vous attendu cette phrase ?""",
 ig_tags='#endometriose #errancemedicale #diagnostic #maladieinvisible #santedesfemmes',
 ig_com="À noter avant un rendez-vous : le jour, l'heure, l'intensité, et ce que vous n'avez pas pu faire.",
 fb="""« Je vous crois. »

Trois mots que Léa attendait depuis des années.

Avant ça : des examens « normaux », « c'est peut-être le stress », « ça ne se voit pas ». Et le doute qui s'installe.

Ce qui l'a aidée : noter pendant six mois les jours, les heures, et ce qu'elle n'avait pas pu faire. Puis demander un autre avis.

Si vous avez vécu ça, vous pouvez le raconter ici. Et si vous connaissez quelqu'un qui le vit, envoyez-lui la vidéo.""", fb_tags='#endometriose #errancemedicale',
 li="""« Vos examens sont normaux. C'est peut-être le stress. »

C'est le troisième médecin de Léa. Et chaque mois, elle est pliée en deux.

Au travail, on lui dit que ça ne se voit pas. C'est vrai : elle le cache bien.

À force, elle a fini par douter d'elle-même.

Ce qui a changé les choses : six mois de notes. Les jours, les heures, et surtout ce qu'elle n'avait pas pu faire. Au rendez-vous suivant, elle a posé le carnet sur le bureau. « Je vous crois. On va regarder ça ensemble. »

Si on ne vous croit pas, notez tout et demandez un autre avis.

Et si une collègue vous en parle un jour, commencez par ces trois mots.""", li_tags='#endometriose #maladieinvisible #santedesfemmes',
 tt="3e médecin, examens « normaux », et la douleur revient chaque mois. Si on ne vous croit pas : notez les jours, les heures, ce que vous n'avez pas pu faire. Et demandez un autre avis.",
 tt_tags='#endometriose #errancemedicale #diagnostic #maladieinvisible #endo',
 yt_titre="« C'est peut-être le stress » : endométriose, quand on ne vous croit pas #shorts",
 yt="""Troisième médecin, examens normaux, et la douleur revient chaque mois. Léa note tout pendant six mois, puis demande un autre avis."""),
}
def fiches():
    for e, d in V.items():
        yield e, 'instagram', 'Instagram', f"{d['ig']}\n\n{BIO}\n\n{INFO}\n\n{d['ig_tags']}", d['ig_com'], ''
        yield e, 'facebook', 'Facebook', f"{d['fb']}\n\n{COM}\n\n{INFO}\n\n{d['fb_tags']}", LIEN, ''
        yield e, 'linkedin', 'LinkedIn', f"{d['li']}\n\n{COM}\n\n{INFO}\n\n{d['li_tags']}", LIEN, ''
        yield e, 'tiktok', 'TikTok', f"{d['tt']}\n\nKit complet en bio. {INFO}\n\n{d['tt_tags']}", '', ''
        yield e, 'youtube', 'YouTube', f"{d['yt']}\n\n{YT}\n\n{INFO}\n\n#endometriose #maladieinvisible #travail", '', d['yt_titre']
if __name__ == '__main__':
    F = list(fiches()); md = ['# Légendes de la série 2, par réseau', '', 'Source : `legendes.py`. Validation : Content Factory, page EndoReconversion.', '']
    limites = {'Instagram': 2200, 'Facebook': 2200, 'LinkedIn': 3000, 'TikTok': 2200, 'YouTube': 5000}
    for e, _, r, t, c, yt in F:
        assert len(t) <= limites[r] and len(yt) <= 100, (e, r, len(t), len(yt))
        if r == 'Instagram': md += [f"## {V[e]['titre']}", '']
        md += [f'### {r}', ''] + ([f'**Titre** : {yt}', ''] if yt else []) + [t, ''] + ([f'**Premier commentaire** : {c}', ''] if c else [])
    open(f'{ICI}/legendes.md', 'w').write('\n'.join(md))
    if len(sys.argv) == 3:
        M = json.load(open(sys.argv[1])); os.makedirs(sys.argv[2], exist_ok=True)
        for e, k, r, t, c, yt in F:
            json.dump({'brand': 'EndoReconversion', 'network': r, 'format': 'reel', 'title': V[e]['titre'], 'pillar': V[e]['pilier'], 'text': t,
                       'firstComment': c, 'docTitle': yt, 'media': [M[e][0]], 'poster': M[e][1], 'status': 'a_valider', 'comment': '', 'dueAt': '',
                       'source': f'https://github.com/harimalal/appmee./tree/ccr-994cb2a3-v460hw/studio-contenu/clients/coach-endo/videos/{e}'},
                      open(f'{sys.argv[2]}/endo-video-{e}-{k}.json', 'w'), ensure_ascii=False)
    print(len(F), 'fiches')

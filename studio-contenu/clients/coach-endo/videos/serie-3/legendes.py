"""Légendes de la série 3, une par réseau, sur le modèle de la série 2 (mêmes mentions, mêmes fiches Content Factory).
Usage : python3 legendes.py [medias.json dossier_sortie]
Ajouter un épisode dans s2.V ; medias.json donne [vidéo, couverture] par épisode."""
import importlib.util, json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('s2', f'{ICI}/../serie-2/legendes.py')
s2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s2)

s2.V = {
'refuser-afterwork': dict(titre="Refuser l'afterwork sans s'excuser", pilier='Ce que vivent ces femmes',
 ig="""« Quelle excuse je vais encore pouvoir trouver ? »

Afterwork à 19 h. Sofia a mal au ventre, et elle a déjà dit non deux fois.

Alors cette fois, pas d'excuse inventée. Une phrase :
« Pas ce soir, merci. Jeudi midi, je déjeune avec vous. »

Un non clair, et une autre occasion de se voir. Pas besoin de raconter son corps à toute l'équipe.

Et vous, c'est quoi votre excuse la plus utilisée ?""",
 ig_tags='#endometriose #maladieinvisible #viedebureau #afterwork #femmesautravail',
 ig_com="La phrase à garder : « Pas ce soir, merci. Jeudi midi, je déjeune avec vous. »",
 fb="""« T'es jamais dispo, en ce moment. »

Les collègues de Sofia croient qu'elle les évite. Elle a juste mal.

Ce soir-là, elle n'invente rien : « Pas ce soir, merci. Jeudi midi, je déjeune avec vous. » La réponse : « Jeudi midi, c'est noté. Je réserve pour quatre ! »

Vous avez déjà inventé une excuse pour ne pas dire que vous aviez mal ? Racontez-nous.""",
 fb_tags='#endometriose #maladieinvisible',
 li="""« Sofia ! Afterwork à 19 h. Tu viens, cette fois ? »

Elle a mal au ventre. Elle a déjà dit non deux fois. Elle répond : « Euh… je vais voir. »

Vu de l'extérieur : pas très partante pour l'équipe.
Vu de l'intérieur : la recherche d'une excuse de plus.

Ce qu'elle essaie ce soir-là :
→ un non court, sans excuse inventée ;
→ une autre occasion précise, à un moment plus facile : « Jeudi midi, je déjeune avec vous. »

Côté équipe, une réponse suffit : « D'accord. Rentre bien. » Sans demander pourquoi.

Dans votre équipe, peut-on dire « pas ce soir » sans se justifier ?""",
 li_tags='#endometriose #santeautravail #qvct',
 tt="Afterwork à 19 h et mal au ventre : pas besoin d'inventer une excuse. « Pas ce soir, merci. Jeudi midi, je déjeune avec vous. »",
 tt_tags='#endometriose #afterwork #viedebureau #maladieinvisible #endo',
 yt_titre="Refuser l'afterwork sans s'excuser : endométriose au travail #shorts",
 yt="""Sofia a mal au ventre et ses collègues l'invitent à 19 h. Au lieu d'une excuse inventée, elle refuse en une phrase et propose un déjeuner jeudi."""),
}

s2.V.update({
'juste-les-regles': dict(titre="« C'est juste les règles »", pilier='Ce que vivent ces femmes',
 ig="""« C'est juste les règles. Prends sur toi. »

Léa entend ça depuis toujours. Ce soir-là, elle quitte la table.

Puis sa mère retrouve un vieil agenda, plein de croix. Ses mauvais jours, à elle. On lui avait dit que c'était normal. Elle a répété.

Cette fois, elles prennent rendez-vous. Ensemble.

Et chez vous, qu'est-ce qu'on disait des règles ?""",
 ig_tags='#endometriose #regles #mereetfille #maladieinvisible #santedesfemmes',
 ig_com="Envoyez cette vidéo à la personne avec qui vous aimeriez en reparler.",
 fb="""« Tu ne manges rien ? C'est ton plat préféré. »
« J'ai trop mal au ventre, maman. »
« C'est juste les règles. »

Beaucoup de mères ont répété ce qu'on leur avait dit. Celle de Léa aussi, jusqu'au soir où elle ressort son vieil agenda.

À votre mère, à votre fille, vous diriez quoi aujourd'hui ?""",
 fb_tags='#endometriose #maladieinvisible',
 li="""« C'est juste les règles. »

Une phrase dite à table, sans méchanceté. Et une fille qui finit par ne plus rien dire.

Dans cette histoire, deux gestes changent la suite :
→ une amie : « Note les dates. Et montre-les à un médecin. » ;
→ une mère : « Cette fois, on prend rendez-vous. Ensemble. »

Des dates notées donnent quelque chose de concret à présenter en consultation.

Quelle phrase sur les règles avez-vous le plus entendue ?""",
 li_tags='#endometriose #santedesfemmes #sensibilisation',
 tt="« C'est juste les règles. » Jusqu'au soir où sa mère retrouve son vieil agenda, plein de croix.",
 tt_tags='#endometriose #regles #mereetfille #maladieinvisible #endo',
 yt_titre="« C'est juste les règles » : ce que sa mère n'avait jamais dit #shorts",
 yt="""Léa a mal, sa mère répond que ce sont juste les règles. Le soir même, un vieil agenda change la conversation."""),
'reprise-arret': dict(titre="Reprendre après un arrêt maladie", pilier='Ce que vivent ces femmes',
 ig="""« Sofia ! Alors, ça y est, tout va mieux ? »

Mieux, oui. Guérie, non.

Premier jour de reprise, cinq dossiers sur le bureau. Au lieu de dire oui à tout, Sofia propose : « J'en reprends deux. Pas cinq. Et vendredi, on fait le point ensemble ? »

Une reprise, ça peut se faire une marche à la fois.

Et vous, comment s'est passé votre premier jour de retour ?""",
 ig_tags='#endometriose #arretmaladie #reprisedutravail #maladieinvisible #femmesautravail',
 ig_com="La phrase à garder : « J'en reprends deux. Et vendredi, on fait le point ensemble ? »",
 fb="""Après un arrêt, tout le monde vous croit guérie.

Sofia répond « oui, oui, ça va ». Puis cinq dossiers reviennent d'un coup. Cette fois, elle dit ce qu'elle peut reprendre, et propose un point le vendredi. Un collègue en prend un.

On vous a déjà accueillie comme si tout était réglé ? Racontez-nous.""",
 fb_tags='#endometriose #maladieinvisible',
 li="""Jour de reprise. « Parfait. Je te rends tes cinq dossiers. »

Vu de l'extérieur : de retour, donc disponible.
Vu de l'intérieur : mieux, mais pas guérie.

Ce que Sofia propose :
→ un nombre précis : « cette semaine, j'en reprends deux » ;
→ un rendez-vous court : « vendredi, on fait le point ensemble ? »

La médecine du travail peut aussi aider à préparer une reprise, avec une visite demandée avant ou après le retour.

Dans votre équipe, comment prépare-t-on un retour ?""",
 li_tags='#endometriose #santeautravail #qvct',
 tt="« Alors, tout va mieux ? » Mieux, oui. Guérie, non. Au retour d'arrêt : « J'en reprends deux. Pas cinq. »",
 tt_tags='#endometriose #arretmaladie #viedebureau #maladieinvisible #endo',
 yt_titre="Retour d'arrêt maladie : « Mieux, oui. Guérie, non. » #shorts",
 yt="""Au premier jour de reprise, Sofia retrouve cinq dossiers. Elle propose d'en reprendre deux et de faire le point le vendredi."""),
'dire-ou-taire': dict(titre="Le dire ou non à son chef", pilier='Ce que vivent ces femmes',
 ig="""« Deux retards ce mois-ci. Il se passe quelque chose ? »

Premier réflexe de Léa : « C'est les transports. »

Ensuite, elle choisit de ne pas donner de nom, seulement son besoin : « J'ai un souci de santé qui revient chaque mois. Ces matins-là, je peux commencer de chez moi ? »

Dire ce qu'il faut. Pas plus.

Et vous, vous l'avez dit à votre responsable ?""",
 ig_tags='#endometriose #maladieinvisible #viedebureau #teletravail #femmesautravail',
 ig_com="La phrase à garder : « J'ai un souci de santé qui revient chaque mois. »",
 fb="""Deux retards dans le mois, et le chef qui demande ce qui se passe.

Se taire, tout raconter, ou autre chose ? Léa choisit de parler de son besoin sans donner le nom de sa maladie.

Vous auriez fait quoi à sa place ?""",
 fb_tags='#endometriose #maladieinvisible',
 li="""« Je lui dis, ou je me tais ? »

Dans cette histoire, la responsable ou le responsable n'a pas besoin du diagnostic pour agir :
→ Léa dit que le souci revient chaque mois ;
→ elle demande une chose précise : commencer de chez elle ces matins-là ;
→ en face : « On essaie deux mois », et la médecine du travail en appui.

Qu'est-ce qui vous aiderait à oser demander un aménagement ?""",
 li_tags='#endometriose #santeautravail #qvct #management',
 tt="Deux retards, et ton chef demande ce qui se passe. Léa ne donne pas de nom, juste son besoin.",
 tt_tags='#endometriose #viedebureau #teletravail #maladieinvisible #endo',
 yt_titre="Le dire ou non à son chef ? Endométriose au travail #shorts",
 yt="""Après deux retards, Marc demande à Léa ce qui se passe. Elle parle de son besoin sans nommer sa maladie et demande à commencer de chez elle."""),
})

s2.V.update({
'c-est-pour-quand': dict(titre="« C'est pour quand ? »", pilier='Ce que vivent ces femmes',
 ig="""« Sofia ! Oh, ce petit ventre… C'est pour quand ? »

Il n'y a pas de bébé. Son ventre gonfle certaines semaines.

En une minute, toute la famille s'emballe : le champagne, les chaussons, le groupe de discussion. Sofia finit par le dire : « Fausse alerte ! Ce n'est pas un bébé, c'est l'endométriose. »

Une question à ne plus poser. Et vous, on vous l'a déjà posée ?""",
 ig_tags='#endometriose #endobelly #maladieinvisible #famille #ventregonfle',
 ig_com="La phrase à garder : « Pas de bébé. Mon ventre gonfle certaines semaines. »",
 fb="""Anniversaire de Mamie au jardin. Un ventre gonflé, et toute la famille annonce une grossesse.

Sauf qu'il n'y a pas de bébé. Sofia a mal, et il faudrait sourire.

Vous avez déjà eu droit à « C'est pour quand ? » alors que vous n'attendiez rien ? Qu'avez-vous répondu ?""",
 fb_tags='#endometriose #maladieinvisible',
 li="""« C'est pour quand ? »

Une question posée avec le sourire, et qui peut faire très mal. Au travail comme en famille.

Dans cette histoire, le ventre de Sofia gonfle certaines semaines, à cause de son endométriose. Il n'y a pas de grossesse.

Ce qui aide ensuite, c'est simple :
→ « Pardon. Cette question, je ne la poserai plus. »
→ une attention utile, ici une housse tricotée pour sa bouillotte.

Et si on ne commentait plus le ventre de personne ?""",
 li_tags='#endometriose #santeautravail #inclusion',
 tt="« C'est pour quand ? » Il n'y a pas de bébé : le ventre de Sofia gonfle certaines semaines.",
 tt_tags='#endometriose #endobelly #famille #maladieinvisible #endo',
 yt_titre="« C'est pour quand ? » : ventre gonflé et endométriose #shorts",
 yt="""À l'anniversaire de Mamie, le ventre gonflé de Sofia est pris pour une grossesse. Elle explique que c'est son endométriose."""),
})

s2.V.update({
'promotion-manquee': dict(titre="La promotion, c'est pour Hugo", pilier='Ce que vivent ces femmes',
 ig="""Deux ans à attendre ce poste. Et le nouveau chef d'équipe, c'est Hugo.

Léa demande pourquoi. « Tu as souvent été absente. » Elle avait pourtant fini le dossier Durand depuis son canapé.

Ce jour-là, elle choisit de le dire : elle a une endométriose. Puis elle demande à être jugée sur son travail, avec des critères écrits et une date.

Et vous, on vous a déjà reproché vos absences ?""",
 ig_tags='#endometriose #endometrioseautravail #promotion #viedebureau #maladieinvisible',
 ig_com="La phrase à garder : « Jugez mon travail. Les critères par écrit, et une date ? »",
 fb="""Une promotion qui passe sous le nez, et une raison : « trop absente ».

Léa applaudit son collègue, puis pousse la porte du bureau. Elle repart avec des critères promis pour vendredi et un nouveau rendez-vous en mars.

Parler de sa maladie au travail reste un choix personnel. Vous l'auriez dit, à sa place ?""",
 fb_tags='#endometriose #travail',
 li="""« Tu as souvent été absente. »

Une promotion refusée sur une impression de présence, pendant que le travail, lui, était rendu.

Dans cette histoire, Léa choisit de parler de son endométriose. Rien ne l'y oblige. Ce qu'elle demande ensuite peut servir à tout le monde :
→ « Jugez mon travail. »
→ « Les critères par écrit. »
→ « Et une date pour en reparler. »

Managers : vos critères de promotion sont-ils écrits quelque part ?""",
 li_tags='#endometriose #santeautravail #management',
 tt="Deux ans à attendre ce poste. Résultat : « trop absente ». Voilà ce que Léa demande.",
 tt_tags='#endometriose #travail #promotion #maladieinvisible #endo',
 yt_titre="Promotion refusée : « trop absente » #shorts",
 yt="""Le poste va à Hugo et Léa est jugée trop absente. Elle parle de son endométriose et demande des critères écrits et une date."""),
})

if __name__ == '__main__':
    F = list(s2.fiches()); md = ['# Légendes de la série 3, par réseau', '', 'Source : `legendes.py`. Validation : Content Factory, page EndoReconversion.', '']
    limites = {'Instagram': 2200, 'Facebook': 2200, 'LinkedIn': 3000, 'TikTok': 2200, 'YouTube': 5000}
    for e, _, r, t, c, yt in F:
        assert len(t) <= limites[r] and len(yt) <= 100, (e, r, len(t), len(yt))
        if r == 'Instagram': md += [f"## {s2.V[e]['titre']}", '']
        md += [f'### {r}', ''] + ([f'**Titre** : {yt}', ''] if yt else []) + [t, ''] + ([f'**Premier commentaire** : {c}', ''] if c else [])
    open(f'{ICI}/legendes.md', 'w').write('\n'.join(md))
    if len(sys.argv) == 3:
        M = json.load(open(sys.argv[1])); os.makedirs(sys.argv[2], exist_ok=True)
        for e, k, r, t, c, yt in F:
            json.dump({'brand': 'EndoReconversion', 'network': r, 'format': 'reel', 'title': s2.V[e]['titre'], 'pillar': s2.V[e]['pilier'], 'text': t,
                       'firstComment': c, 'docTitle': yt, 'media': [M[e][0]], 'poster': M[e][1], 'status': 'a_valider', 'comment': '', 'dueAt': '',
                       'source': f'https://github.com/harimalal/appmee./tree/ccr-994cb2a3-v460hw/studio-contenu/clients/coach-endo/videos/{e}'},
                      open(f'{sys.argv[2]}/endo-video-{e}-{k}.json', 'w'), ensure_ascii=False)
    print(len(F), 'fiches')

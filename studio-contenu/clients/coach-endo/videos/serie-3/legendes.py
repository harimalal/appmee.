"""Légendes de la série 3, une par réseau, sur le modèle de la série 2 (mêmes mentions, mêmes fiches Content Factory).
Usage : python3 legendes.py [medias.json dossier_sortie]"""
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

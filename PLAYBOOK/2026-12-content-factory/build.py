"""Une seule source pour PLAYBOOK.md et index.html : python3 build.py"""
import html, re, pathlib
D = pathlib.Path(__file__).parent
TITLE = "Content Factory : de la liste des réseaux à un atelier noté 9 sur 10"
INTRO = ("Une journée de consignes dictées, quatre versions de l'interface et deux notes : **7 sur 10**, puis **9 sur 10**. "
         "Les citations sont des extraits des messages de Hari, dictée corrigée. Les mots surlignés sont ceux qui ont changé le résultat.")
# (titre, consigne, résultat, ce que les mots ont déclenché, image, légende)
STEPS = [
 ("Point de départ : faire l'état des lieux",
  "Liste-moi les contenus, les sites et les réseaux sociaux dont **tu as accès**. […] Publier sur **4 ou 5 comptes**, sans trop de configuration et **à moindre prix**.",
  "Inventaire des sites et des comptes. Presque rien n'était connecté. Comparatif des outils : Buffer retenu en premier choix, pas encore branché.",
  "« Dont tu as accès » a forcé un inventaire vérifié et non une liste théorique.", None, None),
 ("Le vrai problème : revoir sans chercher",
  "**Pas dans Claude Code**, ce n'est pas gérable. Je veux voir si c'est **la bonne qualité**, les revoir **en une fois** par journée, et que la version finale soit **prête à publier**. […] Les contenus ne sont **pas visibles en aperçu** dans Notion. Je veux une **galerie**, et **swiper à gauche et à droite**.",
  "Les fichiers ont été localisés dans les dépôts, Notion et Picsart. La réponse n'était plus un outil de plus mais une page à nous : une galerie avec aperçus.",
  "Le besoin est passé de « stocker » à « **décider vite en regardant** ».", None, None),
 ("Version 1 : la maquette",
  "Crée la maquette avec **5 contenus**, différents formats et **différents comptes**. Une **vue d'ensemble** à faire défiler. Savoir **ce qui est validé**, un encart **commentaire** pour les changements. **Pas d'anciennes versions**. On **maintient Notion**. Des textes **prêts à copier** pour Buffer. Une interface **vendable**.",
  "Page privée avec base de données : reel, carrousel, PDF, image et texte. Statuts À valider, Modifs demandées, Validé. Plein écran, balayage, texte à copier. Structure des fiches calquée sur les champs de Buffer. Style bleu atelier.",
  "Cinq exigences concrètes et vérifiables ont donné une première version utilisable, pas une image.", "img/v1.png", "Version 1 : la galerie et la vue plein écran."),
 ("Version 2 : une page par compte, les piliers et les sujets",
  "**Séparer les comptes**, une **page précise** par compte, comme pour des clients. **Pas de listes déroulantes**, rien de caché, tout **cliquable en un clic**. La semaine, les **piliers de contenu** et les **sujets**, alimentés par Claude ou **à la main**. […] Propose des **variantes graphiques**, dont une dans l'esprit Reflex IA.",
  "Navigation par compte, onglets Contenus, Semaine et Sujets, ajout de sujet et demande de recherche. Quatre styles à comparer sur la vraie page.",
  "Demander des variantes **dans le produit** a permis de choisir en regardant, pas en lisant une description.", "img/styles.png", "Quatre styles testés sur la même page."),
 ("Choisir, puis vérifier le fond avant la forme",
  "Garde le style **Reflex IA** avec **les contours** du style orange, **pas ses couleurs**. […] Revois dans **mes dépôts ou le cockpit** les piliers. **Donne-les-moi ici avant** de les mettre à jour, avec la **mission de chaque compte**.",
  "Un seul style. Les vrais piliers ont été retrouvés dans les dépôts : ceux affichés jusque-là pour Reflex IA étaient des principes de voix, et ceux d'ArtEasy sur LinkedIn une proposition inexacte. Missions et piliers validés avant écriture.",
  "« **Donne-les-moi ici avant** » a évité d'installer de fausses informations dans l'outil. C'est la consigne la plus rentable de la journée.", None, None),
 ("Passer à sept marques sans doublons",
  "Toujours avec le principe **pas de doublon**. Content Factory est là pour **garder la trace de tous les sujets**. Les **visuels** y sont ; Notion garde les **fiches texte** avec captions et tags. […] EndoReconversion sur Instagram, LinkedIn et Facebook.",
  "Sept marques avec mission, piliers, réseaux et formats. Sujet en double refusé. Une liste de sujets commune aux trois réseaux d'EndoReconversion.",
  "La répartition des rôles entre Content Factory et Notion a été fixée avant de les relier.", None, None),
 ("Note 7 sur 10 : la finition",
  "Les noms des réseaux sont inutiles, **le logo suffit**. Voir les **pages des carrousels, 1, 2, 3, 4**, et les numéros **dans les titres**. Corriger toutes les **petites fautes de goût** : « à valider » **sur une seule ligne**. Encore **plus premium**. Là, tu es à **7 sur 10**.",
  "Mise en forme refaite : logos des réseaux, aperçus de carrousel à balayer avec compteur 1/8, boutons 1 à 8 en grand, icônes dessinées, libellés sur une ligne, contrôle automatique sur trois largeurs d'écran. Note suivante : **9 sur 10**.",
  "Une **note sur 10** et un **exemple précis** de défaut : la barre est devenue mesurable.", "img/v4-ecrans.png", "Version notée 9 sur 10 : accueil, carrousel en grand, semaine et sujets."),
]
METHOD = [
 ("Construire dans le produit", "Chaque retour a modifié la vraie page, avec de vrais contenus et la même adresse."),
 ("Tester avant de montrer", "Captures sur écran de téléphone et d'ordinateur avec une base simulée. Elles ont fait voir des libellés coupés et un titre rogné avant Hari."),
 ("Chercher avant de proposer", "Piliers, missions et légendes pris dans les dépôts, le cockpit et Notion. Ce qui était inventé a été signalé comme proposition."),
 ("Demander avant ce qui engage", "Rien n'a été publié, envoyé ni modifié dans Notion."),
]
ERRORS = [
 "Les premiers piliers affichés n'étaient pas les bons. Cause : proposer avant d'avoir lu les dépôts.",
 "Deux légendes et les dates de la maquette sont des textes et des dates d'essai.",
 "« CosmeticMania » n'existait nulle part : ses piliers sont une proposition acceptée.",
 "Les essais ont été faits avec une base simulée. La vérification sur le vrai téléphone revient à Hari.",
]
REUSE = [
 "Dire ce qui fait perdre du temps aujourd'hui, pas l'outil voulu.",
 "Donner des critères vérifiables : « voir », « valider », « en un clic », « sur une ligne ».",
 "Faire une maquette avec 5 cas réels et variés avant de généraliser.",
 "Comparer des variantes dans la page elle-même.",
 "Faire valider le fond (missions, piliers, textes) avant de l'écrire dans l'outil.",
 "Noter sur 10 et citer un défaut précis à chaque tour.",
]
PROMPT = ("Construis une page où je valide mes contenus. Un espace par compte, sans liste déroulante. 5 contenus réels de formats différents. "
          "Statut et commentaire sur chacun, sans anciennes versions. Textes prêts à publier. Donne-moi les missions et les piliers ici avant de les enregistrer. "
          "Teste sur téléphone avant de me montrer. Je noterai sur 10.")
NEXT = [
 "Relier Notion, avec l'identifiant de la page Notion dans chaque fiche pour éviter les doublons.",
 "Brancher Buffer, puis programmer les contenus validés.",
 "Importer les contenus existants et traiter les recherches de sujets demandées.",
 "Vérifier le lien reflex-ia.com avant de programmer « Pubs IA ».",
 "Créer un espace séparé avant de donner accès à un client.",
]
LINKS = [("Content Factory", "https://claude.ai/artifact/XvUho84XNLTB964Ek15897")]
RESUME = "Code et fiche dans le dépôt appmee, branche claude/awesome-heisenberg-41wyb6 : reprise/content-factory.md. Données dans la base de la page."

md = [f"# {TITLE}", "", INTRO, ""]
for k, (t, q, r, w, img, cap) in enumerate(STEPS, 1):
    md += [f"## {k}. {t}", "", f"**Consigne**", "", f"> {q}", "", f"**Résultat** : {r}", "", f"**Ce qui a compté** : {w}", ""]
    if img: md += [f"![{cap}]({img})", ""]
md += ["## La méthode", ""] + [f"- **{a}.** {b}" for a, b in METHOD]
md += ["", "## Les ratés", ""] + [f"- {x}" for x in ERRORS]
md += ["", "## À refaire sur un autre projet", ""] + [f"{i}. {x}" for i, x in enumerate(REUSE, 1)]
md += ["", "### Consigne de départ à réutiliser", "", f"> {PROMPT}", "", "## Reprendre ici", "", RESUME, ""] + [f"- {x}" for x in NEXT] + [""] + [f"- [{a}]({b})" for a, b in LINKS]
(D / "PLAYBOOK.md").write_text("\n".join(md) + "\n")

m = lambda s: re.sub(r"\*\*(.+?)\*\*", r"<mark>\1</mark>", html.escape(s, quote=False))
li = lambda xs, tag="ul": f"<{tag}>" + "".join(f"<li>{x}</li>" for x in xs) + f"</{tag}>"
steps = "".join(
    f'<section id="e{k}"><div class="num">{k}</div><h2>{m(t)}</h2><div class="lab">La consigne</div><blockquote>{m(q)}</blockquote>'
    f'<div class="lab">Le résultat</div><p>{m(r)}</p><p class="why">{m(w)}</p>'
    + (f'<figure><a href="{img}" target="_blank"><img src="{img}" alt="{html.escape(cap)}" loading="lazy"></a><figcaption>{html.escape(cap)}</figcaption></figure>' if img else "")
    + "</section>" for k, (t, q, r, w, img, cap) in enumerate(STEPS, 1))
page = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Playbook Content Factory</title>
<style>
:root{{--bg:#F5F7FA;--card:#fff;--ink:#14202B;--soft:#56687A;--blue:#2F5D8A;--deep:#12273B;--line:#D9E2EC;--mark:#CFE3F7}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,sans-serif;overflow-wrap:anywhere}}
header{{background:var(--deep);color:#fff;padding:40px 20px}}.w{{max-width:780px;margin:0 auto}}
h1{{font:700 2rem/1.15 Georgia,serif;margin:0 0 14px}}header p{{color:#C3D6E8;margin:0}}header mark{{background:#2F5D8A;color:#fff}}
.score{{display:flex;gap:8px;margin-top:20px;flex-wrap:wrap}}.score b{{border:1px solid #4A6A8A;border-radius:99px;padding:5px 14px;font-size:13px}}
main{{padding:24px 16px 60px}}section{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px;margin-bottom:18px}}
.num{{width:34px;height:34px;border-radius:10px;background:var(--blue);color:#fff;display:grid;place-items:center;font-weight:700}}
h2{{font:700 1.35rem/1.25 Georgia,serif;margin:12px 0}}.lab{{font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--blue);margin-top:14px}}
blockquote{{margin:8px 0;padding:14px 16px;border-left:4px solid var(--blue);background:var(--bg);border-radius:0 12px 12px 0}}
mark{{background:var(--mark);color:inherit;font-weight:700;padding:0 3px;border-radius:4px}}p{{margin:8px 0}}
.why{{border:1px dashed var(--blue);border-radius:12px;padding:12px 14px}}
figure{{margin:16px 0 0}}img{{max-width:100%;border:1px solid var(--line);border-radius:12px;display:block}}figcaption{{font-size:13px;color:var(--soft);margin-top:6px}}
li{{margin-bottom:8px}}a{{color:var(--blue);font-weight:700}}
</style></head><body>
<header><div class="w"><h1>{html.escape(TITLE)}</h1><p>{m(INTRO)}</p><div class="score"><b>Version 1 : la maquette</b><b>7 sur 10</b><b>9 sur 10</b></div></div></header>
<main class="w">{steps}
<section><h2>La méthode</h2>{li([f"<b>{html.escape(a)}.</b> {m(b)}" for a,b in METHOD])}</section>
<section><h2>Les ratés</h2>{li([m(x) for x in ERRORS])}</section>
<section><h2>À refaire sur un autre projet</h2>{li([m(x) for x in REUSE],"ol")}<div class="lab">Consigne de départ à réutiliser</div><blockquote>{m(PROMPT)}</blockquote></section>
<section><h2>Reprendre ici</h2><p>{m(RESUME)}</p>{li([m(x) for x in NEXT])}<p>{" ".join(f'<a href="{b}" target="_blank" rel="noopener">Ouvrir {a}</a>' for a,b in LINKS)}</p></section>
</main></body></html>"""
(D / "index.html").write_text(page)

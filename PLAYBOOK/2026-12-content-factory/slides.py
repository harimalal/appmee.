"""SLIDES.html + SCRIPT_VIDEO.md : python3 slides.py"""
import html, re, pathlib
D = pathlib.Path(__file__).parent
URL = "https://claude.ai/artifact/XvUho84XNLTB964Ek15897"
def m(s): return re.sub(r"\*\*(.+?)\*\*", r"<mark>\1</mark>", html.escape(s, quote=False))
def phone(n, tag, small=False): return f'<figure class="ph{" sm" if small else ""}"><div><img src="img/ver{n}.png" alt="Version {n} de la page"></div><figcaption>{tag}</figcaption></figure>'
def quote(q): return f'<blockquote>{m(q)}</blockquote>'
def chips(ws): return '<ul class="chips">' + "".join(f"<li>{html.escape(w)}</li>" for w in ws) + "</ul>"
def cards(xs, cols=2): return f'<div class="grid c{cols}">' + "".join(f"<div class='box'><b>{html.escape(a)}</b><span>{m(b)}</span></div>" for a, b in xs) + "</div>"
def version(n, q, changes, before, after):
    pics = phone(n-1, before, True) + '<i class="arrow">→</i>' + phone(n, after) if n > 1 else phone(1, after)
    return f'<div class="split"><div>{quote(q)}<div class="lab">Ce qui change à l\'écran</div><ul class="list">' + "".join(f"<li>{m(c)}</li>" for c in changes) + f'</ul></div><div class="shots">{pics}</div></div>'

GENERIC = """Je veux [LE RÉSULTAT] pour [QUI], parce qu'aujourd'hui [CE QUI ME FAIT PERDRE DU TEMPS].
Avant de construire : montre-moi ce que tu trouves dans mes fichiers, et donne-moi ici [LE FOND : textes, catégories, règles] pour validation.
Fais ensuite une maquette avec 5 exemples réels et différents.
Je dois pouvoir [VOIR], [DÉCIDER] et [CORRIGER] en un clic, sur téléphone.
Pas de doublons, pas d'anciennes versions.
Propose 3 ou 4 styles dans la page elle-même.
Teste l'affichage avant de me montrer. Je noterai sur 10 et je citerai les défauts."""

# (thème, sur-titre, titre, corps, voix off, question suivante)
S = [
 ("dark","Playbook · Content Factory","De « liste-moi mes réseaux » à 9 sur 10",
  '<div class="five">' + "".join(phone(n, f"V{n}", True) for n in range(1,6)) + "</div>",
  "Cinq versions d'une même page, en une journée. La dernière a eu 9 sur 10. Voici les phrases qui ont fait la différence.",
  "Tout est parti de quoi ?"),
 ("light","Le départ","Des contenus partout, aucun endroit pour les voir",
  quote("Liste-moi les contenus, les sites et les réseaux dont **tu as accès**. […] Publier sur **4 ou 5 comptes**, sans trop de configuration, **à moindre prix**."),
  "Au départ, la question portait sur un outil de publication. Des contenus dormaient dans des dépôts, dans Notion et chez des prestataires.",
  "Et le vrai problème ?"),
 ("dark","Le déclic","Le problème n'était pas de publier. C'était de revoir.",
  quote("**Pas dans Claude Code**, ce n'est pas gérable. Je veux les revoir **en une fois**. Je dois cliquer sur un lien, **ça télécharge**. Je veux une **galerie** et **swiper à gauche et à droite**."),
  "Une phrase a changé la mission : il fallait une galerie pour décider en regardant, pas un outil de plus.",
  "Première version ?"),
 ("light","Version 1 · la maquette","Cinq vrais contenus, un statut sur chacun",
  version(1,"**5 contenus**, différents formats et comptes. Savoir **ce qui est validé**, un **commentaire** pour les changements, **pas d'anciennes versions**.",
   ["Reel, carrousel, PDF, image, texte","Valider ou demander une modification","Plein écran et texte prêt à copier"],"","V1"),
  "La première version tient en une page : cinq contenus réels, un bouton Valider, un commentaire.",
  "Qu'est-ce qui manquait ?"),
 ("light","Version 2 · les comptes","Une page précise par compte",
  version(2,"**Séparer les comptes**. **Pas de listes déroulantes**, rien à cacher, tout **en un clic**. Les **piliers** et les **sujets**.",
   ["Chaque compte a sa page","Trois vues : Contenus, Semaine, Sujets","On ajoute un sujet à la main"],"V1","V2"),
  "La galerie devient un atelier : un espace par compte, une vue de la semaine et la liste des sujets.",
  "Et le style ?"),
 ("light","Version 3 · le style","On choisit en regardant, pas en décrivant",
  version(3,"Garde le style **Reflex IA** avec **les contours** du style orange, **pas ses couleurs**.",
   ["Quatre styles essayés sur la vraie page","Couleurs vives et contours noirs","Un seul style conservé"],"V2","V3"),
  "Quatre habillages ont été proposés dans la page. La réponse a pris une phrase : ceci, avec les contours de cela.",
  "La forme est là. Et le fond ?"),
 ("dark","Le grain de sable","Les piliers affichés étaient faux",
  quote("Revois dans **mes dépôts ou le cockpit**. **Donne-les-moi ici avant** de les mettre à jour.") +
  cards([("Affiché","Des principes de voix pris pour des piliers, et une proposition inexacte pour LinkedIn."),("Retrouvé","Les piliers validés dans les dépôts, avec la mission de chaque compte.")]),
  "C'est la consigne la plus rentable de la journée. Sans elle, l'outil se remplissait de fausses informations.",
  "Ensuite, on passe à l'échelle ?"),
 ("light","Version 4 · l'échelle","Sept marques, zéro doublon",
  version(4,"Toujours le principe **pas de doublon**. Garder la **trace de tous les sujets**. Les **visuels** ici, les **fiches texte** dans Notion.",
   ["Sept marques, neuf pages","Mission et piliers sur chaque compte","Un sujet déjà présent est refusé"],"V3","V4"),
  "Tout est là. Mais les noms des réseaux se répètent et des libellés passent sur deux lignes.",
  "Quelle note ?"),
 ("dark","La note","7 sur 10",
  quote("**Le logo suffit**. Voir les pages des carrousels, **1, 2, 3, 4**. Corriger les **petites fautes de goût** : « à valider » **sur une seule ligne**. Encore **plus premium**."),
  "Une note et des défauts précis. À partir de là, chaque amélioration se vérifie.",
  "Qu'est-ce qui change ?"),
 ("light","Version 5 · la finition","9 sur 10",
  version(5,"Imaginons que l'idéal soit **10 sur 10**. Là, tu es à **7**.",
   ["Les logos remplacent les noms","Libellés sur une ligne, sur trois largeurs d'écran","Pages de carrousel numérotées"],"V4 · 7/10","V5 · 9/10"),
  "Même contenu, autre tenue : moins de texte, des logos, des titres qui respirent.",
  "Et en grand ?"),
 ("light","La preuve","Regarder, balayer, décider",
  '<figure class="wide"><img src="img/v4-ecrans.png" alt="Accueil, carrousel en grand, semaine et sujets"><figcaption>Accueil · carrousel en grand · semaine · sujets</figcaption></figure>',
  "Le carrousel s'ouvre en grand avec ses pages de 1 à 8, à côté du texte publié et du bouton Valider.",
  "Les cinq d'un coup d'œil ?"),
 ("light","L'évolution","Cinq versions côte à côte",
  '<div class="five big">' + phone(1,"V1 · maquette",True)+phone(2,"V2 · comptes",True)+phone(3,"V3 · style",True)+phone(4,"V4 · 7/10",True)+phone(5,"V5 · 9/10",True) + "</div>",
  "De gauche à droite : la maquette, les comptes, le style, l'échelle, la finition.",
  "Quels mots ont compté ?"),
 ("dark","Les mots qui ont compté","Court, concret, vérifiable",
  chips(["pas dans Claude Code","en une fois","galerie","swiper","ce qui est validé","pas d'anciennes versions","une page précise","en un clic","donne-les-moi ici avant","pas de doublon","le logo suffit","une seule ligne","7 sur 10"]),
  "Aucun de ces mots n'est technique. Ils disent ce qu'on doit voir ou ne jamais voir.",
  "Et la méthode ?"),
 ("light","La méthode","Quatre réflexes",
  cards([("Construire dans le produit","Même adresse, vrais contenus, à chaque retour."),("Tester avant de montrer","Captures sur téléphone et ordinateur."),("Chercher avant de proposer","Dépôts, cockpit, Notion. Le reste est signalé comme proposition."),("Demander avant ce qui engage","Rien publié, rien modifié dans Notion.")]),
  "La méthode tient en quatre réflexes, valables pour n'importe quel outil.",
  "Comment le refaire ailleurs ?"),
 ("dark","À copier","La consigne pour refaire ça avec n'importe quoi",
  f'<pre id="p">{html.escape(GENERIC)}</pre><button id="copy">Copier la consigne</button>',
  "Remplacez les crochets par votre sujet. L'ordre compte : le problème, le fond, la maquette, puis la note.",
  "Et maintenant ?"),
 ("dark","Clôture","Parti de « liste-moi », arrivé à 9 sur 10",
  cards([("La seule action","Ouvrir la page et valider les cinq premiers contenus."),("Ensuite","Relier Notion, puis brancher Buffer.")]) + f'<p class="go"><a href="{URL}" target="_blank" rel="noopener">Ouvrir Content Factory</a></p>',
  "Il manque un point pour 10 sur 10. Il se jouera à l'usage, contenu après contenu.",
  "Prochain épisode : la publication."),
]


def esc(x): return html.escape(x)
pg=(D/"gabarit-page.html").read_text(); dk=(D/"gabarit-slides.html").read_text()
head=pg[:pg.index('<div class="wrap">')].replace("La Reel Factory","Playbook Content Factory")
head=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Playbook Content Factory : page de validation des contenus, cinq versions comparées, consignes mot pour mot, consigne réutilisable.">',head)
tail=pg[pg.index('<dialog id="vue">'):]
def thumb(src,cap): return f'<li><button class="thumb" type="button" data-src="img/{src}" data-cap="{esc(cap)}"><img src="img/{src}" alt="{esc(cap)}" loading="lazy"></button><span>{esc(cap)}</span></li>'
def car(n,when,title,q,chips_,pics,note):
    return (f'<article class="car"><header><div class="car-head"><p class="when">{esc(when)}</p><h3>{esc(title)}</h3><p class="src">« {m(q)} »</p></div><ul class="chips">'
      + "".join(f"<li>{esc(c)}</li>" for c in chips_) + '</ul></header><p class="bt-t">À l\'écran</p><ul class="strip">' + "".join(thumb(*p) for p in pics) + f'</ul><p class="regle"><b>Règle</b>{esc(note)}</p></article>')
VERS=[
 ("Version 1 · la maquette","Cinq vrais contenus, un statut sur chacun","**5 contenus**, différents formats et comptes. Savoir **ce qui est validé**, un **commentaire** pour les changements, **pas d'anciennes versions**.",["Reel, carrousel, PDF, image, texte","Valider ou modifier","Plein écran"],[("ver1.png","V1 · une liste, un filtre par compte")],"Demander une maquette avec cinq cas réels et différents."),
 ("Version 2 · les comptes","Une page précise par compte","**Séparer les comptes**. **Pas de listes déroulantes**, rien à cacher, tout **en un clic**. Les **piliers** et les **sujets**.",["Une page par compte","Contenus, Semaine, Sujets","Sujet ajouté à la main"],[("ver1.png","Avant · V1"),("ver2.png","Après · V2")],"Dire ce qu'on ne veut jamais voir : listes déroulantes, éléments cachés."),
 ("Version 3 · le style","On choisit en regardant","Garde le style **Reflex IA** avec **les contours** du style orange, **pas ses couleurs**.",["4 styles dans la page","1 seul gardé"],[("ver2.png","Avant · V2"),("ver3.png","Après · V3")],"Comparer des variantes dans la vraie page, pas en les décrivant."),
 ("Version 4 · l'échelle","Sept marques, zéro doublon","Toujours le principe **pas de doublon**. Garder la **trace de tous les sujets**. Les **visuels** ici, les **fiches texte** dans Notion.",["7 marques, 9 pages","Mission et piliers","Doublon refusé","Note : 7 sur 10"],[("ver3.png","Avant · V3"),("ver4.png","Après · V4")],"Valider le fond (missions, piliers) avant de le faire écrire."),
 ("Version 5 · la finition","De 7 à 9 sur 10","**Le logo suffit**. Voir les pages des carrousels, **1, 2, 3, 4**. « À valider » **sur une seule ligne**. Encore **plus premium**.",["Logos à la place des noms","Une seule ligne","Pages numérotées","Note : 9 sur 10"],[("ver4.png","Avant · 7 sur 10"),("ver5.png","Après · 9 sur 10"),("v4-ecrans.png","Accueil, carrousel, semaine, sujets")],"Noter sur 10 et citer des défauts précis."),
]
page=head+'<div class="wrap"><p class="eyebrow">Reflex IA · Playbook</p><h1>De «&nbsp;liste-moi mes réseaux&nbsp;» à une page notée <mark>9 sur 10</mark>.</h1><p class="lead">Comment Content Factory a été construite, le 29 décembre 2026 : les consignes mot pour mot, ce que chacune a changé à l\'écran, et comment refaire la même chose.</p>'
page+='<nav aria-label="Sections"><a href="#chaine">La chaîne</a><a href="#versions">Les cinq versions</a><a href="#cote">Côte à côte</a><a href="#faits">Le raté</a><a href="#mots">Les mots</a><a href="#copier">À copier</a><a class="sl" href="slides.html" target="_blank" rel="noopener">Voir les slides</a></nav>'
page+='<ul class="totals"><li><b>5</b><span>versions de la page</span></li><li><b>9 sur 10</b><span>note finale (7 avant la finition)</span></li><li><b>7</b><span>marques dans l\'atelier</span></li><li><b>0</b><span>publication sans ton accord</span></li></ul>'
steps=[("1. État des lieux","dire où dorment les contenus."),("2. Le déclic","le besoin : revoir et valider, pas publier."),("3. Maquette","cinq contenus réels."),("4. Structure","une page par compte."),("5. Style","choisi sur pièces."),("6. Échelle","sept marques, sans doublons."),("7. Note","des défauts précis, puis la finition.")]
page+='<section id="chaine"><h2>La chaîne</h2><p class="sec-lead">Sept temps, dans cet ordre.</p><div class="two"><ol class="steps">'+"".join(f"<li><b>{esc(a_[3:])}</b><span>{esc(b_)}</span></li>" for a_,b_ in steps)+'</ol><div class="card"><h3>Les quatre réflexes</h3><ul class="checks"><li>Construire dans le produit, à la même adresse.</li><li>Tester sur téléphone et ordinateur avant de montrer.</li><li>Chercher dans les dépôts avant de proposer.</li><li>Demander avant ce qui engage.</li></ul></div></div></section>'
page+='<section id="versions"><h2>Les cinq versions</h2><p class="sec-lead">La consigne, ce qu\'elle a changé, l\'écran avant et après. Touche une image pour l\'agrandir.</p>'+"".join(car(k,*v) for k,v in enumerate(VERS,1))+'</section>'
page+='<section id="cote"><h2>Côte à côte</h2><p class="sec-lead">De la maquette à la note de 9 sur 10.</p><ul class="strip">'+"".join(thumb(f"ver{n}.png",f"V{n}") for n in range(1,6))+'</ul></section>'
page+='<section id="faits"><h2>Le raté : des piliers faux</h2><p class="sec-lead">« Revois dans mes dépôts ou le cockpit. Donne-les-moi ici avant. »</p><div class="tw"><table class="stack"><thead><tr><th>Ce qui était affiché</th><th>La correction</th></tr></thead><tbody><tr><th scope="row">Des principes de voix pris pour des piliers</th><td data-l="La correction">Piliers validés repris des dépôts.</td></tr><tr><th scope="row">Une proposition inexacte pour LinkedIn ArtEasy</th><td data-l="La correction">Retrouvés, affichés ici, validés, puis enregistrés.</td></tr></tbody></table></div></section>'
words=["pas dans Claude Code","en une fois","galerie","swiper","ce qui est validé","pas d'anciennes versions","une page précise","en un clic","donne-les-moi ici avant","pas de doublon","le logo suffit","une seule ligne","7 sur 10"]
page+='<section id="mots"><h2>Les mots qui ont compté</h2><p class="sec-lead">Aucun n\'est technique : ils disent ce qu\'on doit voir ou ne jamais voir.</p><ul class="chips">'+"".join(f"<li>{esc(w)}</li>" for w in words)+'</ul></section>'
page+=f'<section id="copier"><h2>À copier</h2><p class="sec-lead">Remplace les crochets par ton sujet.</p><div class="card"><h3>La consigne pour refaire ça avec n\'importe quoi</h3><pre>{esc(GENERIC)}</pre><button class="copy" type="button">Copier</button></div><p class="links"><a href="{URL}" target="_blank" rel="noopener">Ouvrir Content Factory</a></p></section>'
page+='<p class="foot">Sources : la conversation du 29 décembre 2026 et les captures de chaque version. Script vidéo dans <code>PLAYBOOK/2026-12-content-factory/SCRIPT_VIDEO.md</code>.</p></div>'+tail
(D/"index.html").write_text(page)

# slides : moteur classique, repris tel quel
top=dk[:dk.index('<div class="deck">')].replace("La Reel Factory","Content Factory")
top=top.replace("</style>",".shots2{display:flex;gap:16px;align-items:flex-end;margin:14px 0 4px;flex-wrap:wrap}.shots2 img{height:min(44vh,400px);max-width:100%;object-fit:contain;border-radius:14px;border:1px solid rgba(128,128,128,.35)}pre.c{white-space:pre-wrap;font:500 13px/1.6 'IBM Plex Mono',monospace;border:1px solid rgba(128,128,128,.35);border-radius:12px;padding:14px;max-width:90ch;margin:0 0 12px}@media(max-width:700px){.shots2 img{height:auto;width:28%}.shots2 img:only-child{width:60%}}\n</style>",1)
end=dk[dk.index('<div class="rail" id="rail">'):]
def img(*ns): return '<div class="shots2">'+"".join(f'<img src="img/ver{n}.png" alt="Version {n}">' for n in ns)+'</div>'
def q(x): return f'<p class="vo ink-soft">« {esc(x.replace("**",""))} »</p>'
def sl(cls,eye,h,body,loop,tag="h2"): return f'<section class="slide {cls}"><p class="eyebrow">{esc(eye)}</p><{tag} class="display">{esc(h)}</{tag}>{body}<p class="loop">{esc(loop)}</p></section>'
deck=[sl("title-slide dark active","Playbook · Content Factory","De « liste-moi mes réseaux » à 9 sur 10",'<p class="vo ink-soft">Cinq versions d\'une page, en une journée.</p>',"Tout est parti de quoi ?","h1"),
 sl("light","La demande","« Pas dans Claude Code. Je veux les revoir en une fois »",'<p class="vo ink-soft">Une galerie, à faire défiler, pour décider en regardant.</p>',"Première version ?")]
loops=["Qu'est-ce qui manquait ?","Et le style ?","Et pour toutes les marques ?","Quelle note ?","Les cinq d'un coup d'œil ?"]
pics=[(1,),(1,2),(2,3),(3,4),(4,5)]
for k,(v,p,l) in enumerate(zip(VERS,pics,loops)):
    deck.append(sl("dark" if k%2==0 else "light",v[0],v[1],q(v[2])+img(*p),l))
deck+=[sl("dark","L'évolution","Cinq versions côte à côte",img(1,2,3,4,5),"Et le raté ?"),
 sl("light","Le grain de sable","Les piliers affichés étaient faux",'<p class="vo ink-soft">La correction : les retrouver dans les dépôts, les montrer, les faire valider.</p>',"Comment le refaire ?"),
 sl("dark","À copier","La consigne pour refaire ça avec n'importe quoi",f'<pre class="c">{esc(GENERIC)}</pre>',"Et maintenant ?"),
 sl("title-slide dark","Et maintenant","Ouvre la page, valide les cinq premiers contenus",'<p class="vo ink-soft">Ensuite : relier Notion, puis brancher Buffer.</p>',"Prochain épisode : la publication.")]
(D/"SLIDES.html").write_text(top+'<div class="deck">'+"".join(deck)+'</div>'+end)
md = ["# Content Factory — script pour vidéo", "", "Une section par diapo de SLIDES.html : titre à l'écran, voix off, question qui relance.", ""]
for k,(th,e,t,body,vo,nxt) in enumerate(S,1): md += [f"## {k}. {t}", "", f"Sur-titre : {e}", "", f"Voix off : {vo}", "", f"Relance : {nxt}", ""]
md += ["## Consigne réutilisable", "", "```", GENERIC, "```", ""]
(D/"SCRIPT_VIDEO.md").write_text("\n".join(md))

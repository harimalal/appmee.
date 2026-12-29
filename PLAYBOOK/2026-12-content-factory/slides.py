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

slides = "".join(
 f'<section class="slide {th}" aria-label="Diapo {k+1}"><div class="in"><div class="eye">{html.escape(e)}</div><h2>{html.escape(t)}</h2>{body}<p class="vo">{html.escape(vo)}</p><div class="loop">{html.escape(nxt)}</div></div></section>'
 for k,(th,e,t,body,vo,nxt) in enumerate(S))

page = """<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Playbook Content Factory</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500;600&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}html,body{margin:0;height:100%;font-family:'IBM Plex Sans',system-ui,sans-serif}
body{background:#0E1B2C}
.slide{display:none;position:fixed;inset:0;overflow-y:auto;padding:34px clamp(18px,7vw,110px) 90px}
.slide.on{display:flex}.in{margin:auto;width:100%;max-width:1120px}
.light{--bg:#F6F9FC;--ink:#0F1B2A;--soft:#53677C;--card:#fff;--line:#D7E2EE;--acc:#1F63B5;--hl:#CFE2FA}
.dark{--bg:#0E1B2C;--ink:#F1F6FC;--soft:#A7BCD3;--card:#16273D;--line:#2B4260;--acc:#6FB1FF;--hl:#2A5A94}
.slide{background:var(--bg);color:var(--ink)}
.eye{font:600 12px 'IBM Plex Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--acc);margin-bottom:10px}
h2{font:700 clamp(1.7rem,3.6vw,3rem)/1.08 Fraunces,Georgia,serif;margin:0 0 20px;text-wrap:balance}
blockquote{margin:0 0 16px;padding:14px 18px;border-left:4px solid var(--acc);background:var(--card);border-radius:0 14px 14px 0;font-size:clamp(1rem,1.5vw,1.2rem);line-height:1.6}
mark{background:var(--hl);color:inherit;font-weight:700;padding:0 4px;border-radius:5px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.vo{color:var(--soft);max-width:70ch;line-height:1.6;margin:16px 0}
.loop{border-left:3px solid var(--acc);padding-left:12px;color:var(--acc);font:600 14px 'IBM Plex Mono',monospace}
.lab{font:600 11px 'IBM Plex Mono',monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);margin-bottom:6px}
.list{margin:0;padding-left:18px;line-height:1.8}
.split{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:34px;align-items:center}
.shots{display:flex;align-items:center;gap:14px}.arrow{font-style:normal;font-size:28px;color:var(--acc)}
figure{margin:0;text-align:center}figcaption{font:600 12px 'IBM Plex Mono',monospace;margin-top:8px;color:var(--soft)}
.ph div{width:230px;aspect-ratio:390/844;border:6px solid #0A0F17;border-radius:30px;overflow:hidden;background:#fff;box-shadow:0 18px 40px rgba(5,15,30,.28)}
.ph.sm div{width:155px;border-width:4px;border-radius:22px}.ph img{width:100%;display:block}
.shots .ph.sm{opacity:.75}
.five{display:flex;justify-content:center;gap:14px;margin:4px 0}.five .ph div{width:min(15vw,160px)}.five.big .ph div{width:min(16vw,196px)}
.wide img{max-width:100%;max-height:56vh;border-radius:16px;border:1px solid var(--line)}
.grid{display:grid;gap:12px;grid-template-columns:repeat(2,minmax(0,1fr))}
.box{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px}.box b{display:block;margin-bottom:4px}.box span{color:var(--soft);font-size:14.5px;line-height:1.5}
.chips{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:10px}.chips li{border:1.5px solid var(--acc);border-radius:99px;padding:8px 16px;font-weight:700;font-size:clamp(.95rem,1.6vw,1.25rem)}
pre{white-space:pre-wrap;overflow-wrap:anywhere;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px;margin:0 0 12px;font:500 clamp(12px,1.2vw,14.5px)/1.7 'IBM Plex Mono',monospace}
button{font:600 13px 'IBM Plex Mono',monospace;border-radius:99px;border:1px solid var(--line);background:var(--card);color:var(--ink);padding:9px 16px;cursor:pointer}
.go a{display:inline-block;margin-top:14px;background:var(--acc);color:#08131F;font-weight:700;text-decoration:none;border-radius:99px;padding:11px 20px}
.nav{position:fixed;bottom:16px;right:16px;display:flex;gap:8px;z-index:5}
.nav button,#n{background:#1F63B5;color:#fff;border:0}
#n{position:fixed;bottom:18px;left:16px;z-index:5;border-radius:99px;padding:6px 12px;font:600 12px 'IBM Plex Mono',monospace}
#bar{position:fixed;top:0;left:0;height:4px;background:#3D8BE8;z-index:6;transition:width .3s}
@media (min-width:821px){.ph div{width:min(230px,27vh)}.ph.sm div{width:min(155px,18vh)}.slide{padding-top:26px;padding-bottom:74px}.vo{margin:10px 0}h2{margin-bottom:14px}.five.big .ph div{width:min(16vw,26vh)}.five .ph div{width:min(15vw,22vh)}}
@media (max-width:820px){.split{grid-template-columns:minmax(0,1fr)}.shots{justify-content:center}.ph div{width:min(52vw,230px)}.ph.sm div{width:min(30vw,155px)}
.five{flex-wrap:wrap}.five .ph div,.five.big .ph div{width:27vw}.grid{grid-template-columns:minmax(0,1fr)}}
</style></head><body><div id="bar"></div>""" + slides + """
<div id="n"></div><div class="nav"><button id="prev" aria-label="Diapo précédente">← préc.</button><button id="next" aria-label="Diapo suivante">suiv. →</button></div>
<script>
const s=[...document.querySelectorAll('.slide')];let i=0;
function go(k){i=Math.max(0,Math.min(s.length-1,k));s.forEach((e,j)=>e.classList.toggle('on',j===i));s[i].scrollTop=0;
  document.getElementById('n').textContent=(i+1)+' / '+s.length;document.getElementById('bar').style.width=(i+1)/s.length*100+'%'}
document.getElementById('prev').onclick=()=>go(i-1);document.getElementById('next').onclick=()=>go(i+1);
addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();go(i+1)}if(['ArrowLeft','PageUp'].includes(e.key))go(i-1)});
let x=null;addEventListener('touchstart',e=>x=e.touches[0].clientX,{passive:true});
addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-x;if(Math.abs(d)>60)go(i+(d<0?1:-1))},{passive:true});
document.getElementById('copy').onclick=async e=>{try{await navigator.clipboard.writeText(document.getElementById('p').textContent);e.target.textContent='Copié'}catch(_){e.target.textContent='Sélectionnez le texte'}};
go(0);
</script></body></html>"""
(D/"SLIDES.html").write_text(page)
md = ["# Content Factory — script pour vidéo", "", "Une section par diapo de SLIDES.html : titre à l'écran, voix off, question qui relance.", ""]
for k,(th,e,t,body,vo,nxt) in enumerate(S,1): md += [f"## {k}. {t}", "", f"Sur-titre : {e}", "", f"Voix off : {vo}", "", f"Relance : {nxt}", ""]
md += ["## Consigne réutilisable", "", "```", GENERIC, "```", ""]
(D/"SCRIPT_VIDEO.md").write_text("\n".join(md))

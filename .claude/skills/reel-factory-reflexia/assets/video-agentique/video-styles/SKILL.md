---
name: video-styles
description: Les 7 styles animés gardés par Hari le 30/12/2026 (typographie animée, petits écrans façon téléphone, boucle parfaite, collage photo, dessin à la main, verre dépoli, données animées), avec leur moteur et un film complet par style. À utiliser pour tout reel Reflex IA qui n'est pas un tutoriel à l'écran, quand Hari demande un de ces styles par son nom ou son numéro (1, 2, 3, 7, 8, 11, 12), « un style différent », ou un lot de vidéos variées.
---
# Les 7 styles

Hari, 30/12/2026 : « on garde tout et tu en fais des reels entiers ». Chaque style a un film complet dans `modeles/` (`film.html` + `contenu.json`) et un aperçu dans `apercus/`. **Regarder l'aperçu et lire le film du style avant d'écrire.** On reprend sa mécanique, jamais son sujet ni ses scènes.

## Choisir : la forme du sujet décide
| Style | Le prendre quand le sujet est… | Ce qui fait le style | Éviter si |
|---|---|---|---|
| **typographie** (n°97) | une décision, un prix, un oui ou non | les mots sont l'image : ils grossissent, se rayent, se coupent, remplissent l'écran ; un seul mot par idée | il faut montrer un objet ou un écran |
| **widgets** (n°98) | un enchaînement d'outils, un automatisme | panneaux arrondis d'un téléphone (agenda, facture, notification, interrupteur), l'un provoque l'autre | une seule action |
| **boucle** (n°99) | une matière qui se transforme (audio → vidéos, notes → page) | un objet unique, aucune coupe, chaque scène naît de la précédente, la dernière image est la première | beaucoup de texte à lire |
| **collage** (n°100) | un sujet humain ou inquiétant : voix, arnaque, identité, attention | photos en noir et blanc découpées, papier déchiré, lettres de journal ; ça claque, ça se pose de travers | chiffres nombreux, interface |
| **dessin** (n°101) | une définition, « quelle différence entre… » | cahier ligné, trait qui se dessine sous nos yeux, bonhomme, flèches, hachures | sujet premium ou très chiffré |
| **verre** (n°102) | un document, une réponse à vérifier, la confidentialité | plaques de verre dépoli, bulles de couleur floues derrière, loupe qui grossit pour de vrai | plus de 3 éléments à l'écran |
| **donnees** (n°103) | un test, un écart de prix, un score | 200 billes qui ne disparaissent jamais : elles deviennent mails, notes, prix, contrat, tri | pas de chiffre mesuré |

Dans un lot : un style par film. Deux films voisins n'ont ni le même style, ni le même polo.

## Fabriquer un lot
Un lot est un dossier `CONTENT/<date>_lot-<nom>/` avec `textes.py` et un dossier par film. Dans `textes.py`, effacer les sept textes d'exemple et écrire les siens.
```bash
cd CONTENT/<lot>; A="bash ../../.claude/skills/video-styles/moteur/atelier.sh ."
$A nouveau 110-stripe typographie            # copie le film modèle du style (et textes.py la première fois)
$A textes                                   # textes.py → contenu.json, bruits, lien o/ vers le moteur
python3 -I ../../.claude/skills/script-ami/controle-script.py <film>/contenu.json   # AVANT la voix
python3 -I ../../.claude/skills/video-moteur/voix.py <film>/contenu.json            # 1 appel payant par film
# écrire <film>/film.html, puis regarder
$A planche <film> vue.jpg 0 1.5 3 4.5       # trois commandes en parallèle, 9 images chacune : plus rapide
J=<dossier> NP=4 $A rendre                  # tout le lot : ≈ 75 s par film, présentateur et contrôle compris
$A vue <film> vue.jpg 1 12 25               # images de la vidéo finie, présentateur compris
```
Portes, fiche et note : skill `reel-factory`. Les 7 styles sont des formats de `choix.json`.

## Écrire un film
```html
<link rel="stylesheet" href="/o/base.css"><body></body><script type="module">
import {film,quand,son,E,scn,on,vi,seg,io,met,fond,tetes,appel,pret} from '/o/kit.js';
let P;film({sous:false,async prepare(S,TT){const q=quand(S,TT),pa=q('prix','20 $');   // l'instant où le mot est dit
 fond('#fff','#F6F8F9','#E3EAEA');                                                     // centre, milieu, bord : toujours très pâles
 const TI=tetes([[0,'Première ligne|*mot surligné*'],[S.prix,'Le|*prix*']]);             // titres enchaînés
 const A=scn(),b=E('20 $','left:100px;top:600px;font-size:200px',A,'a big');
 const jb=appel('MOT',880,'#D97757');                                                   // barre de commentaire de la fin
 son(pa,'boum',.6); await pret();
 P=t=>{TI(t);if(on(A,t>=S.prix)){const w=vi(t,pa,.4);met(b,{s:w,o:w>0?1:0})}jb.r(t,S.cta+.1,S.cta+1.1)};
},image(t){P(t)}});</script>
```
- `image(t)` se calcule **uniquement depuis t** : le rendu se fait dans le désordre, sur 4 navigateurs.
- `quand` cherche dans le sous-titre, avec les chiffres (« 20 $ ») et l'apostrophe ’. Mot absent : erreur tout de suite.
- Bruits : `clic pop clochette buzz souffle boum tac gribouille barre`. Un geste, un bruit.
- Collage : `gen.py <film>` (≈ 0,034 $ la feuille de 4 objets, demander avant) puis `decoupe.py <film>`. Des objets, jamais une vraie personne.

## Règles, chacune vient d'un défaut vu
| Règle | Défaut |
|---|---|
| Le visuel arrive **0,1 à 0,3 s avant** le mot, jamais après ; « pas dans ton document » doit se voir pendant qu'on le dit | image en retard sur la voix |
| Il reste à l'écran 0,6 s au moins avant la scène suivante | texte illisible, déjà parti |
| Titre entre y = 110 et 340, scène entre 360 et 1230, rien en dessous : le présentateur et les sous-titres y sont | texte caché derrière la tête |
| Première image (t = 0) déjà pleine : le sujet et le mouvement y sont | écran vide au départ |
| Étiquette de 2 ou 3 mots, 58 px au moins ; largeur vérifiée sur la planche | « 150 mots ! » qui sort de sa boîte |
| Une scène vide plus d'une seconde se remplit avec la conséquence, pas avec un décor | attente entre deux idées |
| Fonds pâles, mats ; la couleur est dans les objets | fonds colorés refusés par Hari |
| La fin répond au début, puis `appel` | fin plate |
| Une étiquette montre **ce que le test a vraiment reçu**, mot pour mot (`preuves/`) | consignes affichées que l'IA n'avait jamais eues : note bloquante |
| Un prix se dit et s'écrit avec **son volume** et une seule monnaie (« 13 000 mails : 0,50 $ contre 20 $ ») | on croyait que trier 20 mails coûtait 20 $ |
| L'outil et la version sont **nommés** dès leur apparition (Haiku, Opus, Gemini Notebook) | « change le nom du modèle » sans dire lequel |
| La première image dit le sujet sans le son ; plusieurs exemplaires promis = plusieurs à l'image avant 1 s | chronomètre seul, aucune des dix vidéos visible |
| Voix, titre et image emploient les mêmes mots, « il » reste « il » | « Il ne remarque rien ? » écrit « Il ne dit rien ? » |
| Une seule règle de décision par film | « 30 minutes » puis « jamais bloqué » se contredisaient |
| L'élément dont on parle bat, grossit ou reçoit le curseur | petit numéro pâle, écran figé 2 s |
| Le dernier mot du commentaire reste lisible jusqu'à la fin de la phrase | barre partie trop tôt |
| La consigne ou la limite clé passe en dernier, pas une information annexe | le changement de nom coupait le fil à la fin |
| Voix mal découpée (accord < 0,95) : `force_end` dans contenu.json (`{"pire": [27.5, 27.63]}` = fin, reprise ; ou une seule seconde), sans nouvel appel payant | mots coupés entre deux phrases |
| Un conseil se donne avec sa **règle** (« la première et la dernière phrase sont entières ? garde ») | « jette les ratées », sans dire lesquelles |
| Le premier réglage ou le premier geste de ce soir se voit à l'écran | on sait ce que fait l'outil, pas par où commencer |
| Plus de 1,5 s sans mouvement est un défaut : l'objet flotte, défile ou s'allume sur chaque mot | écrans figés notés sous 7 |
| Un résultat non mesuré se dit au futur ou au devoir (« il doit te le dire »), jamais en vert comme une preuve | consigne prise pour un test réussi |
| Un prix d'IA précise « si tu paies à l'usage » | faux pour un abonnement |
| La page envoyée contient ce que la vidéo montre (mêmes chiffres, mêmes phrases) | article envoyé avec d'autres prix |
| Un tri montre **pourquoi** : ce qu'on garde et ce qu'on jette ne se ressemblent pas ; un objet jeté ne revient jamais | vidéos jetées identiques aux gardées, puis revues au téléchargement |
| Une comparaison porte ses noms sous chaque côté, dès la première image et à chaque retour | une bille contre 40, sans dire de quoi |
| Un compteur à l'écran s'arrête sur le vrai chiffre, sinon il n'affiche pas de chiffre | « message 20 » puis « limite », alors que la preuve dit 40 |
| Un tableau de choix pose toutes ses questions d'entrée ; la voix n'allume que les réponses | page aux deux tiers vide, règle entière visible une seconde |

## Ajouter un style
Maquette muette de 8 s, montrée à Hari. Validée : un film complet, copié dans `modeles/<style>/`, un aperçu, une ligne dans la table et dans `reel-factory/choix.json`. Un style refusé s'écrit ici avec sa raison.
Maquettes d'origine, avec les 5 styles non animés : `CONTENT/2026-12-30_styles-animes/` et la planche `CONTENT/2026-12-30_planche-styles/`.

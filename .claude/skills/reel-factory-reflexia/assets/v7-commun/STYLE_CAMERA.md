# Style « l'image illustre la voix » — analyse des 2 reels de référence de Hari (7/12/2026)

Références (importées via vidIQ, analysées image par image, 1 et 4 images/s) :
- **A** `instagram.com/reel/Df9nIFugUMr` — « Claude vient de tuer le e-commerce » (eCommerce Skills), 44 s, 720×1280.
- **B** `instagram.com/reel/DgHzja9IjSJ` — « 15 skills » (Grill Me, Content Strategy…), 81,5 s.
Aucune des deux n'est copiée : on reprend la grammaire, pas les visuels.

## Ce qu'elles font (mesuré)
| | A | B |
|---|---|---|
| Coupes franches | 1 en 44 s (aplat de couleur « Le plus fou : ») | 0 en 81 s |
| Une idée nouvelle toutes les | ≈ 2,7 s (16 temps) | ≈ 5 s (15 éléments) |
| Changements à l'intérieur d'une idée | toutes les 0,5–1 s (une ligne, une coche, un compteur) | idem |
| Fond | blanc + halo menthe très léger, constant | blanc cassé + taches beiges, constant |
| Taille de l'objet montré | 40–60 % de la largeur, centré, beaucoup de vide | carte ≈ 45 % de la largeur, centrée |
| Texte à l'écran | titre court en haut (2–5 mots), mot-clé coloré, change à chaque idée | numéro + nom + `/commande` en haut |
| Sous-titres | karaoké bas, mot surligné | aucun |

## La grammaire commune
1. **Un seul sujet à l'écran à la fois**, au centre, petit, entouré de vide. Jamais deux fenêtres côte à côte, jamais de cadre fixe autour.
2. **Le titre dit l'idée en 2–5 mots** (« Pendant que tu dors », « Un skill, un métier », « Toi », « 0 € »). Il change à chaque idée ; le mot-clé est coloré.
3. **L'objet illustre le mot au moment où il est dit** : « pendant que tu dors » → 3 notifications « Nouvelle commande » qui tombent ; « ça s'appelle » → la vraie page GitHub ; « 125 skills » → compteur 118 → 125 ; « toucher au produit » → ligne barrée ; « tu te réveilles avec des ventes » → réveil + sac.
4. **On construit, on ne remplace pas** : la carte reste, ses lignes arrivent une à une (coches, barres qui se remplissent, puces qui s'empilent, texte tapé), puis une pastille résume le gain (« Ta demande, enfin claire », « Fini le look IA »).
5. **Mouvements, pas de pop-up** :
   - *zoom caméra* sur la zone qui compte d'une vraie capture (GitHub → le nom du dépôt, entouré d'un halo) puis dézoom ;
   - *le titre glisse* du centre (grand) vers le haut (petit) pendant que la carte grandit dessous ;
   - *sortie par glissement* latéral de la carte, puis l'élément suivant arrive (pastille numéro qui naît d'un point, titre qui glisse depuis la droite) ;
   - fondu + léger flou pour quitter une idée ;
   - un seul aplat plein écran comme ponctuation (A : « Le plus fou : »).
6. **Accroche** : 1re phrase choc en lettres capitales, effet de casse/éclat (A : « CLAUDE VIENT DE TUER LE E-COMMERCE ») ; B ouvre directement sur l'objet (« Les gros utilisateurs » + grille de « ? »).
7. **Interfaces** : cartes épurées et réalistes (terminal Claude Code sombre avec commande tapée et lignes cochées ; carte de notification Shopify ; vraie page GitHub). Peu d'interface entière : on montre **la partie qui prouve la phrase**.
8. **Fin** : champ de commentaire où le mot-clé se tape, bouton « Publier », puis « Abonné ».

## Règles pour nos reels (Reflex IA)
- On garde : **sous-titres karaoké**, **couverture** et **ouverture animée en calques**.
- On supprime : la mise en page figée à 2 fenêtres, l'étiquette de scène fixe, la carte « Outils », les fenêtres chrome autour de tout.
- **Plateau** : fond clair constant (couleur Reflex IA), titre court en haut, sous-titres en bas.
- **Le sujet remplit l'image EN HAUTEUR (retour de Hari, 7/12 : « plus de surface, c'est plus en hauteur ; la largeur était bien »)** : au repos, ce qui est montré occupe ≥ 80 % de la hauteur de la zone image (y 450 → 1450) ; la largeur peut rester autour de 80–95 %. Pour une capture large (paysage), on empile 2 captures entières, on ajoute dessous l'élément qui prouve la phrase (compteur, ligne, pastille), ou on dessine la carte en format haut ; jamais une bande étroite au milieu d'un grand vide. Chaque élément glisse ensuite vers le suivant, il peut donc être grand.
- **Formes variées d'un encart à l'autre** : capture plein cadre, colonne haute, tableau large, gros chiffre, téléphone en hauteur — pas une suite de cartes de même taille.
- **Une idée ≈ 2,5–5 s** ; à l'intérieur, un changement visible toutes les 0,5–1 s (jamais plus de 2 « gros » mouvements par phrase).
- **Réalisme** : vraie capture chaque fois qu'elle existe, **entière au repos** ; la caméra zoome sur la partie dite, puis revient. Interfaces reconstituées fidèles (même typo, mêmes couleurs que l'original), étiquette « Reconstitution » discrète dans le coin de l'objet.
- **Accroche** : 1 phrase, chiffre ou verdict en tête, ≤ 8 mots, écrite en grand avant la couverture.
- Sons : un « pop » doux à chaque ligne qui arrive, un « whoosh » à chaque glissement.
- **Méthodes manuelles (retour de Hari, 7/12)** : quand une façon de faire sans IA existe, on la montre aussi (gestes réels à la main, étapes manuelles), avec des faits vrais seulement — ex. n°2 : « À la main : 511 × 2 clics ».
- **Pas d'accéléré à tout prix** : pas de `tempo` sur la voix sauf une vraie énumération ; accéléré visuel seulement quand le texte le dit.
- **Sous-titres : ne pas y toucher** (taille, position, style actuels).
- **Titres en gros** : `titres()` choisit la taille (jusqu'à 84 px, toujours sur une ligne).
- **Son** : fondu de 15 ms à l'entrée et 90 ms à la sortie de chaque phrase, fondu de sortie de 0,5 s en fin de vidéo (`mix.py` du n°2 v6) — plus de « clic » de coupure.

## v7 — 10/12/2026 (Hari, à partir des reels de référence n°2 v6, n°9 v6, n°19 v4) — PRIME sur ce qui précède
- **Marque** : plus de « REFLEX·IA » dans les scènes (camera.js masque le chrome). Couverture et intro animée gardent logo et nom. Pastille jaune N°X gardée.
- **Fond** : pleine page 0 → 1920, fond « origine » avec ronds **plus flous** (blur 64 px), aucun bandeau vide en haut ou en bas.
- **Caméra calme** : plan large par défaut, on montre l'écran entier ; zoom ou glissé 1 à 2 fois par reel au maximum, jamais toutes les secondes. Mise en avant de ce qui est dit : halo, surbrillance, flèche, souris qui pointe, clique, se déplace, texte qui s'écrit dans les champs.
- **Hauteur** : tout l'espace en hauteur utilisé (y 450 → 1450 au moins), jamais un petit écran isolé.
- **Écran réaliste** (capture) gardé ; souris et écriture dans les champs gardées.
- **Voix** : toujours la même (Zubenelgenubi, une prise).
- **Reels « système IA »** : expliquer le système : de quels skills il est composé (un encart par skill, nom réel du fichier SKILL) et le workflow (étapes, qui fait quoi, ce que Hari valide).

## Voix standard depuis le 11/12/2026 (choix de Hari : « excellent, pour tous les prochains »)
- **Sadachbia**, `gemini-3.8-flash-tts`, UNE prise, avec le paramètre `style` de story.json : « Dis ce texte de façon très enjouée, pleine d'énergie, avec le sourire dans la voix et un rythme vif : ». La synthèse lit cette consigne à voix haute : `REELS_COMMUN/tts-sadachbia.py` la préfixe puis coupe la prise jusqu'à la fin du premier silence ≥ 0,9 s après 3 s, et vérifie par transcription que le texte commence bien.
- **Pas de ralentissement ×1,25** (la voix est déjà vive) ; pas de `tempo` accéléré. Les reels n°11 à 18 déjà livrés ne sont pas refaits.
- Mix : `REELS_COMMUN/mix-v8.py` (anti-clic).

## Règle de travail : demander le format (Hari, 11/12/2026)
Avant chaque nouvelle demande de veille ou de lot de reels, poser la question du format à Hari (plateformes, durée, niche, nombre d'idées, sortie attendue). Voir `VEILLE_SHORTS.md`.

## Règles d'interface (Hari, 11/12/2026) — PRIMENT sur les règles « Reconstitution » plus haut
- **Aucune mention « Reconstitution », « Exemple », « Exemples fictifs » ni disclaimer à l'écran.**
- **Fenêtres en grand** (toute la largeur utile et la hauteur y 450 → 1450 au moins), avec une **barre d'onglets** : les différentes interfaces montrées sont des onglets de la même fenêtre, et on passe de l'une à l'autre par un clic sur l'onglet.
- **Souris en forme de main, index jaune** pour le pointage et le clic (léger enfoncement + onde au clic).
- **Main du curseur (Hari, 11/12/2026)** : main d'homme noir (peau brun foncé), index qui pointe et clique ; onde jaune au clic gardée.
- **Toujours montrer la commande tapée à Claude** : zoom sur le champ de texte de Claude où la demande s'écrit, puis on voit le résultat se construire en direct (lignes, colonnes, pages qui apparaissent).
- **Curseur (Hari, 11/12/2026) — REMPLACE la main** : flèche de souris en **pixel-art, jaune** (#FFE600, fin contour sombre), pixels nets ; mêmes gestes (pointe, se déplace, s'enfonce au clic, onde jaune).

## Hook et rétention (Hari, 14/12/2026) — voir `HOOKS_ET_STRUCTURES.md`
- Couverture + animation d'1 s max, puis le hook tout de suite ; hook visuel (grand zoom/déplacement collé à la phrase) ; pas de bandeau permanent (abandonné) ; durée selon le contenu ; nouveaux reels seulement.
- Avant d'écrire un script : lire `HOOKS_ET_STRUCTURES.md`, proposer 3 hooks + la structure choisie.

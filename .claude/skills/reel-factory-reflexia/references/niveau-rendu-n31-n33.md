# Niveau de rendu de référence : n°31 v5, n°32 v3, n°33 v4 (24/12/2026)

Hari a validé ces trois reels comme le niveau de rendu à viser (« Excellent »). Ce document est une **palette de procédés**, pas un format imposé. On choisit ce qui sert le sujet, et on n'applique pas tout à chaque reel.

Le **niveau** est obligatoire : soin, lisibilité, aucun élément « basique ». Le **style** reste libre selon le sujet.

## Les trois références

| Reel | Ce qu'il apporte | Sources |
|---|---|---|
| n°32 v3 « Claude a 3 niveaux » | Analogie GPS juste après le hook ; interfaces claude.ai et Claude Code hyper-réalistes ; connecteurs intégrés dans la réponse (lignes d'outil « en cours » puis cochées) ; CTA « niveau 2 ou 3 ? Commente SKILL » | `CONTENT/2026-12-21_reel-prompt-skill-agent-remix/voix/story.html` |
| n°31 v5 « Claude à son plein potentiel » | Treemap des 6 blocs, analogie du smartphone ; phrases courtes et liaisons ; l'écran montre, la voix liste ; ouverture variée de chaque bloc | `CONTENT/2026-12-21_reel-carte-claude/video-v5/story-voix.html` |
| n°33 v4 « Ton pavé ? Claude le dessine » | Remix « liste à gauche, visuel à droite » ; 12 visuels **flat premium** dessinés en SVG/HTML ; couverture en grille des visuels | `CONTENT/2026-12-24_reel-visuels-claude/video-v4/story.html` |

## Procédés validés (à choisir selon le sujet)

### Script
- **Hook** : ≤ 2 s si possible, une question ou un contraste (« Ton pavé de texte ? Claude le dessine. »), avec un visuel déjà en mouvement dès 0 s.
- **Analogie** : une analogie simple juste après le hook quand le concept est abstrait (GPS : virages / itinéraire / destination ; smartphone qui ne sert qu'à appeler). Chaque bloc la rappelle ensuite par un pictogramme.
- **Phrases et liaisons** : phrases très courtes, reliées par des liaisons d'un ou deux mots qui relancent (« Mais encore. », « Encore mieux. », « Et là… »), jamais deux fois la même.
- **Montrer et dire** : l'écran montre, la voix ajoute des exemples concrets en liste orale rythmée.
- **CTA** : une question qui donne envie de monter de niveau, puis « Commente [MOT], et je t'envoie [ressource] ». La ressource doit exister avant publication.

### Interfaces (quand on parle d'un usage de Claude)
- claude.ai et Claude Code reproduits au plus près : barre latérale, champ de saisie, réponse qui s'écrit, panneaux Paramètres › Connecteurs / Capacités, terminal macOS.
- Logos et connecteurs **dans** l'interface (lignes d'outil, panneau Connecteurs), jamais en badges flottants autour.
- Rien d'incliné de travers. Mise en avant par un surlignage marqueur sur la ligne active ou un zoom caméra doux.

### Visuels illustrés (quand Claude « produit » quelque chose)
- **Flat premium** (n°33 v4), façon Stripe ou Linear, ou rapport de cabinet de conseil :
  - aplats, traits fins de 2 px, coins arrondis cohérents, grille rigoureuse, beaucoup d'air ;
  - palette restreinte (orange Claude, violet, bleu, vert sauge, sable, neutres) ;
  - icônes linéaires d'une même famille, en SVG ;
  - chiffre clé en grand, libellés en petites capitales grises, chiffres tabulaires.
- **À éviter** : orbes 3D, emojis, objets « jouets », confettis, dégradés forts, halos (rejetés par Hari le 24/12).
- **Animation** : traits qui se tracent, blocs en fondu et glissé court, chiffres qui défilent, sans rebond exagéré.
- **Données** : exemple fictif cohérent (ex. Atelier Lumen) avec l'étiquette « exemple fictif ».

### Transitions et rythme
- Un raccord de mouvement par plan (tuile → fenêtre, fenêtre → tuile, glissé latéral cohérent).
- Rien de l'ancien plan ne traîne. Aucun plan éclair de moins d'une seconde : s'il est trop court, on le supprime (ex. escalier retiré du n°32).
- Mise en page de liste (n°33) : liste toujours visible à gauche, mot courant grossi et surligné avec pastille, visuel grand à droite, nom en gros dessous.

### Couverture (3 options sur une planche, la retenue en première image avec un fondu de 0,30 à 0,42 s)
- **Typographie en grand** (n°32 : PROMPT / SKILL / AGENT en escalier de niveaux).
- **3D three.js soignée** (n°31 : treemap en biais, bloc Claude central, titres des blocs dans des **badges blancs**), moteur `CONTENT/REELS_COMMUN/couv3d/`.
- **Grille des visuels du reel** (n°33), sans génération d'image.
- **Image IA** seulement si utile et avec l'accord de Hari : modèle le moins cher de la clé Google (`gemini-3.1-flash-lite-image`, ≈ 0,03–0,04 $ l'image), sans texte, titre posé en HTML.
- Outils : `couv-shot.cjs` (rendu) et `couv-planche.py` (planche avec recadrage 3:4 et vignette de 300 px).

## Ce que Hari a rejeté (ne pas refaire)
- Badges et logos qui flottent autour des fenêtres.
- Éléments inclinés de travers.
- Halos, flashs et contours lumineux.
- Plans de moins d'une seconde.
- Fonds sombres.
- Fond menthe et bulles de verre (n°30).
- Couvertures 3D « jouet » plates.
- Treemap trop droit sans relief (v8).
- Illustrations à emojis.
- Résumés finaux qui répètent tout.

## Chaîne de production (identique)
Voix Sadachbia en une prise (`tts-sadachbia.py`), ne régénérer que les phrases qui changent. Puis rendu Playwright sous `flock /tmp/render.lock`, `controle-reel.sh` = PASSE, planche relue avant et après le rendu.

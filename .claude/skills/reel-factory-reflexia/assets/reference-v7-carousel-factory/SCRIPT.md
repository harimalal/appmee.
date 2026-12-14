# SCRIPT — Reel n°7 v7 « Carousel Factory » (14/12/2026, 25,1 s)

Règles : `REELS_COMMUN/HOOKS_ET_STRUCTURES.md` (ouverture 0,7 s, hook dès 0,8 s, S7 système, boucle). Voix Sadachbia enjouée (gemini-3.8-flash-tts, une prise, consigne de style coupée à 5,47 s, pas de ralenti), mix `mix.py --sans-nappe --sfx 0.3`, curseur pixel jaune, pas de bandeau, pas de disclaimer.
Chaîne : `tts.py` → `plan.py` → `cover-safe.cjs --check` + `cover.cjs` + `layers.cjs` → `assemble.cjs` (`scenes7v7-body.js`) → `events.cjs` → `qa.cjs` / `standard.cjs` → `synth.cjs` → `render.cjs` (sous `flock /tmp/render.lock`) → `mix.py` → `../REELS_COMMUN/controle-reel.sh`.

## Hooks proposés
- A (demandé) « La même slide, trois marques. Je n'ai rien redessiné. » → **non retenu tel quel** : les trois slides montrées n'ont pas le même contenu (une par marque), « la même slide » serait faux.
- **B retenu** « Trois marques, un seul système. Je n'ai rien redessiné. » (vrai : un seul système de carrousels, trois chartes).
- C « Tu changes la charte, le système fait le reste. » (gardé pour la boucle de fin).

## Texte lu (structure S7)
1. Trois marques, un seul système. / Je n'ai rien redessiné. (hook, 0,8 → 4,1 s)
2. Je donne trois choses à Claude. / Mes données : le texte, les photos, l'angle. / Ma charte : les couleurs, la police, le logo. / Et un modèle : une liste, des coulisses, une pédagogie.
3. Une seule commande, et les slides sortent, à la bonne charte.
4. Tu changes la charte : le système fait le reste. (boucle : retour sur la slide Reflex IA en plan serré, comme à 1 s)
5. Commente « carrousel », je te l'envoie.

## Visuels
- Hook : grande slide unique (vraies slides Reflex IA n°4 / Les Confits / EndoReconversion) qui change de marque sur place (balayage jaune), palette réelle à droite, grand recul de caméra (×1,5 → ×1) collé à la phrase ; puis les trois slides en éventail + crayon barré.
- Système : Claude au centre et trois entrées, puis une grande carte par entrée (Données, Charte, Modèle), halo sur chaque mot dit (vrais éléments des slides, vraies palettes, logos rognés, 3 vrais modèles).
- Commande : fenêtre Claude, la commande s'écrit (mise en scène, texte du v6), curseur clique, 3 vraies slides Confits sortent + palette Confits.
- CTA : publication Instagram (mise en scène) avec la vraie slide Reflex IA, « carrousel » tapé, Publier cliqué.
- Couverture : mosaïque de vraies slides des 3 univers floutée et assombrie, hook en gros, 3 slides nettes en éventail, pastille N°7.

## Contrôles
`qa.cjs` OK · `standard.cjs` OK (captures réelles 4/4) · `cover-safe.cjs --check` OK · `controle-reel.sh` PASSE (1080×1920, 25,1 s, −14,0 LUFS, 0 gel, aucune chute brutale) · transcription par phrase 1,00 partout (s9 lue « Commente carrousel »).

## Limites
- Commande tapée, fenêtre Claude, publication et commentaire « toi » : mise en scène sur de vraies slides.
- « Je n'ai rien redessiné » / « le système fait le reste » : dit de Hari (v1), non prouvé ici.
- Slides coaching : mise en forme seulement (rien de médical dit). Modèle « Fabrication » du v6 non montré (texte raccourci à 3 modèles).
- Prise brute réutilisée : la phrase « Une seule commande… » a été lue d'un trait ; le texte a été fusionné en une phrase (sans nouvel appel de voix).

# Reel n°25 — « Pourquoi tes reels sont swipés en 3 s » (14/12/2026)

Voix Sadachbia enjouée (gemini-3.8-flash-tts, une prise, consigne de style coupée, pas de ralenti), mix-v8 (`mix.py --sans-nappe --sfx 0.3`), curseur pixel jaune, pas de « Reflex IA » en scène, pas de bandeau permanent, pas de disclaimer. Règles : `REELS_COMMUN/HOOKS_ET_STRUCTURES.md` (14/12).
Chaîne : `tts.py` → `plan.py` → `cover-safe.cjs` + `layers.cjs` → `assemble.cjs` (`scenes25-body.js`) → `events.cjs` → `qa.cjs` → `synth.cjs` → `render.cjs` (sous `flock /tmp/render.lock`) → `mix.py` → `../REELS_COMMUN/controle-reel.sh`.

## Hooks proposés (Hari a retenu A)
- **A · Aveu (retenu)** : « Mes reels font mille vues… et presque personne ne passe la cinquième seconde. »
- B · Question directe : « Pourquoi les gens swipent ton reel en 3 secondes ? »
- C · Erreur : « J'ai fait l'erreur qui tue un reel en 3 secondes. Toi aussi, sûrement. »

Structure : **S5 mythe / vérité** (trois erreurs → ce qui marche), fin en boucle vers l'image du hook.

## Texte lu (validé par Hari)
1. Mes reels font mille vues… et presque personne ne passe la cinquième seconde.
2. Erreur numéro un : mon logo passait avant le hook. Trois secondes où il ne se passe rien.
3. Erreur numéro deux : ma première phrase ne posait aucune question. Rien à attendre.
4. Erreur numéro trois : je donnais la réponse au milieu. Après, plus aucune raison de rester.
5. Maintenant, le hook tombe dès la première seconde. Comme celui-ci.
6. Abonne-toi, je te montre la courbe du prochain.

## Minutage (25,6 s)
| Temps | Scène | Image |
|---|---|---|
| 0,0 → 0,7 | ouverture | couverture en calques (courbe qui s'effondre, pouce qui swipe, 3 erreurs), zoom punch |
| 0,7 → 4,8 | hook | titre « Mille vues » dès 0,7 s ; grande courbe jaune qui se dessine (minuteur 0:00 → 0:02), s'effondre sur « presque personne », **grand zoom** sur la chute + anneau jaune, « Swipe » rouge, titre « Partis avant la 5e seconde » |
| 4,8 → 9,9 | erreur 1 | pastille 1 + croix ; téléphone avec un logo qui tourne, minuteur 0:01 → 0:03 ; courbe à **chute immédiate** |
| 9,9 → 14,6 | erreur 2 | pastille 2 ; bulle qui s'écrit « Aujourd'hui, je vais te parler de… », point d'interrogation barré ; courbe en **pente continue** |
| 14,6 → 19,2 | erreur 3 | pastille 3 ; courbe qui descend doucement, étiquette « Réponse » au milieu, puis **marche brutale** entourée en rouge |
| 19,2 → 22,4 | payoff | courbe verte qui **reste haute**, « Hook » à 0:00, coche ; sur « Comme celui-ci », **zoom** sur le début de la courbe + anneau jaune (rappel de l'image du hook) |
| 22,4 → 25,6 | appel | bouton « S'abonner » cliqué par le curseur pixel jaune → « Abonné » ; prochaine courbe qui se dessine, « ? » |

Deux grands mouvements de caméra hors ouverture : le zoom du hook et celui du payoff.

## Faits et limites
- Faits : 500 à 1000 vues sur les premiers reels et décrochage vers la 3e-5e seconde (dit par Hari le 14/12). Le texte dit « mille vues » (ordre de grandeur donné par Hari).
- **Les courbes sont des dessins** (formes types : chute immédiate, pente continue, marche au milieu, courbe qui tient), pas les courbes réelles des reels de Hari. Aucun pourcentage ni temps réel n'est affiché, seulement les axes 100 % / 50 % / 0 et 0:00 → 0:35.
- La bulle « Aujourd'hui, je vais te parler de… » est un exemple type d'ouverture sans question.
- Voix : la transcription de contrôle de la coupe de style entendait « Mais s'ils font mille vues » au lieu de « Mes reels » → coupe imposée à 5,70 s (`style_cut` dans story.json) ; la transcription phrase par phrase donne ensuite « Mes reels » (similarité 1,00). Phrase 10 : la transcription entend « coupe » au lieu de « courbe » (0,97).
- Fin de la prise : un bruit de synthèse fort (≈ −5 dB) après « prochain » a été coupé à la main sur `s9` (2,00 s, fondu 40 ms) ; noté dans `audio/voice-report.json`.
- `tts.py` local modifié : `style_cut` facultatif, prise brute réutilisée sans nouvel appel, vocabulaire « reels, hook » donné à la transcription.
- `standard.cjs` : règle « captures réelles » non remplie (0/5 scènes) : le sujet n'a pas d'écran réel à montrer, tout est en schémas. Sous-titres et ouverture animée : OK.
- `controle-reel.sh` : PASSE (1080×1920, 25,6 s, −14,0 LUFS, aucun gel, aucune chute brutale). `qa.cjs` : OK.

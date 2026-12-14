# Règles v7 (11–14/12/2026) — détail, prime sur tout ce qui est marqué « historique »

Sources vivantes dans le dépôt reflex-ia : `CONTENT/REELS_COMMUN/` (copies dans `assets/v7-commun/`). En cas d'écart, le dépôt reflex-ia fait foi.

## Ouverture et hook (Hari, 14/12 : hook raté, rétention mauvaise, swipe à 3–5 s)
- Couverture + animation de 0,7 à 1 s, puis le hook tout de suite. Rien de vide pendant 3 s. Pas de salutation, pas de logo avant le hook.
- Couverture = vraie image du sujet assombrie et floutée + texte du hook en gros + pastille N°X ; zone sûre de la grille Instagram (y 300 → 1620, x 40 → 1040).
- Hook visuel : animation derrière, grand zoom ou déplacement collé à la phrase dite. 1re phrase parlée ≤ 2,5 s, question ou promesse précise.
- Pas de bandeau permanent en haut (abandonné le 14/12).
- Payoff avant 60 % de la durée, la fin est le meilleur moment, CTA court (≤ 3 s). Durée = ce que le contenu exige.
- Chaque `SCRIPT.md` : 3 variantes de hook (tiroirs H1–H12), la structure choisie (S1–S8), le minutage. Le hook est validé par Hari.
- Tiroirs complets : `assets/v7-commun/HOOKS_ET_STRUCTURES.md`.

## Caméra et image
- Plan large par défaut, 1 à 2 mouvements amples par reel hors hook, un changement visible toutes les 3–5 s, mise en avant de ce qui est dit (halo, flèche, souris).
- Fond pleine page 0 → 1920, ronds flous (64 px). Plus de « REFLEX·IA » en scène (`camera.js` le masque) ; pastille jaune N°X gardée.
- Le sujet occupe la hauteur (y 450 → 1450 au moins). Fenêtres très grandes avec barre d'onglets ; on change d'interface en cliquant l'onglet.
- Curseur : flèche pixel-art jaune `#FFE600`, contour sombre, enfoncement et onde jaune au clic (`makePixelCursor`, `makeHand` y renvoie).
- Toujours montrer la commande tapée à Claude (zoom sur le champ), puis le résultat qui se construit en direct.
- Aucune mention « Reconstitution », « Exemple » ni disclaimer à l'écran. Les illustrations ne recopient pas la voix : elles montrent la difficulté ou le résultat.
- Reels « système IA » : de quels skills le système est fait (un encart par skill, nom réel du fichier) + le workflow (étapes, qui fait quoi).
- Formats de match (logos + cases + classement) : voir références 12 à 15, anciennes mais valides pour ce format.

## Voix
- Sadachbia, `gemini-3.8-flash-tts`, UNE prise, paramètre `style` enjoué (« Dis ce texte de façon très enjouée, pleine d'énergie, avec le sourire dans la voix et un rythme vif : »). La synthèse lit parfois la consigne à voix haute : `tts-sadachbia.py` coupe la prise après le premier silence ≥ 0,6 s et vérifie par transcription que le texte commence bien.
- Pas de ralenti ×1,25 (réservé aux anciens reels en Zubenelgenubi), pas de `tempo`.
- Mix : `mix-v8.py` (anti-clic, coupe le bruit de fin de synthèse). Clé `GOOGLE_API_KEY` lue dans l'environnement, jamais écrite ni affichée.

## Contrôle qualité avant livraison
- `controle-reel.sh <mp4>` doit dire PASSE : 1080×1920, ≤ 90 s, −14 ±0,5 LUFS, pas de gel (1,5 s ; 0,5 s sur les 3 premières secondes), `chute.py` sans coupure brutale.
- Relire la planche d'images : 0 / 0,5 / 1 / 1,5 / 2 / 3 s puis toutes les 3 s ; le hook doit être visible et en mouvement avant 1,5 s.
- Aucune donnée inventée : chaque nombre vient d'une source écrite dans `SCRIPT.md` ; les limites y sont notées.

## Veille et analyse (outils)
- Avant toute veille ou tout lot de reels : demander le format à Hari (plateformes, durée, niche, nombre d'idées, sortie attendue).
- `veille-shorts.cjs` : YouTube Shorts par Playwright (ratio vues/abonnés).
- `analyse-video.sh <lien|fichier>` : images toutes les 3 s, plans, 3 premières secondes à 0,5 s, audio, transcript (Gemini).
- Lien Instagram : le lien « share » est refusé par vidIQ. Il faut l'adresse complète `https://www.instagram.com/reel/<id>/` ; puis `vidiq_video_upload` (0 crédit, réservé aux vidéos que l'utilisateur peut utiliser) ; télécharger `videoUrl` ; lancer `analyse-video.sh` sur le fichier. `vidiq_watch_shortform_content` coûte 10 crédits (solde 0 jusqu'au renouvellement).
- Ne jamais contourner un mur de connexion (pages d'intégration, cookies, identifiants). Instagram et TikTok sont autorisés dans l'environnement de Hari (hôtes exacts) ; si le téléchargement direct échoue, utiliser vidIQ ou un fichier envoyé par Hari.
- Aucune copie : on reprend la grammaire d'un reel (structure, rythme), jamais ses images, textes ou voix.

## Publication
Jamais sans validation explicite de Hari (lot validé). Les liens GitHub ne s'ouvrent pas chez lui : envoyer les fichiers directement.

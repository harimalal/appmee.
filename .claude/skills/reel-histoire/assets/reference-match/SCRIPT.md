# SCRIPT — Reel n°11 « Le match » (quel outil vidéo IA prendre) — v5

## v5 (retours de Hari, 28/11/2026) : premiers fonds Reflex IA, sans 3D ni contour, ouverture sur la couverture
- **Ouverture** : la couverture plein écran 2 s (léger zoom), puis le hook ; le bandeau REFLEX·IA n'apparaît qu'après la transition. Durée totale 47,2 s.
- **Fonds** : ceux des premiers reels (n°1 à 7) : teintes pastel unies (lavande `#F1EFFD`, bleu `#E8F3FB`, pêche `#FBF1ED`, menthe `#EAF7F1`, fin bleu nuit `#0B1433`), bande blanche en haut, **deux ronds par scène un peu plus foncés qu'à l'origine, qui dérivent lentement** pendant toute la vidéo. Ni dégradé, ni reflet, ni taches floues (essais v4 abandonnés).
- **Cases** : blanches, **sans contour ni relief 3D**, ombre douce ; logos réels (InVideo, Pictory, Lumen5 en initiale) ; colonne : logo + nom dessous.
- **Couverture** : fond lavande plus soutenu (`#D8D2F4`) et ronds plus marqués pour faire ressortir les images.
- Aucun texte recouvert (le logo qui vole n'apparaît qu'une fois sorti de la colonne et passe sous les cases jusqu'à la sienne), aucun texte hors de sa case ; `qa.cjs` vert ; 0 chevauchement ; 47,2 s ; −14,1 LUFS ; 0 image figée ; transcription 0,985. Voix inchangée (0 requête).
- Essais conservés dans le moteur : `?fond=blanc|noir|lavande|jaune|violet&carte=blanc|verre|rouge` (v4), planches `out/maquettes-*.jpg`.

## v3 (retour de Hari, 28/11/2026) : fond clair + reflet verre lent
« Fais-moi la version avec le fond clair, et toujours reflet façon verre qui se déplace lentement » (portée choisie : le n°11 et sa couverture).
- Fond par défaut `creme` (beige pêche, halos orangés) ; reflet verre : bande large douce + filet brillant + liseré légèrement plus sombre, **un passage toutes les 12 s sur le temps global** (continu d'une scène à l'autre), derrière les cases et les textes.
- Cases blanches avec ombre chaude + fin liseré beige pour ressortir sur le clair.
- Couverture claire : « Le » en encre, « match » en encre sur bande jaune, mur 3D des images du rendu clair, reflet verre figé, pastille encre.
- Voix inchangée (0 requête). 45,2 s · −14,1 LUFS · 0 image figée · `qa.cjs` vert · 0 chevauchement · 0 texte hors case.
- La version sombre dorée (v2) se rend avec `?bg=scene` / `REEL_BG = 'scene'`.


## v2 (retour de Hari, 28/11/2026) — fond sombre doré, remplacé en v3 par le clair
« Utilise vraiment les logos des outils, évite les chevauchements de texte et les encarts, mets un contraste blanc sur les cases, teste ces fonds (2 maquettes) — ou dis-moi ce qui rend le mieux. »
- **Logos réels** : CapCut (paquet npm `@lobehub/icons-static-svg`), Descript et Runway (`@iconify-json/logos`), Synthesia et HeyGen (logos déjà au dépôt, HeyGen en 48 px donc un peu doux). **InVideo, Pictory, Lumen5 : initiale en couleur dans un carré blanc** (aucune source accessible : sites, favicons Google et GitHub bloqués depuis le bac à sable ; l'outil ElevenLabs qui les récupère est refusé automatiquement). À remplacer dès qu'on a les fichiers.
- **Cases blanches** à ombre nette (intitulé encre, nom de l'outil vert, ou rouge pour les pièges), **colonne sans encart** : nom à gauche, carré blanc du logo à droite.
- **Aucun texte recouvert** : le logo vole sous les cases et ne passe au premier plan qu'en entrant dans la sienne, à l'horizontale (contrôle image par image : 0 recouvrement) ; aucun texte hors de sa case (contrôle : 0).
- **Fonds testés** : `story.html?bg=scene` (sombre doré : panneaux courbes, sol en grille, lueur dorée) et `?bg=creme` (beige pêche) — maquettes `out/maquette-*.png`, planche `out/maquettes-fonds.jpg`. **Retenu : scène sombre dorée** (les cases blanches y ressortent le plus) ; la version crème se rend en changeant `REEL_BG`/`?bg=creme`.
- Voix inchangée (0 requête). 45,2 s · −14,1 LUFS · 0 image figée · `qa.cjs` vert · 0 chevauchement.


Concept demandé par Hari (28/11/2026) : partir d'un comparatif, sans les notes, en format « si tu veux ça → prends ça », sans explication ; outils à gauche (logo + nom), grille de besoins à droite, le logo vole dans sa case ; puis par métier, puis les red flags.
Fichier : `out/reel-match.mp4` → `CONTENT/REELS_INSTAGRAM/reel-instagram-reflexia-11.mp4` · couverture « Le match » / « Si tu veux ça → prends ça » · sans musique, bruitages bas · 1080×1920 · 30 i/s · **45,2 s** · −14,1 LUFS · fond bleu-noir reflet.
Voix : Gemini TTS, Charon, `gemini-3.1-flash-tts-preview`, tempo 1,16 (8 appels facturés : 7 phrases + reprise de la phrase des pièges, « Lumen5 » écrit « Lumen cinq » pour la voix).

## Source unique
`src/content/blog/compare_2026-08-07_video-ia-generation-montage-2026.md` (« HeyGen, CapCut ou Descript : quel outil vidéo IA choisir ? »).
| Partie | Bloc de l'article | Matchs (1er outil cité ; 2e entre parenthèses, non montré) |
|---|---|---|
| Si tu veux… | « 6 usages incontournables » | Formation → Synthesia (HeyGen) · Pub → Runway ML (InVideo AI) · Vidéos courtes → CapCut (Pictory) · Podcast → Descript (CapCut) · Traduire tes vidéos (doublage multilingue) → HeyGen (Synthesia) · Article en vidéo (repurposing blog/webinaire) → Pictory (Lumen5) |
| Selon ton métier | « Recommandations par profil » | Créateur solo réseaux → CapCut · Équipe formation / L&D → Synthesia · Marque multilingue → HeyGen · Motion designer / pub → Runway ML · Podcaster → Descript · Marketeur pressé → InVideo AI (Pictory) |
| Pièges | « Red flags à éviter » | InVideo AI → crédits mangés (« piège à crédits ») · Synthesia → cher (« cher pour ce que c'est ») · Lumen5 → techno datée · Runway ML → vidéos ratées (« fiabilité inégale », générations jugées inutilisables) |
Notes /20, prix et étoiles du comparatif : volontairement non montrés.

## Texte lu
1. Tu veux faire des vidéos avec l'IA, mais tu ne sais pas quel outil prendre ? Voilà le match !
2. Une formation ? Synthesia. Une pub ? Runway. Des vidéos courtes ? CapCut. Un podcast ? Descript. Traduire tes vidéos ? HeyGen. Un article en vidéo ? Pictory.
3. Et selon ton métier.
4. Créateur solo ? CapCut. Équipe formation ? Synthesia. Marque multilingue ? HeyGen. Motion designer ? Runway. Podcaster ? Descript. Marketeur pressé ? InVideo.
5. Et attention aux pièges.
6. InVideo mange tes crédits. Synthesia coûte cher. Lumen5 a vieilli. Et Runway rate parfois ses vidéos.
7. Tu veux le match pour tes outils ? Commente « match », et je t'envoie le comparatif !

## Mise en scène
Colonne des 8 outils à gauche (pastille + nom ; ceux de la partie en cours à pleine opacité, la ligne de l'outil nommé s'allume en jaune). Grille de cases à droite : la case apparaît à la question, la pastille de l'outil vole en arc depuis la colonne **au moment où son nom est dit** (instants relevés sur les silences de la voix, `ffmpeg silencedetect`), la case passe au vert et le nom s'inscrit. Pièges : 4 cases à bord rouge, le logo arrive, la case tremble, croix rouge. CTA « match ».

## Limites
- (v1) Logos en pastilles : remplacés en v2 par 5 vrais logos ; 3 restent en initiale (voir v2).
- Simplification : chaque besoin garde le 1er outil cité ; le 2e est listé ci-dessus.
- Les red flags sont résumés en deux ou trois mots.
- Transcription du mixage : 0,974 (« InVideo » parfois entendu « une vidéo » par la transcription automatique).

## Contrôles
`qa.cjs` vert (« 5 » autorisé : nom de marque Lumen5) · chevauchements 0 sur 452 instants · 45,2 s · −14,1 LUFS · freezedetect 0 · transcription 0,974.

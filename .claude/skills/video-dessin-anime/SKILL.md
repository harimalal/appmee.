---
name: video-dessin-anime
description: Toute la chaîne d'une vidéo dessin animé 9:16 (Reel, TikTok) du point de vue d'une personne - sujet, texte, images, voix jouées, bouche synchronisée, caméra, bruitages, sous-titres, CTA, livraison. À utiliser pour « fais la vidéo de ce sujet », « un dessin animé sur… », « épisode suivant », les vidéos coach-endo.
---

# Vidéo dessin animé, du sujet à la livraison (un épisode = un dossier + `episode.json`)

Rendu de référence, validé « excellent » par Hari le 30/12/2026 :
`studio-contenu/clients/coach-endo/videos/douleur-au-travail/v3/` (vidéo `…-v4.mp4`). Partir de ce dossier.

## Les deux arrêts obligatoires
1. **Avant toute génération d'image** (demande de Hari) : annoncer le modèle, le coût unitaire (`picsart_preflight`,
   gratuit), le nombre d'images prévu, le total, et une alternative moins chère. Attendre le « go ».
2. **Texte validé avant de générer images et voix.**

## 1. Sujet
- Prendre un sujet qui a déjà son carrousel (`studio-contenu/clients/coach-endo/carrousels/<sujet>/carrousel.json`) :
  le texte en vient, et le CTA renvoie vers un contenu qui existe.
- Faits : déjà fait → `douleur-au-travail`.

## 2. Texte
- **Toujours commencer par la situation ET l'état de la personne**, dès la première seconde, à la voix et à l'écran.
  Forme qui marche : la question qu'elle se pose (« Est-ce que je vais enfin passer une journée sans avoir mal ? »).
  Jamais une date, un décor ou un titre neutre en ouverture.
- Ordre : ① situation et état → ② le basculement → ③ ce que les autres voient → ④ ce qu'elle vit → ⑤ le geste ou l'outil
  → ⑥ la phrase qui change la suite → ⑦ soulagement → ⑧ CTA.
- Une émotion par réplique, 12 mots au plus, du parlé, pas de phrase descriptive.
- Un personnage par plan, nouveau plan à chaque réplique. 45 à 60 s. Aucune promesse de santé ni chiffre sans source.
- **CTA (choisi par Hari)**, dit par Léa et affiché : « Le même problème ? Le kit complet est en bio. »
  `"carte_fin": {"image": "<plan du kit ou du personnage>", "lignes": ["Le même problème ?", "Kit complet en bio"],
  "sous": "<titre du sujet>", "bouton": "Lien en bio"}` ; dernier plan : `"fin": true`.

## 3. Images (règle de Hari : décors neufs à chaque vidéo, le moins d'images possible)
- **2 décors neufs par vidéo** (3 seulement si le texte l'impose), choisis d'après les lieux du texte.
- **8 à 10 images de personnages**, pas une par réplique : la même image sert à plusieurs plans (autre cadrage, saut sur
  le visage, lumière du soir par `humeur`). Une phrase qui se répète (les excuses) garde la même image exprès.
- Avant le devis, écrire dans `texte.md` la table « image → plans ». Repère : 11 images, 14 avec les retouches.
- Fiches personnages réutilisées (0 image). Consignes prêtes : `references/images.md`.
- Une image 9:16 par cadrage, **sans texte dans l'image**. Bouche entière et dégagée (ni main ni tasse devant), visage
  de face ou trois quarts, grand à l'écran, quart haut calme. Prévoir large pour pouvoir recadrer.
- Charte : crème, vert, jaune ; **ni rose ni rouge**. Même trait que le rendu de référence, couleurs vives de bande
  dessinée, pas peint. Changer de trait = refaire aussi les personnages : le signaler et chiffrer.

## 4. Voix (le point le plus jugé)
- Google Gemini TTS (`gemini-3.1-flash-tts-preview`, clé `GOOGLE_API_KEY`, quelques centimes par épisode),
  **une consigne de jeu par réplique** (`jeu` : émotion, intention). Jamais `edge-tts` (lente, sans émotion).
- **Léa : Autonoe.** « Intonation et émotion au maximum, mais pas exagérées, pas surjouées » : confidence sincère,
  jamais théâtrale, pas enjouée, sans mot ni cri ajouté. Reprendre le `jeu` de `personnages.lea` du rendu de référence.
  Pour les répliques : « inquiète et découragée, sans crier », jamais « paniquée » ni « très enthousiaste ».
- Sofia Kore, Marc Zubenelgenubi, Karim Charon. Autre voix : `voix.py casting <dossier> "<phrase>" Aoede,Autonoe,Leda`.
- `tempo` 1.06 ; les pauses de plus de 0,4 s sont raccourcies (`pause_max`) ; une réplique qui traîne : `tempo` 1.12 à
  1.22 sur le plan. Lire les durées affichées : plus de 0,5 s par mot = à reprendre.
- Le son **tel qu'il est monté** est transcrit ; corriger toute « ALERTE » et tout mot ajouté (« Ah », « Hey »)
  en supprimant la prise dans `brut/` pour la regénérer.

## 5. Animation
- **Ne jamais déformer le corps ni le décor** (mains, tête, respiration) : le décor bouge avec, et ça se voit.
- Bougent : la bouche, les clignements, un léger lever de sourcil, la caméra (avancées, sauts sur le visage), de petits effets.
- La bouche est le **dessin d'origine** resserré ou ouvert (`type` : `ouverte`, `sourire`, `ligne`), jamais une bouche collée.
- Police Inter normale, sous-titres sur toute la voix avec le nom de qui parle, étiquettes « Ce que je vis » /
  « Ce qu'ils voient ».

## 6. Produire
```bash
export PYTHONDONTWRITEBYTECODE=1
S=.claude/skills/video-dessin-anime/scripts
python3 $S/voix.py <dossier>/episode.json <dossier>   # payant à la réplique, en cache dans brut/
python3 $S/film.py <dossier>/episode.json <dossier>   # image (ajouter des numéros pour refaire des plans)
python3 $S/son.py  <dossier>/episode.json <dossier>   # son et montage -> final.mp4
```
`episode.json` : `titre`, `images` (dossier), `accroche`, `modele_voix`, `tempo`, `personnages` (nom, voix, jeu),
`carte_fin`, `plans` : `img`, `repliques` (`qui`, `jeu`, `st` = sous-titres, `pensee`), `cam` (2 cadrages `[zoom, x, y]`,
ou 4 avec `saut` = mot), `bouche` (`c`, `er`, `a`, `type` ; `g` pour une ligne ; `min`/`max` pour un sourire), `yeux`,
`sourcils`, `effets`, `bulles`, `tag` (`vis`/`voit`), `amb`, `musique`, `humeur`. Coordonnées en pixels de l'image (768×1376).

## 7. Contrôles avant livraison
1. Planche des bouches à tous les niveaux pour chaque plan qui parle : aucun trait parasite.
2. Planche contact (`fps=1/2.4,tile=7x4`) : accroche, sous-titres, cadrages, CTA, rien de coupé.
3. Transcriptions sans alerte ; volume autour de -15 LUFS.
4. Dire à Hari ce qui n'a pas été écouté.

## 8. Livrer
Envoyer le `.mp4` (`SendUserFile`), committer le dossier (le `.gitignore` de la référence écarte les fichiers de travail),
pousser, puis cockpit (`cockpit-db`) : ligne `deliverables` (`project_id = 'endoreconversion'`) et étapes faites.

## 9. Passer à l'échelle (à valider par Hari)
Fiches personnages en calques (4 bouches, 3 expressions, décor à part) ; bibliothèque de décors (bureau, repos, chambre,
salon, rue, transports, cabinet, cuisine) ; textes validés par lots de 5 ; mesurer la rétention après 3 publications.

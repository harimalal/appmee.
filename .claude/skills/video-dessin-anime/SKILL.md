---
name: video-dessin-anime
description: Fabriquer une vidéo dessin animé 9:16 (Reel, TikTok) du point de vue d'une personne, à partir d'images fixes, avec voix jouées, bouche synchronisée, caméra, bruitages et sous-titres. À utiliser pour « fais la vidéo de ce sujet », « un dessin animé sur… », « épisode suivant », les vidéos coach-endo.
---

# Vidéo dessin animé (un épisode = un fichier `episode.json`)

Exemple complet : `studio-contenu/clients/coach-endo/videos/douleur-au-travail/v3/`.

## 1. Récit (retour de Hari du 30/12/2026)
- **Toujours commencer par la situation ET l'état de la personne**, dès la première seconde, à la voix et à l'écran.
  Forme qui marche : la question qu'elle se pose. « Est-ce que je vais enfin passer une journée sans avoir mal ? »
  Jamais une date, un décor ou un titre neutre en ouverture.
- Ordre : ① situation et état → ② le basculement → ③ ce que les autres voient → ④ ce qu'elle vit → ⑤ le geste ou l'outil
  → ⑥ la phrase qui change la suite → ⑦ soulagement → carte de fin (question + lien).
- Une émotion par réplique, 12 mots au plus, du parlé (« Non… pas maintenant ! »), pas de phrase descriptive.
- Un personnage par plan, nouveau plan à chaque réplique. Durée visée : 45 à 60 s.
- Aucune promesse de santé ni chiffre sans source.
- **Faire valider le texte avant de générer les images et les voix.**

## 2. Voix (le point le plus jugé)
- Voix Google Gemini TTS, **une consigne de jeu par réplique** (champ `jeu` : émotion, intention, rythme).
- Posée mais avec de l'intonation, débit vif (`tempo` 1.06). Jamais `edge-tts` (jugée lente et sans émotion).
- **Voix de Léa : Autonoe (choisie par Hari le 30/12/2026).** « Intonation et émotion au maximum, mais pas exagérées,
  pas surjouées » : la consigne demande une confidence sincère, jamais théâtrale, pas enjouée, sans mot ni cri ajouté.
- Autres voix fixes : Sofia Kore, Marc Zubenelgenubi, Karim Charon. Toutes les voix Reflexia sont des voix d'homme.
- Autre voix à choisir : `python3 voix.py casting <dossier> "<phrase>" Aoede,Autonoe,Leda,Sulafat`. Je ne peux pas
  écouter : ne jamais affirmer qu'une voix sonne bien.
- Les pauses de plus de 0,4 s sont raccourcies ; une réplique qui traîne encore : `tempo` 1.12 à 1.22 sur le plan.
- Le son **tel qu'il est monté** est transcrit en retour ; corriger toute « ALERTE » avant de livrer.

## 3. Images
- Style des **prochains épisodes** : dessiné, à-plats francs, contours nets, couleurs vives de bande dessinée.
  Pas de décor peint ou semi-réaliste (jugé terne). Charte : crème, vert, jaune ; ni rose ni rouge.
- Une image 9:16 par plan, sans texte dans l'image. Bouche entière et dégagée (pas de main ni de tasse devant),
  visage de face ou trois quarts, assez grand à l'écran.
- Réutiliser les mêmes personnages et décors d'un épisode à l'autre.

## 4. Animation : ce qu'on fait, ce qu'on ne fait pas
- **Ne jamais déformer le corps ni le décor** (mains, tête, respiration) : le décor bouge avec, et ça se voit.
- Bougent : la bouche, les clignements, un léger lever de sourcil, la caméra (avancées, sauts sur le visage), de petits effets.
- La bouche est le **dessin d'origine** resserré ou ouvert (`type` : `ouverte`, `sourire`, `ligne`), jamais une bouche collée.
- Police Inter, sous-titres sur toute la voix avec le nom de qui parle.

## 5. Produire
```bash
S=.claude/skills/video-dessin-anime/scripts
python3 $S/voix.py <dossier>/episode.json <dossier>   # payant à la réplique, en cache dans brut/ ; GOOGLE_API_KEY
python3 $S/film.py <dossier>/episode.json <dossier>   # image (ajouter des numéros pour refaire des plans)
python3 $S/son.py  <dossier>/episode.json <dossier>   # son et montage -> final.mp4
```
`episode.json` : `personnages` (nom, voix, jeu), `accroche`, `carte_fin`, puis un objet par plan :
`img`, `repliques` (`qui`, `jeu`, `st` = sous-titres, `pensee`), `cam` (2 cadrages `[zoom, x, y]`, ou 4 avec `saut` = mot),
`bouche` (`c`, `er`, `a`, `type` ; `g` pour une ligne ; `min`/`max` pour un sourire), `yeux`, `sourcils`, `effets`,
`bulles`, `tag` (`vis`/`voit`), `amb`, `musique`, `humeur`. Coordonnées en pixels de l'image (768×1376).

## 6. Contrôles avant livraison
1. Planche des bouches à tous les niveaux pour chaque plan qui parle : aucun trait parasite.
2. Planche contact du montage (`fps=1/2.4,tile=7x4`) : accroche, sous-titres, cadrages, rien de coupé.
3. Transcriptions sans alerte ; volume autour de -15 LUFS.
4. Dire à Hari ce qui n'a pas été écouté. Enregistrer le livrable dans le cockpit.

## 7. Passer à l'échelle (à valider par Hari)
1. **Fiches personnages en calques** : personnage détouré, 4 bouches et 3 expressions générées une fois ; décor à part.
   Le personnage pourra bouger sans le décor, sans retouche à la main.
2. **Bibliothèque de décors** (bureau, repos, chambre, salon, rue, transports, cabinet, cuisine) réutilisée sur les 30 sujets.
3. **Textes par lots de 5**, validés en une fois avant toute dépense.
4. **Rendu en série** (un `episode.json` par sujet) avec les contrôles automatiques.
5. **Mesurer après 3 publications** (rétention à 3 s et à la fin) puis ajuster l'accroche et la durée.

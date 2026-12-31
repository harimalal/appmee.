# Images : modèles, coûts, consignes

## Modèles (devis `picsart_preflight` du 30/12/2026, image 9:16 avec image de référence)
| Modèle | Crédits / image | Références | Remarque |
|---|---|---|---|
| `gemini-3.1-flash-lite-image` (Nano Banana 2 Lite) | 2 | 14 | utilisé pour le rendu de référence |
| **`seedream-5.0-flash`** (à utiliser) | 1 (en 1K) | 10 | testé le 30/12/2026 : personnages fidèles, décor net |
| `flux-3-image-klein` | 1 (en 1k) | 10 | pas encore testé |
| `picsart-flux-2-klein` | 0 | 3 | pas encore testé ; pas de 9:16 (3:5 à recadrer) |

Refaire le devis à chaque épisode : les prix changent. Premier épisode : 34 images demandées, environ 68 crédits.

## Méthode
1. Références = le `url` du catalogue (images déjà hébergées chez Picsart) : rien à envoyer. L'envoi de fichiers
   (`upload.picsart.com`) est refusé par le réseau de l'environnement. Un lien mort se repère au devis, gratuit.
2. Dans `imageUrls` : 1. le décor, 2. la fiche du personnage, 3. un plan réussi du même personnage (trait).
3. Décor d'abord, puis les plans ; télécharger avec `curl`, recadrer en 768×1376, regarder chaque image.

## Style actuel (série 2) : couleurs naturelles à la génération
Le rendu BD plus vif demandé le 31/12/2026 se fait au montage (`"vif": 1.0`), sans regénérer d'image.
Référence n° 1 = une image de Léa de `serie-2/images/plans/` (lien dans le catalogue). Consigne :
```
Same animated series as IMAGE 1: exact same character LEA (face, hair, navy sweater), same bold thick outlines on the character, same natural
muted colors. Vertical 9:16. SCENE: <a real everyday situation, what she does, where her hands are>. <Face: eyebrows,
eyes, mouth>. Restrained and natural, no sweat drop, clean skin. Only ONE character. No text, no letters, no numbers.
No pink, no red, no blush, no halftone, no saturated colors.
```
Garder Léa en pull marine : c'est `pull` dans `episode.json` qui change la couleur. Agenda ou carnet : le modèle écrit
des chiffres malgré la consigne, les effacer ou demander un cadre plus large. Un essai « BD vif » (cernes, couleurs
fortes) a été refusé par Hari le 30/12/2026.

## Consigne d'un plan (ancien style vert et jaune des deux premiers épisodes)
```
A single cinematic frame from a modern 2D animated TV series, vertical 9:16. IMAGE 1 is the location, IMAGE 2 is the
character model sheet of <NAME> (<hair, clothes>): draw exactly this character. <SHOT SIZE and angle>: <action, face,
eyebrows, mouth open while speaking>. Very big round head, small body, simple rounded cartoon face. Only ONE character.
Cel shading with volume, background softly blurred. Keep the top quarter uncluttered. No text, no letters, no speech
bubbles, not a model sheet. No pink, no red, no blush. Nothing in front of the mouth.
```

## Fiche d'un nouveau personnage
```
Character model sheet of ONE character only for a modern 2D animated TV series, same drawing style as the characters in
the reference image: <age, big round head, hair, clothes>. Full body front, three-quarter and side views, plus head
close-ups: <expressions>. Two-tone cel shading, clean thin dark green outlines, plain cream background. No text, no
labels. No pink, no red.
```

## Nouveau décor
```
Background for a modern 2D animated TV series, vertical 9:16, no people. <place, foreground, midground, background>.
Flat natural muted colors, crisp clean thin dark outlines, simple cel shadows. NOT painterly, NOT semi-realistic.
Varied realistic palette, not all green and yellow. No pink, no red. No text, no signs.
```

## Ce qui a raté, et la correction à écrire dans la consigne
- Étoiles dans les yeux, joues roses → `plain simple black oval pupils`, `no blush`.
- Proportions réalistes → `NOT realistic proportions`, une image réussie en 3e référence.
- Collègue qui a l'air fâché → décrire l'expression voulue et ajouter `NOT angry, no frown`.

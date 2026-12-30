# Images : modèles, coûts, consignes

## Modèles (devis `picsart_preflight` du 30/12/2026, image 9:16 avec image de référence)
| Modèle | Crédits / image | Références | Remarque |
|---|---|---|---|
| `gemini-3.1-flash-lite-image` (Nano Banana 2 Lite) | 2 | 14 | utilisé pour le rendu de référence |
| `seedream-5.0-flash` | 1 (en 1K) | 10 | pas encore testé |
| `flux-3-image-klein` | 1 (en 1k) | 10 | pas encore testé |
| `picsart-flux-2-klein` | 0 | 3 | pas encore testé ; pas de 9:16 (3:5 à recadrer) |

Refaire le devis à chaque épisode : les prix changent. Premier épisode : 34 images demandées, environ 68 crédits.

## Méthode
1. Générer les 2 décors neufs. Les passer, avec les fiches personnages (`douleur-au-travail/v2-gemini/personnages/`,
   à mettre en ligne (`picsart_drive_upload` / `picsart_upload_local_files`) et les passer en `imageUrls`.
2. Tester 2 plans avant de lancer le lot ; générer en lot (`items`, `async:false`) ; télécharger avec `curl`.
3. Regarder chaque image ; retoucher seulement ce qui ne va pas, avec une image déjà réussie en 3e référence.

## Consigne d'un plan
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
Flat vivid comic-book colors, crisp clean dark green outlines, strong perspective, simple cel shadows. NOT painterly,
NOT semi-realistic. Palette: cream, green, mustard yellow. No pink, no red. No text, no signs.
```

## Ce qui a raté, et la correction à écrire dans la consigne
- Étoiles dans les yeux, joues roses → `plain simple black oval pupils`, `no blush`.
- Proportions réalistes → `NOT realistic proportions`, une image réussie en 3e référence.
- Collègue qui a l'air fâché → décrire l'expression voulue et ajouter `NOT angry, no frown`.

---
name: video-moteur
description: Moteur commun des modèles vidéo Reflex IA (video-feuille-de-route, video-une-page, video-schema-vivant, video-mecanismes, video-concept, video-ecran-agents, video-camera-tableau, video-camera-devant, video-stylo). À lire pour rendre, vérifier, mettre une voix, changer de thème, ajouter une icône ou créer un nouveau modèle vidéo à partir d'une référence.
---

# Moteur des modèles vidéo

Un modèle = un fichier `modele.js` (la mise en scène) + un `contenu.json` (le sujet). **On ne touche jamais au code pour changer de sujet.**

## Fichiers
| Fichier | Rôle |
|---|---|
| `moteur.js` | temps, thèmes, textes ajustés, icônes, influx, sous-titres, caméra |
| `rendre.cjs` | `verifier`, `planche`, `images`, `video`, `carrousel` |
| `voix.py` | voix Sadachbia en une prise, coupée par temps, vérifiée par transcription |
| `son.py` | bruitages calés sur les événements, musique synthétisée, mixage à −14 LUFS |
| `icones.js` · `logos.js` | 2 212 icônes Lucide · 62 vrais logos |
| `fonts/` | polices libres embarquées |

## Champs communs à tous les contenus
| Champ | Effet |
|---|---|
| `modele` | nom du modèle, sans `video-` |
| `theme` | `nuit`, `indigo`, `encre` (sombres) · `papier`, `blanc`, `ciel`, `corail` (clairs), ou `{"base":"nuit","a1":"#…"}` |
| `voix` | `{id du temps: phrase}` ; absent = vidéo muette avec musique |
| `sous_titres` | `{id: texte}` si l'écrit diffère du dit (« trente jours » / « 30 jours ») |
| `musique` | `aucune` par défaut dès qu'il y a une voix (Hari, 26/12/2026 : pas de musique de fond) ; `calme`, `pouls`, `vif` pour les vidéos muettes |
| `voix_style` | à laisser vide : le ton très enjoué choisi par Hari est le défaut. Jamais « posé » : la voix devient monotone |
| `sources` | `[{fait, valeur, url, date}]` : **obligatoire pour tout chiffre** |
| `demo` | `true` = exemple fictif, jamais publié tel quel |

Écriture : `*mot*` accent 1 · `_mot_` accent 2 · `[mot]` encadré · `|` retour à la ligne.

Chercher une icône : `grep -oE '"[a-z0-9-]*MOT[a-z0-9-]*"' icones.js | sort -u`.

## La signature Reflex IA : l'influx
Une impulsion lumineuse parcourt chaque vidéo et **déclenche** ce qui apparaît, comme un réflexe. C'est le fil commun entre des formats très différents. Elle ne décore jamais : si elle passe, quelque chose s'allume.

## Contrôles
`verifier` refuse : texte sous 23 px, texte hors cadre, boucle visible, icône inconnue, texte trop long, **chiffre sans source**. Puis, sur la vidéo : `CONTENT/REELS_COMMUN/controle-reel.sh` = PASSE.

## Créer un nouveau modèle
1. Agent `video-decortiqueur` sur la référence → fiche.
2. Copier le `modele.js` le plus proche. Trois fonctions : `temps(c)` (liste des temps et durées minimales), `monter(c,R,B)` (tout construire), `image(t,B,c)` (**fonction pure de t**, aucune horloge, aucun hasard hors `M.alea`). `sons(c,B)` rend les événements.
3. Textes toujours passés dans `M.tenir` : ils se réduisent, puis alertent.
4. Deux contenus sur deux sujets sans rapport doivent donner PASSE. Sinon c'est une vidéo, pas un modèle.
5. SKILL.md sur le même plan que les autres, une ligne dans `video-agentique/catalogue.json`.

## Pièges connus
- `voix.py` signale « À VÉRIFIER » : la coupe entre deux phrases est mal placée. Corriger avec `force_end`, sans nouvel appel.
- Clé `GOOGLE_API_KEY` : lue dans l'environnement, jamais affichée.
- Une image de caméra absente s'affiche « ta vidéo ici » : jamais publier avec.

**Changer de voix sans refaire le montage** : `voix.py`, puis `recaler.py contenu.json anciennes-durees.json` (une seule fois ; garder une copie de l'ancien `.durees.json`), puis rendu. **Refaire seulement le son** d'une vidéo rendue : `rendre.cjs contenu.json son`.

---
name: video-camera-tableau
description: Modèle vidéo « caméra + tableau » : un tableau animé en haut explique, la personne filmée parle en bas, le karaoké à la jonction ; fonctionne aussi sans caméra avec la voix off. À utiliser pour une explication, une liste de conseils ou d'outils, une erreur à corriger, une preuve, sur n'importe quel sujet.
---

# Modèle « camera-tableau »

## Quand le choisir
Dès qu'il faut expliquer ou convaincre avec une voix. C'est le modèle le plus polyvalent.

## Ce que montrent les références
Réf. 13 (32 s), 14 (59 s), 16 (24 s). Réf. 13 : une seule idée, quatre paliers, un mot-clé. Réf. 14 : la barre des 5 éléments cadenassés tient toute la vidéo.

**Pourquoi on reste :** Un changement d'image toutes les 2 à 4 s, toujours sur le mot prononcé. Les jalons cadenassés créent l'attente ; ils se cochent un à un.

**Déroulé :** 0–3 s contraste ou problème · une scène par phrase · dernière scène : la caméra passe plein écran, le mot-clé s'écrit dans les commentaires.

**Notre touche :** Composants dessinés pour le sujet (paliers, duel, flux avec influx) au lieu de captures collées.

## Accroches qui vont avec
- Il y a un énorme fossé entre [les pros] et toi
- Tout le monde te dit de [faire X]. Mais lequel ?
- [Quelqu'un] vient de rendre [chose] gratuit
- Ton [problème] ? Relis ton [objet]

Elles viennent des références ou de leur moule. L'agent `expert-hook` les adapte au sujet et en propose trois rivales.

## Le contenu à écrire
`scenes[]` : chacune a `id`, un composant (`type`) ou `blocs:[…]` empilés (`part` = poids), et un `jalon` (n° dans `jalons[]`, 3 à 5 mots).

| `type` | Sert à | Données |
|---|---|---|
| `titre` | phrase choc | `texte`, `note` |
| `compteur` | un chiffre sourcé | `valeur`, `unite`, `legende`, `sur` + `allume` (N sur 100) |
| `duel` | écart entre deux camps | `a`/`b` = `{nom, icone, blocs, valeur}` |
| `chat` | une demande à une IA | `question`, `reponse[]`, `outil`, `titre` |
| `page` | un document, un site | `url`, `titre`, `lignes[]`, `surligne`, ou `image` + `defile` |
| `paliers` | une méthode qui monte | `items[]`, `niveau` |
| `liste` · `puces` | conseils · nuage | `items[]` |
| `flux` | un enchaînement | `noeuds[]` (3 ou 4) |
| `image` | une vraie capture | `src`, `zoom`, `cadre [x,y,l,h]` de 0 à 1 |

`voix` : une phrase par `id` de scène, plus `cta`. `camera` : ta vidéo filmée ; sinon `"sans_camera": true`. `cta {mot, promesse}`.

## Règles du modèle
- Le tableau montre, il ne recopie pas la phrase dite.
- Jamais de faux commentaires de personnes inventées : le panneau final ne montre que « toi ».
- Caméra : se filmer en 9:16, visage dans le tiers central, 30 images/s, et lire les phrases dans l'ordre.

## Commandes
```bash
cd .claude/skills/video-moteur
node rendre.cjs <contenu.json> verifier            # lisibilité, boucle, chiffres sans source : doit dire PASSE
node rendre.cjs <contenu.json> planche --n 12      # planche à montrer à Hari AVANT toute voix ou vidéo
python3 -I voix.py <contenu.json>                  # si le contenu a une « voix » : les images se calent dessus
node rendre.cjs <contenu.json> video               # seulement après validation de la planche
```
Partir d'un exemple : `exemples/`. Règles communes, thèmes, icônes : skill `video-moteur`.

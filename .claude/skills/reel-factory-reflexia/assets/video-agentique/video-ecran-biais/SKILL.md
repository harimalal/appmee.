---
name: video-ecran-biais
description: Modèle vidéo « écran de biais » : un écran d'ordinateur classique filmé de trois quarts, plan fixe, rien d'autre que l'écran dans le cadre, avec de vrais zooms sur les commandes tapées, la transformation en accéléré et les chiffres qui changent, plus des légendes. Style préféré de Hari (26/12/2026) pour montrer une fonctionnalité de Claude ou un fichier qui devient autre chose (Excel en application, document en page, données en tableau de bord).
---

# Modèle « ecran-biais »

## Ce que Hari a demandé, dans l'ordre
Plein écran, comme si on filmait l'écran · de trois quarts, on zoome dessus · écran classique, **aucun bureau visible** · **plan fixe**, l'écran seulement · de vrais zooms pour lire les commandes écrites, voir les changements et la transformation · des légendes.
Refusé : moniteur vertical sur un bureau, photo de décor, caméra qui tremble, fond noir autour de l'écran.

## Déroulé type (40 à 46 s)
Le fichier d'aujourd'hui (zoom sur une cellule) → une seconde du résultat → pourquoi c'est pénible → **la phrase tapée, tenue au moins 2,5 s** → l'accéléré (étapes, écrans qui se dessinent, l'erreur vraie, la réparation) → le résultat utilisé pour de vrai, un changement et ses effets → ce que Claude a trouvé → l'appel.

## `scenes[]` (canevas 1920 × 1500)
Communs : `id`, `etiquette` ou `etiquettes: [[s, texte, "rouge"|"appel"?]]`, `cam: [[s, zoom, x, y, durée?, coupe?]]`. Zoom 1,45 à 2,6. La caméra ne bouge que pendant un zoom. Viser le point utile : il arrive vers le tiers haut, les légendes sont en bas.
| `type` | Montre | Champs |
|---|---|---|
| `xl` | un tableur | `fichier`, `feuilles{nom:{l,large,lignes}}`, `pas[{t,onglet,cel,fx,rouge}]` |
| `claude` | la phrase qui s'écrit | `texte`, `fichier`, `conseil`, `accueil` |
| `accelere` | étapes, chronomètre réel, vrai code, écrans dessinés bloc par bloc | `code[]`, `secondes`, `etapes[[part, texte, "rouge"?]]`, `apercus[{t0,t1,image,blocs,erreur}]` (images étroites 600 × 1420), `fichier_code` (nom affiché au-dessus du code) |
| `app` | vraies captures 1920 × 1404 | `vues[{t,image}]`, `souris[[t,x,y,clic?]]`, `cadres[{r,t,fin,vert}]`, `frappe: [début, fin]` (bruit de clavier pendant qu'une phrase s'écrit) |

## Méthode
1. Fabriquer un fichier inventé réaliste, avec deux défauts ordinaires notés à part.
2. Donner à un **agent neuf** la phrase de l'écran et le fichier. Garder sa durée, ses erreurs, ses trouvailles.
3. Capturer le résultat avec Playwright (`work/captures.cjs`, langue `--lang=fr-FR`) et **mesurer** la position des éléments à encadrer.
4. Le générateur de contenu : `CONTENT/2026-12-26_lot-claude-fonctions/work/contenu43.py`.
5. Planche serrée, corriger les cadrages, voix, vidéo, `controle-reel.sh`.

Commandes, voix, thèmes : skill `video-moteur`.

**Changement de scène = coupe franche.** Jamais de fondu depuis le blanc : même deux images blanches se voient comme un bug (critique du 26/12/2026).

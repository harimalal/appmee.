---
name: video-ecran-demo
description: Modèle vidéo « écran-démo » : un vrai bureau, un écran vertical, et une vraie tâche faite sous nos yeux étape par étape (dossier en vrac, outil ouvert, phrase tapée, travail, résultat, ce qui cloche). À utiliser pour tout cas pratique avec un outil (Claude Code, une IA, un logiciel), un tutoriel, une démonstration réelle.
---

# Modèle « ecran-demo »

## Quand le choisir
Quand le spectateur doit pouvoir **refaire la chose ce soir**. Pas pour une idée ni un classement.

## Ce qu'on reprend des références 02 et 08
Le réalisme du bureau, l'étiquette fixe au-dessus de l'écran, ce qui se construit en accéléré, l'étiquette qui devient l'appel à la fin. **Changé** : écran vertical et textes lisibles sur un téléphone.

## Le contenu : `scenes[]`
Communs : `id`, `etiquette` (28 signes) ou `etiquettes: [[seconde, texte, appel?]]`, `cam: [grossissement ≤ 1.3, 0, x visé, départ]`, `apres`.
| `type` | Montre | Champs |
|---|---|---|
| `apercu` | un document | `nom`, `image`, `tourne`, `redresse` |
| `fichiers` | un dossier | `dossier`, `noms[]`, `total`, `choisi`, `defile`, `coupe`, `coche`, `mention` |
| `appli` | l'onglet à cliquer | `titre`, `note`, `clic` |
| `demande` | **la phrase à recopier**, tapée puis tenue | `texte`, `dossier`, `conseil`, `taille`, `frappe` ([début, fin] pour taper au rythme de la voix) |
| `lecture` | l'IA lit et renomme | `eclairs[]`, `page`, `marques[{r,t,texte}]`, `ancien`, `suite[]`, `suite_t` |
| `dossiers` | le rangement, compteurs | `mois[[nom, nombre]]` |
| `reponse` | la réponse, floutée puis révélée | `titre`, `lignes[]` (chaque ligne peut avoir `t`, seconde d’apparition calée sur la voix), `pas` (écart entre lignes, 220 ; 178 pour quatre lignes lisibles au-dessus des sous-titres), `cache` (seconde) |
| `serie` | ce qui manque dans une suite | `cases[{image}\|{n,texte}]` |
| `page` | un document difficile, relu | `image`, `lisible`, `note`, `note2`, `note_t` |
| `deux` | deux documents comparés | `pages[{nom,image,pose,cible}]`, `zoom_t` |

## Règles
- La démonstration a eu lieu ; les noms et chiffres viennent de son journal, cité dans `sources`.
- `verifier` ne lit pas les textes dans l'écran (décor) : regarder la planche en grand.
- Rien d'important sous y = 1500 (sous-titres).

Exemple : `exemples/factures.json`. Commandes : skill `video-moteur`.

**Changement de scène = coupe franche.** Jamais de fondu depuis le blanc : même deux images blanches se voient comme un bug (critique du 26/12/2026).

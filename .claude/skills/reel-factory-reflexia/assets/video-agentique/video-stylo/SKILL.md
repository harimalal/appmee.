---
name: video-stylo
description: Modèle « au stylo » : des pages écrites à la main, sur feuille froissée ou cahier surligné. Le même contenu sort en carrousel 1080×1350 ou en vidéo qui s'écrit toute seule. À utiliser pour des listes à recopier, des antisèches, des modèles de phrases, des fiches de révision, des questions-réponses, sur n'importe quel sujet.
---

# Modèle « stylo »

## Quand le choisir
Du contenu à garder ou à recopier. **Pas** pour une démonstration.

## Ce que montrent les références
Réf. 05 (feuille froissée, « 50 hooks à voler », 12 pages) et 04 (cahier dense, 20 pages de questions-réponses).

**Pourquoi on reste :** L'écriture manuscrite tranche avec les visuels d'IA. Les `[crochets]` rouges invitent à remplir : on enregistre pour s'en servir.

**Déroulé :** Carrousel : couverture, une page par famille, une page schéma, une page tableau. Vidéo : 3 à 6 s par page, l'encre s'écrit mot à mot.

**Notre touche :** Un seul fichier donne les deux formats : le reel du mardi et le carrousel du jeudi.

## Accroches qui vont avec
- [N] [choses] à recopier
- [N] [phrases] que tu peux voler
- [Sujet] : le cahier complet

Elles viennent des références ou de leur moule. L'agent `expert-hook` les adapte au sujet et en propose trois rivales.

## Le contenu à écrire
`papier` : `feuille` ou `cahier`. `pages[]` :

| `type` | Données | Limite |
|---|---|---|
| `couverture` | `titre`, `surligne`, `note`, `dessins[]` (4 icônes) | titre 20 signes |
| `liste` | `titre`, `points[]`, `debut` (n° de départ), `puces` | 4 à 6 points |
| `schema` | `titre`, `texte`, `noeuds[]`, `retour`, `retenir` | 3 à 5 boîtes |
| `tableau` | `titre`, `colonnes[]`, `lignes[][]` | 2 ou 3 colonnes |

Dans le texte : `[à remplir]` souligné en rouge, `*mot*` surligné en jaune.

Carrousel : `node rendre.cjs <contenu.json> carrousel <dossier>` → `01.png`, `02.png`…

## Règles du modèle
- Les `[crochets]` ne servent qu'à ce que le lecteur doit remplir.
- Ne pas présenter la page comme écrite à la main par une personne précise.

## Commandes
```bash
cd .claude/skills/video-moteur
node rendre.cjs <contenu.json> verifier            # lisibilité, boucle, chiffres sans source : doit dire PASSE
node rendre.cjs <contenu.json> planche --n 12      # planche à montrer à Hari AVANT toute voix ou vidéo
python3 -I voix.py <contenu.json>                  # si le contenu a une « voix » : les images se calent dessus
node rendre.cjs <contenu.json> video               # seulement après validation de la planche
```
Partir d'un exemple : `exemples/`. Règles communes, thèmes, icônes : skill `video-moteur`.

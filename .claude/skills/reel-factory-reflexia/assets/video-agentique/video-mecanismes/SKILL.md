---
name: video-mecanismes
description: Modèle vidéo « mécanismes » : une page de 2 à 6 petites machines ; chacune s'allume, tourne étape par étape, puis rend la main. Sans voix, 10 à 15 s, en boucle. À utiliser pour expliquer comment marchent plusieurs méthodes, règles, garde-fous, formules ou modèles économiques.
---

# Modèle « mecanismes »

## Quand le choisir
Expliquer plusieurs « comment ça marche » comparables. **Pas** pour une liste sans mécanisme.

## Ce que montrent les références
Réf. 10 (15 s) : cinq cartes, une seule allumée à la fois, une phrase de conclusion.

**Pourquoi on reste :** Une seule carte est vivante à la fois : l'œil sait toujours où regarder. La phrase du bas donne la leçon.

**Déroulé :** 0,7 s tout allumé · 2 à 3 s par carte : l'influx passe d'une boîte à l'autre, la légende change · 1,8 s tout rallumé.

**Notre touche :** L'échec est montré : une étape peut être `"ton":"ko"` (rouge, son grave). Le spectateur voit où ça casse.

## Accroches qui vont avec
- [N] façons de [résultat]
- [Sujet] : les [N] garde-fous
- Ce qui se passe quand [situation]

Elles viennent des références ou de leur moule. L'agent `expert-hook` les adapte au sujet et en propose trois rivales.

## Le contenu à écrire
| Champ | Contenu | Limite |
|---|---|---|
| `cartes[]` | `icone`, `titre`, `role`, `schema`, `noeuds[]`, `etapes[]`, `resultat` | 3 ou 4 en une colonne, 6 en deux |
| `schema` | `ligne` (2–4 boîtes), `boucle` (3), `fourche` (4 : A, B, puis C ou D), `controle` (5 : A, B, question, oui, non) | ou positions libres `x`,`y` de 0 à 1 + `liens` |
| `etapes[]` | texte ou `{texte, noeud, ton}` ; `ton` = `ok` / `ko` | 30 signes |
| `en_bref` | la leçon | 38 signes |

## Règles du modèle
- Chaque étape allume une boîte : pas d'étape sans effet visible.
- `resultat` dit ce que le spectateur gagne, pas ce que fait la machine.

## Commandes
```bash
cd .claude/skills/video-moteur
node rendre.cjs <contenu.json> verifier            # lisibilité, boucle, chiffres sans source : doit dire PASSE
node rendre.cjs <contenu.json> planche --n 12      # planche à montrer à Hari AVANT toute voix ou vidéo
python3 -I voix.py <contenu.json>                  # si le contenu a une « voix » : les images se calent dessus
node rendre.cjs <contenu.json> video               # seulement après validation de la planche
```
Partir d'un exemple : `exemples/`. Règles communes, thèmes, icônes : skill `video-moteur`.

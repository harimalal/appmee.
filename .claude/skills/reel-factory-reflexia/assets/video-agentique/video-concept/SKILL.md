---
name: video-concept
description: Modèle vidéo « concept animé » : une silhouette traverse des zones qui éclatent l'une après l'autre jusqu'au but. Muet, très épuré, en boucle. À utiliser pour une idée abstraite, une progression personnelle, un changement d'état d'esprit, des paliers, sur n'importe quel sujet.
---

# Modèle « concept »

## Quand le choisir
Une idée forte en 3 à 5 mots-clés. **Pas** pour enseigner un savoir-faire.

## Ce que montrent les références
Réf. 20 (13 s) : zones de confort, de peur, d'apprentissage… aucune explication, quatre mots.

**Pourquoi on reste :** Chaque zone franchie éclate : on attend la suivante. L'arrivée est récompensée par la seule image lumineuse.

**Déroulé :** 1,75 s par zone · 3 s d'arrivée · 1,5 s où le monde de départ redescend.

**Notre touche :** Un battement (le tracé d'un réflexe) reste derrière la silhouette, et les lettres de chaque zone tombent avec elle.

## Accroches qui vont avec
- Pas de phrase : la première zone est déjà là et la silhouette court
- Le mot de la première zone doit décrire **l'état du spectateur** (« J'espère », « Tout faire seul »)

Elles viennent des références ou de leur moule. L'agent `expert-hook` les adapte au sujet et en propose trois rivales.

## Le contenu à écrire
`zones[]` = `{nom, note, couleur}` : **3 à 5**, 16 signes · `arrivee {nom, note}` · `titre` (option) · `rythme`.

## Règles du modèle
- Les zones suivent un ordre que personne ne discute.
- L'arrivée est concrète (« C'est payé »), pas « le succès ».

## Commandes
```bash
cd .claude/skills/video-moteur
node rendre.cjs <contenu.json> verifier            # lisibilité, boucle, chiffres sans source : doit dire PASSE
node rendre.cjs <contenu.json> planche --n 12      # planche à montrer à Hari AVANT toute voix ou vidéo
python3 -I voix.py <contenu.json>                  # si le contenu a une « voix » : les images se calent dessus
node rendre.cjs <contenu.json> video               # seulement après validation de la planche
```
Partir d'un exemple : `exemples/`. Règles communes, thèmes, icônes : skill `video-moteur`.

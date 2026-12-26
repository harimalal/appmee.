---
name: video-ecran-agents
description: Modèle vidéo « écran filmé » : un vrai bureau photographié, un écran où une équipe d'agents construit un résultat en accéléré, avec curseurs nommés, journal, frise et rendu. À utiliser pour montrer la fabrication d'un contenu, d'un document, d'un site, d'une app ou le travail d'un système agentique.
---

# Modèle « ecran-agents »

## Quand le choisir
Montrer que quelque chose se fabrique. **Pas** pour expliquer une notion.

## Ce que montrent les références
Réf. 02 (29 s, écran de bureau, 20 agents) et 08 (27 s, portable la nuit, 12 agents). L'accroche ne bouge pas de toute la vidéo ; à la fin elle devient l'appel à l'action.

**Pourquoi on reste :** On cherche des yeux ce qui se construit : dix choses bougent, une seule compte (le rendu). Le réalisme du bureau dit « c'est vrai ».

**Déroulé :** 0,9 s l'écran s'allume, les curseurs arrivent · 2 s par écran construit (cadre bleu → contenu) · 3 s résultat, curseurs partis, appel.

**Notre touche :** Le journal et la frise reprennent **les vrais mots du contenu**, pas du faux code.

## Accroches qui vont avec
- [N] agents [font] [résultat]
- J'ai laissé [N] agents [faire] [chose]
- Regarde [outil] [fabriquer] [chose]

Elles viennent des références ou de leur moule. L'agent `expert-hook` les adapte au sujet et en propose trois rivales.

## Le contenu à écrire
| Champ | Contenu | Limite |
|---|---|---|
| `decor` | `bureau-jour`, `portable-nuit`, ou `{image, coins:[[x,y]×4], zoom}` avec une photo de ton bureau | coins dans le sens horaire depuis en haut à gauche, sur une image large de 1080 |
| `format` | `paysage` ou `portrait` (rendu 9:16) | |
| `accroche`, `logos`, `cta.texte` | étiquette au-dessus de l'écran | 2 lignes de 22 signes |
| `agents[]` | noms de métiers | 5 à 12 |
| `plan[]` | consignes réelles, indentées ; `#` = titre | 12 à 24 lignes de 24 signes |
| `creations[]` | `{surtitre, mot, icone\|image, fond, encre}` | 3 à 6 |

## Règles du modèle
- **L'accroche doit être vraie.** « 8 agents montent une vidéo » ne se dit que si 8 agents ont vraiment travaillé. Sinon : « Imagine 8 agents… » ou « Démonstration » à l'écran.
- Quand le résultat existe (vidéo, page, carrousel), mettre ses vraies captures dans `creations[].image`.

## Commandes
```bash
cd .claude/skills/video-moteur
node rendre.cjs <contenu.json> verifier            # lisibilité, boucle, chiffres sans source : doit dire PASSE
node rendre.cjs <contenu.json> planche --n 12      # planche à montrer à Hari AVANT toute voix ou vidéo
python3 -I voix.py <contenu.json>                  # si le contenu a une « voix » : les images se calent dessus
node rendre.cjs <contenu.json> video               # seulement après validation de la planche
```
Partir d'un exemple : `exemples/`. Règles communes, thèmes, icônes : skill `video-moteur`.

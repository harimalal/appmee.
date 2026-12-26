---
name: video-une-page
description: Modèle vidéo « tout sur une page » : un arbre complet déjà visible, un surligneur l'allume ligne par ligne. Muet, 10 à 15 s, en boucle, fait pour être enregistré. À utiliser pour résumer un sujet entier, un pense-bête, une carte mentale, un vocabulaire, sur n'importe quel thème.
---

# Modèle « une-page »

## Quand le choisir
Résumer un domaine en 5 ou 6 familles. **Pas** pour une suite d'étapes (→ feuille-de-route) ni un mécanisme (→ mecanismes).

## Ce que montrent les références
Réf. 03 (14 s) : aucune voix, musique rythmée, fond papier, une seule couleur.

**Pourquoi on reste :** L'œil suit le surligneur ; la page entière est visible dès l'image 0, donc on sait ce qu'on gagne. La fin rejoint le début sans coupure.

**Déroulé :** 0,4 s par ligne, famille par famille · 2,4 s page complète + « enregistre » · fondu vers l'état de départ.

**Notre touche :** L'influx part du centre et frappe chaque famille : c'est lui qui déclenche le surligneur.

## Accroches qui vont avec
- Tout [sujet] sur une page
- [Sujet], résumé en 14 secondes
- La page que [métier] devrait avoir au mur

Elles viennent des références ou de leur moule. L'agent `expert-hook` les adapte au sujet et en propose trois rivales.

## Le contenu à écrire
| Champ | Contenu | Limite |
|---|---|---|
| `titre` | `[mot]` = mot encadré | 26 signes |
| `racine` | `{icone}` ou `{texte}` | 6 signes |
| `sections[]` | `titre` (1 mot ou 2), `points[]` | **5 à 6 familles**, 2 à 5 points de 24 signes, **26 lignes au total** |
| `rythme` | secondes par ligne | 0.44 par défaut |
| `cta.texte` | | 28 signes |

## Règles du modèle
- Les familles ne se recouvrent pas ; à elles toutes, elles couvrent le sujet.
- Des mots concrets, pas des catégories de manuel.
- Une seule couleur d'accent.

## Commandes
```bash
cd .claude/skills/video-moteur
node rendre.cjs <contenu.json> verifier            # lisibilité, boucle, chiffres sans source : doit dire PASSE
node rendre.cjs <contenu.json> planche --n 12      # planche à montrer à Hari AVANT toute voix ou vidéo
python3 -I voix.py <contenu.json>                  # si le contenu a une « voix » : les images se calent dessus
node rendre.cjs <contenu.json> video               # seulement après validation de la planche
```
Partir d'un exemple : `exemples/`. Règles communes, thèmes, icônes : skill `video-moteur`.

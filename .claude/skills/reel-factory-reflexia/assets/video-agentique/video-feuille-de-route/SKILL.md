---
name: video-feuille-de-route
description: Modèle vidéo « feuille de route » : le sommaire complet apparaît d'un coup, puis chaque étape se remplit en rafale avant le retour au sommaire et l'appel à l'action. À utiliser pour une méthode, un parcours, un plan d'action, un apprentissage, un système en 4 à 8 étapes, sur n'importe quel sujet (« comment je ferais X si je repartais de zéro »).
---

# Modèle « feuille-de-route »

## Quand le choisir
Une progression : méthode, parcours, plan d'action, checklist longue. **Pas** pour comparer des options ni raconter une histoire.

## Ce que montrent les références
Réf. 01 (34 s) et 22 (30 s), même auteur : la formule est répétée, donc rentable pour lui. Voix très courte, une phrase par étape.

**Pourquoi on reste :** On reste pour voir la liste se compléter. La densité donne envie d'enregistrer : personne ne peut tout lire.

**Déroulé :** 0–3 s sommaire entier (déjà en mouvement à l'image 0) · 2 à 3 s par étape : pastille qui avance, titre, points en rafale, livrable · 4 s retour au sommaire + carte d'appel.

**Notre touche :** Une impulsion (« l'influx ») descend le rail et allume chaque ligne : on suit un signal, pas une liste. Le **livrable** de chaque étape (« à faire ce soir ») n'existe pas dans la référence.

## Accroches qui vont avec
- Comment j'apprendrais [sujet] si je repartais de zéro
- [Objectif] en [N] étapes, sans [obstacle]
- Les [N] étapes que [métier] saute

Elles viennent des références ou de leur moule. L'agent `expert-hook` les adapte au sujet et en propose trois rivales.

## Le contenu à écrire
| Champ | Contenu | Limite |
|---|---|---|
| `titre` | 2 lignes, `\|` pour couper | 24 signes par ligne |
| `sous_titre` | ce que ça demande ou promet, vérifiable | 45 signes |
| `etapes[]` | `icone`, `role` (verbe court), `titre`, `points[]`, `livrable`, `quand`, `duree` | **4 à 8 étapes**, 3 à 7 points de 28 signes |
| `points[]` | texte, ou `{icone, texte}` ; un logo connu s'affiche en vrai | |
| `cta` | `{icone, haut, texte}` | 26 signes |
Si toutes les étapes ont `duree` (nombre), une frise de durée s'affiche. Voix : `ouverture`, `e1`…`eN`, `fin`.

## Règles du modèle
- Le `role` et le `titre` ne disent pas la même chose : « Donne-lui ta matière » / « Réunir tes exemples ».
- Aucune étape de remplissage : si on peut l'enlever sans perdre le fil, on l'enlève.
- Une durée annoncée (« en 34 semaines ») doit être sourcée ou venir de l'expérience réelle de Hari.

## Commandes
```bash
cd .claude/skills/video-moteur
node rendre.cjs <contenu.json> verifier            # lisibilité, boucle, chiffres sans source : doit dire PASSE
node rendre.cjs <contenu.json> planche --n 12      # planche à montrer à Hari AVANT toute voix ou vidéo
python3 -I voix.py <contenu.json>                  # si le contenu a une « voix » : les images se calent dessus
node rendre.cjs <contenu.json> video               # seulement après validation de la planche
```
Partir d'un exemple : `exemples/`. Règles communes, thèmes, icônes : skill `video-moteur`.

---
name: video-schema-vivant
description: Modèle vidéo « schéma vivant » : un schéma complet lisible dès la première image, où des cas concrets circulent sans fin. Boucle parfaite de 8 s, sans voix. Deux formes : « rails » (un processus et ses relais) et « arbre » (une carte d'outils ou de notions). À utiliser pour un processus, une organisation, une carte d'outils, sur n'importe quel sujet.
---

# Modèle « schema-vivant »

## Quand le choisir
Montrer comment les choses s'enchaînent (rails) ou s'organisent (arbre). **Pas** pour convaincre ou raconter.

## Ce que montrent les références
Réf. 07 (rails, 8 s) et 21 (arbre, 8 s) : ni voix ni texte ajouté, juste une boucle.

**Pourquoi on reste :** 8 s ne suffisent pas à tout lire : on regarde deux fois, ou on enregistre. Le mouvement est permanent mais ne gêne jamais la lecture.

**Déroulé :** Tout est affiché à 0 s. Le mouvement est périodique : la dernière image est la première.

**Notre touche :** Les bulles ne portent pas des mots techniques mais **un vrai cas** qui avance (« devis cuisine » → « budget absent » → « brouillon prêt »).

## Accroches qui vont avec
- [N] [choses] pour [résultat]
- Le trajet d'une [chose]
- [Sujet] : la carte complète

Elles viennent des références ou de leur moule. L'agent `expert-hook` les adapte au sujet et en propose trois rivales.

## Le contenu à écrire
**Rails** : `surtitre`, `titre` (24 signes), `sous_titre`, `moyeu` (icône), `lignes[]` = `{icone, titre, cases[], exemple[]}`. 3 à 6 lignes, 3 à 5 cases de 16 signes. `exemple` : **un mot par case, dans l'ordre**. `panneau` (option) = 2 ou 3 mécanismes comparés, formes `file`, `etoile`, `equipe`.

**Arbre** (`"forme":"arbre"`) : `racine {icone, texte}`, `branches[]` → `rameaux[]` → `feuilles[] {icone, nom, note}`. 2 à 4 branches, **16 feuilles au plus**, notes de 22 signes.

## Règles du modèle
- Si on doit couper un mot, c'est qu'il y a trop de cases.
- Un logo n'apparaît que si l'outil fait vraiment ce que dit la note.

## Commandes
```bash
cd .claude/skills/video-moteur
node rendre.cjs <contenu.json> verifier            # lisibilité, boucle, chiffres sans source : doit dire PASSE
node rendre.cjs <contenu.json> planche --n 12      # planche à montrer à Hari AVANT toute voix ou vidéo
python3 -I voix.py <contenu.json>                  # si le contenu a une « voix » : les images se calent dessus
node rendre.cjs <contenu.json> video               # seulement après validation de la planche
```
Partir d'un exemple : `exemples/`. Règles communes, thèmes, icônes : skill `video-moteur`.

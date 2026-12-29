---
name: playbook-classique
description: Le format de playbook validé par Hari (page en sections + slides). À utiliser dès que Hari demande un playbook qui raconte comment quelque chose a été construit.
---

# Playbook classique (validé par Hari le 29/12/2026)

Statut : valide. Le playbook tiré d'une vidéo YouTube reste le skill `video-playbook`.

## Gabarits
Dans le dépôt `appmee.`, dossier `PLAYBOOK/2026-12-content-factory/` :
`gabarit-page.html`, `gabarit-slides.html`, et l'exemple de générateur `slides.py`.

## La page (`index.html`)
Reprendre les styles et le script de `gabarit-page.html` sans les changer (mêmes couleurs, pas de variante).
Ordre : sur-titre, titre avec le résultat surligné, accroche, barre de sections avec « Voir les slides »,
4 chiffres clés, la chaîne (étapes + réflexes), une carte par version ou étape (consigne mot pour mot,
mots importants surlignés, écrans avant et après à agrandir, « Règle »), côte à côte, le raté,
les mots qui ont compté, « À copier » (consigne réutilisable avec crochets), sources.

## Les slides (`slides.html`)
Moteur de `gabarit-slides.html` tel quel. Une idée par diapo, une question qui relance en bas,
les écrans dans la diapo, clôture par une seule action et « Prochain épisode ».

## Livraison
- Fichiers dans `PLAYBOOK/AAAA-MM-slug/`, avec `SCRIPT_VIDEO.md` (titre, voix off, relance par diapo).
- Vraies captures de chaque version ; vérifier que chaque image montre bien la version annoncée.
- Tester à 390 px et 1280 px, puis mettre en artefact privé et ajouter le livrable au cockpit.

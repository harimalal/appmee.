---
name: reprise-livrable
description: Créer, tenir à jour et recharger la fiche de reprise d'un livrable long (génération de vidéos, site, kit de contenus, dossier, app) dans le dépôt du projet, pour qu'on puisse changer de session, compacter ou faire /clear sans perdre les décisions validées, les paramètres, l'avancement et les prochaines étapes. À invoquer au début d'un livrable long, après chaque validation de Hari (voix, format, style, modèle, durée, choix d'outil), après chaque échec instructif, en fin de session, et quand Hari dit "reprends", "fiche de reprise", "où on en est", "je change de session". La fiche choisit aussi automatiquement les skills et connecteurs nécessaires.
---

# Fiche de reprise d'un livrable

Une fiche = un livrable = un fichier `reprise/<slug-du-livrable>.md` dans le dépôt du projet concerné (modèle : `templates/fiche.md`).
Elle est la **mémoire du livrable** : l'historique de conversation peut disparaître, la fiche non. Si une mission MAESTRO existe déjà (`missions/…/etat.md`), la fiche n'y fait que renvoyer, sans recopier.

## Quand agir (sans qu'on le demande)
- **Début d'un livrable long** : créer la fiche (copier le modèle, renseigner l'en-tête, choisir les skills, lister les décisions déjà connues).
- **Chaque validation de Hari** (voix, format, style, modèle, durée, outil) : ajouter la ligne dans « Décisions validées » avec la date. Ne pas attendre la fin.
- **Chaque échec instructif** : une ligne dans « Ce qui a échoué et pourquoi » (cause, pas seulement le symptôme).
- **Fin d'étape ou de session** : mettre à jour « Avancement » et « Prochaines étapes », puis `git add reprise/ && git commit && git push` sur la branche de la session. Le conteneur est éphémère : ce qui n'est pas poussé est perdu.
- **Reprise** (nouvelle session, après `/compact` ou `/clear`) : lire **uniquement** la fiche, charger **uniquement** les skills listés, annoncer en 3 lignes l'état et la prochaine action, puis continuer. Ne pas relire l'historique, ne pas redemander ce qui est dans « Décisions validées ».

## Choisir les skills automatiquement
1. Lire le registre du cockpit si l'outil D1 est disponible : `SELECT id,name,scope,location,when_to_use,keywords,status FROM skills` (une seule requête). Sinon, lire les descriptions des `.claude/skills/*/SKILL.md` du dépôt et la liste des skills disponibles de la session.
2. Rapprocher le livrable (type, format, sujet) des `keywords` / `when_to_use` / descriptions. Retenir le **minimum utile** (en général 1 à 4), pas tous ceux qui pourraient servir.
3. Pour chaque skill retenu, noter : nom, pourquoi, `valide` ou `draft`. Un skill `draft` se signale à Hari avant de s'y fier (règle `CLAUDE-general.md`).
4. Noter aussi les **connecteurs / outils** réellement nécessaires (ex. ElevenLabs, Picsart, Cloudflare D1). À la reprise, seuls ceux-là sont à activer : cela évite de charger des centaines de définitions d'outils pour rien.
5. Réévaluer la liste quand le livrable change de phase (ex. script → voix → montage).
6. Aucun skill adapté : le dire dans la fiche et proposer d'en créer un, sans improviser un process non validé.

## Règles d'écriture
- **80 lignes maximum.** Une ligne par décision ou par fait. Détail long → fichier lié, pas dans la fiche.
- **Chaque décision porte sa date** et dit si elle est **validée par Hari** ou **proposée**. Seules les validées sont figées.
- **Aucun secret** (clés, tokens, mots de passe). Citer le nom de la variable ou du secret, jamais sa valeur.
- Valeurs précises plutôt que vagues : « voix Zubenelgenubi, −14 LUFS, 83,5 s », pas « voix OK ».
- Pas de PR sans demande explicite de Hari (règle du dépôt) : commit et push de la branche seulement.
- Après un livrable terminé : cockpit à jour (skill `cockpit`) et fiche passée en `statut: livré`.

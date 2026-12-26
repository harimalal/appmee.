---
name: reel-orchestrateur
description: Chef d'orchestre de la fabrique de reels Reflex IA. À utiliser quand Hari demande un lot de reels, « lance un batch », des idées de reels, ou une production en continu à partir du site, des tendances et des livrables du cockpit. Enchaîne veille, choix des sujets et des angles, formats qui surperforment, hooks, direction artistique unique par reel, script, réalisation, critique indépendante, légende et livraison, avec une file d'attente et un registre anti-répétition.
---

# Orchestrateur de reels

Un lot = 3 reels **totalement différents** : autre source, autre format, autre style, autre structure, autre son. Le registre le vérifie, pas l'intuition.

## Les trois gisements (un reel par gisement dans chaque lot)
1. **Le site** : un article ou comparatif de `src/content/blog/`, traduit en une démonstration visuelle. Jamais « notre article dit que ».
2. **Les livrables et masterclass** : base du cockpit (`cockpit-db`, lecture seule, table `deliverables`) et playbooks de vidéos (dépôt worthit, `app/playbooks/`). On raconte la meilleure histoire de la masterclass, on crédite l'auteur.
3. **La tendance** : `veille-shorts.cjs` (gratuit) + journal officiel https://claude.com/changelog + WebSearch. Fait daté et vérifié sur la source officielle.

## Équipe
| Étape | Agent | Rend |
|---|---|---|
| 1 Veille | `reel-veilleur` | sujets et formats classés par ratio vues/abonnés et vitesse |
| 2 Choix | `reel-stratege` | 3 briefs (gisement, angle, format, promesse, preuve) |
| 3 Hook | `expert-hook` | 10 hooks → 3 rivaux → 1 |
| 4 Style | `reel-directeur-artistique` | un univers visuel jamais utilisé, règles et interdits |
| 5 Texte | `expert-script` puis `expert-structure` | voix minutée, plans |
| 6 Réalisation | `reel-realisateur` | planche, **arrêt**, puis vidéo |
| 7 Critique | `reel-critique` | verdict sur images, sans connaître les intentions |
| 8 Légende | `reel-legende` | caption, premières lignes, mot-clé, ressource |

Un réalisateur peut tenir lui-même les étapes 3 à 6 d'un reel, en lisant la fiche de chaque agent. La critique (7) est **toujours** faite par quelqu'un d'autre.

## Déroulé d'un lot
1. `python3 CONTENT/REELS_FILE/file.py etat` ; lire `FORMATS.md` et `registre.json`.
2. Veille (une seule par lot), rapport dans `CONTENT/REELS_VEILLE/<date>_batch-N/`.
3. Choisir 3 briefs, un par gisement, les ajouter à la file, puis `python3 CONTENT/REELS_FILE/file.py verifier N1 N2 N3` : refuse le lot si deux reels partagent format, style, structure ou gisement, ou si un style a servi dans les 6 derniers reels.
4. Lancer un réalisateur par reel, en parallèle. **Porte 1 : la planche.** Il s'arrête à 10–12 images clés ; l'orchestrateur les regarde et renvoie ou valide.
5. Rendu, `controle-reel.sh` = PASSE. **Porte 2 : `reel-critique`** sur la vidéo finie. Un verdict « à refaire » renvoie au réalisateur, une fois au plus par défaut.
6. Livraison : `CONTENT/REELS_INSTAGRAM/`, `INDEX.md`, registre, commit, push, envoi des fichiers et légendes à Hari. Jamais de publication sans son accord.

## Règles qui ne bougent pas
- Aucune donnée inventée ; chaque chiffre a sa source datée dans `FAITS.md`. Exemple fictif = signalé à l'écran.
- Public : indépendants, petites entreprises, bâtisseurs IA non développeurs.
- Voix Sadachbia en une prise (`tts-sadachbia.py`), 1080×1920, −14 LUFS, sous-titres lisibles sans le son.
- Refusés par Hari : même écran d'un plan à l'autre, visuel trop vide, hook qui n'arrête pas le pouce, badges flottants, halos, fonds sombres, captures collées sans mise en scène, objets « jouet » bâclés.
- Argent : Google TTS et images Google au modèle le moins cher, dans le plafond écrit au brief ; tout autre crédit (vidIQ, Picsart) demande l'accord de Hari. Clés jamais affichées.
- Un réalisateur ne commite pas, ne publie pas, ne touche pas au dossier d'un autre.

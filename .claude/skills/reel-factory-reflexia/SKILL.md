---
name: reel-factory-reflexia
description: Fabrique les reels verticaux 9:16 de Reflex IA (Instagram, TikTok, Shorts) de A à Z avec les règles actuelles de Hari : hook visuel dans la première seconde (couverture 0,7–1 s, texte-hook, grand zoom collé à la phrase), structure choisie dans des tiroirs (liste, problème-solution, avant/après, tutoriel, mythe/vérité, démo Claude, système IA = skills + workflow, hook-problème-solution-surprise-CTA), voix Sadachbia en une prise, plan large calme avec mise en avant de ce qui est dit, interfaces à onglets et curseur pixel jaune, rendu HTML local par Chromium, contrôle qualité automatique. Sert aussi à la veille (Shorts, Instagram, TikTok) et à l'analyse d'un reel à partir d'un lien Instagram ou TikTok (images, audio, transcript). Utilise-le dès que Hari veut un reel, un hook, un script, refaire un reel, analyser un reel concurrent ou inspirant, ou chercher des sujets tendance, même sans nommer le format. Remplace le skill reel-histoire (ancien contenu en historique).
---

# Reel Factory Reflexia

`<skill>` = dossier de ce skill. Détail des règles : `references/regles-v7.md`. Pour tout travail **terminé et documenté** ; aucune donnée inventée.

Contexte : les premiers reels ont fait 500–1000 vues avec une rétention très mauvaise (swipe à 3–5 s). Tout ce skill est donc organisé autour du **hook** et de la **rétention**.

## Niveau d'exigence (référence n°26, à lire en premier)
Le reel n°26 (tier list agents de code, 43 s) a été jugé « exceptionnel, exactement ce que je cherchais » par Hari. Il fixe le **niveau de perfectionnisme**, pas le format : planche itérée et validée avant la voix, hook direct + boucle ouverte avant 5 s, une relance toutes les 6–8 s, jamais deux fois la même mise en scène, animations physiques (jeter, rebondir, compter, écrire) avec un son par geste, payoff en situations concrètes, CTA distinct, zéro fait à source unique, planche de la vraie vidéo relue. Détail et checklist : `references/niveau-exigence-n26.md` ; fichiers : `assets/reference-n26-tier-list/`.

## Niveau de rendu de référence (n°31 v5, n°32 v3, n°33 v4, 24/12)
Validé « excellent » par Hari. C'est une **palette de procédés**, pas un format imposé : on choisit ce qui sert le sujet. Le niveau de soin, lui, est toujours exigé.
- **Script** : hook ≤ 2 s avec visuel en mouvement dès 0 s, analogie simple juste après (GPS, smartphone), phrases courtes reliées par des liaisons brèves (« Mais encore. », « Encore mieux. ») ; l'écran montre, la voix liste ; CTA « Commente [MOT] » avec une ressource réelle à envoyer.
- **Interfaces** : claude.ai et Claude Code hyper-réalistes, logos et connecteurs DANS l'interface (lignes d'outil cochées, panneau Connecteurs), jamais en badges flottants, rien d'incliné.
- **Visuels illustrés** : flat premium (aplats, traits de 2 px, icônes linéaires d'une même famille, palette restreinte, chiffre clé en grand), sans emojis, orbes 3D ni halos.
- **Transitions** : un raccord de mouvement par plan, aucun plan de moins d'une seconde.
- **Couvertures** : typographie en grand, 3D three.js (`assets/v7-commun/couv3d/`, badges blancs) ou grille des visuels ; image IA seulement avec accord, modèle le moins cher.

Détail, rejets de Hari et sources : `references/niveau-rendu-n31-n33.md` ; scènes : `assets/reference-n31-n33/`.

## Vidéos à la volée sur une thématique (26/12)
Dix modèles paramétrables, un moteur commun, une porte d'entrée : `assets/video-agentique/video-agentique/SKILL.md` (copier les dossiers `assets/video-agentique/video-*` dans `.claude/skills/` du projet). On change le sujet dans un fichier de contenu, jamais le code. Planche validée par Hari avant toute vidéo.

**Les 7 styles animés gardés par Hari (30/12/2026)** : `assets/video-agentique/video-styles/SKILL.md` (typographie, petits écrans, boucle, collage, dessin, verre, données : table de choix, moteur, un film complet par style). À copier avec `video-libre`, `video-moteur` et `presentateur-reflexia`.

**Texte parlé** : `assets/script-ami/SKILL.md` (copier le dossier dans `.claude/skills/`). Comme à un ami, compréhensible les yeux fermés, chaque plan raconté, structure de rétention ; dix scripts de référence et un contrôle automatique.

## Hooks et rétention 2026 (à lire avant tout hook)
`assets/v7-commun/HOOKS_RETENTION_2026.md` : preuves triées par force, 12 hooks et 5 scripts reproductibles sur n'importe quel sujet, contrôle en 6 questions. Prime sur les autres fichiers en cas de désaccord.

## Orchestrateur de lots (26/12)
Demande de plusieurs reels, « lance un batch », ou idées en continu : suivre `references/orchestrateur/ORCHESTRATEUR.md`. Un lot = 3 reels qui diffèrent par la source (site, livrable ou masterclass, tendance), le format, le style, la structure et le son ; `file.py verifier` refuse le lot sinon. Fiches des 6 rôles dans `references/orchestrateur/agents/`, formats qui surperforment avec leur preuve dans `FORMATS.md`, consignes à donner à chaque réalisateur dans `BRIEF_COMMUN.md`. Deux portes : la planche avant tout rendu, un critique indépendant après.

## Protocole experts (obligatoire avant toute image ou vidéo)
1. **Skill `assets/hook-patterns/SKILL.md` (à charger d'abord : méthode en 6 étapes, arbre de choix, règles dures « tu avant je », chiffre exact, boucle finale ; `references/etudes-et-sources.md` = ce qui est vérifié ou non)** puis `agents/expert-hook.md` : 10 hooks à 3 couches (verbal ≤ 2,5 s / texte écran / visuel), formules H1–H59, ≥ 6 familles dont ≥ 5 hooks « tu », notés → 3 ouvertures rivales. 2. Hari choisit. 3. `agents/expert-script.md` : script minuté, relance toutes les 6–8 s, boucle finale (dernière phrase ↔ 1re). 4. `agents/expert-structure.md` : plans, mise en scène différente par bloc, ouverture et fermeture en miroir. 5. Planche → validation de Hari. 6. Seulement alors voix et rendu. Détail : `assets/v7-commun/PROTOCOLE_EXPERTS.md` (copier `agents/` dans `.claude/agents/` et `assets/hook-patterns/` dans `.claude/skills/hook-patterns/` du projet pour les invoquer).

7. Étape 7 : test de rétention GRATUIT avec le skill `viewer-sim` (des sous-agents Claude jouent les viewers : 20 pour un test rapide, 40 par version pour un A/B). La simulation payante via Google (`simulation-viewers/simuler-reel.sh`) est désactivée à la demande de Hari : elle n'est possible qu'avec `ALLOW_GOOGLE_PAID=1` et son accord explicite. DA prioritaire : `assets/v7-commun/DA_INTERFACE_ZOOM.md`.

## Légende et couverture (obligatoires à chaque reel)
Légende courte (1re phrase = hook, 3 premières lignes au choix) et couverture colorée jamais noire avec une phrase et une illustration simple, 3–4 options sur une planche. Détail : `assets/v7-commun/LEGENDE_ET_COUVERTURE.md`.

## Mode remix (21/12)
Hari envoie des reels Instagram : on garde la mécanique (structure, rythme, mouvements), on refait tout dans la charte Reflex IA, avec nos faits vérifiés et notre voix. Détail : `assets/v7-commun/MODE_REMIX.md`.

## Les verrous (jamais cassés)
1. **Aucune donnée inventée** : chaque nombre vient d'une source écrite dans `SCRIPT.md` ; limites notées ; « objectif » n'est jamais écrit comme un « résultat ».
2. **Pas de publication sans validation explicite** de Hari. Un message automatique (hook, notification) n'est pas un accord, ni pour produire, ni pour commiter, ni pour pousser.
3. **Clés jamais affichées ni écrites** (`GOOGLE_API_KEY` lue dans l'environnement).
4. **Pas de contournement** : jamais de mur de connexion forcé, de cookies ni d'identifiants demandés.
5. **Qualité vérifiée avant livraison** : `controle-reel.sh` = PASSE et planche d'images relue.

## Avant d'écrire : demander le format
Avant chaque veille ou lot de reels, poser la question à Hari (plateformes, durée, niche, nombre d'idées, sortie attendue). Hari préfère le mode direct : texte + hook proposés, puis production complète et correction sur la 1re version ; le **hook** (3 variantes, avec la recommandée) et une **planche d'images clés** sont validés avant toute voix ou vidéo (méthode du n°26).

## Écrire le script (`SCRIPT.md`)
- Lire `assets/v7-commun/HOOKS_ET_STRUCTURES.md` : 12 tiroirs de hooks (H1–H12) et 9 structures (S1–S9), choix selon le sujet.
- Contenu du fichier : 3 variantes de hook (mot pour mot), structure choisie, minutage, sources de chaque nombre, limites.
- Hook : 1re phrase ≤ 2,5 s, question ou promesse précise, ni salutation ni annonce ; texte-hook à l'écran dès la première image.
- Payoff avant 60 % de la durée, la fin est le meilleur moment, CTA court avec mot-clé. Durée selon le contenu (les reels plus courts gardent plus de monde).
- Reels « système IA » : de quels skills il est composé (nom réel du fichier) et le workflow (étapes, qui fait quoi).
- Hari fournit parfois un texte dicté : le reformuler, garder ses faits, marquer ses affirmations non vérifiées.

## Produire (chaîne)
1. Faits et captures réelles (Playwright, 1280 × 2400, `fr-FR`) ; `assets/capture-pages.cjs`, `assets/capture-elements.cjs`.
2. Voix : `assets/v7-commun/tts-sadachbia.py` (Sadachbia, `gemini-3.8-flash-tts`, une prise, `style` enjoué, coupe + vérification par transcription). Jamais d'autre voix sans demander. Pas de ralenti.
3. Plan : `plan.py` (1 phrase = 1 plan, fragments < 0,12 s fusionnés) → `layers.cjs` → `assemble.cjs` → `events.cjs` → `qa.cjs` → `standard.cjs` → `synth.cjs` → `render.cjs` sous `flock /tmp/render.lock` → `mix-v8.py` (anti-clic). Modèle de dossier : `assets/modele/`.
4. Ouverture : couverture 0,7–1 s (vraie image assombrie et floutée + texte-hook + pastille N°X, zone sûre y 300 → 1620) puis hook immédiat avec grand zoom collé à la phrase.
5. Image : plan large, 1–2 grands mouvements hors hook, un changement toutes les 3–5 s, mise en avant de ce qui est dit (halo, flèche, souris) ; fond pleine page à ronds flous ; pas de « Reflex IA » en scène ; pastille jaune N°X ; sous-titres karaoké inchangés (bas, une ligne, mot dit surligné).
6. Interfaces : fenêtres très grandes à onglets, curseur pixel-art jaune (`camera.js`, `makePixelCursor`), commande tapée à Claude puis résultat construit en direct, aucun disclaimer à l'écran.
7. Nettoyer les frames de `/tmp` après le rendu (disque limité).

## Contrôler et livrer
- `assets/v7-commun/controle-reel.sh <mp4>` = PASSE (1080×1920, ≤ 90 s, −14 ±0,5 LUFS, pas de gel, pas de chute brutale via `chute.py`).
- Planche : 0 / 0,5 / 1 / 1,5 / 2 / 3 s puis toutes les 3 s ; hook visible et en mouvement avant 1,5 s.
- Livraison : `reel-instagram-reflexia-N.mp4` + `couverture-reel-instagram-reflexia-N.png` dans `CONTENT/REELS_INSTAGRAM/`, ligne dans `INDEX.md`, fichiers envoyés à Hari directement (les liens GitHub ne s'ouvrent pas chez lui). Légende : première ligne courte qui arrête le scroll, CTA, 5 hashtags.

## Analyser un reel (lien ou fichier)
1. Lien Instagram : le lien « share » est refusé par vidIQ ; obtenir l'adresse complète `https://www.instagram.com/reel/<id>/` (ou la demander à Hari).
2. `vidiq_video_upload` (0 crédit ; seulement pour une vidéo que Hari a le droit d'utiliser) → télécharger `videoUrl`.
3. `assets/v7-commun/analyse-video.sh <fichier>` : images toutes les 3 s, plans, 3 premières secondes à 0,5 s, audio, transcript horodaté.
4. Relire la planche et le transcript, puis rendre : hook (0–3 s), format, rythme, structure (S1–S9), CTA, ce qu'on reprend, ce qu'on évite. Aucune copie d'images, de texte ni de voix. Si une nouvelle structure apparaît, l'ajouter à `HOOKS_ET_STRUCTURES.md`.
5. Si l'accès échoue : `vidiq_watch_shortform_content` (10 crédits, accord de Hari) ou fichier envoyé par Hari. Ne pas forcer l'accès.

## Veille
`assets/v7-commun/veille-shorts.cjs` (YouTube Shorts, Playwright) et `assets/v7-commun/VEILLE_SHORTS.md` ; niche de Hari : IA, Claude Code, automatisation simple. Rapport + idées de reels (accroche, format, faits à sourcer chez nous), sans chiffre inventé.

## Où trouver quoi
| Besoin | Fichier |
|---|---|
| **Niveau de rendu (n°31–33)** | `references/niveau-rendu-n31-n33.md`, `assets/reference-n31-n33/`, `assets/v7-commun/couv3d/`, `couv-shot.cjs`, `couv-planche.py` |
| **Niveau d'exigence (n°26)** | `references/niveau-exigence-n26.md`, `assets/reference-n26-tier-list/` |
| Règles v7 détaillées | `references/regles-v7.md` |
| Hooks et structures (tiroirs) | `assets/v7-commun/HOOKS_ET_STRUCTURES.md` |
| Style caméra, voix, interfaces | `assets/v7-commun/STYLE_CAMERA.md`, `camera.js` |
| Scripts : voix, mix, contrôle, analyse, veille | `assets/v7-commun/` |
| Références v7 (swipe 3 s ; carrousels : version courte et « principe » ; Carousel Factory : idem) | `assets/reference-v7-*/` (SCRIPT.md, story.json, scènes, cover.html, plan.py, tts.py ; pas de médias) |
| Récit, source → storyline, motifs, production | `references/recit.md`, `source-vers-storyline.md`, `motifs-et-charte.md`, `production.md` |
| Modèle de dossier (outils, gabarit) | `assets/modele/` |
| Brief modèle et exemples | `assets/brief-modele.md`, `assets/exemple-brief-*.md` |
| **Historique** : ancien skill, références 1 à 19 (`assets/reference-*` sans `v7`) | `references/historique-skill-reel-histoire.md` |

## Historique (marqué dépassé, gardé pour référence)
Ouverture longue avec logo, voix Charon puis Zubenelgenubi, ralenti ×1,25, « jamais de code ni de terminal », « captures ≥ 60 % », cases de match anciennes, bandeau permanent : voir `references/historique-skill-reel-histoire.md`. Les formats « match » (logos + cases + classement) restent valides comme format, avec les règles v7 pour le hook, la voix et la caméra.

Ce skill ne fait pas : écouter le son, voir l'app Instagram, publier, commiter sans demande, générer des vidéos ; les images IA ne servent qu'en option, avec l'accord de Hari (tout le reste est calculé en HTML/SVG/three.js).

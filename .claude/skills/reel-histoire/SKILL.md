---
name: reel-histoire
description: Transforme n'importe quel travail terminé et documenté (correction SEO ou technique, automatisation, test d'outils, construction d'un système, migration, audit — à partir d'un artefact, d'un playbook, d'un journal de session ou d'une PR) en reel vertical 9:16 qui RACONTE une histoire à un public non expert, suivant le schéma problème → situation → solution → process → résultat. AVANT toute production, présente à l'utilisateur la couverture (image rendue), l'angle, le hook (3 variantes), la situation, les chiffres sourcés et les limites, et attend son accord. Ensuite, voix Google (Gemini TTS), motion design 100 % local en HTML rendu par Chromium, bruitages synthétisés, légendes synchronisées, contrôles automatiques (nombres autorisés, zones sûres, transcription inverse, volume), livraison MP4 + couverture. Utilise ce skill dès que l'utilisateur veut « un reel à partir de ce travail », « raconter ce qu'on a fait en vidéo », « une vidéo avant/après avec une histoire », « un reel Instagram/TikTok/Shorts de ce projet », « la couverture, l'angle et le hook avant de lancer », ou critique un montage de chiffres qu'on ne comprend pas — même sans nommer le format. Complément de studio-lancement-app (qui montre une application) — celui-ci raconte un TRAVAIL réalisé.
---

# Reel « histoire » — raconter un travail terminé

Dans ce document, `<skill>` désigne le dossier de ce skill. Né du reel « SEO d'indexation avec Claude Code » (novembre 2026, projet Reflex IA), complété par « Tri Watch Later » puis « Créer des carrousels automatiquement » « 64 articles de blog en deux mois » et « 28 comparatifs d'outils IA » : la première version, un montage de chiffres, était belle et incompréhensible (« on ne sait pas de quoi on parle »). Ce skill impose l'inverse : **partir de la situation du spectateur, expliquer la notion qu'il ne connaît pas, raconter ce qui s'est passé, puis seulement la méthode et les chiffres**, avec une voix qui porte le récit et des visuels qui l'illustrent.

Pour tout travail **terminé et documenté**. Pas pour un travail non terminé ni non mesuré : on ne raconte pas un résultat qui n'existe pas.

Trois verrous tiennent l'ensemble :
- **La porte de validation** : couverture, angle, hook et situation sont montrés et validés **avant** toute dépense ou production.
- **Aucune donnée inventée** : chaque nombre vient d'une fiche de faits sourcée ; « objectif » n'est jamais écrit comme un « résultat » ; aucun gain non mesuré.
- **Tout est calculé, rien n'est généré** : pas d'image ni de vidéo générée ; chaque scène est une page HTML qui redessine l'état exact à l'instant `t`, rendue image par image puis encodée avec ffmpeg. Un retour se corrige à l'image près et tout se rejoue.

## Prérequis
- Node + Playwright (Chromium) et ffmpeg : vérifier au début (`NODE_PATH=$(npm root -g) node -e "require('playwright')"`, `ffmpeg -version`). Python 3.
- Voix et transcription : API Google Gemini (`GOOGLE_API_KEY` en variable d'environnement, **jamais écrite ni affichée**). Sans clé : demander à l'utilisateur de l'ajouter à l'environnement ; ne rien simuler.
- ImageMagick (`convert`) pour détourer un logo ; Inter et JetBrains Mono installées.

## Règle n°1 — La porte de validation : rien ne se lance avant l'accord

**Avant toute dépense (voix facturée, rendu, son), je produis et je montre à l'utilisateur :**

| # | Élément | Ce qui est montré |
|---|---|---|
| 1 | **La couverture** | l'image finale `couverture.png` (gratuite : `cover.html` → `node cover.cjs`), pas une description |
| 2 | **L'angle** | une phrase : ce que le spectateur va comprendre ou gagner, et pourquoi lui |
| 3 | **Le hook** | 3 variantes (écrites mot pour mot, les 2 premières phrases chacune) + celle que je recommande et pourquoi |
| 4 | **La situation** | la situation du spectateur, mot pour mot, à la 2e personne (« Tu as un site, mais… ») |
| 5 | **Le schéma narratif** | 5 lignes : problème → situation → solution → process → résultat (voir ci-dessous) |
| 6 | **Les chiffres** | la liste des nombres autorisés, **la source de chacun** et son statut (mesuré / attendu / objectif) |
| 7 | **Les limites** | ce que la vidéo n'affirmera pas (gain non mesuré, effet externe, objectif ≠ résultat) |
| 8 | **Durée, coût, ton** | durée cible, nombre de phrases de voix facturées, voix et personne (tu / je) |

Format : `BRIEF.md` dans le dossier du reel (modèle : `<skill>/assets/brief-modele.md`, exemple rempli : `<skill>/assets/exemple-brief-seo-indexation.md`) **+** `couverture.png` envoyé avec. Je pose les décisions à trancher en questions courtes (`AskUserQuestion` si disponible), puis **j'attends**.

- Si l'utilisateur change l'angle, le hook ou la situation : je mets à jour le brief et **je régénère la couverture** avant de relancer la validation.
- Un message automatique (Stop hook, notification) n'est **pas** un accord, pas plus pour produire que pour commiter ou pousser. Seule une réponse explicite de l'utilisateur compte.
- Après « go » seulement : étapes de production ci-dessous.

**Mode direct (préférence de Hari depuis le 28/11/2026 : « arrête de me demander validation, lance tout, je fais les changements à la 1re version »).** Pour Hari, je ne m'arrête plus au brief ni au texte : j'écris le texte, je l'enregistre (`TEXTE_A_VALIDER.md`), puis je produis tout (voix, rendu, couverture) et je livre la 1re version ; il corrige ensuite. Les verrous restent : aucune donnée inventée, les dits de Hari marqués comme tels (limite à l'écran), contrôles verts avant livraison.

**Structure par défaut (retour de Hari, 30/11/2026) : accroche-problème → contexte → solution → appel à l'action.** La 1re phrase, dite sur la couverture, pose le problème de celui qui regarde pour ce type d'usage et d'outil (ex. « Tu utilises la même IA pour tout ? Tu passes sûrement à côté de la bonne. »), jamais une annonce de contenu. Puis le contexte (ce qui a changé, pourquoi c'est le moment), la solution — **toujours les deux parties « Si tu veux… prends ça » (usages) ET « Selon ton métier »** (retour de Hari du 30/11 : « garde quand même la partie usage et métiers »), puis les pièges — et l'appel à l'action. **Appel à l'action par défaut : « Abonne-toi pour mieux utiliser l'IA, te faciliter la vie, et gagner de l'argent ! »** (carte du compte Reflex IA, bouton « S'abonner » → « Abonné », les 3 bénéfices qui s'affichent au mot près ; `cta_contient: "Abonne-toi"`). Modèle : scène `cta` du reel n°13 v2.

**Approche par défaut (retour de Hari, 28/11/2026) : le besoin, pas les chiffres.** Partir de ce que vit celui qui regarde (son problème, sa difficulté), montrer pourquoi c'est plus simple avec le système, et illustrer **en plein écran avec nos vraies réalisations qui tournent** (extraits de vraies vidéos, vrais écrans, vrais avant/après). Pas de démonstration « mathématique » : un chiffre seulement s'il sert le récit, jamais un montage de chiffres. Un changement à l'écran toutes les 2 à 4 s. Fond par défaut (préférence de Hari au 28/11/2026, après essais verre, sombre doré, crème, pastel flou, fonds unis) : **les premiers fonds Reflex IA** — teintes pastel unies (lavande `#F1EFFD`, bleu `#E8F3FB`, pêche `#FBF1ED`, menthe `#EAF7F1`, CTA bleu nuit `#0B1433`), **sans bande blanche ni dégradé sous les titres : le fond pastel monte jusqu'en haut** (retour de Hari du 30/11 sur le n°12, `body.origine .scrim{display:none}`), deux ronds un peu plus foncés qu'à l'origine qui **dérivent lentement**. **Ni dégradé, ni reflet, ni effet 3D, ni contour** sur les cases (cases blanches + ombre douce). La vidéo **s'ouvre sur sa couverture** (2 s). Couverture sur un fond un peu plus soutenu (`#D8D2F4`) pour que les images ressortent. Détail : `references/recit.md` (section « Approche besoin »).

---

## Où trouver quoi

| Besoin | Fichier |
|---|---|
| **De la source à la story line** : fiche de faits, tri « sourcé / apporté par l'utilisateur », histoire dictée, élagage de scènes | `<skill>/references/source-vers-storyline.md` |
| Schéma narratif, adaptation à un type de travail, fiche de faits, écriture de la voix et des légendes | `<skill>/references/recit.md` |
| Catalogue des motifs de scène, charte graphique, logos | `<skill>/references/motifs-et-charte.md` |
| Étapes de production et commandes, seuils de contrôle, pièges rencontrés, limites | `<skill>/references/production.md` |
| Brief à remplir et à faire valider (modèle + exemples remplis) | `<skill>/assets/brief-modele.md`, `<skill>/assets/exemple-brief-seo-indexation.md`, `<skill>/assets/exemple-brief-carrousels-ia.md`, `<skill>/assets/exemple-brief-blog-factory.md`, `<skill>/assets/exemple-brief-comparatif-factory.md` |
| Outils prêts à l'emploi : voix (`tts.py`), plan de montage (`plan.py`), contrôle (`qa.cjs`), événements sonores (`events.cjs`), son (`synth.cjs`), rendu (`render.cjs`), mixage (`mix.py`), couverture (`cover.cjs`, `cover.html`), gabarit de page (`story.template.html`) et de récit (`story.json`) | `<skill>/assets/modele/` |
| Implémentation de référence 1 : correction SEO (13 scènes, 31 phrases, couverture, comparaison avant/après) | `<skill>/assets/reference-seo/` |
| Implémentation de référence 2 : playbook « Tri Watch Later » (10 scènes, vraies captures en défilé, critères, comparaison d'outils, suppression accélérée) + brief rempli | `<skill>/assets/reference-tri/`, `<skill>/assets/exemple-brief-tri-watch-later.md` |
| Implémentation de référence 3 : « Créer des carrousels automatiquement » (5 scènes, 11 phrases, histoire dictée, vraies slides en défilement) + SCRIPT.md et brief initial | `<skill>/assets/reference-carrousels/` |
| Implémentation de référence 4 : « Blog Factory » (6 scènes, 18 phrases, 82 s : titre, problème SEO, liste des 5 étapes avec boucle d'audit, chiffres, défilé de vraies pages, appel) + texte validé, SCRIPT.md, BRIEF.md | `<skill>/assets/reference-blog-factory/` |
| Implémentation de référence 5 : « Comparatif Factory » (8 scènes, 18 phrases, 86,8 s : hook, skill et système face à une simple demande, piège des critères uniques, 3 vrais tableaux, cas d'usage, profils, chiffres, appel) + texte validé, SCRIPT.md, BRIEF.md | `<skill>/assets/reference-comparatif/` |
| Implémentation de référence 6 : « Mon site tourne à 0 € » (v9, 8 scènes, 21 phrases, 72 s : ouverture filtres de comparatifs → article, démo souris plein cadre (curseur, clics, élément cliqué qui ressort), solutions classiques, stack en couches, Claude Code, navigation continue entre pages, charte, tout en une demande, CTA à mot-clé ; terminal Claude Code lisible) + BRIEF.md, SCRIPT.md ; **registre « ami »**, **caméra façon Prezi**, **sans musique** | `<skill>/assets/reference-site-0-euro/` |
| Implémentation de référence 7 : « 28 comparatifs » v7 (9 scènes, 17 phrases, 76 s : **démo plein cadre façon site** — curseur, clics, scroll, zoom, swipe — sur de vraies pages, ton « ami », CTA à mot-clé, sans musique) | `<skill>/assets/reference-comparatif-site/` |
| Implémentation de référence 8 : « Carousel Factory » (7 scènes, 11 phrases, 57 s : mur de slides de trois univers, visionneuses swipe, palettes réelles, CTA « carrousel », couverture mur 3D) | `<skill>/assets/reference-carousel-factory/` |
| Implémentation de référence 9 : « Content Factory » (6 scènes, 11 phrases, 56 s : chaîne de vrais fichiers rendue par `cards.py`, sortie réelle du contrôle, CTA « contenu », couverture mur 3D) | `<skill>/assets/reference-content-factory/` |
| Implémentation de référence 10 : « Reel Factory » (9 scènes, 13 phrases, 53 s : **approche besoin** — les reels accrochent mais c'est dur → Claude fait le montage → on itère d'une phrase → un système réglé une fois ; **vrais reels qui tournent** en mur, orbite, plein cadre et coupes rapides ; vrais avant/après ; fond bleu-noir verre ; CTA « reel ») | `<skill>/assets/reference-reel-factory/` |
| Implémentation de référence 11 : « Nouvelle charte, tout le site d'un coup » (9 scènes, 10 phrases, 42 s : **avant/après réels reconstruits depuis deux commits** — `git archive` de chaque commit, `astro build`, captures 1 280 px, même liste de pages et `src/content` identique vérifiés ; vraie maquette du dépôt ; palette et typographie réelles ; CTA « charte ») | `<skill>/assets/reference-charte/` |
| Implémentation de référence 12 : « Le match » (5 scènes, 7 phrases, 45 s : **format « si tu veux ça → prends ça » tiré d'un comparatif, sans notes** — colonne d'outils à gauche, grille de besoins à droite, le logo vole dans sa case au mot près ; parties cas d'usage, métier, pièges ; CTA « match ») | `<skill>/assets/reference-match/` |
| Implémentation de référence 13 : « Le match » n°2, productivité (même format, **mise en page agrandie** : cases dès 440 px, 328 × 352 px, logos de 150 px, noms de 34 px ; fond pastel jusqu'en haut ; couverture : vraie photo de tableau kanban + 8 logos). Pour refaire un « match », copier ce dossier, changer `TOOLS`/`ORDER`/`US`/`ME`/`RF` et mesurer Q/T sur les silences | `reflex-ia/CONTENT/2026-11-29_reel-match-productivite/` |
| Implémentation de référence 14 : « Le match » n°3, IA grand public **à jour** (retour de Hari : « mets à jour les sources, les nouveautés depuis l'article, données à novembre, ce qui est à la portée de tout le monde ») — avant d'écrire, vérifier chaque fait sur la page officielle de l'éditeur (WebSearch limité au domaine si le réseau bloque le site), écarter tout chiffre qui varie d'une page officielle à l'autre, lister les URL dans SCRIPT.md ; 4 outils, 3 grilles 2 × 2 de grandes cases (dont « Ce qui est sorti » avec étoile jaune) | `reflex-ia/CONTENT/2026-11-30_reel-match-ia-novembre/` |
| Implémentation de référence 15 : « Le match » n°4, IA d'images (structure complète accroche-problème → carte de contexte « Cette année, tout a changé » → nouveautés → si tu veux… → pièges du gratuit → « Abonne-toi » ; 6 outils en colonne ; logo absent de lobehub pris dans `simple-icons` et recoloré à la couleur de la marque) — **le modèle à copier pour le prochain match** | `reflex-ia/CONTENT/2026-11-30_reel-match-images-ia/` |
| Implémentation de référence 16 : **tutoriel sur un sujet tendance** (« ChatGPT te dit toujours oui ? ») — sujet trouvé par `vidiq_instagram_tiktok_outlier_search` (≥ 2 posts FR à forte surperformance sur 30 jours), faits vérifiés sur les pages d'aide officielles ; récit problème → preuve (conversation « Exemple ») → contexte → réglage pas à pas → résultat → bonus → « Abonne-toi » ; interfaces dessinées en HTML (carte de chat avec points qui tapent, réglages en deux écrans qui glissent, curseur + ondes de clic, frappe lettre à lettre calée sur les mots via `wt(phrase, mot)`), marquées « Exemple » / « Interface simplifiée » ; léger flottement de toutes les cartes pour éviter les images figées | `reflex-ia/CONTENT/2026-11-30_reel-chatgpt-dit-non/` |
| Implémentation de référence 17 : tutoriel tendance n°2 (« Ton texte sent l'IA ? », sujet présent sur Instagram + TikTok + YouTube Shorts) — post d'exemple aux tics surlignés au mot près, cartes de sources (Wikipédia, étude), composeur ChatGPT avec règles tapées et envoi. **Règle de Hari (30/11) : chaque tutoriel est livré avec sa ressource à copier-coller** (`PROMPT_A_COPIER.md` → `REELS_INSTAGRAM/prompt-reel-instagram-reflexia-N.md`) : le prompt complet, la version « instructions personnalisées » (avec le nombre de caractères), et **un exemple avant/après pour chaque élément à éviter**, plus limites et sources | `reflex-ia/CONTENT/2026-11-30_reel-texte-sent-ia/` |
| Capturer des éléments réels d'une page (tableau large, grille de cartes) | `<skill>/assets/capture-elements.cjs` |
| Capturer de vraies pages d'un site construit en local pour un défilé (script paramétré) | `<skill>/assets/capture-pages.cjs` |

## Déroulé en un coup d'œil
1. Lire **toute** la source du travail (artefact, playbook, journal, étude) → fiche de faits sourcée, puis tri « établi par la source / apporté par l'utilisateur » et ossature de l'histoire (`references/source-vers-storyline.md`).
2. **Porte de validation** : `BRIEF.md` + `couverture.png` montrés à l'utilisateur ; attendre son accord.
3. Écrire `story.json` (récit, voix, légendes) → voix → plan de montage → scènes `story.html`.
4. Contrôle (`qa.cjs` vert) → son → rendu → mixage → vérifications finales.
5. `SCRIPT.md` (texte lu, source de chaque nombre, limites) → livraison → cockpit (skill `cockpit`) ; commit seulement si demandé.

Ce que ce skill ne fait pas : écouter le son, voir l'app Instagram, publier, commiter sans demande, générer des images ou des vidéos. Détails et pièges dans `references/production.md`.

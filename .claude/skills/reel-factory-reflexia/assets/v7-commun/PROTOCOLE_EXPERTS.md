# Protocole experts : obligatoire avant toute image ou vidéo (16/12/2026)

> **Obligatoire à chaque reel (17/12)** : légende courte + couverture colorée avec phrase, 3 à 4 options sur une planche : voir `LEGENDE_ET_COUVERTURE.md`. Une couverture (planche de 3–4 options) est présentée avec la planche des ouvertures ; la légende est livrée avec la vidéo.

Décision de Hari (16/12) : avant de générer **quoi que ce soit**, image, voix, vidéo, reel ou carrousel, on fait une recherche de hook avec un style, puis on fait passer le sujet par trois experts. Les experts sont des agents Claude Code du dépôt : `.claude/agents/expert-hook.md`, `expert-script.md`, `expert-structure.md`.

Référence du niveau attendu : `NIVEAU_EXIGENCE_N26.md`. Formules : `HOOKS_ET_STRUCTURES.md`, sections 3, 7 et 8 (H1–H59, S1–S12). **Étape 1 = skill `hook-patterns`** : règles dures « tu avant je », chiffre exact, boucle finale (renvoi dernière phrase ↔ 1re).

## Les 7 étapes (aucune ne se saute)

| # | Étape | Qui | Livrable | Porte |
|---|---|---|---|---|
| 1 | Recherche de hook + style | skill `hook-patterns` (`.claude/skills/hook-patterns/`) + agent `expert-hook` | `HOOKS.md` : leviers, patrons de style, 10 hooks à 3 couches notés /10, top 3 | — |
| 2 | Choix de l'ouverture | **Hari** | 1 des 3 ouvertures rivales, ou une demande de reprise | **validation Hari** |
| 3 | Script minuté | agent `expert-script` | `SCRIPT.md` : texte dit et écrit, relances toutes les 6–8 s, sources, durée | — |
| 4 | Structure et plans | agent `expert-structure` | `PLANS.md` : structure, charte, tableau des plans, liste des vignettes | — |
| 5 | Planche | production | `planche-N.png` (images fixes), relue par nous | **validation Hari** |
| 6 | Voix, rendu, contrôle | production | mp4 + couverture, `controle-reel.sh` = PASSE, planche tirée de la vidéo relue | — |
| 7 | Simulation 100 viewers + comparaison au n°28 | production | `CONTENT/REELS_COMMUN/simulation-viewers/simuler-reel.sh <mp4> [nom]` : coût affiché, cache par vidéo, `RAPPORT.md` (verdict vs n°28, 3 plus grosses chutes). **Seuil : si durée regardée OU enregistrements < n°28 − 15 pts → corriger UNE fois le passage de plus grosse chute**, re-rendre, re-contrôler, re-simuler | livraison |

La simulation (étape 7) n'est pas un vrai public : elle sert à comparer et à trouver les moments faibles ; les vraies stats Instagram vont dans `CONTENT/REELS_VEILLE/simulations/calibration.csv`.

Pour un carrousel, les étapes 1 à 4 sont identiques : le hook est la slide 1, le « script » est le texte des slides, les « plans » sont les slides. L'étape 5 est la maquette des slides, avant toute génération d'image.

Hari peut accepter le top 1 de l'expert-hook sans regarder. On le note alors dans `HOOKS.md` (« choisi par défaut, accord de Hari du JJ/MM »). Sans accord explicite, on attend.

## Gabarits des livrables

### `HOOKS.md` (étape 1)
```
# Hooks — [sujet] (date)
Sources : [fichiers / URLs]
Leviers : chiffre précis… / contradiction… / piège… / situation vécue…
Patrons de style observés : 1. … (lien)  2. …  3. …

| n° | Formule | Verbal (≤ 2,5 s) | Texte écran | Visuel d'ouverture | Son | TikTok / Reels | Sources | Note /10 |
|---|---|---|---|---|---|---|---|---|

Top 3 (ouvertures rivales) :
A. ligne dite …   B. cadre visuel …   C. moment de la récompense …
Recommandé : … parce que …
Question à Hari : laquelle ?
```

### `SCRIPT.md` (étape 3)
```
Hook choisi : …
| t (s) | Voix (mot pour mot) | Texte écran | Relance |
Relances : t1, t2, … (écart max …)
Durée estimée : … s (2,6 mots/s)
Sources : …   Limites / simplifications : …
```

### `PLANS.md` (étape 4)
```
Structure : S… (raison)   Charte : A/B/C/D
| n° | t (s) | Voix | Visuel | Geste | Son | Mise en avant | Transition |
Vignettes de la planche : N.1 …, N.2 …
```

---

## Annexe : démonstration sur le reel n°26 (agents de code IA)

Exemple seulement ; rien n'a été généré. Sources : `src/content/blog/compare_2026-10-02_agents-code-ia-autonomes-claude-code-codex-devin-2026.md`.

**Leviers relevés**
- Le plus cher finit dernier : Devin 6e, 12/20, offre Team à 500 $/mois.
- Le n°1 a un piège : Claude Code 16/20, mais une limite toutes les 5 h et un plafond hebdomadaire.
- Le gratuit bat le cher : Jules, 15 tâches gratuites par jour, 4e avec 14/20.
- Égalité à 15/20 entre Codex et OpenHands, départagée par la fiabilité.
- Devin : environ 14–15 % de tâches complexes réussies.
- Copilot à 10 $, mais facturé au jeton depuis juin 2026.

**Patrons de style** (guides 2026 consultés)
- Chiffre ou contradiction dans la 1re phrase.
- Texte écran de 3 à 4 mots qui répète la promesse.
- Changement visuel dès la frame 1.

| n° | Formule | Verbal | Texte écran | Visuel d'ouverture | Son | Note /10 |
|---|---|---|---|---|---|---|
| 1 | H21 sans hedge + H18 | « Classement : l'agent de code à 500 $ finit dernier. » | « Celui à 500 $ finit dernier » | 6 logos en vrac, Devin tombe | tampon + chute | 9 (simplification à signaler : 500 $ = offre Team) |
| 2 | H19 boucle ouverte | « Le meilleur agent de code IA a un piège. » | « Le n°1 a un piège » | case 1 vide qui pulse | suspense | 9 |
| 3 | H21 + contraste | « Le gratuit bat celui à 500 dollars. » | « Gratuit > 500 $ » | Jules monte, Devin descend | whoosh | 8 (« bat » = 14/20 contre 12/20 : vrai) |
| 4 | H22 liste | « 6 agents de code IA, notés sur 20. » | « 6 agents · /20 » | compteur 0→6 | tics | 7 (peu de tension) |
| 5 | H20 call-out | « Avant de payer un agent de code IA, regarde ça. » | « Avant de payer » | carte bancaire barrée | buzzer doux | 8 |
| 6 | H18 chiffre | « 15 % : c'est ce que réussit l'agent le plus cher. » | « 15 % » | jauge qui s'arrête à 15 % | tic + stop | 8 (14–15 % : arrondi au haut, à dire « environ 15 % ») |
| 7 | H17 interruption | « Arrête de payer ton agent de code au hasard. » | « Tu paies au hasard ? » | ticket de caisse qui s'allonge | imprimante | 7 |
| 8 | H25 twist | « Tout le monde parle de Devin. Il finit dernier. » | « Devin : dernier » | logo Devin projeté en bas | impact | 6 (« tout le monde parle » non sourcé) |
| 9 | H16 cold-open | « Voilà le classement final. Je t'explique. » | le tableau complet | tableau rempli dès la frame 1, puis rembobinage | rewind | 7 (le spoil tue le suspense) |
| 10 | H29 enregistrement | « Le classement à garder avant de payer un abonnement. » | « À garder » | marque-page doré qui tombe | ding | 7 |

**Top 3, les 3 ouvertures rivales**
- **A (ligne dite)** : n°1 « Classement : l'agent de code à 500 $ finit dernier. » C'est celui publié en v6 ; il servira de référence.
- **B (moment de la récompense)** : n°2 « Le meilleur agent de code IA a un piège. » La boucle est posée dès la 1re seconde, au lieu de 4 s.
- **C (cadre visuel)** : n°3 « Le gratuit bat celui à 500 dollars. » Le visuel est un duel Jules contre Devin, au lieu des logos en vrac.

**Recommandé pour le prochain test** : B, puisque A est déjà en ligne. On compare le *skip rate* à 3 s dans les Insights.

---

## Annexe 2 : démonstration du skill `hook-patterns` sur le reel n°26 (16/12)

Exemple seulement ; rien n'a été généré. Même sources que l'annexe 1 (`src/content/blog/compare_2026-10-02_agents-code-ia-autonomes-claude-code-codex-devin-2026.md`). Base de comparaison : la v6 en ligne, « Classement : l'agent de code à 500 $ finit dernier. » (3,25 s, phrase à la 3e personne, pas de « tu »).

**Leviers** : Devin Team 500 $/mois (12/20, dernier) · Jules gratuit, 15 tâches par jour, 14/20 · Claude Code 16/20, limite de 5 h + plafond hebdomadaire · Devin ≈ 14–15 % de tâches complexes réussies · Copilot 10 $, au jeton depuis juin 2026 · Codex inclus dans ChatGPT Plus (20 $) · facture à l'ACU (Devin) et au jeton (Copilot, Codex) = prix difficile à prévoir.

**Règles appliquées** : au moins 5 hooks « tu » sur 10 (ici 7) ; chiffre exact ; 6 familles ; boucle finale prévue pour le top 3 ; aucun chiffre d'étude non vérifié.

| n° | Famille | Formule | Verbal (durée estimée à 2,6 mots/s) | Texte écran | Visuel d'ouverture | Son | « Tu » | Note /10 |
|---|---|---|---|---|---|---|---|---|
| 1 | tu aux commandes | H42 miroir | « Tu paies ton agent de code au hasard ? » (≈ 2,7 s) | « Au hasard ? » | ticket de caisse qui s'allonge, les 6 logos en vrac derrière | imprimante | oui | 8 (pas de chiffre) |
| 2 | chiffre + tu vs eux | H45 + H52 | « Eux paient 500 $. Toi, gratuit. » (≈ 2,0 s) | « 500 $ vs 0 $ » | écran scindé Devin \| Jules | whoosh + tic | oui | 9 (« 500 $ » = offre Team à signaler ; « gratuit » = plan de Jules, 15 tâches par jour) |
| 3 | interruption + tu | H48 « Stop. » | « Stop. Ne paie pas ton agent de code avant ça. » (≈ 3,5 s : trop long) → « Stop. Ne paie rien avant ça. » (≈ 2,0 s) | « STOP » | image immobile 0,4 s puis les 6 logos | silence + impact | oui | 8 |
| 4 | tu aux commandes | H44 | « Le n°1 te limite toutes les 5 heures. » (≈ 2,7 s) | « 5 h » | jauge qui se vide | tic puis stop | oui (te) | 7 (spoile le n°1 sans le nommer ; à reformuler) |
| 5 | tu aux commandes | H43 | « Ne choisis pas ton agent de code au prix. » (≈ 2,7 s) | « Pas au prix » | « prix » barré | buzzer doux | oui | 7 (la phrase doit être tenue par le classement : Devin 500 $ dernier, mais Claude Code payant premier) |
| 6 | interruption | H47 objet hors contexte | (voix après 1 s) « Ce ticket coûte jusqu'à 500 $. » | « 500 $ » | un ticket de caisse géant dans la 1re image | imprimante | non | 6 |
| 7 | chiffre | H55 | « Environ 15 % : le score de l'agent le plus cher. » (≈ 3,0 s) | « ≈ 15 % » | jauge qui s'arrête | tic + stop | non | 8 (« environ » obligatoire : source 14–15 %, tâches complexes) |
| 8 | boucle | H30 phrase coupée | « Le n°1 des agents de code a un… » (≈ 2,3 s) | « … » | cut sur la case 1 vide qui pulse | coupe sèche | non | 8 |
| 9 | curiosité | H34 | « 6 agents. Un seul est gratuit. Un seul finit premier. » (≈ 3,5 s : trop long) | « 6 → 1 \| 1 » | 6 logos, 2 s'allument | 2 dings | non | 6 |
| 10 | curiosité / contraste | H58 | « Tu crois que le plus cher est le meilleur ? » (≈ 2,7 s) | « Le plus cher = le meilleur ? » | Devin en haut, qui descend | glissando | oui | 7 (tension OK, réponse du classement à tenir) |

**Top 3, ouvertures rivales** (on compare chacune à la v6 en ligne ; une variable change à la fois par rapport à celle d'avant) :
- **A (ligne dite, tu vs eux, H45)** : « Eux paient 500 $. Toi, gratuit. » Visuel : écran scindé Devin | Jules. Même corps et même chiffre que la v6, mais la 1re phrase passe à la 2e personne : c'est le test le plus propre de « tu vs il ».
  - **Boucle finale** : dernière phrase « Toi, tu peux commencer gratuit… ou choisir ton profil. » → dernière image = l'écran scindé 500 $ | 0 $ avec le tableau complet derrière (miroir de la 1re image, même premier son).
- **B (cadre visuel, H42 miroir)** : « Tu paies ton agent de code au hasard ? » Visuel : ticket de caisse qui s'allonge, les 6 logos derrière. Ligne différente de A.
  - **Boucle finale** : dernière phrase « Ne paie plus au hasard. Enregistre ce classement. » → dernière image = le ticket qui se déchire, remplacé par la case 1.
- **C (interruption, H48 « Stop. »)** : « Stop. Ne paie rien avant ça. » Visuel : image immobile 0,4 s puis les 6 logos en vrac.
  - **Boucle finale** : dernière phrase « Maintenant, tu peux payer. » → dernière image = « STOP » barré, retourné en « GO » (écran ≠ jaune ; charte C).

**Recommandé pour le test** : **A**. Seule la personne grammaticale change par rapport à la v6, et le chiffre est identique ; si la rétention à 3 s monte, c'est le « tu » (hypothèse non démontrée dans nos propres courbes, voir `.claude/skills/hook-patterns/references/etudes-et-sources.md`).
**Question à Hari** : laquelle des 3 ouvertures ?

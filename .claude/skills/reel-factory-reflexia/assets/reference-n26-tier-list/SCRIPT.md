# Reel n°26 v4 — tier list, script réécrit (16/12, avant voix)

Retour de Hari sur la v3 (58 s) : hook trop mou ; logos d'abord en grand et en vrac, puis rangés à droite ; relance toutes les 6–10 s avec du visuel qui ne se répète pas ; CTA en **doré** ; profils développés pour qu'on s'y reconnaisse.
Fichiers : `video/v4/story-v4.json` (texte), `video/v4/story-v4.html` (scène), `video/v4/est.py` (minutage estimé, 2,6 mots/s → `timeline-v4.js`), planche `planche-26-v4.png`. **Pas encore de voix ni de vidéo.**

## 3 hooks (≤ 2,5–3 s, tout vrai)
1. **Recommandé (H4 appel direct + promesse)** : « Meilleur agent de code IA ? Le classement. » (7 mots, ≈ 2,5 s au débit réel de Sadachbia) — écran : titre géant + 6 logos en vrac qui grossissent.
2. **H5 enjeu d'argent** : « Un de ces agents te facture au quart d'heure. » — source : Devin facture à l'ACU, environ 15 min de travail actif par ACU, 2,25 $ l'unité.
3. **H8 boucle ouverte** : « 6 agents de code IA. Le premier cache un piège. » — source : Claude Code 1er (16/20), limite de 5 h + plafond hebdo.

## Texte (minutage estimé à 2,6 mots/s ; ≈ 51 s, ≈ 48 s au débit réel mesuré en v3)
| Instant | Voix | Mise en scène | Relance |
|---|---|---|---|
| 0–0,75 s | — | Couverture : « Le meilleur agent de code IA ? », 6 logos en vrac (seul écran avec REFLEX·IA) | |
| 0,8 s | Meilleur agent de code IA ? Le classement. | Titre géant (zoom 1,4→1), logos grossissent, tournent, flottent ; « classement » surligné | **hook** |
| 4,4 s | Et le premier cache un piège. | Logos filent dans le rail à droite, tableau 1→6 tombe, « ? » dans la case 1 | **boucle ouverte** |
| 7,2 s | Sixième : Devin. | Devin sort du rail ; **tampon** « FACTURÉ À L'ACU · 2,25 $ l'unité » | |
| 8,6 s | À peine quinze pour cent de tâches complexes réussies. | **Jauge circulaire** qui compte jusqu'à 15 % → Devin jeté en case 6, note 12 | **choc** (≈ 9 s) |
| 13,3 s | Cinquième : Copilot. Dix dollars… mais au jeton. | **Éclair** (traînées de vitesse), étiquette 10 $/mois **barrée** + « Au jeton depuis juin » → drop rapide, 13 | **retournement** (≈ 15 s) |
| 17,6 s | Quatrième : Jules. Gratuit… mais trois tâches à la fois. | **Jauge de 15 cases** qui se remplissent, puis seules 3 restent (rouge pastel) → case 4, 14 | **retournement** (≈ 20 s) |
| 22,9 s | Égalité : OpenHands contre Codex. | **Duel VS**, deux logos, 15/20 chacun | **choc** (≈ 23 s) |
| 25,0 s | La fiabilité tranche : Codex deuxième. | Barre « Critère n°1 : la fiabilité » qui penche vers Codex ; Codex grossit → Codex case 2, OpenHands case 3 | |
| 28,8 s | Et le premier… | Voile, case 1 et Claude Code (dernier du rail) pulsent, légère poussée caméra | **suspense** (≈ 29 s) |
| 30,6 s | Claude Code. Le plus abouti. | Claude en très grand + badge « Le plus abouti · 16/20 » | |
| 32,7 s | Le piège : une limite toutes les cinq heures. | Cartes « piège » : horloge « 5 heures » puis calendrier « + un plafond par semaine » → drop case 1, confettis pastel, zoom ligne 1 | **payoff** de la boucle |
| 37,7 s | Tu débutes sans budget ? Jules. | Carte profil 1 : « Tu débutes et tu ne veux rien payer ? → Jules · 15 tâches gratuites par jour : tu testes avant de payer un abonnement. » | **appel direct** |
| 40,2 s | Ton code doit rester chez toi ? OpenHands. | Carte 2 : « Ton code et tes clés doivent rester chez toi ? → OpenHands · Open source (MIT), sur tes serveurs : tu paies le modèle, pas la plateforme. » | |
| 43,5 s | Tu codes seul et tu veux le meilleur ? Claude Code. | Carte 3 : « Tu codes seul et tu veux le meilleur agent ? → Claude Code · Le plus abouti, sous-agents en parallèle. Surveille la limite de 5 h et le plafond hebdo. » | |
| 48,2 s | Enregistre le classement avant de payer. | Tableau complet réduit + **bouton doré métallisé « Enregistre-le »** avec reflet qui passe (seul doré du reel, demande de Hari) | **CTA** |

Écart maximal entre deux relances : ≈ 8 s (37,7 → 48,2 s : trois cartes profils, chacune une question directe).

## Sources (article `src/content/blog/compare_2026-10-02_agents-code-ia-autonomes-claude-code-codex-devin-2026.md`)
- Notes /20 et ordre ; égalité Codex/OpenHands « départagés par la fiabilité, critère n°1 » (note sous le tableau).
- Devin : facture à l'ACU, 2,25 $/ACU (tableau) ; « environ 14 à 15 % de tâches complexes réussies » (red flags).
- Copilot : Pro 10 $/mois, « le plus bas du comparatif » ; crédits au jeton depuis le 1er juin 2026.
- Jules : 15 tâches/jour gratuites, 3 simultanées (red flags) ; profils « budget serré » et « débutant… testez avant de payer un abonnement ».
- OpenHands : MIT, auto-hébergé, « vous payez le modèle, pas la plateforme » (profil « Équipe qui veut garder le contrôle du code », usage « Garder le code et les clés chez soi »).
- Codex : inclus dans ChatGPT (Plus 20 $).
- Claude Code : « le plus abouti », sous-agents en parallèle, fenêtre de 5 h + plafond hebdo ; profil « Développeur solo qui veut le meilleur agent… surveillez les limites hebdomadaires ».
- Retirés (une seule source) : « ≈ 5 % du coût de Devin », « 3–4× plus de jetons ».

---

# Reel n°26 v3 — version tier list (vidéo)

Retour de Hari sur la planche B : rail de logos à droite avec le nom sous chaque logo, visible sur tous les écrans ; pour chaque outil, le logo sort du rail, s'agrandit au centre, l'explication « Pourquoi #N ? » s'écrit dans une bulle (1 plus puis 1 moins, tapés au moment où la voix les dit), la bulle disparaît, tension (vibration), puis le logo est **jeté** dans sa case (arc, chute, écrasement, onde) et la note /20 tourne au compteur. Suspense : case 1 qui pulse vide et Claude Code qui pulse, seul, en bas du rail.

- **Vidéo** : `video/out/reel-26.mp4` (1080×1920, 58.0 s) · couverture `video/out/couverture-26.png` · planche d'images clés `planche-26-video.png`
- **Chaîne** : `video/story.json` → `tts.py` (voix Sadachbia, gemini-3.8-flash-tts, une prise, frontières de phrases forcées sur les silences mesurés, `force_end`) → `plan.py` (+ `after` par scène pour laisser le temps au jet) → `story.html` (page pilotée par le temps) → `events.cjs` → `synth.cjs` → `render.cjs` (sous `flock /tmp/render.lock`) → `mix.py` (= mix-v8).
- **Charte** : C (verre bleu/lavande), surlignage pastel `#CFE3FB` / lavande `#DCD3FB`, ombres neutres, aucun jaune, REFLEX·IA sur la couverture seulement.
- **Structure** : H1 chiffre + tension (« Un seul vaut vraiment son prix ») → boucle ouverte « du 6e au 1er » → compte à rebours 6 → 2 → « Et le premier… » → payoff Claude Code → profils → CTA ≤ 3 s.
- **Sources** : `src/content/blog/compare_2026-10-02_agents-code-ia-autonomes-claude-code-codex-devin-2026.md` (tableau des notes /20, red flags, encadré « Quel agent pour quel profil », prix consultés en octobre 2026). Retirés car source unique : « ≈ 5 % du coût de Devin », « 3–4× plus de jetons ».
- Égalité 15/20 : Codex 2e, OpenHands 3e (ordre du tableau de l'article).

## Bulles « Pourquoi #N ? »

| Rang | Outil | Note | + | − |
|---|---|---|---|---|
| 6 | Devin | 12 | Jusqu'à 10 sessions en parallèle (Core) | Facturé à l'ACU : 2,25 $ l'unité |
| 5 | GitHub Copilot | 13 | Le moins cher : Pro à 10 $ | Facturé au jeton depuis le 1er juin 2026 |
| 4 | Google Jules | 14 | Gratuit : 15 tâches par jour | Gratuit : 3 tâches à la fois maximum |
| 3 | OpenHands | 15 | Open source (MIT), chez toi | Petit modèle libre : 46,8 % au SWE-bench (contre 68–72 %) |
| 2 | OpenAI Codex | 15 | Inclus dans ChatGPT Plus (20 $) | Au jeton depuis avril 2026 : coût dur à prévoir |
| 1 | Claude Code | 16 | Le plus abouti, sous-agents en parallèle | Fenêtre de 5 h + plafond hebdo |

## Texte de la voix et minutage

| Scène | Temps (s) | Voix |
|---|---|---|
| hook | 0.8–4.0 | Six agents de code IA. Un seul vaut vraiment son prix. |
| plan | 4.4–6.5 | Je les classe, du sixième au premier. |
| devin | 6.9–7.5 | Sixième : Devin. |
| devin | 7.7–11.5 | Jusqu'à dix sessions en parallèle… mais facturé à l'unité de calcul. |
| copilot | 12.7–14.7 | Cinquième : GitHub Copilot. |
| copilot | 14.8–18.6 | Le moins cher, à dix dollars… mais facturé au jeton depuis juin. |
| jules | 19.8–21.4 | Quatrième : Google Jules. |
| jules | 21.6–24.7 | Quinze tâches gratuites par jour… mais trois à la fois, maximum. |
| openhands | 25.8–27.3 | Troisième : OpenHands. |
| openhands | 27.5–30.9 | Open source, chez toi… mais avec un petit modèle, il réussit moins. |
| codex | 32.0–34.1 | Deuxième : OpenAI Codex. |
| codex | 34.3–37.8 | Inclus dans ChatGPT Plus… mais un coût difficile à prévoir. |
| suspense | 39.0–39.5 | Et le premier… |
| claude | 40.4–41.0 | Claude Code. |
| claude | 41.2–43.7 | Le plus abouti, avec des sous-agents en parallèle. |
| claude | 43.9–47.4 | Seul bémol : une limite sur cinq heures, plus un plafond par semaine. |
| profils | 49.1–54.7 | Budget serré ? Jules. Garder le contrôle ? OpenHands. Dev solo ? Claude Code. |
| cta | 55.1–57.3 | Enregistre le classement avant de payer un abonnement. |

Couverture 0,0–0,8 s (sans voix), accroche dès 0,85 s.

---

# Historique : étape 1 (planche)

# Reel n°26 — « Agents de code IA : le classement »

Étape 1 seulement : script + planche. Pas de voix, pas de rendu vidéo, aucun crédit dépensé.

- **Source des faits** : `CONTENT/2026-10-02_agents-code-ia-autonomes-claude-code-codex-devin-2026/atomes.md` (A1, B2–B8) et `carrousel-ia/README.md`. Prix consultés en octobre 2026. Notes /20 = scores éditoriaux Reflex IA, pas un test.
- **Visuels** : carrousel n°5 (`CONTENT/CARROUSELS_INSTAGRAM/carrousel-instagram-reflexia-5/`) — podium de la slide 4 et tableau de la slide 10 réutilisés tels quels, vrais logos du dossier `carrousel-ia/logos/` (+ logo GitHub 512 px des reels précédents pour Copilot).
- **Charte** : C (verre bleu/lavande, `#F3F6FB` · `#CFE3FB` · `#7FB2F5` + lavande `#DCD3FB`). Surlignage pastel lavande/bleu à la place du jaune du carrousel. Variante « jaune d'origine » montrée en 26.13–26.14 pour comparaison seulement (la charte V8 interdit le jaune).
- **Format** : 1080×1920, 9:16, plan-séquence (la caméra glisse d'une carte à l'autre, profondeur par halos flous au premier plan).
- **Structure** : S9 boucles ouvertes + compte à rebours 6e → 1er, H14 réponse compressée au hook.
- **Durée prévue** : 32 s (≈ 85 mots dits).

## 3 hooks (≤ 2,5 s)

1. **« 6 agents de code IA. Un seul vaut vraiment son prix. »** ← retenu (chiffre + tension, tient en 2,4 s)
2. « Devin est dernier. Le premier coûte 20 $. » (choc, mais spoile le n°1 trop tôt)
3. « Tu paies un agent de code ? Vérifie son rang. » (interpellation, moins concret)

## Tableau seconde par seconde

| # | Temps | Texte dit | Texte à l'écran | Visuel | Mouvement | Son |
|---|---|---|---|---|---|---|
| 26.1 | 0,0–0,7 | « Six agents de code IA. » | **Agents de code IA : le ==classement== /20** | Couverture : 6 logos en cartes de verre en éventail, pastille « 6 → 1 » | Zoom-in rapide 1,08 → 1 | Whoosh court + kick |
| 26.2 | 0,7–1,5 | « Un seul vaut… » | **6 agents. ==1 seul== vaut son prix.** | 6 cartes logo en grille 3×2 | Cartes qui tombent en cascade | Tick ×6 |
| 26.3 | 1,5–2,5 | « …vraiment son prix. » | Idem, 5 cartes grisées, 1 carte « ? » qui brille | Grille, 5 désaturées | Push-in vers la carte « ? » | Riser court |
| 26.4 | 2,5–4,0 | « Classement sur 20, du sixième au premier. » | **Du ==6e== au 1er** · notes /20 · prix oct. 2026 | Échelle verticale 6→1 avec cases vides | Caméra descend en bas de l'échelle (6e) | Pulse grave |
| 26.5 | 4,0–8,0 | « Sixième : Devin, 12 sur 20. Dès 20 $, puis facturé à l'ACU. Le cinquième, tu l'as peut-être déjà. » | **#6 Devin ==12/20==** · Core dès 20 $ + 2,25 $/ACU · ≈ 14–15 % de tâches complexes réussies | Carte verre logo Devin + note + 2 puces prix | Slide-in latéral, note qui compte 0→12 | Swoosh + tick de compteur |
| 26.6 | 8,0–11,5 | « Cinquième : Copilot, 13. Le moins cher : 10 $. Le quatrième est gratuit. » | **#5 GitHub Copilot ==13/20==** · Pro 10 $ · Pro+ 39 $ · au jeton depuis le 1er juin 2026 | Carte logo GitHub | Caméra monte d'un cran sur l'échelle | Swoosh |
| 26.7 | 11,5–15,0 | « Quatrième : Jules, 14. Gratuit, 15 tâches par jour. Puis deux ex æquo à 15. » | **#4 Jules ==14/20==** · Gratuit : 15 tâches/jour · Pro 19,99 $ | Carte logo Jules, badge « GRATUIT » | Monte d'un cran, badge pop | Pop |
| 26.8 | 15,0–18,5 | « Troisième : OpenHands, 15. Open source, licence MIT. » | **#3 OpenHands ==15/20==** · Licence MIT · 86 000+ étoiles · ≈ 5 % du coût de Devin* | Carte logo OpenHands, marche bronze | Monte d'un cran, marche 3 du podium apparaît | Swoosh |
| 26.9 | 18,5–22,0 | « Deuxième : Codex, 15 aussi. Inclus dans ChatGPT Plus. Et le premier ? » | **#2 Codex ==15/20==** · inclus Plus 20 $ · Pro 100/200 $ · crédits au jeton depuis le 2 avril 2026 | Carte logo OpenAI, marche argent | Monte, puis silence 0,3 s sur « Et le premier ? » | Riser + coupure |
| 26.10 | 22,0–26,5 | « Premier : Claude Code, 16 sur 20. Dès 20 $. Mais surveille le plafond hebdo. » | **#1 Claude Code ==16/20==** · Pro 20 $ · Max 100/200 $ · fenêtre 5 h + plafond hebdo | Vrai podium de la slide 4 qui monte depuis le bas, couronne | Podium rise + léger shake | Impact + chime |
| 26.11 | 26,5–29,5 | « Budget serré : Jules. Contrôle : OpenHands. Profondeur : Claude Code. » | **Lequel ==pour toi== ?** + 3 lignes profil → agent | Tableau de la slide 10 recadré en carte de verre, 3 lignes surlignées | Surlignage ligne par ligne (1 s chacune) | 3 ticks |
| 26.12 | 29,5–32,0 | « Enregistre le classement avant de payer. » | **==Enregistre== le classement** · Scores éditoriaux, pas un test · prix oct. 2026 · reflex-ia.com | Carte de fin + icône enregistrer | Icône qui se remplit, boucle vers 26.1 | Clic doux |

\* ≈ 5 % du coût par tâche de Devin : une seule source (atomes B8), affiché avec astérisque « 1 source ».

Changement visuel toutes les 2–3 s : chaque rang a 2 temps (carte arrive → note compte / puce prix pop) ; boucle ouverte avant chaque rang (« le cinquième, tu l'as peut-être déjà », « le quatrième est gratuit », « deux ex æquo », « et le premier ? »).

## Texte dit complet (≈ 85 mots, 32 s)

Six agents de code IA. Un seul vaut vraiment son prix. Classement sur 20, du sixième au premier.
Sixième : Devin, 12 sur 20. Dès 20 $, puis facturé à l'ACU. Le cinquième, tu l'as peut-être déjà.
Cinquième : Copilot, 13. Le moins cher : 10 $. Le quatrième est gratuit.
Quatrième : Jules, 14. Gratuit, 15 tâches par jour. Puis deux ex æquo à 15.
Troisième : OpenHands, 15. Open source, licence MIT.
Deuxième : Codex, 15 aussi. Inclus dans ChatGPT Plus. Et le premier ?
Premier : Claude Code, 16 sur 20. Dès 20 $. Mais surveille le plafond hebdo.
Budget serré : Jules. Contrôle : OpenHands. Profondeur : Claude Code.
Enregistre le classement avant de payer.

## Légende Instagram (reprise de la version « classement en puces » validée)

Agents de code IA : le classement 2026 sur 20 👇

🥇 Claude Code — 16/20 · dès 20 $/mois (Max 100 ou 200 $)
🥈 OpenAI Codex — 15/20 · inclus dans ChatGPT Plus 20 $
🥉 OpenHands — 15/20 · open source (MIT), auto-hébergé
4. Jules (Google) — 14/20 · gratuit jusqu'à 15 tâches/jour
5. GitHub Copilot — 13/20 · dès 10 $/mois
6. Devin — 12/20 · dès 20 $ + 2,25 $ par ACU

Lequel choisir ?
• Budget serré → Jules ou Copilot
• Garder le contrôle → OpenHands
• Développeur solo → Claude Code ou Codex

⚠️ Scores éditoriaux Reflex IA, pas un test. Prix consultés en octobre 2026 : la facture varie selon l'usage (jetons, ACU, plafonds).

💾 Enregistre le classement avant de payer un abonnement.
Comparatif complet : lien en bio → reflex-ia.com

#agentIA #codeIA #claudecode #codex #githubcopilot #devin #outilsIA #intelligenceartificielle #développeur #nocode

## Points à valider par Hari

- Ordre des ex æquo à 15 : Codex 2e, OpenHands 3e (comme le podium du carrousel).
- « ≈ 5 % du coût de Devin » : une seule source → garder avec astérisque ou retirer.
- Voix (étape 2) : Sadachbia, gemini-3.8-flash-tts, style enjoué, une prise.

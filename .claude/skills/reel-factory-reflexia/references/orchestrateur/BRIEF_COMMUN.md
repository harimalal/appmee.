# Consignes communes aux trois réalisateurs (lot du 26/12/2026)

Dépôt : `/home/user/reflex-ia`. Lis d'abord `.claude/agents/reel-realisateur.md` et les fiches qu'elle cite, puis ton brief. Ensuite :
- `CONTENT/REELS_COMMUN/NIVEAU_RENDU_N31_N33.md` : le soin attendu et la liste des refus de Hari. **Niveau à atteindre, pas style à copier.**
- `CONTENT/REELS_COMMUN/HOOKS_ET_STRUCTURES.md` (règles dures), `LEGENDE_ET_COUVERTURE.md`.
- Chaîne de rendu de référence à copier et adapter : `CONTENT/2026-12-21_reel-carte-claude/video-v5/` (tts → plan → events → synth → render → mix → contrôle). Moteur 3D : `CONTENT/REELS_COMMUN/couv3d/`.

## Ce qui a été refusé récemment, avec le mot « Nul »
Les n°35 et 36 : visuel répétitif (liste à gauche, carte à droite, même fond d'un plan à l'autre), hook faible. Avant : objets 3D qui font jouet, couvertures plates, badges qui flottent, halos, fonds sombres, trop de vide.
Ce qui a plu : une idée visuelle forte par plan, une métaphore qu'on voit (le GPS), un rendu net et professionnel, du rythme, une chute.

## Format
- 1080×1920, 30 i/s, durée 25 à 45 s. Zone sûre : rien d'important au-dessus de y=220, sous y=1600, ni à droite de x=960.
- Compréhensible sans le son. Sous-titres en bas, dans la typographie du monde du reel, vers y 1430–1570, jamais recouverts, un mot surligné à la fois au plus.
- Hook ≤ 2,5 s, action visible dès l'image 0. Un changement visuel net toutes les 2 à 3 s. Payoff après 70 %. La dernière image rappelle la première.
- Tutoiement, phrases courtes, reliées. Aucun jargon de développeur. Pas de « Reflex IA » en scène.
- Voix : Sadachbia, une seule prise, `CONTENT/REELS_COMMUN/tts-sadachbia.py`. −14 LUFS. `controle-reel.sh` = PASSE.
- CTA parlé ≤ 3 s : « Commente MOT, et je t'envoie … ». La ressource promise doit exister : tu l'écris dans `ressource/` (page HTML ou markdown propre, utile, sourcée).

## Interdits
- Chiffre inventé ou arrondi en ta faveur. Tout chiffre a sa ligne dans `FAITS.md` (valeur, source, date).
- Afficher, écrire ou journaliser une clé d'API. `GOOGLE_API_KEY` se lit dans l'environnement seulement.
- Dépenser vidIQ, Picsart, Seedance, ElevenLabs. Seule dépense permise : voix Google, et images Google si ton brief le dit, dans son plafond.
- Commit, push, publication, modification hors de ton dossier. Tu peux lire tout le reste.
- `git add` ne te concerne pas ; mets tes rendus dans `out/` et tes images intermédiaires dans `work/`.
- La machine a 4 cœurs, partagés à trois : rendu long sous `flock /tmp/render.lock`, au plus 2 processus Chromium hors verrou. Efface tes images intermédiaires après encodage.

## Arrêt obligatoire
Étape 1 = FAITS, 10 hooks → 3 → 1, DA.md, SCRIPT.md minuté, et `planche/planche-v1.png` (10 à 12 vraies images clés rendues avec le moteur final, numérotées, avec le temps). Regarde-la avec Read en grand, corrige ce qui est faible, puis **termine ton tour** avec un rapport court : texte complet de la voix, chemin de la planche, ce dont tu doutes, coût. Tu recevras ensuite « continue » ou des corrections. Pas de voix ni de rendu complet avant.

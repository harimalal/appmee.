# SCRIPT — Reel n°7b « Carousel Factory, le principe » (14/12/2026, 41,3 s)

Version longue du n°7 v7 (même hook, même ouverture) qui explique le PRINCIPE du système. Règles : `REELS_COMMUN/HOOKS_ET_STRUCTURES.md` (ouverture 0,7 s, hook dès 0,8 s, structure S7 système, boucle), `STYLE_CAMERA.md`.
Voix Sadachbia enjouée (gemini-3.8-flash-tts, une prise, consigne de style coupée à 5,46 s, pas de ralenti). Mix `mix.py` (= `REELS_COMMUN/mix-v8.py`) `--sans-nappe --sfx 0.3`. Curseur pixel jaune, pas de bandeau, pas de disclaimer.
Chaîne : `tts.py` → `plan.py` → `cover-safe.cjs . --check` + `cover.cjs` + `layers.cjs .` → `assemble.cjs` (`scenes7b-body.js`) → `events.cjs` → `qa.cjs` / `standard.cjs` → `synth.cjs` → `render.cjs` (sous `flock /tmp/render.lock`) → `mix.py` → `../REELS_COMMUN/controle-reel.sh`.

## Hook (repris de la v7)
« Trois marques, un seul système. Je n'ai rien redessiné. » (0,8 → 4,0 s) — la vraie slide change de marque sur place, grand recul de caméra.

## Texte lu (structure S7 : principe → briques → commande → bascule → relecture → boucle → CTA)
1. Trois marques, un seul système. / Je n'ai rien redessiné.
2. Le principe, c'est séparer le fond et la forme. / Le contenu d'un côté, le look de l'autre.
3. Le fond, ce sont mes données : le texte, les photos, l'angle. / La forme, c'est d'abord la charte : les couleurs, la police, le logo. / Puis le modèle : une liste, une fabrication pas à pas, des coulisses, une pédagogie.
4. Claude assemble les trois en une seule commande. / Et les slides sortent, à la bonne charte.
5. Pour changer de marque, je ne touche qu'à la charte. / Le modèle reste le même : seule la forme change.
6. Avant de publier, je relis chaque slide, une par une. / Le titre, les chiffres, le logo : rien ne part sans être vérifié.
7. Tu changes la charte : le système fait le reste. (boucle sur la slide du hook)
8. Commente « carrousel » si tu veux le même système. (pas de « je t'envoie »)

## Visuels
- Principe : la vraie slide « Trois accords » (Les Confits) ; halo bleu sur le contenu (Fond), halo violet sur le look (Forme) ; puis deux cartes « Le contenu » (vrais textes de la slide) + « Le look » (vraie palette, logo rogné de la slide) au-dessus de la slide réduite.
- Briques : cartes Données / Charte / Modèle (vraies photos, vraie phrase, vrai kicker, vraies palettes, logos rognés) ; 4 vrais modèles (Liste, Pas à pas, Coulisses, Pédagogie, comme au v6).
- Commande : Données / Charte / Modèle convergent vers Claude (points qui circulent le long des liens), la commande s'écrit (mise en scène), le curseur valide, 3 vraies slides Confits sortent + palette.
- Bascule : maquette schématique du modèle « Liste » (titre + 3 lignes numérotées) ; balayage Reflex IA → Les Confits → EndoReconversion → Reflex IA : seules couleurs, police et logo (rogné des vraies slides) changent ; halo vert sur la structure (« même modèle »), halo violet sur la palette (« forme »).
- Relecture : les 11 vraies slides du carrousel Reflex IA « Agent IA autonome » cochées une par une (loupe), puis gros plan : halos titre, pagination (chiffres), logo, tampon « Vérifié ✓ ».
- Payoff / CTA : repris de la v7 (boucle sur la slide du hook, commentaire « carrousel »).
- Couverture : même couverture que la v7 + étiquette « Le principe expliqué ».

## Sources
SCRIPT.md n°7 v1 (`2026-11-27_reel-carousel-factory`), v6, v7 (données / charte / modèle, 4 modèles, palettes, slides réelles) ; `CONTENT_FACTORY/SKILL_CAROUSEL_FACTORY_V3.md` étape 6 (contrôle visuel slide par slide : titre, chiffres, pagination, marque).

## Contrôles
`qa.cjs` OK · `standard.cjs` OK (captures réelles 7/7) · `cover-safe.cjs --check` OK · `controle-reel.sh` PASSE (1080×1920, 41,3 s, −14,0 LUFS, 0 gel, aucune chute brutale) · transcription par phrase ≥ 0,93 (s2 : la voix dit « Le principe, c'est séparer… », légende alignée ; s6 parfois transcrite « rassemble » au lieu de « assemble » selon les passes ; s3 transcrite une fois « mes données pour le texte » : à vérifier à l'oreille).

## Limites
- Commande tapée, fenêtre Claude, publication et commentaire : mise en scène sur de vraies slides.
- La bascule de charte est un SCHÉMA (maquette « Liste » recolorée), pas trois vraies slides au même contenu ; logos rognés des vraies slides.
- La relecture slide par slide est la règle écrite du skill Carousel Factory V3 (carrousels Reflex IA) ; elle est présentée comme la pratique de Hari pour tous les carrousels.
- « Je n'ai rien redessiné » / « le système fait le reste » : dit de Hari (v1), non prouvé ici. Slides coaching : mise en forme seulement.
- `tts.py` local : option `garder_fin` (story.json) pour ne pas couper « l'angle » en fin de phrase s3 (pris à tort pour un artefact par `clean_tail`).

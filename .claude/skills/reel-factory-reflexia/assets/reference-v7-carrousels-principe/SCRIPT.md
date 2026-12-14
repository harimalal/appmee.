# Reel n°3b — « Moins d'1 € et pas dessiné : le principe expliqué » (14/12/2026, 38,1 s)

Version longue du n°3 v7 (`../2026-12-14_reel-carrousels-v7/`) qui décrit le système et son principe. Même hook et même ouverture (couverture 0,7 s, voix à 0,8 s), puis le principe en 6 étapes, avec un schéma qui se construit et une vraie image par étape. Structure : hook résultat d'abord → erreur (avant) → S7 système (étapes) → payoff en boucle → CTA.
Voix Sadachbia enjouée, une prise (consigne de style coupée à 5,22 s, frontières s2/s3 imposées par `force_end`, transcription ≥ 0,99 sur les 12 phrases), pas de ralenti. `mix.py` (= `REELS_COMMUN/mix-v8.py`) `--sans-nappe --sfx 0.3`. Curseur pixel jaune, pas de bandeau, pas de disclaimer.
Chaîne : `tts.py` → `plan.py` → `cover.cjs` + `cover-safe.cjs` + `layers.cjs` → `BODY=scenes3b-body.js node assemble.cjs` → `events.cjs` → `qa.cjs` → `standard.cjs` → `synth.cjs` → `render.cjs` (flock) → `mix.py` → `controle-reel.sh`.

## Texte lu
1. Ce carrousel m'a coûté moins d'un euro. Et je ne l'ai pas dessiné.
2. L'erreur : demander juste à Claude « fais-moi un carrousel ». Mon premier ? Quatre essais, et plus de la moitié de mes crédits partis en essais.
3. Le principe : une chaîne, étape par étape.
4. Un : un vrai article de mon blog. Chaque chiffre vient de là.
5. Deux : Claude choisit un angle, et écrit les onze slides.
6. Trois : mes modèles donnent le style.
7. Quatre : chaque slide sort en une seule image, environ cinq centimes.
8. Cinq : chaque slide est relue. Une faute, et on la refait.
9. Six : les vrais logos sont collés à la fin.
10. Résultat : prêt à publier. Comme celui-ci.
11. Commente « carrousel », et abonne-toi pour la suite.

## Minutage
| Temps | Scène | Image |
|---|---|---|
| 0 → 0,7 | ouverture | couverture en calques |
| 0,7 → 5,0 | hook | vrai carrousel n°5 qui défile, grand zoom + « 0,82 € », crayon barré |
| 5,0 → 12,1 | erreur | Claude Code : « Fais-moi un carrousel » tapé, 4 vrais essais, jauge → 55 % |
| 12,1 → 32,5 | principe | schéma 6 étapes (naît au centre, monte en haut ; le curseur clique l'étape dite ; étapes faites en vert) + panneau par étape : vrai article (« Les chiffres viennent d'ici ») · Claude Code angle + 11 slides écrites · modèles de Hari → slide n°5 « même style » · les 11 vraies slides qui sortent + « ≈ 0,05 € la slide » · loupe + Texte/Chiffres/Logos ✓, « Faute → refaite », « 11 slides · 16 générations » · halos sur les 3 vrais logos de la slide 1 |
| 32,5 → 35,1 | payoff | même visionneuse que le hook (boucle), « Prêt ✓ », 0,82 € |
| 35,1 → 38,1 | appel | « carrousel » tapé en commentaire, clic Publier, bouton S'abonner → Abonné ✓ |

## Faits et sources
- n°5 : 11 slides, 16 générations, 0,82 € (`CONTENT_FACTORY/carrousel/LOG_CARROUSELS_IA.md` ligne 5).
- Méthode V3 : slide entière générée par `gpt-image-2.5-sunburst` ≈ 0,051 € la slide (dit « environ cinq centimes », affiché « ≈ 0,05 € »), modèles de Hari comme référence, contrôle visuel de chaque slide (corrigée ou régénérée), vrais favicons collés à l'étape 7, aucune donnée hors de l'article (`CONTENT_FACTORY/SKILL_CAROUSEL_FACTORY_V3.md`).
- 1er carrousel : 4 essais, 55 % des crédits en essais (`ETUDE_MODELES_IMAGE.md` §4).

## Limites
- Terminaux Claude Code, commande tapée, champ de commentaire et bouton S'abonner : mises en scène des étapes réelles.
- « Une faute, et on la refait » : règle de la méthode ; le badge « Faute → refaite » n'illustre pas une faute précise de la slide montrée.
- Logos : la slide montre le résultat final ; l'étape « carré magenta → favicon » n'est pas montrée.
- La v7 courte reste la version principale ; ce 3b est une version complémentaire.

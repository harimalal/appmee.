# Reel n°3 v7 — « Ce carrousel m'a coûté moins d'un euro » (14/12/2026, 20,5 s)

Refonte du n°3 v6 (`../2026-12-07_reel-carrousels-v6/`) avec les règles `REELS_COMMUN/HOOKS_ET_STRUCTURES.md` : ouverture 0,7 s, hook dès 0,8 s, structure **S3 avant / après**, fin en boucle sur l'image du hook. Voix Sadachbia enjouée (une prise, consigne coupée à 5,85 s, vérifiée par transcription), pas de ralenti, `mix.py --sans-nappe --sfx 0.3`, curseur pixel jaune, pas de bandeau, pas de « Reflex IA » en scène (seulement dans les vraies slides et la couverture), pas de disclaimer.
Chaîne (celle du n°25) : `tts.py` → `plan.py` → `cover.cjs` + `cover-safe.cjs` + `layers.cjs` → `assemble.cjs` (`scenes3v7-body.js`) → `events.cjs` → `qa.cjs` → `standard.cjs` → `synth.cjs` → `render.cjs` (sous `flock /tmp/render.lock`) → `mix.py` → `../REELS_COMMUN/controle-reel.sh`.

## Hooks (Hari a retenu « résultat d'abord »)
- **Résultat d'abord (retenu)** : « Ce carrousel m'a coûté moins d'un euro. Et je ne l'ai pas dessiné. »
- Avant / après : « Avant : une heure par carrousel sur Canva. Maintenant : une commande. » (durée non sourcée)
- Contre-pied : « Arrête de faire tes carrousels sur Canva. »

## Texte lu
1. Ce carrousel m'a coûté moins d'un euro. Et je ne l'ai pas dessiné.
2. Mon premier carrousel ? Plus de la moitié de mes crédits partis en essais.
3. Maintenant, je donne juste un article. Claude trouve l'angle, écrit les onze slides et génère les images. Avec ma charte et mon modèle.
4. Résultat : prêt à publier. Comme celui-ci.
5. Commente « carrousel », et je t'envoie le système.

## Minutage
| Temps | Scène | Image |
|---|---|---|
| 0,0 → 0,7 | ouverture | couverture en calques, zoom punch |
| 0,7 → 4,2 | hook | vrai carrousel n°5 plein cadre qui défile page par page, revient à la couverture sur « moins », **grand zoom** + étiquette « 0,82 € » sur « euro », crayon barré sur « dessiné » |
| 4,2 → 7,5 | avant | Claude Code : « Fais-moi un carrousel », les 4 vrais essais, jauge « crédits partis en essais » → 55 % |
| 7,5 → 14,6 | système | fenêtre à onglets cliqués par le curseur : vrai article → Claude Code (angle, texte, images) → les 11 vraies slides qui sortent → modèles de Hari + « charte.md », « modèle » |
| 14,6 → 17,5 | payoff | même visionneuse que le hook (boucle), « Prêt ✓ », sur « Comme celui-ci » retour à la couverture + **zoom** + 0,82 € |
| 17,5 → 20,5 | appel | champ de commentaire : « carrousel » tapé, clic Publier, « Le système arrive en message » |

## Faits et sources
- Carrousel montré = carrousel n°5 (agents de code), 11 slides, **0,82 €** d'images : `CONTENT_FACTORY/carrousel/LOG_CARROUSELS_IA.md` ligne 5, `ETUDE_MODELES_IMAGE.md` §4. « Moins d'un euro » est donc vrai pour CE carrousel (et non une moyenne).
- 55 % des crédits en essais, 4 essais : premier carrousel seulement (`ETUDE_MODELES_IMAGE.md` §4, SCRIPT du n°3). Dit « plus de la moitié ».
- Couverture : vraie slide 1 du carrousel n°5 en fond (floutée, assombrie) + 3 vraies slides en éventail, texte du hook « Moins d'1 € et pas dessiné ».

## Limites
- Terminal Claude Code et commande « Fais-moi un carrousel » / « Carrousel de : … » : mise en scène des étapes réelles, pas une capture.
- Champ de commentaire et « Le système arrive en message » : mise en scène ; l'envoi du système n'est pas automatisé à ce jour.
- Durée 20,5 s (texte court voulu par la règle « durée selon le contenu »).
- `standard.cjs` : scène « avant » sans vraie capture (terminal reconstitué) → 3/4 scènes avec captures réelles, standard OK.

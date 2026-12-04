# Écrans qui travaillent : la référence du reel n°17

Ce dossier reprend le reel Reflex IA n°17, « Mes reels, montés par Claude Code », validé par Hari le 30/11/2026.
- `scenes17.js` : le reel complet.
- `briques.js` : les briques réutilisables, à coller dans `scenesNN.js` juste après le module commun.

| Brique | Ce qu'elle fait |
|---|---|
| `ccBar(root, demande)` | barre « Claude Code » : la demande se tape en français, l'état tourne puis passe en coche verte (`upd(t, tQ, durée, [[t, 'texte', fini]])`) |
| `win(root, x, y, w, h, onglets, tag)` | fenêtre de navigateur ou de logiciel, avec onglets qui apparaissent un à un (`tabsUpd`) et étiquette optionnelle (« Reconstitution ») |
| `shot(view, capture, W, H)` | **vraie capture** dans la fenêtre. Squelette de chargement, puis caméra (x, y, zoom) qui défile ou zoome selon des étapes `{t, x, y, z}` |
| `mark` / `markUpd`, `tick` | surlignage jaune sur la capture (en coordonnées de la capture), coche verte |
| `makeCursor` / `makeClicks` (moteur) | curseur qui se déplace, ondes de clic. Convertir les coordonnées de la capture avec `S2(ox, oy, caméra)` |
| `vid(parent, clé, x, y, w, h)` | vrai reel qui tourne (images extraites à 15 i/s dans `assets/clips/<clé>/`) |
| `picture`, `stepper(root, k)`, `winIn`, `ticks`, `typeBubble`, `ansRow` | image réelle, frise des étapes, entrée et sortie d'une fenêtre, bruits de frappe, bulle tapée, ligne de résultat |

Captures : `node <skill>/assets/capture-pages.cjs`, ou Playwright à la main avec une fenêtre de 1280 × 2400 en `fr-FR`. `shots/` en contient deux exemples réduits : une recherche YouTube et claude.com/pricing.

Règle : une capture réelle dès que c'est possible. Un écran recréé seulement à défaut, et toujours marqué « Reconstitution ». Jamais de code ni de terminal à l'écran.

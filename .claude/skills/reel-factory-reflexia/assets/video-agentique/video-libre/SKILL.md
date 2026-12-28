---
name: video-libre
description: Moteur nu pour inventer un univers visuel entier (jeu en pixels, foule miniature, tableau à palettes, affiche typographique, radiographie…) quand aucun modèle vidéo existant ne convient ou quand Hari demande « un style différent ». Fournit le temps, la voix, les sous-titres, les bruits, la planche et le rendu ; tout le reste s'écrit dans film.html.
---
# Vidéo libre : un film, un univers

Lot témoin : `CONTENT/2026-12-27_lot-cinq-styles/` (n°55 à 59), cinq styles sans rapport entre eux.

## Un dossier de film
- `contenu.json` : `voix`, `sous` (`/` = nouvel écran, `|` = ligne, `*mot*` = accent), `avant` (silence avant chaque phrase), `fin`, `bruits` (niveau de tous les bruitages, 1 par défaut ; 0.75 si la voix est couverte).
- `film.html` : toute l'image. Il importe `/libre/libre.js` et appelle `film({prepare(S,T){…}, image(t,S,T){…}})`.
- `sons.py` (facultatif) : un bruit = une fonction sans argument, avec `tt, no, bp, lp, nrm, SR` déjà là.

```html
<div id="sub"></div>
<script type="importmap">{"imports":{"three":"/papier/lib/three.module.js"}}</script>
<script type="module">
import {film,son,suite,seg,io,out,pose,rebond,cl,mix,alea,fr} from '/libre/libre.js';
film({ async prepare(S,T){ /* construire la scène ; son(S.hook,'pose',.7,panoramique) */ },
       image(t,S,T){ /* tout recalculer depuis t : le rendu se fait dans le désordre */ } });
</script>
```
`S.scene` et `S.scene_f` : début et fin de chaque phrase, calés sur la vraie voix. `T.total` : durée.
Polices : `/moteur/fonts/…`, `/papier/fonts/…`, ou un `.woff2` dans le dossier du film.

## Commandes
```bash
M=.claude/skills/video-libre
python3 -I .claude/skills/video-moteur/voix.py $D/contenu.json
node $M/rendre.cjs $D planche $D/planche.jpg --t 0 1.2 3 --col 6 --l 330     # --t c = une image par phrase
flock /tmp/render.lock node $M/rendre.cjs $D video $D/film.mp4                # un rendu à la fois
node $M/rendre.cjs $D son $D/film.mp4                                         # refait le son seul
node $M/rendre.cjs $D couverture $D/couverture.png --t 0.3
bash CONTENT/REELS_COMMUN/controle-reel.sh $D/film.mp4
```

## Ce qui reste signé Reflex IA, quel que soit l'univers
- **Orange #D97757 = ce que Claude trouve**, le mot accentué et le mot à commenter. Rien d'autre n'est orange.
- La vraie phrase à recopier, complète et immobile au moins 2,5 s.
- Un vrai test, une fausse piste, un retournement, une vérification faite par le spectateur.
- « Commente X », et une dernière image qui répond à la première.
- Voix A (Sadachbia enjouée), un geste = un bruit, aucune musique.

## Inventer un univers
1. Le style **montre le mécanisme** du sujet : une file de gens pour des messages, un train sans conducteur pour une tâche sans responsable.
2. Il n'a jamais servi (`CONTENT/REELS_FILE/registre.json`).
3. Il a son propre mouvement, sa propre matière, son propre bruit. Changer les couleurs ne suffit pas.
4. Fond coloré : ni tout blanc, ni tout noir.
5. Des chiffres à l'échelle : 23 personnes = 23 silhouettes.

## Texte oral (retours de Hari, 28/12/2026)
« Les animations sont géniales, mais à l'oral on ne comprend rien du sujet. » La voix se comprend **les yeux fermés**, comme si on parlait à un ami, **et** garde la structure de rétention (`HOOKS_RETENTION_2026.md`, script C « double retournement »).

| Moment | Rôle | Exemple (n°58) |
|---|---|---|
| 0–2,5 s | accroche : le problème, sujet nommé | Ton client ne te paie pas ? Regarde ton mail. |
| 2,5–9 s | la situation, puis « mais / sauf que » | Tu écris : désolé, pas urgent. Mais le pire, c'est ce que tu oublies : combien il te doit ! |
| 9–15 s | ce qu'on donne à Claude, ce qu'on lui demande | Donne ce mail à Claude. Dis-lui : enlève les excuses… |
| milieu | **relance** : une question qui rouvre la boucle | Mais du coup, est-ce que ton mail devient trop sec ? |
| 60–85 % | la réponse, avec une petite surprise | Non ! Il est presque deux fois plus court… |
| ensuite | le piège ou le geste | Un seul piège : vérifie que l'argent n'est pas déjà arrivé ! |
| fin | appel | Commente PAYÉ, je t'envoie le système à copier-coller. |

- Chaque plan est raconté : on dit ce qu'on est en train de voir.
- Phrases complètes, mots de tous les jours. Pas de mots isolés (« Dehors. », « Absent ! ») ni de formule qui suppose l'image vue.
- Même voix, même ton enjoué, même vitesse : seul le texte change.
- Montrer ce qu'on peut **créer ou faire** avec l'IA.

Refaire la voix d'un film fini sans toucher aux images : écrire `contenu-oral.json` (`voix`, `sous`, `debuts` en secondes, `role`), lancer `voix.py` dessus, puis `rendre.cjs … video`. Le minutage des images reste celui de `contenu.json`. Marche aussi avec video-papier.

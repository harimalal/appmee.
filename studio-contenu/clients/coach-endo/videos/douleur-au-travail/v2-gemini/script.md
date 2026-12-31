# Douleur au travail : que faire sur le moment — vidéo 9:16 (version dessin animé)

Sujet n°5. Durée : 48 s. Personnages : Léa (point de vue), Sofia, Marc, Karim.

Règles de mise en scène : un seul personnage par plan, changement de plan à chaque réplique.
Deux codes visuels : bulle blanche = ce qui est dit ; encadré vert manuscrit = ce que Léa pense.
Aucun conseil médical, aucune marque, aucun médicament.

| Plan | Temps (s) | Scène | Cadrage | Voix | Texte | Regard |
|---|---|---|---|---|---|---|
| 1 | 0,0–2,5 | Ouverture | Plan d'ensemble, rue | Titre | Mardi, 14h12 / Un open space. Une journée ordinaire. |  |
| 2 | 2,5–5,0 | Ouverture | Plan large en plongée | Léa (pensée) | Vu d'ici, je travaille. Comme tout le monde. | Ce qu'ils voient |
| 3 | 5,0–7,0 | La crise | Gros plan, contre-plongée légère | Léa (pensée) | 14h12. Ça recommence. | Ce que je vis |
| 4 | 7,0–9,0 | La crise | Insert sous le bureau | Léa (pensée) | Comme un poing qui se referme. | Ce que je vis |
| 5 | 9,0–11,0 | La collègue | Plan taille, contrechamp | Sofia | Tu as l'air fatiguée, toi. |  |
| 6 | 11,0–12,5 | La collègue | Plan moyen, vu de debout | Léa | Ça va, merci ! | Ce qu'ils voient |
| 7 | 12,5–15,0 | La collègue | Très gros plan | Léa (pensée) | Fatiguée… si c'était que ça. | Ce que je vis |
| 8 | 15,0–17,0 | La demande | Contre-plongée | Marc | Tu peux me finir ça pour 16 h ? |  |
| 9 | 17,0–18,5 | La demande | Plongée | Léa | Oui, bien sûr ! | Ce qu'ils voient |
| 10 | 18,5–21,0 | La demande | Par-dessus l'épaule, l'horloge | Léa (pensée) | Tenir jusqu'à 16 h. Une minute à la fois. | Ce que je vis |
| 11 | 21,0–23,5 | Le kit | Insert tiroir, vu de dessus | Léa (pensée) | Mon kit de poche. Personne ne sait qu'il existe. | Ce que je vis |
| 12 | 23,5–25,0 | La pause | Plan taille, angle 3/4 | Karim | Encore une pause ? |  |
| 13 | 25,0–26,5 | La pause | Plan moyen de 3/4 | Léa | Cinq minutes ! | Ce qu'ils voient |
| 14 | 26,5–28,5 | Le repli | De dos, couloir en perspective | Léa (pensée) | Marcher droit. Ne rien montrer. | Ce que je vis |
| 15 | 28,5–31,5 | Le repli | Plan large, salle calme | Léa (pensée) | Ici, personne ne regarde. Je peux respirer. | Ce que je vis |
| 16 | 31,5–34,0 | Le déclic | Plan rapproché | Léa (pensée) | Et si je le disais, tout simplement ? | Ce que je vis |
| 17 | 34,0–37,0 | La phrase | Plan taille face caméra | Léa | J'ai besoin de dix minutes. Je reprends à 15 h. |  |
| 18 | 37,0–39,0 | La phrase | Plan rapproché | Marc | Pas de souci. Prends-les. |  |
| 19 | 39,0–41,5 | Le soulagement | Très gros plan, lumière dorée | Léa (pensée) | C'était juste une phrase à dire. | Ce que je vis |
| 20 | 41,5–45,0 | Final | Regard caméra, fin de journée | Phrase de fin | La douleur n'a pas besoin d'être visible pour être réelle. |  |
| 21 | 45,0–48,0 | Carton de fin | Carton | Carton | Douleur au travail : que faire sur le moment ? |  |

## Fichiers
- `storyboard-1.jpg` à `storyboard-3.jpg` : le storyboard.
- `animatique.mp4` : montage minuté sans son (léger zoom, apparition du texte).
- `plans/`, `decors/`, `personnages/` : images sans texte (Gemini via Picsart).
- `generateur/` : texte et montage. Polices Figtree, Bricolage Grotesque et Nothing You Could Do
  (paquets npm `@fontsource/*`) à copier dans ce dossier en `.woff2`, puis `node render.js && python3 anim.py`.

## Dessin animé sonorisé (`douleur-au-travail-dessin-anime.mp4`, 1 min 12)
Mêmes plans, avec voix, bouche calée sur la voix, clignements, petits gestes, caméra, effets, bruitages et sous-titres.
Deux répliques diffèrent du tableau : plan 1 « Mardi, 14 h 12. Une journée ordinaire. » ; plan 3 « Oh non… ça recommence. »

Voix : `edge-tts` (service Microsoft gratuit). Licence incertaine pour une publication : remplacer par de vraies voix
ou une voix sous licence avant diffusion (déposer les nouveaux `.wav` dans `film/voix/`).

Refaire (dans `film/`) : `python3 tts.py` (voix et minutage), `python3 film.py`, `python3 son.py`, puis
`ffmpeg -i muet.mp4 -i mix.wav -c:v copy -af loudnorm=I=-15 -ar 48000 -c:a aac final.mp4`. Police : Inter.

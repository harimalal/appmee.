---
name: video-papier
description: Modèle vidéo « papier découpé » : un petit film en collage animé, en vraie 3D de feuilles, avec une troupe d'objets qui marchent sur des jambes (réveil, portefeuille, téléphone, œil à chapeau melon, colis, appareil photo…). À utiliser quand Hari veut de la surprise, une intrigue, le style carton ou journal découpé, ou pour raconter un vrai test avec un suspect, une fausse piste et une chute. Porte la signature visuelle Reflex IA.
---

# Vidéo papier : une intrigue, une troupe, une vraie démonstration

> **Un style parmi d'autres, jamais celui par défaut** (Hari, 28/12/2026) : à prendre seulement quand Hari le demande ou que le sujet l'impose.

Demande de Hari (27/12/2026) : « surprends-moi », style carton ou journal découpé, plus de mouvement et d'histoire, **« il faut que tu gardes une signature visuelle »**, ni tout blanc ni tout noir. Lot témoin : `CONTENT/2026-12-27_lot-papier-intrigues/` (n°50 à 54).

## La signature (ne change jamais)
- Papier découpé, trame d'imprimerie, ombres portées, bords coupés aux ciseaux.
- **Des objets sur jambes** jouent l'histoire. Leur pas suit la distance parcourue.
- **Orange #D97757 = ce que Claude trouve**, le titre et le mot à commenter. Rien d'autre.
- Fiche Claude identique d'un film à l'autre, phrase tapée lettre par lettre.
- Sous-titres tapés sur bandes, coupon final « Commente X », dernière image qui répond à la première.
- Un fond coloré par film (vert d'eau, rose, bleu, jaune, lilas), une couleur de sol plus foncée.

## La recette d'histoire
1. **Une question ou une accusation** (2 s) : l'objet fautif s'enfuit déjà.
2. La vraie phrase à recopier, **complète à l'écran au moins 2,5 s**.
3. Une fausse piste, traitée sérieusement (le prix, la pub, « c'est large »).
4. Le retournement, avec un geste physique et un son.
5. Le résultat du vrai test, puis ce qu'il faut vérifier soi-même.
6. Le mot à commenter.
Une métaphore ne passe que si elle **montre le mécanisme** : la tour du n°54 est à l'échelle (1 jour = 23 px), l'escalier du n°53 aussi (12, 19, 29 €).

## Choisir le sujet
Il faut les quatre, sinon prendre un autre modèle (`video-ecran-biais` pour une démonstration à l'écran) :
1. Un coupable, un départ, un oubli ou un compte à rebours : quelque chose **manque ou s'enfuit**.
2. Une fausse piste que le spectateur croit aussi.
3. Un vrai test faisable avec Claude, sur des données inventées et signalées comme telles.
4. Un objet qui peut jouer le rôle principal.
Exemples de Hari : business en ligne, coaching, formation, e-commerce, freelance, startup solo. **Jamais** artisan, chantier ni commerce de quartier. Sujets faits et réserve : `references/sujets.md`.

## Du sujet à la livraison
1. **Test d'abord** : faire la demande à Claude pour de vrai, garder l'entrée et la réponse dans `preuves/`. Tout chiffre à l'écran vient de là.
2. **Texte** : voix ≤ 38 s, accroche ≤ 2,5 s, « tu » avant « je », onze phrases courtes au plus.
3. **Voix** : voix A (Sadachbia enjouée), une prise. Pas de musique. Fin coupée sur un vrai silence.
4. **Planche** 12 à 18 images : la relire avant le rendu, chaque image doit se comprendre sans le son.
5. **Rendu**, puis `controle-reel.sh` = PASSE (−14 LUFS, aucun gel de plus de 3 s).
6. **Critique** : agent `reel-critique`, qui reçoit le film sans les intentions. Corriger une fois ce qu'il signale.
7. **Livraison** : MP4 et couverture dans `CONTENT/REELS_INSTAGRAM/`, `INDEX.md`, `registre.json` (modèle : `work/livrer.py` du lot témoin).
8. **Légende** courte : accroche, ce qu'on apprend, « Commente X, je t'envoie la phrase », précision « inventé, vrai test », 3 autres premières lignes, 5 hashtags. Page ressource promise dans `ressources/`.
9. **Rangement** : Notion « Publications réseaux Reflex IA » (statut « À valider », jamais « Validé ») et cockpit, projet « Création de contenu ». Rien n'est publié sans l'accord de Hari.

## Produire
```bash
D=CONTENT/<lot>/<film>            # contenu.json (voix, sous, avant), papiers.html, film.js
python3 -I .claude/skills/video-moteur/voix.py $D/contenu.json      # un seul appel payant tant que le texte ne change pas
node .claude/skills/video-papier/rendre.cjs $D planche p.jpg --t 0 1.2 3 --col 6 --l 330
node .claude/skills/video-papier/rendre.cjs $D video $D/film.mp4     # environ 3 min pour 30 s, 4 cœurs ; un rendu à la fois
node .claude/skills/video-papier/rendre.cjs $D couverture c.png --t 0.3
node .claude/skills/video-papier/rendre.cjs $D son $D/film.mp4       # refait le son seul
bash CONTENT/REELS_COMMUN/controle-reel.sh $D/film.mp4
```
« À VÉRIFIER » dans le journal de voix : `force_end` dans `contenu.json` (instant du silence), sans nouvel appel.

## Couverture seule, pour n'importe quel reel
Fond uni en deux tons, un titre, une image qui montre le concept. Plusieurs couvertures dans un même `film.js`, une par seconde : `CONTENT/2026-12-28_couvertures-papier/`.
Vérifier : titre au-dessus de l'image sans la toucher, jambes accrochées au corps (`ecart`, `enfonce`), rien de coupé dans le recadrage 3:4 (y de 240 à 1680).

## Écrire un film
`film.js` exporte `fond` et une fonction `(S,T)` ; `S.scene` et `S.scene_f` donnent début et fin de chaque phrase. Coordonnées en pixels d'écran.
- `obj(nom,{x,y,w,r,z,rang,entre:[t,dx,dy,durée,son],sort:[…],k:[[t,durée,{props},allure]]})` : une feuille.
- `perso(nom,{w,hj,sol,k})` : la même sur jambes ; `trepigne`, `saut`, `tete`, `sens`. Le `reveil` a ses aiguilles.
- `lettres:true` + `p` : texte tapé. `souligne`, `fil` : traits. `aplat` : sol, décor. `camera`, `son`.
- Accordéon : `fn:(o,s)=>o.f.accordeon(6,s.a,'y')`.
Troupe : colis, appareil, oeil, telephone, combine, portefeuille, piece, reveil, sac, main_g, main_d, doigt, geste, tasse, ordi, perroquet, rouleau, presse. Nouvelle pièce : `src-images/gen-img.py` puis `decoupe.py`.

**Le texte dit** s'écrit avec le skill `script-ami` : parler comme à un ami, structure de rétention, chaque plan raconté, fin « Commente X, je t'envoie le système à copier-coller ».

## Pièges déjà payés
- `rang` explicite dès que deux feuilles se croisent, 31 rangs au plus à l'image.
- Les bras entrent par un bord et leur manche reste hors cadre.
- Rien d'important sous y = 1430 ; sous-titres centrés à 1512. Pas de zoom au-dessus de 1,05 si le bas du décor est haut.
- Feuille de largeur fixe = texte coupé : laisser la largeur libre, `white-space:nowrap`, et donner `w` dans `obj`.
- Un trait posé sur une feuille part avec elle (`dy`, `dx`).
- Une étiquette ne cache jamais la valeur qu'elle commente.

## Ce que les critiques ont fait corriger (n°51 à 54)
- **Phrase à recopier** : complète et immobile 2,5 à 3 s ; taper plus vite plutôt que rester moins longtemps.
- **La main du spectateur coche**, pas Claude : la vérification lui appartient.
- **Unités écrites** : « jours ouvrés », « par mois », « il en faut 39, il en reste 35 ». Un nombre seul ne se comprend pas.
- **Étiquettes et personnages à côté** de la pile ou de la page, jamais dessus.
- Quand une feuille quitterait le cadre en passant sur les sous-titres, la faire entrer ou sortir **par le côté**.
- Les 220 px du haut sont couverts par Instagram : ni titre ni chiffre là.
- Un personnage qui s'en va sort **vraiment** du cadre.
- Pas de « déjà », « juste », « enfin » que l'image contredit.

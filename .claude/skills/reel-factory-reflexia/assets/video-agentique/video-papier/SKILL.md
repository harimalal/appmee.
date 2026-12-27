---
name: video-papier
description: Modèle vidéo « papier découpé » : un petit film en collage animé, en vraie 3D de feuilles, avec une troupe d'objets qui marchent sur des jambes (réveil, portefeuille, téléphone, œil à chapeau melon, colis, appareil photo…). À utiliser quand Hari veut de la surprise, une intrigue, le style carton ou journal découpé, ou pour raconter un vrai test avec un suspect, une fausse piste et une chute. Porte la signature visuelle Reflex IA.
---

# Vidéo papier : une intrigue, une troupe, une vraie démonstration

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
Une métaphore ne passe que si elle **montre le mécanisme** : la tour du n°54 est à l'échelle (1 jour = 24 px), l'escalier du n°53 aussi (12, 19, 29 €).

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

## Écrire un film
`film.js` exporte `fond` et une fonction `(S,T)` ; `S.scene` et `S.scene_f` donnent début et fin de chaque phrase. Coordonnées en pixels d'écran.
- `obj(nom,{x,y,w,r,z,rang,entre:[t,dx,dy,durée,son],sort:[…],k:[[t,durée,{props},allure]]})` : une feuille.
- `perso(nom,{w,hj,sol,k})` : la même sur jambes ; `trepigne`, `saut`, `tete`, `sens`. Le `reveil` a ses aiguilles.
- `lettres:true` + `p` : texte tapé. `souligne`, `fil` : traits. `aplat` : sol, décor. `camera`, `son`.
- Accordéon : `fn:(o,s)=>o.f.accordeon(6,s.a,'y')`.
Troupe : colis, appareil, oeil, telephone, combine, portefeuille, piece, reveil, sac, main_g, main_d, doigt, geste, tasse. Nouvelle pièce : `src-images/gen-img.py` puis `decoupe.py`.

## Pièges déjà payés
- `rang` explicite dès que deux feuilles se croisent, 31 rangs au plus à l'image.
- Les bras entrent par un bord et leur manche reste hors cadre.
- Rien d'important sous y = 1430 ; sous-titres centrés à 1512. Pas de zoom au-dessus de 1,05 si le bas du décor est haut.
- Feuille de largeur fixe = texte coupé : laisser la largeur libre, `white-space:nowrap`, et donner `w` dans `obj`.
- Un trait posé sur une feuille part avec elle (`dy`, `dx`).
- Une étiquette ne cache jamais la valeur qu'elle commente.

---
name: video-camera-devant
description: Modèle vidéo « caméra + motion devant » : la personne reste plein cadre et un tableau se remplit devant elle. Deux modes : « colonnes » (deux colonnes masquées qui se dévoilent) et « classement » (cartes en pixels, compte à rebours jusqu'au n° 1). À utiliser pour des oppositions, des équivalences, des phrases à dire ou ne pas dire, un top, sur n'importe quel sujet.
---

# Modèle « camera-devant »

## Quand le choisir
`colonnes` : tu veux / il te faut, avant / après, dis / ne dis pas. `classement` : un top fondé sur **une mesure**.

## Ce que montrent les références
Réf. 17 (17 s, colonnes : six phrases sur le même moule) et 18 (12 s, classement sans voix, la personne dort : le décalage fait rester).

**Pourquoi on reste :** Les barres cachent la suite : tout le monde devine, puis vérifie. Même moule à chaque ligne, donc zéro effort.

**Déroulé :** Colonnes : 2 à 3 s par ligne, la gauche puis la droite. Classement : 1,15 s par carte, les pixels se dissolvent, le chiffre monte.

**Notre touche :** Colonnes : l'influx traverse de la gauche à la droite et fait sauter la barre. Classement : l'escalier du bas grandit jusqu'au n° 1.

## Accroches qui vont avec
- Si tu veux [A], il te faut [B]
- Ne dis pas [A]. Dis [B].
- Les [N] [choses], classées par [mesure]

Elles viennent des références ou de leur moule. L'agent `expert-hook` les adapte au sujet et en propose trois rivales.

## Le contenu à écrire
**Colonnes** : `gauche`, `droite` (`*mot*` en couleur), `lignes[]` = `[gauche, droite]`, 4 à 6 lignes de 17 signes, `voix` `l1`…, `pivot` (0 à 1 : moment où la droite s'ouvre).

**Classement** (`"mode":"classement"`) : `titre`, `critere`, `unite`, `rangs[]` du **dernier au premier** = `{nom, icone, valeur, note}`, 5 à 10.

`camera` : ta vidéo ; ou `decor` : une photo.

## Règles du modèle
- Un classement cite sa mesure et sa date à l'écran ; ex æquo signalés.
- Le visage reste dégagé : le tableau commence à y = 930 (`y` pour changer).

## Commandes
```bash
cd .claude/skills/video-moteur
node rendre.cjs <contenu.json> verifier            # lisibilité, boucle, chiffres sans source : doit dire PASSE
node rendre.cjs <contenu.json> planche --n 12      # planche à montrer à Hari AVANT toute voix ou vidéo
python3 -I voix.py <contenu.json>                  # si le contenu a une « voix » : les images se calent dessus
node rendre.cjs <contenu.json> video               # seulement après validation de la planche
```
Partir d'un exemple : `exemples/`. Règles communes, thèmes, icônes : skill `video-moteur`.

---
name: presentateur-reflexia
description: Use when producing or editing any Reflex IA reel, short or TikTok — Hari wants the validated animated presenter (illustrated man with podcast mic) in the bottom third of every next video — or when asked for « le présentateur », « le bonhomme », « le petit personnage qui parle en bas », lip-sync, gestes, or a change of polo colour.
---

# Présentateur Reflex IA

Personnage dessiné, bouche calée sur la voix, gestes, clignements, tantôt à gauche tantôt à droite.
**Validé par Hari le 28/12/2026 (« c'est parfait, utilise-les pour les prochaines vidéos ») : il va sur toutes les nouvelles vidéos**, sauf avis contraire de Hari. Ne pas le redessiner.

## Place à laisser dans la vidéo (à régler AVANT de fabriquer le fond)
- Le présentateur occupe **tout ce qui est sous y = 1250** (image 1080×1920), d'un côté puis de l'autre.
- Titres, chiffres, captures : **au-dessus de y = 1230**.
- **Sous-titres : jamais dans le fond.** Fabriquer le fond sans sous-titres ; le moteur les pose lui-même.

## Sous-titres (règle de Hari, 28/12/2026)
- En bas, **devant le présentateur** (y = 1660). Ne jamais les déplacer ailleurs.
- **Une ligne, jamais deux** : le moteur découpe le texte.
- **Toujours sur fond noir, les lettres passent du blanc au jaune une par une** (`"sous_titres": "couleur"`, par défaut).
  Choisi par Hari le 28/12/2026 ; le cadre qui glisse sur les lettres est **refusé**, ne pas le reproposer.
- Le texte de chaque phrase va dans `phrases[].texte`, exactement comme il est dit.

## Utiliser
```bash
K=.claude/skills/presentateur-reflexia/scripts
python3 $K/presentateur.py travail.json controle --images 0.6 3 6 9   # d'abord, et regarder
python3 $K/presentateur.py travail.json sortie.mp4                    # puis la vidéo
```
`travail.json` (chemins relatifs à ce fichier) :
```json
{"voix": "voix.wav", "fond": "fond.mp4", "polo": "bordeaux",
 "sous_titres": "couleur",
 "phrases": [{"debut": 0.0, "humeur": "accroche", "texte": "Tu veux gagner du temps ?"},
             {"debut": 2.75, "humeur": "etapes", "texte": "Une tâche, une phrase à Claude, et c'est fait."},
             {"debut": 5.5, "humeur": "negation", "texte": "Et tu n'as rien à coder."},
             {"debut": 8.1, "humeur": "appel", "texte": "Allez, à toi de jouer !"}]}
```
| Clé | Valeurs |
|---|---|
| `voix` | piste **parlée** de la vidéo, alignée à 0 s (elle anime la bouche, elle n'est pas recoupée) |
| `fond` | vidéo, image ou couleur `#rrggbb` ; une vidéo garde sa durée et **son propre son** (`"son": "voix"` pour le remplacer) |
| `polo` | `marine` · `noir` · `bordeaux` · `vert` · `anthracite` — **une couleur différente de la vidéo précédente** |
| `phrases` | facultatif : sans lui, les reprises après silence et les humeurs sont devinées (affichées, à relire) |
| `humeur` | `accroche` · `etapes` · `explication` · `negation` (tête qui dit non) · `affirmation` · `calme` (mains parfois cachées) · `appel` (pouce, hochement) |
| `cote`, `gestes` | facultatifs par phrase : `"g"`/`"d"` ; `[["index", 0], ["deux", 1.0]]` (pose, secondes après le début) |

Poses : `repos mi index paume deux pouce mains jointes ouvert montre menton surprise trois croise`.

## Gestes et visage (validé par Hari le 29/12/2026 : « c'est parfait »)
**Le personnage** : charismatique, droit, viril, posé, très pédagogue et avenant. Aucun geste trop féminin.
- **Un changement de bras toutes les 5 à 6 secondes** (`TENUE`), jamais toutes les 1 à 2 secondes (refusé). Seuls un chiffre et l'appel final changent le geste plus tôt.
- **Les doigts suivent le texte** : un (`index`), deux, trois (`CHIFFRES`).
- Rotation : main sur la poitrine, mains jointes, paumes ouvertes, bras croisés, main au menton, repos ; pouce pour l'appel.
- `montre`, `surprise`, `mains` : gardés, mais hors rotation (à demander par `gestes` seulement). Refusés : poing, stop, pince, doigt vers le bas.
- Visage (calculé) : surprise, sourire des yeux, doute, réflexion, sérieux ; il suit chaque phrase, même quand les bras ne bougent pas.
- `menton` : la main est protégée de la bouche animée (`MAIN_MENTON`) et la tête bouge peu.

## Contrôle avant livraison
1. La sortie dit « déformation : aucun repli » (sinon : doigts ou traits dédoublés). « À CORRIGER {'mi'} » = un bras qui se lève pile au début d'une phrase : décaler ce geste de 0,3 à 0,8 s dans `gestes` (`[["index", 0.8]]`) et refaire le présentateur seul ; l'instant fautif se trouve avec `--images`, un passage de bras à la fois.
2. Images de contrôle regardées : sous-titres sur une ligne, synchrones ; aucun autre texte caché, bas du buste hors champ, cinq doigts.
3. **Logo figé** : couronne à la hauteur du bouton du milieu, à l'aplomb de la pointe du col, jamais déplacé d'une pose à l'autre. Une main qui passe est devant lui (accepté par Hari).
4. **Bouche** : une seule moustache, aucun trait de pli au-dessus de la barbe (`PLIS` et `CADRE` dans `presentateur.py`).

## Règles de Hari (chacune vient d'un refus)
| Règle | Refusé |
|---|---|
| Tiers bas, bas du buste jamais visible | trop grand, buste coupé visible |
| Mains toujours attachées : images complètes | mains en pièces détachées |
| Même dessin partout : nouvelle pose = image éditée à partir de `assets/poses/repos.png` | bras dessinés par le code |
| Bras fins, quelques traits de muscle | bras gonflés |
| Lèvres du modèle n°05 (`assets/bouches/`) | lèvres trop claires |
| Polo à col, couleur unie foncée, petit R doré, micro podcast | motifs, croix, col blanc, gros logo |
| Fabrication locale ou Google peu cher ; pas de vidIQ pour lui | animation vidIQ |

## Couverture et mur de publication
Titre et sujet dans le carré central (y 420 à 1500), marges de 60 px : le mur Instagram coupe le haut et le bas (3:4 : y 240 à 1680 ; ancien carré : y 420 à 1500). Modèle et contrôle : `CONTENT/2026-12-28_lot-presentateur/couvertures/couvertures.cjs`.

## Nouvelle pose
`python3 $K/generer-pose.py nom "…"` (≈ 0,034 $), regarder l'image, ajouter `(coude, main)` en pixels 896×1200 dans `BRAS` et la pose dans une humeur de `HUMEURS`, puis relancer les images de contrôle.

Dépendances : Python (cv2, numpy, PIL, fontTools), ffmpeg, Node + Playwright. Police Cinzel Decorative (licence OFL jointe).

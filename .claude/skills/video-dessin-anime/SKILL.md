---
name: video-dessin-anime
description: Toute la chaîne d'une vidéo dessin animé 9:16 (Reel, TikTok) du point de vue d'une personne - sujet, texte, images, voix jouées, bouche synchronisée, caméra, bruitages, sous-titres, CTA, livraison. À utiliser pour « fais la vidéo de ce sujet », « un dessin animé sur… », « épisode suivant », les vidéos coach-endo.
---

# Vidéo dessin animé, du sujet à la livraison (un épisode = un dossier + `episode.json`)

**Dernière validation de Hari (31/12/2026, « validé 100 % »)** : `serie-3`, épisode `refuser-afterwork`. À reprendre sur
toutes les prochaines vidéos : première phrase, sous-titres qui défilent, voix fixes du bon sexe. Seul reproche, à corriger
dès le prochain épisode : les lieux (voir « Un lieu par épisode »).

**Référence actuelle, validée par Hari (« très bien ») : la série 2**, dans `studio-contenu/clients/coach-endo/videos/` :
`fatigue`, `cycle-planning`, `deplacement-pro`, `open-space`, `on-ne-me-croit-pas` (`<sujet>-v2.mp4`). Partir de là :
rendu, trait, voix, mixage, CTA. Les deux premières vidéos (`douleur-au-travail`, `excuses-douleur`) ont l'ancien rendu
et l'ancien CTA : ne pas les copier.

**Nouvel épisode, le plus court chemin** : ajouter l'épisode dans `serie-2/episodes.py` (textes, plans, tenue, couleurs) →
devis et « go » pour les images manquantes → `python3 serie-2/episodes.py` (écrit les `episode.json`) → étapes 3 à 8.

## Consignes de mise en scène (Hari, 31/12/2026) : elles priment sur les règles plus bas qui disent le contraire
Le dessin et la durée courte sont validés. À changer dès le prochain épisode :
- **Une image neuve par plan.** Aucune image ne revient deux fois dans une vidéo, ni recyclage visible d'un épisode à
  l'autre (la carte de fin reste). Devis et « go » comme d'habitude.
- **Beaucoup d'échanges, les personnages ensemble dans le cadre** : on se répond, on se voit, pas un visage seul par réplique.
- **Plusieurs lieux** : l'histoire se déplace ; dans chaque scène, ceux qui se parlent sont au même endroit, ensemble.
- **Une histoire qui tourne** : des rebondissements, du mouvement. Sortir du schéma « elle a mal au travail, le travail
  ralentit, le responsable comprend » : famille, proches, amis, soin, hors du bureau.

- **Titre de la première image dans un encart façon Instagram** : `"encart": "blanc"` (texte noir) ou `"noir"` (texte
  blanc) dans `episode.json`. Vaut pour toutes les vidéos. **Toujours montrer une planche avant de relancer un rendu.**
  Hari (31/12/2026) : pas de nouveau rendu des vidéos déjà faites, l'encart sert de **couverture** dans la Content
  Factory (fond noir par défaut, `crop=1080:1350:0:190` sur la première image).

Épisode modèle : `serie-3/regles.py` (mère et fille, repères des visages dans `serie-3/visages-regles.json`).
- **Images** : une image de base par lieu à partir des fiches, puis les autres plans du lieu à partir de cette base
  (personnages et décor restent les mêmes).
- **Deux personnages dans l'image** : mode `duo` dans `masques/modes.json` (les autres modes ratent un des deux pulls),
  et retirer les zones sans personnage (table, ciel). Vérifier le début et la fin de chaque plan.
- **Voix** : des consignes de jeu neutres dès le premier essai ; « la voix basse, elle a mal » a donné onze prises
  toutes jouées. Compter 2 à 3 minutes par réplique.

## Les deux arrêts obligatoires
1. **Avant toute génération d'image** (demande de Hari) : annoncer le modèle, le coût unitaire (`picsart_preflight`,
   gratuit), le nombre d'images prévu, le total, et une alternative moins chère. Attendre le « go ».
2. **Texte validé avant de générer images et voix.**

## Rendu demandé par Hari (30/12/2026) : à appliquer à chaque épisode
- **Réaliste, sans exagérer.** Pas de cernes ni de visage marqué (« on dirait qu'elle est battue »), expressions retenues.
- **Un seul sujet par vidéo**, une vraie situation du quotidien, tenue du début à la fin. Pas toujours la fatigue.
- **Rendu BD, légèrement plus vif** (Hari, 31/12/2026, sur « dire-ou-taire ») : `"vif": 1.0` dans **chaque** nouvel
  `episode.json` (couleurs et contraste relevés au montage, décor pâle réchauffé, dessin inchangé, carte de fin telle
  quelle). Comparer avec `refuser-afterwork` avant de livrer : une vidéo pâle à côté est un échec.
- **Deux personnages sur une image** : `pull_zone` sur le plan, sinon la tenue de Léa reteint aussi la cravate de Marc.
- **Couleurs variées** : jamais du vert et du jaune partout, vif sans être criard. La tenue et
  l'accent changent à chaque épisode : `"pull": [r,g,b]` reteint le pull de Léa sans nouvelle image, `"couleurs"`
  (`fonce`, `accent`, `clair`) règle l'habillage.
- **Décors dessin animé**, au trait, pas peints.
- **Trait épais sur les personnages** (demande de Hari), décor au trait fin : `"trait": 2.5`. Avant le rendu :
  `python3 $S/masques.py <dossier>/images/plans`, regarder `masques/planche.jpg`, corriger `masques/modes.json`.
  Personnage vu de loin : `trait` plus petit sur le plan (1.6 à 2.1). Gratuit, aucune image à regénérer.
- **Contour des personnages large** (Hari, 31/12/2026) : le demander dès la consigne d'image (`bold thick outlines on the
  character`, jamais `fine outlines`) et le garder au rendu (`"trait": 2.5` au moins).
- **Corps de la série 2, validé par Hari le 31/12/2026** : torse petit, rond et simple, grosse tête, aplats sans détail.
  Refusé : torse grand et détaillé, proportions réalistes (boutons, maille, épaules marquées). Nouveau personnage ou
  nouveau plan : **partir d'une image de la série 2 et ne changer que la tête, les cheveux et la couleur du haut**.
- **Trois accroches ensemble dès la première image** : ce qu'on voit (plan large, la main sur le ventre, le calendrier),
  le texte à l'écran, la voix. Le premier plan part du plan large et avance vers le visage. `accroche` : `|` coupe la ligne.
- Réglages des visages (bouche, yeux, sourcils, zoom) : `serie-2/visages.json`.
- **Masques** : dans `modes.json`, `[x0,y0,x1,y1]` retire une zone, un 5e nombre (`1`) l'ajoute. Un coin du pull qui garde
  l'ancienne couleur = un trou du masque : regarder le début ET la fin du plan, la caméra en montre plus ou moins.

## 1. Sujet
- **D'abord lire le registre Notion « Sujets vidéos endométriose (dessin animé) »** (Hari, 31/12/2026 : ne jamais
  refaire un sujet ni une situation). Base https://app.notion.com/p/447212171e44819cb267f0020fbe57e2, source
  `collection://44721217-1e44-8178-a9f0-000b9bd5941e`. Comparer la **situation** (lieu, déclencheur, demande, issue), pas
  seulement le titre : un carrousel existant ne veut pas dire que la situation est neuve. Prendre une ligne « À faire »,
  la passer « En cours » avec sa situation, puis « Fait » à la livraison.
- Prendre un sujet qui a déjà son carrousel (`studio-contenu/clients/coach-endo/carrousels/<sujet>/carrousel.json`) :
  le texte en vient, et le CTA renvoie vers un contenu qui existe.
- Déjà faits : `douleur-au-travail`, `excuses-douleur`, et les 5 de la série 2 ci-dessus. Idées suivantes : `studio-contenu/moteur/carrousel/skill-v2/sujets-a-venir.md`.

## 2. Texte
- **Toujours commencer par la situation ET l'état de la personne**, dès la première seconde, à la voix et à l'écran.
  Forme qui marche : la question qu'elle se pose (« Est-ce que je vais enfin passer une journée sans avoir mal ? »).
  Jamais une date, un décor ou un titre neutre en ouverture.
- Ordre : ① situation et état → ② le basculement → ③ ce que les autres voient → ④ ce qu'elle vit → ⑤ le geste ou l'outil
  → ⑥ la phrase qui change la suite → ⑦ soulagement → ⑧ CTA.
- **La première phrase** (Hari, 31/12/2026) : une seule, courte, ce que pense le personnage principal face à la
  situation (validée : « Quelle excuse je vais encore pouvoir trouver ? »). Le grand titre à l'écran plante la situation.
- **Un lieu par épisode** (Hari, 31/12/2026) : tous les personnages sont dans le même espace, y évoluent et s'y
  répondent. Pas une réplique au bureau et la réponse dehors. Changer de lieu seulement si tout le monde se déplace
  ensemble, et que ça se voit (plan d'ensemble).
  **Exception** : les souvenirs et les pensées du personnage principal peuvent montrer un autre lieu où il ou elle a vécu
  la situation ; ça doit se lire comme un souvenir (voix en pensée, habillage différent).
- **Tout le script d'abord** (Hari, 31/12/2026) : écrire en entier, plan par plan (lieu, qui est là, réplique, souvenir ou
  présent), et le faire valider avant de générer la moindre image.
- Une émotion par réplique, 12 mots au plus, du parlé, pas de phrase descriptive.
- **Planter le décor avec tout le monde** (Hari, 31/12/2026) : au début, et à chaque nouveau lieu, un **plan d'ensemble**
  avec toutes les personnes qui interviennent (qui est là, où, comment c'est disposé : bureau, sortie dans la rue,
  terrasse). Image générée avec les fiches en référence, petits personnages entiers ou à mi-corps, corps de la série 2.
  Le montage gratuit à partir des plans serrés ne marche pas (essayé : l'héroïne écrase les autres).
- Ensuite, un personnage par plan, nouveau plan à chaque réplique. 35 à 40 s, 11 à 14 plans. Aucune promesse de santé ni chiffre sans source.
- **CTA (Hari, 30/12/2026)** : plus de « Le même problème ? ». Affiché : « Endométriose / Kit complet en bio ». Dit par
  Léa : « Le kit complet est en bio, pour mieux gérer l'endométriose au quotidien. » `"carte_fin": {"image": "<plan du
  kit>", "lignes": ["Endométriose", "Kit complet en bio"], "sous": "Pour mieux gérer au quotidien",
  "bouton": "Lien en bio"}` ; dernier plan : `"fin": true`.

## 3. Images : d'abord la bibliothèque, ensuite seulement ce qui manque
- **Lire `videos/bibliotheque/planche.jpg` et `catalogue.json` avant tout devis** (description, lien hébergé, réglages
  bouche/yeux/sourcils déjà relevés). Après chaque épisode :
  `python3 $S/bibliotheque.py studio-contenu/clients/coach-endo/videos` puis compléter les descriptions.
- **Bureau, couloir, salle calme, rue : réutiliser les images existantes** (règle de Hari). Chaque vidéo apporte un
  décor neuf pour les scènes qui ne sont pas au bureau ; on ne génère que les plans qui manquent.
- **Mêmes personnages d'un épisode à l'autre** (Léa, Sofia, Marc, Karim) ; un nouveau rôle = une nouvelle fiche,
  ajoutée à la bibliothèque.
- Une image sert à plusieurs plans (autre cadrage, saut sur le visage, lumière par `humeur`) ; une phrase qui se répète
  (les excuses) garde exprès la même image. Repères : 3 images neuves pour l'épisode 2,
  environ 6 par vidéo pour la série 2 (30 images, 1 crédit pièce). **Valider le style sur 1 ou 2 images avant d'en lancer
  une série** : 34 crédits perdus sur un style refusé.
- Écrire dans `texte.md` la table « image → plans » avant de générer. Consignes prêtes : `references/images.md`.
- **Sans texte dans l'image**, bouche entière et dégagée, visage de face ou trois quarts, quart haut calme.
  Ni rose ni rouge ; tons naturels (voir « Rendu demandé »). Même trait que le rendu de référence, pas peint.
- Recadrer toute image neuve en **768×1376** avant de relever les coordonnées.

## 4. Voix (le point le plus jugé)
- Google Gemini TTS (`gemini-3.1-flash-tts-preview`, clé `GOOGLE_API_KEY`, quelques centimes par épisode),
  **une consigne de jeu par réplique** (`jeu` : émotion, intention). Jamais `edge-tts` (lente, sans émotion).
- **Léa : Autonoe.** « Intonation et émotion au maximum, mais pas exagérées, pas surjouées » : confidence sincère,
  jamais théâtrale, pas enjouée, sans mot ni cri ajouté. Reprendre le `jeu` de `personnages.lea` de la série 2.
- **Pas de voix surjouée ni de souffle** : écrire `jeu` avec des mots neutres (« d'un ton neutre et calme, comme un simple
  constat dit à une amie »). « Tendue », « blessée », « soulagée », « touchée » font surjouer. Réglage : `"prises": 11, "avis": 3, "sobre": true`.
  Jusqu'à onze prises, chacune notée trois fois (un seul avis varie trop), la meilleure est gardée. `sobre` coupe l'écho des
  pensées et les bruits d'air du mixage, qui s'entendent comme un souffle. Repère sur les voix seules : souffle ≤ 3 et
  surjeu ≤ 4 en moyenne ; mixage complet de la série 2 : souffle 3 à 6, surjeu 4 à 6. Ces notes varient d'une écoute à
  l'autre : elles servent à trier les prises, **c'est l'écoute de Hari qui valide**. Une réplique qui reste jouée : la
  reformuler en phrase simple (sans question, liste ni pause dramatique), et ne refaire que celle-là.
- **Une voix fixe par personnage, du bon sexe** (Hari, 31/12/2026) : voix d'homme pour un homme, de femme pour une femme,
  une voix différente par personne, la même d'un épisode à l'autre. Hommes : les voix de Reflex IA (Charon, Zubenelgenubi,
  Sadachbia, Umbriel). `voix.py` affiche la hauteur en Hz et signale une voix du mauvais sexe (homme > 175, femme < 145). Pour un même personnage,
  comparer les hauteurs d'une réplique à l'autre (écart visé < 30 Hz) et reprendre la prise qui sort du lot.
- Femmes : Léa Autonoe, Sofia Kore, Nadia Sulafat. Hommes : Marc Zubenelgenubi, Karim Charon, Thomas Sadachbia, Hugo Umbriel.
  Médecins Algieba et Gacrux. Catalogue et échantillons : `voix/CATALOGUE.md`. Autre voix : `voix.py casting <dossier> "<phrase>" Aoede,Autonoe,Leda`.
- `tempo` 1.06 ; les pauses de plus de 0,4 s sont raccourcies (`pause_max`) ; une réplique qui traîne : `tempo` 1.12 à
  1.22 sur le plan. Lire les durées affichées : plus de 0,5 s par mot = à reprendre.
- Le son **tel qu'il est monté** est transcrit ; corriger toute « ALERTE » et tout mot ajouté (« Ah », « Hey »)
  en supprimant la prise dans `brut/` (`NN-…-garde.wav` = prise retenue, seule committée) pour la regénérer.

## 5. Animation
- **Ne jamais déformer le corps ni le décor** (mains, tête, respiration) : le décor bouge avec, et ça se voit.
- Bougent : la bouche, les clignements, un léger lever de sourcil, la caméra (avancées, sauts sur le visage), de petits effets.
- La bouche est le **dessin d'origine** resserré ou ouvert (`type` : `ouverte`, `sourire`, `ligne`), jamais une bouche collée.
- Police Inter normale, sous-titres sur toute la voix avec le nom de qui parle, étiquettes « Ce que je vis » /
  « Ce qu'ils voient ».
- **Sous-titres qui défilent** (Hari, 31/12/2026), style par défaut de `film.py`.
  Une seule ligne, le mot prononcé en jaune avec un petit rebond. Les instants des mots viennent de `aligne.py`
  (`pip install pocketsphinx`, `apt-get install espeak-ng`) ; si `voix.py` écrit « alignement indisponible », le dire.
  Morceaux de `st` courts (≤ 35 caractères) pour tenir sur la ligne sans rapetisser.

- **Visage bas dans un plan d'ensemble** : `"sous_y": 1700` sur le plan descend le sous-titre sous le menton (défaut 1540).
- **Pensée sur un dessin à bouche ouverte** : donner `bouche` et `"bouche_fermee": true`.
- **Objet à maille fine** (bouillotte en laine) : `"trait": 1.2` sur le plan, sinon il noircit par taches.

## 6. Produire
```bash
export PYTHONDONTWRITEBYTECODE=1
S=.claude/skills/video-dessin-anime/scripts
pip install -q pocketsphinx; which espeak-ng || apt-get install -y -q espeak-ng   # calage des sous-titres
python3 $S/voix.py <dossier>/episode.json <dossier>   # payant à la réplique, en cache dans brut/
python3 $S/film.py <dossier>/episode.json <dossier>   # image (ajouter des numéros pour refaire des plans)
python3 $S/son.py  <dossier>/episode.json <dossier>   # son et montage -> final.mp4
```
`episode.json` : `titre`, `images` (dossier ; `".."` permet de piocher dans tous les épisodes), `accroche`, `modele_voix`, `tempo`, `personnages` (nom, voix, jeu),
`carte_fin`, `plans` : `img`, `repliques` (`qui`, `jeu`, `st` = sous-titres, `pensee`), `cam` (2 cadrages `[zoom, x, y]`,
ou 4 avec `saut` = mot), `bouche` (`c`, `er`, `a`, `type` ; `g` pour une ligne ; `peau` et `forme` 6 pour une bouche entourée de barbe ; `min`/`max` pour un sourire ; `marge` 25 si le contour
de l'ancienne bouche reste visible à la fermeture), `yeux` (`clin: false` pour couper les clignements),
`sourcils`, `effets`, `bulles`, `tag` (`vis`/`voit`), `amb` (dont `train`), `musique`, `humeur`. Coordonnées en pixels de l'image (768×1376).

## 7. Contrôles avant livraison
1. Planche des bouches à tous les niveaux pour chaque plan qui parle : aucun trait parasite.
2. Planche contact (`fps=1/2.4,tile=7x4`) : accroche, sous-titres, cadrages, CTA, rien de coupé.
3. Transcriptions sans alerte ; volume autour de -15 LUFS.
4. Dire à Hari ce qui n'a pas été écouté, et nommer les répliques les plus faibles.
5. Une fois une version validée, ne plus y toucher sans demande.

## 8. Livrer
Envoyer le `.mp4` (`SendUserFile`), committer le dossier (le `.gitignore` de la référence écarte les fichiers de travail),
pousser, puis cockpit (`cockpit-db`) : ligne `deliverables` (`project_id = 'endoreconversion'`) et étapes faites.

**Puis Content Factory** (artefact `fa69a704-b068-4038-a6aa-cb99bfb5f612`, base `contents`), une fiche par réseau :
Instagram, Facebook, LinkedIn, TikTok, YouTube.
1. Légendes dans `serie-2/legendes.py` (modèle à copier) : texte écrit pour chaque réseau, au « vous », avec le geste ou la
   phrase à retenir, une question, le kit, la mention « Informations générales… », 3 à 5 mots-dièse. `legendes.md` pour relire.
   Lien du kit : en bio (Instagram, TikTok), en premier commentaire (Facebook, LinkedIn), page de la chaîne (YouTube, avec titre).
2. Couverture : `crop=1080:1350:0:200` sur une image du début, accroche entière et yeux ouverts.
3. Copier vidéos et couvertures dans le scratchpad (l'envoi refuse le chemin du dépôt), `upload_asset`, noter les identifiants
   dans `medias.json`, `legendes.py medias.json <dossier>`, puis `db_write_files`. Statut `a_valider`, `dueAt` vide sans date donnée.

## 9. Passer à l'échelle (à valider par Hari)
Fiches personnages en calques (4 bouches, 3 expressions, décor à part) ; bibliothèque de décors (bureau, repos, chambre,
salon, rue, transports, cabinet, cuisine) ; textes validés par lots de 5 ; mesurer la rétention après 3 publications.

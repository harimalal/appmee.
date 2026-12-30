# Content Factory — fiche de reprise

Artefact privé : https://claude.ai/artifact/XvUho84XNLTB964Ek15897 (slug fa69a704-b068-4038-a6aa-cb99bfb5f612).
Source de la page : `reprise/content-factory/index.html`. Les données sont dans la base de l'artefact, pas dans git.

## Décisions de Hari
- Content Factory porte les visuels (proposés, générés, finalisés), la validation et la trace de tous les sujets.
- Notion garde les fiches texte (captions, tags). Pas d'image dans Notion : pas un problème.
- Jamais de doublon : une fiche par contenu, un sujet une seule fois par compte.
- Pas d'anciennes versions : une modification remplace, puis repasse « À valider ».
- Textes prêts tels qu'ils sont publiés (titre compris), structure compatible Buffer.
- Style Reflex IA, contours noirs, finition premium (demande 10/10). Réseau montré par son logo seul. Pages de carrousel numérotées. Libellés sur une ligne. Une page par compte, sans menu déroulant.

## Import du 30/12/2026 (219 contenus, tous « À valider »)
- Reflex IA Instagram : 86 reels, 5 carrousels (+ le reel 40 déjà en place). ArtEasy : 67 carrousels et 12 images Instagram, 32 PDF et 17 textes LinkedIn.
- Écartés : reels 35 et 36 (refusés), 10 contenus ArtEasy déjà publiés sur Instagram, brouillons incomplets.
- Sans date (140) : date passée dans Notion, à replanifier.
- À régler : 20 contenus ArtEasy (séries N09 à N29, pubs, lifestyle) sans légende ; `ae-li43` et `ae-li55` commencent par la même phrase ; piliers et sujets non renseignés sur les contenus importés.
- Carrousels 22 et 29 : dernière version des slides Picsart retenue.
- Images de carrousel : une planche JPEG par contenu, référencée `<asset>#page/total/largeur/hauteur`.

## Base de l'artefact
- `accounts` : brand, network ('' = à définir), order, mission, pillars[].
- `topics` : account, pillar, title, source (stock|manuel|recherche), wanted, createdAt.
- `contents` : brand, network, format, dueAt, title, text, docTitle, firstComment, media[], poster, pillar, status (a_valider|modif|valide), comment.
- `requests` : recherches de sujets demandées (status a_faire), traitées quand Hari dit « lance les recherches ».

## À faire
- Relier Notion (bases « Publications réseaux Reflex IA » et « Contenus Arteasy ») : un identifiant de page Notion par fiche pour éviter les doublons. Importer ensuite les sujets existants.
- Brancher Buffer (pas connecté).
- EndoReconversion : Instagram, LinkedIn, Facebook, avec une liste de sujets commune (champ `topicsOf`). Novolens : LinkedIn (carrousels, posts ; vidéos courtes plus tard). CosmeticMania : Instagram (carrousels, posts image).
- Piliers de Novolens et CosmeticMania : propositions de Claude, acceptées le 29/12/2026.

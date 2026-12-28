---
name: video-agentique
description: Système agentique vidéo de Reflex IA. À utiliser dès que Hari donne une thématique et veut une ou plusieurs vidéos (« fais-moi des vidéos sur X », « produis à la volée », « décline ce sujet », « un lot sur… »), ou envoie des vidéos de référence à reproduire. Choisit parmi 12 modèles vidéo, fait travailler les agents hook, script, adaptateur et critique, montre une planche à valider, puis produit.
---

# Système agentique vidéo

**Une thématique entre, plusieurs vidéos très différentes sortent.** Le sujet change le contenu, jamais le code.

## L'équipe
| Étape | Qui | Rend |
|---|---|---|
| 0 Référence nouvelle | agent `video-decortiqueur` | fiche, modèle existant ou à créer |
| 1 Matière | agent `reel-veilleur` ou recherche directe | faits sourcés dans `FAITS.md`, angles |
| 2 Accroche | agent **`expert-hook`** (obligatoire) | 10 hooks à partir des 12 moules reproductibles de `CONTENT/REELS_COMMUN/HOOKS_RETENTION_2026.md` → 3 rivales → 1 |
| 3 Choix des modèles | toi, avec la table ci-dessous | 3 modèles au plus différents |
| 4 Script | agent `expert-script` avec le skill `script-ami` (modèles avec voix) | comme à un ami, compréhensible les yeux fermés ; un des 5 scripts reproductibles, minuté, deux retournements, fin en boucle |
| 5 Contenu | agent **`video-adaptateur`**, un par vidéo, en parallèle | `contenu.json` + planche |
| 6 Critique | agent `reel-critique`, qui ne connaît pas les intentions | ce qui ferait partir quelqu'un |
| **Porte** | **Hari valide la planche du lot** | ses mots dans `VALIDE` |
| 7 Production | `atelier.py videos` | mp4 contrôlés |
| 8 Légende | agent `reel-legende` | légende, mot-clé, ressource |

## Choisir le modèle : la forme du sujet décide
| Le sujet est… | Modèle | Preuve |
|---|---|---|
| une progression, une méthode | `feuille-de-route` | 2 références du même auteur |
| un domaine à résumer | `une-page` | 1 |
| un processus, une carte d'outils | `schema-vivant` | 2 |
| plusieurs « comment ça marche » | `mecanismes` | 1 |
| une idée, un cap à passer | `concept` | 1 |
| **un fichier qui devient autre chose, une fonctionnalité de Claude** (style préféré de Hari) | **`ecran-biais`** | demande du 26/12 |
| **une vraie tâche faite avec un outil, pas à pas** | **`ecran-demo`** | 2 (réf. 02, 08) |
| quelque chose qui se fabrique | `ecran-agents` | 2 |
| une explication à défendre | `camera-tableau` | 3 |
| une opposition, un classement mesuré | `camera-devant` | 2 |
| des phrases ou listes à recopier | `stylo` | 2 |
| **un vrai test raconté comme une enquête**, avec surprise et chute (signature Reflex IA) | **`papier`** (skill `video-papier`, films écrits à la main, hors `atelier.py`) | demande du 27/12, n°50 à 54 |
| **un univers entier inventé pour un seul film** (jeu en pixels, foule miniature, tableau de gare, affiche qui bouge, radiographie), quand Hari demande un style différent | **`libre`** (skill `video-libre`, films écrits à la main, hors `atelier.py`) | demande du 27/12, n°55 à 59 |

Pour un lot : pas deux modèles dont le but est le même (`enregistrer`, `partager`, `commenter`, `revoir`), un clair et un sombre au moins, un avec voix et un muet. `atelier.py modeles` montre ce qui a déjà servi récemment.

## Dérouler un lot
```bash
cd .claude/skills/video-agentique
python3 atelier.py modeles
python3 atelier.py lot "<thématique>" <modele> <modele> <modele>
# accroches, puis un video-adaptateur par fichier
python3 atelier.py verifier CONTENT/<date>_lot-<thematique>
python3 atelier.py planches CONTENT/<date>_lot-<thematique>   # envoyer planche-lot.jpg à Hari et s'arrêter
python3 atelier.py videos   CONTENT/<date>_lot-<thematique>   # après son accord seulement
```
Ensuite : copie dans `CONTENT/REELS_INSTAGRAM/`, `INDEX.md`, registre (`CONTENT/REELS_FILE/`), commit, envoi.

## Quand Hari envoie des références
Décortiquer avant de produire. Si le moule existe, adapter. Sinon, créer le modèle (procédure dans `video-moteur`), le prouver sur deux sujets sans rapport, puis l'ajouter à `catalogue.json` et à la table ci-dessus.

## Cas pratique d'abord (retour de Hari, 26/12/2026 : « il faut que le cas soit très pratique, là ils sont conceptuels »)
- Refusés avant rendu : tricot, contrat-paysage, feuilles 3D. Beaux, mais on n'apprenait pas à faire.
- **On part d'un style de ses références, jamais d'un univers inventé**, et d'un moment précis de la vie du spectateur (un mail reçu, un dossier en vrac, un contrat à signer).
- La vidéo montre : l'outil ouvert, **la phrase exacte à taper**, tenue au moins 2 s, le résultat, puis la vérification. Test : « est-ce que je saurais le refaire ce soir ? »
- La démonstration a **vraiment** été faite ; on garde ses mots, ses chiffres et ses erreurs. Mieux : la refaire avec un agent neuf qui ne reçoit que la phrase montrée.
- Composants pour ça : `fil` et `mail` (caméra + tableau), `demande`, `vue: depot | citation` et `signature` (feuille de route), tout `ecran-demo`. Exemples : `CONTENT/2026-12-26_lot-cas-pratiques/`.

## Règles qui ne bougent pas
- Aucune donnée inventée ; un chiffre sans source fait échouer le contrôle.
- L'accroche est tenue par la vidéo. « 8 agents ont fait… » seulement si c'est vrai.
- On reprend une **mécanique**, jamais un texte, une image, un visage ou une marque.
- Planche avant voix et vidéo. Rien n'est publié sans l'accord de Hari.
- Public : entrepreneurs en ligne, solos, startups, bâtisseurs IA non développeurs.
- **Univers des exemples (Hari, 26/12)** : business en ligne, grand public et intemporel (e-commerce, coaching, formation en ligne, solo-entrepreneur, créateur, SaaS, startup). Jamais artisan, chantier, commerce de quartier ou métier manuel. Le cas se reconnaît en une seconde.
- Dépenses : voix Google (1 appel par vidéo parlée). Tout autre crédit se demande.

## Coût constaté (26/12/2026)
Rendu d'une vidéo de 8 à 17 s : moins de 30 s de calcul. Vidéo muette : 0. Vidéo parlée : 1 appel de voix + les transcriptions de contrôle.

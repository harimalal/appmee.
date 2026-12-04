# Index — où ranger, où lire, quelle version

Dépôt hub `harimalal/appmee.` (public : rien de privé ni de secret ici). Mis à jour le 2026-12-04.
**Lire cet index d'abord, puis seulement le dossier utile.** Ne pas balayer le dépôt.

## 1. Où ranger quoi
| Je veux ranger… | Endroit | Pourquoi |
|---|---|---|
| Objectifs, étapes, livrables, idées, tâches, registre des skills | Base D1 `cockpit-db` | État vivant, jamais recopié dans un fichier |
| Règles et skills | git : `CLAUDE.md`, `os-ia/CLAUDE-general.md`, `.claude/skills/` | Versionné, relu par Claude |
| Livrable d'un projet qui a son propre dépôt | Le dépôt du projet (section 3) | Un projet = un dépôt |
| Fiche de reprise d'un livrable long | `reprise/<livrable>.md` du dépôt du projet | Modèle : `.claude/skills/reprise-livrable/templates/fiche.md` |
| Travail de projet sans dépôt propre | Ici, dans son dossier (section 2) | Turf, Master AI, NOVOLENS, EndoReconversion, Les Confits |
| Mission MAESTRO | `missions/AAAA-MM-JJ-<slug>/` | Un dossier par mission, état dans `etat.md` |
| Copie d'un artefact claude.ai | `Notes/` | Rester retrouvable hors claude.ai |
| Fichier lourd (vidéo, audio, gros PDF) | Hors git (R2 ou Drive) + lien | Garde le dépôt léger |

## 2. Dossiers de ce dépôt
| Dossier | Contenu | Projet cockpit | Où est la version de référence |
|---|---|---|---|
| `.claude/skills/` | cadrage-projet, cockpit, demo-video-youtube, maestro, reel-histoire, reprise-livrable, script-video, studio-lancement-app, turf-*, veille-youtube, video-playbook, voix-off-slides | tous | `main` |
| `os-ia/` | Règles communes à tous les projets | tous | `main` |
| `cockpit/`, `functions/`, `index.html`, `_redirects`, `wrangler.toml` | Site du cockpit (Cloudflare Pages) et son API | appmee | `main` (chaque fusion redéploie) |
| `jette/` | App to-do « Jette » | masterai | `main` |
| `master-ia/` | Bibliothèque de ressources IA notées /10 (projet Pages dédié, voir son README) | masterai | `main` |
| `turf/` | Analyse des courses de trot (README = point d'entrée) | turf | `main` |
| `missions/2026-11-06-prosens-site-vente/` | Mission PROSENS, livrée | noj-novolens | `main` (liens du cockpit sur des commits figés) |
| `Notes/` | 6 copies d'artefacts de veille (voir `Notes/README.md`) | masterai | `main` |
| `reports/`, `research_notes/` | Recherche « Systèmes IA d'automatisation business » | masterai | `main` |

## 3. Dépôts des projets
| Projet cockpit | Dépôt |
|---|---|
| ArtEasy | `harimalal/ERP-ARTISAN` |
| Reflex IA, AI Factory | `harimalal/reflex-ia` |
| Worthit | `harimalal/worthit` |
| Dropit | `harimalal/dropit` |
| Déclic | `harimalal/COACHINGSYSTEM` |
| CosmeticsAI, BeautyRadar | `harimalal/CosmeticsAI` |
| Lyon j'arrive (masqué) | `harimalal/lyon-jarrive` |
| AppMee, Master AI, NOVOLENS, Turf, EndoReconversion, Les Confits | ici (`harimalal/appmee.`) |

## 4. Quelle version lire
1. **`main` fait foi.** Une branche n'est pas une version de référence tant qu'elle n'est pas fusionnée.
2. Plusieurs versions d'un même document : la plus récente **fusionnée dans `main`**. Les anciennes restent dans l'historique git, pas dans des copies `v1`, `v2`.
3. Pour citer une version précise, utiliser un **lien sur un commit** (hash), pas sur une branche.
4. Un livrable du cockpit doit pointer vers `main` ou un commit. Ne pas pointer vers une branche de travail.

## 5. Travaux qui ne sont pas encore dans `main` (au 2026-12-04)
| Branche | Contenu | État |
|---|---|---|
| `claude/hello-gqfwpd` | `studio-contenu/` (carrousels Les Confits et coach endométriose), vidéo ArtEasy chocolatier | Non fusionné ; des liens du cockpit pointent dessus |
| `ccr-994cb2a3-v460hw` | Skill `contenu-carrousel`, recette v2, 30 sujets | À fusionner sur `claude/hello-gqfwpd` d'abord |
| `ccr-39932af4-esxjs2` | Site NOVOLENS V4 (`missions/2026-11-16-site-novolens-agence/`) | Non publié |
| PR #5 `claude/adoring-allen-wn41p3` | Renomme `studio-lancement-app` en `studio-asset` + hook de démarrage HyperFrames | Volontairement non fusionnée (voir ci-dessous) |

PR #5 retenue : elle renomme un skill en usage et ajoute un hook qui installe 7 skills tiers à chaque session cloud, ce qui alourdit le contexte.

## 6. Tenir l'index à jour
- Après chaque fusion ou nouveau dossier : modifier la ligne concernée (section 2 ou 5).
- Une branche fusionnée ou abandonnée : la retirer de la section 5 et la supprimer sur GitHub.
- Ne jamais supprimer sans demande de Hari : un fichier inutile se déplace vers `archives/` ou passe en `archived` dans le cockpit.

---
name: script-ami
description: Écrit le texte parlé d'un reel, short ou TikTok Reflex IA : simple comme si on parlait à un ami, compréhensible les yeux fermés, chaque plan raconté, avec la structure de rétention (accroche, situation, « sauf que », relance, surprise, réponse, piège, appel). À utiliser dès que Hari demande un script, une voix off, un texte de vidéo, « réécris ce que dit la vidéo », « on ne comprend rien à l'oral », ou veut refaire la voix d'une vidéo finie sans toucher aux images.
---

# Script « comme à un ami »

Origine : retour de Hari du 28/12/2026 sur les n°50 à 59. Images géniales, texte incompréhensible : trop de formules, pas de situation. Les dix textes réécrits sont dans `references/exemples.md` : **en lire deux avant d'écrire.**

## Les deux tests qui décident
1. **Les yeux fermés.** On lit le texte seul à quelqu'un qui n'a pas vu l'image. Il doit pouvoir dire de quoi ça parle après deux phrases.
2. **L'ami.** Est-ce que tu dirais cette phrase à un ami, à voix haute ? Sinon, réécris.

## Étape 1 : cinq réponses avant d'écrire
En une phrase simple chacune, à partir de faits réels ou d'un test réellement fait :
1. Qui a quel problème, dans quelle situation ? (« Ton client ne te paie pas. »)
2. Quelle est la vraie cause, qu'on ne voit pas ? (« Ton mail s'excuse et oublie le montant. »)
3. Qu'est-ce qu'on donne à Claude, et qu'est-ce qu'on lui demande ?
4. Qu'est-ce qui change, avec un chiffre ou un détail vérifiable ?
5. Qu'est-ce qui peut mal tourner, et que vérifier ?

S'il manque la 2 ou la 4, le sujet n'est pas prêt : chercher ou tester, ne rien inventer.

## Étape 2 : la structure

| Moment (≈ 38 s) | Rôle | Ce qu'on dit | Exemple n°58 |
|---|---|---|---|
| 0–2,5 s | **Accroche** | le problème, sujet nommé, « tu » | Ton client ne te paie pas ? Regarde ton mail. |
| 2,5–9 s | **Situation + retournement 1** | ce que tu fais, puis « mais / sauf que » | Tu écris : désolé, pas urgent. Mais le pire, c'est ce que tu oublies : combien il te doit ! |
| 9–15 s | **Solution** | ce que tu donnes à Claude, ce que tu lui demandes | Donne ce mail à Claude. Dis-lui : enlève les excuses, reste poli… |
| 15–22 s | **Relance** | une question ou un doute qui rouvre la boucle | Mais du coup, est-ce que ton mail devient trop sec ? |
| 22–29 s | **Réponse, avec surprise** | le résultat, chiffré | Pas du tout ! Il est presque deux fois plus court… |
| 29–35 s | **Piège ou geste** | ce qu'il faut vérifier | Un seul piège : vérifie que l'argent n'est pas déjà arrivé ! |
| fin, ≤ 3 s | **Appel** | toujours la même phrase | Commente PAYÉ, je t'envoie le système à copier-coller. |

Trois variantes qui ont servi :
- **L'enquête** (n°50, 53, 56) : fausse piste, autre fausse piste, vraie cause.
- **Le test** (n°55, 59) : on essaie, on compte les coups ou on compare deux essais.
- **C'est perdu ? Non !** (n°52, 54) : on croit que c'est raté, puis la solution arrive.

Relancer toutes les 6 à 8 secondes : « Sauf que… », « Et le pire… », « Mais est-ce que… ? », « C'est gagné ? Pas encore. », « Et là, surprise… ». Deux retournements au moins, le second plus fort. Ne pas reprendre la même relance deux fois dans une vidéo.

## Étape 3 : comment on parle
- Phrases complètes, 5 à 18 mots, une idée par phrase. Mots de tous les jours.
- **Chaque plan est raconté** : on dit ce qu'on est en train de voir, au moment où on le voit.
- Relier par *mais*, *donc*, *sauf que*, *parce que*. Jamais « et ensuite ».
- Les nombres s'écrivent en lettres dans la voix, en chiffres dans les sous-titres.
- Dire la situation même si l'image la montre (« Tu vends des sacs en ligne »).

| À ne plus écrire | À écrire |
|---|---|
| Désolé. Dehors ! | Regarde, il enlève toutes tes excuses. |
| Le montant ? Absent ! | Tu oublies d'écrire combien il te doit. |
| Le prix ? Innocent. | Tu penses au prix ? Sauf que ceux qui trouvent ça cher mettent quatre ou cinq étoiles ! |
| Tu paies encore ça ? | Tu paies des abonnements pour rien ? |
| Onze minutes quarante-deux. Stop ! | Regarde, à onze minutes quarante-deux. Elle demande : le premier appel tombe quel jour ? |

Interdits : mot isolé pour faire un effet, formule qui suppose l'image vue, jargon (transcription → « le texte de l'appel »), exemple d'artisan ou de commerce local, « Reflex IA » dans le texte, chiffre inventé. Un exemple inventé est signalé dans la légende.

## Étape 4 : l'appel tient sa promesse
« Commente [MOT], je t'envoie le système à copier-coller. » La page envoyée contient donc, en premier, un bloc **Le système à copier-coller** : un seul texte à coller dans Claude, étapes numérotées, « n'invente rien », et les cases [à remplir].

## Étape 5 : écrire le fichier et contrôler
`contenu-oral.json` dans le dossier de la vidéo, une clé par segment (a, b, c…) :
```json
{"voix":   {"a": "Ton client ne te paie pas ? Regarde ton mail."},
 "debuts": {"a": 0.05},
 "sous":   {"a": "Ton client *ne te paie pas* ?/Regarde *ton mail*."},
 "role":   {"a": "accroche"}}
```
`debuts` : seconde où l'image correspondante arrive. `sous` : `/` change de sous-titre, `|` va à la ligne, `*…*` met en couleur.
```bash
python3 -I .claude/skills/script-ami/controle-script.py <dossier>/contenu-oral.json [durée totale]
```
Le contrôle vérifie la longueur de l'accroche, la place de chaque phrase, les relances, l'appel et les sous-titres. Il ne juge pas si on comprend : ça, c'est le test des yeux fermés.

## Étape 6 : la voix
- Nouvelle vidéo : les mêmes phrases deviennent `voix` et `sous` de `contenu.json` ; les images se calent dessus.
- **Vidéo finie, images à garder** : `contenu-oral.json` suffit, le minutage des images reste celui de `contenu.json`.
```bash
python3 -I .claude/skills/video-moteur/voix.py <dossier>/contenu-oral.json     # voix enjouée, une prise ; en arrière-plan
node .claude/skills/video-libre/rendre.cjs <dossier> planche p.jpg --t 1 5 10  # ou video-papier : RETARD / TROP LONG s'affichent
```
- Réécouter par transcription : chaque phrase doit être reconnue mot pour mot. Un mot mal compris se **reformule**, on n'insiste pas.
- Se méfier de « pas ce que » (s’entend « parce que ») et d’un mot seul en début de segment (« Un : », « Regarde, ») : la voix l’avale ou le colle à la phrase d’avant.
- `RETARD` au-dessus de 0,8 s : raccourcir la phrase d'avant. Prise trop lente partout : `"voix_tempo": 1.1` dans le fichier.
- Ne pas changer la voix ni le ton pour rendre un texte plus clair : c'est le texte qu'on change.

## Avant de rendre
- [ ] Le test des yeux fermés passe.
- [ ] L'accroche nomme le problème et ne dit pas tout.
- [ ] Chaque phrase tombe sur le plan qu'elle raconte.
- [ ] Deux retournements au moins, une question qui rouvre la boucle.
- [ ] Le contrôle est au vert.
- [ ] La page promise contient le système.

Voir aussi : `hook-patterns` (choisir l'accroche), `CONTENT/REELS_COMMUN/HOOKS_RETENTION_2026.md` (ce que valent les études).

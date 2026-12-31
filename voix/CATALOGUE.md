# Catalogue des voix de Hari

Toutes les voix déjà utilisées, essayées ou proposées (Reflex IA, coach-endo, Arteasy, Dropit), classées selon les choix
faits. Un échantillon par voix dans `echantillons/`, avec la même phrase et sans consigne de jeu.

**Pour Claude** : quand Hari demande les voix, envoyer directement les fichiers demandés (`SendUserFile`), dans l'ordre du
classement, avec leur code. Ne rien rechercher ni regénérer. Après chaque nouveau choix, mettre ce fichier à jour.

Groupes : **A** choisie par Hari · **B** dans une vidéo livrée · **C** essayée, non retenue · **D** proposée, jamais utilisée.
La hauteur (Hz) vient d'une seule prise : plus le nombre est petit, plus la voix est grave.

## Voix d'homme (Google Gemini)

| Code | Voix | Hz | Groupe | Où et pourquoi |
|---|---|---|---|---|
| H01 | Zubenelgenubi | 121 | A | « Je retiens Zubene » (reels Reflex IA, version 5) ; Marc (coach-endo) |
| H02 | Charon | 151 | A | reels Reflex IA n°3 à 9, « Voix v1 » choisie ; narrateur Arteasy ; Karim ; Malik |
| H03 | Sadachbia | 132 | A | ton enjoué choisi (reels papier découpé et moteur vidéo) ; Thomas |
| H04 | Achird | 167 | A | retenue pour la présentation Dropit |
| H05 | Umbriel | 119 | B | Hugo (vidéo afterwork validée) ; essayée pour Reflex IA |
| H06 | Algieba | 149 | B | médecin (coach-endo, série 2) |
| H07 | Puck | 169 | C | essayée pour Dropit et pour Thomas |
| H08 | Orus | 173 | C | essayée pour Dropit et pour Hugo |
| H09 | Iapetus | 161 | C | essayée pour Dropit ; prévue pour Julien |
| H10 | Enceladus | 154 | D | prévue pour Adam |
| H11 | Algenib | 155 | D | prévue pour Papa Ousmane (personnages Reflex IA) |
| H12 | Fenrir | 224 | D | prévue pour Kofi ; **sort aiguë** (deux essais), à éviter pour un homme |

## Voix de femme (Google Gemini)

| Code | Voix | Hz | Groupe | Où et pourquoi |
|---|---|---|---|---|
| F01 | Autonoe | 176 | A | voix de Léa, choisie ; essayée pour Reflex IA |
| F02 | Kore | 205 | B | Sofia (vidéo afterwork validée) ; Awa |
| F03 | Aoede | 195 | B | Sophie (vidéo Arteasy validée) ; essayée pour Léa ; Naya |
| F04 | Sulafat | 205 | B | Nadia (vidéo afterwork validée) ; essayée pour Léa |
| F05 | Gacrux | 189 | B | médecin (coach-endo, série 2) |
| F06 | Leda | 233 | C | essayée pour Léa ; prévue pour Inès |
| F07 | Zephyr | 222 | C | essayée pour Reflex IA |
| F08 | Vindemiatrix | 204 | D | prévue pour Catherine |
| F09 | Despina | 224 | D | prévue pour Monique |

## Hors Gemini (sans échantillon)
- **ElevenLabs « Justin Case »** (`DtQLDxHbTiQTpVVanTy1`, homme posé) : film de lancement Dropit. Payant.
- **Écartées** : voix Microsoft `edge-tts` (Vivienne, Ariane, Henri, Remy), lecture lente et licence incertaine.

## Réglages retenus avec ces voix
- coach-endo : `gemini-3.1-flash-tts-preview` ; présentation Dropit : `gemini-2.5-flash-preview-tts` ; reels Reflex IA :
  `gemini-3.8-flash-tts`. Le timbre change un peu d'un modèle à l'autre.
- Personnage joué : voir `.claude/skills/video-dessin-anime/SKILL.md` (une voix fixe par personnage, du bon sexe).

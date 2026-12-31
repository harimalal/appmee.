# Monter ses reels avec Claude Code : le protocole complet

*Ressource du reel Reflex IA n°17, « Mes reels, montés par Claude Code ». À jour au 30 novembre 2026.*

C'est la méthode qui a servi à faire 16 reels en 5 jours (du 26 au 30 novembre 2026), dont celui-ci. Tout se fait en français, avec des phrases normales. Tu n'écris pas une ligne de code.

Le principe :
- tu demandes chaque étape avec tes mots ;
- tu règles le système une fois (étape 0) ;
- ensuite, tu ne fais plus que choisir le sujet et corriger.

---

## 0. Une seule fois : poser le système

Colle ceci dans Claude Code, dans un dossier vide :

```
Je veux produire des reels Instagram en 9:16, de 90 secondes maximum, sans jamais écrire de code moi-même.
Mets en place tout ce qu'il faut :
- une voix off générée à partir du texte ;
- une page web qui anime le texte, les images et les transitions au rythme de la voix ;
- un rendu image par image, puis l'assemblage du son et de la vidéo en MP4 ;
- des sons discrets sur les animations.
Avant chaque livraison, vérifie toi-même :
- qu'aucun texte n'en chevauche un autre ;
- que le son est à -14 LUFS ;
- qu'aucune image ne reste figée plus d'une seconde et demie.
Enfin, écris toute la méthode dans un fichier de skill, pour que je n'aie plus jamais à la répéter.
```

Le fichier de skill, c'est ce qui fait le « système » : à chaque nouvelle vidéo, Claude Code le relit et applique les mêmes règles.

---

## 1. Le sujet

```
Cherche les tendances de la semaine sur [ton thème], sur Instagram, TikTok et YouTube :
- ce que font les concurrents ;
- les vidéos qui font beaucoup plus de vues que d'habitude pour leur compte.
Donne-moi les 5 plus fortes, avec les vues, l'écart avec la moyenne du compte et le lien.
Puis propose 3 sujets pour mon compte, sans copier leur contenu.
```

Pour avoir de vrais chiffres de vues, branche un outil de veille vidéo à Claude Code (nous utilisons vidIQ). Sans lui, Claude Code se limite à la recherche web.

- ❌ *Trouve-moi une idée de vidéo.*
- ✅ *Cherche les vidéos IA de ce mois-ci qui ont fait au moins 10 fois plus de vues que la moyenne de leur compte, sur Instagram et TikTok.*

## 2. Le fond

```
Vérifie chaque fait et chaque chiffre du sujet sur les sites officiels.
Pour chacun, donne l'URL de la source et la date.
Écarte ce qui n'est pas confirmé, et dis-moi pourquoi.
Privilégie ce qui est accessible à tout le monde.
```

- ❌ *Vérifie que c'est juste.*
- ✅ *Donne l'URL officielle de chaque chiffre. Ce qui n'a pas de source, retire-le.*

## 3. Le script

```
Écris le script en quatre temps :
1. le problème du spectateur, en une phrase, pour accrocher ;
2. le contexte ;
3. la solution, pas à pas ;
4. l'appel à l'action.
Phrases courtes, comme à l'oral. N'utilise que les faits vérifiés.
```

- ❌ *Écris un script viral.*
- ✅ *Commence par le problème du spectateur, en une phrase. Quatre temps. 90 secondes maximum.*

## 4. Le montage

```
Monte la vidéo avec la voix, les animations et les sons.
Montre le résultat réel au début et à la fin, avec plusieurs exemples.
Un seul texte à l'écran à la fois, en grand.
La vidéo s'ouvre sur sa couverture, et la voix démarre dessus.
Fais aussi la couverture.
```

- ❌ *Fais une belle vidéo.*
- ✅ *9:16, un seul texte à l'écran à la fois, aucun texte qui en chevauche un autre, la voix démarre sur la couverture.*

## 5. La retouche

Tu regardes la vidéo et tu corriges en une phrase. Quelques vraies demandes, faites pendant la série :

```
Garde la partie usages et métiers.
```
```
Augmente la taille des textes.
```
```
Refais la miniature, je ne l'aime pas.
```
```
Pas de code à l'écran : montre l'outil en train de travailler.
```

- ❌ *C'est pas terrible, refais.*
- ✅ *Les textes sont trop petits : augmente-les, et garde la partie métiers.*

Une retouche qui doit valoir pour toutes les vidéos suivantes : demande à Claude Code de l'ajouter au skill.

---

## Les outils et ce qu'ils coûtent

| Pour | Outil | Coût |
|---|---|---|
| Tout piloter | Claude Code | inclus dès l'abonnement Pro : 20 $ par mois, ou 17 $ par mois facturé à l'année |
| La voix off | API Gemini de Google (synthèse vocale) | payée à l'usage. La page des tarifs indique aussi une offre gratuite pour certains modèles de voix. |
| Animation, texte, transitions | une simple page web, rendue par un navigateur | gratuit |
| Les images | photos libres (Unsplash), logos open source | gratuit |
| Le son et la vidéo | FFmpeg | gratuit (logiciel libre) |

---

## Les limites, pour être honnête

- La mise en place (étape 0) prend du temps la première fois. Ce sont les vidéos suivantes qui vont vite.
- Claude Code se trompe parfois. C'est pour ça que les contrôles automatiques (chevauchements, son, images figées) sont dans le skill, et qu'on regarde chaque vidéo avant de la publier.
- L'abonnement Pro a des limites d'utilisation, comptées toutes les 5 heures et chaque semaine (claude.com/pricing). Pour monter beaucoup de vidéos d'affilée, il faut parfois attendre ou passer à Max.
- Les tendances changent vite : refais l'étape 1 à chaque vidéo.

## Sources
- Tarifs de Claude, et Claude Code inclus dans Pro : https://claude.com/pricing (vérifié le 30/11/2026)
- Tarifs de l'API Gemini, dont la synthèse vocale : https://ai.google.dev/gemini-api/docs/pricing
- FFmpeg : https://ffmpeg.org
- Licence Unsplash : https://unsplash.com/license

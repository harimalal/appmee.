# Reel n°31 — « Tout Claude en une carte » (remix du reel « All of SEO in One Map »)
Sujet : viral, non-tech, sans contenu Reflex IA. 5 parties vérifiées le 21/12/2026 sur claude.com/pricing et support.claude.com (articles 9517075 projets, 11817273 mémoire), code.claude.com/docs (skills, sous-agents, tâches planifiées).
Gratuit : mémoire, connecteurs, skills, créer (artefacts, docs, tableurs, présentations). Pro et plus : déléguer/planifier, Claude Code, Claude dans Chrome.
Hook choisi : « Tu connais tout de Claude ? » (tu + miroir). Variantes : « Claude tient sur une seule carte. Regarde. » ; « Voici tout ce que Claude sait faire, en une carte. »
Voix prévue (story.json) : 92 mots, voix Sadachbia. **NON GÉNÉRÉE : crédits Google épuisés (HTTP 402).** La vidéo est livrée muette + bruitages + nappe ; timeline estimée (36,6 s), à recaler sur la vraie voix.

---

## v2 (21/12/2026) — retour de Hari sur la v1 (6/10, fond détesté)

**Fond** : recette exacte du n°29 publié (`linear-gradient(170deg,#FFF4EE,#FDF0F4,#EEF5FD)` + 3 halos #FFD9C7 / #D6E8FB / #FCE1EA, flou 80 px, dérive lente). Plus de turquoise/menthe ni de bulles (style n°30), plus de gris délavé sur les branches éteintes (opacité + léger flou à la place). Comparaison : `fonds-comparaison.png`.

**Faits revérifiés** sur claude.com/pricing le 21/12/2026 : en Free — mémoire entre conversations, connecter ses apps, Artifacts, Skills, préférences, conversations incognito ; en Pro — « Hand off and schedule tasks » (étiqueté *New* sur la page), Claude Code, Claude dans Chrome. « Projets » retiré de la carte (listé côté Pro, ambigu).

**Accroche écran (≤ 6 mots), 3 variantes (skill hook-patterns)** :
1. « Tout Claude en une carte » + « Tu en utilises combien ? » — **retenue** (promesse de complétude + question qui fait compter le viewer jusqu'au bout, boucle avec la fin « 1, 2, 3, 4 ou les 5 ? »).
2. « 4 sur 5 sont gratuites » — gardée comme relance à 18,5 s (donner le chiffre dès l'ouverture vide la tension).
3. « Tu connais tout de Claude ? » (v1) — question fermée, réponse « oui » trop facile.

**Durée 28,5 s** : grille 120 bpm (temps = 0,5 s), 2,5 s d'ouverture, 5 branches × 4 s (4 items sur les temps), relance 2 s après la 4e branche, retour à la carte, CTA 3 s. Le modèle fait 21,6 s pour 4 branches sans légende ; la phrase par branche (lisible sans le son) demande ~1 s de plus par branche.

**Voix** : non générée (clé Google à 402) — texte prêt dans `video-v2/story.json`. La vidéo est muette côté voix : bruitages calés sur les gestes + nappe.

## v3 (21/12/2026) — format TREEMAP (retour de Hari : « je n'aime pas du tout le logigramme ; un bloc entier comme un treemap, tu zoomes dedans pour montrer la puissance de Claude en entier ») — PLANCHE SEULEMENT

**Planche :** `planche-31-v3-treemap.png` (héros + 21 images clés). Sources de rendu : `src-v3/treemap.html` (scène), `src-v3/shot.cjs` (états), `src-v3/planche.py` ; images dans `src-v3/frames/` (exclues de git).

**Concept.** Un seul grand bloc (960 × 1100 px, relief, séparations fines) découpé en 6 tuiles imbriquées. Ouverture : tout verrouillé et grisé, seule la petite tuile « Discuter » est allumée. Chaque « Ajoute… » allume une tuile (lueur qui glisse vers les voisines), la caméra plonge dedans (la tuile remplit l'écran, résultat abouti lisible), puis ressort sur le bloc. Compteur « n/6 blocs ». Fin : bloc entier allumé, « Claude à son maximum », bouton doré, retour à la tuile de départ (boucle).

**Fond :** recette exacte du n°29 (dégradé #FFF4EE → #FDF0F4 → #EEF5FD + 3 halos #FFD9C7 / #D6E8FB / #FCE1EA, flou 80 px). Pas de bulles, pas de menthe/turquoise.

**Tuiles (capacités vérifiées le 21/12/2026, sources plus haut : claude.com/pricing ; support.claude.com 11817273 mémoire ; code.claude.com/docs skills / sous-agents / tâches planifiées)** — tailles décoratives, aucun pourcentage :
| Tuile | Offre | Contenu affiché en zoom (EXEMPLES FICTIFS) |
|---|---|---|
| Discuter (petit bloc de départ) | gratuit | une demande « Écris une relance pour Studio Lumen » → réponse prête |
| Mémoire | gratuit (mémoire entre conversations, préférences) | « Ce que Claude retient de toi » : tutoiement, phrases courtes, client Studio Lumen, tarif 450 €/jour |
| Connecteurs | gratuit (connecter ses apps) | logos Gmail, Agenda, Drive, Notion ; « Demain 10:00 · Visio Studio Lumen » ; « Re : devis site vitrine · Brouillon prêt » |
| Skills | gratuit | dossier `relance-client/` + SKILL.md ; 4 étapes cochées |
| Créer | gratuit (artefacts, documents, tableurs, présentations) | tableau « Suivi des devis » rempli (4 lignes, statuts) + document + présentation |
| Déléguer ★ PRO · NOUVEAU | Pro (« Hand off and schedule tasks », étiqueté New) | « Lundi 8:00 · Bilan de la semaine · Planifié » → « Rapport prêt » ; sous-tuiles Claude Code et Dans Chrome (Pro) |
Noms d'entreprises, montants et contenus = démo fictive.

**Hooks (skill hook-patterns, 3 couches, notés) :**
1. **« Toi, tu utilises ça. » → « Mais Claude, c'est ça. »** (texte écran identique ; visuel : bloc verrouillé, seule la tuile Discuter allumée, flèche « toi → ») — **9/10, retenu** : « tu », diagnostic immédiat sans affirmation chiffrée, contraste petit/grand lisible sans le son, et il porte toute la mécanique du treemap.
2. « Tu n'utilises qu'un bloc de Claude ? » — 7/10 : question qui suppose ce que fait le viewer, moins visuelle.
3. « Claude à son maximum, ça ressemble à ça. » (résultat d'abord : bloc allumé puis tout s'éteint) — 8/10 : fort visuellement mais révèle le payoff dès la 1re seconde ; gardé comme phrase de fin.

**Texte écran par étape (titre / sous-titre) et voix prévue (≈ 3,5 mots/s, à générer quand les crédits Google reviennent) :**
| ≈ t | Titre écran | Voix / sous-titre |
|---|---|---|
| 0,0 | Toi, tu utilises ça. | Toi, tu utilises ça. |
| 1,6 | Une question, une réponse. | Une question, une réponse. |
| 3,2 | Mais Claude, c'est ça. | Mais Claude, c'est ça. |
| 5,0 | Ajoute la mémoire… | Ajoute la mémoire : il se souvient de toi, de ton style, de tes clients. |
| 9,0 | Ajoute les connecteurs… | Ajoute les connecteurs : il lit tes mails, ton agenda, ton Drive. |
| 13,0 | Ajoute les skills… | Ajoute les skills : tu expliques une fois, il refait pareil. |
| 17,0 | Ajoute Créer… | Ajoute Créer : il te sort le tableau, le document, la présentation. |
| 21,2 | Jusqu'ici… (tampon TOUT GRATUIT) | Jusqu'ici, tout est gratuit. |
| 23,0 | Et le dernier bloc… | Et le dernier bloc… |
| 24,6 | Tu confies, il avance sans toi. (Avec l'abonnement Pro) | tu lui confies une tâche, il avance sans toi. Ça, c'est avec Pro. |
| 28,6 | Claude à son maximum. | Voilà Claude à son maximum. |
| 30,4 | Tu en es à combien de blocs ? + bouton doré | Enregistre… et dis-moi : tu en es à combien de blocs ? |
| 33,0 | Toi, tu en utilises combien ? (1, 2… ou les 6 ?) | — (boucle visuelle vers l'ouverture) |
Total voix ≈ 98 mots ≈ 28–32 s ; durée estimée ≈ 34 s. Relances : 3,2 · 9,0 · 13,0 · 17,0 · 21,2 · 23,0 · 28,6 s (écart max ≈ 6 s).

**Plans / caméra :** 31T.1 fixe (Discuter pulse) → 31T.2–3 push-in ×4 dans Discuter → 31T.4 zoom arrière rapide, contour du bloc allumé → pour chaque tuile : allumage + lueur vers les voisines (fixe), push-in (flou de bougé), zoom plein écran (×1,75 à ×2,5), zoom arrière → 31T.15 tampon « TOUT GRATUIT » → 31T.16 tuile Déléguer verrouillée qui pulse (suspense) → 31T.17 zoom ×2 (cadenas qui s'ouvre) → 31T.19 lumière qui court sur tout le contour → 31T.20 bouton doré → 31T.21 tout s'éteint sauf Discuter (miroir de l'ouverture). Pendant chaque zoom, les autres tuiles passent à 22 % d'opacité et floues.

## v3 VIDÉO (21/12/2026) — treemap, fonds validés, vraies interfaces, sans voix

Sorties : `video-v3/out/reel-31-v3.mp4` (34 s, −14 LUFS, controle-reel.sh = PASSE) · `video-v3/out/couverture-31-v3.png` (option 1, 1re image, fondu 0,10 s à 0,78 s) · options de couverture `video-v3/cover/option-1..4.png` + `planche-couvertures.png` · planche `planche-31-v3-video.png`.

Fond : recette exacte de `couvertures/src/puce.html` (3 dégradés radiaux statiques + linéaire 170°, grille 40 px masquée), rien qui bouge. Ni halo, ni glow, ni flash. Ombres neutres deux couches.

Interfaces montrées (reconstitutions HTML de claude.ai, libellés traduits en français — l'interface française réelle n'a pas été vérifiée) :
| Bloc | Écran | Source (lue le 21/12/2026) | Offre |
|---|---|---|---|
| Discuter | claude.ai/new, message tapé, réponse | — | Gratuit |
| Mémoire | Paramètres › Votre Claude (ex « Mémoire »), « Rechercher et citer tes conversations », « Générer la mémoire à partir de l'historique » | support.claude.com, article 11817273 | Gratuit (« Memory across conversations », claude.com/pricing) |
| Connecteurs | Paramètres › Connecteurs (Gmail, Google Agenda, Drive, Notion), puis chat avec outil Agenda + brouillon Gmail | claude.com/pricing (« Connect your apps and tools ») | Gratuit |
| Skills | Paramètres › Capacités : « Créer et modifier des fichiers » + Skills (relance-client, Présentations fourni par Anthropic), puis chat « Skill utilisé » | support.claude.com, article 12512180 | Gratuit (nécessite l'exécution de code) |
| Créer | artefact « Suivi des devis » dans le panneau de droite | claude.com/pricing (« Create Artifacts », fichiers) | Gratuit |
| Déléguer | « Tâches planifiées » (lundi 08:00) puis rapport | claude.com/pricing (« Hand off and schedule tasks », Pro) | Pro — **écran reconstitué**, l'UI réelle n'a pas été vue |

Projets : listés sous Pro sur claude.com/pricing le 21/12 → non montrés (le treemap reste « 5 blocs gratuits + 1 Pro »).
Contenus fictifs : Studio Lumen, Sophie Martin, Café des Arts, Maison Céleste, Atelier Nova, montants (2 400 €, 1 450 €, 980 €, 3 200 €, total 8 030 €, 6 850 €), tarif 450 €/jour — exemples, signalés dans la légende.

Texte à l'écran (porte tout le sens, jamais sur une interface) : 0 « Toi, tu utilises ça. » · 1,5 « Une question, une réponse. » · 3,5 « Mais Claude, c'est ça. » (les 6 blocs se dévoilent) · 4,8 mémoire · 8,6 connecteurs · 12,6 skills · 16,6 créer · 21,1 « Tout est gratuit. » + tampon « 5 BLOCS GRATUITS » · 22,4 « Et le dernier bloc… » · 23,7 « Tu confies. Il avance sans toi. » (Pro) · 27,2 « Claude à son maximum. » · 29,4 « Tu en es à combien de blocs ? » + CTA doré « Enregistre-le » · 32,6 boucle « Toi, tu utilises ça ? ».
Voix : non posée (clé Google en 402) ; le texte de voix v3 ci-dessus reste prêt.

## v3 VOIX (23/12/2026) — voix Sadachbia posée, animation recalée

Sortie : `video-v3/out/reel-31-v3-voix.mp4` (30,1 s, −14,2 LUFS, controle-reel.sh = PASSE) · version muette gardée (`reel-31-v3.mp4`) · planche `planche-31-v3-voix.png`.
Chaîne : `video-v3/voix/` (story.json, tts.py = copie de REELS_COMMUN/tts-sadachbia.py, une prise, coupe de la consigne vérifiée par transcription ; hook = prise séparée n°16 sur 3, 0,87 s ; plan.py ; mix.py ; synth.cjs) → `story-voix.html` = story.html dont le temps est déformé par morceaux pour suivre la voix (ancres AN : début de chaque phrase, et le mot « il / tu / tout » pour les sous-titres d'écran) + sous-titres karaoké en bas (y 1650, sous les interfaces, remontées de 20 px) ; tampon « 5 BLOCS GRATUITS » et CTA doré déplacés sous le titre.
Texte de voix final : Toi, tu utilises ça. · Une question, une réponse. · Mais Claude, c'est ça. · Ajoute la mémoire : il se souvient de toi, de ton style, de tes clients. · Ajoute les connecteurs : il lit ton agenda, et il écrit le mail. · Ajoute les skills : tu expliques une fois, il refait pareil. · Ajoute Créer : il te sort le tableau, le document, la présentation. · Jusqu'ici, tout est gratuit. · Et le dernier bloc… · Tu lui confies une tâche, il avance sans toi. Ça, c'est avec Pro. · Voilà Claude à son maximum. · Enregistre, et dis-moi : tu en es à combien de blocs ?


## v4 (23/12/2026) — analogie du smartphone, interfaces intégrées, CTA commentaire — `video-v4/`
Retour de Hari : « refais la vidéo des blocs au niveau des dernières (n°32) : script, CTA, effets, transitions, ton de la voix ».
Structure : hook (« Toi, tu utilises ça. ») → chat réel → **analogie** : la fenêtre se range dans un smartphone dont seule l'app Téléphone est allumée (« qui ne sert qu'à appeler ») → les 6 icônes du téléphone **deviennent** les 6 blocs du treemap → Bloc 2 à 5 (chaque bloc s'ouvre en fenêtre claude.ai et s'y referme ; pictogramme de son app dans la pastille compteur) → « Et tout ça… c'est gratuit » → dernier bloc Pro → retour à 1 bloc, les 5 autres se débloquent → CTA commentaire « CLAUDE ».
Voix Sadachbia, une prise (consigne « créatrice enthousiaste », coupée et vérifiée par transcription), frontières posées à la main sur les silences/creux d'énergie (`voix/cut.py`), chaque phrase vérifiée (similarité ≥ 0,98). Logos des outils uniquement DANS les interfaces (lignes d'outil « Recherche dans Google Agenda… » → ✓, panneau Connecteurs). Rien d'incliné, aucun halo.
| t (s) | voix |
|---|---|
| 0.1 | Toi, tu utilises ça. |
| 1.5 | Une question, une réponse. |
| 3.0 | C'est comme un smartphone… qui ne sert qu'à appeler. |
| 6.1 | Parce que Claude, c'est six blocs. |
| 8.1 | Bloc deux, la mémoire : il retient ton style, tes clients, tes prix. |
| 11.9 | Bloc trois, les connecteurs : il lit ton agenda, et il écrit le mail. |
| 15.9 | Bloc quatre, les skills : tu expliques une fois, il refait pareil. |
| 19.8 | Bloc cinq, la création : il te sort le tableau, prêt à envoyer. |
| 23.7 | Et tout ça… c'est gratuit. |
| 25.6 | Le dernier bloc, c'est Pro : tu lui confies une tâche, il avance sans toi. |
| 29.3 | Tu veux débloquer les cinq autres ? |
| 30.5 | Commente CLAUDE, et je t'envoie la carte complète. |

Statuts gratuit/Pro : repris de la v3 (5 blocs gratuits, tâches planifiées = Pro). « Projets » non cité. Données d'exemple fictives (étiquette « exemple fictif » sur chaque fenêtre).
**À prévoir pour le CTA** : la « carte complète » promise à ceux qui commentent CLAUDE (PDF ou image du treemap, envoyée en message) doit exister avant publication.

## v5 (23/12/2026) — nouveau début, connecteurs variés, listes orales, liaisons courtes — `video-v5/`
Retour de Hari : ouvrir sur « Je te montre comment utiliser Claude à son plein potentiel. Toi, tu n'utilises que ça. » ; connecteurs au-delà des mails et de Notion (liste des TYPES à l'oral, logos à l'écran) ; exemples concrets ajoutés à l'oral pour chaque bloc ; phrases très courtes avec des liaisons (« Mais encore. », « Et ce n'est pas tout. », « Encore mieux. », « Et là… »).
Voix Sadachbia, une prise (frontières posées à la main, `voix/cut.py`), accélérée ×1,06 sauf « Et là… » et la question du CTA ; « Tu veux débloquer les cinq autres ? » refaite à part (`tts-new.py` + `pick.py`) car « cinq autres » s'entendait « cent autres ».
Ouvertures variées : Mémoire et Déléguer s'ouvrent depuis leur tuile, Connecteurs monte par le bas, Skills s'ouvre après un clic sur la tuile, Créer glisse depuis la droite (onglets Tableau / Document / Présentation / Page qui changent sur chaque mot).
Connecteurs montrés (tous dans le répertoire officiel, claude.com/connectors et support.claude.com, vérifiés le 23/12/2026) : Google Agenda, Gmail, Google Drive, Notion, Slack, Asana, Canva, Figma. Stripe non vérifié dans le répertoire actuel → pas cité.
| t (s) | voix |
|---|---|
| 0.1 | Je te montre comment utiliser Claude à son plein potentiel. |
| 2.5 | Toi, tu n'utilises que ça. |
| 4.1 | Une question. Une réponse. |
| 5.8 | C'est comme un smartphone… qui ne sert qu'à appeler. |
| 8.2 | Parce que Claude, c'est six blocs. |
| 10.2 | Bloc deux : la mémoire. |
| 12.1 | Ton style, tes clients, tes prix, ta façon de répondre. |
| 15.8 | Mais encore. |
| 16.3 | Bloc trois : les connecteurs. |
| 18.2 | Ton agenda, tes mails, tes fichiers, tes notes, ton équipe, tes visuels. |
| 23.1 | Il lit. Il écrit. Directement dans tes outils. |
| 26.5 | Et ce n'est pas tout. |
| 27.6 | Bloc quatre : les skills. |
| 29.2 | Une relance, un devis, un compte rendu : tu expliques une fois, il refait pareil. |
| 34.4 | Encore mieux. |
| 34.9 | Bloc cinq : créer. Un tableau, un document, une présentation, une page. |
| 40.5 | Et tout ça… c'est gratuit. |
| 42.4 | Et là… |
| 43.0 | Le dernier bloc, c'est Pro. |
| 44.4 | Le bilan du lundi, la veille, le tri : il avance sans toi. |
| 48.8 | Tu veux débloquer les cinq autres ? |
| 51.0 | Commente CLAUDE, et je t'envoie la carte complète. |

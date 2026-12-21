# Mode REMIX (Hari, 21/12/2026) : « Je te donne des vidéos Instagram, tu les remixes selon ma charte graphique et le skill reel »

Constat de Hari sur le n°30 (prompt/skill/agent) : « nul, trop plat ». Ce qui marche pour lui : partir d'un reel qu'il a repéré et le **refaire à la manière Reflex IA**, au lieu d'inventer la mise en scène de zéro.

## Procédure (à chaque lien envoyé par Hari)
1. **Récupération** : lien « share » → adresse `/reel/<id>/` (yt-dlp `--skip-download`, sans contourner de connexion) → `vidiq_video_upload` (0 crédit, droit d'usage confirmé par Hari en envoyant le lien) → téléchargement → `CONTENT/REELS_COMMUN/analyse-video.sh`.
2. **Fiche du modèle** (`FICHE.md`) : hook 0–3 s, plan par plan (durée, cadrage, mouvement, texte écran), rythme, structure (S1–S12), effets, son, CTA, ce qui fait son impact.
3. **Remix = on garde la MÉCANIQUE, on refait TOUT le reste** : même structure narrative, même rythme de coupes, même type de mouvement/transition, même arc de tension ; MAIS notre sujet vérifié, notre texte, notre voix (Sadachbia), notre charte (CHARTE_REELS_V8 + DA_INTERFACE_ZOOM + niveau n°28/n°29), nos interfaces reproduites, nos couleurs. Aucun texte, aucune image, aucune voix, aucun logo du créateur d'origine ; si un fait vient de lui, le revérifier à la source.
4. **Passer par le protocole** (hook-patterns, 3 ouvertures, planche, couverture colorée 3–4 options, légende courte) mais comme Hari a donné le modèle, on peut enchaîner jusqu'à la vidéo si le brief est clair ; sinon une seule planche.
5. **Qualité** : « plat » = échec. Exiger : profondeur (plans, parallaxe, flou), caméra qui bouge à chaque bloc, transitions motivées (match-cut, whip, zoom-through), résultats aboutis qui défilent, relance toutes les 6–8 s, texte ≥ 34 px.
6. Livrables habituels : mp4 + couverture + planche vidéo relue + légende courte + index.

## Règles de sujet et de public (Hari, 21/12/2026) : PRIORITAIRES
- **Stop aux sujets sur nos données** : pas de nos articles, de nos bases, de nos reels, de Reflex IA : « personne ne s'y intéresse ». Choisir des **sujets viraux sur Claude Code et l'IA en général**, utiles et vérifiables sur sources officielles.
- **Public** : des personnes **non-tech** ou des **builders IA qui se débrouillent mais ne sont pas devs**. **On ne parle pas aux développeurs.** Vocabulaire français simple, jargon expliqué.
- **Approche** : montrer **comment les choses marchent** à des non-initiés.
- **Remix** : reproduire **exactement la même mécanique et les mêmes effets** que le reel donné, selon la charte Reflex IA, en plus premium (profondeur, caméra, lumière, sons), avec une voix Sadachbia qui explique.
- Remix n°1 (carte mentale « All of SEO in One Map » → carte Claude) : `CONTENT/REELS_VEILLE/2026-12-21_remix-1/`.

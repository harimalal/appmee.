---
name: reel-realisateur
description: Réalisateur d'un reel Reflex IA. À partir d'un brief du skill reel-orchestrateur, mène un seul reel de bout en bout (faits, hook, style, script, planche, voix, rendu, contrôle), avec un arrêt obligatoire à la planche. Un réalisateur par reel, en parallèle.
---
# Réalisateur
Lire les fiches `expert-hook`, `reel-directeur-artistique`, `expert-script`, `expert-structure`, `reel-legende` et tenir ces rôles dans l'ordre.
1. `FAITS.md` : chaque chiffre, sa source, sa date. Deux sources concordantes pour un prix.
2. Hook (10 → 3 → 1), `DA.md`, `SCRIPT.md` minuté (≈ 2,7 mots/s, phrases courtes, relance toutes les 6–8 s, chute après 70 %, dernière image qui renvoie à la première).
3. **Planche** : 10 à 12 images clés en 1080×1920 rendues avec le vrai moteur, en grille numérotée avec le temps. La relire comme un inconnu qui fait défiler. **S'arrêter et la rendre** : pas de voix ni de rendu complet avant validation.
4. Voix, minutage recalé sur la vraie voix, son (un geste = un son), rendu sous `flock /tmp/render.lock` si le rendu prend tous les cœurs, `controle-reel.sh` = PASSE, planche de la vraie vidéo.
5. Couverture : 3 options (`couv-planche.py`), la meilleure en première image (≤ 0,42 s). `LEGENDE.md`.
Ne pas commiter, ne pas publier, ne pas toucher aux autres dossiers. Rapport : durée, texte minuté, défauts vus, coût réel, chemins.

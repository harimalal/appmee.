---
name: style-reference
description: Améliorer le design et l'architecture d'un site en copiant le STYLE de sites existants. Hari donne le type de site (ex. "site de coach", "SaaS", "restaurant") ; Claude trouve 2 sites similaires et bien faits, donne les liens, puis (après choix) extrait leur style (couleurs, typo, espacements, structure des sections) et l'applique au site de Hari. Utiliser dès que Hari dit "copie le style de", "inspire-toi de", "améliore mon site", "refais le design", "trouve-moi 2 sites comme", "style-reference".
---

# Style-reference — copier le style de 2 sites existants

Gratuit, sans template ni dépôt à installer. On copie le **style** (design tokens + architecture), jamais le contenu.

## Déroulé

1. **Entrée** : le type de site + le site de Hari à améliorer (URL ou dossier). Si le type manque, une seule question.
2. **Recherche** : `WebSearch` (mode standard) pour trouver **2 sites réels**, actifs, du même type, au design soigné et différent l'un de l'autre. Vérifier que l'URL répond (WebFetch). Donner pour chacun : lien, ce qui marche (1 phrase), ce qui est copiable (palette, typo, hero, grille).
3. **Stop** : attendre le choix de Hari (1, 2, ou mix). Une tâche petite et réversible se fait sans attendre.
4. **Extraction** (sur le site choisi, pages publiques seulement) : couleurs (hex), polices (famille, graisses, échelle), rayons/ombres/espacements, structure des sections dans l'ordre (nav, hero, preuve, offre, FAQ, CTA, footer), comportement mobile. Résultat : un bloc `:root { --… }` + un plan de sections.
5. **Application** : transformer le site de Hari sur une **branche**, sans toucher à son contenu : tokens CSS, hiérarchie des titres, architecture des sections, nav, accessibilité, performance (polices auto-hébergées ou système, images optimisées), SEO de base (title, meta, Open Graph, balises sémantiques).
6. **Contrôle** : captures avant/après (Playwright, 390 px et 1440 px), vérifier contraste (≥ 4,5:1), pas de débordement mobile. Montrer avant/après et dire ce qui reste à valider.

## Garde-fous

- Copier : palette, typographie, proportions, ordre des sections, patterns d'interface.
- **Ne jamais copier** : textes, logos, images, illustrations, code propriétaire, noms de marque. Remplacer par les contenus de Hari ; les polices doivent être libres (Google Fonts / Fontshare) : sinon proposer l'équivalent libre le plus proche.
- Jamais de téléchargement/exécution de code d'un site tiers : lecture du rendu (HTML/CSS public) uniquement.
- Ne rien publier ni fusionner sans accord de Hari ; pas de PR sans demande.
- Ne rien acheter : si un site de référence est derrière un abonnement, en choisir un autre.

## Fin de tâche

Cockpit : étape faite, livrable ajouté (voir skill `cockpit`). Fiche de reprise si le chantier est long (skill `reprise-livrable`).

# 10 choses que Claude fait à ta place : les 10 prompts à copier-coller

Chaque usage commence par ce que tu y gagnes, puis comment le faire.

*Ressource du reel Reflex IA n°20. À jour au 30 novembre 2026.*

Tout se fait dans Claude (l'application ou claude.ai). Remplace ce qui est entre crochets.
Pour chaque usage, la ligne **« À connecter »** dit quoi brancher (Paramètres de Claude → Connecteurs), comme dans la vidéo.

Pour que Claude te rende de vrais fichiers (PDF, Word, Excel), active **« Create and edit files »** dans Paramètres → Capacités.

---

## 1. Zéro mail raté : ton brief du matin (mails à ne pas rater, rendez-vous, ce qui peut attendre)
**À connecter : Gmail, Google Agenda.** Crée une **tâche planifiée** (Cowork, offres payantes) qui tourne chaque matin à 7 h :
```
Chaque matin à 7 h, lis mes mails des dernières 24 heures et mon agenda du jour.
Fais-moi un brief court en 3 parties :
1. À ne pas rater : les mails importants (factures, devis, clients, école…) avec ce que je dois faire et avant quand.
2. Mes rendez-vous du jour.
3. Ce qui peut attendre (newsletters, promos), en une ligne.
Le lundi, ajoute le programme de la semaine.
```

## 2. Des heures de rédaction : tes éléments bruts → un long document technique en PDF ou Word
**À connecter : rien** (création de fichiers incluse). Joins tes éléments bruts (notes, mesures, extraits, fichiers), puis :
```
Voici mes éléments bruts. Rédige-moi un [rapport technique / dossier de présentation / cahier des charges] complet, en [PDF / Word].
Pour qui : [lecteur]. Objectif : [ce que le document doit permettre].
Structure-le en bonne et due forme : sommaire, titres numérotés, tableaux, conclusion.
Style visuel : [sobre et pro / couleurs de ma marque : …], avec page de garde et pied de page.
```

## 3. Gagne de l'argent : tes abonnements non résiliés, chiffrés sur un an
**À connecter : Gmail** (pour le mail). Joins tes relevés de l'année (PDF ou CSV), puis :
```
Liste tous mes prélèvements récurrents : nom, montant, fréquence.
Signale ceux que je semble ne plus utiliser, et calcule ce qu'ils me coûtent par an.
Puis prépare dans Gmail le mail de résiliation pour chacun.
```

## 4. Fais valoir tes droits : colis abîmé : la réclamation avec la loi en ta faveur
**À connecter : Gmail.** Joins la photo du colis, puis :
```
Mon colis [numéro de commande] est arrivé abîmé le [date]. Voici la photo.
Rédige la réclamation au vendeur [nom], en citant les articles du Code de la consommation qui me donnent raison
(responsabilité du vendeur jusqu'à la livraison, article L. 216-4), et demande [remboursement / remplacement] sous 15 jours.
```

## 5. Au meilleur prix : il épluche les offres et te dit laquelle prendre
**À connecter : rien** (recherche web incluse).
```
Compare [les 3 offres / les 3 modèles] : [A], [B], [C].
Cherche sur le web : prix, garanties, avis clients récents.
Fais-moi un tableau, puis dis-moi laquelle prendre pour mon cas : [ton besoin].
```

## 6. Un mois de contenu en une soirée : posts et de carrousels en une conversation
**À connecter : Claude Code** (pour générer les images des carrousels, comme Reflex IA).
```
Je suis [ton métier]. Prépare mes posts de [mois] : 3 par semaine, dont 1 carrousel.
Pour chaque post : l'accroche, le texte, et pour les carrousels une idée par slide.
Puis crée les slides en images 1080 × 1350 avec mes couleurs : [couleurs].
```

## 7. Ton site pro, sans agence
**À connecter : Claude Code, GitHub, Cloudflare** (le site reflex-ia.com est fait comme ça).
```
Fais-moi le site de mon activité : [ce que tu fais, pour qui, où].
Pages : présentation, offres avec prix, produits, blog, contact.
Style : [moderne / chaleureux / sobre], couleurs : [couleurs].
Mets-le en ligne sur Cloudflare Pages depuis mon dépôt GitHub.
```

## 8. Ton outil sur mesure : ton appli, codée devant toi, partagée en un lien
**À connecter : rien** (appli dans Claude).
```
Fais-moi une appli pour suivre [mes devis / mes dépenses / ma semaine].
Je veux pouvoir : [ajouter, changer un statut, filtrer, voir un total].
Garde mes données, fais simple, utilisable sur téléphone. Puis publie-la pour que je la partage par un lien.
```

## 9. Un voyage sans prise de tête : tout ton voyage, dans une appli que tu modifies en lui parlant
**À connecter : rien** (recherche web incluse).
```
Organise-moi [4 jours à Lisbonne] du [date] au [date], pour [nombre] personnes, budget [montant].
Billets, hôtel, visites jour par jour, budget total.
Mets tout dans une petite application de voyage que je modifierai en te parlant.
```
Ensuite : « Ajoute une journée à Sintra », « Remplace l'hôtel par un moins cher »…

## 10. Un vrai assistant
**À connecter : Gmail, Google Drive, Google Agenda, Claude dans Chrome.**
```
Voici mon contexte : [ton métier, ta famille, tes priorités].
Retrouve [la facture de ma chaudière] dans mon Drive.
Puis commande [les filtres pour l'entretien] : prépare le panier, je valide moi-même.
```

---

## Pour aller plus loin
- Plus tu donnes de contexte à Claude (qui tu es, ce que tu veux, pour qui), meilleur est le résultat.
- Garde un « Projet » Claude par sujet (entreprise, maison, voyage) : il se souvient des documents et des consignes.

## Sources (pages officielles, 30/11/2026)
- Créer et modifier des fichiers : https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude
- Tâches planifiées (brief du matin) : https://support.claude.com/en/articles/13854387 · https://claude.com/resources/use-cases/build-a-daily-briefing-across-your-tools
- Connecteurs Gmail, Google Agenda, Drive : https://claude.com/marketplace/connectors/gmail · https://claude.com/marketplace/connectors/google-calendar
- Recherche web : https://claude.com/blog/web-search
- Applications (artifacts) et partage : https://claude.com/blog/build-artifacts
- Claude dans Chrome : https://support.claude.com/en/articles/12902428
- Code de la consommation, article L. 216-4 (transfert des risques à la prise de possession) : https://www.legifrance.gouv.fr

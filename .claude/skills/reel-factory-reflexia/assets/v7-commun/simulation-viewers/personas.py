"""Génère 100 personas stratifiés (seed fixe) -> personas.json"""
import json, random, sys
random.seed(20261217)
groupes = [("entrepreneur ou indépendant non-tech", 35, True), ("créateur de contenu ou freelance marketing", 15, True),
           ("développeur", 15, True), ("salarié curieux d'IA", 15, True), ("étudiant", 10, True),
           ("hors cible : aucun intérêt pour l'IA", 10, False)]
metiers = {
 "entrepreneur ou indépendant non-tech": ["coach business", "artisan menuisier", "gérante d'une boutique en ligne de cosmétiques", "consultant RH", "agent immobilier", "fleuriste", "comptable indépendant", "photographe de mariage", "restaurateur", "kiné en libéral", "formatrice en langues", "gérant d'une agence de voyage", "architecte d'intérieur", "créatrice de bijoux", "plombier à son compte"],
 "créateur de contenu ou freelance marketing": ["community manager freelance", "youtubeur tech", "rédactrice web SEO", "monteur vidéo freelance", "créatrice Instagram lifestyle", "consultant growth", "graphiste freelance"],
 "développeur": ["développeur web front-end", "développeur back-end Java", "dev full-stack en startup", "étudiant en reconversion dev", "développeuse mobile", "lead dev", "dev freelance WordPress"],
 "salarié curieux d'IA": ["chef de projet dans une banque", "assistante de direction", "commercial B2B", "responsable marketing PME", "enseignant", "infirmière", "contrôleur de gestion"],
 "étudiant": ["étudiant en école de commerce", "étudiante en informatique", "étudiant en design", "lycéen en terminale", "étudiante en droit"],
 "hors cible : aucun intérêt pour l'IA": ["retraité passionné de jardinage", "mère au foyer qui suit des recettes", "chauffeur routier fan de foot", "étudiante en art qui suit la mode", "ouvrier du BTP qui regarde de l'humour", "vendeuse en prêt-à-porter"],
}
pays = ["France"]*7 + ["Belgique", "Suisse", "Québec", "Maroc", "Sénégal", "Côte d'Ivoire", "Tunisie"]
contextes = ["fatigué le soir dans son canapé, scrolle machinalement", "pause déjeuner, 10 minutes devant soi", "dans les transports, debout, attention dispersée",
             "au lit avant de dormir", "entre deux réunions, pressé", "dimanche après-midi, détendu et curieux", "le matin au café, assez concentré"]
heures = {"fatigué le soir dans son canapé, scrolle machinalement": "22h", "pause déjeuner, 10 minutes devant soi": "12h30", "dans les transports, debout, attention dispersée": "8h15",
          "au lit avant de dormir": "23h30", "entre deux réunions, pressé": "15h", "dimanche après-midi, détendu et curieux": "16h", "le matin au café, assez concentré": "7h45"}
P = []
i = 0
for g, n, cible in groupes:
    for _ in range(n):
        i += 1
        if g == "développeur": fam = random.choices(["aucune", "moyenne", "experte"], [2, 5, 4])[0]
        elif not cible: fam = random.choices(["aucune", "moyenne"], [9, 1])[0]
        else: fam = random.choices(["aucune", "moyenne", "experte"], [5, 4, 1])[0]
        ctx = random.choice(contextes)
        P.append({"id": f"V{i:03d}", "groupe": g, "cible": cible, "metier": random.choice(metiers[g]),
                  "age": random.randint(18, 26) if g == "étudiant" else random.randint(24, 62),
                  "pays": random.choice(pays), "familiarite_claude": fam, "contexte": ctx, "heure": heures[ctx],
                  "son_coupe": False,
                  "tendance_like": random.choice(["faible", "moyenne", "forte"]),
                  "tendance_enregistrer": random.choice(["faible", "faible", "moyenne", "forte"]),
                  "tendance_commenter": random.choice(["faible", "faible", "faible", "moyenne", "forte"])})
for p in random.sample(P, 30): p["son_coupe"] = True
json.dump(P, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(len(P), sum(p["son_coupe"] for p in P))

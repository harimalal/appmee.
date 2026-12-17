"""Classement de tous les reels simulés (cache) : score transparent, segment entrepreneurs non-tech, ordre de publication.
Usage : python3 classement.py   → CONTENT/REELS_VEILLE/CLASSEMENT_REELS.md + CONTENT/REELS_VEILLE/classement.png
"""
import glob, json, os, sys, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import simcache as sc  # noqa: E402
ROOT = sc.ROOT; OUT = os.path.join(ROOT, "CONTENT/REELS_VEILLE")
# sujet (pour ne pas publier deux sujets proches d'affilée) et titre court, d'après CONTENT/REELS_INSTAGRAM/INDEX.md
INFO = {"1": ("seo", "285 pages non indexées"), "2": ("chrome", "463 vidéos YouTube supprimées"), "3": ("carrousel", "Carrousel à moins d'1 €"),
        "3b": ("carrousel", "Carrousel à moins d'1 € (principe)"), "4": ("blog", "Blog Factory : 64 articles"), "5": ("comparatifs", "28 comparatifs d'outils IA"),
        "6": ("site", "Mon site tourne à 0 €"), "7": ("carrousel", "Trois marques, un seul système"), "7b": ("carrousel", "Trois marques (principe)"),
        "8": ("contenu", "Content Factory"), "9": ("reels", "Reel Factory"), "10": ("site", "Tout mon site a changé de look"),
        "11": ("choisir-outil", "Le match outils vidéo IA"), "12": ("choisir-outil", "Le match productivité"), "13": ("choisir-outil", "Quelle IA choisir"),
        "14": ("choisir-outil", "IA d'images : laquelle ?"), "15": ("prompt", "ChatGPT te dit toujours oui ?"), "16": ("prompt", "Ton texte sent l'IA ?"),
        "17": ("reels", "Mes reels montés par Claude Code"), "18": ("usage", "Des centaines d'euros dorment chez toi"), "19": ("usage", "Ton CV trié par un robot ?"),
        "20": ("claude-usages", "10 choses que Claude fait à ta place"), "21-v8": ("claude-systeme", "Ne réinvente pas la roue"), "22-v8": ("notion", "Ton matin sans Notion"),
        "23": ("blog", "Blog Factory expliqué"), "24": ("claude-cloud", "Ne reste pas esclave de l'IA (cloud)"), "25": ("reels", "Pourquoi tes reels sont swipés en 3 s"),
        "26": ("agents-code", "Agents de code : 500 $ finit dernier"), "26-autonomie": ("agents-code", "Agents de code : Tu lances, il livre"),
        "27": ("claude-cloud", "Ordi fermé, tes skills tournent"), "27-noncodeurs": ("claude-systeme", "Tu réexpliques tout à ton IA ?"),
        "28": ("claude-usages", "Tu utilises Claude… au niveau 1 ?")}


def num_of(f):
    b = os.path.basename(f).replace("reel-instagram-reflexia-", "").replace(".mp4", "")
    return b


def main():
    P = {p["id"]: p for p in sc.personas()}
    cible = [i for i in P if P[i]["groupe"].startswith("entrepreneur")]
    rows = []
    for mp in sorted(glob.glob(os.path.join(sc.CACHE, "*", "meta.json"))):
        m = json.load(open(mp)); f = os.path.join(ROOT, m["fichier"])
        if "REELS_INSTAGRAM" not in m["fichier"] or not os.path.exists(f) or sc.sha(f) != m["sha"] or len(sc.rows(f)) < 90: continue
        n = num_of(f); mm = sc.metrics(f); mc = sc.metrics(f, cible); dr = sc.drops(f, 1)
        R = sc.rows(f); cat = collections.Counter(r["ans"].get("categorie_depart") for r in R.values() if r["ans"].get("categorie_depart") != "aucune").most_common(1)
        rows.append({"n": n, "f": f, "m": mm, "mc": mc, "score": sc.score(mm), "score_c": sc.score(mc), "drop": dr[0] if dr else None,
                     "cat": cat[0] if cat else ("aucune", 0), "verdict": sc.verdict(f)})
    rows.sort(key=lambda r: -r["score"])
    ref = next((r for r in rows if r["n"] == "28"), None)
    p = lambda x: f"{x[0]*100:.0f}"
    L = ["# Classement des reels Reflex IA (simulation 100 viewers IA)", "",
         "Simulation, pas de vrais viewers : sert à comparer et à repérer les moments faibles, pas à prédire des vues. Mêmes 100 personas fixes, appels isolés, contexte de feed anti-complaisance (`CONTENT/REELS_COMMUN/simulation-viewers/`). Les taux d'engagement simulés sont bien au-dessus du réel ; seul l'ordre compte, à confirmer avec `CONTENT/REELS_VEILLE/simulations/calibration.csv`.", "",
         "**Score /100 = 50 % durée regardée + 30 % enregistrements + 20 % rétention 3 s** (moyennes sur les 100 viewers). Référence DA : n°28. Contrôle : n°1 (avant les règles de hook).", "",
         "| Rang | N° | Reel | Score | Score non-tech | Rét. 3 s | Durée vue | Complétion | Enreg. | Comment. | Abonn. | Durée | Verdict vs n°28 |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, r in enumerate(rows, 1):
        m = r["m"]
        L.append(f"| {k} | {r['n']} | {INFO.get(r['n'], ('', r['n']))[1]} | **{r['score']:.0f}** | {r['score_c']:.0f} | {p(m['ret3'])} % | {p(m['pct'])} % | {p(m['comp'])} % | {p(m['save'])} % | {p(m['comment'])} % | {p(m['follow'])} % | {m['duree']:.0f} s | {r['verdict']} |")
    L += ["", "IC 95 % : environ ± 8 à 10 pts sur chaque pourcentage (100 viewers). Deux reels à moins de ~8 pts de score sont à égalité.", "",
          "## Segment entrepreneurs non-tech (35 viewers, notre cible)", "", "| N° | Reel | Score non-tech | Rét. 3 s | Durée vue | Enreg. |", "|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: -r["score_c"]):
        mc = r["mc"]; L.append(f"| {r['n']} | {INFO.get(r['n'], ('', r['n']))[1]} | {r['score_c']:.0f} | {p(mc['ret3'])} % | {p(mc['pct'])} % | {p(mc['save'])} % |")
    # ordre de publication : meilleur score d'abord, jamais deux sujets proches d'affilée, une seule version par numéro de base
    pool = [r for r in rows if r["n"] not in ("1",)]
    seen_base, order, last = set(), [], None
    cand = list(pool)
    while cand and len(order) < 10:
        pick = next((r for r in cand if INFO.get(r["n"], ("?",))[0] != last and r["n"].split("-")[0].rstrip("b") not in seen_base), None)
        if pick is None: pick = next((r for r in cand if r["n"].split("-")[0].rstrip("b") not in seen_base), None)
        if pick is None: break
        order.append(pick); cand.remove(pick); seen_base.add(pick["n"].split("-")[0].rstrip("b")); last = INFO.get(pick["n"], ("?",))[0]
    L += ["", "## Ordre de publication recommandé (10 premiers)", "",
          "Règle : meilleur score d'abord, une seule version par reel (la mieux classée ; l'autre sert de test A/B plus tard), jamais deux sujets proches d'affilée.", ""]
    for k, r in enumerate(order, 1): L.append(f"{k}. **n°{r['n']}** · {INFO.get(r['n'], ('', r['n']))[1]} (score {r['score']:.0f}, sujet « {INFO.get(r['n'], ('?',))[0]} »)")
    if ref:
        bad = [r for r in rows if r["n"] != "28" and (r["m"]["pct"][0] < ref["m"]["pct"][0] - 0.15 or r["m"]["save"][0] < ref["m"]["save"][0] - 0.15)]
        L += ["", "## À retravailler (durée vue ou enregistrements < n°28 − 15 pts)", "", "| N° | Reel | Écart durée vue | Écart enreg. | Raison n°1 de départ | Plus grosse chute |", "|---|---|---|---|---|---|"]
        for r in sorted(bad, key=lambda r: r["score"]):
            d = r["drop"]
            L.append(f"| {r['n']} | {INFO.get(r['n'], ('', r['n']))[1]} | {(r['m']['pct'][0]-ref['m']['pct'][0])*100:+.0f} pts | {(r['m']['save'][0]-ref['m']['save'][0])*100:+.0f} pts | {r['cat'][0]} ({r['cat'][1]}) | "
                     + (f"{d['seconde']} s : {d['departs']} départs, « {d['exemple'][:110]} »" if d else "—") + " |")
    simulated = {r["n"] for r in rows}
    missing = [k for k in INFO if k not in simulated]
    L += ["", "## Non simulés (budget)", "", (", ".join(f"n°{k}" for k in missing) or "aucun") + ". Pour les ajouter : `CONTENT/REELS_COMMUN/simulation-viewers/simuler-reel.sh CONTENT/REELS_INSTAGRAM/reel-instagram-reflexia-N.mp4 n°N` (≈ 0,6 à 1,5 $ par reel selon la durée, prix pire cas)."]
    open(os.path.join(OUT, "CLASSEMENT_REELS.md"), "w").write("\n".join(L) + "\n")
    # graphique
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    rr = rows[::-1]
    fig, ax = plt.subplots(figsize=(10, 0.42 * len(rr) + 1.6), dpi=150)
    cols = ["#D9480F" if r["n"] == "28" else "#8A8A8A" if r["n"] == "1" else "#2F6FDE" for r in rr]
    ax.barh([f"n°{r['n']} · {INFO.get(r['n'], ('', r['n']))[1]}" for r in rr], [r["score"] for r in rr], color=cols)
    for y, r in enumerate(rr): ax.text(r["score"] + 0.8, y, f"{r['score']:.0f}", va="center", fontsize=9)
    ax.set_xlabel("Score /100 (50 % durée vue + 30 % enregistrements + 20 % rétention 3 s)"); ax.set_xlim(0, 100)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    ax.set_title("Classement simulé des reels (100 viewers IA) · orange = n°28 référence, gris = n°1 contrôle", loc="left", fontweight="bold", fontsize=11)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, "classement.png")); plt.close(fig)
    print("\n".join(L))


if __name__ == "__main__":
    main()

"""Calibration simulation ↔ vraies stats Instagram.
Usage : python3 calibration.py [csv]   (défaut : CONTENT/REELS_VEILLE/simulations/calibration.csv)
  init : python3 calibration.py --init   → (re)crée/complète le CSV avec toutes les vidéos simulées (colonnes réelles laissées vides, jamais écrasées)
Dès que ≥ 5 lignes ont des vraies stats, calcule la corrélation (Pearson + Spearman) simulation ↔ réel.
"""
import csv, json, os, sys, glob
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CSV = os.path.join(ROOT, "CONTENT/REELS_VEILLE/simulations/calibration.csv")
COLS = ["video", "fichier", "sha", "date_publication", "vues", "retention_3s_reelle_pct", "duree_moy_regardee_s", "enregistrements",
        "retention_3s_simulee_pct", "duree_moy_simulee_s", "enregistrement_simule_pct", "score_simule"]
PAIRS = [("retention_3s_reelle_pct", "retention_3s_simulee_pct"), ("duree_moy_regardee_s", "duree_moy_simulee_s"),
         ("enregistrements", "enregistrement_simule_pct")]


def init():
    import simcache as sc
    old = {}
    if os.path.exists(CSV):
        for r in csv.DictReader(open(CSV), delimiter=";"): old[r["sha"]] = r
    rows = []
    for d in sorted(glob.glob(os.path.join(sc.CACHE, "*", "meta.json"))):
        m = json.load(open(d)); p = os.path.join(ROOT, m["fichier"])
        if not os.path.exists(p) or len(sc.rows(p)) < 90: continue
        mm = sc.metrics(p)
        r = old.get(m["sha"], {}); r.update({"video": m["nom"], "fichier": m["fichier"], "sha": m["sha"],
              "retention_3s_simulee_pct": f"{mm['ret3'][0]*100:.0f}", "duree_moy_simulee_s": f"{mm['pct'][0]*mm['duree']:.1f}",
              "enregistrement_simule_pct": f"{mm['save'][0]*100:.0f}", "score_simule": f"{sc.score(mm):.0f}"})
        rows.append(r)
    with open(CSV, "w", newline="") as f:
        w = csv.DictWriter(f, COLS, delimiter=";", extrasaction="ignore"); w.writeheader(); [w.writerow({c: r.get(c, "") for c in COLS}) for r in rows]
    print(len(rows), "lignes →", os.path.relpath(CSV, ROOT))


def num(x):
    try: return float(str(x).replace(",", ".").replace("%", "").strip())
    except ValueError: return None


def correl(path):
    R = list(csv.DictReader(open(path), delimiter=";"))
    for real, simk in PAIRS:
        xy = [(num(r[real]), num(r[simk])) for r in R if num(r.get(real)) is not None and num(r.get(simk)) is not None]
        if real == "enregistrements":  # en taux pour 100 vues
            xy = [(num(r[real]) / num(r["vues"]) * 100, num(r[simk])) for r in R if num(r.get(real)) is not None and num(r.get("vues")) and num(r.get(simk)) is not None]
        if len(xy) < 5: print(f"{real} : {len(xy)} ligne(s) remplie(s), il en faut 5 pour calculer"); continue
        x, y = np.array(xy).T
        rk = lambda a: np.argsort(np.argsort(a))
        print(f"{real} ↔ {simk} : n={len(xy)} · Pearson r={np.corrcoef(x, y)[0,1]:.2f} · Spearman ρ={np.corrcoef(rk(x), rk(y))[0,1]:.2f}"
              " (ρ > 0,6 = la simulation classe bien les reels ; < 0,3 = elle ne prédit pas)")


if __name__ == "__main__":
    if "--init" in sys.argv: init()
    else: correl(sys.argv[1] if len(sys.argv) > 1 else CSV)

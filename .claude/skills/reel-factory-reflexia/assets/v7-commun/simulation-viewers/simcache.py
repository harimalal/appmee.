"""Simulation 100 viewers en routine, avec cache par vidéo (hash du fichier) : une vidéo déjà testée n'est jamais repayée.

Usage (depuis la racine du dépôt) :
  python3 simcache.py estimer  <mp4> [...]                 # coût estimé, rien n'est appelé
  python3 simcache.py simuler  <mp4> [--nom N] [--max-usd X] [--oui]
  python3 simcache.py rapport  <mp4> [--nom N]             # rapport court vs référence n°28 et contrôle n°1
  python3 simcache.py importer                             # range les anciennes simulations dans le cache (si le fichier n'a pas changé depuis)
Prix par défaut = pire cas lu sur ai.google.dev/gemini-api/docs/pricing le 17/12/2026 (1,50 $/M entrée, 7,50 $/M sortie) ;
à ajuster avec SIM_PRICE_IN / SIM_PRICE_OUT. Même protocole que sim.py (100 personas fixes, appels isolés, feed anti-complaisance).
"""
import hashlib, json, os, sys, subprocess, time, tempfile, random
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sim  # noqa: E402  (protocole : prompt, schéma, upload, call)

ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CACHE = os.path.join(ROOT, "CONTENT", "REELS_VEILLE", "simulations", "cache")
PERSONAS = os.path.join(HERE, "personas.json")
PIN = float(os.environ.get("SIM_PRICE_IN", "1.50")); POUT = float(os.environ.get("SIM_PRICE_OUT", "7.50"))
TOK_S_SON, TOK_S_MUET, TOK_PROMPT, TOK_OUT = 103.0, 78.0, 450.0, 280.0  # mesurés sur 1 300 appels (16-17/12)
REF_NAME = "n°28 (référence)"; REF_FILE = os.path.join(ROOT, "CONTENT/REELS_INSTAGRAM/reel-instagram-reflexia-28.mp4")
CTRL_FILE = os.path.join(ROOT, "CONTENT/REELS_INSTAGRAM/reel-instagram-reflexia-1.mp4")
B = 1000


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""): h.update(ch)
    return h.hexdigest()[:16]


def duree(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout)


def cdir(path):
    d = os.path.join(CACHE, sha(path)); os.makedirs(d, exist_ok=True); return d


def personas():
    return json.load(open(PERSONAS))


def estimer(path):
    d = duree(path); P = personas()
    tin = sum((TOK_S_MUET if p["son_coupe"] else TOK_S_SON) * d + TOK_PROMPT for p in P); tout = TOK_OUT * len(P)
    return d, tin, tout, tin / 1e6 * PIN + tout / 1e6 * POUT


def rows(path):
    fp = os.path.join(cdir(path), "raw.jsonl"); R = {}
    if os.path.exists(fp):
        for l in open(fp):
            x = json.loads(l)
            if "ans" in x: R[x["viewer"]] = x
    return R


def meta_write(path, nom):
    d = cdir(path); mp = os.path.join(d, "meta.json")
    m = json.load(open(mp)) if os.path.exists(mp) else {}
    m.update({"fichier": os.path.relpath(path, ROOT), "nom": nom or m.get("nom") or os.path.basename(path), "duree": duree(path), "sha": sha(path)})
    json.dump(m, open(mp, "w"), ensure_ascii=False, indent=1)
    return m


def simuler(path, nom=None, max_usd=3.0, oui=False, workers=8):
    m = meta_write(path, nom); P = personas(); done = rows(path)
    todo = [p for p in P if p["id"] not in done]
    d, tin, tout, usd = estimer(path); usd_todo = usd * len(todo) / len(P)
    print(f"{m['nom']} · {d:.1f} s · déjà en cache : {len(done)}/100 · à faire : {len(todo)} appels · coût estimé ≈ {usd_todo:.2f} $ "
          f"(prix pris : {PIN} $/M entrée, {POUT} $/M sortie)", flush=True)
    if not todo: return 0.0
    if usd_todo > max_usd: print(f"STOP : au-dessus du plafond {max_usd} $ (--max-usd)"); return None
    if not oui: print("Ajoute --oui pour lancer."); return None
    dd = cdir(path); fp = os.path.join(dd, "files.json")
    f = json.load(open(fp)) if os.path.exists(fp) else {}
    if not f or time.time() - f.get("uploaded", 0) > 40 * 3600:  # les fichiers Gemini expirent à 48 h
        muted = os.path.join(tempfile.gettempdir(), f"simc_{sha(path)}_muet.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-an", "-c:v", "copy", muted], check=True)
        a = sim.upload(path, f"{sha(path)}-son"); b = sim.upload(muted, f"{sha(path)}-muet")
        f = {"duree": d, "son": {"uri": a["uri"], "name": a["name"]}, "muet": {"uri": b["uri"], "name": b["name"]}, "uploaded": time.time()}
        json.dump(f, open(fp, "w"), indent=1)
    vid = sha(path); rng = random.Random(7); rng.shuffle(todo)
    with open(os.path.join(dd, "raw.jsonl"), "a") as log, ThreadPoolExecutor(workers) as ex:
        futs = [ex.submit(sim.call, p, vid, f, "cache", log) for p in todo]
        for i, fu in enumerate(as_completed(futs), 1):
            if i % 25 == 0: print(f"  {i}/{len(todo)}", flush=True)
    R = rows(path)
    u = [r.get("usage", {}) for r in R.values() if r["viewer"] in {p["id"] for p in todo}]
    tin_r = sum(x.get("promptTokenCount", 0) for x in u); tout_r = sum(x.get("candidatesTokenCount", 0) + x.get("thoughtsTokenCount", 0) for x in u)
    cost = tin_r / 1e6 * PIN + tout_r / 1e6 * POUT
    m = json.load(open(os.path.join(dd, "meta.json"))); m.setdefault("depenses", []).append({"date": time.strftime("%Y-%m-%d %H:%M"), "appels": len(u), "tokens_in": tin_r, "tokens_out": tout_r, "usd": round(cost, 3)})
    json.dump(m, open(os.path.join(dd, "meta.json"), "w"), ensure_ascii=False, indent=1)
    print(f"fait : {len(R)}/100 réponses valides · coût réel ≈ {cost:.2f} $")
    return cost


# ---------- métriques ----------
rng = np.random.default_rng(20261217)


def watched(r, dur):
    s = r["ans"].get("swipe_second")
    if s is None or r["ans"].get("regarde_jusqu_au_bout"): return dur
    return float(min(max(s, 0.0), dur))


def ci(a):
    a = np.asarray(a, float)
    if not len(a): return [float("nan")] * 3
    bs = [a[rng.integers(0, len(a), len(a))].mean() for _ in range(B)]
    return [float(a.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]


def per_viewer(path):
    dur = duree(path); R = rows(path); V = {}
    for i, r in R.items():
        w = watched(r, dur)
        V[i] = {"w": w, "pct": w / dur, "ret3": float(w > 3), "ret6": float(w > 6), "comp": float(w >= dur - 1e-6),
                **{k: float(bool(r["ans"].get(k))) for k in ["like", "save", "share", "comment", "follow"]}}
    return dur, R, V


KEYS = ["ret3", "ret6", "pct", "comp", "save", "like", "comment", "share", "follow"]


def metrics(path, ids=None):
    dur, R, V = per_viewer(path)
    ids = [i for i in (ids or V) if i in V]
    m = {k: ci([V[i][k] for i in ids]) for k in KEYS}; m["n"] = len(ids); m["duree"] = dur
    w = np.array([V[i]["w"] for i in ids])
    m["curve"] = [float(((w > t) | (w >= dur - 1e-6)).mean()) for t in np.arange(0, dur + 0.01, 0.5)] if len(w) else []
    return m


def drops(path, top=3):
    dur, R, V = per_viewer(path); out = []
    sw = [(r["ans"]["swipe_second"], r) for r in R.values() if r["ans"].get("swipe_second") is not None and not r["ans"].get("regarde_jusqu_au_bout")]
    from collections import Counter
    c = Counter(int(s) for s, _ in sw)
    for sec, n in c.most_common(top):
        rs = [r for s, r in sw if int(s) == sec]
        cat = Counter(r["ans"].get("categorie_depart") for r in rs).most_common(1)[0][0]
        ex = rs[0]["ans"].get("raison_depart", "")
        out.append({"seconde": sec, "departs": n, "categorie": cat, "exemple": ex})
    return out


def paired(pa, pb, key):
    _, _, A = per_viewer(pa); _, _, Bv = per_viewer(pb)
    ids = [i for i in A if i in Bv]
    return ci([A[i][key] - Bv[i][key] for i in ids]) + [len(ids)]


def score(m):
    """Score transparent /100 = 50 % durée regardée + 30 % enregistrements + 20 % rétention 3 s."""
    return 100 * (0.5 * m["pct"][0] + 0.3 * m["save"][0] + 0.2 * m["ret3"][0])


def verdict(path):
    if not rows(REF_FILE) or os.path.abspath(path) == os.path.abspath(REF_FILE): return "référence"
    d = paired(path, REF_FILE, "pct"); s = paired(path, REF_FILE, "save")
    if d[1] > 0 and s[0] >= 0: return "AU-DESSUS du n°28"
    if d[2] < 0 or s[2] < 0:
        if d[0] < -0.15 or s[0] < -0.15: return "EN DESSOUS du n°28 (> 15 pts : corriger le passage de plus grosse chute)"
        return "en dessous du n°28"
    return "au niveau du n°28 (écart non significatif)"


def pct(x): return f"{x[0]*100:.0f} % [{x[1]*100:.0f}–{x[2]*100:.0f}]"


def rapport(path, nom=None):
    m0 = meta_write(path, nom); m = metrics(path); P = {p["id"]: p for p in personas()}
    cible = [i for i in P if P[i]["groupe"].startswith("entrepreneur")]
    mc = metrics(path, cible)
    L = [f"# Simulation 100 viewers : {m0['nom']}", "", f"Fichier `{m0['fichier']}` · {m['duree']:.1f} s · {m['n']} viewers simulés (IA, pas de vrais viewers) · protocole `CONTENT/REELS_COMMUN/simulation-viewers/`", "",
         f"**Verdict : {verdict(path)}** · score {score(m):.0f}/100 (50 % durée regardée + 30 % enregistrements + 20 % rétention 3 s)", "",
         "| Métrique | Cette vidéo | Entrepreneurs non-tech (35) |", "|---|---|---|"]
    lab = {"ret3": "Rétention 3 s", "ret6": "Rétention 6 s", "pct": "Durée regardée", "comp": "Complétion", "save": "Enregistrement", "like": "Like", "comment": "Commentaire", "share": "Partage", "follow": "Abonnement"}
    for k in KEYS: L.append(f"| {lab[k]} | {pct(m[k])} | {pct(mc[k])} |")
    for ref, rn in [(REF_FILE, "n°28 (référence)"), (CTRL_FILE, "n°1 (contrôle)")]:
        if rows(ref) and os.path.abspath(ref) != os.path.abspath(path):
            L += ["", f"**Comparaison appariée avec {rn}** (mêmes 100 viewers, écart en points, IC 95 %) :"]
            for k in ["ret3", "pct", "save", "comment"]:
                d = paired(path, ref, k); L.append(f"- {lab[k]} : {d[0]*100:+.0f} pts [{d[1]*100:+.0f} ; {d[2]*100:+.0f}]")
    L += ["", "**3 plus grosses chutes** :"] + [f"- {x['seconde']} s : {x['departs']} départs, surtout « {x['categorie']} » (ex. « {x['exemple']} »)" for x in drops(path)]
    out = os.path.join(cdir(path), "RAPPORT.md"); open(out, "w").write("\n".join(L) + "\n")
    courbe(path, os.path.join(cdir(path), "retention.png"), m0["nom"])
    print("\n".join(L)); print("\n→", os.path.relpath(out, ROOT))


def courbe(path, out, nom):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(9, 4.5), dpi=150)
    for p, lab, c, ls in [(path, nom, "#D9480F", "-"), (REF_FILE, "n°28 (référence)", "#2F6FDE", "-"), (CTRL_FILE, "n°1 (contrôle)", "#8A8A8A", "--")]:
        if not rows(p) or (p != path and os.path.abspath(p) == os.path.abspath(path)): continue
        c_ = metrics(p)["curve"]; ax.step(np.arange(len(c_)) * 0.5, np.array(c_) * 100, where="post", color=c, ls=ls, lw=2.2, label=lab)
    ax.set_ylim(0, 102); ax.set_xlabel("secondes"); ax.set_ylabel("% encore là"); ax.legend(frameon=False)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    ax.set_title("Rétention simulée (100 viewers IA)", loc="left", fontweight="bold"); fig.tight_layout(); fig.savefig(out); plt.close(fig)


def importer():
    import glob
    n = 0
    for d in sorted(glob.glob(os.path.join(ROOT, "CONTENT/REELS_VEILLE/2026-12-17_simulation-*"))):
        F = json.load(open(os.path.join(d, "files.json")))
        raw = [json.loads(l) for l in open(os.path.join(d, "raw_main.jsonl"))]
        for v, f in F.items():
            p = os.path.join(ROOT, f["path"])
            rs = [r for r in raw if r.get("video") == v and "ans" in r]
            if not rs or not os.path.exists(p): continue
            if os.path.getmtime(p) > min(r["ts"] for r in rs): print("ignoré (fichier modifié depuis la simulation) :", v); continue
            have = rows(p)
            new = [r for r in rs if r["viewer"] not in have]
            if new:
                with open(os.path.join(cdir(p), "raw.jsonl"), "a") as fo:
                    for r in new: fo.write(json.dumps(r, ensure_ascii=False) + "\n")
                meta_write(p, None); n += len(new)
    print(n, "réponses importées")


if __name__ == "__main__":
    a = sys.argv; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    if a[1] == "estimer":
        for p in a[2:]:
            d, tin, tout, usd = estimer(p); print(f"{os.path.basename(p)} · {d:.1f} s · {tin/1e6:.2f} M tokens entrée · ≈ {usd:.2f} $ (déjà en cache : {len(rows(p))}/100)")
    elif a[1] == "simuler": simuler(a[2], opt("--nom"), float(opt("--max-usd", "3")), "--oui" in a)
    elif a[1] == "rapport": rapport(a[2], opt("--nom"))
    elif a[1] == "importer": importer()

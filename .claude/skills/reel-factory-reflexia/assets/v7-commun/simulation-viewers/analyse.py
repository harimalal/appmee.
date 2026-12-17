"""Analyse des réponses simulées : métriques, IC bootstrap, courbes, rapport de données (resultats.json + PNG).
Usage : python3 analyse.py <out_dir> <personas.json>
"""
import json, os, sys, random, collections
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out, pp = sys.argv[1], sys.argv[2]
P = {p["id"]: p for p in json.load(open(pp))}
files = json.load(open(os.path.join(out, "files.json")))
NOMS = {"n27": "n°27 « Ordi fermé »", "n26": "n°26 « 500 $ finit dernier »", "n26auto": "n°26 autonomie « Tu lances »",
        "n1": "n°1 (contrôle, avant règles hook)", "inspi": "Réf. externe (reel GitHub)"}
NOMS.update({"n28": "n°28 « Tu utilises Claude… au niveau 1 ? »", "n27nc": "n°27 non-codeurs « Tu réexpliques tout »", "inspi28": "Réf. externe (« 8 niveaux »)"})
ORDER = [v for v in ["n28", "n27nc", "n27", "n26", "n26auto", "n1", "inspi", "inspi28"] if v in files]


def load(tag):
    R = {}
    for l in open(os.path.join(out, f"raw_{tag}.jsonl")):
        d = json.loads(l)
        if "ans" in d:
            R[(d["viewer"], d["video"])] = d
    return R


main = load("main")
B = 1000
rng = np.random.default_rng(20261217)


def watched(d, dur):
    s = d["ans"].get("swipe_second")
    if s is None or d["ans"].get("regarde_jusqu_au_bout"):
        return dur
    return float(min(max(s, 0.0), dur))


def ci(arr, f=np.mean):
    arr = np.asarray(arr, float)
    if len(arr) == 0: return (float("nan"),) * 3
    bs = [f(arr[rng.integers(0, len(arr), len(arr))]) for _ in range(B)]
    return float(f(arr)), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


def metrics(ids, vid):
    dur = files[vid]["duree"]
    rows = [main[(i, vid)] for i in ids if (i, vid) in main]
    w = np.array([watched(d, dur) for d in rows])
    a = lambda k: np.array([1.0 if d["ans"].get(k) else 0.0 for d in rows])
    comp = np.array([1.0 if x >= dur - 1e-6 else 0.0 for x in w])
    m = {"n": len(rows), "duree": dur,
         "ret3": ci((w > 3).astype(float)), "ret6": ci((w > 6).astype(float)), "ret50": ci((w > dur / 2).astype(float)),
         "watch_s": ci(w), "watch_pct": ci(w / dur), "completion": ci(comp), "rewatch": ci(a("rewatch") * comp),
         "like": ci(a("like")), "save": ci(a("save")), "share": ci(a("share")), "comment": ci(a("comment")), "follow": ci(a("follow"))}
    m["curve"] = [float(((w > t) | (w >= dur - 1e-6)).mean()) if len(w) else 0 for t in np.arange(0, dur + 0.01, 0.5)]
    sw = [d["ans"]["swipe_second"] for d in rows if d["ans"].get("swipe_second") is not None and not d["ans"].get("regarde_jusqu_au_bout")]
    m["swipe_hist"] = collections.Counter(int(s) for s in sw).most_common(6)
    m["raisons"] = collections.Counter(d["ans"].get("categorie_depart") for d in rows if d["ans"].get("categorie_depart") != "aucune").most_common()
    fm = [d["ans"].get("moment_fort_seconde") for d in rows if d["ans"].get("moment_fort_seconde") is not None and watched(d, dur) > 0]
    m["moment_fort"] = collections.Counter(int(x) for x in fm).most_common(5)
    return m, rows, w


ALL = sorted(P)
CIBLE = [i for i in ALL if P[i]["cible"]]
HORS = [i for i in ALL if not P[i]["cible"]]
SON = [i for i in ALL if not P[i]["son_coupe"]]
MUET = [i for i in ALL if P[i]["son_coupe"]]
res = {"videos": {}, "segments": {}, "paired": {}, "retest": None}
W = {}
for v in ORDER:
    m, rows, w = metrics(ALL, v)
    res["videos"][v] = m
    W[v] = {d["viewer"]: watched(d, files[v]["duree"]) for d in rows}
    res["segments"][v] = {seg: {k: metrics(ids, v)[0][k] for k in ["n", "ret3", "watch_pct", "completion", "save"]}
                          for seg, ids in [("cible", CIBLE), ("hors cible", HORS), ("son", SON), ("son coupé", MUET)]}
    for g in sorted(set(P[i]["groupe"] for i in ALL)):
        ids = [i for i in ALL if P[i]["groupe"] == g]
        res["segments"][v]["groupe: " + g] = {k: metrics(ids, v)[0][k] for k in ["n", "ret3", "watch_pct", "completion", "save"]}


def paired(a, b, key):
    ids = [i for i in ALL if i in W[a] and i in W[b]]
    da, db = files[a]["duree"], files[b]["duree"]
    if key == "ret3": f = lambda v, i, d: float(W[v][i] > 3)
    elif key == "watch_pct": f = lambda v, i, d: W[v][i] / d
    elif key == "completion": f = lambda v, i, d: float(W[v][i] >= d - 1e-6)
    else: f = lambda v, i, d: float(bool(main[(i, v)]["ans"].get(key)))
    diff = np.array([f(a, i, da) - f(b, i, db) for i in ids])
    return ci(diff)


for a, b in [x for x in [("n28", "n27nc"), ("n28", "n27"), ("n28", "n26auto"), ("n28", "n26"), ("n28", "n1"), ("n28", "inspi28"), ("n27nc", "n27"), ("n27nc", "n1"), ("n27", "n26"), ("n27", "n26auto"), ("n26auto", "n26"), ("n27", "n1"), ("n26", "n1"), ("n26auto", "n1")] if x[0] in files and x[1] in files]:
    res["paired"][f"{a} - {b}"] = {k: paired(a, b, k) for k in ["ret3", "watch_pct", "completion", "save", "like", "follow"]}

# test-retest
rp = os.path.join(out, "raw_retest.jsonl")
if os.path.exists(rp):
    R2 = load("retest")
    dur = files["n27"]["duree"]
    ids = [v for (v, vid) in R2 if vid == "n27" and (v, "n27") in main]
    w1 = np.array([watched(main[(i, "n27")], dur) for i in ids]); w2 = np.array([watched(R2[(i, "n27")], dur) for i in ids])
    agree = lambda k: float(np.mean([bool(main[(i, "n27")]["ans"].get(k)) == bool(R2[(i, "n27")]["ans"].get(k)) for i in ids]))
    res["retest"] = {"n": len(ids), "corr_watch": float(np.corrcoef(w1, w2)[0, 1]) if len(ids) > 2 and w1.std() > 0 and w2.std() > 0 else None,
                     "mean_abs_diff_s": float(np.mean(np.abs(w1 - w2))), "ret3_1": float((w1 > 3).mean()), "ret3_2": float((w2 > 3).mean()),
                     "watch_pct_1": float((w1 / dur).mean()), "watch_pct_2": float((w2 / dur).mean()),
                     "same_completion": float(np.mean((w1 >= dur - 1e-6) == (w2 >= dur - 1e-6))),
                     "agree_save": agree("save"), "agree_like": agree("like"), "agree_follow": agree("follow")}

# verbatims
verb = {}
rs = random.Random(5)
for v in ORDER:
    rows = [main[(i, v)] for i in ALL if (i, v) in main]
    sel = rs.sample(rows, min(5, len(rows)))
    verb[v] = [{"viewer": d["viewer"], "profil": f"{P[d['viewer']]['metier']}, {P[d['viewer']]['age']} ans" + (" (son coupé)" if P[d['viewer']]['son_coupe'] else ""),
                "swipe": d["ans"].get("swipe_second"), "raison": d["ans"].get("raison_depart"), "comment": d["ans"].get("comment_texte"),
                "retient": d["ans"].get("ce_que_je_retiens")} for d in sel]
res["verbatims"] = verb
comments = {v: [main[(i, v)]["ans"].get("comment_texte") for i in ALL if (i, v) in main and main[(i, v)]["ans"].get("comment")] for v in ORDER}
res["comments"] = comments
usage = [d.get("usage", {}) for d in main.values()]
res["tokens"] = {"prompt": sum(u.get("promptTokenCount", 0) for u in usage), "output": sum(u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0) for u in usage), "calls": len(usage)}
errs = sum(1 for l in open(os.path.join(out, "raw_main.jsonl")) if '"error"' in l)
res["errors"] = errs
leak = {}
for v in ORDER:
    early = [main[(i, v)] for i in ALL if (i, v) in main and main[(i, v)]["ans"].get("swipe_second") is not None and not main[(i, v)]["ans"].get("regarde_jusqu_au_bout") and main[(i, v)]["ans"]["swipe_second"] < 5]
    vu = [d for d in early if "pas vu" not in (d["ans"].get("cta_compris") or "").lower() and "pas vu" not in (d["ans"].get("cta_compris") or "").lower().replace("l'ai", "")]
    leak[v] = {"swipe_avant_5s": len(early), "cta_decrit_quand_meme": len(vu)}
res["fuite"] = leak
json.dump(res, open(os.path.join(out, "resultats.json"), "w"), ensure_ascii=False, indent=1)

# graphiques
COL = {"n27": "#2F6FDE", "n26": "#E07A5F", "n26auto": "#7B61C9", "n1": "#8A8A8A", "inspi": "#3BA37A", "n28": "#D9480F", "n27nc": "#1098AD", "inspi28": "#94A93B"}
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(11, 6), dpi=150)
for v in ORDER:
    c = res["videos"][v]["curve"]; t = np.arange(0, len(c)) * 0.5
    ax.step(t, np.array(c) * 100, where="post", color=COL[v], lw=2.4 if v != "n1" else 2, ls="-" if v != "n1" else "--", label=NOMS[v])
ax.axvline(3, color="#bbb", lw=1, ls=":"); ax.text(3.2, 3, "3 s", color="#888")
ax.set_xlabel("secondes"); ax.set_ylabel("% de viewers simulés encore là"); ax.set_ylim(0, 102); ax.set_xlim(0, 90)
ax.set_title("Rétention simulée (100 viewers IA indépendants par vidéo)", loc="left", fontweight="bold")
ax.legend(frameon=False, loc="upper right"); ax.grid(axis="y", color="#eee")
fig.tight_layout(); fig.savefig(os.path.join(out, "retention.png"))
# zoom 0-15 s
ax.set_xlim(0, 15); ax.set_title("Rétention simulée : zoom sur les 15 premières secondes", loc="left", fontweight="bold")
fig.savefig(os.path.join(out, "retention-15s.png")); plt.close(fig)

fig, ax = plt.subplots(figsize=(11, 5.5), dpi=150)
keys = [("ret3", "Rétention 3 s"), ("completion", "Complétion"), ("like", "Like"), ("save", "Enregistrement"), ("share", "Partage"), ("comment", "Commentaire"), ("follow", "Abonnement")]
x = np.arange(len(keys)); bw = 0.16
for j, v in enumerate(ORDER):
    vals = [res["videos"][v][k][0] * 100 for k, _ in keys]
    lo = [res["videos"][v][k][0] * 100 - res["videos"][v][k][1] * 100 for k, _ in keys]
    hi = [res["videos"][v][k][2] * 100 - res["videos"][v][k][0] * 100 for k, _ in keys]
    ax.bar(x + (j - 2) * bw, vals, bw, color=COL[v], label=NOMS[v], yerr=[lo, hi], error_kw={"elinewidth": 0.8, "ecolor": "#555", "capsize": 2})
ax.set_xticks(x); ax.set_xticklabels([n for _, n in keys]); ax.set_ylabel("% des 100 viewers simulés")
ax.set_title("Rétention et engagement simulés (barres : IC 95 % bootstrap)", loc="left", fontweight="bold")
ax.legend(frameon=False, ncol=3, fontsize=9, loc="upper right"); ax.grid(axis="y", color="#eee")
fig.tight_layout(); fig.savefig(os.path.join(out, "engagement.png")); plt.close(fig)
print(json.dumps({v: {k: [round(x, 3) for x in res["videos"][v][k]] for k in ["ret3", "ret6", "ret50", "watch_s", "watch_pct", "completion", "rewatch", "like", "save", "share", "comment", "follow"]} for v in ORDER}, ensure_ascii=False))

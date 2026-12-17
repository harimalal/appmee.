"""Simulation de viewers indépendants sur de vraies vidéos (API Gemini).

Usage :
  python3 sim.py upload <out_dir> <id>=<mp4> ...      # téléverse chaque vidéo (avec et sans son), écrit files.json
  python3 sim.py count  <out_dir>                     # compte les tokens d'un appel type par vidéo
  python3 sim.py run    <out_dir> <personas.json> <ids,...> [--subset N --tag retest --seed S]

Chaque appel = 1 viewer × 1 vidéo, requête isolée (aucun historique), persona seul, température 1.0.
La clé est lue dans GOOGLE_API_KEY et n'est jamais écrite.
"""
import json, os, random, subprocess, sys, time, threading, tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

KEY = os.environ["GOOGLE_API_KEY"]
MODEL = os.environ.get("SIM_MODEL", "gemini-3.5-flash")
BASE = "https://generativelanguage.googleapis.com"
H = {"x-goog-api-key": KEY}

CATS = ["hook faible", "lenteur", "confus", "pas pour moi", "trop dense", "autre"]

SCHEMA = {
  "type": "OBJECT",
  "properties": {
    "premiere_impression": {"type": "STRING"},
    "swipe_second": {"type": "NUMBER", "nullable": True},
    "regarde_jusqu_au_bout": {"type": "BOOLEAN"},
    "rewatch": {"type": "BOOLEAN"},
    "raison_depart": {"type": "STRING"},
    "categorie_depart": {"type": "STRING", "enum": CATS + ["aucune"]},
    "moment_fort_seconde": {"type": "NUMBER", "nullable": True},
    "moment_fort_pourquoi": {"type": "STRING"},
    "like": {"type": "BOOLEAN"}, "save": {"type": "BOOLEAN"}, "share": {"type": "BOOLEAN"},
    "comment": {"type": "BOOLEAN"}, "comment_texte": {"type": "STRING"}, "follow": {"type": "BOOLEAN"},
    "ce_que_je_retiens": {"type": "STRING"},
    "cta_compris": {"type": "STRING"}
  },
  "required": ["premiere_impression", "swipe_second", "regarde_jusqu_au_bout", "rewatch", "raison_depart", "categorie_depart",
               "moment_fort_seconde", "moment_fort_pourquoi", "like", "save", "share", "comment", "comment_texte",
               "follow", "ce_que_je_retiens", "cta_compris"],
  "propertyOrdering": ["premiere_impression", "swipe_second", "regarde_jusqu_au_bout", "rewatch", "raison_depart", "categorie_depart",
                       "moment_fort_seconde", "moment_fort_pourquoi", "like", "save", "share", "comment", "comment_texte",
                       "follow", "ce_que_je_retiens", "cta_compris"]
}


def persona_text(p):
    son = "Ton téléphone est en silencieux : tu regardes SANS LE SON (tu n'entends rien, tu ne vois que l'image et le texte affiché)." if p["son_coupe"] \
        else "Le son est activé : tu entends la voix et les bruitages."
    return (f"Tu es une personne réelle : {p['metier']}, {p['age']} ans, {p['pays']}. Profil : {p['groupe']}. "
            f"Connaissance de Claude (l'IA d'Anthropic) : {p['familiarite_claude']}. "
            f"Situation : il est {p['heure']}, tu es {p['contexte']}. {son} "
            f"Tes habitudes sur Instagram : tu likes {p['tendance_like']}ment, tu enregistres un post de façon {p['tendance_enregistrer']}, "
            f"tu commentes de façon {p['tendance_commenter']}.").replace("faiblement", "rarement").replace("fortement", "souvent").replace("moyennement", "parfois")


def prompt(p, duree):
    return f"""{persona_text(p)}

Tu scrolles ton fil Instagram Reels, comme d'habitude. Cette vidéo vient d'apparaître dans ton fil, entre d'autres reels. Tu ne connais pas son auteur.
Swiper ne te coûte rien : un geste du pouce. Dans la vraie vie, tu swipes la grande majorité des reels en moins de 3 secondes, et tu ne regardes jusqu'au bout que ceux qui t'accrochent vraiment. Il n'y a ni bonne ni mauvaise réponse ; personne ne te juge ; sois toi-même, même si c'est sévère.

La vidéo dure {duree:.1f} secondes. Regarde-la seconde par seconde, comme cette personne, dans cette situation, et décide honnêtement :
1. D'abord ta première impression (1 phrase), puis À QUELLE SECONDE tu swipes (swipe_second, nombre décimal depuis le début ; null seulement si tu regardes jusqu'à la fin). Décide-le AVANT de penser au reste : si tu swipes, tu ne vois pas la suite, et tout ce qui suit dans ta réponse ne doit tenir compte que de ce que tu as vu avant de partir.
2. Si tu regardes jusqu'au bout : la relances-tu (rewatch) ?
3. La raison de ton départ (texte court, ta voix) et sa catégorie parmi : hook faible, lenteur, confus, pas pour moi, trop dense, autre (ou « aucune » si tu restes jusqu'au bout).
4. Le moment le plus fort pour toi (seconde + pourquoi), parmi ce que tu as vu.
5. Ce que tu fais vraiment, selon tes habitudes : like, save (enregistrer), share (envoyer à quelqu'un), comment (et le texte exact du commentaire, sinon ""), follow (t'abonner au compte).
6. Ce que tu retiens en une phrase, et ce que la vidéo te demandait de faire à la fin (cta_compris ; « je ne l'ai pas vu » si tu es parti avant).
Réponds uniquement en JSON selon le schéma."""


def upload(path, name):
    size = os.path.getsize(path)
    r = requests.post(f"{BASE}/upload/v1beta/files", headers={**H, "X-Goog-Upload-Protocol": "resumable", "X-Goog-Upload-Command": "start",
                      "X-Goog-Upload-Header-Content-Length": str(size), "X-Goog-Upload-Header-Content-Type": "video/mp4",
                      "Content-Type": "application/json"}, json={"file": {"display_name": name}}, timeout=60)
    r.raise_for_status()
    url = r.headers["x-goog-upload-url"]
    with open(path, "rb") as f:
        r = requests.post(url, headers={"Content-Length": str(size), "X-Goog-Upload-Offset": "0", "X-Goog-Upload-Command": "upload, finalize"}, data=f, timeout=600)
    r.raise_for_status()
    fi = r.json()["file"]
    for _ in range(120):
        st = requests.get(f"{BASE}/v1beta/{fi['name']}", headers=H, timeout=60).json()
        if st.get("state") == "ACTIVE":
            return st
        if st.get("state") == "FAILED":
            raise RuntimeError(f"upload failed {name}")
        time.sleep(3)
    raise RuntimeError("timeout ACTIVE")


def cmd_upload(out, pairs):
    files = {}
    fp = os.path.join(out, "files.json")
    if os.path.exists(fp):
        files = json.load(open(fp))
    for pr in pairs:
        vid, path = pr.split("=", 1)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout)
        muted = os.path.join(tempfile.gettempdir(), f"sim_{vid}_muet.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-an", "-c:v", "copy", muted], check=True)
        a = upload(path, f"{vid}-son"); b = upload(muted, f"{vid}-muet")
        files[vid] = {"path": path, "duree": dur, "son": {"uri": a["uri"], "name": a["name"]}, "muet": {"uri": b["uri"], "name": b["name"]}}
        print("uploaded", vid, dur)
        json.dump(files, open(fp, "w"), indent=1)


def body(p, f):
    v = f["muet"] if p["son_coupe"] else f["son"]
    return {"contents": [{"role": "user", "parts": [{"file_data": {"mime_type": "video/mp4", "file_uri": v["uri"]}},
                                                     {"text": prompt(p, f["duree"])}]}],
            "generationConfig": {"temperature": 1.0, "responseMimeType": "application/json", "responseSchema": SCHEMA,
                                 "thinkingConfig": {"thinkingBudget": int(os.environ.get("SIM_THINK", "1024"))}}}


def cmd_count(out):
    files = json.load(open(os.path.join(out, "files.json")))
    p = {"metier": "coach", "age": 40, "pays": "France", "groupe": "entrepreneur", "familiarite_claude": "aucune", "heure": "22h",
         "contexte": "fatigué", "son_coupe": False, "tendance_like": "moyenne", "tendance_enregistrer": "moyenne", "tendance_commenter": "faible"}
    for vid, f in files.items():
        b = body(p, f); b.pop("generationConfig")
        r = requests.post(f"{BASE}/v1beta/models/{MODEL}:countTokens", headers=H, json=b, timeout=120)
        print(vid, r.status_code, r.text[:200].replace("\n", " "))


lock = threading.Lock()


def call(p, vid, f, tag, log):
    b = body(p, f)
    last = None
    invalid = 0
    for attempt in range(7):
        try:
            r = requests.post(f"{BASE}/v1beta/models/{MODEL}:generateContent", headers=H, json=b, timeout=300)
            if r.status_code in (429, 500, 502, 503, 504):
                last = f"http {r.status_code}"; time.sleep(min(60, 2 ** attempt + random.random() * 2)); continue
            r.raise_for_status()
            j = r.json()
            txt = "".join(pt.get("text", "") for pt in j["candidates"][0]["content"]["parts"] if not pt.get("thought"))
            try:
                ans = json.loads(txt)
                assert isinstance(ans, dict) and "swipe_second" in ans
            except Exception:
                invalid += 1; last = "json invalide"
                if invalid <= 1: continue
                break
            rec = {"viewer": p["id"], "video": vid, "tag": tag, "son_coupe": p["son_coupe"], "ans": ans,
                   "usage": j.get("usageMetadata", {}), "ts": time.time()}
            with lock:
                log.write(json.dumps(rec, ensure_ascii=False) + "\n"); log.flush()
            return rec
        except (requests.RequestException, KeyError, IndexError) as e:
            last = str(e)[:120]; time.sleep(min(60, 2 ** attempt + random.random() * 2))
    with lock:
        log.write(json.dumps({"viewer": p["id"], "video": vid, "tag": tag, "error": last}, ensure_ascii=False) + "\n"); log.flush()
    return None


def cmd_run(out, personas_path, ids, subset=None, tag="main", seed=7, workers=8):
    files = json.load(open(os.path.join(out, "files.json")))
    P = json.load(open(personas_path))
    rng = random.Random(seed)
    if subset:
        P = rng.sample(P, subset)
    logp = os.path.join(out, f"raw_{tag}.jsonl")
    done = set()
    if os.path.exists(logp):
        for l in open(logp):
            d = json.loads(l)
            if "ans" in d: done.add((d["viewer"], d["video"]))
    jobs = [(p, v) for p in P for v in ids if (p["id"], v) not in done]
    rng.shuffle(jobs)  # ordre mélangé
    print(f"{len(jobs)} appels à faire ({len(done)} déjà faits)", flush=True)
    n = 0
    with open(logp, "a") as log, ThreadPoolExecutor(workers) as ex:
        futs = [ex.submit(call, p, v, files[v], tag, log) for p, v in jobs]
        for fu in as_completed(futs):
            n += 1
            if n % 25 == 0: print(n, "/", len(jobs), flush=True)


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "upload": cmd_upload(a[2], a[3:])
    elif a[1] == "count": cmd_count(a[2])
    elif a[1] == "run":
        kw = {}
        if "--subset" in a: kw["subset"] = int(a[a.index("--subset") + 1])
        if "--tag" in a: kw["tag"] = a[a.index("--tag") + 1]
        if "--seed" in a: kw["seed"] = int(a[a.index("--seed") + 1])
        if "--workers" in a: kw["workers"] = int(a[a.index("--workers") + 1])
        cmd_run(a[2], a[3], a[4].split(","), **kw)

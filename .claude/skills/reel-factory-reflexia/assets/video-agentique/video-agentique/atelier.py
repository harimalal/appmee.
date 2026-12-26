"""Atelier vidéo : une thématique, plusieurs modèles.
  python3 atelier.py modeles                              le catalogue
  python3 atelier.py lot <thematique> <modele> <modele>…  crée CONTENT/<date>_lot-<thematique>/ avec un contenu.json par modèle, à remplir
  python3 atelier.py verifier <dossier>                   contrôle tous les contenus, s'arrête si l'un est encore l'exemple
  python3 atelier.py planches <dossier>                   une planche par vidéo + planche-lot.jpg à montrer à Hari
  python3 atelier.py videos <dossier>                     voix (si prévue), rendu, controle-reel.sh ; exige VALIDE dans le dossier
"""
import json, os, sys, subprocess, datetime, glob, re, unicodedata
ICI = os.path.dirname(os.path.abspath(__file__)); SK = os.path.dirname(ICI); RAC = os.path.dirname(os.path.dirname(SK)); MOT = os.path.join(SK, 'video-moteur')
CAT = json.load(open(ICI + '/catalogue.json'))['modeles']; NOMS = [m['nom'] for m in CAT]
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()).strip('-')[:50]
def run(*a): return subprocess.run(a, capture_output=True, text=True)
def contenus(d): return sorted(f for f in glob.glob(d + '/*.json') if not f.endswith('.durees.json'))
def recents(n=6):
    v = []
    for f in sorted(glob.glob(RAC + '/CONTENT/*_lot-*/*.json'), key=os.path.getmtime, reverse=True):
        if not f.endswith('.durees.json'):
            try: v.append(json.load(open(f))['modele'])
            except Exception: pass
    return v[:n]
c = sys.argv[1] if len(sys.argv) > 1 else ''
if c == 'modeles':
    r = recents()
    for m in CAT: print(f"{m['nom']:17} {m['forme']:26} {m['duree']:22} voix {m['voix']:7} caméra {m['camera']:13} → {m['but']}" + (f"   (utilisé {r.count(m['nom'])}× récemment)" if m['nom'] in r else ''))
elif c == 'lot':
    th, ms = sys.argv[2], sys.argv[3:]
    if not ms or [m for m in ms if m not in NOMS]: sys.exit('modèles possibles : ' + ', '.join(NOMS))
    if len(set(ms)) < len(ms): sys.exit('un lot ne répète pas un modèle')
    d = f"{RAC}/CONTENT/{datetime.date.today()}_lot-{slug(th)}"; os.makedirs(d, exist_ok=True); themes = ['papier', 'nuit', 'ciel', 'indigo', 'corail', 'blanc', 'encre']
    for i, m in enumerate(ms):
        f = f'{d}/{m}.json'
        if os.path.exists(f): print('déjà là', f); continue
        e = json.load(open(f'{SK}/video-{m}/exemples/exemple.json')); e['A_REMPLIR'] = f'Contenu d’exemple. Remplace tout pour « {th} », puis supprime cette ligne et "demo".'; e['sources'] = []
        if m not in ('camera-devant', 'ecran-agents', 'stylo'): e['theme'] = themes[i % len(themes)]
        json.dump(e, open(f, 'w'), ensure_ascii=False, indent=1); print('à remplir', f)
    if not os.path.exists(d + '/FAITS.md'): open(d + '/FAITS.md', 'w').write(f'# Faits : {th}\n\n| Fait | Valeur | Source (URL) | Lu le |\n|---|---|---|---|\n')
    open(d + '/.gitignore', 'w').write('*-voix/\n*.mp4\n')
elif c in ('verifier', 'planches', 'videos'):
    d = os.path.abspath(sys.argv[2]); fs = contenus(d); ko = 0
    if not fs: sys.exit('aucun contenu dans ' + d)
    for f in fs:
        j = json.load(open(f)); n = os.path.basename(f)
        if 'A_REMPLIR' in j: print('ÉCHEC', n, ': c’est encore l’exemple'); ko = 1; continue
        r = run('node', MOT + '/rendre.cjs', f, 'verifier'); print(('PASSE ' if r.returncode == 0 else 'ÉCHEC ') + n + ('' if r.returncode == 0 else '\n' + r.stdout + r.stderr[-400:])); ko |= r.returncode
    if ko: sys.exit(1)
    if c == 'planches':
        ps = []
        for f in fs: p = f[:-5] + '-planche.jpg'; run('node', MOT + '/rendre.cjs', f, 'planche', p, '--n', '8', '--col', '8', '--l', '300'); ps.append(p); print(p)
        a = ['ffmpeg', '-v', 'error', '-y'] + sum((['-i', p] for p in ps), []); a += ['-filter_complex', f'vstack=inputs={len(ps)}'] if len(ps) > 1 else []; r = run(*a, d + '/planche-lot.jpg'); print(d + '/planche-lot.jpg', r.stderr)
    if c == 'videos':
        if not os.path.exists(d + '/VALIDE'): sys.exit('Hari n’a pas validé la planche : crée le fichier VALIDE (date + ses mots) une fois son accord reçu')
        for f in fs:
            j = json.load(open(f))
            if j.get('voix') and not j.get('camera'):
                r = run(sys.executable, '-I', MOT + '/voix.py', f); print(r.stdout[-700:])
                if r.returncode: print(r.stderr[-400:]); ko = 1; continue
            if j.get('camera') and not os.path.exists(os.path.join(d, j['camera'])): print('ÉCHEC', f, ': vidéo filmée absente :', j['camera']); ko = 1; continue
            o = f[:-5] + '.mp4'; r = run('node', MOT + '/rendre.cjs', f, 'video', o); q = run('bash', RAC + '/CONTENT/REELS_COMMUN/controle-reel.sh', o); print(o, '\n', q.stdout); ko |= q.returncode
        sys.exit(ko)
else: print(__doc__)

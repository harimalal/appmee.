"""
Plan de montage piloté par la voix : à partir de story.json et des durées mesurées (audio/voice-report.json),
calcule l'instant de début/fin de chaque scène, de chaque phrase et de chaque mot de la légende.
Sorties : timeline.json (outils) et timeline.js (chargé par story.html).
Usage : python3 -I plan.py [dossier_de_travail]     (ex. /tmp/w24, celui de tts.py)

v3 (30/11/2026, voix qui se chevauchait chez Hari) :
- avec le dossier de travail, chaque trim/<id>.wav est mesuré : si sa durée diffère du rapport (rapport périmé, synthèse
  interrompue), le script S'ARRÊTE au lieu de monter des phrases qui se recouvrent ;
- les mots sont calés sur les PAUSES réellement entendues (ffmpeg silencedetect) : chaque ponctuation (, ; : . ! ?) est
  accrochée à la pause la plus proche, puis les mots d'un groupe sont répartis selon leurs syllabes.
  Sans dossier de travail : ancienne estimation (proportionnelle aux lettres).
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = sys.argv[1] if len(sys.argv) > 1 else None
S = json.load(open(os.path.join(HERE, 'story.json'), encoding='utf-8'))
dur = {r['id']: r['parole_s'] for r in json.load(open(os.path.join(HERE, 'audio', 'voice-report.json'), encoding='utf-8'))}

def wav_dur(p):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout
    return float(out.strip())

def pauses(p, d):
    err = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'silencedetect=noise=-36dB:d=0.08', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
    return [(a, b) for a, b in zip(st, en) if a > .15 and b < d - .08]

def speech(p):
    import wave, array, math
    w = wave.open(p); sr = w.getframerate(); x = array.array('h', w.readframes(w.getnframes())); w.close()
    hop = sr // 100; E = []
    for k in range(0, len(x) - hop, hop):
        fr = x[k:k + hop]; E.append(10 * math.log10(sum(v * v for v in fr) / hop + 1))
    E = [sum(E[max(0, k - 2):k + 3]) / len(E[max(0, k - 2):k + 3]) for k in range(len(E))]   # lissage 50 ms
    top = max(E); thr = top - 30
    voiced = [e > thr for e in E]
    segs, k = [], 0
    while k < len(E):   # tronçons parlés séparés par ≥ 80 ms de silence
        if voiced[k]:
            k0 = k
            while k < len(E) and (voiced[k] or any(voiced[k:k + 12])): k += 1
            segs.append((k0 / 100, k / 100))
        else: k += 1
    peaks = []
    for k in range(3, len(E) - 3):
        if E[k] >= max(E[k - 3:k + 4]) and E[k] > top - 22:
            lo = min(E[max(0, k - 12):k]); lo2 = min(E[k + 1:k + 13])
            if E[k] - max(lo, lo2) > 2.5 and (not peaks or k / 100 - peaks[-1] > .08): peaks.append(k / 100)
    return segs, peaks

def syl(w):
    w = re.sub(r"[^a-zàâäéèêëîïôöùûüÿœæ0-9]", '', w.lower())
    if re.fullmatch(r'\d+', w): return 2 * len(w)
    n = len(re.findall(r'[aeiouyàâäéèêëîïôöùûüÿœæ]+', w))
    if n > 1 and w.endswith(('e', 'es', 'ent')) and not w.endswith(('ée', 'ées')): n -= 1
    return max(1, n)

if WORK:
    bad = []
    for sc in S['scenes']:
        for s in sc['sentences']:
            real = wav_dur(os.path.join(WORK, 'trim', s['id'] + '.wav'))
            if abs(real - dur[s['id']]) > .06: bad.append('%s : rapport %.2f s, fichier %.2f s' % (s['id'], dur[s['id']], real))
    if bad:
        sys.exit('RAPPORT DE VOIX PÉRIMÉ (relancer tts.py jusqu\'au bout) :\n  ' + '\n  '.join(bad))

def timed_words(s, t, d):
    words = s['cap'].split()
    PUN = re.compile(r'[,;:.!?»]$')
    if not WORK:
        wts = [len(w) + (3 if PUN.search(w) else 0) for w in words]; tot = float(sum(wts)); a, b = t + .05, t + d - .02; acc, ws = 0.0, []
        for w, wt in zip(words, wts):
            ws.append({'w': w, 't0': round(a + (b - a) * acc / tot, 3), 't1': round(a + (b - a) * (acc + wt) / tot, 3)}); acc += wt
        return ws
    wav = os.path.join(WORK, 'trim', s['id'] + '.wav')
    segs, peaks = speech(wav)
    sy = [syl(w) for w in words]
    chunks, cur = [], []   # groupes de mots entre deux ponctuations
    for i, w in enumerate(words):
        cur.append(i)
        if PUN.search(w) or w in (':', ';', '?', '!', '»'): chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    chunks = [c for c in chunks if c]
    csy = [sum(sy[i] for i in c) for c in chunks]
    pk = [sum(1 for p in peaks if a <= p < b) for a, b in segs]
    # alignement global : une suite de groupes ↔ une suite de tronçons parlés ; coût = |syllabes − pics de syllabe|
    nC, nS, INF = len(chunks), len(segs), 1e9
    D = [[INF] * (nS + 1) for _ in range(nC + 1)]; BK = [[None] * (nS + 1) for _ in range(nC + 1)]; D[0][0] = 0
    for i in range(nC):
        for j in range(nS):
            if D[i][j] >= INF: continue
            for i2 in range(i + 1, min(nC, i + 3) + 1):
                for j2 in range(j + 1, (nS if i2 == nC else min(nS, j + 4)) + 1):   # le dernier groupe peut absorber tous les tronçons restants
                    c = D[i][j] + abs(sum(csy[i:i2]) - sum(pk[j:j2])) / max(1, sum(csy[i:i2])) * 3 + .6 * (i2 - i - 1) + .25 * (j2 - j - 1)
                    if c < D[i2][j2]: D[i2][j2] = c; BK[i2][j2] = (i, j)
    runs, i, j = [], nC, nS
    if nC == nS: runs = [(k, k + 1, k, k + 1) for k in range(nC)][::-1]; i = j = 0   # autant de groupes que de tronçons parlés : appariement 1 pour 1 (v7, 10/12/2026)
    while (i, j) != (0, 0):
        pi, pj = BK[i][j]; runs.append((pi, i, pj, j)); i, j = pi, pj
    runs.reverse()
    ws = []
    for i0, i1, j0, j1 in runs:
        a, b = segs[j0][0], segs[j1 - 1][1]
        idx = [k for c in chunks[i0:i1] for k in c]
        P = [p for p in peaks if a <= p < b] or [a + .05]
        S = float(sum(sy[k] for k in idx)); acc = 0
        starts = []
        for k in idx:
            q = min(len(P) - 1, int(round(acc * len(P) / S)))
            starts.append(a if acc == 0 else max(a, P[q] - .07)); acc += sy[k]
        for n, k in enumerate(idx):
            t1 = starts[n + 1] if n + 1 < len(idx) else b
            ws.append({'w': words[k], 't0': round(t + starts[n], 3), 't1': round(t + max(t1, starts[n] + .05), 3)})
    AN = s.get('anchors')   # v7 : instants mesurés sur les pauses (relatifs au début de la phrase) quand l'appariement automatique se trompe ; interpolation entre ancres
    if AN:
        pts = [(0, ws[0]['t0'], ws[0]['t0'])]
        for w, rel in AN.items():
            i = next(k for k, x in enumerate(ws) if x['w'] == w); pts.append((i, ws[i]['t0'], round(t + rel, 3)))
        pts.sort(); pts.append((len(ws), ws[-1]['t1'], ws[-1]['t1']))
        for (i0, o0, n0), (i1, o1, n1) in zip(pts, pts[1:]):
            for k in range(i0, i1):
                a = ws[k]['t0']; ws[k]['t0'] = round(n0 + (a - o0) * (n1 - n0) / max(o1 - o0, .01), 3) if k > i0 or i0 else ws[k]['t0']
                if k == i0 and i0 > 0: ws[k]['t0'] = n0
        for k in range(len(ws) - 1): ws[k]['t1'] = max(ws[k]['t0'] + .05, min(ws[k]['t1'], ws[k + 1]['t0']))
    return ws

cursor, scenes = 0.0, []
for sc in S['scenes']:
    start = cursor
    t = start + S['lead']
    sents = []
    for k, s in enumerate(sc['sentences']):
        d = dur[s['id']]
        sents.append({'id': s['id'], 'voice': s['voice'], 'cap': s['cap'], 'start': round(t, 3), 'end': round(t + d, 3), 'words': timed_words(s, t, d)})
        t = t + max(d, s.get('hold', 0)) + (S['gap_sentence'] if k < len(sc['sentences']) - 1 else 0)   # hold = durée mini de la phrase à l'image
    end = max(t + S['tail'] + sc.get('after', 0), start + sc.get('min', 0))
    scenes.append({'id': sc['id'], 'bg': sc['bg'], 'caption': sc['caption'], 'start': round(start, 3), 'end': round(end, 3), 'sent': sents})
    cursor = end

TL = {'total': round(cursor + 0.0, 2), 'scenes': scenes}
json.dump(TL, open(os.path.join(HERE, 'timeline.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(os.path.join(HERE, 'timeline.js'), 'w', encoding='utf-8').write('window.TIMELINE=' + json.dumps(TL, ensure_ascii=False) + ';\n')
print('durée totale : %.1f s (%d scènes, %d phrases)%s' % (TL['total'], len(scenes), sum(len(s['sent']) for s in scenes), ' · mots calés sur les pauses' if WORK else ' · mots estimés'))
for s in scenes:
    print('  %-12s %5.1f → %5.1f  (%4.1f s)  phrases : %s' % (s['id'], s['start'], s['end'], s['end'] - s['start'], ' '.join('%s@%.1f' % (x['id'], x['start']) for x in s['sent'])))

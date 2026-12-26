"""
Voix off du reel « histoire » : une phrase = un segment, généré avec la voix Google (Gemini TTS) puis VÉRIFIÉ sans écoute :
transcription inverse par Gemini + durée mesurée. La voix pilote ensuite le montage (plan.py).

Usage :  python3 -I tts.py <dossier_de_travail>
  - audios bruts mis en cache dans audio/voice-raw/ (un appel facturé par phrase, jamais refait si le texte n'a pas changé)
  - sortie : <dossier_de_travail>/trim/<id>.wav (silences de début/fin retirés) et audio/voice-report.json
Clé : variable d'environnement GOOGLE_API_KEY (jamais écrite ni affichée). Seul le texte des phrases est envoyé à l'API.
"""
import base64, difflib, hashlib, json, os, re, subprocess, sys, time, unicodedata, wave

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, 'story.json'), encoding='utf-8'))
RAW = os.path.join(HERE, 'audio', 'voice-raw')
WORK = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else '/tmp/reel-audio'
KEY = os.environ.get('GOOGLE_API_KEY')
if not KEY:
    sys.exit('GOOGLE_API_KEY absente')
for d in (RAW, os.path.join(WORK, 'trim'), os.path.join(WORK, 'tmp')):
    os.makedirs(d, exist_ok=True)
BASE = 'https://generativelanguage.googleapis.com/v1beta/models/'


LAST_TTS = [0.0]


def texte(d):   # une transcription peut revenir vide : on la traite comme « rien entendu » au lieu de planter
    try: return d['candidates'][0]['content']['parts'][0]['text'].strip()
    except (KeyError, IndexError): return ''


def call(model, body, name):
    """Un appel ; limite du modèle vocal : 10 requêtes/minute (niveau 1) -> 7 s mini entre deux synthèses, reprise après un 429."""
    req = os.path.join(WORK, 'tmp', name + '.req.json'); out = os.path.join(WORK, 'tmp', name + '.resp.json')
    json.dump(body, open(req, 'w', encoding='utf-8'))
    for attempt in range(5):
        if model == CFG['model']:
            wait = 7.0 - (time.time() - LAST_TTS[0])
            if wait > 0: time.sleep(wait)
            LAST_TTS[0] = time.time()
        r = subprocess.run(['curl', '-sS', '--max-time', '120', '-X', 'POST', '-H', 'x-goog-api-key: ' + KEY, '-H', 'Content-Type: application/json',
                            '--data', '@' + req, BASE + model + ':generateContent', '-o', out], capture_output=True)
        if r.returncode != 0 and attempt < 4:   # coupure réseau : on réessaie (la clé n'est jamais affichée)
            time.sleep(5 * (attempt + 1)); continue
        if r.returncode != 0: sys.exit('réseau : appel impossible après 5 essais (curl %d)' % r.returncode)
        d = json.load(open(out, encoding='utf-8'))
        if d.get('error', {}).get('code') == 429 and attempt < 4:
            time.sleep(20 * (attempt + 1)); continue   # un appel refusé n'est pas facturé
        break
    if 'error' in d:
        sys.exit('API : ' + json.dumps(d['error'], ensure_ascii=False)[:300])
    return d


def wav_dur(p):
    w = wave.open(p); return w.getnframes() / w.getframerate()


def pcm_seul(b):
    """La réponse est un WAV complet dont le bloc « data » est suivi d'un bloc C2PA (origine du fichier). Tout écrire comme du son
    donnait deux rafales de bruit en toute fin de vidéo (Hari, 26/12/2026) : on ne garde que le bloc « data ». Rend (son, fréquence ou None)."""
    if b[:4] != b'RIFF': return b, None
    i, rate = 12, None
    while i + 8 <= len(b):
        cid, n = b[i:i + 4], int.from_bytes(b[i + 4:i + 8], 'little')
        if cid == b'fmt ': rate = int.from_bytes(b[i + 12:i + 16], 'little')
        if cid == b'data': return b[i + 8:i + 8 + n], rate
        i += 8 + n + (n & 1)
    sys.exit('WAV sans bloc data')


def norm(s):
    s = unicodedata.normalize('NFKC', s).lower(); s = re.sub(r"[^\w\s']", ' ', s); return re.sub(r'\s+', ' ', s).strip()


def digest(text):  # le cache est lié au texte ET à la voix
    return hashlib.sha1((CFG['model'] + '|' + CFG['voice'] + '|' + text).encode('utf-8')).hexdigest()[:10]


def clean_tail(p):
    """Retire, en fin de phrase, un bout de son isolé (< 0,3 s après un silence) : artefact de fin de synthèse = « clic » entendu par Hari (7/12)."""
    w = wave.open(p); sr = w.getframerate(); n = w.getnframes(); ch = w.getnchannels(); sw = w.getsampwidth(); raw = w.readframes(n); w.close()
    if sw != 2: return
    import struct, math
    smp = struct.unpack('<%dh' % (len(raw) // 2), raw)[::ch]; win = int(.02 * sr)
    db = [20 * math.log10(math.sqrt(sum(x * x for x in smp[i:i + win]) / win) / 32768 + 1e-9) for i in range(0, len(smp) - win + 1, win)]
    on = [d > -38 for d in db]; runs, i = [], 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]: j += 1
            runs.append((i, j)); i = j
        else: i += 1
    while len(runs) > 1 and (runs[-1][1] - runs[-1][0]) * .02 < .3 and (runs[-1][0] - runs[-2][1]) * .02 >= .12:
        runs.pop()
    if not runs: return
    end = min(len(smp), (runs[-1][1] + 6) * win)
    if end < len(smp) - win:
        out = wave.open(p, 'wb'); out.setnchannels(1); out.setsampwidth(2); out.setframerate(sr); out.writeframes(struct.pack('<%dh' % end, *smp[:end])); out.close()


rows, spent = [], 0
PRISE = {}   # « une_prise » : tout le texte lu en UNE synthèse (même ton, même accent d'une phrase à l'autre), puis découpé aux silences
if CFG.get('une_prise'):
    SENTS = [s for sc in CFG['scenes'] for s in sc['sentences']]
    full = '\n\n'.join(s['voice'] for s in SENTS)
    rawall = os.path.join(RAW, 'prise-' + digest(full) + '.wav')
    if not os.path.exists(rawall):
        STYLE = CFG.get('style', '')   # consigne de ton placée devant le texte : la synthèse la lit à voix haute, on la coupe ensuite
        body = {'contents': [{'parts': [{'text': STYLE + full}]}], 'generationConfig': {'responseModalities': ['AUDIO'],
                'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': CFG['voice']}}}}}
        if STYLE and os.path.exists(rawall + '.orig.wav'):   # prise déjà payée, coupe de la consigne à refaire
            w = wave.open(rawall + '.orig.wav'); part = {'mimeType': 'rate=%d' % w.getframerate()}; pcm = w.readframes(w.getnframes()); w.close(); spent -= 1
        else:
            d = call(CFG['model'], body, 'tts-prise')
            part = d['candidates'][0]['content']['parts'][0]['inlineData']; pcm = base64.b64decode(part['data'])
        pcm, vrai = pcm_seul(pcm)
        rate = vrai or (int(re.search(r'rate=(\d+)', part.get('mimeType', '')).group(1)) if 'rate=' in part.get('mimeType', '') else 24000)
        with wave.open(rawall, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
        spent += 1
        if STYLE:   # on retire la consigne lue à voix haute (n°21 v2 : choix de la coupe vérifié par transcription, prise brute gardée en .orig.wav)
            orig = rawall + '.orig.wav'; os.replace(rawall, orig)
            e0 = subprocess.run(['ffmpeg', '-i', orig, '-af', 'silencedetect=n=-35dB:d=0.25', '-f', 'null', '-'], capture_output=True, text=True).stderr
            ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', e0)]; se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', e0)]
            cands = [(a, b) for a, b in zip(ss, se) if 2.5 < a < 12.0]
            first = norm(SENTS[0]['voice'])[:12]; cut = None
            for k, (a, b) in enumerate(cands):
                seg = os.path.join(WORK, 'tmp', 'style-%d.wav' % k)
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.3f' % b, '-t', '3.0', '-i', orig, '-ar', '24000', '-ac', '1', seg], check=True)
                bodyA = {'contents': [{'parts': [{'text': "Transcris exactement, en français, ce qui est dit dans cet audio. Réponds uniquement par la transcription."}, {'inlineData': {'mimeType': 'audio/wav', 'data': base64.b64encode(open(seg, 'rb').read()).decode()}}]}]}
                h = texte(call(CFG['asr_model'], bodyA, 'asr-style-%d' % k))
                print('coupe candidate %.2f s : %s' % (b, h[:60]), flush=True)
                if norm(h)[:8] and difflib.SequenceMatcher(None, norm(h)[:12], first).ratio() >= .7: cut = b; break
            if cut is None: sys.exit('consigne de style : aucune coupe ne fait commencer la prise par la 1re phrase')
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.3f' % max(0, cut - .05), '-i', orig, '-c', 'copy', rawall], check=True)
            print('consigne de style coupée : %.2f s retirées' % cut, flush=True)
    tot = wav_dur(rawall)
    err = subprocess.run(['ffmpeg', '-i', rawall, '-af', 'silencedetect=n=-38dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
    sil = [(a, b) for a, b in zip(st, en) if a > .2 and b < tot - .2]
    n = len(SENTS); L = [len(s['voice']) for s in SENTS]; rate = tot / float(sum(L))   # secondes par caractère
    APROMPT = ("Transcris exactement, en français, ce qui est dit dans cet audio. Écris tous les nombres en toutes lettres. "
               "Les noms propres anglais (InVideo, Synthesia, Runway, CapCut, Descript, HeyGen, Pictory, Lumen) s'écrivent tels quels. Réponds uniquement par la transcription.")
    def heard(a, b, tag):
        seg = os.path.join(WORK, 'tmp', 'seg-%s.wav' % tag)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', rawall, '-ss', '%.3f' % a, '-to', '%.3f' % b, '-ar', '24000', '-ac', '1', seg], check=True)
        body = {'contents': [{'parts': [{'text': APROMPT}, {'inlineData': {'mimeType': 'audio/wav', 'data': base64.b64encode(open(seg, 'rb').read()).decode()}}]}]}
        return texte(call(CFG['asr_model'], body, 'asrseg-' + tag))
    bounds, start = [0.0], 0.0
    for k in range(n - 1):   # frontière k : parmi les silences proches de la fin attendue, celui dont le morceau transcrit colle le mieux à la phrase k
        expE = start + L[k] * rate
        cand = sorted([c for c in sil if c[0] > start + .3 and abs((c[0] + c[1]) / 2 - expE) < max(1.6, L[k] * rate * .35)], key=lambda c: abs((c[0] + c[1]) / 2 - expE))[:4]
        if not cand: cand = sorted([c for c in sil if c[0] > start + .3], key=lambda c: abs((c[0] + c[1]) / 2 - expE))[:2]
        best, bs = None, -1
        for i, c in enumerate(cand):
            h = heard(start, c[0], '%s-%d' % (SENTS[k]['id'], i))
            sim = difflib.SequenceMatcher(None, norm(SENTS[k]['voice']), norm(h)).ratio() - .02 * i
            if sim > bs: bs, best = sim, c
        fe = CFG.get('force_end', {}).get(SENTS[k]['id'])   # correction manuelle d'une frontière (instant de fin de phrase, repéré aux silences)
        if fe is not None: best = min(sil, key=lambda c: abs(c[0] - fe)); bs = 1.0
        bounds += [best[0], best[1]]; start = best[1]
        print('frontière %-3s %.2f s (accord %.2f)' % (SENTS[k]['id'], best[0], bs), flush=True)
    bounds.append(tot)
    for k, s in enumerate(SENTS):
        a, b = bounds[2 * k], bounds[2 * k + 1]; out = os.path.join(RAW, f"{s['id']}-prise-{digest(full)}.wav")
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', rawall, '-ss', '%.3f' % a, '-to', '%.3f' % b, out], check=True); PRISE[s['id']] = out
for sc in CFG['scenes']:
    for s in sc['sentences']:
        raw = PRISE.get(s['id']) or os.path.join(RAW, f"{s['id']}-{digest(s['voice'])}.wav")
        if not os.path.exists(raw):
            body = {'contents': [{'parts': [{'text': s['voice']}]}], 'generationConfig': {'responseModalities': ['AUDIO'],
                    'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': CFG['voice']}}}}}
            d = call(CFG['model'], body, 'tts-' + s['id'])
            part = d['candidates'][0]['content']['parts'][0]['inlineData']; pcm = base64.b64decode(part['data'])
            if 'l16' in part.get('mimeType', '') or 'pcm' in part.get('mimeType', ''):   # PCM brut 16 bits (certains modèles) : on ajoute l'en-tête WAV
                rate = int(re.search(r'rate=(\d+)', part['mimeType']).group(1)) if 'rate=' in part['mimeType'] else 24000
                with wave.open(raw, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
            else:
                open(raw, 'wb').write(pcm)
            spent += 1
        tr = os.path.join(WORK, 'trim', s['id'] + '.wav')
        af = 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse'
        if s.get('tempo') or CFG.get('tempo'): af += ',atempo=%s' % (s.get('tempo') or CFG.get('tempo'))   # ralentissement ponctuel d'une phrase lue trop vite par la synthèse
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', af, '-ar', '24000', '-ac', '1', tr], check=True)
        clean_tail(tr)
        prompt = ("Transcris exactement, en français, ce qui est dit dans cet audio. Écris tous les nombres en toutes lettres "
                  "(par exemple « vingt-trois »). Les noms propres anglais (InVideo, Synthesia, Runway, CapCut, Descript, HeyGen, Pictory, Lumen) s'écrivent tels quels. Réponds uniquement par la transcription.")
        body = {'contents': [{'parts': [{'text': prompt}, {'inlineData': {'mimeType': 'audio/wav', 'data': base64.b64encode(open(tr, 'rb').read()).decode()}}]}]}
        heard = texte(call(CFG['asr_model'], body, 'asr-' + s['id']))
        sim = difflib.SequenceMatcher(None, norm(s['voice']), norm(heard)).ratio()
        rows.append({'id': s['id'], 'scene': sc['id'], 'attendu': s['voice'], 'entendu': heard, 'similarite': round(sim, 2), 'parole_s': round(wav_dur(tr), 2), 'ok_texte': sim >= 0.85})

json.dump(rows, open(os.path.join(HERE, 'audio', 'voice-report.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('phrases générées cette fois (appels facturés) :', spent, '/', len(rows), '· durée de parole cumulée : %.1f s' % sum(r['parole_s'] for r in rows))
for r in rows:
    print('%-3s %.2f %5.2f s  %s%s' % (r['id'], r['similarite'], r['parole_s'], r['entendu'], '' if r['ok_texte'] else '   [TEXTE DIFFÉRENT]'))

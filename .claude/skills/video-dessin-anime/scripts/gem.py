"""Appels Gemini (voix et transcription). La clé vient de GOOGLE_API_KEY, jamais affichée."""
import base64, json, os, time, urllib.request, urllib.error, wave
BASE = 'https://generativelanguage.googleapis.com/v1beta/models/'

def call(model, body):
    for i in range(5):
        req = urllib.request.Request(BASE + model + ':generateContent', json.dumps(body).encode(),
                                     {'Content-Type': 'application/json', 'x-goog-api-key': os.environ['GOOGLE_API_KEY']})
        try:
            with urllib.request.urlopen(req, timeout=180) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code in (429, 500, 503) and i < 4: time.sleep(20*(i+1)); continue
            raise SystemExit(f'API {e.code} : {msg}')

def tts(text, voice, out, model='gemini-3.1-flash-tts-preview'):
    """La synthèse renvoie parfois une réponse vide : on réessaie."""
    for i in range(4):
        d = call(model, {'contents': [{'parts': [{'text': text}]}], 'generationConfig': {'responseModalities': ['AUDIO'],
                 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': voice}}}}})
        c = (d.get('candidates') or [{}])[0]
        if 'content' in c: break
        time.sleep(4)
    else: raise SystemExit(f'Aucun son pour : {text[-80:]} ({c.get("finishReason")})')
    pcm = base64.b64decode(c['content']['parts'][0]['inlineData']['data'])
    if pcm[:4] == b'RIFF': open(out, 'wb').write(pcm); return
    with wave.open(out, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)

def heard(path, model='gemini-3.5-flash'):
    d = call(model, {'contents': [{'parts': [{'text': "Transcris exactement, en français, tout ce qui est dit. Réponds uniquement par la transcription."},
             {'inlineData': {'mimeType': 'audio/wav', 'data': base64.b64encode(open(path, 'rb').read()).decode()}}]}]})
    return d['candidates'][0]['content']['parts'][0]['text'].strip()


def juge(path, model='gemini-3.5-flash'):
    """Avis d'écoute automatique (indicatif) : souffle audible et surjeu, de 0 (aucun) à 10."""
    q = ("Écoute cette réplique de dessin animé. Réponds en JSON strict : {\"souffle\": 0-10 (respirations, soupirs, voix soufflée), "
         "\"surjeu\": 0-10 (émotion exagérée, théâtrale), \"naturel\": 0-10, \"defaut\": \"le défaut le plus gênant en 6 mots, ou vide\"}")
    d = call(model, {'contents': [{'parts': [{'text': q}, {'inlineData': {'mimeType': 'audio/wav', 'data': base64.b64encode(open(path, 'rb').read()).decode()}}]}],
                     'generationConfig': {'responseMimeType': 'application/json', 'temperature': 0}})
    return json.loads(d['candidates'][0]['content']['parts'][0]['text'])

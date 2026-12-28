"""Découpes photo de la troupe (gemini-3.1-flash-lite-image, ≈ 0,034 $ l'image). python3 -I gen-img.py <cle>… [--refaire]
Clé lue dans GOOGLE_API_KEY, jamais affichée. Plafond : CAP images."""
import base64, json, os, sys, time, urllib.request, urllib.error
IMG = os.path.dirname(os.path.abspath(__file__)); MODEL = 'gemini-3.1-flash-lite-image'; CAP = 16; CNT = IMG + '/compteur.txt'
STYLE = ("1950s magazine advertising studio photograph, crisp focus, strong directional light from the upper left, rich contrast and clear tonal modelling, "
         "the subject completely isolated on a perfectly flat uniform saturated chroma green background (#00B140), no cast shadow on the background, no gradient, "
         "whole subject inside the frame with margins, absolutely no text, no letters, no numbers, no logo, no watermark. Subject: ")
P = {
 'jambe': ("one single human leg only, side view facing right, standing straight, dark suit trouser from the hip to the ankle, light sock, polished black leather shoe pointing to the right, cut cleanly at the hip, nothing else", '9:16'),
 'colis': ("a single closed cardboard shipping parcel box, front view very slightly from the left, a strip of packing tape down the middle, blank shipping label without any writing", '1:1'),
 'appareil': ("a single vintage 1950s bellows folding photo camera with a big round lens and a flash bulb reflector on its side, front view, all plates blank without any writing", '1:1'),
 'oeil': ("one giant realistic human eye with eyelids and eyelashes, slightly narrowed and suspicious, cut out as an oval shape, wearing a black bowler hat on top of it, surreal dada collage, front view, no face, no skin around besides the eyelids", '3:4'),
 'telephone': ("a single vintage 1950s black rotary desk telephone, front view, handset resting on top, dial with blank finger holes and no digits, no cord", '1:1'),
 'combine': ("a single vintage black telephone handset only, seen from the side, lying horizontally, earpiece on the left, mouthpiece on the right, no cord", '4:3'),
 'portefeuille': ("a single open brown leather wallet standing upright, front view, wide open at the top like a mouth, empty, no cards, no writing", '1:1'),
 'piece': ("a single large plain metal coin, front view, perfectly round, raised rim, smooth completely blank centre", '1:1'),
 'reveil': ("a single vintage twin bell alarm clock, front view, round completely blank white dial without hands and without digits, two bells on top, no feet", '1:1'),
 'ordi': ("a single silver laptop computer almost completely closed, lid lowered with only a narrow gap open like a clam shell, seen from the front three-quarter view slightly above, a row of keyboard keys and the edge of the screen visible inside the gap, thick recognisable laptop body with ports on the side, plain lid without any logo", '4:3'),
 'perroquet': ("a single large macaw parrot, side view facing right, beak wide open as if talking loudly, full body with tail, no perch, no branch, no green feathers, red and blue and yellow feathers only", '3:4'),
 'rouleau': ("a single paint roller tool with a thick cream wool roller sleeve on top held horizontally and a dark handle going straight down, front view, clean, no paint", '3:4'),
 'presse': ("a single vintage cast iron tabletop letterpress printing machine with a big flywheel on its side, front view, sturdy, no paper, no lettering", '1:1'),
 'sac': ("a single elegant beige leather tote handbag, front view, two handles standing up, plain, no logo, soft studio light", '1:1'),
}
n = int(open(CNT).read()) if os.path.exists(CNT) else 0
for k in [a for a in sys.argv[1:] if not a.startswith('--')]:
    out = f'{IMG}/{k}.png'
    if os.path.exists(out) and '--refaire' not in sys.argv: print(k, 'deja fait'); continue
    if n >= CAP: sys.exit('plafond atteint')
    txt, ar = P[k]
    body = {'contents': [{'parts': [{'text': STYLE + txt}]}], 'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': ar}}}
    q = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent', data=json.dumps(body).encode(),
                               headers={'x-goog-api-key': os.environ['GOOGLE_API_KEY'], 'Content-Type': 'application/json'})
    try: d = json.load(urllib.request.urlopen(q, timeout=180))
    except urllib.error.HTTPError as e: sys.exit('API %d %s' % (e.code, e.read()[:300]))
    n += 1; open(CNT, 'w').write(str(n))
    im = [p for p in d['candidates'][0]['content']['parts'] if 'inlineData' in p]
    if not im: print(k, 'aucune image'); continue
    open(out, 'wb').write(base64.b64decode(im[0]['inlineData']['data'])); print(k, 'ok', n, '/', CAP)

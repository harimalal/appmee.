#!/usr/bin/env python3
"""Dessine une NOUVELLE pose à partir de la pose « repos » (appel Google payant, ≈ 0,034 $ l'image). Clé jamais affichée.
  python3 generer-pose.py nom "description en anglais du geste"
Après : regarder l'image (5 doigts, bras fins, visage identique), puis ajouter coude et main dans BRAS de presentateur.py."""
import base64, json, os, sys, urllib.request, urllib.error
ICI = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(ICI, '..', 'assets', 'poses')
nom, geste = sys.argv[1], sys.argv[2]
dst = os.path.join(P, nom + '.png'); assert not os.path.exists(dst), f'{dst} existe déjà'
texte = ("Edit this illustration. Keep absolutely everything identical and pixel-aligned: face, head size and position, hair, beard, neck, collar, "
         "microphone, colours, bold black outlines, white sticker border, plain orange background, framing and scale. Change ONLY the arm pose, keeping "
         "exactly the same lean toned arms (never bulky), same thickness, same hands and same torso. The arm stays naturally attached: shoulder, short "
         "sleeve, elbow, forearm, hand, in one continuous drawing, five fingers, correct anatomy. New pose: " + geste)
img = base64.b64encode(open(os.path.join(P, 'repos.png'), 'rb').read()).decode()
corps = {'contents': [{'parts': [{'inlineData': {'mimeType': 'image/png', 'data': img}}, {'text': texte}]}],
         'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': '3:4'}}}
q = urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-lite-image:generateContent',
                           data=json.dumps(corps).encode(), headers={'x-goog-api-key': os.environ['GOOGLE_API_KEY'], 'Content-Type': 'application/json'})
try:
    r = json.load(urllib.request.urlopen(q, timeout=105))
except urllib.error.HTTPError as e:
    sys.exit('API %d' % e.code)
im = [p for p in r.get('candidates', [{}])[0].get('content', {}).get('parts', []) if 'inlineData' in p]
if not im:
    sys.exit('aucune image rendue')
open(dst, 'wb').write(base64.b64decode(im[0]['inlineData']['data'])); print(dst)

"""Découpes photo pour le collage (Google, ≈ 0,034 $ l'image), fond vert à détourer. Clé jamais affichée."""
import base64,json,os,sys,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
D=os.path.abspath(sys.argv[1])+'/img'  # gen.py <dossier du film> ; adapter P aux objets du sujet, 4 par feuille;os.makedirs(D,exist_ok=True)
B=" Each one is a black and white halftone vintage PHOTOGRAPH, roughly cut out with scissors, with a thick clean white paper border all around it. The four cut-outs are laid out in a 2 by 2 grid, large, fully visible, never touching each other, with wide gaps, on a perfectly flat uniform pure chroma green background (#00FF00), no shadow on the green. No text, no letters, no numbers, no logos."
P={'a':"Four separate paper cut-outs: a vintage studio ribbon microphone on a small stand, a mechanical stopwatch with a blank dial and one hand, a pair of open smiling lips, a human ear."+B,'b':"Four separate paper cut-outs: a vintage mechanical typewriter with a blank sheet of paper seen from the front, a vintage loudspeaker horn (gramophone horn) seen from three quarters, a raised open hand palm forward meaning stop, an audio cassette tape with a blank label."+B}
def f(n):
    d=f'{D}/feuille-{n}.png'
    if os.path.exists(d): return n,'déjà là'
    b={'contents':[{'parts':[{'text':P[n]}]}],'generationConfig':{'responseModalities':['IMAGE'],'imageConfig':{'aspectRatio':'1:1'}}}
    q=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-lite-image:generateContent',data=json.dumps(b).encode(),headers={'x-goog-api-key':os.environ['GOOGLE_API_KEY'],'Content-Type':'application/json'})
    try: r=json.load(urllib.request.urlopen(q,timeout=100))
    except urllib.error.HTTPError as e: return n,'API %d'%e.code
    im=[p for p in r.get('candidates',[{}])[0].get('content',{}).get('parts',[]) if 'inlineData' in p]
    if not im: return n,'aucune image'
    open(d,'wb').write(base64.b64decode(im[0]['inlineData']['data']));return n,'ok'
with ThreadPoolExecutor(2) as e: print(*e.map(f,P))

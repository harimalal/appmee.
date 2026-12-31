"""Détoure les personnages (modèles rembg, gratuits, en local) pour que film.py n'épaississe que leur trait ("trait" dans episode.json).
Usage : pip install "rembg[cpu]" scipy ; python3 masques.py <dossier images>   -> <dossier images>/../masques/<nom>.png
Trois détourages sont disponibles ; `modes.json` (dans masques/) choisit par image : general (défaut), anime, croise, humain, aucun, duo (deux personnages côte à côte : réunion de tous les détourages, image entière et moitiés).
Regarder ensuite masques/planche.jpg et changer le mode des images où un meuble est pris ou un morceau du corps manque."""
import glob, json, os, sys
import numpy as np
from PIL import Image
from rembg import new_session, remove
from scipy import ndimage
d = sys.argv[1].rstrip('/'); out = os.path.join(os.path.dirname(d), 'masques'); os.makedirs(out, exist_ok=True)
fj = f'{out}/modes.json'; modes = json.load(open(fj)) if os.path.exists(fj) else {}
fs = sorted(glob.glob(d + '/*.jpg')); brut = {}; sessions = {}
for m in ('isnet-general-use', 'isnet-anime', 'u2net_human_seg'):
    s = sessions[m] = new_session(m)
    for f in fs: brut[m, f] = np.asarray(remove(Image.open(f).convert('RGB'), session=s, only_mask=True)) > 110
def duo(f):
    im = Image.open(f).convert('RGB'); w, h = im.size; tout = np.zeros((h, w), bool)
    for x0, x1 in ((0, int(w*.6)), (int(w*.4), w)):
        for m in ('isnet-general-use', 'u2net_human_seg'):
            tout[:, x0:x1] |= np.asarray(remove(im.crop((x0, 0, x1, h)), session=sessions[m], only_mask=True)) > 110
    for m in sessions: tout |= brut[m, f]
    return ndimage.binary_fill_holes(ndimage.binary_closing(tout, iterations=4))
P = Image.new('RGB', (10*200, (len(fs)+9)//10*362), 'white')
for i, f in enumerate(fs):
    n = os.path.basename(f)[:-4]; r = modes.get(n, 'general'); hors = []
    if isinstance(r, list): r, hors = r[0], r[1:]                 # ["anime", [x0,y0,x1,y1], ...] : zones à retirer ; un 5e nombre (1) : zone à ajouter
    G, A, U = (brut[m, f] for m in ('isnet-general-use', 'isnet-anime', 'u2net_human_seg'))
    rempli = lambda m: ndimage.binary_fill_holes(np.pad(ndimage.binary_closing(np.pad(m, 30), iterations=8), ((0, 1), (0, 0)), constant_values=True))[30:-31, 30:-30]
    m = {'general': lambda: rempli(G), 'anime': lambda: A.copy(), 'croise': lambda: rempli(G | U) & A, 'humain': lambda: rempli(U), 'aucun': lambda: G & False, 'duo': lambda: duo(f)}[r]()
    for x0, y0, x1, y1, *plus in hors: m[y0:y1, x0:x1] = bool(plus)
    Image.fromarray((m*255).astype(np.uint8)).convert('1').save(f'{out}/{n}.png', optimize=True)
    a = np.asarray(Image.open(f).convert('RGB')).astype(float); a[~m] = a[~m]*.25 + np.array([0, 140, 150])*.75
    P.paste(Image.fromarray(a.astype(np.uint8)).resize((196, 351)), ((i % 10)*200, (i//10)*362))
P.save(f'{out}/planche.jpg', quality=80)

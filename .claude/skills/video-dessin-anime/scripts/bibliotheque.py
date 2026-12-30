"""Bibliothèque d'images des épisodes : à consulter AVANT de générer quoi que ce soit.
Usage : python3 bibliotheque.py studio-contenu/clients/coach-endo/videos
Met à jour bibliotheque/catalogue.json (épisodes où l'image sert, réglages bouche/yeux/sourcils déjà relevés)
et bibliotheque/planche.jpg ; signale les images sans description."""
import glob, json, os, sys
from PIL import Image, ImageDraw, ImageFont

racine = sys.argv[1]; dossier = os.path.join(racine, 'bibliotheque'); chemin = os.path.join(dossier, 'catalogue.json')
os.makedirs(dossier, exist_ok=True)
cat = json.load(open(chemin)) if os.path.exists(chemin) else {}
TYPES = {'decors': 'decor', 'personnages': 'fiche', 'plans': 'plan'}
ids = []
for f in sorted(glob.glob(racine + '/**/*.jpg', recursive=True)):
    genre = TYPES.get(os.path.basename(os.path.dirname(f)))
    if not genre: continue
    i = os.path.relpath(f, racine)[:-4]; ids.append(i)
    e = cat.setdefault(i, {'type': genre, 'description': ''})
    e['utilisee_dans'] = []
for ep_path in sorted(glob.glob(racine + '/**/episode.json', recursive=True)):
    ep = json.load(open(ep_path)); base = os.path.join(os.path.dirname(ep_path), ep['images'])
    nom = os.path.relpath(os.path.dirname(ep_path), racine)
    for p in ep['plans']:
        if not p.get('img'): continue
        i = os.path.relpath(os.path.normpath(os.path.join(base, p['img'])), racine)
        if i not in cat: continue
        if nom not in cat[i]['utilisee_dans']: cat[i]['utilisee_dans'].append(nom)
        for k in ('bouche', 'yeux', 'sourcils'):
            if k in p: cat[i][k] = p[k]
cat = {i: cat[i] for i in ids}
with open(chemin, 'w') as f:
    f.write('{\n' + ',\n'.join(f' {json.dumps(i)}: {json.dumps(e, ensure_ascii=False)}' for i, e in cat.items()) + '\n}\n')

W, H, cols = 240, 430, 7
S = Image.new('RGB', (cols*W, ((len(ids)+cols-1)//cols)*(H+34)), (250, 244, 232)); d = ImageDraw.Draw(S)
for n, i in enumerate(ids):
    x, y = (n % cols)*W, (n//cols)*(H+34)
    im = Image.open(f'{racine}/{i}.jpg').convert('RGB'); im.thumbnail((W-6, H)); S.paste(im, (x+3, y+34))
    etiquette = f"{i.split('/')[0][:14]} · {i.split('/')[-1]}"
    d.text((x+6, y+10), etiquette, fill=(18, 48, 31), font=ImageFont.load_default(size=15))
S.save(os.path.join(dossier, 'planche.jpg'), quality=80)
print(len(ids), 'images ;', 'sans description :', [i for i in ids if not cat[i]['description']] or 'aucune')

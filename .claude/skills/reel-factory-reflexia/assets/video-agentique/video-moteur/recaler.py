"""Recale un contenu déjà monté sur une nouvelle voix (même texte, autre débit) : chaque temps garde son déroulé, étiré ou resserré.
python3 -I recaler.py contenu.json anciennes-durees.json      (les nouvelles durées sont lues dans <contenu>.durees.json ; à lancer UNE fois)
Après la voix, il reste 0,9 s au plus : sans musique, un blanc plus long s'entend."""
import json, sys
F, OLD = sys.argv[1:3]; C = json.load(open(F)); o = json.load(open(OLD)); n = json.load(open(F[:-5] + '.durees.json')); demo = C['modele'] == 'ecran-demo'
def ech(x, q): return x if x <= 0 else round(x * q, 2)
def suit(v, q):
    if isinstance(v, list): return [suit(x, q) for x in v]
    if not isinstance(v, dict): return v
    r = {}
    for k, x in v.items():
        if k in ('t', 'fin', 'envoi', 'suite_t') and isinstance(x, (int, float)): r[k] = ech(x, q)
        elif k == 'frappe': r[k] = [ech(y, q) for y in x]
        elif k == 'defile' and isinstance(x, list): r[k] = [x[0]] + [ech(y, q) for y in x[1:]]
        elif k == 'souris': r[k] = [[ech(y[0], q)] + y[1:] for y in x]
        elif k == 'cam': r[k] = x[:3] + [ech(y, q) for y in x[3:]] if demo else [[ech(y[0], q)] + y[1:] for y in x]
        else: r[k] = suit(x, q)
    return r
for i, s in enumerate(C['scenes']):
    a, b = o[s['id']], n[s['id']]; av = max(s.get('min', 0), a + .28); ap = round(b + min(max(av - a, .28), .9), 2); q = ap / av
    s = suit(s, q); s['min'] = ap; C['scenes'][i] = s; print('%-10s %.2f → %.2f s (×%.2f)' % (s['id'], av, ap, q))
json.dump(C, open(F, 'w'), ensure_ascii=False, indent=1)

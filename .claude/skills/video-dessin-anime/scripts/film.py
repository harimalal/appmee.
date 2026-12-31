"""Image d'un épisode : plans fixes + bouche, yeux, sourcils, caméra, effets, sous-titres.
Règle : on ne déforme jamais le corps ni le décor ; seul le visage bouge, et la caméra.
Usage : python3 film.py episode.json dossier_travail [plan...]   (sans numéro : tout, puis muet.mp4)"""
import re
import math, os, random, subprocess, sys, wave
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from commun import Episode, FPS, W, H, K
import bd

E = None
INK = (30, 38, 28)
YELLOW, CREAM, WHITE = (255, 216, 74), (250, 244, 232), (255, 255, 255)
FONCE, PALE = (18, 48, 31), (207, 232, 214)     # remplacés par « couleurs » de l'épisode s'il y en a
S = 2                                     # suréchantillonnage de la bouche

# ---------- polices ----------
_cache = {}
def cached(key, make):
    if key not in _cache: _cache[key] = make()
    return _cache[key]

def font(style, size):
    def make():
        p = subprocess.run(['fc-match', '-f', '%{file}|%{index}', f'Inter:style={style}'], capture_output=True, text=True).stdout
        f, i = p.split('|')
        ft = ImageFont.truetype(f, size, index=int(i) & 0xffff)
        try: ft.set_variation_by_name(style)
        except Exception: pass
        return ft
    return cached(('font', style, size), make)

# ---------- retouches ----------
def inpaint(arr, cx, cy, rx, ry, ang=0):
    """Efface une ellipse en prolongeant la couleur des bords (à-plats de dessin animé)."""
    R = int(max(rx, ry) + 10)
    x0, y0 = int(cx - R), int(cy - R)
    sub = arr[y0:y0+2*R, x0:x0+2*R].astype(np.float32)
    yy, xx = np.mgrid[0:sub.shape[0], 0:sub.shape[1]].astype(np.float32)
    xx -= cx - x0; yy -= cy - y0
    a = math.radians(ang)
    u = xx*math.cos(a) + yy*math.sin(a); v = -xx*math.sin(a) + yy*math.cos(a)
    m = (u/rx)**2 + (v/ry)**2 <= 1
    ring = ((u/(rx+5))**2 + (v/(ry+5))**2 <= 1) & ~m
    ref = np.median(sub[ring], axis=0)
    out = sub.copy(); out[m] = ref
    bad = (out.sum(axis=2) < ref.sum() - 70) & ~m     # les traits voisins ne doivent pas baver
    out[bad] = ref
    for _ in range(600):
        avg = (np.roll(out,1,0) + np.roll(out,-1,0) + np.roll(out,1,1) + np.roll(out,-1,1)) / 4
        out[m] = avg[m]
    out[bad] = sub[bad]
    arr[y0:y0+2*R, x0:x0+2*R] = np.clip(out, 0, 255).astype(np.uint8)

def lisse(v, n=13):
    return np.convolve(np.pad(v, n//2, mode='edge'), np.ones(n)/n, mode='valid')

def composantes(M):
    try:
        from scipy import ndimage
        lab, n = ndimage.label(M, structure=np.ones((3, 3)))
        return [lab == i for i in range(1, n+1)]
    except ImportError:
        reste, res = M.copy(), []
        while reste.any():
            ys, xs = np.nonzero(reste); g = np.zeros_like(M); g[ys[0], xs[0]] = True
            while True:
                n = g.copy()
                n[1:] |= g[:-1]; n[:-1] |= g[1:]; n[:, 1:] |= g[:, :-1]; n[:, :-1] |= g[:, 1:]
                n &= reste
                if n.sum() == g.sum(): break
                g = n
            res.append(g); reste &= ~g
        return res

def principale(M, c):
    """Ne garde que le trait de la bouche (pas le nez, la barbe ou le pli du menton pris dans la zone)."""
    meilleur, score = M, 0
    for g in composantes(M):
        ys, xs = np.nonzero(g)
        sc = len(ys)/(1 + ((ys.mean()-c)**2 + (xs.mean()-c)**2)/3600)
        if sc > score: meilleur, score = g, sc
    return meilleur

class Bouche:
    """Anime le dessin d'origine (même trait, mêmes couleurs) au lieu de poser une autre bouche dessus."""
    def __init__(self, base, m):
        self.m = m
        cx, cy = m['c']; rx, ry = m['er']; F = K*S
        half = int(max(rx, ry)*1.6 + 24)*K
        self.box = (cx*K-half, cy*K-half, cx*K+half, cy*K+half)
        self.orig = Image.fromarray(base[self.box[1]:self.box[3], self.box[0]:self.box[2]])
        up = self.orig.resize((self.orig.width*S, self.orig.height*S), Image.BICUBIC)
        self.up = up
        self.rot = np.array(up.rotate(m['a'], resample=Image.BICUBIC))
        c = self.rot.shape[0]//2
        self.peau = self.rot.copy(); inpaint(self.peau, c, c, rx*F, ry*F)
        yy, xx = np.mgrid[0:self.rot.shape[0], 0:self.rot.shape[1]]
        fo = m.get('forme', 2); dans = np.abs((xx-c)/(rx*F))**fo + np.abs((yy-c)/(ry*F))**fo <= 1     # forme 6 : presque un rectangle
        if m.get('peau'): self.peau[dans] = m['peau']                 # bouche entourée de barbe : la teinte de peau est donnée
        self.M = (np.abs(self.rot.astype(int) - self.peau.astype(int)).max(axis=2) > 24) & dans
        self.dil = np.array(Image.fromarray((self.M*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))) > 0
        self.M = principale(self.M, c)
        self.dil = np.array(Image.fromarray((self.M*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(m.get('marge', 11)))) > 0
        sombres = self.rot[self.M]; lum = sombres.sum(axis=1)
        self.encre = tuple(int(v) for v in np.median(sombres[lum <= np.percentile(lum, 30)], axis=0))
        xs = np.where(self.M.any(axis=0))[0]
        self.x = np.arange(xs[0], xs[-1]+1)
        t = np.interp(self.x, xs, [self.M[:, x].argmax() for x in xs])
        b = np.interp(self.x, xs, [len(self.M)-1 - self.M[::-1, x].argmax() for x in xs])
        self.t, self.b = lisse(t), lisse(b)
        self.memo = {}

    def _dessine(self, niveau):
        m, src = self.m, self.rot
        out = src.copy()
        x, t, b = self.x, self.t, self.b
        u = (x - x[0]) / max(1, x[-1] - x[0])
        if m['type'] == 'ligne':                     # trait fermé : une ouverture se dessine sous le trait d'origine
            coupe = max(3, len(x)//25)
            xx, uu = x[coupe:-coupe], u[coupe:-coupe]
            milieu = np.polyval(np.polyfit(xx, ((t + b)/2)[coupe:-coupe], 3), xx)
            g = m["g"]*K*S*niveau*np.clip(np.sin(np.pi*(uu - uu[0])/(uu[-1] - uu[0])), 0, None)**0.7
            trait = int(np.clip(np.median(b - t)*0.8, 7, 12))
            haut = list(zip(xx.tolist(), milieu.tolist())); bas = list(zip(xx.tolist(), (milieu + g).tolist()))
            im = Image.fromarray(out)
            forme = Image.new('L', im.size, 0); ImageDraw.Draw(forme).polygon(haut + bas[::-1], fill=255)
            dedans = Image.new('RGB', im.size, (74, 40, 32))
            if m['g']*niveau > 7:
                cx, cy, lx = float(xx.mean()), float((milieu + g).max()), (xx[-1]-xx[0])*0.27
                ImageDraw.Draw(dedans).ellipse((cx-lx, cy-g.max()*0.42, cx+lx, cy+g.max()*0.35), fill=(172, 104, 90))
            im.paste(dedans, (0, 0), forme)
            d = ImageDraw.Draw(im)
            d.line(bas, fill=self.encre, width=trait, joint='curve')
            d.line(haut, fill=self.encre, width=trait, joint='curve')
            out = np.array(im)
        else:                                        # bouche ouverte : on resserre ou on étire le dessin d'origine
            s = m['min'] + (m['max']-m['min'])*niveau if m['type'] == 'sourire' else 1.12*niveau
            out[self.dil] = self.peau[self.dil]
            if s < 0.12:                             # fermée : un trait net, à l'encre du dessin
                milieu = np.polyval(np.polyfit(x, t + (b - t)*0.45, 2), x)
                im = Image.fromarray(out); d = ImageDraw.Draw(im)
                pts = list(zip(x.tolist(), milieu.tolist()))
                ep = 15 + int(1.7*m.get('trait', 0)*K*S); q = ep//2
                d.line(pts, fill=self.encre, width=ep, joint='curve')
                for px, py in (pts[0], pts[-1]): d.ellipse((px-q, py-q, px+q, py+q), fill=self.encre)
                out = np.array(im)
            else:
                bord = 12.0
                for xi, ti, bi in zip(x, t - 3, b + 4):
                    L = bi - ti; e = min(bord, L/2); dedans = L - 2*e; n = dedans*s
                    nt = ti + (1 - min(s, 1.0))*0.42*L*(m['type'] != 'sourire')
                    y = np.arange(int(np.ceil(nt)), int(nt + 2*e + n))
                    v = y - nt
                    source = np.where(v < e, ti + v, np.where(v < e + n, ti + e + (v-e)/max(s, 1e-3), bi - e + (v - e - n)))
                    i0 = source.astype(int); f = (source - i0)[:, None]
                    out[y, xi] = src[i0, xi]*(1-f) + src[i0+1, xi]*f
        change = np.array(Image.fromarray(((self.dil | (np.abs(out.astype(int) - src.astype(int)).max(axis=2) > 6))*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)))
        masque = Image.fromarray(change).rotate(-m['a'], resample=Image.BILINEAR)
        dos = Image.fromarray(out).rotate(-m['a'], resample=Image.BICUBIC)
        petit = Image.composite(dos, self.up, masque).resize(self.orig.size, Image.LANCZOS)
        return Image.composite(petit, self.orig, masque.resize(self.orig.size, Image.BILINEAR))

    def pose(self, arr, niveau):
        if niveau is None: return                                   # dessin d'origine
        if self.m['type'] == 'ligne' and niveau == 0: return
        if niveau not in self.memo: self.memo[niveau] = np.array(self._dessine(niveau))
        arr[self.box[1]:self.box[3], self.box[0]:self.box[2]] = self.memo[niveau]

def bez(p0, p1, p2, n=30):
    return [((1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0], (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]) for t in (i/n for i in range(n+1))]

def lid_layer(rx, ry, trait=0):
    q = 4; w, h = int((rx*2.6+2*trait)*K*q), int((ry*2.4+2*trait)*K*q)
    im = Image.new('RGBA', (w, h), (0,0,0,0)); d = ImageDraw.Draw(im)
    lw = int((3.2+1.3*trait)*K*q); pts = bez((w/2-rx*K*q, h/2), (w/2, h/2+ry*K*q*0.75), (w/2+rx*K*q, h/2))
    d.line(pts, fill=INK+(255,), width=lw, joint='curve')
    for p in (pts[0], pts[-1]): d.ellipse((p[0]-lw/2, p[1]-lw/2, p[0]+lw/2, p[1]+lw/2), fill=INK+(255,))
    return im.resize((w//q, h//q), Image.LANCZOS)

def sourcil(arr, x, y, dy):
    """Lève un sourcil : déformation limitée à une petite zone à l'intérieur du visage."""
    cx, cy, rx, ry = x*K, y*K, 40*K, 22*K
    yy, xx = np.mgrid[cy-ry:cy+ry, cx-rx:cx+rx]
    w = np.clip((1 - ((xx-cx)/rx)**2 - ((yy-cy)/ry)**2)/0.65, 0, 1); w = w*w*(3-2*w)
    sy = yy + w*dy*K; iy = sy.astype(int); f = (sy - iy)[..., None]
    arr[cy-ry:cy+ry, cx-rx:cx+rx] = (arr[iy, xx]*(1-f) + arr[iy+1, xx]*f).astype(np.uint8)

def masque(img):
    f = E.image(img); m = os.path.join(os.path.dirname(os.path.dirname(f)), 'masques', os.path.basename(img)+'.png')
    return Image.open(m).convert('L') if os.path.exists(m) else None

def masque_pull(p):
    """Masque limité à `pull_zone` [x0,y0,x1,y1] quand un autre personnage porte du bleu (cravate, chemise) sur la même image."""
    M = masque(p['img'])
    if M is None or not p.get('pull_zone'): return M
    z = Image.new('L', M.size, 0); z.paste(M.crop(p['pull_zone']), tuple(p['pull_zone'][:2])); return z

def reteinte(im, vers, marge=22, M=None):
    """Change la couleur du pull marine de Léa (même ombrage, même trait) : une tenue par épisode, sans nouvelle image."""
    from scipy import ndimage
    a = np.asarray(im).astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    lum = a @ np.array([.3, .59, .11], np.float32); part = (b - r)/(lum + 4)     # saturation du bleu, même dans l'ombre
    m = (part > .52) & (b - r > 14) & (b < 150)
    lab, k = ndimage.label(ndimage.binary_opening(m, iterations=1))
    if not k: return im
    aires = ndimage.sum(m, lab, range(1, k+1))
    teinte = ndimage.mean(part, lab, range(1, k+1)); clair = ndimage.median(b, lab, range(1, k+1))
    m = np.isin(lab, [i+1 for i, v in enumerate(aires) if v > 500 and teinte[i] > .56 and clair[i] > 80])     # le pull, pas un siège gris bleu
    m = ndimage.binary_dilation(m, iterations=marge, mask=(part > .33) & (b - r > 12) & ((marge > 15) | (lum > 58)))   # reflets et ombres au bord
    if M is not None: m &= ndimage.binary_dilation(np.asarray(M) > 127, iterations=3)       # jamais le décor
    if m.sum() < 3000: return im
    ref = np.median(lum[m])
    doux = ndimage.gaussian_filter(ndimage.binary_dilation(m, iterations=3).astype(np.float32), 0.8)[..., None]
    bleu = np.clip((part - .1)/.2, 0, 1)[..., None]                # le contour noir garde sa couleur
    neuf = np.array(vers, np.float32)*(lum/ref)[..., None]**0.85
    return Image.fromarray(np.clip(a*(1-doux*bleu) + neuf*doux*bleu, 0, 255).astype(np.uint8))

def avive(im, M, f):
    """Rendu BD plus vif (`vif` dans episode.json, 1 = dosage de référence) : couleurs et contraste relevés, décor pâle réchauffé.
    Seules les couleurs changent, jamais le dessin ; `M` (masque des personnages) évite de teinter peau et vêtements clairs."""
    from scipy import ndimage
    a = np.asarray(im).astype(np.float32); poids = np.array([.3, .59, .11], np.float32)
    fond = 0.0 if M is None else (1 - ndimage.gaussian_filter((np.asarray(M) > 127).astype(np.float32), 1.0))[..., None]
    lum = (a @ poids)[..., None]
    a = np.clip(lum + (a - lum)*(1 + f*(0.24 + 0.22*fond)), 0, 255)/255
    a = a + f*0.55*(a - 0.5)*a*(1 - a)                                     # courbe en S : contraste sans boucher noirs ni blancs
    a = a*(1 + fond*f*np.clip(lum/255, 0, 1)*(np.array([1.0, .95, .87], np.float32) - 1))
    return Image.fromarray(np.clip(a*255, 0, 255).astype(np.uint8))

def epaissit(base, p):
    """Épaissit le trait du personnage (`trait` = pixels ajoutés, à l'échelle de l'image source), jamais celui du décor."""
    from scipy import ndimage
    px = p.get('trait', E.ep.get('trait', 0)); m = masque(p['img'])
    if not px or m is None: return base
    disque = lambda r: np.hypot(*np.mgrid[-r:r+1, -r:r+1]) <= r+.3
    lum = base.astype(np.float32) @ np.array([.3, .59, .11], np.float32)
    creux = ndimage.grey_closing(lum, footprint=disque(6*K)) - lum                   # traits fins et sombres seulement
    trait = np.clip((creux-14)/26, 0, 1)*np.clip((84-lum)/30, 0, 1)
    for x, y, rx, ry in p.get('yeux', []):                                          # les yeux gardent leur taille
        yy, xx = np.ogrid[:trait.shape[0], :trait.shape[1]]
        trait[((xx-x*K)/((rx+5)*K))**2 + ((yy-y*K)/((ry+5)*K))**2 <= 1] = 0
    M = np.asarray(m.resize((base.shape[1], base.shape[0]))) > 127
    trait *= ndimage.binary_dilation(M, iterations=3*K)
    lab, k = ndimage.label(trait > .25, np.ones((3, 3)))                             # points isolés : grain, reflets
    if k: trait *= np.append(0, ndimage.sum(trait > .25, lab, range(1, k+1)) > 40*K*K)[lab] > 0
    a = ndimage.gaussian_filter(ndimage.grey_dilation(trait, footprint=disque(int(round(px*K)))), .9)[..., None]
    return np.clip(base*(1-a) + np.array([26, 28, 30], np.float32)*a, 0, 255).astype(np.uint8)

# ---------- synchro labiale ----------
def niveaux(n):
    """Ouverture de la bouche par image (None hors parole), animée « sur 2 images »."""
    with wave.open(f'{E.travail}/voix/{n:02d}.wav') as f:
        a = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32); pas = f.getframerate()//FPS
    e = np.array([np.sqrt(np.mean(a[i:i+pas]**2)) for i in range(0, len(a)-pas, pas)])
    e /= np.percentile(e, 95) + 1e-6
    lead = int(E.LEAD[n]*FPS); out = [0.0]*int(round(E.DUR[n]*FPS))
    for f in range(len(out)):
        j = ((f-lead)//2)*2
        if 0 <= j < len(e):
            v = float(e[j:j+2].max())
            out[f] = 0.0 if v < 0.12 else 0.35 if v < 0.32 else 0.6 if v < 0.55 else 0.82 if v < 0.82 else 1.0
    return out

# ---------- texte ----------
def pill(text, ft, fg, bg, padx=26, pady=14, radius=None):
    bb = ft.getbbox(text); asc, desc = ft.getmetrics()
    w, h = bb[2]-bb[0] + 2*padx, asc+desc + 2*pady
    im = Image.new('RGBA', (w, h), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,w-1,h-1), radius=radius if radius is not None else h//2, fill=bg)
    d.text((padx-bb[0], pady), text, font=ft, fill=fg)
    return im

def wrap(text, ft, maxw):
    words, lines, cur = text.replace(' ?', '\u00a0?').replace(' !', '\u00a0!').replace(' h ', '\u00a0h ').replace(' :', '\u00a0:').split(' '), [], ''
    for w in words:
        t = (cur+' '+w).strip()
        if ft.getlength(t) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    if len(lines) == 2:      # équilibrer les deux lignes
        allw = ' '.join(lines).split(' ')
        best = min(range(1, len(allw)), key=lambda i: max(ft.getlength(' '.join(allw[:i])), ft.getlength(' '.join(allw[i:]))))
        lines = [' '.join(allw[:best]), ' '.join(allw[best:])]
    return lines

def subtitle(text, lab, pensee):
    ft, fl = font('SemiBold', 54), font('SemiBold', 32)
    lines = wrap(text, ft, 900)
    lh = 70; bw = int(max(ft.getlength(l) for l in lines)) + 64; bh = lh*len(lines) + 34
    im = Image.new('RGBA', (W, bh+56), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle(((W-bw)//2, 52, (W+bw)//2, 52+bh), radius=20, fill=tuple(int(v*.55) for v in FONCE)+(212,))
    for i, l in enumerate(lines): d.text((W/2, 52+17+lh*i+lh/2), l, font=ft, fill=WHITE, anchor='mm')
    p = pill(lab, fl, FONCE, PALE+(255,) if pensee else YELLOW+(255,), 18, 6, 10)
    im.alpha_composite(p, ((W-p.width)//2, 0))
    return im

JAUNE = (255, 214, 10)

class Defile:
    """Sous-titre sur une seule ligne, le mot prononcé en jaune (par défaut ; 'fixe' pour l'ancien style)."""
    def __init__(self, text, lab, pensee, instants):
        mots = re.sub(r'« +', '«\u00a0', re.sub(r' +([?!:;»])', '\u00a0\\1', text)).split(' ')
        corps = 60
        while True:
            ft = font('ExtraBold', corps); esp = ft.getlength(' ') + 12
            large = sum(ft.getlength(m) for m in mots) + esp*(len(mots)-1)
            if large <= 960 or corps <= 40: break
            corps -= 2
        fl = font('SemiBold', 32); bw = int(large) + 56
        fond = Image.new('RGBA', (W, 164), (0,0,0,0)); d = ImageDraw.Draw(fond)
        d.rounded_rectangle(((W-bw)//2, 52, (W+bw)//2, 156), radius=22, fill=tuple(int(v*.45) for v in FONCE)+(225,))
        pi = pill(lab, fl, FONCE, PALE+(255,) if pensee else YELLOW+(255,), 18, 6, 10)
        fond.alpha_composite(pi, ((W-pi.width)//2, 0))
        x, self.mots = (W-large)/2, []
        for m in mots:
            l = ft.getlength(m); self.mots.append((m, x + l/2)); x += l + esp
        self.ft, self.fond, self.instants = ft, fond, instants

    def image(self, t):
        k = max([i for i, t0 in enumerate(self.instants) if t >= t0 - 0.02], default=0)
        im = self.fond.copy(); d = ImageDraw.Draw(im)
        for i, (m, cx) in enumerate(self.mots):
            if i != k: d.text((cx, 104), m, font=self.ft, fill=WHITE, anchor='mm')
        m, cx = self.mots[k]
        w, h = int(self.ft.getlength(m)) + 24, 100
        mot = Image.new('RGBA', (w, h), (0,0,0,0))
        ImageDraw.Draw(mot).text((w/2, h/2), m, font=self.ft, fill=JAUNE, anchor='mm', stroke_width=2, stroke_fill=(20,20,20))
        z = 1.0 + 0.12*(1 - ease((t - self.instants[k])/0.14))          # petit rebond à l'arrivée sur le mot
        mot = mot.resize((int(w*z), int(h*z)), Image.BICUBIC)
        im.alpha_composite(mot, (int(cx - mot.width/2), int(104 - mot.height/2)))
        return im

def defiles(n, lab, pensee):
    v, i, sortie = E.voix[n]['mots'], 0, []
    for a, b, s in morceaux(n):
        k = sum(1 for m in s.split() if any(c.isalnum() for c in m))
        sortie.append((a, b, Defile(s, lab, pensee, [E.LEAD[n] + m[0] for m in v[i:i+k]])))
        i += k
    return sortie

def morceaux(n):
    """Sous-titres du plan : (début, fin, texte)."""
    v = E.voix[n]['mots']; debuts, i = [], 0
    for k, s in enumerate(E.plans[n]['repliques']['st']):
        debuts.append((E.LEAD[n] + v[min(i, len(v)-1)][0] - 0.05 if k else 0.0, s))
        i += len([m for m in s.split() if any(c.isalnum() for c in m)])
    return [(t, debuts[k+1][0] if k+1 < len(debuts) else E.DUR[n], s) for k, (t, s) in enumerate(debuts)]

def encart(lignes, corps, noir):
    """Titre façon Instagram (`encart` : 'blanc' ou 'noir') : un fond arrondi épouse chaque ligne, texte de la couleur inverse."""
    ft = font('ExtraBold', corps); asc, desc = ft.getmetrics()
    fond, encre = ((14, 14, 16), (255, 255, 255)) if noir else ((255, 255, 255), (14, 14, 16))
    mx, my, ray = 36, 16, 28; h = asc + desc + 2*my; larg = [int(ft.getlength(l)) + 2*mx for l in lignes]
    W_, H_ = max(larg) + 80, h*len(lignes) + 80
    m = Image.new('L', (W_*3, H_*3), 0); d = ImageDraw.Draw(m)
    for i, w in enumerate(larg):
        d.rounded_rectangle([(W_ - w)*1.5, (40 + i*h - (ray if i else 0))*3, (W_ + w)*1.5, (40 + (i+1)*h)*3], ray*3, fill=255)
    m = m.resize((W_, H_), Image.LANCZOS)
    im = Image.new('RGBA', (W_, H_), (0,0,0,0))
    om = Image.new('L', (W_, H_), 0); om.paste(m, (0, 8)); om = om.filter(ImageFilter.GaussianBlur(12)).point(lambda v: v*.32)
    im.paste((0, 0, 0, 255), (0, 0), om); im.paste(fond + (255,), (0, 0), m)
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lignes): d.text((W_/2, 40 + i*h + h/2), l, font=ft, fill=encre + (255,), anchor='mm')
    return im

def shadow_text(text, ft):
    bb = ft.getbbox(text); asc, desc = ft.getmetrics()
    w, h = int(bb[2]-bb[0])+60, asc+desc+60
    sh = Image.new('RGBA', (w, h), (0,0,0,0)); ImageDraw.Draw(sh).text((30-bb[0], 34), text, font=ft, fill=(0,0,0,190))
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    ImageDraw.Draw(sh).text((30-bb[0], 30), text, font=ft, fill=WHITE, stroke_width=3, stroke_fill=(20,30,22))
    return sh

# ---------- animation ----------
ease = lambda x: (lambda t: t*t*(3-2*t))(min(1, max(0, x)))
def pop(t, t0, d=0.28):
    if t < t0: return 0
    x = (t-t0)/d
    return 1 + 0.25*math.sin(min(x,1)*math.pi) if x < 1 else 1

def camera(n, t):
    """(zoom, cx, cy) en coordonnées source."""
    p, d, c = E.plans[n], E.DUR[n], E.plans[n]['cam']
    mv = lambda a, b, q: [a[i] + (b[i]-a[i])*q for i in range(3)]
    if len(c) == 2:
        z = mv(c[0], c[1], ease(t/(d*0.92)))
    else:                                         # saut brusque sur le visage
        tp = E.instant(n, p['saut'])
        z = mv(c[0], c[1], ease(t/max(tp, 0.01))) if t < tp else mv(c[2], c[3], ease((t-tp)/max(d-tp, 0.01)))
    if p.get('respire'): z[0] += 0.025*math.sin(t*2*math.pi/3.2)
    if p.get('secousse') and t > E.LEAD[n]:
        amp = 9*math.exp(-(t-E.LEAD[n])*2.2) + 1.6
        z[1] += amp*math.sin(t*61); z[2] += amp*math.cos(t*47)
    if p.get('zoom_coeur'): z[0] *= 1 + 0.045*max(0, math.sin(t*2*math.pi*1.4))**6
    return z

def effets(n, img, t):
    """Motion design léger, dessiné sur l'image (suit la caméra)."""
    ov = Image.new('RGBA', img.size, (0,0,0,0)); d = ImageDraw.Draw(ov); dur = E.DUR[n]; tau = 2*math.pi; lead = E.LEAD[n]
    k = lambda v: v*K
    def rond(x, y, rx, ry=None, **kw):
        ry = rx if ry is None else ry
        d.ellipse((k(x-rx), k(y-ry), k(x+rx), k(y+ry)), **kw)
    def rayons(cx, cy, r0, r1, angs, col, w):
        for a in angs:
            a = math.radians(a)
            d.line((k(cx+r0*math.cos(a)), k(cy+r0*math.sin(a)), k(cx+r1*math.cos(a)), k(cy+r1*math.sin(a))), fill=col, width=k(w))
    for nom, *a in E.plans[n].get('effets', []):
        if nom == 'eclairs' and t > lead:
            beat = 0.6 + 0.4*abs(math.sin(t*tau*1.3))
            for ang, x, y in a[0]:
                r_ang = math.radians(ang); pts = []
                for i in range(5):
                    r = 55*beat*i/4; off = 7*(-1)**i
                    pts.append((k(x+r*math.cos(r_ang)-off*math.sin(r_ang)), k(y+r*math.sin(r_ang)+off*math.cos(r_ang))))
                d.line(pts, fill=YELLOW+(235,), width=k(7), joint='curve')
        elif nom == 'ondes':
            x, y = a; ph = (t*1.5) % 1
            for i in (0, 0.5):
                q = (ph+i) % 1; r = 45 + 120*q
                rond(x, y, r, r*0.8, outline=YELLOW+(int(230*(1-q)),), width=k(6))
        elif nom == 'goutte' and t > 0.4:
            x, y = a; y += 40*ease((t-0.4)/1.2)
            d.ellipse((k(x-8), k(y), k(x+8), k(y+17)), fill=(190,225,230,235), outline=INK+(255,), width=k(2))
            d.polygon([(k(x-6), k(y+4)), (k(x), k(y-13)), (k(x+6), k(y+4))], fill=(190,225,230,235))
        elif nom == 'points':
            x0, y0 = a
            for i in range(3):
                al = int(200*ease((t-0.2-0.2*i)/0.35))
                rond(x0+30*i, y0-14*i+4*math.sin(t*3+i), 7+i*2, fill=PALE+(al,))
        elif nom == 'horloge':                     # l'horloge file
            cx, cy, r = a
            face = img.getpixel((k(cx-36), k(cy+24)))
            rond(cx, cy, r-2, fill=face[:3]+(255,))
            q = ease((t-0.3)/(dur-0.5))
            for deg, L, w in ((70+50*q, 28, 5), (120+600*q, 44, 4)):
                an = math.radians(deg)
                d.line((k(cx), k(cy), k(cx+L*math.sin(an)), k(cy-L*math.cos(an))), fill=(34,58,42,255), width=k(w))
            rond(cx, cy, 5, fill=(34,58,42,255))
            for i in range(2):
                q2 = (t + i*0.5) % 1
                rond(cx, cy, r+10+40*q2, outline=YELLOW+(int(220*(1-q2)),), width=k(4))
        elif nom == 'cercles':
            pas = (dur-0.8)/len(a[0])
            for i, (x, y, r) in enumerate(a[0]):
                t0 = 0.2 + i*pas
                if t > t0:
                    q = min(1, (t-t0)/0.4); rr = r*(0.6+0.4*ease(q))
                    rond(x, y, rr, outline=YELLOW+(int(255*(1-0.65*q)),), width=k(6))
                    rayons(x, y, rr+8, rr+28, range(-150, -29, 40), YELLOW+(int(255*(1-q)),), 6)
        elif nom == 'rayons':
            cx, cy, r, mot = a; t0 = E.instant(n, mot)
            if t > t0:
                q = ease((t-t0)/0.35)
                rayons(cx, cy, r+20*q, r+55*q, range(-160, -19, 28), YELLOW+(245,), 8)
        elif nom == 'dorure':
            rnd = random.Random(7)
            for i in range(34):
                x = rnd.uniform(40, 730); y = (rnd.uniform(200, 1200) - t*rnd.uniform(30, 80)) % 1376
                r = rnd.uniform(2.5, 7); al = int(rnd.uniform(90, 200)*(0.6+0.4*math.sin(t*3+i)))
                rond(x, y, r, fill=(255,232,160,al))
        elif nom == 'poussiere':
            rnd = random.Random(3)
            for i in range(45):
                x = rnd.uniform(60, 620) + 12*math.sin(t*0.8+i); y = (rnd.uniform(200, 1100) + t*rnd.uniform(6, 20)) % 1376
                rond(x, y, rnd.uniform(1.5, 3.5), fill=(255,245,215,int(rnd.uniform(90,190))))
        elif nom == 'feuilles':
            rnd = random.Random(11)
            for i in range(16):
                x = rnd.uniform(0, 768) + 40*math.sin(t*1.4+i); y = (rnd.uniform(-300, 900) + t*rnd.uniform(90, 170)) % 1500 - 60
                an = t*rnd.uniform(1, 3) + i; r = rnd.uniform(9, 16)
                d.polygon([(k(x+r*math.cos(an)), k(y+r*math.sin(an))), (k(x+r*0.45*math.cos(an+1.57)), k(y+r*0.45*math.sin(an+1.57))),
                           (k(x-r*math.cos(an)), k(y-r*math.sin(an))), (k(x-r*0.45*math.cos(an+1.57)), k(y-r*0.45*math.sin(an+1.57)))],
                          fill=(218,160,56,230))
    img.paste(ov, (0,0), ov)

def radial():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx-W/2)/(W*0.72))**2 + ((yy-H/2)/(H*0.66))**2)
    return np.clip((r-0.45)/0.65, 0, 1)[..., None]

def etalonne(n, fr, t):
    """Ambiance d'écran : assombrissement, désaturation, halo."""
    h = E.plans[n].get('humeur', {})
    vig, gris = h.get('vig', 0.12), h.get('gris', 0.0)
    col = np.array(h.get('couleur', (10,22,16)), np.float32)
    if h.get('bat'): vig += 0.3*max(0, math.sin(t*2*math.pi*1.4))**4 - 0.1
    if h.get('monte'): q = ease(t/E.DUR[n]); vig, gris = 0.3 + (vig-0.3)*q, gris*q
    a = fr.astype(np.float32)
    if gris:
        g = (a @ np.array([0.299,0.587,0.114], np.float32))[..., None]
        a = a + (g - a)*gris
    a = a + (col - a)*cached('rad', radial)*vig
    return np.clip(a, 0, 255).astype(np.uint8)

def place(fr, layer, cx, cy, scale=1.0, alpha=1.0):
    if scale <= 0 or alpha <= 0: return
    if scale != 1.0: layer = layer.resize((max(1, int(layer.width*scale)), max(1, int(layer.height*scale))), Image.BICUBIC)
    if alpha < 1:
        layer = layer.copy(); layer.putalpha(layer.getchannel('A').point(lambda v: int(v*alpha)))
    fr.alpha_composite(layer, (int(cx-layer.width/2), int(cy-layer.height/2)))

def habillage(n, fr, t, subs):
    p = E.plans[n]
    if p.get('tag'):
        voit = p['tag'] == 'voit'
        tag = cached(('tag', voit), lambda: pill("Ce qu'ils voient" if voit else 'Ce que je vis', font('Bold', 36),
                     FONCE if voit else CREAM, YELLOW+(255,) if voit else FONCE+(235,), 30, 14))
        place(fr, tag, W/2, 170, alpha=ease(t/0.2))
    if n == 1:                                   # l'accroche : la question que se pose le personnage
        style = E.ep.get('encart')
        acc = E.ep['accroche']; corps = 68 if style else 92         # « | » impose le saut de ligne
        lignes = acc.split('|') if '|' in acc else wrap(acc, font('ExtraBold', corps), 860)
        while max(font('ExtraBold', corps).getlength(l) for l in lignes) > (900 if style else 960): corps -= 2
        a = 1 if style or E.ep.get('couleurs') else ease((t-0.1)/0.35)      # lisible dès la première image
        if style: place(fr, cached(('encart', style), lambda: encart(lignes, corps, style == 'noir')), W/2, 340)
        for i, l in enumerate([] if style else lignes):
            place(fr, cached(('accroche', i), lambda: shadow_text(l, font('ExtraBold', corps))), W/2, 290 + 112*i + 30*(1-a), alpha=a)
    for i, (texte, x, y, ref, taille) in enumerate(p.get('bulles', [])):
        t0 = E.instant(n, ref)
        if t >= t0:
            place(fr, cached(('bulle', n, i), lambda: pill(texte, font('Bold', taille), FONCE, YELLOW+(255,), 34, 18)), x, y, scale=pop(t, t0))
    for a, b, im in subs:
        if a <= t < b:
            if isinstance(im, Defile): im = im.image(t)
            fr.alpha_composite(im, (0, int(p.get('sous_y', 1540) - im.height + 12*(1-ease((t-a)/0.15)))))

def carte_fin(n, t):
    c = E.ep['carte_fin']; ink = FONCE
    fr = Image.new('RGBA', (W, H), CREAM+(255,))
    def ligne(y, text, ft, t0):
        a = ease((t-t0)/0.35)
        if a <= 0: return
        lay = Image.new('RGBA', (W, 120), (0,0,0,0))
        ImageDraw.Draw(lay).text((W/2, 60), text, font=ft, fill=ink+(int(255*a),), anchor='mm')
        fr.alpha_composite(lay, (0, int(y - 60 + 24*(1-a))))
    ligne(300, c['lignes'][0], font('Bold', 70), 0.05)
    ligne(392, c['lignes'][1], font('Bold', 70), 0.25)
    def disque():
        im = Image.open(E.image(c['image'])).convert('RGB')
        im = im.crop((40, 340, 728, 1028)).resize((700,700), Image.LANCZOS).convert('RGBA')
        m = Image.new('L', (2800,2800), 0); ImageDraw.Draw(m).ellipse((0,0,2799,2799), fill=255)
        im.putalpha(m.resize((700,700), Image.LANCZOS))
        ring = Image.new('RGBA', (2912,2912), (0,0,0,0)); ImageDraw.Draw(ring).ellipse((0,0,2911,2911), fill=PALE+(255,))
        ring = ring.resize((728,728), Image.LANCZOS); ring.alpha_composite(im, (14,14)); return ring
    place(fr, cached('disque', disque), W/2, 850, scale=(0.9 + 0.1*ease(t/0.5))*(1+0.015*t/E.DUR[n]))
    ligne(1300, c['sous'], font('Medium', 44), 0.8)
    if t > 1.4:
        place(fr, cached('cta', lambda: pill(c['bouton'], font('Bold', 52), ink, YELLOW+(255,), 52, 24)), W/2, 1440,
              scale=pop(t, 1.4)*(1 + 0.025*math.sin(t*5)))
    fr = fr.convert('RGB')
    reste = E.DUR[n] - t
    if reste < 0.4: fr = Image.fromarray((np.asarray(fr)*max(0, reste/0.4)).astype(np.uint8))
    return fr

def prepare(p):
    """Image d'un plan à l'échelle de travail : tenue, couleurs, netteté, trait."""
    src = Image.open(E.image(p['img'])).convert('RGB')
    if E.ep.get('pull') and os.path.basename(p['img']).startswith(('lea-', 'carnet', 'calendrier')): src = reteinte(src, E.ep['pull'], p.get('pull_marge', 22), masque_pull(p))
    if E.ep.get('vif'): src = avive(src, masque(p['img']), E.ep['vif'])
    base = np.array(src.resize((src.width*K, src.height*K), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2)))
    return epaissit(base, p)

# ---------- mise en scène BD (clés `coupes`, `noir`, `bd`) ----------
def quand(n, ref):
    """`ref` : secondes depuis le début du plan, ou mot prononcé."""
    return ref if isinstance(ref, (int, float)) else E.instant(n, ref)

def fond_masque(p):
    m = masque(p['img'])
    if m is None: return None
    from scipy import ndimage
    return Image.fromarray((ndimage.gaussian_filter((np.asarray(m) > 127).astype(np.float32), 2.0)*255).astype(np.uint8))

def ombre_yeux(fx, fy):
    """Part d'ombre par pixel : nulle sur la bande des yeux, forte en haut, en bas et sur les côtés."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx-fx)/560)**2 + ((yy-fy)/400)**2)
    return np.clip((d - .55)/.85, 0, 1)[..., None]

def objet_bd(it):
    """Image d'un élément `bd` (mise en cache)."""
    def make():
        g = it['genre']
        if g == 'mot': return bd.mot(it['texte'], font, it.get('coul', 'jaune'), it.get('corps', 150), it.get('fond'), it.get('angle', -6))
        if g == 'tampon': return bd.tampon(it['texte'], font, it.get('coul', 'orange'), it.get('corps', 86))
        if g == 'calendrier': return bd.ombre(bd.calendrier(it['titre'], font, it.get('grand', '')))
        if g == 'etincelle': return bd.ombre(bd.etincelle(it.get('coul', 'jaune'), it.get('taille', 120)))
        if g == 'pensee':
            tete = Image.open(E.image(it['tete'])).convert('RGB').crop(tuple(it['cadre']))
            h = 270; tete = tete.resize((int(tete.width*h/tete.height), h), Image.LANCZOS).convert('RGBA')
            m = Image.new('L', (tete.width*3, h*3), 0); ImageDraw.Draw(m).ellipse((0, 0, tete.width*3-1, h*3-1), fill=255)
            tete.putalpha(m.resize(tete.size, Image.LANCZOS))
            return bd.nuage(it.get('l', 520), it.get('h', 400), tete)
        if g in ('goutte', 'gribouillis'): return getattr(bd, g)()
        return bd.ombre(getattr(bd, g)())
    return cached(('bd',) + tuple(sorted((k, str(v)) for k, v in it.items())), make)

def pose_bd(n, fr, t):
    for i, it in enumerate(E.plans[n].get('bd', [])):
        t0 = quand(n, it.get('a', 0)); t1 = quand(n, it['fin']) if 'fin' in it else E.DUR[n]
        if not t0 <= t < t1: continue
        im = objet_bd(it); x, y = it['xy']; dt = t - t0
        if it['genre'] == 'reveil': im = bd.aiguilles(im, dt, it.get('vite', 9.0))
        anim = it.get('anim')
        if anim == 'tremble': x += 9*math.sin(t*55); y += 5*math.cos(t*47); im = im.rotate(5*math.sin(t*38), resample=Image.BICUBIC)
        elif anim == 'monte': y -= 70*ease(dt/1.4)
        elif anim == 'tombe': y += 90*ease((dt-.15)/1.1)
        elif anim == 'flotte': y += 14*math.sin(t*3.4 + i*1.7); x += 7*math.cos(t*2.3 + i)
        elif anim == 'bat': im = im.resize((int(im.width*(1+.09*max(0, math.sin(dt*8))**4)), int(im.height*(1+.09*max(0, math.sin(dt*8))**4))), Image.BICUBIC)
        z = it.get('taille_ecran', 1.0) * min(1.12, pop(dt, 0, .24) if dt < .24 else 1.0) * (0.45 + 0.55*ease(dt/.11))
        place(fr, im, x, y, scale=z, alpha=ease(dt/.08))

def segments(n, p, base):
    """Découpe du plan en coupes franches : (début, image, réglages, masque du décor)."""
    segs = [(0.0, None, {'cam': p.get('cam'), 'noir': p.get('noir', 0.0)}, fond_masque(p))]
    for c in p.get('coupes', []):
        t0 = quand(n, c['a'])
        q = {**c, 'img': c['img']} if c.get('img') else p
        autre = prepare(q) if c.get('img') else None
        seg = (t0, autre, c, fond_masque(q))
        if t0 <= 0.01: segs[0] = seg
        else: segs.append(seg)
    return sorted(segs, key=lambda s: s[0])

# ---------- rendu d'un plan ----------
def rendu(n):
    total = int(round(E.DUR[n]*FPS)); p = E.plans[n]
    enc = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
                            '-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p',f'{E.travail}/seg/{n:02d}.mp4'], stdin=subprocess.PIPE)
    if p.get('fin'):
        for f in range(total): enc.stdin.write(np.asarray(carte_fin(n, f/FPS)).tobytes())
        enc.stdin.close(); enc.wait(); return
    base = prepare(p)
    if p.get('bouche') and E.ep.get('trait'): p['bouche'] = {**p['bouche'], 'trait': E.ep['trait'], 'er': [v + int(E.ep['trait']+1) for v in p['bouche']['er']]}
    bouche = Bouche(base, p['bouche']) if p.get('bouche') else None
    niv = niveaux(n) if bouche else None
    if niv and p.get('bouche_fermee'): niv = [0.0]*len(niv)   # pensée sur un dessin bouche ouverte : elle reste close
    yeux = p.get('yeux', []); sans, paupieres = None, []
    if yeux:
        sans = base.copy()
        for x, y, rx, ry in yeux: inpaint(sans, x*K, y*K, (rx+3)*K, (ry+3)*K)
        paupieres = [lid_layer(rx, ry, p.get('trait', E.ep.get('trait', 0))) for x, y, rx, ry in yeux]
    rnd = random.Random(n); clins = []; tb = rnd.uniform(0.4, 1.0)
    while tb < E.DUR[n] and p.get('clin', True): clins.append(tb); tb += rnd.uniform(1.8, 3.0)
    lab, pensee = E.qui(n)
    subs = (defiles(n, lab, pensee) if E.ep.get('sous_titres', 'defile') == 'defile'
            else [(a, b, subtitle(s, lab, pensee)) for a, b, s in morceaux(n)])
    segs = segments(n, p, base)
    for f in range(total):
        t = f/FPS
        k = max(i for i, sg in enumerate(segs) if t >= sg[0] - 1e-6)
        t0, autre, c, fond = segs[k]; t1 = segs[k+1][0] if k+1 < len(segs) else E.DUR[n]
        if autre is not None:
            arr = autre.copy()                       # insert : réaction fixe d'un autre personnage, sans clignement
        else:
            arr = base.copy()
            if bouche: bouche.pose(arr, niv[f])
            if yeux and any(b <= t < b+0.13 for b in clins):
                for (x, y, rx, ry), paupiere in zip(yeux, paupieres):
                    R = (max(rx, ry)+9)*K
                    arr[y*K-R:y*K+R, x*K-R:x*K+R] = sans[y*K-R:y*K+R, x*K-R:x*K+R]
                    im = Image.fromarray(arr)
                    im.paste(paupiere, (int(x*K - paupiere.width/2), int((y+2)*K - paupiere.height/2)), paupiere); arr = np.array(im)
            leve = max(0, math.sin(min(1, max(0, (t-E.LEAD[n])/0.45))*math.pi))       # sourcils au premier mot
            if leve > 0.02:
                for x, y in p.get('sourcils', []): sourcil(arr, x, y, 5*leve)
        img = Image.fromarray(arr)
        if autre is None: effets(n, img, t)
        if c.get('cam') and (p.get('coupes') and (k or p['coupes'][0].get('a') == 0)):
            c0, c1 = c['cam']; q = ease((t-t0)/max(t1-t0, .01))
            z, cx, cy = [c0[i] + (c1[i]-c0[i])*q for i in range(3)]
        else:
            z, cx, cy = camera(n, t)
        if c.get('choc'):
            amp = 26*math.exp(-(t-t0)*9)
            cx += amp*math.sin(t*71)/z; cy += amp*math.cos(t*53)/z
        cw = 768/z; ch = cw*16/9
        x0 = min(max(cx-cw/2, 0), 768-cw); y0 = min(max(cy-ch/2, 0), 1376-ch)
        fr = img.resize((W, H), Image.BICUBIC, box=(x0*K, y0*K, (x0+cw)*K, (y0+ch)*K))
        noir = c.get('noir', 0.0)
        if noir and fond is not None:                # le décor s'éteint, le personnage reste éclairé
            noir *= ease((t-t0)/.18) if c.get('fondu', True) else 1
            m = np.asarray(fond.resize((W, H), Image.BILINEAR, box=(x0, y0, x0+cw, y0+ch)), np.float32)[..., None]/255
            a_ = np.asarray(fr, np.float32)
            sombre = a_*np.array([.26, .29, .46], np.float32)
            a_ = a_*(1 - noir*(1-m)) + sombre*noir*(1-m)
            a_ *= 1 - .12*noir*m
            fr = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8))
        if noir and c.get('lignes'):                 # gros plan : l'ombre gagne aussi le visage, les yeux restent éclairés
            fx, fy = c['lignes']
            ombre = cached(('ombre', fx, fy, round(x0, 1), round(y0, 1), round(cw)), lambda: ombre_yeux((fx-x0)*W/cw, (fy-y0)*H/ch))
            a_ = np.asarray(fr, np.float32)
            fr = Image.fromarray(np.clip(a_*(1 - noir*ombre*np.array([.92, .90, .74], np.float32)), 0, 255).astype(np.uint8))
        fr = Image.fromarray(etalonne(n, np.asarray(fr), t)).convert('RGBA')
        if c.get('lignes'):
            fx, fy = c['lignes']
            fr.alpha_composite(cached(('lignes', fx, fy, round(x0), round(cw), (f//3) % 3), lambda: bd.lignes(W, H, (fx-x0)*W/cw, (fy-y0)*H/ch, (f//3) % 3)))
        pose_bd(n, fr, t)
        if c.get('flash') and t - t0 < .16:
            voile = Image.new('RGBA', (W, H), (255, 255, 255, int(215*(1-(t-t0)/.16)))); fr.alpha_composite(voile)
        habillage(n, fr, t, subs)
        enc.stdin.write(np.asarray(fr.convert('RGB')).tobytes())
    enc.stdin.close(); enc.wait()
    print('plan', n, 'ok', flush=True)

def charge(chemin, travail):
    global E, YELLOW, FONCE, PALE, CREAM
    E = Episode(chemin, travail)
    c = E.ep.get('couleurs')
    if c: YELLOW, FONCE, PALE, CREAM = tuple(c['accent']), tuple(c['fonce']), tuple(c['clair']), tuple(c['clair'])

if __name__ == '__main__':
    chemin, travail, *ids = sys.argv[1:]
    charge(chemin, travail)
    os.makedirs(f'{travail}/seg', exist_ok=True)
    ids = [int(a) for a in ids] or list(E.plans)
    with Pool(4, initializer=charge, initargs=(chemin, travail)) as pool: pool.map(rendu, ids, chunksize=1)
    print('total', round(E.TOTAL, 2), 's')
    if len(ids) == len(E.plans):
        open(f'{travail}/list.txt','w').write('\n'.join(f"file 'seg/{n:02d}.mp4'" for n in E.plans))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',f'{travail}/list.txt','-c','copy',f'{travail}/muet.mp4'], check=True)

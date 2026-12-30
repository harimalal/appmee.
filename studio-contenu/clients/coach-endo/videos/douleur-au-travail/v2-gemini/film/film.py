"""Dessin animé 9:16 : images fixes + bouche synchronisée, yeux, petits gestes, caméra, effets, sous-titres.
Usage : python3 film.py [plan...]   (sans argument : tous les plans, puis assemblage sans le son)"""
import json, math, os, random, subprocess, sys, wave
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PLANS_DIR = os.environ.get('PLANS_DIR', '../plans')
FPS, W, H, K = 30, 1080, 1920, 2          # K : facteur de la base par rapport à l'image source
INK = (30, 38, 28)
YELLOW, CREAM, WHITE = (255, 216, 74), (250, 244, 232), (255, 255, 255)

VOIX = {v['n']: v for v in json.load(open('voix.json'))}
SRC = {1:'P01',2:'P02',3:'P04',4:'P05',5:'P06',6:'P07',7:'P08',8:'P09',9:'P10',10:'P11',11:'P12',12:'P13',
       13:'P14',14:'P15',15:'P16',16:'P17',17:'P18',18:'P19',19:'P20',20:'P21',21:'P12'}
TAG = {2:'see',3:'live',4:'live',6:'see',7:'live',9:'see',10:'live',11:'live',13:'see',14:'live',15:'live',16:'live',19:'live'}

# bouche : centre, largeur, hauteur ouverte, inclinaison, état de l'image d'origine, zone à effacer (rx, ry)
MOUTH = {
  5:  dict(c=(396,729), w=58, h=32, a=-19, orig='open',   er=(38,23)),
  6:  dict(c=(449,727), w=42, h=26, a=-4,  orig='closed', er=(26,12)),
  8:  dict(c=(401,661), w=58, h=28, a=2,   orig='open',   er=(38,19)),
  9:  dict(c=(407,658), w=66, h=40, a=-3,  orig='closed', er=(52,29)),
  12: dict(c=(421,816), w=40, h=19, a=-4,  orig='closed', er=(27,9)),
  13: dict(c=(457,650), w=54, h=30, a=-7,  orig='open',   er=(35,22)),
  17: dict(c=(385,708), w=48, h=22, a=0,   orig='open',   er=(31,17)),
  18: dict(c=(389,800), w=80, h=34, a=-6,  orig='closed', er=(52,15)),
  20: dict(c=(383,809), w=26, h=14, a=0,   orig='closed', er=(17,7)),
}
EYES = {   # centre x, y, rayon x, rayon y
  2:[(506,792,5,7),(538,792,5,7)], 6:[(407,686,18,11),(469,684,19,11)],
  8:[(365,595,11,14),(452,597,11,14)], 9:[(372,598,22,14),(442,598,22,14)],
  13:[(423,600,8,11),(481,600,8,11)], 16:[(382,638,10,20),(481,641,11,21)], 17:[(338,638,11,15),(430,638,11,15)],
  18:[(314,701,13,18),(436,695,14,18)], 20:[(363,784,5,7),(401,783,5,7)],
}

# ---------- durées ----------
def speech_len(n):
    w = VOIX[n]['words']; return w[-1][0] + w[-1][1] + 0.12
LEAD = {n: 0.18 for n in SRC}; LEAD.update({1: 0.45, 3: 0.35})
TAIL = {n: 0.30 for n in SRC}; TAIL.update({4: 0.6, 7: 0.55, 11: 0.5, 16: 0.45, 19: 0.6, 20: 0.7, 21: 1.0})
DUR = {n: round((LEAD[n] + speech_len(n) + TAIL[n]) * FPS) / FPS for n in SRC}
START = {}; _t = 0
for n in sorted(SRC): START[n] = _t; _t += DUR[n]
TOTAL = _t

# ---------- polices ----------
def font(style, size):
    p = subprocess.run(['fc-match', '-f', '%{file}|%{index}', f'Inter:style={style}'], capture_output=True, text=True).stdout
    f, i = p.split('|')
    ft = ImageFont.truetype(f, size, index=int(i) & 0xffff)
    try: ft.set_variation_by_name(style)
    except Exception: pass
    return ft

# ---------- retouches ----------
def inpaint(arr, cx, cy, rx, ry, ang=0):
    """Efface une ellipse en prolongeant la couleur des bords (à-plats de dessin animé)."""
    R = int(max(rx, ry) + 6)
    x0, y0 = int(cx - R), int(cy - R)
    sub = arr[y0:y0+2*R, x0:x0+2*R].astype(np.float32)
    yy, xx = np.mgrid[0:sub.shape[0], 0:sub.shape[1]].astype(np.float32)
    xx -= cx - x0; yy -= cy - y0
    a = math.radians(ang)
    u = xx*math.cos(a) + yy*math.sin(a); v = -xx*math.sin(a) + yy*math.cos(a)
    m = (u/rx)**2 + (v/ry)**2 <= 1
    ring = ((u/(rx+4))**2 + (v/(ry+4))**2 <= 1) & ~m
    ref = np.median(sub[ring], axis=0)
    out = sub.copy(); out[m] = ref
    # les traits sombres du pourtour ne doivent pas baver dans la zone effacée
    lum = out.sum(axis=2); bad = (lum < ref.sum() - 70) & ~m
    out[bad] = ref
    for _ in range(500):
        avg = (np.roll(out,1,0) + np.roll(out,-1,0) + np.roll(out,1,1) + np.roll(out,-1,1)) / 4
        out[m] = avg[m]
    out[bad] = sub[bad]
    arr[y0:y0+2*R, x0:x0+2*R] = np.clip(out, 0, 255).astype(np.uint8)

def bez(p0, p1, p2, n=30):
    return [((1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0], (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]) for t in (i/n for i in range(n+1))]

def mouth_layer(w, h, ang, state):
    """Bouche dessinée, suréchantillonnée x4."""
    S = 4; wp, hp = w*K*S, h*K*S
    side = int(max(wp, hp*2) * 1.7)
    im = Image.new('RGBA', (side, side), (0,0,0,0)); d = ImageDraw.Draw(im)
    c = side/2; lw = int(3.3*K*S)
    def stroke(pts):
        d.line(pts, fill=INK+(255,), width=lw, joint='curve')
        for p in (pts[0], pts[-1]): d.ellipse((p[0]-lw/2, p[1]-lw/2, p[0]+lw/2, p[1]+lw/2), fill=INK+(255,))
    if state == 'closed':
        stroke(bez((c-wp*0.42, c-hp*0.08), (c, c+hp*0.30), (c+wp*0.42, c-hp*0.08)))
    else:
        if state == 'o':
            ww, hh = wp*0.48, hp*0.90
            shape = [(c + ww/2*math.cos(t), c + hh/2*math.sin(t)) for t in np.linspace(0, 2*math.pi, 60)]
        else:
            f = 1.0 if state == 'open' else 0.52
            ww, hh = wp*(1.0 if state == 'open' else 0.9), hp*f
            shape = bez((c-ww/2, c-hh*0.30), (c, c-hh*0.62), (c+ww/2, c-hh*0.30)) + \
                    bez((c+ww/2, c-hh*0.30), (c+ww*0.08, c+hh*1.25), (c-ww/2, c-hh*0.30))
        mask = Image.new('L', im.size, 0); ImageDraw.Draw(mask).polygon(shape, fill=255)
        inner = Image.new('RGBA', im.size, (58,34,27,255)); di = ImageDraw.Draw(inner)
        if state != 'o':
            di.rectangle((0, 0, side, c - hh*0.22), fill=(251,247,236,255))
            di.ellipse((c-ww*0.26, c+hh*0.20, c+ww*0.30, c+hh*0.80), fill=(186,122,103,255))
        else:
            di.ellipse((c-ww*0.3, c+hh*0.12, c+ww*0.3, c+hh*0.7), fill=(160,100,84,255))
        im.paste(inner, (0,0), mask)
        stroke(shape + shape[:2])
    im = im.rotate(-ang, resample=Image.BICUBIC, center=(c, c))
    return im.resize((side//S, side//S), Image.LANCZOS)

def lid_layer(rx, ry):
    S = 4; w, h = int(rx*2.6*K*S), int(ry*2.4*K*S)
    im = Image.new('RGBA', (w, h), (0,0,0,0)); d = ImageDraw.Draw(im)
    lw = int(3.2*K*S); pts = bez((w/2-rx*K*S, h/2), (w/2, h/2+ry*K*S*0.75), (w/2+rx*K*S, h/2))
    d.line(pts, fill=INK+(255,), width=lw, joint='curve')
    for p in (pts[0], pts[-1]): d.ellipse((p[0]-lw/2, p[1]-lw/2, p[0]+lw/2, p[1]+lw/2), fill=INK+(255,))
    return im.resize((w//S, h//S), Image.LANCZOS)

def paste_c(img, layer, cx, cy):
    img.paste(layer, (int(round(cx - layer.width/2)), int(round(cy - layer.height/2))), layer)

def warp(arr, cx, cy, rx, ry, dx=0.0, dy=0.0, ang=0.0, pivot=None):
    """Déformation locale douce (hochement de tête, geste de la main, sourcils...). Coordonnées source."""
    cx, cy, rx, ry, dx, dy = cx*K, cy*K, rx*K, ry*K, dx*K, dy*K
    x0, x1 = max(0, int(cx-rx)), min(arr.shape[1], int(cx+rx))
    y0, y1 = max(0, int(cy-ry)), min(arr.shape[0], int(cy+ry))
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    r2 = ((xx-cx)/rx)**2 + ((yy-cy)/ry)**2
    w = np.clip((1 - r2) / 0.65, 0, 1); w = w*w*(3-2*w)
    sx, sy = xx - w*dx, yy - w*dy
    if ang:
        px, py = (pivot[0]*K, pivot[1]*K) if pivot else (cx, cy)
        a = -np.radians(ang)*w; ca, sa = np.cos(a), np.sin(a)
        ux, uy = sx-px, sy-py
        sx, sy = px + ux*ca - uy*sa, py + ux*sa + uy*ca
    sx = np.clip(sx, 0, arr.shape[1]-1.001); sy = np.clip(sy, 0, arr.shape[0]-1.001)
    ix, iy = sx.astype(np.int32), sy.astype(np.int32)
    fx, fy = (sx-ix)[...,None], (sy-iy)[...,None]
    res = (arr[iy,ix]*(1-fx)*(1-fy) + arr[iy,ix+1]*fx*(1-fy) + arr[iy+1,ix]*(1-fx)*fy + arr[iy+1,ix+1]*fx*fy)
    arr[y0:y1, x0:x1] = res.astype(np.uint8)

# ---------- synchro labiale ----------
def levels(n):
    with wave.open(f'voix/{n:02d}.wav') as f:
        a = np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(np.float32)
    step = f.getframerate() // FPS
    e = np.array([np.sqrt(np.mean(a[i:i+step]**2)) for i in range(0, len(a)-step, step)])
    return e / (np.percentile(e, 95) + 1e-6)

def mouth_states(n):
    lv = levels(n); lead = int(LEAD[n]*FPS); total = int(round(DUR[n]*FPS))
    words = VOIX[n]['words']; out = ['rest']*total
    for f in range(total):
        i = f - lead
        if i < 0 or i >= len(lv): continue
        j = (i//2)*2; v = max(lv[j:j+2]) if j < len(lv) else 0     # animation "sur 2 images"
        t = j/FPS
        word = next((w for w in words if w[0]-0.03 <= t <= w[0]+w[1]+0.03), None)
        if word is None or v < 0.12: s = 'closed'
        elif v < 0.42: s = 'half'
        else:
            frac = (t - word[0]) / max(word[1], 0.05)
            s = 'o' if any(c in word[2].lower() for c in 'ouô') and 0.25 < frac < 0.6 else 'open'
        out[f] = s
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

def subtitle(text, who):
    ft, fl = font('SemiBold', 54), font('SemiBold', 32)
    lines = wrap(text, ft, 900)
    lh = 70; bw = int(max(ft.getlength(l) for l in lines)) + 64; bh = lh*len(lines) + 34
    im = Image.new('RGBA', (W, bh+56), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle(((W-bw)//2, 52, (W+bw)//2, 52+bh), radius=20, fill=(12,18,14,200))
    for i, l in enumerate(lines): d.text((W/2, 52+17+lh*i+lh/2), l, font=ft, fill=WHITE, anchor='mm')
    lab = 'Léa (pensée)' if who == 'pensee' else who
    p = pill(lab, fl, (18,48,31), YELLOW+(255,) if who != 'pensee' else (207,232,214,255), 18, 6, 10)
    im.alpha_composite(p, ((W-p.width)//2, 0))
    return im

def chunks(n):
    v = VOIX[n]; words = v['words']; subs = v['subs']; res = []; idx = 0
    for k, s in enumerate(subs):
        if k:
            first = s.replace('-', ' ').split()[0].strip('.,?!…').lower()
            idx = next(i for i in range(idx+1, len(words)) if words[i][2].lower().startswith(first[:3]))
        res.append([LEAD[n] + (words[idx][0] if k else 0) - 0.05, s])
    return [(t, res[i+1][0] if i+1 < len(res) else DUR[n], s) for i, (t, s) in enumerate(res)]

# ---------- outils d'animation ----------
ease = lambda x: (lambda t: t*t*(3-2*t))(min(1, max(0, x)))
def pop(t, t0, d=0.28):
    if t < t0: return 0
    x = (t-t0)/d
    return 1 + 0.25*math.sin(min(x,1)*math.pi) if x < 1 else 1

def camera(n, t):
    """(zoom, cx, cy) en coordonnées source."""
    d = DUR[n]; p = ease(t/d); lin = t/d
    def mv(a, b, q=p): return tuple(a[i] + (b[i]-a[i])*q for i in range(3))
    def punch(tp, a, b, c, e):
        return mv(a, b, ease(t/max(tp,0.01))) if t < tp else mv(c, e, ease((t-tp)/max(d-tp,0.01)))
    full = (1.0, 384, 688)
    ws = VOIX[n]['words']; at = lambda i: LEAD[n] + ws[min(i, len(ws)-1)][0]
    if n == 1:  return mv((1.0,384,688), (1.16,420,640), lin)
    if n == 2:  return mv((1.0,384,688), (1.45,470,830))
    if n == 3:  return punch(at(2), full, (1.1,400,720), (1.75,420,800), (1.9,420,805))
    if n == 4:  return mv((1.1,400,690), (1.45,430,690), lin)
    if n == 5:  return punch(at(3), (1.0,384,688), (1.12,390,700), (1.7,385,700), (1.8,385,700))
    if n == 6:  return punch(LEAD[n]+0.55, (1.2,420,740), (1.25,420,740), (2.0,440,700), (2.1,440,700))
    if n == 7:  return mv((1.15,400,700), (1.55,400,705), lin)
    if n == 8:  return mv((1.05,400,710), (1.4,415,660))
    if n == 9:  return punch(at(1), (1.25,390,700), (1.3,390,700), (2.1,410,635), (2.2,410,635))
    if n == 10: return punch(at(3), (1.0,384,688), (1.15,384,640), (2.0,384,400), (2.35,384,360))
    if n == 11: return mv((1.12,384,720), (1.3,384,730), lin)
    if n == 12: return punch(at(2), (1.2,420,840), (1.25,420,840), (2.0,430,800), (2.1,430,800))
    if n == 13: return mv((1.15,420,740), (1.5,430,680))
    if n == 14: return mv((1.0,384,688), (1.5,520,850), lin)
    if n == 15:
        br = 0.025*math.sin(t*2*math.pi/3.2)
        z = mv((1.0,384,688), (1.4,330,800), p); return (z[0]+br, z[1], z[2])
    if n == 16: return punch(at(5), (1.15,420,720), (1.25,425,690), (1.7,425,660), (1.82,425,660))
    if n == 17: return punch(at(5), (1.1,385,760), (1.2,385,740), (1.9,385,690), (2.05,385,690))
    if n == 18: return mv((1.15,384,760), (1.5,370,730))
    if n == 19: return mv((1.0,384,688), (1.3,400,640), lin)
    if n == 20: return mv((1.0,384,688), (2.3,381,815), ease(t/(d*0.85)))
    return full

def gestures(n, arr, t, speaking):
    """Petits mouvements : tête, mains, sourcils, respiration."""
    s = math.sin; tau = 2*math.pi
    nod = lambda cx, cy, r, amp=1.0: warp(arr, cx, cy, r*1.5, r*1.5, dy=amp*2.6*s(t*tau*1.6), ang=amp*1.3*s(t*tau*0.8), pivot=(cx, cy+r)) if speaking else None
    emph = max(0, s(min(1, max(0, (t-LEAD[n])/0.45))*math.pi))       # sourcils au premier mot
    brow = lambda pts, amp: [warp(arr, x, y, 42, 24, dy=-amp*emph) for x, y in pts] if emph > 0.02 else None
    if n == 2:  [warp(arr, x, y, 40, 26, dy=3*s(t*tau*4+x)) for x, y in ((470,872),(515,862))]
    if n == 3:  warp(arr, 420, 790, 260, 260, dx=2.5*s(t*tau*9)*(1 if t > LEAD[n] else 0.3))
    if n == 4:  warp(arr, 440, 668, 90, 80, dy=5*max(0, s(t*tau*1.5))**3, dx=-4*max(0, s(t*tau*1.5))**3)
    if n == 5:  nod(390, 670, 130); brow([(300,625),(410,603)], 7)
    if n == 6:  warp(arr, 300, 740, 80, 95, ang=9*s(t*tau*2.4), pivot=(318,815)); nod(445, 690, 100, 0.7)
    if n == 7:  warp(arr, 400, 720, 330, 380, dy=7*ease(t/DUR[n]))       # la tête retombe
    if n == 8:  nod(420, 620, 140); brow([(352,562),(468,565)], 9); warp(arr, 352, 850, 60, 60, dy=7*max(0, s(t*tau*2.2)))
    if n == 9:  nod(408, 610, 110, 0.9); warp(arr, 258, 735, 60, 75, dy=-9*abs(s(t*tau*1.8)))
    if n == 11: warp(arr, 470, 960, 170, 250, dx=-14*s(min(1, t/DUR[n])*math.pi*1.5), dy=-22*s(min(1, t/DUR[n])*math.pi*1.5))
    if n == 12: nod(430, 765, 110); brow([(405,718),(480,718)], 10)
    if n == 13: nod(455, 610, 110); warp(arr, 308, 684, 85, 100, ang=10*s(t*tau*2.6), pivot=(330,770))
    if n == 14: warp(arr, 572, 900, 130, 290, dy=4*abs(s(t*tau*1.5)), dx=3*s(t*tau*0.75))
    if n == 15: warp(arr, 390, 850, 190, 150, dy=-6*(0.5-0.5*math.cos(t*tau/3.2)))
    if n == 16: brow([(379,600),(480,600)], 8); warp(arr, 425, 650, 220, 230, dy=-5*ease(t/DUR[n]))
    if n == 17: nod(385, 640, 140); warp(arr, 388, 874, 75, 60, dy=4*s(t*tau*1.3)); brow([(322,612),(440,612)], 7)
    if n == 18: warp(arr, 390, 700, 250, 250, dy=9*max(0, s(t*tau*1.1))) ; nod(390, 690, 160, 0.4)
    if n == 20: nod(381, 790, 75, 0.6)

def effects(n, img, t):
    """Motion design léger, dessiné sur l'image (suit la caméra)."""
    ov = Image.new('RGBA', img.size, (0,0,0,0)); d = ImageDraw.Draw(ov); d_ = DUR[n]; tau = 2*math.pi
    k = lambda v: v*K
    def rays(cx, cy, r0, r1, angs, col, w):
        for a in angs:
            a = math.radians(a)
            d.line((k(cx+r0*math.cos(a)), k(cy+r0*math.sin(a)), k(cx+r1*math.cos(a)), k(cy+r1*math.sin(a))), fill=col, width=k(w))
    def zig(cx, cy, ang, ln, col, w):
        a = math.radians(ang); pts = []
        for i in range(5):
            r = ln*i/4; off = 7*(-1)**i
            pts.append((k(cx+r*math.cos(a)-off*math.sin(a)), k(cy+r*math.sin(a)+off*math.cos(a))))
        d.line(pts, fill=col, width=k(w), joint='curve')
    if n == 3 and t > LEAD[n]:
        beat = 0.6 + 0.4*abs(math.sin(t*tau*1.3))
        for a, x, y in ((200,285,700),(228,330,650),(312,560,650),(340,600,710)):
            zig(x, y, a, 55*beat, YELLOW+(235,), 7)
    if n == 4:
        ph = (t*1.5) % 1
        for i in (0, 0.5):
            q = (ph+i) % 1; r = 45 + 120*q
            d.ellipse((k(440-r), k(670-r*0.8), k(440+r), k(670+r*0.8)), outline=YELLOW+(int(230*(1-q)),), width=k(6))
    if n == 6 and t > 0.4:
        q = ease((t-0.4)/1.2); x, y = 500, 640 + 40*q
        d.ellipse((k(x-8), k(y), k(x+8), k(y+17)), fill=(190,225,230,235), outline=INK+(255,), width=k(2))
        d.polygon([(k(x-6), k(y+4)), (k(x), k(y-13)), (k(x+6), k(y+4))], fill=(190,225,230,235))
    if n == 7:
        for i in range(3):
            x = 505 + 30*i; y = 560 - 14*i + 4*math.sin(t*3+i)
            a = int(200*ease((t-0.3-0.25*i)/0.4))
            d.ellipse((k(x-7-i*2), k(y-7-i*2), k(x+7+i*2), k(y+7+i*2)), fill=(207,232,214,a))
    if n == 10:       # l'horloge file
        cx, cy, r = 384, 322, 56
        face = img.getpixel((k(cx-36), k(cy+24)))
        d.ellipse((k(cx-r+2), k(cy-r+2), k(cx+r-2), k(cy+r-2)), fill=face[:3]+(255,))
        q = ease((t-0.7)/(d_-1.1))
        def hand(deg, L, w):
            a = math.radians(deg)
            d.line((k(cx), k(cy), k(cx+L*math.sin(a)), k(cy-L*math.cos(a))), fill=(34,58,42,255), width=k(w))
        hand(70 + 50*q, 28, 5); hand(120 + 600*q, 44, 4)
        d.ellipse((k(cx-5), k(cy-5), k(cx+5), k(cy+5)), fill=(34,58,42,255))
        for i in range(2):
            q2 = (t*1.0 + i*0.5) % 1; rr = r + 10 + 40*q2
            d.ellipse((k(cx-rr), k(cy-rr), k(cx+rr), k(cy+rr)), outline=YELLOW+(int(220*(1-q2)),), width=k(4))
    if n == 11:
        for i, (x, y, r) in enumerate(((148,665,95),(292,690,80),(448,735,85),(590,585,110))):
            t0 = 0.35 + i*0.8
            if t > t0:
                q = min(1, (t-t0)/0.5)
                rr = r*(0.6+0.4*ease(q))
                d.ellipse((k(x-rr), k(y-rr), k(x+rr), k(y+rr)), outline=YELLOW+(int(255*(1-0.65*q)),), width=k(6))
                rays(x, y, rr+8, rr+28, range(-150, -29, 40), YELLOW+(int(255*(1-q)),), 6)
    if n == 16 and t > LEAD[n] + VOIX[n]['words'][5][0]:
        t0 = LEAD[n] + VOIX[n]['words'][5][0]; q = ease((t-t0)/0.35)
        rays(425, 640, 205+20*q, 205+55*q, range(-160, -19, 28), YELLOW+(245,), 8)
    if n == 18:
        pass
    if n == 19:
        rnd = random.Random(7)
        for i in range(34):
            x = rnd.uniform(40, 730); y = (rnd.uniform(200, 1200) - t*rnd.uniform(30, 80)) % 1376
            r = rnd.uniform(2.5, 7); a = int(rnd.uniform(90, 200)*(0.6+0.4*math.sin(t*3+i)))
            d.ellipse((k(x-r), k(y-r), k(x+r), k(y+r)), fill=(255,232,160,a))
    if n == 15:
        rnd = random.Random(3)
        for i in range(45):
            x = rnd.uniform(60, 620) + 12*math.sin(t*0.8+i); y = (rnd.uniform(200, 1100) + t*rnd.uniform(6, 20)) % 1376
            r = rnd.uniform(1.5, 3.5)
            d.ellipse((k(x-r), k(y-r), k(x+r), k(y+r)), fill=(255,245,215,int(rnd.uniform(90,190))))
    if n == 20:
        rnd = random.Random(11)
        for i in range(16):
            x = rnd.uniform(0, 768) + 40*math.sin(t*1.4+i); y = (rnd.uniform(-300, 900) + t*rnd.uniform(90, 170)) % 1500 - 60
            a = t*rnd.uniform(1, 3) + i; r = rnd.uniform(9, 16)
            pts = [(k(x+r*math.cos(a)), k(y+r*math.sin(a))), (k(x+r*0.45*math.cos(a+1.57)), k(y+r*0.45*math.sin(a+1.57))),
                   (k(x-r*math.cos(a)), k(y-r*math.sin(a))), (k(x-r*0.45*math.cos(a+1.57)), k(y-r*0.45*math.sin(a+1.57)))]
            d.polygon(pts, fill=(218,160,56,230))
    img.paste(ov, (0,0), ov)

def radial():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx-W/2)/(W*0.72))**2 + ((yy-H/2)/(H*0.66))**2)
    return np.clip((r-0.45)/0.65, 0, 1)[..., None]
RAD = None

def grade(n, fr, t):
    """Ambiance d'écran : assombrissement, désaturation, halo."""
    global RAD
    if RAD is None: RAD = radial()
    vig, col, desat = 0.12, np.array([10,22,16], np.float32), 0.0
    if n in (3, 4):
        beat = max(0, math.sin(t*2*math.pi*1.4))**4
        vig, desat = 0.45 + 0.35*beat, 0.30
    if n == 7: vig, desat = 0.35 + 0.35*ease(t/DUR[n]), 0.25*ease(t/DUR[n])
    if n == 10: vig = 0.35
    if n == 12: vig = 0.22
    if n == 14: vig, desat = 0.55, 0.20
    if n == 19: vig, col = 0.35, np.array([255,214,130], np.float32)
    a = fr.astype(np.float32)
    if desat:
        g = (a @ np.array([0.299,0.587,0.114], np.float32))[..., None]
        a = a + (g - a)*desat
    a = a + (col - a)*RAD*vig
    return np.clip(a, 0, 255).astype(np.uint8)

# ---------- rendu d'un plan ----------
def render(n):
    total = int(round(DUR[n]*FPS))
    src = Image.open(f'{PLANS_DIR}/{SRC[n]}.jpg').convert('RGB')
    base = np.array(src.resize((src.width*K, src.height*K), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2)))
    mouth = MOUTH.get(n); states = mouth_states(n) if mouth else None
    erased, mlay = None, {}
    if mouth:
        erased = base.copy()
        (cx, cy), (rx, ry) = mouth['c'], mouth['er']
        inpaint(erased, cx*K, cy*K, rx*K, ry*K, mouth['a'])
        mlay = {s: mouth_layer(mouth['w'], mouth['h'], mouth['a'], s) for s in ('closed','half','open','o')}
    eyes = EYES.get(n, []); noeye, lids = None, []
    if eyes:
        noeye = base.copy()
        for x, y, rx, ry in eyes: inpaint(noeye, x*K, y*K, (rx+3)*K, (ry+3)*K)
        lids = [lid_layer(rx, ry) for x, y, rx, ry in eyes]
    rnd = random.Random(n); blinks = []; tb = rnd.uniform(0.5, 1.1)
    while tb < DUR[n]: blinks.append(tb); tb += rnd.uniform(2.0, 3.2)
    subs = [(a, b, subtitle(s, VOIX[n]['who'])) for a, b, s in chunks(n)]
    tag = None
    if n in TAG:
        see = TAG[n] == 'see'
        tag = pill("Ce qu'ils voient" if see else 'Ce que je vis', font('Bold', 36), (18,48,31) if see else CREAM,
                   YELLOW+(255,) if see else (18,48,31,235), 30, 14)

    enc = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
                            '-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p',f'seg/{n:02d}.mp4'], stdin=subprocess.PIPE)
    for f in range(total):
        t = f/FPS
        if n == 21:
            enc.stdin.write(np.asarray(end_card(t)).tobytes()); continue
        st = states[f] if states else None
        arr = base.copy()
        # bouche
        if mouth and st != 'rest':
            keep = (mouth['orig'] == 'open' and st == 'open') or (mouth['orig'] == 'closed' and st == 'closed')
            if not keep:
                (cx, cy), (rx, ry) = mouth['c'], mouth['er']
                R = (max(rx, ry)+6)*K
                arr[cy*K-R:cy*K+R, cx*K-R:cx*K+R] = erased[cy*K-R:cy*K+R, cx*K-R:cx*K+R]
                im = Image.fromarray(arr); paste_c(im, mlay[st], cx*K, cy*K + (0 if st == 'closed' else 2*K)); arr = np.array(im)
        # clignement
        if eyes and any(b <= t < b+0.13 for b in blinks):
            for (x, y, rx, ry), lid in zip(eyes, lids):
                R = (max(rx, ry)+9)*K
                arr[y*K-R:y*K+R, x*K-R:x*K+R] = noeye[y*K-R:y*K+R, x*K-R:x*K+R]
                im = Image.fromarray(arr); paste_c(im, lid, x*K, (y+2)*K); arr = np.array(im)
        speaking = st not in (None, 'rest', 'closed') or (bool(states) and LEAD[n] < t < DUR[n]-TAIL[n])
        gestures(n, arr, t, speaking)
        img = Image.fromarray(arr)
        effects(n, img, t)
        # caméra
        z, cx, cy = camera(n, t)
        if n == 3 and t > LEAD[n]:
            amp = 9*math.exp(-(t-LEAD[n])*2.2) + 1.6
            cx += amp*math.sin(t*61); cy += amp*math.cos(t*47)
        if n == 4:
            beat = max(0, math.sin(t*2*math.pi*1.4))**6; z *= 1 + 0.045*beat
        cw = 768/z; ch = cw*16/9
        x0 = min(max(cx-cw/2, 0), 768-cw); y0 = min(max(cy-ch/2, 0), 1376-ch)
        fr = img.resize((W, H), Image.BICUBIC, box=(x0*K, y0*K, (x0+cw)*K, (y0+ch)*K))
        fr = Image.fromarray(grade(n, np.asarray(fr), t)).convert('RGBA')
        overlay_text(n, fr, t, subs, tag)
        out = np.asarray(fr.convert('RGB'))
        if n == 1 and t < 0.4: out = (out*(t/0.4)).astype(np.uint8)
        enc.stdin.write(out.tobytes())
    enc.stdin.close(); enc.wait()
    print('plan', n, 'ok', flush=True)

def place(fr, layer, cx, cy, scale=1.0, alpha=1.0):
    if scale <= 0 or alpha <= 0: return
    if scale != 1.0: layer = layer.resize((max(1, int(layer.width*scale)), max(1, int(layer.height*scale))), Image.BICUBIC)
    if alpha < 1:
        layer = layer.copy(); layer.putalpha(layer.getchannel('A').point(lambda v: int(v*alpha)))
    fr.alpha_composite(layer, (int(cx-layer.width/2), int(cy-layer.height/2)))

_cache = {}
def cached(key, make):
    if key not in _cache: _cache[key] = make()
    return _cache[key]

def overlay_text(n, fr, t, subs, tag):
    if tag: place(fr, tag, W/2, 170, alpha=ease(t/0.2))
    if n == 1:
        a = ease((t-0.3)/0.4)
        big = cached('t1', lambda: shadow_text('Mardi, 14 h 12', font('Bold', 100)))
        place(fr, big, W/2, 340 + 30*(1-a), alpha=a)
    def bubble(key, text, x, y, t0, fg=(18,48,31), bg=YELLOW+(255,), size=56):
        if t >= t0: place(fr, cached(key, lambda: pill(text, font('Bold', size), fg, bg, 34, 18)), x, y, scale=pop(t, t0))
    if n == 8:  bubble('p8', 'Pour 16 h', 800, 330, LEAD[n] + VOIX[n]['words'][-3][0])
    if n == 12:
        bubble('q1', '?', 815, 620, 0.35, size=90); bubble('q2', '?', 260, 700, 0.6, size=64)
    if n == 13: bubble('p13', '5 min', 830, 620, LEAD[n])
    if n == 17: bubble('p17', '10 minutes', 850, 250, LEAD[n] + VOIX[n]['words'][4][0])
    if n == 20:
        pass
    for a, b, im in subs:
        if a <= t < b: fr.alpha_composite(im, (0, int(1540 - im.height + 12*(1-ease((t-a)/0.15)))))

def shadow_text(text, ft):
    bb = ft.getbbox(text); asc, desc = ft.getmetrics()
    w, h = bb[2]-bb[0]+60, asc+desc+60
    sh = Image.new('RGBA', (w, h), (0,0,0,0)); ImageDraw.Draw(sh).text((30-bb[0], 34), text, font=ft, fill=(0,0,0,190))
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    d = ImageDraw.Draw(sh); d.text((30-bb[0], 30), text, font=ft, fill=WHITE, stroke_width=3, stroke_fill=(20,30,22))
    return sh

def end_card(t):
    fr = Image.new('RGBA', (W, H), CREAM+(255,))
    d = ImageDraw.Draw(fr); ink = (18,48,31)
    def line(y, text, ft, t0):
        a = ease((t-t0)/0.35)
        if a <= 0: return
        lay = Image.new('RGBA', (W, 120), (0,0,0,0))
        ImageDraw.Draw(lay).text((W/2, 60), text, font=ft, fill=ink+(int(255*a),), anchor='mm')
        fr.alpha_composite(lay, (0, int(y - 60 + 24*(1-a))))
    line(300, 'Douleur au travail :', cached('e1', lambda: font('Bold', 70)), 0.1)
    line(392, 'que faire sur le moment\u00a0?', cached('e1', lambda: font('Bold', 70)), 0.3)
    def disc():
        im = Image.open(f'{PLANS_DIR}/P12.jpg').convert('RGB').crop((40, 340, 728, 1028)).resize((700,700), Image.LANCZOS).convert('RGBA')
        m = Image.new('L', (2800,2800), 0); ImageDraw.Draw(m).ellipse((0,0,2799,2799), fill=255)
        im.putalpha(m.resize((700,700), Image.LANCZOS))
        ring = Image.new('RGBA', (2912,2912), (0,0,0,0)); ImageDraw.Draw(ring).ellipse((0,0,2911,2911), fill=(207,232,214,255))
        ring = ring.resize((728,728), Image.LANCZOS); ring.alpha_composite(im, (14,14)); return ring
    place(fr, cached('disc', disc), W/2, 850, scale=(0.9 + 0.1*ease(t/0.5))*(1+0.015*t/DUR[21]))
    line(1300, 'Le carrousel complet + le kit de poche', cached('e2', lambda: font('Medium', 44)), 1.0)
    if t > 1.6:
        place(fr, cached('cta', lambda: pill('Lien en bio', font('Bold', 52), ink, YELLOW+(255,), 52, 24)), W/2, 1440,
              scale=pop(t, 1.6)*(1 + 0.025*math.sin(t*5)))
    fr = fr.convert('RGB')
    left = DUR[21] - t
    if left < 0.4: fr = Image.fromarray((np.asarray(fr)*max(0, left/0.4)).astype(np.uint8))
    return fr

if __name__ == '__main__':
    os.makedirs('seg', exist_ok=True)
    ids = [int(a) for a in sys.argv[1:]] or sorted(SRC)
    with Pool(4) as pool: pool.map(render, ids, chunksize=1)
    print('total', round(TOTAL, 2), 's')
    if not sys.argv[1:]:
        open('list.txt','w').write('\n'.join(f"file 'seg/{n:02d}.mp4'" for n in sorted(SRC)))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','list.txt','-c','copy','muet.mp4'], check=True)

"""Vocabulaire BD dessiné en code (gratuit) : onomatopées, petits dessins, nuage de pensée, traits de concentration.
Coordonnées en pixels de l'écran (1080×1920). Utilisé par film.py pour la clé `bd` d'un plan."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

INK = (24, 24, 30, 255)
COUL = {'jaune': (255, 214, 10), 'blanc': (255, 255, 255), 'orange': (250, 146, 40), 'bleu': (86, 170, 222),
        'vert': (92, 196, 150), 'creme': (255, 244, 220), 'gris': (176, 182, 194), 'nuit': (38, 44, 70)}
A = 3          # suréchantillonnage des dessins
_memo = {}

def toile(w, h):
    im = Image.new('RGBA', (w*A, h*A), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)

def fin(im): return im.resize((im.width//A, im.height//A), Image.LANCZOS)

def ombre(im, dx=10, dy=12, force=110):
    o = Image.new('RGBA', (im.width+dx*2, im.height+dy*2), (0, 0, 0, 0))
    a = im.getchannel('A').point(lambda v: v*force//255)
    o.paste(Image.new('RGBA', im.size, (0, 0, 0, 255)), (dx+dx//2, dy+dy//2), a)
    o = o.filter(ImageFilter.GaussianBlur(5)); o.alpha_composite(im, (dx, dy)); return o

def poly(d, pts, fill, ep=9):
    pts = [(x*A, y*A) for x, y in pts]
    d.polygon(pts, fill=fill)
    d.line(pts + pts[:2], fill=INK, width=ep*A, joint='curve')

def rect(d, box, fill, ep=9, r=18):
    d.rounded_rectangle([v*A for v in box], radius=r*A, fill=fill, outline=INK, width=ep*A)

def disque(d, x, y, r, fill, ep=9):
    d.ellipse(((x-r)*A, (y-r)*A, (x+r)*A, (y+r)*A), fill=fill, outline=INK if ep else None, width=ep*A)

def trait(d, pts, ep=9, fill=INK):
    d.line([(x*A, y*A) for x, y in pts], fill=fill, width=ep*A, joint='curve')
    for x, y in (pts[0], pts[-1]): d.ellipse(((x-ep/2)*A, (y-ep/2)*A, (x+ep/2)*A, (y+ep/2)*A), fill=fill)

def eclat(w, h, coul, n=14, creux=.72, graine=1):
    """Bulle en étoile (cri, choc)."""
    im, d = toile(w, h); r = random.Random(graine); cx, cy = w/2, h/2; pts = []
    for i in range(n*2):
        k = (1.0 if i % 2 == 0 else creux) * r.uniform(.93, 1.0); a = math.pi*i/n
        pts.append((cx + (w/2-8)*k*math.cos(a), cy + (h/2-8)*k*math.sin(a)))
    poly(d, pts, COUL[coul]+(255,)); return fin(im)

def mot(texte, police, coul='jaune', corps=150, fond=None, angle=-6):
    """Onomatopée : lettres épaisses cernées, qui montent et descendent ; `fond` = couleur d'une étoile derrière."""
    ft = police('ExtraBold', corps); ep = max(8, corps//13)
    larg = [ft.getlength(c) for c in texte]
    W0 = int(sum(larg) + ep*2*len(texte)*.35 + 60); H0 = int(corps*1.7)
    im = Image.new('RGBA', (W0, H0), (0, 0, 0, 0)); x = 30
    for i, (c, l) in enumerate(zip(texte, larg)):
        lay = Image.new('RGBA', (int(l)+ep*4+20, H0), (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((lay.width/2, H0/2), c, font=ft, fill=COUL[coul]+(255,), anchor='mm', stroke_width=ep, stroke_fill=INK)
        lay = lay.rotate((5 if i % 2 else -5), resample=Image.BICUBIC)
        im.alpha_composite(lay, (max(0, int(x - ep*2 - 10)), int((-1)**i*corps*.05) if c.strip() else 0))
        x += l + ep*.7
    if fond:
        b = eclat(int(W0*1.18), int(H0*1.45), fond, n=16, creux=.78, graine=len(texte))
        b.alpha_composite(im, ((b.width-W0)//2, (b.height-H0)//2)); im = b
    return ombre(im.rotate(-angle, resample=Image.BICUBIC, expand=True))

# ---------- petits dessins (chacun dans un carré d'environ 300 px) ----------
def reveil():
    im, d = toile(320, 340)
    for sx in (-1, 1):
        disque(d, 160+sx*88, 80, 46, COUL['orange']+(255,))
        trait(d, [(160+sx*70, 268), (160+sx*104, 318)], 16)
    trait(d, [(160, 58), (160, 26)], 14); disque(d, 160, 24, 16, COUL['gris']+(255,))
    disque(d, 160, 185, 120, COUL['orange']+(255,), 11); disque(d, 160, 185, 90, (255, 255, 255, 255), 7)
    for i in range(12):
        a = math.pi*i/6; trait(d, [(160+68*math.cos(a), 185+68*math.sin(a)), (160+80*math.cos(a), 185+80*math.sin(a))], 7)
    return fin(im)

def aiguilles(img, t, vite=9.0):
    """Aiguilles qui filent sur le réveil (dessinées par image)."""
    im = img.copy(); d = ImageDraw.Draw(im); cx, cy = 160, 185
    for k, L, ep in ((1.0, 64, 11), (.12, 42, 14)):
        a = t*vite*k - math.pi/2
        d.line((cx, cy, cx+L*math.cos(a), cy+L*math.sin(a)), fill=INK, width=ep)
    d.ellipse((cx-11, cy-11, cx+11, cy+11), fill=INK); return im

def calendrier(titre, police, grand='', entoure=True):
    im, d = toile(330, 320)
    rect(d, (20, 45, 310, 300), (255, 255, 255, 255), 10, 26)
    rect(d, (20, 45, 310, 118), COUL['orange']+(255,), 10, 26)
    for x in (92, 238): rect(d, (x-13, 18, x+13, 80), COUL['gris']+(255,), 8, 13)
    im = fin(im); d = ImageDraw.Draw(im)
    corps = 40
    while police('ExtraBold', corps).getlength(titre) > 255: corps -= 2
    d.text((165, 92), titre, font=police('ExtraBold', corps), fill=INK, anchor='mm')
    if grand:
        d.text((165, 208), grand, font=police('ExtraBold', 110), fill=INK, anchor='mm')
    else:
        for j in range(3):
            for i in range(5):
                x, y = 68+i*48, 155+j*46
                d.rounded_rectangle((x-13, y-13, x+13, y+13), 5, fill=(214, 218, 228, 255))
        if entoure:
            d.ellipse((134, 168, 196, 230), outline=COUL['orange'], width=12)
    return im

def train():
    im, d = toile(340, 300)
    rect(d, (60, 30, 280, 240), COUL['bleu']+(255,), 11, 55)
    rect(d, (88, 68, 160, 138), (230, 244, 252, 255), 8, 14); rect(d, (180, 68, 252, 138), (230, 244, 252, 255), 8, 14)
    disque(d, 115, 188, 19, COUL['jaune']+(255,), 7); disque(d, 225, 188, 19, COUL['jaune']+(255,), 7)
    trait(d, [(100, 242), (60, 285)], 13); trait(d, [(240, 242), (280, 285)], 13); trait(d, [(80, 272), (260, 272)], 11)
    return fin(im)

def cadenas():
    im, d = toile(280, 330)
    d.arc([v*A for v in (65, 28, 215, 205)], 180, 360, fill=INK, width=44*A)
    d.arc([v*A for v in (75, 38, 205, 195)], 180, 360, fill=COUL['gris']+(255,), width=23*A)
    for x in (87, 193): trait(d, [(x, 114), (x, 165)], 42); trait(d, [(x, 114), (x, 165)], 22, COUL['gris']+(255,))
    rect(d, (35, 145, 245, 310), COUL['jaune']+(255,), 11, 30)
    disque(d, 140, 210, 22, INK, 0); trait(d, [(140, 215), (140, 262)], 18)
    return fin(im)

def ampoule():
    im, d = toile(340, 340)
    for i in range(8):
        a = math.pi*i/4 + math.pi/8
        trait(d, [(170+118*math.cos(a), 150+118*math.sin(a)), (170+158*math.cos(a), 150+158*math.sin(a))], 14)
    disque(d, 170, 145, 85, COUL['jaune']+(255,), 11)
    rect(d, (128, 212, 212, 285), COUL['gris']+(255,), 10, 16)
    trait(d, [(132, 248), (208, 248)], 8); trait(d, [(148, 140), (170, 178), (192, 140)], 9)
    return fin(im)

def maison():
    im, d = toile(340, 320)
    rect(d, (65, 140, 275, 295), COUL['creme']+(255,), 11, 12)
    poly(d, [(28, 160), (170, 32), (312, 160)], COUL['orange']+(255,), 11)
    rect(d, (105, 178, 235, 252), COUL['bleu']+(255,), 9, 10)
    poly(d, [(78, 256), (262, 256), (284, 282), (56, 282)], COUL['gris']+(255,), 8)
    return fin(im)

def croix():
    im, d = toile(300, 300)
    disque(d, 150, 150, 135, (255, 255, 255, 255), 11)
    poly(d, [(118, 62), (182, 62), (182, 118), (238, 118), (238, 182), (182, 182), (182, 238), (118, 238), (118, 182),
             (62, 182), (62, 118), (118, 118)], COUL['vert']+(255,), 9)
    return fin(im)

def oreille():
    im, d = toile(340, 300)
    disque(d, 110, 150, 82, (255, 214, 180, 255), 11)
    d.arc([v*A for v in (72, 100, 156, 196)], 130, 40, fill=INK, width=10*A); trait(d, [(108, 168), (124, 150), (112, 132)], 9)
    for i, r in enumerate((55, 95, 135)):
        d.arc([v*A for v in (175-r, 150-r, 175+r, 150+r)], -40, 40, fill=INK, width=15*A)
    return fin(im)

def goutte():
    im, d = toile(130, 190)
    poly(d, [(65, 12), (103, 100), (112, 130), (96, 165), (65, 178), (34, 165), (18, 130), (27, 100)], COUL['bleu']+(255,), 9)
    trait(d, [(42, 126), (46, 146), (58, 156)], 9, (255, 255, 255, 255))
    return ombre(fin(im))

def gribouillis():
    """Nuage de soucis."""
    im, d = toile(360, 220)
    pts = [(180 + (38 + 2.3*i % 120)*math.cos(i*.55) + (i-55)*1.1, 110 + (30 + (i*7) % 55)*math.sin(i*.55)) for i in range(110)]
    trait(d, pts, 7); return fin(im)

def etincelle(coul='jaune', t=120):
    im, d = toile(t, t); c = t/2; r = t/2-8
    poly(d, [(c, c-r), (c+r*.25, c-r*.25), (c+r, c), (c+r*.25, c+r*.25), (c, c+r), (c-r*.25, c+r*.25), (c-r, c), (c-r*.25, c-r*.25)], COUL[coul]+(255,), 6)
    return fin(im)

def nuage(w, h, contenu=None):
    """Nuage de pensée ; `contenu` = image posée au centre."""
    im, d = toile(w, h+110)
    boules = [(w*.22, h*.36, h*.27), (w*.42, h*.26, h*.26), (w*.64, h*.27, h*.27), (w*.80, h*.42, h*.26),
              (w*.70, h*.66, h*.28), (w*.46, h*.72, h*.27), (w*.25, h*.64, h*.27), (w*.14, h*.50, h*.20), (w*.50, h*.50, h*.40)]
    for x, y, r in boules: disque(d, x, y, r+9, INK, 0)
    for x, y, r in boules: disque(d, x, y, r, (255, 255, 255, 255), 0)
    for x, y, r in ((w*.36, h+22, 27), (w*.29, h+74, 17)): disque(d, x, y, r, (255, 255, 255, 255), 8)
    im = fin(im)
    if contenu is not None:
        im.alpha_composite(contenu, ((w-contenu.width)//2, int(h*.5 - contenu.height/2)))
    return ombre(im)

def tampon(texte, police, coul='orange', corps=86):
    """Tampon incliné (mot clé qu'on se colle à soi-même)."""
    ft = police('ExtraBold', corps); l = int(ft.getlength(texte))
    im = Image.new('RGBA', (l+80, corps+70), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, l+76, corps+66), 22, fill=(255, 255, 255, 240), outline=COUL[coul], width=11)
    d.text(((l+80)/2, (corps+70)/2), texte, font=ft, fill=COUL[coul], anchor='mm', stroke_width=1, stroke_fill=INK)
    return ombre(im.rotate(9, resample=Image.BICUBIC, expand=True))

def lignes(W, H, fx, fy, graine, force=1.0):
    """Traits de concentration autour d'un point (les yeux)."""
    im = Image.new('RGBA', (W//2, H//2), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = random.Random(graine)
    fx, fy = fx/2, fy/2
    for _ in range(80):
        a = r.uniform(0, math.tau); r0 = r.uniform(270, 390); l = 1400; e = r.uniform(.006, .016)
        d.polygon([(fx + r0*math.cos(a), fy + r0*math.sin(a)*1.25),
                   (fx + l*math.cos(a-e), fy + l*math.sin(a-e)*1.25), (fx + l*math.cos(a+e), fy + l*math.sin(a+e)*1.25)],
                  fill=(16, 16, 24, int(170*force)))
    return im.resize((W, H), Image.BILINEAR)

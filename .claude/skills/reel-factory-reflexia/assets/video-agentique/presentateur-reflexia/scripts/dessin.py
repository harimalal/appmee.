"""Finition d'une pose : agrandie 2x, netteté, couleur du polo. Le petit R royal couronné est un calque à part. Même rendu que le modèle validé.
dessiner(images, couleur, dossier) -> images 1792x2400 (un seul navigateur pour tout le lot)."""
import base64, json, os, subprocess, tempfile
import cv2, numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

POLICE = os.path.join(os.path.dirname(__file__), '..', 'assets', 'police', 'cinzel-decorative-latin-700-normal.woff2')
F = TTFont(POLICE); GS = F.getGlyphSet(); G = GS[F.getBestCmap()[ord('R')]]
PLUME = SVGPathPen(GS); G.draw(PLUME)
OR, TRAIT = '#e2bd6c', '#140d05'
# couleurs unies foncées (teinte, saturation, valeur), une par vidéo ; None = marine d'origine
COULEURS = {'marine': None, 'noir': (.62, .12, .17), 'bordeaux': (.975, .72, .30), 'vert': (.40, .55, .27), 'anthracite': (.60, .08, .30)}

def blason(cx, cy, h=190):
    k = h / F['OS/2'].sCapHeight; w = G.width * k
    r = (f'<g transform="translate({cx-w/2:.0f},{cy+h:.0f}) scale({k:.4f},{-k:.4f})"><path d="{PLUME.getCommands()}" '
         f'fill="{OR}" stroke="{TRAIT}" stroke-width="{9/k:.0f}" paint-order="stroke"/></g>')
    c = (f'<g fill="{OR}" stroke="{TRAIT}" stroke-width="7" stroke-linejoin="round" transform="translate({cx},{cy-22})">'
         '<path d="M-70,0 L-84,-72 L-38,-38 L0,-94 L38,-38 L84,-72 L70,0 Z"/><rect x="-70" y="0" width="140" height="18" rx="6"/>'
         '<circle cx="-84" cy="-78" r="10"/><circle cx="0" cy="-102" r="11"/><circle cx="84" cy="-78" r="10"/></g>')
    return c + r

def _uri(a):
    return 'data:image/png;base64,' + base64.b64encode(cv2.imencode('.png', a)[1].tobytes()).decode()

def _colorer(im, couleur):
    if not couleur:
        return im
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    polo = ((hsv[..., 0] >= 98) & (hsv[..., 0] <= 128) & (hsv[..., 1] >= 70) & (hsv[..., 2] >= 25)).astype(np.uint8) * 255
    polo = cv2.GaussianBlur(cv2.morphologyEx(polo, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), (0, 0), .8)
    h, s, v = couleur; t = hsv.astype(np.float32)
    t[..., 0] = h * 180; t[..., 1] = s * 255; t[..., 2] = np.clip(t[..., 2] * v / .36, 0, 255)
    n = cv2.cvtColor(t.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32); a = (polo / 255.)[..., None]
    return (n * a + im * (1 - a)).astype(np.uint8)

def logo_fixe(dossier, taille, cx, cy_couronne):
    """calque transparent du logo : milieu de la couronne en (cx, cy_couronne), pixels de l'image finale"""
    W, H = taille; k = .2267; cy = cy_couronne + 60 * k
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><g transform="translate({cx},{cy}) scale({k}) translate(-1800,-2420)">{blason(1800, 2420)}</g></svg>')
    h = os.path.join(dossier, 'logo.html'); d = os.path.join(dossier, 'logo.png')
    open(h, 'w').write('<style>*{margin:0}svg{display:block}</style>' + svg)
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:%d,height:%d},deviceScaleFactor:2});"
          "await p.goto('file://%s');await p.screenshot({path:'%s',omitBackground:true});await b.close()})()") % (W, H, h, d)
    subprocess.run(['node', '-e', js], check=True, timeout=60)
    im = cv2.imread(d, cv2.IMREAD_UNCHANGED).astype(np.float32); im[..., :3] *= im[..., 3:] / 255      # alpha prémultiplié
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)

def dessiner(images, couleur, dossier):
    pages, sorties, taille = [], [], None
    for i, src in enumerate(images):
        im = cv2.resize(src, None, fx=2, fy=2, interpolation=cv2.INTER_LANCZOS4)
        im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.4), -.35, 0)
        H, W = im.shape[:2]; taille = (W, H)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><image href="{_uri(_colorer(im, COULEURS[couleur]))}" width="{W}" height="{H}"/>'
               '</svg>')   # le logo est posé image par image : voir logo_fixe
        s = os.path.join(dossier, f'p{i}.svg'); d = os.path.join(dossier, f'p{i}.png')
        open(s, 'w').write(svg); pages.append([s, d]); sorties.append(d)
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:%d,height:%d}});"
          "for(const [s,d] of %s){await p.goto('file://'+s);await p.screenshot({path:d})}await b.close()})()") % (*taille, json.dumps(pages))
    subprocess.run(['node', '-e', js], check=True, timeout=110)
    return [cv2.imread(d) for d in sorties]

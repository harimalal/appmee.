#!/usr/bin/env python3
"""Présentateur Reflex IA incrusté dans le tiers bas d'une vidéo, bouche calée sur la voix (modèle validé par Hari le 28/12/2026).

  python3 presentateur.py travail.json sortie.mp4                 vidéo complète
  python3 presentateur.py travail.json dossier --images 1 3 5.5   images de contrôle
Format de travail.json : voir SKILL.md. Aucun appel payant : tout est calculé ici."""
import atexit, cv2, numpy as np, re, sys, os, subprocess, wave, json, random, tempfile
sys.dont_write_bytecode = True
from PIL import Image, ImageDraw, ImageFont
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from dessin import dessiner, logo_fixe, COULEURS
ASSETS = os.path.join(ICI, '..', 'assets')
FPS = 30; W, H = 1080, 1920; IW, IH = 896, 1200
JOB = json.load(open(sys.argv[1], encoding='utf-8')); BASE_JOB = os.path.dirname(os.path.abspath(sys.argv[1]))
TMP = tempfile.mkdtemp(prefix='presentateur-')
def chemin(p): return p if os.path.isabs(p) else os.path.join(BASE_JOB, p)
def lire(f):
    im = cv2.imread(os.path.join(ASSETS, f)); assert im is not None, f
    im = cv2.resize(im, (IW, IH), interpolation=cv2.INTER_AREA)
    if f.startswith('bouches/'): im = np.where(im.max(2, keepdims=True) * 0 + CADRE > 0, im, lire('poses/repos.png')).astype(np.uint8)
    if f == 'bouches/ferme.png': im = cv2.inpaint(im, PLIS_F, 4, cv2.INPAINT_TELEA)
    if f == 'poses/menton.png': return cv2.inpaint(im, PLIS * (MAIN_MENTON[..., 0] == 0), 4, cv2.INPAINT_TELEA)
    return cv2.inpaint(im, PLIS, 4, cv2.INPAINT_TELEA) if f.startswith(('poses/', 'bouches/', 'corps')) else im
# plis du sourire effacés (demande de Hari) : deux traits au-dessus de la barbe et un petit sur la joue ; la bouche remplace toute la moustache, sinon elle se voit en double
PLIS = np.zeros((IH, IW), np.uint8)
for q in ([(405, 423), (391, 432), (379, 444), (372, 456), (371, 468)], [(520, 420), (531, 430), (544, 441), (551, 453), (553, 467)], [(569, 442), (567, 458), (562, 477)]):
    cv2.polylines(PLIS, [np.array(q, np.int32)], False, 255, 9)
PLIS_F = np.zeros((IH, IW), np.uint8)
for q in ([(397, 445), (388, 451), (381, 457), (377, 465), (375, 482)], [(526, 440), (537, 446), (546, 456), (550, 466), (551, 482)]): cv2.polylines(PLIS_F, [np.array(q, np.int32)], False, 255, 6)
CADRE = np.zeros((IH, IW, 1), np.uint8); CADRE[436:561, 373:553] = 1
MAIN_MENTON = np.zeros((IH, IW, 1), np.float32); cv2.fillPoly(MAIN_MENTON, [np.array([(374, 548), (402, 538), (448, 560), (505, 568), (532, 534), (556, 528), (566, 560), (582, 650), (500, 710), (396, 700), (372, 580)], np.int32)], 1.)
def masque(c, r, f):
    m = np.zeros((IH, IW), np.float32); cv2.ellipse(m, c, r, 0, 0, 360, 1, -1); return cv2.GaussianBlur(m, (0, 0), f)[..., None]
def poser(a, b, m): return (b * m + a * (1 - m)).astype(np.uint8)
def doux(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def aller(u): u = min(1, max(0, u)); c = 1.2; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
corps = lire('corps.png'); VISAGE = masque((448, 390), (112, 150), 4)
# pour chaque avant-bras : (coude, main) en pixels de l'image 896x1200
BRAS={'repos':[],'mi':[((822,1015),(420,885))],'index':[((788,1010),(730,470))],'paume':[((90,1030),(550,790))],
      'deux':[((835,1030),(740,550))],'pouce':[((100,1010),(565,805))],'mains':[((90,1010),(265,845)),((820,1010),(585,845))],'jointes':[((65,1010),(455,805)),((830,1010),(455,805))],
      'ouvert':[],'surprise':[((107,1040),(182,560)),((812,1040),(737,540))],'montre':[((746,842),(640,392))],'menton':[],
      'trois':[((776,1010),(758,545))],'croise':[]}
bouches = {b: lire(f'bouches/{b}.png') for b in ('ferme', 'petit', 'grand', 'rond', 'sourire')}
MB = np.zeros((IH, IW), np.float32); cv2.fillPoly(MB, [np.array([(377, 438), (549, 438), (549, 500), (522, 540), (490, 556), (432, 556), (400, 540), (377, 500)], np.int32)], 1.); MB = cv2.GaussianBlur(MB, (0, 0), 2)[..., None]; clos = lire('yeux.png'); MY = np.maximum(masque((396, 350), (46, 30), 4), masque((527, 350), (46, 30), 4))
MARGE = 40; BLANC = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (33, 33))
# ---------- voix (piste parlée seule : c'est elle qui anime la bouche ; elle n'est pas recoupée)
VOIX = chemin(JOB['voix']); wav = os.path.join(TMP, 'voix.wav')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', VOIX, '-vn', '-ac', '1', '-ar', '24000', wav], check=True)
w = wave.open(wav); sr = w.getframerate(); y = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
FOND = JOB.get('fond', '#1e5e63'); VIDEO = not FOND.startswith('#') and FOND.lower().rsplit('.', 1)[-1] in ('mp4', 'mov', 'webm', 'mkv')
def duree(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
T = duree(chemin(FOND)) if VIDEO else len(y) / sr + .5; N = int(T * FPS)
y0 = y; y = np.concatenate([y, np.zeros(max(0, int(T * sr) - len(y) + sr), np.float32)])
pas = 2; rms = []; cen = []
for i in range(0, N, pas):
    z = y[int(i / FPS * sr):int((i + pas) / FPS * sr)]; rms.append(np.sqrt((z ** 2).mean()))
    sp = np.abs(np.fft.rfft(z * np.hanning(len(z)))); cen.append((sp * np.fft.rfftfreq(len(z), 1 / sr)).sum() / (sp.sum() + 1e-9))
ref = np.percentile([r for r in rms if r > 300], 70); seuil = np.percentile([c for r, c in zip(rms, cen) if r > ref * .35], 22)
formes = ['ferme' if r < ref * .14 else 'grand' if r > ref else 'rond' if c <= seuil and r > ref * .35 else 'petit' for r, c in zip(rms, cen)]
for k in range(len(rms)):   # silence prolongé : retour au sourire du modèle
    if all(r < ref * .14 for r in rms[max(0, k - 3):k + 4]): formes[k] = 'sourire'
brut = np.clip(np.interp(np.arange(N), np.arange(len(rms)) * pas, rms) / ref, 0, 1.4)
voix = np.convolve(brut, np.hanning(15) / np.hanning(15).sum(), 'same')
# ---------- partition : une humeur par phrase -> gestes, côté, tête
HUMEURS = {  # gestes possibles (posés, droits, pédagogues), (inclinaison°, rotation px, sourcils px)
    'accroche': (['paume', 'croise', 'index', 'ouvert'], (4.5, 6, 9)), 'etapes': (['index', 'ouvert', 'paume'], (-1, 7, 2)),
    'explication': (['jointes', 'ouvert', 'croise', 'menton', 'paume'], (-4, 0, 2)), 'negation': (['croise', 'jointes', 'ouvert'], (-3, 0, 4)),
    'affirmation': (['paume', 'ouvert', 'croise', 'jointes'], (2, 0, 10)), 'calme': (['repos', 'croise', 'menton', 'jointes'], (0, 4, 0)), 'appel': (['pouce'], (3, 5, 6))}
TENUE = 5.0   # Hari : un changement de bras toutes les 5 à 6 secondes, jamais toutes les 1 à 2 secondes
# les doigts suivent le chiffre du texte : un, deux ou trois
CHIFFRES = [(r'\b(3|3e|trois|troisième)\b', 'trois'), (r'\b(2|2e|deux|deuxième)\b', 'deux'), (r'\b(1re?|1er|première?|premièrement)\b', 'index')]
# visage par geste ou par humeur : (sourcil gauche, sourcil droit, froncement, ouverture des yeux, regard x, regard y)
VISAGES = {'neutre': (0, 0, 0, 1, 0, 0), 'joie': (4, 4, 0, .9, 0, 0), 'surprise': (11, 11, 0, 1.18, 0, 0), 'doute': (10, -2, 1, 1, 0, 0),
           'reflexion': (9, 0, 0, 1, 5, -4), 'serieux': (-2, -2, 8, .93, 0, 0)}
def visage_de(humeur_, geste, texte):
    if geste == 'surprise': return 'surprise'
    if geste == 'menton': return 'reflexion'
    if humeur_ == 'negation': return 'serieux'
    if humeur_ in ('affirmation', 'appel'): return 'joie'
    if texte.rstrip().endswith('?'): return 'doute'
    return {'accroche': 'surprise', 'explication': 'neutre'}.get(humeur_, 'neutre')
def chiffre(texte): return next((g for motif, g in CHIFFRES if re.search(motif, texte, re.I)), None)
def choisir(humeur, texte, servis, dernier, rang):
    """le geste le moins utilisé depuis le début ; la main au menton de préférence sur une question"""
    pool = HUMEURS[humeur][0]
    if '?' in texte and 'menton' in pool and dernier != 'menton': return 'menton'
    return min([g for g in pool if g != dernier] or pool, key=lambda g: (servis.get(g, 0), (pool.index(g) - rang) % len(pool)))
def silences():
    """débuts de phrase devinés (reprise après au moins 0,25 s de silence) si le travail ne les donne pas"""
    d = [0.0]; muet = 0
    for k, r in enumerate(rms):
        if r < ref * .14: muet += 1
        else:
            t = k * pas / FPS
            if muet * pas / FPS >= .25 and t - d[-1] > 1.2: d.append(t)
            muet = 0
    return d
PHR = JOB.get('phrases')
if not PHR:
    d = silences(); ordre = ['accroche', 'etapes', 'explication', 'affirmation']
    PHR = [{'debut': t, 'humeur': 'appel' if k == len(d) - 1 and k else ordre[k % len(ordre)]} for k, t in enumerate(d)]
    print('phrases devinées :', [(round(p['debut'], 2), p['humeur']) for p in PHR])
PLAN = [(0, 'repos')]; CHANGE = 0; SERVIS = {}; COTE = []; HUMEUR = [(0, 0, 0, 0)]
for k, p in enumerate(PHR):
    a = p['debut']; b = PHR[k + 1]['debut'] if k + 1 < len(PHR) else min(T, len(y) / sr)
    h = HUMEURS[p['humeur']][1]
    COTE.append((0 if k == 0 else a, p.get('cote') or 'gd'[(k // 2 + (k > 0)) % 2]))
    HUMEUR.append((a + .1, *h))
    if 'gestes' in p: liste = [(a + dt, g) for g, dt in p['gestes']]
    else:   # on garde le geste tant que TENUE n'est pas écoulée ; seuls un chiffre et l'appel final le changent plus tôt
        liste = []; actuel = PLAN[-1][1]; depuis = -TENUE if k == 0 else CHANGE
        force = 'pouce' if p['humeur'] == 'appel' else chiffre(p.get('texte', ''))
        for t_ in np.arange(a, max(a + .1, b - 1.5), .5):
            if force and t_ == a and force != actuel and t_ - depuis >= 1.5: g = force
            elif p['humeur'] != 'appel' and t_ - depuis >= TENUE: g = choisir(p['humeur'], p.get('texte', ''), SERVIS, actuel, k)
            else: continue
            liste.append((float(t_), g)); actuel = g; depuis = t_; SERVIS[g] = SERVIS.get(g, 0) + 1
    for t_, g in liste:
        if k == 0 and t_ < .12: t_ = .12
        if 'gestes' in p: SERVIS[g] = SERVIS.get(g, 0) + 1
        if g != PLAN[-1][1]: CHANGE = t_
        if g != PLAN[-1][1] and g in ('paume', 'index', 'deux', 'trois', 'pouce', 'menton') and (g != 'paume' or PLAN[-1][1] == 'repos'):
            PLAN.append((t_, 'mi')); t_ += .11
        PLAN.append((t_, g))
def humeur(t):
    k = max(j for j, p in enumerate(HUMEUR) if t >= p[0]); a = HUMEUR[max(0, k - 1)]; b = HUMEUR[k]; e = doux((t - b[0]) / .55)
    return [a[i] + (b[i] - a[i]) * e for i in (1, 2, 3)]
REGARDS = [(0, VISAGES['neutre'])]
for t_ in sorted({t_ for t_, g in PLAN[1:] if g != 'mi'} | {p['debut'] + .12 for p in PHR}):
    q = PHR[max([j for j, p in enumerate(PHR) if t_ >= p['debut'] - .01] or [0])]; g = [g for d_, g in PLAN if d_ <= t_ + .12 and g != 'mi'][-1]
    REGARDS.append((t_, VISAGES[visage_de(q['humeur'], g, q.get('texte', ''))]))
print('gestes :', ' '.join(f'{d_:.1f}s {g}' for d_, g in PLAN if g != 'mi'))
def regard_a(t):
    k = max(j for j, p in enumerate(REGARDS) if t >= p[0]); a = REGARDS[max(0, k - 1)][1]; b = REGARDS[k]; e = doux((t - b[0]) / .25)
    return [a[i] + (b[1][i] - a[i]) * e for i in range(6)]
def cote_a(t): return [c for d_, c in COTE if t >= d_][-1]
def phrase_a(t): return max([j for j, p in enumerate(PHR) if t >= p['debut']] or [0])
hasard = random.Random(7); CLIGNE = [1.9]
while CLIGNE[-1] < T: CLIGNE.append(CLIGNE[-1] + hasard.uniform(5, 8))
# ---------- poses finies (dessin, logo, détourage)
POLO = JOB.get('polo', 'marine'); assert POLO in COULEURS, f'polo : {list(COULEURS)}'
# logo figé (demande de Hari) : couronne à la hauteur du bouton du milieu (y 732), à l'aplomb de la pointe du col ; une main qui passe est devant
LOGO = logo_fixe(TMP, (IW, IH), 572, 732); LOGO_D = logo_fixe(TMP, (IW, IH), 896 - 356, 732)[:, ::-1]
def poser_logo(im, cote):
    c = LOGO if cote == 'g' else LOGO_D; x0 = 500 if cote == 'g' else 284; z = np.s_[700:810, x0:x0 + 140]
    b, g, r = [v.astype(int) for v in cv2.split(im[z])]
    peau = cv2.morphologyEx((((r - b) > 30) & (r > 70)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    peau = cv2.dilate(cv2.morphologyEx(peau, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)), np.ones((11, 11), np.uint8))
    a = c[z][..., 3:] / 255 * (1 - cv2.GaussianBlur(peau.astype(np.float32), (0, 0), .7))[..., None]
    plein = c[z][..., :3] / np.maximum(c[z][..., 3:] / 255, 1e-3)
    im[z] = np.clip(plein * a + im[z] * (1 - a), 0, 255).astype(np.uint8)
def preparer(cles):
    srcs = []
    for nom, cote in cles:
        s = poser(lire(f'poses/{nom}.png'), corps, VISAGE * (1 - MAIN_MENTON) if nom == 'menton' else VISAGE); srcs.append(cv2.flip(s, 1) if cote == 'd' else s)
    finis = dessiner(srcs, POLO, TMP)
    return {k: detourer(k[1], s, cv2.resize(f, (IW, IH), interpolation=cv2.INTER_AREA)) for k, s, f in zip(cles, srcs, finis)}
def detourer(cote, src, im):
    if cote=='d':im=cv2.flip(im,1)       # retournée à la fin, avec le micro
    b,g,r=[v.astype(int) for v in cv2.split(cv2.medianBlur(im,3))]
    fond=(((r-b>55)&(g>115)&(r>170))|((r>195)&(g>145))).astype(np.uint8);_,lab=cv2.connectedComponents(fond,connectivity=4)
    bord=np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]]));bord=bord[bord>0]
    a=(255*(~np.isin(lab,bord))).astype(np.uint8)
    blanc=((np.minimum(np.minimum(r,g),b)>190)|((r-b>55)&(g>115)&(r>170))).astype(np.uint8)
    _,l3,st3,cen3=cv2.connectedComponentsWithStats(blanc,connectivity=4)
    for j in range(1,len(st3)):           # vides enfermés (entre bras et buste, entre doigts) ; dents et yeux sont plus haut
        if st3[j,4]>150 and (cen3[j,1]>640 or cen3[j,0]>640 or cen3[j,0]<290):a[l3==j]=0
    _,l2,st,_=cv2.connectedComponentsWithStats((a>100).astype(np.uint8));a*=(l2==1+np.argmax(st[1:,4])).astype(np.uint8)
    a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)),(0,0),.7)
    return np.dstack([im,a])
CLES = {(p, cote_a(t_ + .001)) for t_, p in PLAN}
# une pose peut durer après un changement de côté : la préparer aussi de l'autre côté
CLES |= {([p for t_, p in PLAN if t_ <= d_][-1], c) for d_, c in COTE}
POSES = preparer(sorted(CLES))
S_ = 640 / 790; OY = 1285 - 165 * S_; OX = {'g': -12, 'd': W - int(IW * S_) + 12}
yy,xx=np.mgrid[0:IH,0:IW].astype(np.float32)
def lisse(v,a,b):u=np.clip((v-a)/(b-a),0,1);return u*u*(3-2*u)
PT=(1-lisse(yy,560,665))*lisse(xx,245,315)*(1-lisse(xx,610,655))
PF=np.exp(-(((xx-461)/92)**4+((yy-405)/128)**4))
PS=np.exp(-(((xx-396)/52)**2+((yy-312)/20)**2))+np.exp(-(((xx-527)/52)**2+((yy-312)/20)**2))
def bosse(cx,cy,rx,ry,p=2):return np.exp(-(np.abs((xx-cx)/rx)**p+np.abs((yy-cy)/ry)**p))
YEUX=((396,351),(525,351))
OEIL=[bosse(x,y,44,24,4) for x,y in YEUX]; PUPILLE=sum(bosse(x,y,15,12,4) for x,y in YEUX)
PSg,PSd=bosse(396,312,52,20),bosse(527,312,52,20); INTERNE=bosse(424,314,26,18)+bosse(498,314,26,18)
def mimique(img,expr):
    """sourcils, ouverture des yeux et direction du regard"""
    sg,sd,fronce,ouv,rx,ry=expr; mx=xx-rx*PUPILLE; my=yy-ry*PUPILLE+sg*PSg+sd*PSd-fronce*INTERNE
    for (cx,cy),w in zip(YEUX,OEIL): my-=(yy-cy)*(1-1/ouv)*w
    controle(mx,my,img[...,3],'visage');return cv2.remap(img,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
def tete(img,incl,tourne,hoche,sourcils):
    a=np.radians(incl)*PT;px,py=461,610
    dx=xx-tourne*PF-tourne*.35*PT;dy=yy-hoche*PT+sourcils*PS-hoche*.6*PF
    mx=px+(dx-px)*np.cos(a)+(dy-py)*np.sin(a);my=py-(dx-px)*np.sin(a)+(dy-py)*np.cos(a)
    controle(mx,my,img[...,3],'tete');return cv2.remap(img,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
MICRO=cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(((lambda c:((c.max(2)-c.min(2)<28)&(c.max(2)<190)).astype(np.uint8))(corps.astype(int))&cv2.fillPoly(np.zeros((IH,IW),np.uint8),[np.array([(0,520),(150,620),(290,660),(290,720),(150,880),(30,840),(0,700)])],1)),cv2.MORPH_OPEN,np.ones((9,9),np.uint8)),np.ones((15,15),np.uint8)).astype(np.float32),(0,0),5)
TETE=cv2.GaussianBlur(cv2.ellipse(np.zeros((IH,IW),np.float32),(461,385),(168,232),0,0,360,1,-1),(0,0),14)   # le bras ne tire jamais la tête
PLIS={}
def controle(mx,my,al,nom):    # < 0 : l'image se replie (doigts ou traits dédoublés) ; on garde de la marge au-dessus de 0,35
    a,b=np.gradient(mx);c,d_=np.gradient(my);det=(b*c-a*d_)[al>128]
    PLIS[nom]=min(PLIS.get(nom,9),float(det.min()))
def plier(img,nom,angles,monte):
    """fait pivoter chaque avant-bras autour de son coude : la peau suit, rien ne se détache ; le micro reste fixe"""
    if not BRAS[nom]:return img
    mx=xx.copy();my=yy.copy();poids=[]
    for (e,h),ang,dy in zip(BRAS[nom],angles,monte):
        px,py=e;vx,vy=h[0]-px,h[1]-py;u=np.clip(((xx-px)*vx+(yy-py)*vy)/(vx*vx+vy*vy),0,1.15)
        ds=np.hypot(xx-px-u*vx,yy-py-u*vy)
        w=(1-lisse(ds,110,340))*lisse(u,.0,.95)*(1-MICRO)
        ang=ang*min(1,200/np.hypot(vx,vy))           # plus le bras est long, moins il pivote
        if nom in ('mains','ouvert','surprise'):ang*=.4             # deux avant-bras proches : ils pivotent peu
        if nom=='jointes':ang=0            # mains jointes : elles montent ensemble, sans pivoter
        w=w*(1-TETE)
        a=np.radians(ang)*w;c,sn=np.cos(a),np.sin(a)
        mx+=(px+(xx-px)*c+(yy-py)*sn)-xx;poids.append((dy,w))
        my+=(py-(xx-px)*sn+(yy-py)*c)-yy
    w=np.maximum.reduce([w for _,w in poids]);my+=np.mean([d for d,_ in poids])*w
    controle(mx,my,img[...,3],nom)
    return cv2.remap(img,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
def perso(i):
    t = i / FPS; cote = cote_a(t); k = max(j for j, p in enumerate(PLAN) if t >= p[0]); t0, nom = PLAN[k]
    base = POSES[(nom, cote)]; im = base[..., :3].copy(); al = base[..., 3]; v = voix[i]   # image dans le sens d'origine, retournée à la fin
    im = poser(im, bouches[formes[min(len(formes) - 1, i // pas)]], MB * (1 - MAIN_MENTON) if nom == 'menton' else MB)
    for c in CLIGNE:
        n = i - int(c * FPS)
        if 0 <= n < 5: im = poser(im, clos, MY * (.55 if n in (0, 4) else 1))
    img = np.dstack([im, al])
    elan = 1 - aller((t - t0) / .34)                 # élan à l'arrivée d'une pose
    signe = [1 if e[0] > IW / 2 else -1 for e, _ in BRAS[nom]]
    angles = [1.1 * np.sin(t * 2.9 + 2.1 * n_) + .5 * np.sin(t * 5.1 + n_) + sg * 1.1 * (.6 - v) for n_, sg in enumerate(signe)]
    monte = [-9 * elan + 4 * v + 3 * np.sin(t * 3.3 + n_) for n_ in range(len(signe))]
    img = plier(img, nom, angles, monte)
    img = mimique(img, regard_a(t))
    incl, tour, sour = humeur(t); j = phrase_a(t); u = t - PHR[j]['debut']; hum = PHR[j]['humeur']
    non = 10 * np.sin(u * 2 * np.pi * 1.7) * np.sin(np.pi * min(1, max(0, u / 1.2))) if hum == 'negation' else 0   # la tête dit non
    oui = 12 * np.sin(np.pi * min(1, max(0, (u - .1) / .45))) if hum in ('appel', 'affirmation') else 0            # hochement
    calme_ = .3 if nom == 'menton' else 1     # la main touche le menton : la tête bouge peu
    img = tete(img, calme_ * .65 * (incl + 1.4 * np.sin(t * 1.7) + .8 * np.sin(t * 2.9 + 1)), calme_ * (.55 * (tour + 5 * np.sin(t * 1.3)) + .75 * non),
               calme_ * (4 * v + 2 * np.sin(t * 2.3) + oui), sour + 3 * v)
    buste = img[..., :3].copy(); poser_logo(buste, cote); img = np.dstack([buste, img[..., 3]])
    img = cv2.copyMakeBorder(img, 0, 0, MARGE, MARGE, cv2.BORDER_CONSTANT)
    al = img[..., 3]; bl = cv2.GaussianBlur(cv2.dilate(al, BLANC), (0, 0), .9); a_ = al.astype(np.float32)[..., None] / 255
    rgb = (img[..., :3] * a_ + np.array((250, 252, 252), np.float32) * (1 - a_)).astype(np.uint8)
    rgba = np.dstack([cv2.cvtColor(rgb, cv2.COLOR_BGR2RGB), bl])
    if cote == 'd': rgba = rgba[:, ::-1]
    return cv2.resize(rgba, (int((IW + 2 * MARGE) * S_), int(IH * S_)), interpolation=cv2.INTER_AREA), cote
# ---------- sous-titres : UNE ligne, fond noir, devant le présentateur ; ils suivent la voix lettre par lettre
STYLE = JOB.get('sous_titres', 'couleur'); assert STYLE in ('couleur', 'aucun'), 'sous_titres : couleur ou aucun (le curseur encadré a été refusé)'
JAUNE = (255, 212, 0)
FST = ImageFont.truetype(os.path.join(ASSETS, 'police', 'work-sans-700.ttf'), 54); Y_ST = 1660; LARGE = 940
parle = np.cumsum(np.repeat([1.0 if r >= ref * .14 else .05 for r in rms], pas)[:N])   # les silences n'avancent presque pas
def en_mots(t):
    """la ponctuation française reste collée à son mot (« demandes : »), jamais seule en début de ligne"""
    return re.sub(r'«\s+', '«\u00a0', re.sub(r'\s+([:;!?»])', '\u00a0\\1', t.strip())).replace('\n', ' ').split(' ')
def couper(phrase):
    """une phrase trop longue est coupée à la virgule la plus proche du milieu, sinon entre deux mots"""
    if FST.getlength(phrase) <= LARGE: return [phrase]
    mots = en_mots(phrase); assert len(mots) > 1, f'mot trop long pour une ligne : {phrase}'
    milieu_ = lambda k: abs(len(' '.join(mots[:k])) - len(phrase) / 2)
    virgules = [k for k in range(1, len(mots)) if mots[k - 1][-1] in ',;:'
                and max(FST.getlength(' '.join(mots[:k])), FST.getlength(' '.join(mots[k:]))) <= LARGE]
    k = min(virgules or range(1, len(mots)), key=milieu_)
    return couper(' '.join(mots[:k])) + couper(' '.join(mots[k:]))
def lignes(texte):
    phrases = ['']
    for mot in en_mots(texte):
        if phrases[-1] and phrases[-1][-1] in '.!?': phrases.append(mot)
        else: phrases[-1] = (phrases[-1] + ' ' + mot).strip()
    return [l for ph in phrases for l in couper(ph)]
ST = []          # (première image, dernière image exclue, ligne)
for k, p in enumerate(PHR if STYLE != 'aucun' else []):
    if not p.get('texte'): continue
    a = int(p['debut'] * FPS); b = int(PHR[k + 1]['debut'] * FPS) if k + 1 < len(PHR) else min(N, int(len(y0) / sr * FPS) + 8)
    ls = lignes(p['texte']); poids = np.cumsum([0] + [len(l) for l in ls]) / sum(len(l) for l in ls)
    avance = (parle[a:b] - parle[a]) / max(1e-9, parle[b - 1] - parle[a])
    bornes = [a + int(np.searchsorted(avance, v)) for v in poids[:-1]] + [b]
    ST += [(bornes[j], bornes[j + 1], l) for j, l in enumerate(ls)]
if STYLE != 'aucun' and not ST: print('attention : aucun « texte » dans les phrases, donc pas de sous-titres')
def sous_titre(img, i):
    for a, b, l in ST:
        if a <= i < b: break
    else: return img
    d = ImageDraw.Draw(img); larg = FST.getlength(l); x = (W - larg) / 2
    d.rounded_rectangle((x - 30, Y_ST - 48, x + larg + 30, Y_ST + 48), 22, fill=(8, 8, 8))
    # la lecture finit un peu avant le changement de ligne, pour voir la dernière lettre
    fait = (parle[i] - parle[a]) / max(1e-9, parle[b - 1] - parle[a]); pos = min(len(l) - 1e-3, fait * 1.08 * len(l))
    d.text((x, Y_ST), l, font=FST, fill=(255, 255, 255), anchor='lm')
    d.text((x, Y_ST), l[:int(pos) + 1], font=FST, fill=JAUNE, anchor='lm')
    return img
def incruster(fond, i):
    t = i / FPS; p, cote = perso(i); arrivee = max(d_ for d_, c in COTE if t >= d_)
    change = [d_ for n, (d_, c) in enumerate(COTE) if n and c != COTE[n - 1][1] and t >= d_]
    gl = (1 - aller((t - (change[-1] if change else 0)) / .3)) * 220
    saut = 9 * np.sin(np.pi * min(1, (t - max(p_ for p_, _ in PLAN if p_ <= t)) / .22))
    q = Image.fromarray(p); fond.paste(q, (OX[cote] - int(MARGE * S_), int(OY + 3 * np.sin(t * 2 * np.pi / 3.4) + gl - saut)), q); return sous_titre(fond, i)
# ---------- fond : couleur, image ou vidéo (ramenée en 1080x1920 ; la dernière image reste si besoin)
def fonds():
    if not VIDEO:
        base = Image.new('RGB', (W, H), FOND) if FOND.startswith('#') else Image.open(chemin(FOND)).convert('RGB').resize((W, H))
        while True: yield base.copy()
    lit = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', chemin(FOND), '-vf', f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}',
                            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    der = None
    atexit.register(lit.kill)          # on n'attend pas la fin de la lecture du fond
    while True:
        o = lit.stdout.read(W * H * 3)
        if len(o) == W * H * 3: der = Image.frombytes('RGB', (W, H), o)
        yield der.copy()
def bilan():
    mauvais = {k: round(v, 2) for k, v in PLIS.items() if v < .35}
    print('déformation : ' + (f'À CORRIGER {mauvais}' if mauvais else 'aucun repli'))
if '--images' in sys.argv:
    voulu = {int(float(t) * FPS): n for n, t in enumerate(sys.argv[sys.argv.index('--images') + 1:])}
    os.makedirs(sys.argv[2], exist_ok=True)
    for i, f in zip(range(max(voulu) + 1), fonds()):
        if i in voulu: incruster(f, i).save(os.path.join(sys.argv[2], f'v{voulu[i]}.png'))
    bilan(); sys.exit()
# son : celui de la vidéo de fond s'il y en a un (« son » : « voix » pour l'ignorer), sinon la voix mise à −14 LUFS
a_fond = VIDEO and JOB.get('son') != 'voix' and subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', chemin(FOND)]).strip()
son = ['-i', chemin(FOND) if a_fond else VOIX, '-map', '0:v', '-map', '1:a'] + (['-c:a', 'copy'] if a_fond else ['-af', 'loudnorm=I=-14:TP=-1:LRA=11,apad', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k'])
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *son,
                       '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-t', f'{N / FPS:.3f}', sys.argv[2]], stdin=subprocess.PIPE)
for i, f in zip(range(N), fonds()): ff.stdin.write(incruster(f, i).tobytes())
ff.stdin.close(); assert ff.wait() == 0, 'ffmpeg'
print(sys.argv[2], round(N / FPS, 2), 's'); bilan()

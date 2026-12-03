#!/usr/bin/env python3
"""Infographies des carrousels rqth (rq-) et reprendre-la-main (rm-). Charte : crème, encre, vert, menthe, jaune. Aucun rose/rouge, aucun dégradé."""
import os
OUT = os.path.join(os.path.dirname(__file__), 'svg')
INK, GREEN, MINT, MINT2, YEL, YEL2, CARD, INK2, INK3 = '#12301F', '#1F7A4F', '#CFE8D6', '#E7EFDC', '#FFD84A', '#FFE35C', '#FFFDF8', '#2E4A3A', '#5C7566'

def svg(w, h, body):
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img">{body}</svg>'

def txt(x, y, s, size=32, weight=800, fill=INK, anchor='middle'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'

def arrow(x1, y, x2):
    return (f'<path d="M{x1} {y} H{x2}" stroke="{INK}" stroke-width="5" stroke-linecap="round" fill="none"/>'
            f'<path d="M{x2-16} {y-14} L{x2} {y} L{x2-16} {y+14}" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')

# ---- rq : ruban en 3 temps (demande -> examen -> décision)
def rq_ruban():
    W, H, cw = 936, 330, 262
    xs = [0, 337, 674]
    b = ''
    for x in xs:
        b += f'<rect x="{x+2}" y="4" width="{cw-4}" height="{H-8}" rx="30" fill="{CARD}" stroke="{INK}" stroke-width="5"/>'
    cx = [x + cw // 2 for x in xs]
    # icône 1 : feuille
    b += f'<circle cx="{cx[0]}" cy="96" r="52" fill="{MINT}" stroke="{INK}" stroke-width="5"/>'
    b += f'<rect x="{cx[0]-23}" y="68" width="46" height="58" rx="8" fill="{CARD}" stroke="{INK}" stroke-width="4"/>'
    b += ''.join(f'<path d="M{cx[0]-12} {y} H{cx[0]+12}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>' for y in (84, 97, 110))
    # icône 2 : loupe
    b += f'<circle cx="{cx[1]}" cy="96" r="52" fill="{YEL2}" stroke="{INK}" stroke-width="5"/>'
    b += f'<circle cx="{cx[1]-6}" cy="90" r="22" fill="{CARD}" stroke="{INK}" stroke-width="5"/>'
    b += f'<path d="M{cx[1]+10} {106} L{cx[1]+30} {126}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
    # icône 3 : coche
    b += f'<circle cx="{cx[2]}" cy="96" r="52" fill="{GREEN}" stroke="{INK}" stroke-width="5"/>'
    b += f'<path d="M{cx[2]-24} {96} L{cx[2]-6} {116} L{cx[2]+26} {76}" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    titres = ['Demande', 'Examen', 'Décision']
    subs = ['Vous la déposez', 'Dossier étudié', 'Au cas par cas']
    for i in range(3):
        b += txt(cx[i], 214, titres[i], 40)
        b += txt(cx[i], 268, subs[i], 32, 600, INK2)
    b += arrow(xs[0] + cw + 8, 165, xs[1] - 8) + arrow(xs[1] + cw + 8, 165, xs[2] - 8)
    return svg(W, H, b)

# ---- rq : bifurcation (votre RQTH -> je la communique / je ne la communique pas)
def rq_choix():
    W, H = 936, 430
    b = ''
    p1 = 'M232 215 C340 215 360 95 500 95'
    p2 = 'M232 215 C340 215 360 335 500 335'
    for p in (p1, p2):
        b += f'<path d="{p}" stroke="{INK}" stroke-width="6" stroke-linecap="round" fill="none"/>'
    b += f'<rect x="2" y="145" width="230" height="140" rx="30" fill="{INK}"/>'
    b += txt(117, 203, 'Votre', 38, 800, '#FAF4E8') + txt(117, 250, 'RQTH', 44, 800, YEL)
    b += f'<rect x="500" y="25" width="434" height="140" rx="30" fill="{MINT}" stroke="{INK}" stroke-width="5"/>'
    b += txt(717, 110, 'Je la communique', 42)
    b += f'<rect x="500" y="265" width="434" height="140" rx="30" fill="{CARD}" stroke="{INK}" stroke-width="5"/>'
    b += txt(717, 322, 'Je ne la communique', 38) + txt(717, 372, 'pas', 38)
    b += f'<rect x="262" y="187" width="170" height="56" rx="28" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'
    b += txt(347, 226, 'au choix', 32, 800)
    return svg(W, H, b)

# ---- rm : escalier des 3 étapes
def rm_escalier():
    W, H = 936, 400
    cols = [(0, 150, MINT, INK), (318, 235, GREEN, '#FFFFFF'), (636, 320, YEL, INK)]
    labels = [('Jauge', "d'énergie"), ('Audit de', 'compétences'), ('Un format', 'qui convient')]
    b = ''
    for i, (x, h, fill, tc) in enumerate(cols):
        y = H - h
        b += f'<rect x="{x+2}" y="{y}" width="296" height="{h-2}" rx="28" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
        b += f'<circle cx="{x+150}" cy="{y}" r="38" fill="{CARD}" stroke="{INK}" stroke-width="5"/>'
        b += txt(x + 150, y + 14, str(i + 1), 42)
        b += txt(x + 150, y + 76, labels[i][0], 36, 800, tc) + txt(x + 150, y + 122, labels[i][1], 36, 800, tc)
    return svg(W, H, b)

# ---- rm : barres d'énergie sur une semaine (exemple illustratif)
def rm_barres():
    W, H = 936, 360
    vals = [120, 170, 210, 90, 160, 60, 110]
    jours = ['L', 'M', 'M', 'J', 'V', 'S', 'D']
    base = 282
    b = ''
    b += f'<path d="M0 {base} H{W}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    for i, v in enumerate(vals):
        x = 3 + i * 140
        fill = YEL if v == max(vals) else (MINT if v == min(vals) else GREEN)
        b += f'<rect x="{x}" y="{base-v}" width="90" height="{v-2}" rx="20" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
        b += txt(x + 45, base + 46, jours[i], 34, 800)
    hi = vals.index(max(vals)); lo = vals.index(min(vals))
    b += f'<rect x="{3+hi*140-5}" y="{base-max(vals)-62}" width="100" height="46" rx="23" fill="{YEL}" stroke="{INK}" stroke-width="4"/>' + txt(3 + hi * 140 + 45, base - max(vals) - 28, 'haut', 30)
    b += f'<rect x="{3+lo*140-5}" y="{base-min(vals)-62}" width="100" height="46" rx="23" fill="{MINT}" stroke="{INK}" stroke-width="4"/>' + txt(3 + lo * 140 + 45, base - min(vals) - 28, 'bas', 30)
    return svg(W, H, b)

for name, fn in [('rq-ruban-dossier', rq_ruban), ('rq-choix-bifurcation', rq_choix), ('rm-escalier', rm_escalier), ('rm-barres-energie', rm_barres)]:
    open(os.path.join(OUT, name + '.svg'), 'w').write(fn())
    print(name)

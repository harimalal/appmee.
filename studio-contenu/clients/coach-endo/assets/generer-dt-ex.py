#!/usr/bin/env python3
"""Infographies des carrousels « dire ou ne pas dire » et « les excuses » (charte : crème, encre, vert, menthe, jaune)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'svg')
INK, GREEN, YEL, MINT, CREAM = '#12301F', '#1F7A4F', '#FFD84A', '#CFE8D6', '#FAF4E8'
T = 'font-family="Bricolage Grotesque,sans-serif" font-weight="800"'
H = 'font-family="Nothing You Could Do,cursive"'

def svg(w, h, body):
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img">{body}</svg>'

def door(cx, top, kind):
    x, y, w, hh = cx - 46, top, 92, 128
    if kind == 'ferme':
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="8" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>'
                f'<rect x="{x+16}" y="{y+16}" width="{w-32}" height="38" rx="4" fill="none" stroke="{INK}" stroke-width="4"/>'
                f'<rect x="{x+16}" y="{y+68}" width="{w-32}" height="40" rx="4" fill="none" stroke="{INK}" stroke-width="4"/>'
                f'<circle cx="{x+w-16}" cy="{y+64}" r="7" fill="{INK}"/>')
    if kind == 'entre':
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="8" fill="{INK}" stroke="{INK}" stroke-width="5"/>'
                f'<polygon points="{x},{y} {x+44},{y+14} {x+44},{y+hh-14} {x},{y+hh}" fill="{CREAM}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
                f'<circle cx="{x+34}" cy="{y+66}" r="5" fill="{INK}"/>')
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="8" fill="{INK}" stroke="{INK}" stroke-width="5"/>'
            f'<polygon points="{x},{y} {x+18},{y+8} {x+18},{y+hh-8} {x},{y+hh}" fill="{CREAM}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<rect x="{x+34}" y="{y+22}" width="36" height="84" rx="6" fill="{YEL}"/>')

def arbre():
    b = f'<rect x="318" y="8" width="300" height="86" rx="43" fill="{INK}"/>'
    b += f'<text x="468" y="66" text-anchor="middle" {T} font-size="42" fill="{CREAM}">Votre santé</text>'
    leaves = [(156, 'Garder', 'pour soi', MINT, INK, 'ferme'), (468, 'Dire', 'l’essentiel', YEL, INK, 'entre'), (780, 'Tout', 'dire', GREEN, CREAM, 'ouvert')]
    for cx, *_ in leaves:
        c = 468 if cx == 468 else cx
        b += f'<path d="M468 94 C468 170 {c} 160 {c} 246" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    for cx, l1, l2, fill, tc, kind in leaves:
        b += f'<rect x="{cx-132}" y="236" width="264" height="316" rx="36" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
        b += door(cx, 262, kind)
        b += f'<text x="{cx}" y="460" text-anchor="middle" {T} font-size="42" fill="{tc}">{l1}</text>'
        b += f'<text x="{cx}" y="510" text-anchor="middle" {T} font-size="42" fill="{tc}">{l2}</text>'
    return svg(936, 560, b)

def carnet():
    b = f'<rect x="150" y="10" width="640" height="470" rx="30" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>'
    for k in range(6):
        y = 52 + k * 72
        b += f'<rect x="126" y="{y}" width="56" height="20" rx="10" fill="{MINT}" stroke="{INK}" stroke-width="4"/>'
    b += f'<text x="232" y="104" {H} font-size="58" fill="{INK}">Ma demande</text>'
    for i in range(3):
        y = 220 + i * 100
        b += f'<circle cx="256" cy="{y-14}" r="30" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'
        b += f'<text x="256" y="{y-1}" text-anchor="middle" {T} font-size="38" fill="{INK}">{i+1}</text>'
        b += f'<path d="M312 {y} C420 {y-8} 560 {y+8} 744 {y}" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>'
    # stylo posé en bas à droite
    b += (f'<g transform="translate(640 470) rotate(-28)"><rect x="0" y="0" width="190" height="30" rx="8" fill="{GREEN}" stroke="{INK}" stroke-width="4"/>'
          f'<polygon points="0,0 -42,15 0,30" fill="{YEL}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
          f'<polygon points="-42,15 -26,8 -26,22" fill="{INK}"/><rect x="150" y="0" width="12" height="30" fill="{YEL}"/></g>')
    return svg(936, 560, b)

def bulles():
    b = f'<text x="290" y="46" text-anchor="middle" {H} font-size="46" fill="{INK}">Ce qu’on dit</text>'
    b += f'<text x="783" y="46" text-anchor="middle" {H} font-size="46" fill="{INK}">Ce qu’on tait</text>'
    rows = ['« Je finis dans l’heure »', '« Ça va passer »', '« Je rattrape ce soir »']
    for i, txt in enumerate(rows):
        y = 84 + i * 170
        b += f'<path d="M30 {y+104} L18 {y+148} L74 {y+112} Z" fill="{YEL}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
        b += f'<rect x="10" y="{y}" width="560" height="116" rx="40" fill="{YEL}" stroke="{INK}" stroke-width="5"/>'
        b += f'<rect x="22" y="{y+104}" width="46" height="8" fill="{YEL}"/>'
        b += f'<text x="290" y="{y+74}" text-anchor="middle" {T} font-size="40" fill="{INK}">{txt}</text>'
        b += f'<circle cx="600" cy="{y+70}" r="7" fill="{INK}"/><circle cx="618" cy="{y+58}" r="10" fill="{MINT}" stroke="{INK}" stroke-width="4"/>'
        b += f'<rect x="648" y="{y}" width="278" height="116" rx="58" fill="{MINT}" stroke="{INK}" stroke-width="5" stroke-dasharray="3 14" stroke-linecap="round"/>'
        for k in range(3):
            b += f'<circle cx="{745+k*44}" cy="{y+58}" r="10" fill="{INK}"/>'
    return svg(936, 590, b)

def cairn():
    b = f'<path d="M20 548 L420 548" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    stones = [(205, 288, 84, 48, GREEN), (215, 392, 128, 62, YEL), (205, 492, 178, 66, MINT)]
    for cx, cy, rx, ry, f in reversed(stones):
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="5"/>'
    b += f'<ellipse cx="200" cy="226" rx="40" ry="26" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>'
    labels = [('La peur', 'du regard', 'Être vue comme moins disponible.', 150, (284, 288)),
              ('La crainte', 'de l’étiquette', 'Ne plus être que « la malade ».', 330, (343, 392)),
              ('L’envie', 'de rester pro', 'La douleur ne passe pas en premier.', 510, (383, 492))]
    for l1, l2, d, ly, (sx, sy) in labels:
        b += f'<path d="M{sx+8} {sy} C{sx+70} {sy} 400 {ly} 440 {ly}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
        b += f'<circle cx="{sx+8}" cy="{sy}" r="7" fill="{INK}"/>'
        b += f'<text x="458" y="{ly-22}" {T} font-size="42" fill="{INK}">{l1}</text>'
        b += f'<text x="458" y="{ly+24}" {T} font-size="42" fill="{INK}">{l2}</text>'
    return svg(936, 590, b)

for name, fn in [('dt-arbre', arbre), ('dt-carnet', carnet), ('ex-bulles', bulles), ('ex-cairn', cairn)]:
    open(os.path.join(OUT, name + '.svg'), 'w').write(fn())
    print(name)

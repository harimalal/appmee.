import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'svg') + '/'
INK, INK2, INK3 = '#12301F', '#2E4A3A', '#5C7566'
ACC, SUN, EDGE = '#1F7A4F', '#FFD84A', '#D1A91A'
BAND, STEP, CARD = '#E7EFDC', '#CFE8D6', '#FFFDF8'


def svg(w, h, body, title):
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img"><title>{title}</title>{body}</svg>'


def t(x, y, s, size=32, w=600, fill=INK2, anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def notebook(cx, cy):
    s = f'<rect x="{cx-26}" y="{cy-34}" width="52" height="68" rx="8" fill="{CARD}" stroke="{INK}" stroke-width="5"/>'
    for k in range(3):
        s += f'<path d="M{cx-12} {cy-14+k*16} h24" stroke="{ACC}" stroke-width="5" stroke-linecap="round"/>'
    return s


def bubbles(cx, cy):
    s = f'<path d="M{cx-38} {cy-30} h56 a10 10 0 0 1 10 10 v24 a10 10 0 0 1 -10 10 h-30 l-14 14 v-14 h-12 a10 10 0 0 1 -10 -10 v-24 a10 10 0 0 1 10 -10z" fill="{CARD}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    s += f'<circle cx="{cx-20}" cy="{cy-6}" r="4.5" fill="{INK}"/><circle cx="{cx}" cy="{cy-6}" r="4.5" fill="{INK}"/><circle cx="{cx+20}" cy="{cy-6}" r="4.5" fill="{INK}"/>'
    return s


def doc(cx, cy):
    s = f'<path d="M{cx-26} {cy-34} h34 l18 18 v50 a8 8 0 0 1 -8 8 h-36 a8 8 0 0 1 -8 -8 v-60 a8 8 0 0 1 8 -8z" fill="{CARD}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    s += f'<path d="M{cx-12} {cy+6} l8 8 l16 -18" fill="none" stroke="{ACC}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return s


def lock(cx, cy, fill=SUN):
    s = f'<path d="M{cx-20} {cy-4} v-14 a20 20 0 0 1 40 0 v14" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    s += f'<rect x="{cx-32}" y="{cy-6}" width="64" height="50" rx="12" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
    s += f'<circle cx="{cx}" cy="{cy+14}" r="6" fill="{INK}"/><path d="M{cx} {cy+16} v14" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    return s


# 1. Frise avant / pendant / après
def frise():
    cols = [(156, 'AVANT', ['Noter vos', 'questions'], notebook, STEP),
            (468, 'PENDANT', ['Parler de', 'votre poste'], bubbles, SUN),
            (780, 'APRÈS', ['Recevoir un', 'avis écrit'], doc, STEP)]
    b = f'<path d="M248 120 H338 M560 120 H650" stroke="{STEP}" stroke-width="12" stroke-dasharray="2 20" stroke-linecap="round" fill="none"/>'
    b += f'<path d="M352 104 l20 16 l-20 16 M664 104 l20 16 l-20 16" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    for cx, head, lines, icon, col in cols:
        edge = EDGE if col == SUN else INK
        b += f'<circle cx="{cx}" cy="120" r="76" fill="{col}" stroke="{edge}" stroke-width="5"/>'
        b += icon(cx, 120)
        b += t(cx, 260, head, 38, 800, INK, 'middle')
        for k, ln in enumerate(lines):
            b += t(cx, 312 + k * 42, ln, 32, 600, INK2, 'middle')
    return svg(936, 410, b, 'Avant, pendant, après la visite')


# 2. Ce qui reste privé / ce qui peut circuler
def secret():
    b = f'<rect x="3" y="3" width="414" height="384" rx="30" fill="{CARD}" stroke="{INK}" stroke-width="5"/>'
    b += f'<rect x="519" y="3" width="414" height="384" rx="30" fill="{BAND}" stroke="{INK}" stroke-width="5"/>'
    b += f'<path d="M468 30 V360" stroke="{STEP}" stroke-width="10" stroke-dasharray="2 18" stroke-linecap="round"/>'
    b += lock(100, 66) + t(168, 96, 'Reste privé', 40, 800, INK)
    for k, s in enumerate(['Le diagnostic', 'Les soins', 'Votre histoire']):
        y = 200 + k * 68
        b += f'<circle cx="52" cy="{y-11}" r="9" fill="{SUN}" stroke="{EDGE}" stroke-width="3"/>' + t(80, y, s, 34, 600, INK2)
    b += doc(600, 76) + t(660, 96, 'Peut circuler', 40, 800, INK)
    for k, s in enumerate(['Un avis écrit', 'Le poste', 'Des aménagements']):
        y = 200 + k * 68
        b += f'<circle cx="568" cy="{y-11}" r="9" fill="{ACC}"/>' + t(596, y, s, 34, 600, INK2)
    return svg(936, 390, b, 'Ce qui reste privé et ce qui peut circuler')


for name, content in {'mt-frise-visite.svg': frise(), 'mt-secret.svg': secret()}.items():
    open(OUT + name, 'w', encoding='utf-8').write(content)

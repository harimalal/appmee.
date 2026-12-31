import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'svg') + '/'
INK, INK2, INK3 = '#12301F', '#2E4A3A', '#5C7566'
ACC, SUN, EDGE = '#1F7A4F', '#FFD84A', '#D1A91A'
BAND, STEP, CARD = '#E7EFDC', '#CFE8D6', '#FFFDF8'


def svg(w, h, body, title):
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img"><title>{title}</title>{body}</svg>'


def t(x, y, s, size=32, w=600, fill=INK2, anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


# 1. Deux journées en barres horaires
def horaires():
    x0, pxh = 48, 70  # 8h -> x0
    X = lambda h: x0 + (h - 8) * pxh
    b = ''
    rows = [('Journée habituelle', 70, [(9, 18, ACC)]), ('Journée ajustée', 270, [(10, 13, SUN), (14, 18, SUN)])]
    for label, y, segs in rows:
        b += t(x0, y, label, 36, 800, INK)
        for a, z, col in segs:
            edge = EDGE if col == SUN else INK
            b += f'<rect x="{X(a)}" y="{y+22}" width="{(z-a)*pxh}" height="84" rx="22" fill="{col}" stroke="{edge}" stroke-width="5"/>'
    # axe
    b += f'<path d="M{x0} 206 H{X(20)}" stroke="{INK3}" stroke-width="4" stroke-linecap="round" opacity="1" stroke-dasharray="2 12"/>'
    for h in (8, 10, 12, 14, 16, 18, 20):
        b += t(X(h), 452, f'{h} h', 30, 600, INK3, 'middle')
        b += f'<path d="M{X(h)} 424 v-12" stroke="{INK3}" stroke-width="4" stroke-linecap="round"/>'
    b += f'<path d="M{x0} 418 H{X(20)}" stroke="{INK3}" stroke-width="4" stroke-linecap="round"/>'
    b += t(468, 508, 'Un exemple, selon votre situation', 32, 600, INK3, 'middle')
    return svg(936, 530, b, 'Une journée habituelle et une journée ajustée')


# 3. Jauge de 1 à 5 jours
def jauge():
    house = lambda cx: (f'<path d="M{cx-28} 120 L{cx} 92 L{cx+28} 120 V150 H{cx-28} Z" fill="{CARD}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
                        f'<rect x="{cx-9}" y="126" width="18" height="24" rx="4" fill="{SUN}" stroke="{EDGE}" stroke-width="3"/>')
    b = t(468, 52, 'Jours à domicile par semaine', 36, 800, INK, 'middle')
    for k in range(5):
        x = 10 + k * 188
        cx = x + 82
        b += house(cx)
        b += f'<rect x="{x}" y="180" width="164" height="124" rx="28" fill="{STEP if k % 2 == 0 else BAND}" stroke="{INK}" stroke-width="5"/>'
        b += t(cx, 262, str(k + 1), 68, 800, INK, 'middle')
    b += f'<path d="M60 360 H876" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    b += f'<path d="M84 340 L58 360 L84 380 M852 340 L878 360 L852 380" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<rect x="248" y="396" width="440" height="64" rx="32" fill="{SUN}" stroke="{EDGE}" stroke-width="4"/>' + t(468, 440, 'selon votre situation', 34, 800, INK, 'middle')
    return svg(936, 476, b, 'Une jauge de un à cinq jours de télétravail, selon la situation')


for name, content in {'ap-horaires.svg': horaires(), 'ap-jauge-teletravail.svg': jauge()}.items():
    open(OUT + name, 'w', encoding='utf-8').write(content)

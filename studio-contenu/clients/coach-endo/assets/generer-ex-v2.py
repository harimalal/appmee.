#!/usr/bin/env python3
"""Cairn d'« excuses-douleur » v2 : titres ET descriptions conservés (charte : crème, encre, vert, menthe, jaune)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
INK, GREEN, YEL, MINT, CREAM = '#12301F', '#1F7A4F', '#FFD84A', '#CFE8D6', '#FAF4E8'
T = 'font-family="Bricolage Grotesque,sans-serif" font-weight="800"'
F = 'font-family="Figtree,sans-serif" font-weight="600"'
W, H = 936, 660
b = f'<path d="M10 640 L400 640" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
# pierres (de bas en haut), alignées sur les 3 blocs de texte
stones = [(205, 580, 180, 54, MINT), (205, 487, 128, 48, YEL), (205, 405, 86, 40, GREEN)]
for cx, cy, rx, ry, f in stones:
    b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{INK}" stroke-width="5"/>'
b += f'<ellipse cx="200" cy="348" rx="40" ry="24" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>'
blocs = [  # (titre l1, l2, desc l1, desc l2, centre y, point pierre)
    ('La peur', 'du regard', 'Être vue comme', 'moins disponible.', 95, (291, 405)),
    ('La crainte', 'de l’étiquette', 'Ne plus être que', '« la malade ».', 295, (333, 487)),
    ('L’envie', 'de rester pro', 'Ne pas laisser la douleur', 'passer en premier.', 495, (385, 580)),
]
for t1, t2, d1, d2, cy, (sx, sy) in blocs:
    b += f'<path d="M{sx+8} {sy} C{sx+90} {sy} 380 {cy} 440 {cy}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    b += f'<circle cx="{sx+8}" cy="{sy}" r="7" fill="{INK}"/>'
    b += f'<text x="458" y="{cy-52}" {T} font-size="44" fill="{INK}">{t1}</text>'
    b += f'<text x="458" y="{cy-4}" {T} font-size="44" fill="{INK}">{t2}</text>'
    b += f'<text x="458" y="{cy+40}" {F} font-size="32" fill="{GREEN}">{d1}</text>'
    b += f'<text x="458" y="{cy+78}" {F} font-size="32" fill="{GREEN}">{d2}</text>'
open(os.path.join(HERE, 'svg', 'ex-cairn.svg'), 'w').write(f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img">{b}</svg>')
print('ex-cairn')

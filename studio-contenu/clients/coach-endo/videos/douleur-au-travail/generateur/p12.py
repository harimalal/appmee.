from lib4 import *
W=1680
o=hl(60,100,300)+text(60,92,"Planche 9 · Expressions",40,800)+text(60,134,"Tout se joue sur les yeux, les sourcils et la bouche. 16 émotions, de face, en 3/4 et de profil.",21,500,GREEN)
names=list(EXPR.keys())[:16]
for i,n in enumerate(names):
    cx=40+(i%4)*410; cy=170+(i//4)*330
    o+=card(cx,cy,390,310)+f'<rect x="{cx+10}" y="{cy+10}" width="370" height="250" rx="14" fill="{MINT2}"/>'
    o+=f'<g transform="translate({cx+195},{cy+135}) scale(1.75)">{head4("front",EXPR[n],["none","short","bun","long"][i%4] if i%4 else "none")}</g>'
    o+=text(cx+195,cy+290,n,24,800,anchor="middle")
y=170+4*330
o+=card(40,y,W-80,300)+text(70,y+44,"Mêmes émotions, autres angles (3/4 et profil)",26,800)
for j,n in enumerate(["colere","tristesse","surprise","malice","peur","soulagement"]):
    cx=120+j*265
    v=["3q","profile"][j%2]
    o+=f'<g transform="translate({cx},{y+160}) scale(1.35)">{head4(v,EXPR[n],"none")}</g>'+text(cx,y+280,n+" · "+("3/4" if v=="3q" else "profil"),19,700,anchor="middle")
open("planche-9-expressions.svg","w").write(svg(W,y+320,o))

from lib4 import *
W=1680
o=hl(60,100,380)+text(60,92,"Planche 8 · Style d'après la référence",40,800)+text(60,134,"Grosse tête, petit corps, membres fins et pliés, mains noires à doigts, poses vivantes. Femme = triangle, homme = rectangle.",21,500,GREEN)
rows=[("Elle","f",GREEN,"long",[("wave","joie"),("hips","colere"),("shrug","gene"),("tired","fatigue"),("walk","ecoute"),("cheer","rire")]),
      ("Lui","m",YEL,"short",[("hips","tristesse"),("point","malice"),("think","concentration"),("facepalm","pleurs"),("cross","suspicion"),("stand","surprise")])]
y=170
for lab,g,col,hr,items in rows:
    o+=card(40,y,W-80,470)+text(70,y+44,lab,28,800)+hl(70,y+52,60,6)
    for i,(p,e) in enumerate(items):
        x=60+i*260+120
        o+=f'<rect x="{x-118}" y="{y+70}" width="236" height="380" rx="14" fill="{MINT2}"/>'
        o+=person4(x,y+430,0.98,g,p,e,col,(['long','bun','curly','bob','long','bun'] if g=='f' else ['short','beard','short','none','curly','short'])[i])
    y+=500
open("planche-8-style.svg","w").write(svg(W,y+10,o))

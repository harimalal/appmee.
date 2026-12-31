# Infographies carnet-symptomes (cs-) et chez-qui-consulter (cq-) : charte uniquement (crème, encre, vert, menthe, jaune)
import os
INK="#12301F"; INK2="#2E4A3A"; ACC="#1F7A4F"; SUN="#FFD84A"; BAND="#E7EFDC"; STEP="#CFE8D6"; CARD="#FFFDF8"
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"svg")
def T(x,y,s,size=34,w=700,fill=INK,anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def save(n,w,h,body):
    open(os.path.join(OUT,n),"w",encoding="utf-8").write(f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img">{body}</svg>')

# 1. Échelle 0 à 10
def echelle():
    b=""; x0=68; dx=80; y=250
    b+=f'<rect x="{x0-34}" y="{y-34}" width="{dx*10+68}" height="68" rx="34" fill="{BAND}" stroke="{INK}" stroke-width="5"/>'
    for i in range(11):
        c = STEP if i<=3 else (ACC if i<=6 else SUN)
        tc = INK if i<=3 or i>6 else "#FFFFFF"
        x=x0+i*dx
        sel = (i==6)
        r = 38 if sel else 30
        b+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="{7 if sel else 4}"/>'
        b+=T(x,y+12,str(i),36 if sel else 32,800,tc,"middle")
    x6=x0+6*dx
    b+=f'<rect x="{x6-120}" y="40" width="240" height="96" rx="30" fill="{SUN}" stroke="{INK}" stroke-width="5"/>'
    b+=f'<path d="M{x6-18} 135 L{x6} 178 L{x6+18} 135 Z" fill="{SUN}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><rect x="{x6-14}" y="130" width="28" height="9" fill="{SUN}"/>'
    b+=T(x6,102,"Ma note : 6",38,800,INK,"middle")
    b+=T(x0,360,"léger",34,700,INK2)+T(x0+5*dx,360,"gênant",34,700,INK2,"middle")+T(x0+10*dx,360,"intense",34,700,INK2,"end")
    save("cs-echelle.svg",936,400,b)

# 2. Fiche du carnet : 3 champs
def fiche():
    b=f'<rect x="40" y="20" width="856" height="400" rx="34" fill="{CARD}" stroke="{INK}" stroke-width="5"/>'
    b+=f'<rect x="40" y="20" width="86" height="400" rx="34" fill="{SUN}" stroke="{INK}" stroke-width="5"/><rect x="100" y="20" width="26" height="400" fill="{SUN}"/><line x1="126" y1="20" x2="126" y2="420" stroke="{INK}" stroke-width="5"/>'
    for k in range(5): b+=f'<circle cx="83" cy="{75+k*68}" r="14" fill="{CARD}" stroke="{INK}" stroke-width="4"/>'
    rows=[("Date","12 mars"),("Heure","18 h"),("Durée","2 heures")]
    for i,(l,v) in enumerate(rows):
        y=120+i*100
        b+=T(172,y,l,40,800,INK)
        b+=f'<line x1="400" y1="{y+10}" x2="850" y2="{y+10}" stroke="{ACC}" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 14"/>'
        b+=f'<circle cx="826" cy="{y-14}" r="22" fill="{STEP}" stroke="{INK}" stroke-width="4"/><path d="M816 {y-14} l7 8 l13 -16" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    save("cs-fiche.svg",936,440,b)

# 3. Carte des interlocuteurs reliés
def carte():
    b=""
    nodes=[("Médecin traitant","Le premier pas",STEP),("Gynécologue","Un avis spécialisé",BAND),("Centre spécialisé","Selon les régions",SUN)]
    ys=[20,200,380]
    for i,(t,s,c) in enumerate(nodes):
        y=ys[i]
        b+=f'<rect x="20" y="{y}" width="896" height="130" rx="36" fill="{c}" stroke="{INK}" stroke-width="5"/>'
        b+=f'<circle cx="100" cy="{y+65}" r="42" fill="{CARD}" stroke="{INK}" stroke-width="5"/>'+T(100,y+79,str(i+1),42,800,INK,"middle")
        b+=T(170,y+60,t,42,800,INK)
        b+=T(170,y+104,"[[adresse à compléter]]",32,600,INK2)
        if i<2:
            cx=100
            b+=f'<line x1="{cx}" y1="{y+130}" x2="{cx}" y2="{ys[i+1]}" stroke="{INK}" stroke-width="6"/>'
            b+=f'<path d="M{cx-16} {ys[i+1]-22} L{cx} {ys[i+1]-2} L{cx+16} {ys[i+1]-22}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    save("cq-carte.svg",936,530,b)

# 4. Classeur à onglets
def classeur():
    b=f'<rect x="20" y="90" width="896" height="360" rx="34" fill="{CARD}" stroke="{INK}" stroke-width="5"/>'
    tabs=[("Comptes rendus",STEP),("Ordonnances",SUN),("Examens",BAND)]
    x=40; ws=[330,290,230]
    for (t,c),w in zip(tabs,ws):
        b+=f'<path d="M{x} 92 L{x} 52 Q{x} 22 {x+30} 22 L{x+w-30} 22 Q{x+w} 22 {x+w} 52 L{x+w} 92 Z" fill="{c}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
        b+=T(x+w/2,70,t,32,800,INK,"middle")
        x+=w+14
    for i,l in enumerate(["Gynécologue, mars","Médecin traitant, janvier","Centre spécialisé, mai"]):
        y=170+i*95
        b+=f'<rect x="70" y="{y}" width="796" height="70" rx="20" fill="{BAND}" stroke="{INK}" stroke-width="4"/>'
        b+=f'<circle cx="116" cy="{y+35}" r="20" fill="{ACC}"/><path d="M106 {y+35} l8 9 l14 -17" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        b+=T(158,y+47,l,34,700,INK)
    save("cq-classeur.svg",936,470,b)
echelle(); fiche(); carte(); classeur()

import textwrap,sys
from lib4 import *
from decors import ROOMS
FW,FH=340,604
DARK="#0E2418"
def bubble(x,y,w,txt,kind="say",tail=(0,40),size=21,col=WHITE,tc=INK):
    lines=textwrap.wrap(txt,max(8,int(w/14)))
    h=len(lines)*size*1.25+26
    st=f'stroke="{INK}" stroke-width="4" stroke-linejoin="round"'
    o=""
    if kind=="say":
        tx,ty=x+w/2+tail[0],y+h+tail[1]
        o+=f'<path d="M{x+w/2-14},{y+h-2} L{tx},{ty} L{x+w/2+16},{y+h-2}Z" fill="{col}" {st}/>'
        o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{col}" {st}/><rect x="{x+w/2-12}" y="{y+h-6}" width="26" height="8" fill="{col}"/>'
    else:
        tx,ty=x+w/2+tail[0],y+h+tail[1]
        o+=f'<circle cx="{tx}" cy="{ty}" r="6" fill="{col}" {st}/><circle cx="{(tx+x+w/2)/2}" cy="{(ty+y+h)/2}" r="9" fill="{col}" {st}/>'
        o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(h/2,34)}" fill="{col}" {st}/>'
    for i,l in enumerate(lines): o+=text(x+w/2,y+26+i*size*1.25,l,size,700,tc,"middle")
    return o
def bolt(x,y,s=1,rot=0): return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M6,-40 L-24,4 h18 l-6,36 L24,-8 H6z" fill="{YEL}" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/></g>'
def frame(x0,y0,room,figs,inner=False,over="",label=None):
    sc=FH/520; ox=x0+FW/2-410*sc
    o=f'<clipPath id="f{x0}_{y0}"><rect x="{x0}" y="{y0}" width="{FW}" height="{FH}" rx="22"/></clipPath><g clip-path="url(#f{x0}_{y0})">'
    o+=f'<g transform="translate({ox},{y0}) scale({sc})">{ROOMS[room]()}</g>'
    if inner: o+=f'<rect x="{x0}" y="{y0}" width="{FW}" height="{FH}" fill="{DARK}" opacity="0.68"/>'
    o+=f'<g transform="translate({x0},{y0})">{figs}{over}</g></g>'
    o+=f'<rect x="{x0}" y="{y0}" width="{FW}" height="{FH}" rx="22" fill="none" stroke="{INK}" stroke-width="5"/>'
    if label:
        c=YEL if inner else WHITE
        o+=f'<rect x="{x0+14}" y="{y0+FH-46}" width="{150 if inner else 170}" height="30" rx="15" fill="{c}" stroke="{INK}" stroke-width="3"/>'+text(x0+(89 if inner else 99),y0+FH-25,label,15,800,INK,"middle")
    return o
def desk_front(y=430):
    return f'<rect x="-6" y="{y}" width="{FW+12}" height="{FH-y+6}" fill="{YEL}" stroke="{INK}" stroke-width="5"/><rect x="40" y="{y-60}" width="110" height="66" rx="6" fill="{WHITE}" stroke="{INK}" stroke-width="5"/><rect x="26" y="{y-4}" width="138" height="12" rx="5" fill="{GREEN}" stroke="{INK}" stroke-width="5"/>'
def lea(x,y,s,pose,expr,**k): return person4(x,y,s,"f",pose,expr,GREEN,"long",hc=BROWN_,**k)
BROWN_="#4A3320"
def sofia(x,y,s,pose,expr,**k): return person4(x,y,s,"f",pose,expr,MINT,"curly",**k)
def marc(x,y,s,pose,expr,**k): return person4(x,y,s,"m",pose,expr,WHITE,"short",det="tie",**k)
def karim(x,y,s,pose,expr,**k): return person4(x,y,s,"m",pose,expr,YEL,"beard",**k)
def thought(txt,y=70): return bubble(22,y,296,txt,"think",tail=(-40,34),size=21,col=CREAM)
def pain(): return bolt(60,360,1.3,-12)+bolt(285,330,1.1,14)+bolt(250,470,0.9,-20)
BEATS=[]
def B(t,dec,outer,inner,dial,pens,note): BEATS.append(dict(t=t,dec=dec,outer=outer,inner=inner,dial=dial,pens=pens,note=note))
def s_close(expr,pose="stand",**k): return lambda: lea(170,705,1.9,pose,expr,**k)
# --- 8 plans ---
B("0 – 3 s","Open space",
 lambda:desk_front(440)+lea(170,540,1.0,"sit","sourire").replace("","")+"" ,
 lambda:lea(170,700,1.9,"stand","douleur")+pain()+thought("14h12. Ça recommence.",50),
 "—","« 14h12. Ça recommence. »","Hook : texte écran « Ce qu'ils voient / Ce qu'elle vit ». Fond calme à gauche, fond sombre à droite.")
B("3 – 7 s","Open space",
 lambda:sofia(250,540,1.0,"hold","ecoute",flip=True)+lea(90,540,1.0,"stand","sourire")+bubble(130,70,200,"Tu as l'air fatiguée.")+bubble(10,215,175,"Ça va, merci !",col=MINT),
 lambda:lea(170,700,1.9,"stand","douleur")+pain()+thought("Fatiguée… si c'était que ça.",50),
 "Sofia : « Tu as l'air fatiguée. » – Léa : « Ça va, merci ! »","« Fatiguée… si c'était que ça. »","Mirroir du sujet. Plan épaule, puis cut sur le visage.")
B("7 – 11 s","Open space",
 lambda:desk_front(440)+lea(90,540,1.0,"sit","sourire")+marc(255,540,1.0,"hips","neutre",flip=True)+bubble(100,70,225,"Tu peux finir ça pour 16h ?")+bubble(14,210,120,"OK !",col=MINT),
 lambda:f'<rect x="30" y="300" width="280" height="150" rx="10" fill="{DARK}" stroke="{INK}" stroke-width="5"/>'+text(170,415,"16:00",84,800,YEL,"middle")+lea(170,790,1.6,"stand","effort")+thought("Je compte les minutes jusqu'à la pause.",40),
 "Marc : « Tu peux finir ça pour 16h ? » – Léa : « OK ! »","« Je compte les minutes jusqu'à la pause. »","Insert : horloge / écran qui tremble.")
B("11 – 15 s","Open space",
 lambda:desk_front(430)+lea(170,540,1.0,"hold","sourire"),
 lambda:f'<rect x="20" y="320" width="300" height="260" rx="14" fill="{SAND}" stroke="{INK}" stroke-width="5"/>'+f'<rect x="50" y="360" width="120" height="70" rx="22" fill="{GREEN}" stroke="{INK}" stroke-width="5"/>'+f'<rect x="190" y="350" width="90" height="80" rx="8" fill="{YEL}" stroke="{INK}" stroke-width="5"/><path d="M205,375 h60 M205,395 h44" stroke="{INK}" stroke-width="4"/>'+f'<path d="M60,470 q60,-30 120,0 l-10,70 h-100z" fill="{MINT}" stroke="{INK}" stroke-width="5"/>'+f'<rect x="200" y="460" width="80" height="90" rx="10" fill="{WHITE}" stroke="{INK}" stroke-width="5"/><rect x="215" y="440" width="50" height="26" rx="6" fill="{MINT}" stroke="{INK}" stroke-width="5"/>'+thought("Mon kit de poche. Rien d'extraordinaire : tout ce qui m'aide.",40),
 "(elle ouvre un tiroir, personne ne regarde)","« Mon kit de poche. Tout ce qui m'aide. »","Plan insert sur le tiroir. Objets génériques, aucune marque ni médicament.")
B("15 – 19 s","Open space",
 lambda:lea(100,540,1.0,"stand","sourire")+karim(250,540,1.0,"shrug","doute",flip=True)+bubble(110,70,215,"Encore une pause ?")+bubble(8,210,190,"Cinq minutes !",col=MINT),
 lambda:lea(170,700,1.9,"stand","effort")+pain()+thought("Cinq minutes. Juste cinq minutes.",50),
 "Karim : « Encore une pause ? » – Léa : « Cinq minutes ! »","« Cinq minutes. Juste cinq minutes. »","Karim = le regard qui juge sans le savoir.")
B("19 – 24 s","Salle d'attente",
 lambda:lea(170,540,1.0,"walk","neutre",view="back"),
 lambda:lea(170,700,1.9,"stand","soulagement")+f'<rect x="90" y="470" width="160" height="70" rx="26" fill="{GREEN}" stroke="{INK}" stroke-width="5"/>'+thought("Respirer. Personne ne regarde.",50),
 "—","« Respirer. Personne ne regarde. »","Couloir/salle calme. À droite : la bouillotte, la vraie respiration.")
B("24 – 29 s","Open space",
 lambda:lea(90,540,1.0,"stand","sourire")+marc(255,540,1.0,"hips","ecoute",flip=True)+bubble(10,70,210,"J'ai besoin de 10 minutes, je reprends à 15h.",col=MINT)+bubble(160,250,160,"Pas de souci."),
 lambda:lea(170,700,1.9,"stand","soulagement")+thought("Ça a suffi de le dire.",50),
 "Léa : « J'ai besoin de dix minutes, je reprends à 15h. » – Marc : « Pas de souci. »","« Ça a suffi de le dire. »","Phrase prête à l'emploi, sans détail médical.")
B("29 – 35 s","Salon",
 lambda:lea(170,540,1.0,"cheer","joie")+bubble(30,60,280,"La douleur n'a pas besoin d'être visible pour être réelle."),
 lambda:f'<rect x="20" y="130" width="300" height="330" rx="18" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>'+text(170,200,"Douleur au travail",28,800,INK,"middle")+text(170,236,"que faire sur le moment ?",22,600,GREEN,"middle")+f'<rect x="40" y="270" width="260" height="14" rx="6" fill="{YEL}"/>'+text(170,340,"Le carrousel complet",24,700,INK,"middle")+text(170,372,"+ le kit de poche",24,700,INK,"middle")+text(170,430,"lien en bio",22,600,GREEN,"middle"),
 "—","—","Fin : phrase de clôture puis carte de sortie. Aucun conseil médical individuel.")
def sheet(idx,name):
    sub=BEATS[idx:idx+4]
    o=hl(60,100,560)+text(60,92,f"Storyboard · « Douleur au travail » ({name})",36,800)+text(60,134,"9:16 · chaque plan : à gauche ce qu'ils voient, à droite ce qu'elle vit. Fond sombre = pensée / douleur.",20,500,GREEN)
    for i,b in enumerate(sub):
        cx=40+(i%2)*820; cy=170+(i//2)*880
        o+=card(cx,cy,800,860)
        n=idx+i+1
        o+=text(cx+24,cy+40,f"Plan {n} · {b['t']}",26,800)+hl(cx+24,cy+48,70,6)
        o+=frame(cx+30,cy+70,b["dec"].replace(" ","").lower().replace("'","").replace("é","e").replace("’","") if False else {"Open space":"openspace","Salle d'attente":"attente","Salon":"salon"}[b["dec"]],b["outer"](),False,"","ILS VOIENT")
        o+=frame(cx+30+FW+60,cy+70,{"Open space":"openspace","Salle d'attente":"attente","Salon":"salon"}[b["dec"]],b["inner"](),True,"","ELLE VIT")
        y=cy+70+FH+36
        dl=textwrap.wrap("Dialogue : "+b["dial"],78)
        for j,l in enumerate(dl): o+=text(cx+30,y+j*24,l,17,600)
        y2=y+len(dl)*24+4
        o+=text(cx+30,y2,"Pensée : "+b["pens"],17,600,GREEN)
        for j,l in enumerate(textwrap.wrap("Réal. : "+b["note"],95)): o+=text(cx+30,y2+28+j*22,l,15,500,"#5a6b5f")
    return svg(1680,170+2*880+10,o)
open("storyboard-1.svg","w").write(sheet(0,"plans 1 à 4"))
open("storyboard-2.svg","w").write(sheet(4,"plans 5 à 8"))

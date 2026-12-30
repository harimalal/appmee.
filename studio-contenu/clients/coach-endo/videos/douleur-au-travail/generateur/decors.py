from lib4 import *
S=f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
def R(x,y,w,h,f,rx=3): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {S}/>'
def P(pts,f): return f'<polygon points="{pts}" fill="{f}" {S}/>'
def E(cx,cy,rx,ry,f): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}" {S}/>'
def L(d,w=5): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def lw(x,v):
    t=x/3;b=470-0.8667*x; return (x,t+(b-t)*v)
def lq(x1,x2,v1,v2,f):
    a=lw(x1,v1);b=lw(x2,v1);c=lw(x2,v2);d=lw(x1,v2)
    return P(f"{a[0]},{a[1]:.0f} {b[0]},{b[1]:.0f} {c[0]},{c[1]:.0f} {d[0]},{d[1]:.0f}",f)
def rq(x1,x2,v1,v2,f):
    a=lw(x1,v1);b=lw(x2,v1);c=lw(x2,v2);d=lw(x1,v2)
    return P(f"{820-a[0]},{a[1]:.0f} {820-b[0]},{b[1]:.0f} {820-c[0]},{c[1]:.0f} {820-d[0]},{d[1]:.0f}",f)
def shell(wall=MINT2,side=MINT,floor=SAND,ceil=CREAM):
    o=P("0,0 820,0 670,50 150,50",ceil)+P("0,0 150,50 150,340 0,470",side)+P("820,0 670,50 670,340 820,470",side)+R(150,50,520,290,wall,0)
    o+=P("0,520 0,470 150,340 670,340 820,470 820,520",floor)
    for px in range(150,671,104):
        x2=410+(px-410)*2.286; o+=L(f"M{px},340 L{x2:.0f},520",3)
    o+=L("M0,470 L150,340 M820,470 L670,340")
    return o
def chair(x,y,s=1,col=GREEN): return f'<g transform="translate({x},{y}) scale({s})">'+R(-24,-70,8,40,INK,3)+R(-26,-34,52,10,col,4)+L("M-20,-24 v24 M20,-24 v24",6)+"</g>"
def plant(x,y,s=1): return f'<g transform="translate({x},{y}) scale({s})">'+P("-18,0 18,0 14,34 -14,34",GREEN)+f'<path d="M0,0 Q-34,-6 -30,-44 Q0,-30 0,0Z M0,0 Q34,-10 28,-52 Q-2,-34 0,0Z M0,0 Q-6,-30 6,-60 Q14,-28 0,0Z" fill="{MINT}" {S}/></g>'
def clock(x,y,r=22): return E(x,y,r,r,WHITE)+L(f"M{x},{y-r+8} V{y} L{x+10},{y+6}")
def desk(x,y,w,h=14): return R(x,y,w,h,YEL,4)+L(f"M{x+10},{y+h} v62 M{x+w-10},{y+h} v62")
def monitor(x,y,w=60,h=42): return R(x,y,w,h,WHITE,4)+L(f"M{x+w/2},{y+h} v12 M{x+w/2-14},{y+h+12} h28")
def window(x,y,w,h,sun=True): return R(x,y,w,h,MINT,6)+L(f"M{x+w/2},{y} v{h} M{x},{y+h/2} h{w}")+(E(x+w*0.25,y+h*0.28,10,10,YEL) if sun else "")
def openspace():
    o=shell()
    o+=window(190,80,140,110)+window(360,80,140,110)+window(530,80,110,110,False)+clock(430,230,0) if False else shell()
    o+=window(190,76,130,100)+window(340,76,130,100)+window(490,76,150,100,False)
    o+=lq(20,120,0.2,0.62,MINT2)+L("M70,130")
    for i,(x,y,w) in enumerate([(210,258,130),(480,258,130)]):
        o+=desk(x,y,w)+monitor(x+w/2-30,y-52)
    o+=chair(275,350,0.9)+chair(545,350,0.9)
    o+=desk(150,380,170,16)+monitor(205,320,64,46)+desk(470,390,190,16)+monitor(535,330,64,46)
    o+=clock(410,36,18)+plant(660,350,1.2)+rq(20,120,0.2,0.62,WHITE)+L("M720,170 l30,8 M720,200 l30,8")
    return o
def chambre():
    o=shell(MINT2,MINT)
    o+=R(210,130,300,170,GREEN,6)+P("230,300 490,300 540,400 180,400",WHITE)+P("200,330 520,330 540,400 180,400",YEL)
    o+=E(300,312,50,16,WHITE)+E(420,312,50,16,WHITE)+L("M200,355 H520 M190,380 H530",3)
    o+=R(180,400,360,34,GREEN,6)+L("M200,434 v28 M520,434 v28",8)
    o+=R(570,290,80,100,MINT,5)+L("M570,330 h80")+P("585,200 635,200 650,262 570,262",YEL)+L("M610,262 V290")+E(610,350,10,3,INK)
    o+=lq(30,125,0.2,0.62,MINT)+lq(30,125,0.2,0.62,MINT)+L("M80,150 L80,300") if False else lq(30,125,0.2,0.62,CREAM)
    o+=lq(18,70,0.2,0.62,YEL)+lq(85,135,0.2,0.62,YEL)
    o+=E(410,470,190,30,MINT)+R(600,120,50,70,WHITE,4)+E(625,150,12,16,YEL)
    return o
def cuisine():
    o=shell()
    o+=R(170,80,230,95,GREEN,5)+L("M285,80 v95 M170,127 h230")+R(160,255,380,20,YEL,4)+R(160,275,380,65,MINT,4)+L("M270,275 v65 M380,275 v65 M490,275 v65")
    o+=E(330,246,30,10,WHITE)+L("M330,246 v-30 q12,-8 22,0")+window(430,80,110,110)
    o+=R(570,70,90,270,WHITE,6)+L("M570,160 h90 M580,100 v30 M580,180 v40")
    o+=R(650,130,0,0,INK)
    o+=E(410,438,120,28,YEL)+L("M340,450 v36 M480,450 v36",8)+chair(270,500,1.0)+chair(560,500,1.0)
    o+=P("470,226 500,226 494,250 476,250",MINT)+L("M500,232 q16,0 8,16")+plant(180,255,0.8)
    return o
def salon():
    o=shell()
    o+=R(165,80,140,260,GREEN,6)+L("M165,150 H305 M165,225 H305")
    for i,(x,y,c) in enumerate([(175,100,YEL),(205,100,WHITE),(235,100,MINT),(260,100,YEL),(180,170,WHITE),(215,170,YEL),(250,170,MINT),(180,245,MINT),(215,245,YEL)]): o+=R(x,y-0,24,44 if y!=245 else 50,c,2) if False else R(x,y+(0),24,44,c,2)
    o+=R(340,100,170,120,MINT,6)+L("M360,190 L400,140 L440,180 L470,150 L495,190")+E(380,128,10,10,YEL)
    o+=R(260,260,300,80,GREEN,12)+R(240,280,50,80,GREEN,12)+R(530,280,50,80,GREEN,12)+R(290,300,240,52,MINT,10)+R(310,270,40,40,YEL,6)+R(470,270,40,40,WHITE,6)
    o+=E(410,420,100,24,YEL)+L("M340,432 v30 M480,432 v30",8)
    o+=L("M610,340 V150",7)+P("575,150 645,150 630,95 590,95",YEL)+plant(190,350,1.1)+E(420,490,230,30,MINT)
    o+=rq(30,125,0.2,0.62,MINT2)
    return o
def cabinet():
    o=shell(MINT2,MINT)
    o+=R(330,90,110,170,WHITE,6)+E(385,125,18,18,MINT)+L("M385,143 v50 M360,160 h50 M385,193 l-18,36 M385,193 l18,36")
    o+=R(210,100,90,70,CREAM,5)+L("M225,120 h60 M225,140 h40")+P("170,255 360,255 380,262 150,262",YEL)
    o+=desk(160,268,200)+monitor(200,214,64,44)+E(330,252,14,8,GREEN)
    o+=chair(300,420,1.1,MINT)
    o+=R(470,260,200,34,WHITE,10)+R(470,292,200,18,GREEN,4)+L("M490,310 v50 M650,310 v50",8)+R(470,240,70,22,MINT,8)+L("M670,262 h20",6)
    o+=R(560,80,100,150,CREAM,6)+L("M560,130 h100 M560,180 h100")+R(575,100,14,26,GREEN,3)+R(600,104,14,22,YEL,3)+R(625,100,14,26,MINT,3)
    o+=E(180,460,38,12,WHITE)+L("M160,460 v-60 M200,460 v-60",5)+R(150,380,60,26,YEL,4)+plant(100,380,0.9)
    return o
def attente():
    o=shell()
    o+=R(170,220,190,120,GREEN,6)+R(160,210,210,22,YEL,6)+R(210,150,80,50,WHITE,4)+L("M225,170 h50 M225,185 h30")
    for i in range(3): o+=chair(470+i*80,350,1.0,MINT)
    o+=clock(300,100,26)+R(420,90,90,120,WHITE,5)+L("M435,115 h60 M435,135 h40 M435,155 h50")+R(540,90,100,120,CREAM,5)+E(590,150,26,26,GREEN)
    o+=E(400,430,100,26,YEL)+R(350,415,100,18,WHITE,3)+R(355,405,40,12,MINT,2)+L("M360,440 v36 M440,440 v36",8)
    o+=plant(660,330,1.4)
    return o
ROOMS={"openspace":openspace,"chambre":chambre,"cuisine":cuisine,"salon":salon,"cabinet":cabinet,"attente":attente}
if __name__=="__main__":
    W=1680
    o=hl(60,100,260)+text(60,92,"Planche 10 · Décors",40,800)+text(60,134,"6 intérieurs en perspective, même trait que les personnages. Ils servent aussi de fond pour les vidéos verticales (recadrage au centre).",21,500,GREEN)
    names=[("openspace","Open space"),("chambre","Chambre"),("cuisine","Cuisine"),("salon","Salon"),("cabinet","Cabinet du médecin"),("attente","Salle d'attente")]
    for i,(k,n) in enumerate(names):
        cx=40+(i%2)*820; cy=170+(i//2)*590
        o+=card(cx,cy,800,570)+f'<clipPath id="r{i}"><rect x="{cx+10}" y="{cy+10}" width="780" height="494" rx="14"/></clipPath>'
        o+=f'<g clip-path="url(#r{i})"><g transform="translate({cx+10},{cy+10}) scale(0.951)">{ROOMS[k]()}</g></g>'
        o+=text(cx+26,cy+544,f"{i+1} · {n}",26,800)
    open("planche-10-decors.svg","w").write(svg(W,170+3*590+10,o))

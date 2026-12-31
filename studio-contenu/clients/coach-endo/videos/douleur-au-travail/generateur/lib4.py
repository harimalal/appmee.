import math
from lib2 import INK,GREEN,MINT,MINT2,YEL,CREAM,WHITE,SAND,FONT,svg,text,card,hl
LW=11
def hand4(x,y,ex,ey,kind):
    a=math.degrees(math.atan2(x-ex,-(y-ey)))
    if kind=="fist": return f'<circle cx="{x}" cy="{y}" r="13" fill="{INK}"/>'
    s=f'<circle cx="{x}" cy="{y}" r="{10 if kind!="mitt" else 11}" fill="{INK}"/>'
    if kind=="open":
        for d in(-38,-13,13,38):
            t=math.radians(a+d); s+=f'<path d="M{x},{y} L{x+math.sin(t)*25:.1f},{y-math.cos(t)*25:.1f}" stroke="{INK}" stroke-width="6.5" fill="none"/>'
    if kind=="point":
        t=math.radians(a); s+=f'<path d="M{x},{y} L{x+math.sin(t)*30:.1f},{y-math.cos(t)*30:.1f}" stroke="{INK}" stroke-width="8" fill="none"/>'
    return s
def A(e,h,k="mitt"): return (e,h,k)
POSES4={
 "stand":dict(arm=A((46,-138),(38,-100)),leg=((26,-58),(18,-6))),
 "wave":dict(arm=A((64,-200),(80,-256),"open"),armL=A((-52,-146),(-36,-116)),leg=((36,-60),(44,-6)),legL=((-34,-60),(-48,-6)),lean=6),
 "hips":dict(arm=A((60,-150),(32,-118)),leg=((38,-60),(52,-6)),lean=3),
 "shrug":dict(arm=A((62,-150),(86,-202),"open"),leg=((20,-56),(28,-6)),tilt=8),
 "point":dict(arm=A((62,-178),(118,-186),"point"),armL=A((-44,-136),(-40,-100)),leg=((18,-56),(26,-6)),lean=-4),
 "tired":dict(arm=A((36,-134),(32,-94)),leg=((10,-58),(16,-6)),lean=6,tilt=10),
 "walk":dict(arm=A((34,-142),(52,-114)),armL=A((-38,-150),(-60,-132)),leg=((30,-62),(54,-6)),legL=((-18,-60),(-34,-6)),lean=5),
 "cheer":dict(arm=A((58,-214),(68,-278),"open"),leg=((24,-58),(36,-6))),
 "think":dict(arm=A((30,-150),(14,-192)),armL=A((-34,-134),(10,-144)),leg=((14,-56),(22,-6)),lean=-3,tilt=-6,front=True),
 "cross":dict(arm=A((38,-136),(-24,-148)),armL=A((-38,-126),(26,-140)),leg=((14,-56),(22,-6)),front=True),
 "facepalm":dict(arm=A((40,-196),(12,-240),"open"),armL=A((-38,-136),(-40,-100)),leg=((14,-56),(22,-6)),tilt=-8,front=True),
 "sit":dict(arm=A((36,-134),(20,-106)),leg=((34,-62),(38,-6)),drop=44),
 "hold":dict(arm=A((44,-142),(30,-162)),armL=A((-40,-136),(-34,-104)),leg=((14,-56),(22,-6))),
 "lean":dict(arm=A((46,-130),(56,-96)),leg=((14,-56),(22,-6)),lean=-9,tilt=-6),
}
def crv(a,m,b):
    ax,ay=a;mx,my=m;bx,by=b
    dx,dy=bx-ax,by-ay;L=math.hypot(dx,dy) or 1
    d=((mx-ax)*dy-(my-ay)*dx)/L
    if abs(d)<12:
        sg=1 if mx>=0 else -1
        mx+=sg*(12-abs(d))*1.2
    cx,cy=2*mx-0.5*(ax+bx),2*my-0.5*(ay+by)
    return f"M{ax},{ay} Q{cx:.1f},{cy:.1f} {bx},{by}"
def mir(p): return (-p[0],p[1])
# ---------- visage (repère: centre 0,0, rayon 52) ----------
def eyeS(cx,cy,kind,look,small=False):
    dx,dy=look
    if kind=="oval": return f'<ellipse cx="{cx+dx*2.5}" cy="{cy+dy*2.5}" rx="6.5" ry="10" fill="{INK}"/>'
    if kind=="wide":
        r=3 if small else 5
        return f'<ellipse cx="{cx}" cy="{cy}" rx="11" ry="14" fill="{WHITE}" stroke="{INK}" stroke-width="4"/><circle cx="{cx+dx*4.5}" cy="{cy+dy*5.5}" r="{r}" fill="{INK}"/>'
    if kind=="half": return f'<path d="M{cx-11},{cy-3} A11,12 0 0 0 {cx+11},{cy-3}Z" fill="{WHITE}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><circle cx="{cx+dx*4}" cy="{cy+2+dy*2}" r="4.5" fill="{INK}"/><path d="M{cx-12},{cy-3} H{cx+12}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
    if kind=="happy": return f'<path d="M{cx-10},{cy+5} Q{cx},{cy-12} {cx+10},{cy+5}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    if kind=="closed": return f'<path d="M{cx-10},{cy-4} Q{cx},{cy+8} {cx+10},{cy-4}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    return ""
def mouth(k):
    st=f'stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'
    return {
     "smile":f'<path d="M-22,12 Q0,40 22,12 Z" fill="{INK}" {st}/>',
     "laugh":f'<path d="M-28,8 Q0,54 28,8 Z" fill="{INK}" {st}/><ellipse cx="0" cy="33" rx="11" ry="6" fill="{YEL}"/>',
     "frown":f'<path d="M-18,32 Q0,14 18,32" fill="none" {st}/>',
     "cry":f'<path d="M-26,38 Q0,2 26,38 Z" fill="{INK}" {st}/>',
     "flat":f'<path d="M-14,26 H14" fill="none" {st}/>',
     "O":f'<ellipse cx="0" cy="26" rx="10" ry="13" fill="{INK}"/>',
     "wavy":f'<path d="M-20,26 q7,-9 13,0 q7,9 14,0 q7,-9 13,0" fill="none" {st}/>',
     "smirk":f'<path d="M-16,28 Q4,32 22,14" fill="none" {st}/>',
     "side":f'<path d="M-16,30 L18,22" fill="none" {st}/>',
     "grit":f'<rect x="-22" y="18" width="44" height="17" rx="6" fill="{WHITE}" {st}/><path d="M-11,18 V35 M0,18 V35 M11,18 V35" stroke="{INK}" stroke-width="3.5"/>',
     "pout":f'<path d="M-12,30 Q0,20 12,30" fill="none" {st}/>',
     "smallsmile":f'<path d="M-14,20 Q0,34 14,20" fill="none" {st}/>',
    }[k]
EXPR={
 "joie":dict(eyes="oval",bl=(-30,-32),mouth="smile"),
 "rire":dict(eyes="happy",bl=(-34,-30),mouth="laugh"),
 "tristesse":dict(eyes="oval",look=(0,1),bl=(-36,-22),mouth="cry",x=["tear"]),
 "pleurs":dict(eyes="closed",bl=(-36,-22),mouth="cry",x=["tear","tear2"]),
 "colere":dict(eyes="oval",bl=(-16,-34),mouth="grit"),
 "peur":dict(eyes="wide",small=True,bl=(-42,-30),mouth="wavy",x=["sweat"]),
 "surprise":dict(eyes="wide",bl=(-44,-44),mouth="O"),
 "fatigue":dict(eyes="half",look=(0,1),bl=(-24,-24),mouth="wavy",x=["bags"]),
 "doute":dict(eyes="oval",look=(1,-0.4),bl=(-36,-30),br=(-18,-26),mouth="side"),
 "gene":dict(eyes="wide",look=(-1,0.6),bl=(-38,-26),mouth="wavy",x=["sweat"]),
 "soulagement":dict(eyes="closed",bl=(-31,-31),mouth="smallsmile"),
 "suspicion":dict(eyes="half",look=(1,0),bl=(-19,-31),mouth="side"),
 "malice":dict(eyes="oval",look=(1,0),bl=(-36,-28),br=(-20,-32),mouth="smirk"),
 "concentration":dict(eyes="oval",look=(1,-1),bl=(-18,-30),mouth="pout"),
 "ecoute":dict(eyes="wide",bl=(-36,-33),mouth="smallsmile"),
 "vexe":dict(eyes="half",look=(0,1),bl=(-18,-30),mouth="pout"),
 "sourire":dict(eyes="oval",bl=(-30,-30),mouth="smallsmile"),
 "douleur":dict(eyes="closed",bl=(-38,-24),mouth="grit"),
 "effort":dict(eyes="half",look=(0,1),bl=(-30,-24),mouth="wavy"),
 "neutre":dict(eyes="oval",bl=(-28,-28),mouth="flat"),
}
def X(n,side=1):
    return {"tear":f'<path d="M-32,12 q-7,12 0,17 q7,-5 0,-17z" fill="{MINT}" stroke="{INK}" stroke-width="3"/>',
            "tear2":f'<path d="M32,12 q-7,12 0,17 q7,-5 0,-17z" fill="{MINT}" stroke="{INK}" stroke-width="3"/>',
            "sweat":f'<path d="M46,-30 q-8,14 0,19 q8,-5 0,-19z" fill="{MINT}" stroke="{INK}" stroke-width="3"/>',
            "bags":f'<path d="M-30,12 q10,7 20,0 M10,12 q10,7 20,0" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/>'}[n]
def brows(e,ox=0):
    il,ol=e["bl"]; ir,orr=e.get("br",e["bl"]); il,ol,ir,orr=[max(v,-38) for v in (il,ol,ir,orr)]
    st=f'stroke="{INK}" stroke-width="6.5" stroke-linecap="round"'
    return f'<path d="M-38,{ol} L-8,{il}" {st}/><path d="M8,{ir} L38,{orr}" {st}/>'
def face_front(e):
    lk=e.get("look",(0,0)); sm=e.get("small",False)
    s=eyeS(-19,-4,e["eyes"],lk,sm)+eyeS(19,-4,e["eyes"],lk,sm)+brows(e)+mouth(e["mouth"])
    for n in e.get("x",[]): s+=X(n)
    return s
def hairS(kind,col=INK):
    st=f'fill="{col}" stroke="{col}" stroke-width="3" stroke-linejoin="round"'
    SH=f'<path d="M-51,-8 A52,52 0 0 1 51,-8 Q48,-34 30,-44 Q8,-38 -14,-46 Q-40,-40 -51,-8Z" {st}/>'
    FR=f'<path d="M-52,-4 A53,53 0 0 1 52,-4 Q50,-34 22,-46 Q-2,-38 -20,-47 Q-46,-40 -52,-4Z" {st}/>'
    behind={"long":f'<path d="M-58,-10 Q-66,40 -52,72 L-22,72 L-30,0Z M58,-10 Q66,40 52,72 L22,72 L30,0Z" {st}/>',
      "curly":"".join(f'<circle cx="{58*math.cos(math.radians(a)):.1f}" cy="{58*math.sin(math.radians(a)):.1f}" r="17" {st}/>' for a in range(-175,-4,24))+f'<circle cx="-56" cy="10" r="15" {st}/><circle cx="56" cy="10" r="15" {st}/>'}.get(kind,"")
    front={"short":SH,"beard":SH+f'<path d="M-44,10 Q-40,56 0,60 Q40,56 44,10 Q30,34 0,34 Q-30,34 -44,10Z" {st}/>',
      "bun":SH+f'<circle cx="0" cy="-66" r="17" {st}/>',"long":FR,
      "bob":f'<path d="M-58,30 L-58,-14 A58,58 0 0 1 58,-14 L58,30 Q42,36 36,22 L36,-12 Q34,-40 0,-47 Q-34,-40 -36,-12 L-36,22 Q-42,36 -58,30Z" {st}/>',
      "curly":f'<path d="M-46,-14 Q-40,-44 0,-48 Q40,-44 46,-14 Q36,-36 0,-40 Q-36,-36 -46,-14Z" {st}/>'}.get(kind,"")
    return behind,front
def head4(view,e,hair="none",glasses=False,hc=INK):
    o=""
    CIR=f'<circle r="52" fill="{WHITE}" stroke="{INK}" stroke-width="6"/>'
    gl=lambda cx,cy:f'<circle cx="{cx}" cy="{cy}" r="17" fill="none" stroke="{INK}" stroke-width="4.5"/>'
    if view=="front":
        hb,hf=hairS(hair,hc); o+=hb+CIR+hf+face_front(e)
        if glasses: o+=gl(-19,-4)+gl(19,-4)+f'<path d="M-2,-4 h4" stroke="{INK}" stroke-width="4.5"/>'
    elif view=="3q":
        o+=f'<circle cx="-50" cy="8" r="9" fill="{WHITE}" stroke="{INK}" stroke-width="4"/>'
        hb,hf=hairS(hair,hc); o+=hb+CIR+hf
        o+=f'<g transform="translate(16,0) scale(0.84,1)">{face_front(e)}</g><path d="M28,0 q9,7 0,13" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
        if glasses: o+=f'<circle cx="2" cy="-4" r="14" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="34" cy="-4" r="14" fill="none" stroke="{INK}" stroke-width="4"/>'
    elif view=="profile":
        o+=f'<path d="M46,-8 L68,12 L46,18 Z" fill="{WHITE}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'+CIR
        o+=f'<circle cx="-10" cy="6" r="9" fill="{WHITE}" stroke="{INK}" stroke-width="4"/>'
        lk=e.get("look",(0,0)); il,ol=e["bl"]
        o+=eyeS(26,-6,e["eyes"],(max(lk[0],0.3),lk[1]),e.get("small",False))
        o+=f'<path d="M10,{ol} L40,{il}" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>'
        m=e["mouth"]; st=f'fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"'
        if m in("smile","laugh","smallsmile"): o+=f'<path d="M28,20 Q40,34 50,18" {st}/>'
        elif m in("frown","cry"): o+=f'<path d="M28,32 Q40,18 50,30" {st}/>'
        elif m=="O": o+=f'<ellipse cx="40" cy="26" rx="7" ry="10" fill="{INK}"/>'
        elif m=="grit": o+=f'<rect x="26" y="20" width="24" height="14" rx="5" fill="{WHITE}" stroke="{INK}" stroke-width="4"/>'
        else: o+=f'<path d="M30,26 H50" {st}/>'
        for n in e.get("x",[]):
            if n=="sweat": o+=f'<path d="M-30,-30 q-8,14 0,19 q8,-5 0,-19z" fill="{MINT}" stroke="{INK}" stroke-width="3"/>'
            if n.startswith("tear"): o+=f'<path d="M22,14 q-7,12 0,17 q7,-5 0,-17z" fill="{MINT}" stroke="{INK}" stroke-width="3"/>'
        if hair!="none": o+=f'<path d="M0,-51 A51,51 0 0 0 -49,12 Q-38,-8 -16,-24 Q0,-34 14,-34 Q8,-46 0,-51Z" fill="{hc}"/>'
        if hair=="bun": o+=f'<circle cx="-36" cy="-36" r="15" fill="{hc}"/>'
        if hair=="long": o+=f'<path d="M-4,-50 A51,51 0 0 0 -50,20 L-40,58 L-14,58 L-24,0Z" fill="{hc}"/>'
        if glasses: o+=f'<circle cx="26" cy="-6" r="15" fill="none" stroke="{INK}" stroke-width="4.5"/><path d="M11,-6 H-6" stroke="{INK}" stroke-width="4"/>'
    elif view=="back":
        o+=f'<circle cx="-52" cy="8" r="9" fill="{WHITE}" stroke="{INK}" stroke-width="4"/><circle cx="52" cy="8" r="9" fill="{WHITE}" stroke="{INK}" stroke-width="4"/>'+CIR
        if hair=="bun": o+=f'<circle cx="0" cy="-66" r="17" fill="{hc}"/>'
        if hair in("short","beard","bob","curly","long","bun"): o+=f'<path d="M-49,6 A50,50 0 0 1 49,6 Q30,24 0,26 Q-30,24 -49,6Z" fill="{hc}"/>'
        if hair=="long": o+=f'<path d="M-50,0 Q-52,40 -34,60 L34,60 Q52,40 50,0Z" fill="{hc}"/>'
    return o
def person4(x,y,s=1,g="f",pose="stand",expr="joie",body=YEL,hair="none",det=None,glasses=False,flip=False,legc=INK,view="front",tilt=None,hc=INK):
    P=POSES4[pose]; e=EXPR[expr] if isinstance(expr,str) else expr
    sh=31 if g=="m" else 15
    drop=P.get("drop",0); lean=P.get("lean",0)
    bx={"front":1,"3q":0.8,"profile":0.58,"back":1}[view]
    o=f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})" stroke-linecap="round" stroke-linejoin="round"><g transform="scale({bx},1)">'
    hipy=-108+drop
    for sx,(k,f) in((1,P["leg"]),(-1,P.get("legL") or (mir(P["leg"][0]),mir(P["leg"][1])))):
        o+=f'<path d="{crv((sx*14,hipy),k,f)}" fill="none" stroke="{legc}" stroke-width="{LW}"/><ellipse cx="{f[0]+sx*11}" cy="{f[1]+3}" rx="23" ry="9.5" fill="{INK}"/>'
    o+=f'<g transform="translate(0,{drop}) rotate({lean} 0 -108)">'
    arms=[(1,P["arm"]),(-1,P.get("armL") or (mir(P["arm"][0]),mir(P["arm"][1]),P["arm"][2]))]
    armsvg=""
    for sx,(el,ha,kd) in arms:
        armsvg+=f'<path d="{crv((sx*sh,-170),el,ha)}" fill="none" stroke="{INK}" stroke-width="{LW}"/>'+hand4(ha[0],ha[1],el[0],el[1],kd)
    if not P.get("front"): o+=armsvg
    if g=="m": torso=f'<rect x="-32" y="-182" width="64" height="76" rx="6" fill="{body}" stroke="{INK}" stroke-width="7"/>'
    else: torso=f'<polygon points="0,-184 -44,-106 44,-106" fill="{body}" stroke="{INK}" stroke-width="7"/>'
    o+=torso
    if det=="tie": o+=f'<path d="M0,-178 l-7,9 l7,36 l7,-36z" fill="{GREEN}" stroke="{INK}" stroke-width="3"/>'
    if det=="coat": o+=f'<path d="M0,-180 V-108" stroke="{INK}" stroke-width="5"/><path d="M-12,-180 L0,-150 L12,-180" fill="none" stroke="{INK}" stroke-width="5"/><rect x="-24" y="-146" width="14" height="18" fill="none" stroke="{INK}" stroke-width="4"/>'
    if det=="scarf": o+=f'<path d="M-24,-182 Q0,-164 24,-182 L24,-168 Q0,-150 -24,-168z" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'
    if det=="stripe": o+=f'<path d="M-32,-152 H32 M-32,-132 H32" stroke="{INK}" stroke-width="5"/>'
    if det=="bag": o+=f'<path d="M-24,-180 L36,-112" stroke="{INK}" stroke-width="5"/><rect x="26" y="-128" width="30" height="24" rx="5" fill="{YEL}" stroke="{INK}" stroke-width="5"/>'
    if P.get("front"): o+=armsvg
    tl=P.get("tilt",0) if tilt is None else tilt
    o+=f'<g transform="translate(0,-250) rotate({tl}) scale(1.31)">{head4(view,e,hair,glasses,hc)}</g>'
    o+='</g></g></g>'
    return o

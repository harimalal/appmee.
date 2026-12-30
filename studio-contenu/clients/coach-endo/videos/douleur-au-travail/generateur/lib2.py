import math
INK="#12301F"; GREEN="#1F7A4F"; MINT="#CFE8D6"; MINT2="#E7EFDC"; YEL="#FFD84A"; CREAM="#FAF4E8"; WHITE="#FFFDF8"; SAND="#EADFC6"
FONT="Figtree, 'DejaVu Sans', Arial, sans-serif"
HAIR="#12301F"; BROWN="#4A3320"; GREY="#8C8C84"; BLOND="#B58A3A"
# unit coordinates: feet y=0, head centre (0,-262) r=52
POSES={
 "stand":dict(R=((46,-150),(52,-96),0),L=((-46,-150),(-52,-96),0)),
 "wave": dict(R=((78,-215),(86,-290),-10),L=((-58,-150),(-30,-118),90),legs="wide"),
 "hip":  dict(R=((78,-175),(40,-128),90),L=((-78,-175),(-40,-128),90),legs="wide"),
 "shrug":dict(R=((70,-185),(88,-250),-20),L=((-70,-185),(-88,-250),20)),
 "point":dict(R=((80,-190),(130,-196),-90),L=((-48,-150),(-30,-112),90)),
 "tired":dict(R=((40,-150),(34,-92),0),L=((-40,-150),(-34,-92),0),tilt=-9,slump=True),
 "walk": dict(R=((62,-160),(80,-120),20),L=((-62,-160),(-70,-210),-30),legs="walk"),
 "think":dict(R=((56,-190),(14,-230),-20),L=((-46,-150),(-40,-120),90)),
 "cheer":dict(R=((70,-220),(86,-300),-10),L=((-70,-220),(-86,-300),10)),
 "hold": dict(R=((62,-150),(52,-168),0),L=((-46,-150),(-52,-96),0)),
 "arms": dict(R=((40,-145),(10,-150),0),L=((-40,-145),(-10,-150),0)),
}
def hand(x,y,ang,openh=True,fist=False):
    if fist: return f'<circle cx="{x}" cy="{y}" r="13" fill="{INK}"/>'
    s=f'<circle cx="{x}" cy="{y}" r="11" fill="{INK}"/>'
    if openh:
        for a in (-38,-13,13,38):
            t=math.radians(ang+a-90)
            s+=f'<path d="M{x},{y} L{x+math.cos(t)*24:.1f},{y+math.sin(t)*24:.1f}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    return s
def face(expr):
    ey=-268; ex=19
    eyes=f'<ellipse cx="{-ex}" cy="{ey}" rx="6" ry="10" fill="{INK}"/><ellipse cx="{ex}" cy="{ey}" rx="6" ry="10" fill="{INK}"/>'
    br=lambda a,b,c,d:f'<path d="M{a},{b} L{c},{d}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    if expr=="smile": return eyes+f'<path d="M-24,-246 Q0,-216 24,-246 Z" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    if expr=="neutral": return eyes+f'<path d="M-16,-236 H16" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    if expr=="worry": return eyes+br(-30,-292,-10,-284)+br(30,-292,10,-284)+f'<path d="M-24,-228 Q0,-262 24,-228 Z" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    if expr=="sad": return eyes+br(-30,-290,-10,-282)+br(30,-290,10,-282)+f'<path d="M-18,-230 Q0,-246 18,-230" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    if expr=="tired": return f'<path d="M-28,-268 Q-19,-258 -10,-268 M10,-268 Q19,-258 28,-268" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><path d="M-26,-256 q8,6 16,0 M10,-256 q8,6 16,0" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><path d="M-14,-234 q7,-5 14,0 q7,5 14,0" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    if expr=="surprised": return f'<ellipse cx="{-ex}" cy="{ey}" rx="9" ry="13" fill="{WHITE}" stroke="{INK}" stroke-width="5"/><circle cx="{-ex}" cy="{ey}" r="4" fill="{INK}"/><ellipse cx="{ex}" cy="{ey}" rx="9" ry="13" fill="{WHITE}" stroke="{INK}" stroke-width="5"/><circle cx="{ex}" cy="{ey}" r="4" fill="{INK}"/>'+br(-30,-292,-10,-296)+br(30,-292,10,-296)+f'<ellipse cx="0" cy="-234" rx="9" ry="12" fill="{INK}"/>'
    if expr=="angry": return eyes+br(-30,-292,-10,-282)[:0]+f'<path d="M-30,-286 L-10,-280 M30,-286 L10,-280" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><path d="M-18,-232 Q0,-242 18,-232" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    if expr=="relief": return f'<path d="M-28,-264 Q-19,-276 -10,-264 M10,-264 Q19,-276 28,-264" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><path d="M-20,-244 Q0,-222 20,-244" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    if expr=="shout": return eyes+br(-30,-292,-10,-284)+br(30,-292,10,-284)+f'<path d="M-26,-248 Q0,-206 26,-248 Z" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    if expr=="smirk": return eyes+f'<path d="M-16,-238 Q6,-230 22,-246" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    return eyes
def hair(kind,col):
    if kind=="none": return ""
    if kind=="short": return f'<path d="M-54,-262 A54,54 0 0 1 54,-262 Q40,-296 0,-298 Q-40,-296 -54,-262z" fill="{col}"/>'
    if kind=="bun": return f'<circle cx="0" cy="-322" r="24" fill="{col}"/><path d="M-54,-262 A54,54 0 0 1 54,-262 Q30,-300 0,-300 Q-30,-300 -54,-262z" fill="{col}"/>'
    if kind=="long": return f'<path d="M-58,-200 L-58,-262 A58,58 0 0 1 58,-262 L58,-200 L36,-200 L38,-270 Q0,-298 -38,-270 L-36,-200z" fill="{col}"/>'
    if kind=="bob": return f'<path d="M-58,-232 L-58,-262 A58,58 0 0 1 58,-262 L58,-232 L38,-232 L40,-268 Q0,-296 -40,-268 L-38,-232z" fill="{col}"/>'
    if kind=="curly":
        s=""
        for a in range(-170,-5,22): s+=f'<circle cx="{58*math.cos(math.radians(a)):.1f}" cy="{-262+58*math.sin(math.radians(a)):.1f}" r="17" fill="{col}"/>'
        return s
    if kind=="tuft": return f'<path d="M-30,-310 Q-10,-340 0,-312 Q12,-336 30,-310 Q8,-300 0,-312 Q-8,-300 -30,-310z" fill="{col}"/>'
    if kind=="beard": return hair("short",col)+f'<path d="M-40,-240 Q0,-190 40,-240 Q30,-218 0,-216 Q-30,-218 -40,-240z" fill="{col}"/>'
    return ""
def person2(x,y,s=0.5,g="f",pose="stand",expr="smile",body=GREEN,hr="bun",hc=HAIR,detail=None,glasses=False,flip=False,legc=INK,tilt=None):
    P=POSES[pose]; o=f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})" stroke-linejoin="round" stroke-linecap="round">'
    legs=P.get("legs","stand")
    # legs
    if legs=="walk": lp=[((-16,-112),(-30,-60),(-52,-8)),((16,-112),(46,-70),(70,-8))]
    elif legs=="wide": lp=[((-16,-112),(-50,-60),(-40,-8)),((16,-112),(52,-62),(50,-8))]
    else: lp=[((-16,-112),(-38,-60),(-30,-8)),((16,-112),(40,-60),(36,-8))]
    for a,b,c in lp:
        o+=f'<path d="M{a[0]},{a[1]} Q{b[0]},{b[1]} {c[0]},{c[1]}" fill="none" stroke="{legc}" stroke-width="11"/>'
        o+=f'<ellipse cx="{c[0]+ (10 if c[0]>0 else -10)}" cy="{c[1]+2}" rx="24" ry="9" fill="{INK}"/>'
    # arms (behind torso for shoulders)
    sh=(34,-196) if g=="m" else (16,-196)
    arms=""
    for side,key in((1,"R"),(-1,"L")):
        e,h,ang=P[key]
        sx=side*sh[0]; sy=sh[1]
        arms+=f'<path d="M{sx},{sy} Q{e[0]},{e[1]} {h[0]},{h[1]}" fill="none" stroke="{INK}" stroke-width="11"/>'
        fist = pose in("hold",) and key=="R"
        arms+=hand(h[0],h[1],ang if key=="R" else -ang if pose=="wave" else ang,openh=pose in ("wave","shrug","cheer","point"),fist=fist)
    o+=arms
    # torso
    if g=="m":
        torso=f'<rect x="-36" y="-206" width="72" height="92" rx="5" fill="{body}" stroke="{INK}" stroke-width="7"/>'
    else:
        torso=f'<polygon points="0,-212 -50,-104 50,-104" fill="{body}" stroke="{INK}" stroke-width="7"/>'
    o+=torso
    if detail=="tie": o+=f'<path d="M0,-206 l-8,10 l8,34 l8,-34z" fill="{GREEN}" stroke="{INK}" stroke-width="3"/>'
    if detail=="coat": o+=f'<path d="M0,-206 V-114" stroke="{INK}" stroke-width="5"/><path d="M-12,-204 L0,-170 L12,-204" fill="none" stroke="{INK}" stroke-width="5"/><rect x="-24" y="-160" width="16" height="22" fill="none" stroke="{INK}" stroke-width="4"/>'
    if detail=="stripe": o+=f'<path d="M-34,-168 H34 M-34,-146 H34" stroke="{INK}" stroke-width="5"/>' if g=="m" else f'<path d="M-30,-150 H30" stroke="{INK}" stroke-width="5"/>'
    if detail=="scarf": o+=f'<path d="M-30,-206 Q0,-186 30,-206 L30,-190 Q0,-170 -30,-190z" fill="{YEL}" stroke="{INK}" stroke-width="4"/>'
    if detail=="bag": o+=f'<path d="M-30,-206 L40,-120" stroke="{INK}" stroke-width="5"/><rect x="28" y="-134" width="34" height="28" rx="5" fill="{YEL}" stroke="{INK}" stroke-width="5"/>'
    # head
    tl=P.get("tilt",0) if tilt is None else tilt
    o+=f'<g transform="rotate({tl} 0 -262)">'
    o+=hair(hr,hc) if hr in("long","bob","curly") else ""
    o+=f'<circle cx="0" cy="-262" r="52" fill="{WHITE}" stroke="{INK}" stroke-width="8"/>'
    if hr not in("long","bob","curly"): o+=hair(hr,hc)
    else: o+=f'<path d="M-52,-262 A52,52 0 0 1 52,-262 Q26,-284 0,-284 Q-26,-284 -52,-262z" fill="{hc}"/>' if hr!="curly" else ""
    o+=face(expr)
    if glasses: o+=f'<circle cx="-20" cy="-268" r="16" fill="none" stroke="{INK}" stroke-width="5"/><circle cx="20" cy="-268" r="16" fill="none" stroke="{INK}" stroke-width="5"/><path d="M-4,-268 h8" stroke="{INK}" stroke-width="5"/>'
    o+='</g></g>'
    return o
def svg(w,h,inner,bg=CREAM):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="{bg}"/>{inner}</svg>'
def text(x,y,t,size=22,w=600,col=INK,anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{w}" fill="{col}" text-anchor="{anchor}">{t}</text>'
def card(x,y,w,h,fill=WHITE,rx=22,stroke=SAND): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
def hl(x,y,w,h=14): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{YEL}"/>'

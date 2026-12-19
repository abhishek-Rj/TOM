import math
from lib import dots

PAPER=(255,252,245)
def mix(h,a):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    return '#%02x%02x%02x'%tuple(round(PAPER[i]*(1-a)+c*a) for i,c in enumerate((r,g,b)))

class K:
    def __init__(s,tone=False):
        s.tone=tone
        s.ink='#DDBFAE' if tone else '#3A2A20'
    def c(s,h):
        return mix(h,.24) if s.tone else h
    def white(s):
        return '#FFFFFF'

def sh(k,tag,attrs,fill,sw=1.5,off=(1.7,1.3),op=.9):
    return (f'<{tag} {attrs} fill="{k.c(fill)}" opacity="{op}" transform="translate({off[0]} {off[1]})"/>'
            f'<{tag} {attrs} fill="none" stroke="{k.ink}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')

def crescent(cx,cy,r,a1,a2,fill,k,op=.75):
    p=lambda a:(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
    (x1,y1),(x2,y2)=p(a1),p(a2)
    return f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 0 1 {x2:.1f},{y2:.1f} A{r*1.4:.1f},{r*1.4:.1f} 0 0 0 {x1:.1f},{y1:.1f} Z" fill="{k.c(fill)}" opacity="{op}"/>'

def hatch(k,x,y,n,dx,dy,ln,gap,op=.6,sw=1):
    return ''.join(f'<line x1="{x+i*gap:.1f}" y1="{y+i*dy*0:.1f}" x2="{x+i*gap+dx:.1f}" y2="{y+ln:.1f}" stroke="{k.ink}" stroke-width="{sw}" stroke-linecap="round" opacity="{op}"/>' for i in range(n))

def speck(k,pts,col,rx=1.6,ry=.9,ang=None,stroke=False):
    s=''
    for i,(x,y) in enumerate(pts):
        a=(i*47)%180 if ang is None else ang
        s+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="{k.c(col) if col!="#FFFFFF" else col}" transform="rotate({a} {x:.1f} {y:.1f})"/>'
    return s

def ladoo_one(k,cx,cy,r):
    s=sh(k,'circle',f'cx="{cx}" cy="{cy}" r="{r}"','#EC8E36',1.6)
    s+=crescent(cx,cy,r*.93,-35,115,'#BC531E',k)
    pts=list(dots(cx-r*.08,cy-r*.08,r*.8,int(r*1.2)))
    for i,(x,y) in enumerate(pts):
        if i%2: s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.7" fill="none" stroke="{k.ink}" stroke-width=".7" opacity=".5"/>'
        else: s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1" fill="{k.ink}" opacity=".5"/>'
    s+=f'<ellipse cx="{cx-r*.38}" cy="{cy-r*.38}" rx="{r*.2}" ry="{r*.1}" fill="#FFFFFF" opacity=".6" transform="rotate(-38 {cx-r*.38} {cy-r*.38})"/>'
    s+=hatch(k,cx+r*.35,cy+r*.5,3,-2,r*.28,r*.28,3.2,.55,.9)
    for dx,dy,rot,col in [(-.14,-.7,-35,'#7FA650'),(.14,-.72,28,'#93BA5E'),(0,-.58,4,'#EBDCA6')]:
        s+=f'<g transform="rotate({rot} {cx+dx*r} {cy+dy*r})">'+sh(k,'ellipse',f'cx="{cx+dx*r}" cy="{cy+dy*r}" rx="{r*.16}" ry="{r*.07}"',col,.9,(.5,.4))+'</g>'
    return s

def dish_laddoo(k):
    s=ladoo_one(k,84,50,22)+ladoo_one(k,50,70,32)
    s+=''.join(f'<circle cx="{x}" cy="{y}" r="1.3" fill="{c}" stroke="{k.ink}" stroke-width=".5" opacity=".9"/>' for x,y,c in
               [(16,100,'#FFFFFF'),(24,106,'#BFD8E8'),(88,98,'#FFFFFF'),(96,92,'#BFD8E8'),(70,108,'#FFFFFF'),(104,76,'#FFFFFF'),(14,84,'#BFD8E8')])
    s+=f'<polygon points="58,42 66,40 69,46 61,48" fill="#F4F4F4" stroke="{k.ink}" stroke-width=".8" opacity=".9"/>'
    return s

def spiral(cx,cy,rmax,turns,k,sx=1.0,sy=.95,seed=0):
    pts=[]; n=int(turns*26)
    for i in range(n+1):
        t=i/n; a=t*turns*2*math.pi+seed; r=4+(rmax-4)*t+1.4*math.sin(a*3+seed)
        pts.append((cx+r*math.cos(a)*sx,cy+r*math.sin(a)*sy))
    return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)

def jalebi_one(k,cx,cy,rm,seed):
    d=spiral(cx,cy,rm,2.7,k,seed=seed)
    s=f'<path d="{d}" fill="none" stroke="{k.ink}" stroke-width="10.5" stroke-linecap="round" stroke-linejoin="round"/>'
    s+=f'<path d="{d}" fill="none" stroke="{k.c("#EE8F1C")}" stroke-width="7.6" stroke-linecap="round" stroke-linejoin="round"/>'
    s+=f'<path d="{d}" transform="translate(-1 -1.2)" fill="none" stroke="#FFD27A" stroke-width="2" stroke-linecap="round" stroke-dasharray="9 7" opacity=".85"/>'
    return s

def dish_jalebi(k):
    s=jalebi_one(k,80,46,24,1.1)+jalebi_one(k,50,70,33,0)
    s+=''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{k.c("#EE8F1C")}" stroke="{k.ink}" stroke-width=".7"/>' for x,y in [(100,92),(16,102),(104,104)])
    return s

def strip(k,cx,cy,rot,L=100):
    x0=cx-L/2
    d=(f'M{x0},{cy-6} C{x0+L*.2},{cy-12} {x0+L*.3},{cy-2} {x0+L*.5},{cy-8} S{x0+L*.85},{cy-12} {x0+L},{cy-6} '
       f'L{x0+L},{cy+7} C{x0+L*.8},{cy+13} {x0+L*.7},{cy+3} {x0+L*.5},{cy+9} S{x0+L*.15},{cy+13} {x0},{cy+7} Z')
    s=f'<g transform="rotate({rot} {cx} {cy})">'+sh(k,'path',f'd="{d}"','#F2D27E',1.4)
    s+=f'<path d="M{x0+4},{cy+4} C{x0+L*.3},{cy+9} {x0+L*.6},{cy+3} {x0+L-4},{cy+6}" fill="none" stroke="{k.c("#C99A32")}" stroke-width="3" opacity=".5" stroke-linecap="round"/>'
    for i in range(7):
        bx=x0+10+i*13+(i%2)*3; by=cy-1+(i%3)*2-2
        s+=f'<ellipse cx="{bx}" cy="{by}" rx="3.4" ry="1.9" fill="{k.c("#E4B95A")}" stroke="{k.ink}" stroke-width=".7" opacity=".9"/>'
    return s+'</g>'

def dish_fafda(k):
    s=strip(k,56,34,-5)+strip(k,60,56,4)+strip(k,54,78,-3)
    chil=f'M56,104 C74,92 96,96 108,86'
    s+=f'<path d="{chil}" fill="none" stroke="{k.ink}" stroke-width="7" stroke-linecap="round"/>'
    s+=f'<path d="{chil}" fill="none" stroke="{k.c("#5F9E3B")}" stroke-width="4.4" stroke-linecap="round"/>'
    s+=f'<path d="M56,104 q-6,0 -8,-5" fill="none" stroke="{k.ink}" stroke-width="2" stroke-linecap="round"/>'
    s+=f'<path d="{chil}" transform="translate(0 -1.4)" fill="none" stroke="#C5E3A0" stroke-width="1" opacity=".8" stroke-dasharray="8 6"/>'
    return s

def disc(k,cx,cy,rx,ry,h,top,side,layers=0,sw=1.5):
    d=f'M{cx-rx},{cy} L{cx-rx},{cy+h} A{rx},{ry} 0 0 0 {cx+rx},{cy+h} L{cx+rx},{cy} A{rx},{ry} 0 0 1 {cx-rx},{cy} Z'
    s=sh(k,'path',f'd="{d}"',side,sw,(1.2,1))
    for i in range(1,layers+1):
        y=cy+h*i/(layers+1)
        s+=f'<path d="M{cx-rx},{y:.1f} A{rx},{ry} 0 0 0 {cx+rx},{y:.1f}" fill="none" stroke="{k.ink}" stroke-width=".9" opacity=".65"/>'
    s+=sh(k,'ellipse',f'cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"',top,sw,(1.2,1))
    return s

def dish_khaja(k):
    s=disc(k,48,80,36,14,17,'#EBC474','#D2A04A',5)
    s+=speck(k,[(x,y) for x,y in dots(48,80,26,26) if abs(y-80)<(1-((x-48)/36)**2)**.5*11],'#FFFFFF',1.4,.8)
    s+=disc(k,84,44,26,10,12,'#EBC474','#D2A04A',3)
    s+=speck(k,[(x,y) for x,y in dots(84,44,19,16) if abs(y-44)<7],'#FFFFFF',1.2,.7)
    s+=f'<path d="M30,76 q18,-8 36,0" fill="none" stroke="{k.ink}" stroke-width=".9" stroke-dasharray="1 4" stroke-linecap="round" opacity=".6"/>'
    return s

def dish_tilkut(k):
    s=disc(k,52,76,42,28,9,'#B97A3E','#8F5628',0)
    pts=[(x,76+(y-76)*.62) for x,y in dots(52,76,36,70)]
    s+=speck(k,pts,'#FFF6DC',2,1.1)
    s+=disc(k,90,40,24,15,6,'#B97A3E','#8F5628',0,1.3)
    s+=speck(k,[(x,40+(y-40)*.6) for x,y in dots(90,40,19,26)],'#FFF6DC',1.7,.9)
    return s

def dish_rasgulla(k):
    d='M16,64 H104 C104,94 84,106 60,106 C36,106 16,94 16,64 Z'
    s=sh(k,'path',f'd="{d}"','#C9683A',1.6)
    s+=''.join(f'<path d="M{20+i},{72+i*6} H{100-i}" stroke="{k.ink}" stroke-width=".8" opacity=".4" stroke-dasharray="1 5" stroke-linecap="round"/>' for i in range(3))
    s+=sh(k,'ellipse','cx="60" cy="64" rx="44" ry="9"','#F3D58B',1.5)
    for x,y,r in [(38,52,16),(63,46,17),(84,54,15)]:
        s+=sh(k,'circle',f'cx="{x}" cy="{y}" r="{r}"','#FBF3E1',1.4,(1.2,1))
        s+=crescent(x,y,r*.92,-30,120,'#DCC38E',k,.6)
        s+=f'<ellipse cx="{x-r*.35}" cy="{y-r*.4}" rx="{r*.22}" ry="{r*.1}" fill="#FFFFFF" transform="rotate(-35 {x-r*.35} {y-r*.4})"/>'
    s+=f'<ellipse cx="60" cy="70" rx="40" ry="6" fill="{k.c("#F3D58B")}" opacity=".9"/><path d="M22,66 Q60,76 98,66" fill="none" stroke="{k.ink}" stroke-width="1.2"/>'
    return s

def diam(k,cx,cy,w,h,rot,top,side,glaze=True,seeds=False):
    pts=lambda dy:f'{cx-w},{cy+dy} {cx},{cy-h+dy} {cx+w},{cy+dy} {cx},{cy+h+dy}'
    s=f'<g transform="rotate({rot} {cx} {cy})">'
    s+=sh(k,'polygon',f'points="{pts(4.5)}"',side,1.4,(1,.8))
    s+=sh(k,'polygon',f'points="{pts(0)}"',top,1.5,(1.2,1))
    s+=f'<line x1="{cx-w*.5}" y1="{cy}" x2="{cx+w*.5}" y2="{cy}" stroke="{k.ink}" stroke-width=".9" stroke-dasharray="1 4" stroke-linecap="round" opacity=".7"/>'
    if glaze:
        s+=''.join(f'<circle cx="{cx+dx*w}" cy="{cy+dy*h}" r="1.1" fill="#FFFFFF" opacity=".9"/>' for dx,dy in [(-.35,-.25),(.3,-.3),(.1,.35),(-.15,.25),(.45,.1)])
    if seeds:
        s+=''.join(f'<ellipse cx="{cx+dx*w}" cy="{cy+dy*h}" rx="1.3" ry=".7" fill="{k.ink}" transform="rotate({i*40} {cx+dx*w} {cy+dy*h})"/>' for i,(dx,dy) in enumerate([(-.4,-.1),(.2,-.35),(.4,.15),(-.1,.3),(.05,-.05),(-.3,.2)]))
    return s+'</g>'

def dish_shakarpara(k):
    return diam(k,38,50,27,20,-12,'#EBB94F','#C48A2C')+diam(k,80,46,27,20,10,'#E4AD42','#BA7F27')+diam(k,58,80,27,20,-4,'#EDBE55','#C48A2C')

def dish_nimki(k):
    return (diam(k,36,46,19,14,-14,'#EFD08A','#CDA252',False,True)+diam(k,80,40,19,14,12,'#EAC57A','#C79A48',False,True)+
            diam(k,50,76,19,14,4,'#EFD08A','#CDA252',False,True)+diam(k,92,80,17,13,-18,'#EAC57A','#C79A48',False,True))

def dish_thekua(k):
    def one(cx,cy,rx,ry,rot,fl):
        s=f'<g transform="rotate({rot} {cx} {cy})">'
        s+=sh(k,'ellipse',f'cx="{cx}" cy="{cy+5}" rx="{rx}" ry="{ry}"','#A8692A',1.4,(.8,.6))
        s+=sh(k,'ellipse',f'cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"','#CF9140',1.6,(1.2,1))
        s+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*.84}" ry="{ry*.82}" fill="none" stroke="{k.ink}" stroke-width="1" stroke-dasharray="1 4.5" stroke-linecap="round" opacity=".75"/>'
        if fl:
            for i in range(8):
                s+=f'<ellipse cx="{cx}" cy="{cy-ry*.42}" rx="{rx*.075}" ry="{ry*.3}" fill="{k.c("#B8782F")}" stroke="{k.ink}" stroke-width="1" transform="rotate({i*45} {cx} {cy})"/>'
            s+=f'<circle cx="{cx}" cy="{cy}" r="{ry*.12}" fill="{k.ink}"/>'
        s+=hatch(k,cx+rx*.25,cy+ry*.35,4,-2,ry*.4,ry*.4,3.4,.5,.9)
        return s+'</g>'
    return one(80,42,30,19,18,False)+one(52,70,46,28,-16,True)

def dish_anarsa(k):
    def one(cx,cy,r,seed):
        s=sh(k,'ellipse',f'cx="{cx}" cy="{cy+4}" rx="{r}" ry="{r*.9}"','#B97D35',1.4,(.8,.6))
        s+=sh(k,'ellipse',f'cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.9}"','#DDA450',1.6,(1.2,1))
        pts=[(x,cy+(y-cy)*.9) for x,y in dots(cx,cy,r*.9,int(r*2.7),seed)]
        s+=speck(k,pts,'#FFF3D6',1.5,.9)
        s+=hatch(k,cx+r*.35,cy+r*.45,3,-2,r*.25,r*.25,3.4,.5,.9)
        return s
    return one(86,46,23,.5)+one(52,70,34,0)

def dish_sattu(k):
    s=f'<g transform="rotate(24 84 36)"><rect x="80" y="8" width="7" height="46" rx="3" fill="{k.c("#B98A55")}" stroke="{k.ink}" stroke-width="1.3"/></g>'
    s+=sh(k,'path','d="M24,64 C30,26 90,26 96,64 Z"','#DDB77A',1.6)
    s+=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1" fill="{k.ink}" opacity=".5"/>' for x,y in dots(60,52,28,34))
    s+=sh(k,'path','d="M16,62 H104 C104,94 82,106 60,106 C38,106 16,94 16,62 Z"','#CFA14A',1.7)
    s+=''.join(f'<path d="M{22+i*2},{72+i*7} H{98-i*2}" stroke="{k.ink}" stroke-width=".8" opacity=".45" stroke-dasharray="1 5" stroke-linecap="round"/>' for i in range(3))
    s+=f'<ellipse cx="60" cy="62" rx="44" ry="6" fill="none" stroke="{k.ink}" stroke-width="1.4"/>'
    return s

def dish_chai(k):
    s=sh(k,'path','d="M33,52 L42,98 Q60,106 78,98 L87,52 Z"','#B8562E',1.6)
    s+=hatch(k,70,60,4,-3,28,28,3.6,.45,.9)
    s+=sh(k,'ellipse','cx="60" cy="52" rx="27" ry="8"','#E9C7A0',1.5,(.8,.6))
    s+=f'<ellipse cx="60" cy="53" rx="23" ry="6" fill="{k.c("#A9642B")}"/>'
    for x in (50,68):
        s+=f'<path d="M{x},38 q-7,-8 0,-15 q7,-7 0,-15" fill="none" stroke="{k.ink}" stroke-width="1.3" stroke-linecap="round" opacity=".7"/>'
    return s

def dish_marigold(k):
    s=''
    for i in range(12):
        s+=f'<ellipse cx="60" cy="38" rx="11" ry="22" fill="{k.c("#F2A81D")}" stroke="{k.ink}" stroke-width="1.3" opacity=".95" transform="rotate({i*30} 60 60)"/>'
    for i in range(8):
        s+=f'<ellipse cx="60" cy="46" rx="7" ry="12" fill="{k.c("#E8870F")}" stroke="{k.ink}" stroke-width="1" transform="rotate({i*45+20} 60 60)"/>'
    s+=f'<circle cx="60" cy="60" r="8" fill="{k.c("#B8561A")}" stroke="{k.ink}" stroke-width="1.3"/>'
    return s

DISHES=dict(laddoo=dish_laddoo,jalebi=dish_jalebi,fafda=dish_fafda,khaja=dish_khaja,tilkut=dish_tilkut,rasgulla=dish_rasgulla,
            shakarpara=dish_shakarpara,nimki=dish_nimki,thekua=dish_thekua,anarsa=dish_anarsa,sattu=dish_sattu,chai=dish_chai,marigold=dish_marigold)

FILTER=('<filter id="wob" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="4" result="t"/>'
        '<feDisplacementMap in="SourceGraphic" in2="t" scale="2.4" xChannelSelector="R" yChannelSelector="G"/></filter>')

def inner(kind,tone=False):
    return f'<g filter="url(#wob)">{DISHES[kind](K(tone))}</g>'

def snack2(kind,size=120,label=None,tone=False):
    lab=f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg viewBox="0 0 120 120" width="{size}" height="{size}" {lab}><defs>{FILTER}</defs>{inner(kind,tone)}</svg>'

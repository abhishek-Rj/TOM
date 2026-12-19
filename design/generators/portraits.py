from lib2 import K, sh, FILTER, DISHES, mix
import math

def woman(k, skin='#C98F63', sari='#26346B', border='#A3261D', hair='#2B1D18', pallu=True, older=False, bun=False, jewel='#C79A2B'):
    ink=k.ink
    s=''
    # sari body
    s+=sh(k,'path','d="M14,262 C18,206 50,170 100,166 C150,170 182,206 186,262 Z"',sari,1.6)
    # diagonal border band across the shoulder
    s+=f'<path d="M64,172 L88,166 L190,236 L190,262 L176,262 Z" fill="{k.c(border)}" opacity=".95" stroke="{ink}" stroke-width="1.2" stroke-linejoin="round"/>'
    s+=f'<path d="M72,173 L184,252" stroke="{k.c(jewel)}" stroke-width="2" stroke-dasharray="1 4" stroke-linecap="round" fill="none"/>'
    # pallu behind the head
    if pallu:
        d="M56,112 C46,58 74,32 100,32 C126,32 154,58 144,112 C142,150 150,172 162,206 L40,206 C52,172 58,148 56,112 Z"
        s+=sh(k,'path',f'd="{d}"',sari,1.6)
        s+=f'<path d="{d}" fill="none" stroke="{k.c(border)}" stroke-width="6" stroke-linejoin="round" opacity=".92"/>'
        s+=f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="1.1" stroke-linejoin="round"/>'
        s+=f'<path d="{d}" fill="none" stroke="{k.c(jewel)}" stroke-width="1.6" stroke-dasharray="1 4" stroke-linecap="round" transform="translate(0 0) scale(.96) translate(2.2 2)"/>'
    else:
        s+=sh(k,'ellipse','cx="100" cy="88" rx="40" ry="48"',hair,1.5)
        if bun:
            s+=sh(k,'circle','cx="100" cy="40" r="20"',hair,1.5)
            s+=f'<path d="M86,36 Q100,28 114,36" stroke="{mix("#FFFFFF",.9) if False else "#6A5446"}" stroke-width="1.2" fill="none" opacity=".7"/>'
            s+=f'<circle cx="100" cy="40" r="3" fill="{k.c("#E3A71F")}" stroke="{ink}" stroke-width=".7"/>'
    # neck
    s+=sh(k,'path','d="M86,128 L86,166 Q100,180 114,166 L114,128 Z"',skin,1.5)
    s+=f'<path d="M86,138 Q100,152 114,138 L114,128 L86,128 Z" fill="{k.c("#7A4A2B")}" opacity=".28"/>'
    # necklace
    s+=f'<path d="M84,158 Q100,184 116,158" fill="none" stroke="{k.c(jewel)}" stroke-width="2.4" stroke-linecap="round"/>'
    s+=f'<circle cx="100" cy="178" r="3.4" fill="{k.c(border)}" stroke="{ink}" stroke-width=".8"/>'
    # ears and earrings
    for x in (68,132):
        s+=sh(k,'ellipse',f'cx="{x}" cy="102" rx="5" ry="9"',skin,1.2)
        s+=f'<circle cx="{x}" cy="116" r="3.6" fill="{k.c(jewel)}" stroke="{ink}" stroke-width=".8"/><circle cx="{x}" cy="123" r="2" fill="{k.c(jewel)}" stroke="{ink}" stroke-width=".7"/>'
    # face
    s+=sh(k,'ellipse','cx="100" cy="98" rx="33" ry="41"',skin,1.6)
    s+=f'<path d="M72,112 C78,138 94,142 100,142 C106,142 122,138 128,112 C124,130 112,134 100,134 C88,134 76,130 72,112Z" fill="{k.c("#7A4A2B")}" opacity=".3"/>'
    # hair front with centre parting
    s+=sh(k,'path','d="M66,98 C62,60 86,50 100,50 C114,50 138,60 134,98 C128,78 114,68 101,66 C86,68 72,78 66,98 Z"',hair,1.3)
    s+=f'<path d="M100,52 L100,66" stroke="{k.c("#E9C9A8") if not older else "#EDEDED"}" stroke-width="1.6" stroke-linecap="round"/>'
    if older:
        s+=f'<path d="M80,64 Q92,56 100,56 Q108,56 120,64" fill="none" stroke="#EDEDED" stroke-width="2.2" stroke-linecap="round" opacity=".85"/>'
    # bindi, brows, eyes
    s+=f'<circle cx="100" cy="76" r="3.2" fill="{k.c(border)}" stroke="{ink}" stroke-width=".6"/>'
    for sx in (-1,1):
        cx=100+sx*15
        s+=f'<path d="M{cx-9},88 Q{cx},83 {cx+9},87" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round" transform="rotate({-sx*3} {cx} 88)"/>'
        s+=f'<path d="M{cx-9},98 Q{cx},91 {cx+9},98 Q{cx},103.5 {cx-9},98 Z" fill="#FFFDF6" stroke="{ink}" stroke-width="1.1"/>'
        s+=f'<circle cx="{cx}" cy="97.6" r="3" fill="{k.c("#3A2518")}"/><circle cx="{cx+.9}" cy="96.6" r=".9" fill="#FFFFFF"/>'
        s+=f'<path d="M{cx-9},98 Q{cx},90.5 {cx+9},98" fill="none" stroke="{ink}" stroke-width="1.7" stroke-linecap="round"/>'
    # nose, stud, mouth, cheeks
    s+=f'<path d="M100,98 Q95,112 98,115 Q101,117 104,114" fill="none" stroke="{ink}" stroke-width="1" stroke-linecap="round" opacity=".8"/>'
    s+=f'<circle cx="94.5" cy="113.5" r="1.7" fill="{k.c(jewel)}" stroke="{ink}" stroke-width=".5"/>'
    s+=f'<path d="M89,126 Q100,133 111,126 Q100,128 89,126 Z" fill="{k.c("#B8423A")}" stroke="{ink}" stroke-width="1.1" stroke-linejoin="round"/>'
    for x in (80,120):
        s+=f'<ellipse cx="{x}" cy="116" rx="7" ry="4.5" fill="{k.c("#D9684A")}" opacity=".22"/>'
    if older:
        s+=''.join(f'<path d="M{x},{y} q{dx},4 0,8" fill="none" stroke="{ink}" stroke-width=".8" opacity=".45"/>' for x,y,dx in [(82,121,-2),(118,121,2)])
    return f'<g filter="url(#wob)">{s}</g>'

WOMEN=[
 dict(skin='#C98F63',sari='#26346B',border='#A3261D',pallu=True),
 dict(skin='#B8794E',sari='#D9A32B',border='#A3261D',pallu=False,bun=True,jewel='#8A5A1E'),
 dict(skin='#D3A070',sari='#4F7A3B',border='#A3261D',pallu=True,older=True),
]

def garland(x1,x2,y,k,n):
    s=f'<path d="M{x1},{y} Q{(x1+x2)/2},{y+50} {x2},{y}" fill="none" stroke="{k.ink}" stroke-width="1.2" opacity=".6"/>'
    for i in range(n+1):
        t=i/n; x=x1+(x2-x1)*t; yy=y+2*50*t*(1-t)*1.0
        c='#EE9A1F' if i%2 else '#F4B63C'
        s+=f'<circle cx="{x:.1f}" cy="{yy+4:.1f}" r="7" fill="{k.c(c)}" stroke="{k.ink}" stroke-width=".9"/><circle cx="{x:.1f}" cy="{yy+4:.1f}" r="2.4" fill="{k.c("#B4502F")}" opacity=".8"/>'
    return s

def portrait_svg(i, label):
    k=K(); w=WOMEN[i]
    bg=['#F0DDBC','#EFD2B8','#E5E3C6'][i]
    s=f'<rect width="300" height="400" fill="{bg}"/>'
    # arched window behind
    s+=f'<path d="M60,400 L60,150 A90,90 0 0 1 240,150 L240,400 Z" fill="{mix("#FFFFFF",.0) if False else "#FFFCF5"}" opacity=".55" stroke="{k.ink}" stroke-width="1.2" opacity=".6"/>'
    s+=garland(0,300,18,k,8)
    s+=f'<g transform="translate(0 28) scale(1.5)">{woman(k,**w)}</g>'
    return f'<svg viewBox="0 0 300 400" style="display:block;width:100%;height:100%" role="img" aria-label="{label}"><defs>{FILTER}</defs>{s}</svg>'

def group_svg(label):
    k=K()
    s='<rect width="1000" height="500" fill="#F0DFC2"/>'
    s+='<rect y="380" width="1000" height="120" fill="#E3BB92" opacity=".7"/>'
    for x in (90,830):
        s+=f'<path d="M{x},380 L{x},130 A60,60 0 0 1 {x+80},130 L{x+80},380 Z" fill="#FFFCF5" opacity=".6" stroke="{k.ink}" stroke-width="1.2"/>'
    s+=garland(0,1000,14,k,22)
    for i,cx in enumerate((250,500,750)):
        s+=f'<g transform="translate({cx-132} {70+(i%2)*(-16)}) scale(1.32)">{woman(k,**WOMEN[i])}</g>'
    # table
    s+=f'<rect x="60" y="348" width="880" height="26" fill="{k.c("#8A5A3A")}" stroke="{k.ink}" stroke-width="1.6" stroke-linejoin="round"/>'
    s+=f'<rect x="60" y="374" width="880" height="126" fill="#FFFCF5" stroke="{k.ink}" stroke-width="1.4"/>'
    s+=f'<rect x="60" y="374" width="880" height="16" fill="{k.c("#A3261D")}" stroke="{k.ink}" stroke-width="1.2"/>'
    s+=''.join(f'<polygon points="{x},{402} {x+9},{411} {x},{420} {x-9},{411}" fill="none" stroke="{k.c("#A3261D")}" stroke-width="1.6"/>' for x in range(84,940,36))
    for j,cx in enumerate((250,500,750)):
        s+=f'<ellipse cx="{cx}" cy="342" rx="120" ry="16" fill="#E9E6DE" stroke="{k.ink}" stroke-width="1.4"/>'
        kind=['thekua','laddoo','anarsa'][j]
        s+=f'<g transform="translate({cx-72} 224) scale(1.2)"><g filter="url(#wob)">{DISHES[kind](k)}</g></g>'
    return f'<svg viewBox="0 0 1000 500" style="display:block;width:100%;height:100%" role="img" aria-label="{label}"><defs>{FILTER}</defs>{s}</svg>'

if __name__=='__main__':
    h='<body style="margin:0;background:#fff;display:flex;gap:10px;flex-wrap:wrap">'
    for i in range(3): h+=f'<div style="width:300px;height:400px">{portrait_svg(i,"x")}</div>'
    h+=f'<div style="width:1000px;height:500px">{group_svg("g")}</div></body>'
    open('/tmp/pt.html','w').write(h)

import math

def dots(cx, cy, r, n, off=0.0):
    out = []
    for i in range(n):
        rr = r * math.sqrt((i + .5) / n)
        a = i * 2.399963 + off
        out.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return out

def dotsvg(pts, r, fill):
    return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>' for x, y in pts)

def diamond(cx, cy, w, h, fill, ink, sw=1.8, slit=False, rot=0):
    pts = f'{cx-w},{cy} {cx},{cy-h} {cx+w},{cy} {cx},{cy+h}'
    s = f'<g transform="rotate({rot} {cx} {cy})"><polygon points="{pts}" fill="{fill}" stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"/>'
    if slit:
        s += f'<line x1="{cx-w*.35}" y1="{cy}" x2="{cx+w*.35}" y2="{cy}" stroke="{ink}" stroke-width="1.4" stroke-linecap="round"/>'
    else:
        s += f'<line x1="{cx-w*.5}" y1="{cy}" x2="{cx+w*.5}" y2="{cy}" stroke="{ink}" stroke-width="1" stroke-dasharray="1 4" stroke-linecap="round"/>'
    return s + '</g>'

def snack_inner(kind, P):
    ink, a, b, c = P['ink'], P['a'], P['b'], P['c']
    if kind == 'thekua':
        s = '<g transform="rotate(-18 60 60)">'
        s += f'<ellipse cx="60" cy="60" rx="48" ry="30" fill="{a}" stroke="{ink}" stroke-width="2"/>'
        s += f'<ellipse cx="60" cy="60" rx="40" ry="22" fill="none" stroke="{ink}" stroke-width="1.2" stroke-dasharray="1 4.5" stroke-linecap="round"/>'
        for i in range(8):
            s += f'<ellipse cx="60" cy="50" rx="3.6" ry="9" fill="{b}" stroke="{ink}" stroke-width="1.1" transform="rotate({i*45} 60 60)"/>'
        s += f'<circle cx="60" cy="60" r="3.4" fill="{ink}"/></g>'
        return s
    if kind == 'anarsa':
        s = ''
        for i in range(16):
            ang = i * math.pi / 8
            s += f'<circle cx="{60+37*math.cos(ang):.1f}" cy="{60+37*math.sin(ang):.1f}" r="6" fill="{a}" stroke="{ink}" stroke-width="1.6"/>'
        s += f'<circle cx="60" cy="60" r="37" fill="{a}"/>'
        s += f'<circle cx="60" cy="60" r="27" fill="none" stroke="{ink}" stroke-width="1.1" stroke-dasharray="1 4.5" stroke-linecap="round"/>'
        s += dotsvg(dots(60, 60, 24, 46), 1.4, ink)
        s += f'<circle cx="60" cy="60" r="5" fill="{b}" stroke="{ink}" stroke-width="1.2"/>'
        return s
    if kind == 'shakarpara':
        return (diamond(40, 54, 26, 19, a, ink, rot=-12) + diamond(78, 50, 26, 19, b, ink, rot=10) +
                diamond(58, 80, 26, 19, a, ink, rot=-3))
    if kind == 'nimki':
        return (diamond(38, 48, 20, 15, c, ink, slit=True, rot=-14) + diamond(80, 44, 20, 15, c, ink, slit=True, rot=12) +
                diamond(52, 76, 20, 15, c, ink, slit=True, rot=4) + diamond(90, 82, 17, 13, c, ink, slit=True, rot=-18))
    if kind == 'laddoo':
        s = f'<circle cx="80" cy="54" r="26" fill="{b}" stroke="{ink}" stroke-width="2"/>'
        s += dotsvg(dots(80, 54, 21, 16, 1), 1.3, ink)
        s += f'<circle cx="50" cy="70" r="32" fill="{a}" stroke="{ink}" stroke-width="2"/>'
        s += dotsvg(dots(50, 70, 26, 26), 1.4, ink)
        s += dotsvg(dots(50, 70, 22, 8, 2), 2.4, c)
        s += f'<ellipse cx="50" cy="40" rx="8" ry="4.5" fill="{c}" stroke="{ink}" stroke-width="1.4" transform="rotate(-20 50 40)"/>'
        return s
    if kind == 'sattu':
        s = f'<path d="M24,64 C30,28 90,28 96,64 Z" fill="{b}" stroke="{ink}" stroke-width="2" stroke-linejoin="round"/>'
        s += dotsvg(dots(60, 54, 26, 24), 1.2, ink)
        s += f'<path d="M16,62 H104 C104,92 84,106 60,106 C36,106 16,92 16,62 Z" fill="{a}" stroke="{ink}" stroke-width="2" stroke-linejoin="round"/>'
        s += f'<path d="M30,76 H90" stroke="{ink}" stroke-width="1.2" stroke-dasharray="1 5" stroke-linecap="round"/>'
        s += f'<line x1="44" y1="106" x2="76" y2="106" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>'
        return s

def snack(kind, P, size=120, label=None):
    lab = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg viewBox="0 0 120 120" width="{size}" height="{size}" {lab}>{snack_inner(kind, P)}</svg>'

def stitch(color, w='100%', gap='10 8', sw=2, h=12, rows=2):
    s = f'<svg width="{w}" height="{h}" aria-hidden="true" style="display:block">'
    for r in range(rows):
        y = 3 + r * 6
        off = 0 if r == 0 else 9
        s += f'<line x1="0" y1="{y}" x2="100%" y2="{y}" stroke="{color}" stroke-width="{sw}" stroke-dasharray="{gap}" stroke-dashoffset="{off}" stroke-linecap="round"/>'
    return s + '</svg>'

def cart_icon(color):
    return (f'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M3 4h2.2l2 11h10.6l1.8-8H6.4"/><circle cx="9.5" cy="19.5" r="1.3"/><circle cx="17" cy="19.5" r="1.3"/></svg>')

def fish(x, y, s, flip, fill, ink, acc, paper):
    sc = -s if flip else s
    g = f'<g transform="translate({x} {y}) scale({sc} {s})" stroke-linejoin="round" stroke-linecap="round">'
    g += f'<path d="M0,0 C30,-40 100,-40 140,0 C100,40 30,40 0,0 Z" fill="{fill}" stroke="{ink}" stroke-width="2.4"/>'
    g += f'<path d="M140,0 L184,-28 Q170,0 184,28 Z" fill="{acc}" stroke="{ink}" stroke-width="2.4"/>'
    g += f'<path d="M64,-31 Q84,-62 112,-28" fill="{acc}" stroke="{ink}" stroke-width="2.2"/>'
    g += f'<path d="M72,31 Q86,52 106,28" fill="{acc}" stroke="{ink}" stroke-width="2.2"/>'
    g += f'<path d="M50,-25 Q64,0 50,25" fill="none" stroke="{paper}" stroke-width="2"/>'
    for row, yy in enumerate((-15, 0, 15)):
        for i in range(5):
            xx = 66 + i * 14 + (7 if row == 1 else 0)
            g += f'<path d="M{xx},{yy-6} q7,6 0,12" fill="none" stroke="{paper}" stroke-width="1.4"/>'
    g += f'<circle cx="24" cy="-5" r="6" fill="{paper}" stroke="{ink}" stroke-width="1.8"/><circle cx="24" cy="-5" r="2.4" fill="{ink}"/>'
    g += f'<path d="M6,10 Q14,16 22,10" fill="none" stroke="{ink}" stroke-width="1.6"/>'
    return g + '</g>'

def sun(cx, cy, r, fill, ink, ring, n=24):
    s = ''
    for i in range(n):
        a = math.radians(i * 360 / n)
        d = math.radians(360 / n / 2.6)
        p = [(cx + r * 1.06 * math.cos(a - d), cy + r * 1.06 * math.sin(a - d)),
             (cx + r * 1.5 * math.cos(a), cy + r * 1.5 * math.sin(a)),
             (cx + r * 1.06 * math.cos(a + d), cy + r * 1.06 * math.sin(a + d))]
        s += f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{fill if i%2==0 else ring}" stroke="{ink}" stroke-width="1.6" stroke-linejoin="round"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{ink}" stroke-width="2.6"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*.72}" fill="none" stroke="{ink}" stroke-width="1.4" stroke-dasharray="1 5" stroke-linecap="round"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r*.32}" fill="{ring}" stroke="{ink}" stroke-width="2"/>'
    return s

def lotus(cx, cy, s, a, b, ink, leaf):
    g = ''
    for side in (-1, 1):
        g += f'<path d="M{cx},{cy} C{cx+side*40*s},{cy-4*s} {cx+side*84*s},{cy+2*s} {cx+side*104*s},{cy-22*s} C{cx+side*84*s},{cy+26*s} {cx+side*34*s},{cy+24*s} {cx},{cy} Z" fill="{leaf}" stroke="{ink}" stroke-width="2" stroke-linejoin="round"/>'
        g += f'<path d="M{cx+side*8*s},{cy+2*s} Q{cx+side*56*s},{cy+4*s} {cx+side*92*s},{cy-16*s}" fill="none" stroke="{ink}" stroke-width="1.2" stroke-dasharray="1 5" stroke-linecap="round"/>'
    for i, ang in enumerate((-72, 72, -38, 38, 0)):
        col = a if i % 2 == 0 else b
        g += f'<ellipse cx="{cx}" cy="{cy-34*s}" rx="{15*s}" ry="{36*s}" fill="{col}" stroke="{ink}" stroke-width="2" transform="rotate({ang} {cx} {cy})"/>'
    g += f'<path d="M{cx},{cy-60*s} V{cy-14*s}" stroke="{ink}" stroke-width="1.2" stroke-dasharray="1 5" stroke-linecap="round"/>'
    return g

def alpona(cx, cy, R, col, sw=2):
    s = f'<g fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round">'
    s += f'<circle cx="{cx}" cy="{cy}" r="{R}"/><circle cx="{cx}" cy="{cy}" r="{R*.9}" stroke-dasharray="1 7"/>'
    for i in range(12):
        s += f'<path d="M{cx},{cy-R*.46} Q{cx+R*.15},{cy-R*.68} {cx},{cy-R*.84} Q{cx-R*.15},{cy-R*.68} {cx},{cy-R*.46} Z" transform="rotate({i*30} {cx} {cy})"/>'
    for i in range(8):
        s += f'<path d="M{cx},{cy-R*.16} Q{cx+R*.08},{cy-R*.28} {cx},{cy-R*.38} Q{cx-R*.08},{cy-R*.28} {cx},{cy-R*.16} Z" transform="rotate({i*45+22.5} {cx} {cy})"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{R*.1}"/></g>'
    for i in range(24):
        a = math.radians(i * 15)
        s += f'<circle cx="{cx+R*.95*math.cos(a):.1f}" cy="{cy+R*.95*math.sin(a):.1f}" r="1.6" fill="{col}"/>'
    return s

def sari_band(h, red, light, gold, pid):
    return (f'<svg width="100%" height="{h}" aria-hidden="true" style="display:block"><defs><pattern id="{pid}" width="30" height="{h}" patternUnits="userSpaceOnUse">'
            f'<line x1="0" y1="5" x2="30" y2="5" stroke="{light}" stroke-width="2"/><line x1="0" y1="10" x2="30" y2="10" stroke="{gold}" stroke-width="1"/>'
            f'<polygon points="15,{h/2-8} 23,{h/2} 15,{h/2+8} 7,{h/2}" fill="none" stroke="{light}" stroke-width="1.6"/><circle cx="15" cy="{h/2}" r="2" fill="{gold}"/>'
            f'<line x1="0" y1="{h-10}" x2="30" y2="{h-10}" stroke="{gold}" stroke-width="1"/><line x1="0" y1="{h-5}" x2="30" y2="{h-5}" stroke="{light}" stroke-width="2"/></pattern></defs>'
            f'<rect width="100%" height="{h}" fill="{red}"/><rect width="100%" height="{h}" fill="url(#{pid})"/></svg>')

def sari_side(w, red, light, gold, pid):
    return (f'<svg width="100%" height="100%" aria-hidden="true" style="display:block;position:absolute;inset:0"><defs><pattern id="{pid}" width="{w}" height="30" patternUnits="userSpaceOnUse">'
            f'<line x1="5" y1="0" x2="5" y2="30" stroke="{light}" stroke-width="2"/><line x1="10" y1="0" x2="10" y2="30" stroke="{gold}" stroke-width="1"/>'
            f'<polygon points="{w/2},7 {w/2+8},15 {w/2},23 {w/2-8},15" fill="none" stroke="{light}" stroke-width="1.6"/><circle cx="{w/2}" cy="15" r="2" fill="{gold}"/>'
            f'<line x1="{w-10}" y1="0" x2="{w-10}" y2="30" stroke="{gold}" stroke-width="1"/><line x1="{w-5}" y1="0" x2="{w-5}" y2="30" stroke="{light}" stroke-width="2"/></pattern></defs>'
            f'<rect width="100%" height="100%" fill="{red}"/><rect width="100%" height="100%" fill="url(#{pid})"/></svg>')

SNACKS = [
 dict(k='thekua', name='Thekua', origin='Bihar. Wheat, jaggery and ghee, pressed with a wooden mould. Made for Chhath, eaten all year.', price='₹91'),
 dict(k='anarsa', name='Anarsa', origin='Bihar and Bengal. Rice and jaggery, rolled in poppy seeds. A winter sweet.', price='₹69'),
 dict(k='shakarpara', name='Shakarpara', origin='Across the east. Crisp, lightly sweet, always next to a cup of tea.', price='₹56'),
 dict(k='nimki', name='Nimki', origin='Bengal and Bihar. Light, flaky and salted. Dry enough to carry anywhere.', price='₹69'),
 dict(k='laddoo', name='Makhana Dryfruit Laddoo', origin='Mithila, where makhana grows. Soft, nutty and only a little sweet.', price='₹101'),
 dict(k='sattu', name='Chana Sattu', origin='Bihar and Jharkhand. Roasted gram, ground fine. Stir it into water or roll it into litti.', price='₹91'),
]

def page(title, h, helmet_css, fonts, body):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&amp;display=swap">
<style>
{helmet_css}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''

def slot(label, ratio, bg, fg, extra=''):
    return (f'<div data-picture-slot style="width:100%;aspect-ratio:{ratio};background:{bg};color:{fg};display:flex;align-items:center;justify-content:center;'
            f'text-align:center;font-size:15px;line-height:1.4;padding:16px;box-sizing:border-box;{extra}">{label}</div>')

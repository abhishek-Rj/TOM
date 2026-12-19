import json
from lib import page, cart_icon, SNACKS, sari_band
from lib2 import FILTER
from portraits import group_svg
import d2
WHITE=d2.WHITE; WARM=d2.WARM; INK=d2.INK; RED=d2.RED; GOLD=d2.GOLD; SOFT=d2.SOFT; RULE=d2.RULE
SER=d2.SER; SAN=d2.SAN
PH=json.load(open('photos.json'))

def photo(k,size,alt):
    return (f'<div style="width:{size}px;height:{size}px;border-radius:50%;border:1px solid {RED};padding:4px;box-sizing:border-box;background:{WHITE};flex:none">'
            f'<img src="{PH[k]}" alt="{alt}" style="display:block;width:100%;height:100%;border-radius:50%;object-fit:cover"/></div>')

def strip(pid,w=18):
    # thin sari strip, full height, for phone
    return (f'<svg width="{w}" height="100%" aria-hidden="true" style="display:block;position:absolute;inset:0"><defs><pattern id="{pid}" width="{w}" height="26" patternUnits="userSpaceOnUse">'
            f'<line x1="3" y1="0" x2="3" y2="26" stroke="{WHITE}" stroke-width="1.6"/><line x1="{w-3}" y1="0" x2="{w-3}" y2="26" stroke="{WHITE}" stroke-width="1.6"/>'
            f'<line x1="5.5" y1="0" x2="5.5" y2="26" stroke="{GOLD}" stroke-width=".8"/><line x1="{w-5.5}" y1="0" x2="{w-5.5}" y2="26" stroke="{GOLD}" stroke-width=".8"/>'
            f'<polygon points="{w/2},8 {w/2+4},13 {w/2},18 {w/2-4},13" fill="none" stroke="{WHITE}" stroke-width="1.3"/><circle cx="{w/2}" cy="13" r="1.3" fill="{GOLD}"/></pattern></defs>'
            f'<rect width="100%" height="100%" fill="{RED}"/><rect width="100%" height="100%" fill="url(#{pid})"/></svg>')

def ring(w,h,t,pid):
    # sari border wrapped around a rectangle, thickness t
    H=(f'<pattern id="{pid}h" width="22" height="{t}" patternUnits="userSpaceOnUse"><line x1="0" y1="1.8" x2="22" y2="1.8" stroke="{WHITE}" stroke-width="1.4"/>'
       f'<line x1="0" y1="{t-1.8}" x2="22" y2="{t-1.8}" stroke="{WHITE}" stroke-width="1.4"/><polygon points="11,{t/2-3.4} 14.4,{t/2} 11,{t/2+3.4} 7.6,{t/2}" fill="none" stroke="{WHITE}" stroke-width="1.1"/><circle cx="11" cy="{t/2}" r="1" fill="{GOLD}"/></pattern>')
    V=(f'<pattern id="{pid}v" width="{t}" height="22" patternUnits="userSpaceOnUse"><line x1="1.8" y1="0" x2="1.8" y2="22" stroke="{WHITE}" stroke-width="1.4"/>'
       f'<line x1="{t-1.8}" y1="0" x2="{t-1.8}" y2="22" stroke="{WHITE}" stroke-width="1.4"/><polygon points="{t/2-3.4},11 {t/2},14.4 {t/2+3.4},11 {t/2},7.6" fill="none" stroke="{WHITE}" stroke-width="1.1"/><circle cx="{t/2}" cy="11" r="1" fill="{GOLD}"/></pattern>')
    def nest(x,y,ww,hh,pat):
        return f'<svg x="{x}" y="{y}" width="{ww}" height="{hh}"><rect width="100%" height="100%" fill="{RED}"/><rect width="100%" height="100%" fill="url(#{pid}{pat})"/></svg>'
    return (f'<svg width="100%" height="100%" aria-hidden="true" style="position:absolute;inset:0;display:block"><defs>{H}{V}</defs>'
            f'<rect width="100%" height="100%" fill="{RED}"/></svg>')

def ring_svg(w,h,t,pid):
    H=(f'<pattern id="{pid}h" width="22" height="{t}" patternUnits="userSpaceOnUse"><line x1="0" y1="1.8" x2="22" y2="1.8" stroke="{WHITE}" stroke-width="1.4"/>'
       f'<line x1="0" y1="{t-1.8}" x2="22" y2="{t-1.8}" stroke="{WHITE}" stroke-width="1.4"/><polygon points="11,{t/2-3.4} 14.4,{t/2} 11,{t/2+3.4} 7.6,{t/2}" fill="none" stroke="{WHITE}" stroke-width="1.1"/><circle cx="11" cy="{t/2}" r="1" fill="{GOLD}"/></pattern>')
    V=(f'<pattern id="{pid}v" width="{t}" height="22" patternUnits="userSpaceOnUse"><line x1="1.8" y1="0" x2="1.8" y2="22" stroke="{WHITE}" stroke-width="1.4"/>'
       f'<line x1="{t-1.8}" y1="0" x2="{t-1.8}" y2="22" stroke="{WHITE}" stroke-width="1.4"/><polygon points="{t/2-3.4},11 {t/2},14.4 {t/2+3.4},11 {t/2},7.6" fill="none" stroke="{WHITE}" stroke-width="1.1"/><circle cx="{t/2}" cy="11" r="1" fill="{GOLD}"/></pattern>')
    return H,V

BAR_W=342
COMPACT_W=296
def burger(color=RED):
    return (f'<span aria-hidden="true" style="display:flex;flex-direction:column;gap:5px;width:24px">'
            + ''.join(f'<i style="display:block;height:2px;background:{color}"></i>' for _ in range(3)) + '</span>')
def close_x(color=RED):
    return (f'<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5L19 19M19 5L5 19" stroke="{color}" stroke-width="2" stroke-linecap="square"/></svg>')

def float_bar(h_total, inner, pid, t=8, BAR_W=342):
    """Floating bar wrapped in a sari frame. Frame is drawn with four nested svgs, inner panel is blurred."""
    H,V=ring_svg(BAR_W,h_total,t,pid)
    def nest(x,y,w,h,pat):
        return f'<svg x="{x}" y="{y}" width="{w}" height="{h}"><rect width="100%" height="100%" fill="{RED}"/><rect width="100%" height="100%" fill="url(#{pid}{pat})"/></svg>'
    frame=(f'<svg width="{BAR_W}" height="{h_total}" aria-hidden="true" style="position:absolute;inset:0;display:block"><defs>{H}{V}</defs>'
           + nest(0,0,BAR_W,t,'h') + nest(0,h_total-t,BAR_W,t,'h') + nest(0,t,t,h_total-2*t,'v') + nest(BAR_W-t,t,t,h_total-2*t,'v') + '</svg>')
    return (f'<div style="position:absolute;top:10px;left:{(390-BAR_W)//2}px;width:{BAR_W}px;height:{h_total}px;z-index:5;outline:1px solid {WHITE}">{frame}'
            f'<div style="position:absolute;left:{t}px;right:{t}px;top:{t}px;bottom:{t}px;background:rgba(255,252,245,.78);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);overflow:hidden">{inner}</div></div>')

def logo(sz): return f'<span style="font-family:\'Kaushan Script\',cursive;font-size:{sz}px;line-height:1;color:{RED}">Taste of Mom</span>'

def frame(body):
    return (f'<div style="position:relative;width:100%;height:844px;overflow:hidden;background:{WHITE};color:{INK};font-family:{SAN}">'
            f'<div style="position:absolute;left:0;top:0;bottom:0;width:18px;z-index:6">{strip("ml")}</div>'
            f'<div style="position:absolute;right:0;top:0;bottom:0;width:18px;z-index:6">{strip("mr")}</div>{body}</div>')

# ---------- screen 1: top of page ----------
def screen1():
    labels=[('thekua','Thekua'),('anarsa','Anarsa'),('shakarpara','Shakarpara'),('nimki','Nimki'),('laddoo','Laddoo'),('sattu','Sattu')]
    grid=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px">{photo(k,88,n)}<span style="font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:{SOFT};font-weight:500">{n}</span></div>' for k,n in labels)
    bg=d2.print_bg('mhp').replace('margin-left:-664px','margin-left:-664px;opacity:.6;transform:scale(.8);transform-origin:50% 0')
    body=f'''<div style="position:absolute;left:18px;right:18px;top:0;bottom:0;overflow:hidden">
<header style="position:relative;z-index:2;height:64px;display:flex;align-items:center;justify-content:space-between;padding:0 8px 0 14px;background:{WHITE}">{logo(32)}<button aria-label="Open menu" style="all:unset;cursor:pointer;display:flex;align-items:center;justify-content:center;width:48px;height:48px">{burger()}</button></header>
<div style="position:relative;z-index:2">{sari_band(26,RED,WHITE,GOLD,'mb1')}</div>
<div style="position:relative;overflow:hidden;height:754px">{bg}
<section style="position:relative;padding:34px 16px 0;display:flex;flex-direction:column;align-items:center;text-align:center;gap:18px">
<p style="margin:0;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:{RED};font-weight:600">Homemade in Bihar, Bengal and Odisha</p>
<h1 style="margin:0;font-family:{SER};font-weight:400;font-size:44px;line-height:1.06">Made at home in Bihar. Sent to yours.</h1>
<p style="margin:0;font-size:17px;line-height:1.6;color:{SOFT}">Thekua, anarsa, shakarpara and laddoo, made by village women from recipes their mothers taught them. Packs start at ₹56.</p>
<a href="#" style="display:flex;align-items:center;justify-content:center;width:100%;height:52px;background:{RED};color:{WHITE};font-size:16px;font-weight:600;margin-top:4px">See the snacks</a>
<a href="#" style="font-size:16px;font-weight:600;color:{RED};text-decoration:underline;text-underline-offset:5px;padding:10px 0">Know our story</a>
<div style="width:100%;margin-top:6px;border-top:1px solid {RED};padding-top:22px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px 8px">{grid}</div>
</section></div></div>'''
    return frame(body)

# ---------- scrolled content (shared by screens 2 and 3) ----------
def scrolled_content():
    rows=''.join(f'''<article style="display:grid;grid-template-columns:88px minmax(0,1fr);gap:18px;align-items:center;padding:20px 0;border-top:1px solid {RULE}">
{photo(s["k"],88,s["name"])}<div style="display:flex;flex-direction:column;gap:5px"><h3 style="margin:0;font-family:{SER};font-weight:400;font-size:22px;line-height:1.15">{s["name"]}</h3>
<p style="margin:0;font-size:14px;line-height:1.5;color:{SOFT}">{s["origin"]}</p>
<div style="display:flex;align-items:center;gap:16px"><span style="font-family:{SER};font-size:17px;color:{RED}">{s["price"]}</span><a href="#" style="font-size:14px;font-weight:600;color:{RED};text-decoration:underline;text-underline-offset:4px;padding:6px 0">Add to cart</a></div></div></article>''' for s in (SNACKS[0],SNACKS[1],SNACKS[4]))
    return f'''<div style="position:absolute;left:18px;right:18px;top:0;bottom:0;overflow:hidden">
<div style="transform:translateY(-70px)">
<section style="background:{WARM};padding:96px 20px 32px;display:flex;flex-direction:column;gap:20px;align-items:center;text-align:center">
<h2 style="margin:0;font-family:{SER};font-weight:400;font-size:34px;line-height:1.1">Made by hand, the way your grandmother would.</h2>
<p style="margin:0;font-size:16px;line-height:1.65;color:{SOFT}">The women who cook for us learned from their mothers, who learned from theirs. Every batch is made in a home kitchen with ghee, jaggery and patience, then packed fresh and sent to you.</p>
<div style="width:100%;padding:8px;border:1px solid {RED};background:{WHITE};box-sizing:border-box"><div style="aspect-ratio:16 / 8">{group_svg('Three women shaping thekua')}</div></div>
</section>
{sari_band(18,RED,WHITE,GOLD,'mb2')}
<section style="padding:44px 18px 0"><div style="display:flex;flex-direction:column;gap:6px;margin-bottom:22px"><h2 style="margin:0;font-family:{SER};font-weight:400;font-size:34px;line-height:1.1">What our people love most</h2>
<a href="#" style="font-size:15px;font-weight:600;color:{RED};text-decoration:underline;text-underline-offset:5px;padding:6px 0;align-self:flex-start">See all snacks</a></div>{rows}</section>
</div></div>'''

def screen2():
    inner=f'<div style="height:100%;display:flex;align-items:center;justify-content:space-between;padding:0 4px 0 14px">{logo(26)}<button aria-label="Open menu" style="all:unset;display:flex;align-items:center;justify-content:center;width:44px;height:40px">{burger()}</button></div>'
    return frame(scrolled_content()+float_bar(56,inner,'fb2',BAR_W=COMPACT_W))

def screen3():
    links=['Home','About Us','Products','Membership','Contact']
    lis=''.join(f'<a href="#" style="display:flex;align-items:center;justify-content:space-between;font-family:{SER};font-size:30px;line-height:1.1;color:{INK};padding:15px 0;border-top:1px solid {RULE}">{t}<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l8 8-8 8" fill="none" stroke="{RED}" stroke-width="2" stroke-linecap="square"/></svg></a>' for t in links)
    inner=f'''<div style="height:100%;display:flex;flex-direction:column">
<div style="height:40px;flex:none;display:flex;align-items:center;justify-content:space-between;padding:0 4px 0 14px;margin-top:0">{logo(26)}<button aria-label="Close menu" style="all:unset;display:flex;align-items:center;justify-content:center;width:44px;height:40px">{close_x()}</button></div>
<nav aria-label="Main" style="padding:10px 18px 0;display:flex;flex-direction:column">{lis}
<a href="#" style="display:flex;align-items:center;justify-content:space-between;font-family:{SER};font-size:30px;line-height:1.1;color:{INK};padding:15px 0;border-top:1px solid {RULE};border-bottom:1px solid {RULE}">Cart{cart_icon(RED).replace('width="22" height="22"','width="26" height="26"')}</a></nav>
<div style="padding:18px 18px 0"><a href="#" style="display:flex;align-items:center;justify-content:center;height:52px;background:{RED};color:{WHITE};font-size:16px;font-weight:600">See the snacks</a></div></div>'''
    veil=f'<div style="position:absolute;inset:0;z-index:4;background:rgba(255,252,245,.55);-webkit-backdrop-filter:blur(5px);backdrop-filter:blur(5px)"></div>'
    return frame(scrolled_content()+veil+float_bar(540,inner,'fb3'))

fonts="family=Young+Serif&amp;family=Geist:wght@400;500;600;700&amp;family=Kaushan+Script"
css="body{margin:0}a{text-decoration:none;color:inherit}button{font:inherit}"
for name,fn,t in [('Mobile1Top',screen1,'Mobile 1, top of page'),('Mobile2Scrolled',screen2,'Mobile 2, scrolled, floating bar'),('Mobile3Menu',screen3,'Mobile 3, menu open')]:
    html=page('Taste of Mom, '+t,844,css,fonts,fn()).replace('"width":1440','"width":390')
    open(f'project/{name}.dc.html','w').write(html)
print('ok')

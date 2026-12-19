from lib import *
from lib2 import snack2, inner, FILTER
from portraits import portrait_svg, group_svg

WHITE='#FFFCF5'; WARM='#F6EEDD'; INK='#201915'; RED='#A3261D'; GOLD='#C79A2B'; INDIGO='#26346B'; SOFT='#52443A'; LEAF='#4F7A3B'; TERRA='#B4502F'; TURM='#E3A71F'; RULE='#E3D2C4'
P = dict(ink=INK, a='#F0D58A', b='#E3A71F', c='#F4E3B2')
import json
PH=json.load(open('photos.json'))
def photo(k,size,alt):
    return (f'<div style="width:{size}px;height:{size}px;border-radius:50%;border:1px solid {RED};padding:5px;box-sizing:border-box;background:{WHITE};flex:none">'
            f'<img src="{PH[k]}" alt="{alt}" width="{size-12}" height="{size-12}" style="display:block;width:100%;height:100%;border-radius:50%;object-fit:cover"/></div>')
SER="'Young Serif',serif"; SAN="'Geist',sans-serif"


def print_bg(pid):
    import random, math
    rnd=random.Random(11)
    W,H=1328,1000
    kinds=['jalebi','laddoo','fafda','khaja','rasgulla','tilkut','chai','thekua','shakarpara','anarsa','nimki']
    D=150
    pts=[]
    tries=0
    while tries<6000:
        tries+=1
        x=rnd.uniform(0,W); y=rnd.uniform(0,H)
        if all((x-px)**2+(y-py)**2>=D*D for px,py in pts): pts.append((x,y))
    defs=''.join(f'<g id="{pid}-{k}">{inner(k,True)}</g>' for k in kinds+['marigold'])
    g=''
    bag=[]
    last=None
    for x,y in pts:
        if not bag:
            bag=kinds[:]; rnd.shuffle(bag)
            if bag[-1]==last: bag.reverse()
        k=bag.pop(); last=k
        s=rnd.uniform(.62,.86); r=rnd.uniform(-28,28)
        g+=f'<use href="#{pid}-{k}" transform="translate({x-60*s:.0f} {y-60*s:.0f}) rotate({r:.0f} {60*s:.0f} {60*s:.0f}) scale({s:.2f})"/>'
    # fillers: small marigolds and diamonds placed in the gaps
    fill=[]
    for _ in range(4000):
        x=rnd.uniform(0,W); y=rnd.uniform(0,H)
        if all((x-px)**2+(y-py)**2>=88*88 for px,py in pts+fill):
            fill.append((x,y))
        if len(fill)>=70: break
    for i,(x,y) in enumerate(fill):
        if i%3==0:
            s=rnd.uniform(.24,.34)
            g+=f'<use href="#{pid}-marigold" transform="translate({x-60*s:.0f} {y-60*s:.0f}) rotate({rnd.randint(0,60)} {60*s:.0f} {60*s:.0f}) scale({s:.2f})"/>'
        else:
            q=rnd.uniform(4,7)
            g+=f'<polygon points="{x:.0f},{y-q:.0f} {x+q:.0f},{y:.0f} {x:.0f},{y+q:.0f} {x-q:.0f},{y:.0f}" fill="none" stroke="#E3CBBB" stroke-width="1.4"/>'
    return (f'<svg aria-hidden="true" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:50%;top:0;margin-left:{-W//2}px"><defs>{FILTER}{defs}</defs>{g}</svg>')

def nav():
    l=lambda t:f'<a href="#" style="font-size:17px;color:{INK};padding:12px 6px">{t}</a>'
    return f'''<header style="display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:96px;padding:0 24px">
<nav aria-label="Main" style="display:flex;gap:36px">{l('Home')}{l('About Us')}{l('Products')}</nav>
<a href="#" aria-label="Taste of Mom, home" style="font-family:'Kaushan Script',cursive;font-size:46px;color:{RED};line-height:1">Taste of Mom</a>
<nav aria-label="Secondary" style="display:flex;gap:36px;justify-content:flex-end;align-items:center">{l('Membership')}{l('Contact')}<a href="#" aria-label="Cart" style="display:flex;align-items:center;justify-content:center;width:44px;height:44px;border:1px solid {INK}33;border-radius:50%;color:{INK}">{cart_icon(INK)}</a></nav>
</header>'''

def snack_row():
    names=[('thekua','Thekua'),('anarsa','Anarsa'),('shakarpara','Shakarpara'),('nimki','Nimki'),('laddoo','Laddoo'),('sattu','Sattu')]
    cells=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px">{photo(k,124,n)}<span style="font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:{SOFT};font-weight:500">{n}</span></div>' for k,n in names)
    return f'<div style="display:flex;justify-content:space-between;align-items:flex-start;padding:36px 8px 0">{cells}</div>'

def item(sn, last):
    ring=(f'<svg viewBox="0 0 160 160" width="152" height="152" aria-hidden="true" style="position:absolute;inset:0"><circle cx="80" cy="80" r="76" fill="{WARM}"/>'
          f'<circle cx="80" cy="80" r="76" fill="none" stroke="{RED}" stroke-width="2"/><circle cx="80" cy="80" r="70" fill="none" stroke="{RED}" stroke-width="1" stroke-dasharray="1 5" stroke-linecap="round"/></svg>')
    return f'''<article style="display:grid;grid-template-columns:152px minmax(0,1fr);gap:32px;align-items:center;padding:32px 0;border-top:1px solid {RULE}">
<div style="position:relative;width:152px;height:152px;display:flex;align-items:center;justify-content:center"><div style="position:relative;display:flex">{photo(sn["k"],152,sn["name"])}</div></div>
<div style="display:flex;flex-direction:column;gap:8px">
<h3 style="margin:0;font-family:{SER};font-weight:400;font-size:30px;line-height:1.15;color:{INK}">{sn["name"]}</h3>
<p style="margin:0;font-size:17px;line-height:1.55;color:{SOFT}">{sn["origin"]}</p>
<div style="display:flex;align-items:center;gap:22px;margin-top:2px"><span style="font-family:{SER};font-size:20px;color:{RED}">{sn["price"]}</span><a href="#" style="font-size:16px;font-weight:600;color:{RED};text-decoration:underline;text-underline-offset:5px;padding:12px 0">Add to cart</a></div>
</div></article>'''

def person(i, name, line, top=0):
    return f'''<figure style="margin:0;margin-top:{top}px;display:flex;flex-direction:column;gap:18px">
<div style="padding:10px;border:1px solid {RED};"><div style="aspect-ratio:3 / 4">{portrait_svg(i,name)}</div></div>
<figcaption style="font-size:17px;line-height:1.55;color:{SOFT}"><strong style="display:block;font-family:{SER};font-weight:400;font-size:22px;color:{INK};margin-bottom:4px">{name}</strong>{line}</figcaption></figure>'''

def build():
    left=left_items=''.join(item(s,False) for s in SNACKS[:3])
    right=''.join(item(s,False) for s in SNACKS[3:])
    body=f'''<div style="background:{WHITE};color:{INK};font-family:{SAN};display:flex;align-items:stretch">
<div style="width:56px;flex:none;position:relative">{sari_side(56,RED,WHITE,GOLD,'sl')}</div>
<div style="flex:1;min-width:0">
{nav()}
{sari_band(48,RED,WHITE,GOLD,'sb1')}

<div style="position:relative;overflow:hidden">{print_bg('hp')}
<section style="position:relative;max-width:1100px;margin:0 auto;padding:96px 0 104px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:28px">
<p style="margin:0;font-size:15px;letter-spacing:.16em;text-transform:uppercase;color:{RED};font-weight:600">Homemade in Bihar, Bengal and Odisha</p>
<h1 style="margin:0;font-family:{SER};font-weight:400;font-size:88px;line-height:1.04;color:{INK};max-width:960px">Made at home in Bihar. Sent to yours.</h1>
<p style="margin:0;font-size:21px;line-height:1.65;color:{SOFT};max-width:640px">Thekua, anarsa, shakarpara and laddoo, made by village women from recipes their mothers taught them. Packs start at ₹56.</p>
<div style="display:flex;align-items:center;gap:32px;margin-top:8px"><a href="#" style="display:inline-flex;align-items:center;height:56px;padding:0 34px;background:{RED};color:{WHITE};font-size:17px;font-weight:600">See the snacks</a><a href="#" style="font-size:17px;font-weight:600;color:{RED};text-decoration:underline;text-underline-offset:6px;padding:14px 0">Know our story</a></div>
<div style="width:100%;margin-top:56px;border-top:1px solid {RED};border-bottom:1px solid {RED};padding-bottom:36px">{snack_row()}</div>
</section></div>

<section style="background:{WARM};padding:120px 0">
<div style="max-width:760px;margin:0 auto;text-align:center;display:flex;flex-direction:column;gap:26px;align-items:center">
<p style="margin:0;font-size:15px;letter-spacing:.16em;text-transform:uppercase;color:{RED};font-weight:600">Our kitchens</p>
<h2 style="margin:0;font-family:{SER};font-weight:400;font-size:56px;line-height:1.1">Made by hand, the way your grandmother would.</h2>
<p style="margin:0;font-size:21px;line-height:1.7;color:{SOFT}">The women who cook for us learned from their mothers, who learned from theirs. Every batch is made in a home kitchen with ghee, jaggery and patience, then packed fresh and sent to you.</p></div>
<div style="max-width:1000px;margin:72px auto 0;padding:14px;border:1px solid {RED};background:{WHITE}"><div style="aspect-ratio:16 / 8">{group_svg('Sunita Devi, Kavita Kumari and Lakshmi Devi shaping thekua in Madhubani, Bihar')}</div></div>
<p style="max-width:760px;margin:36px auto 0;text-align:center;font-size:19px;line-height:1.65;color:{SOFT}">Sunita Devi, Kavita Kumari and Lakshmi Devi shaping thekua in Madhubani, Bihar. Ask them how much jaggery and they will say, enough.</p>
</section>
{sari_band(24,RED,WHITE,GOLD,'sb2')}

<section style="max-width:1100px;margin:0 auto;padding:120px 0 112px">
<div style="display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:48px">
<h2 style="margin:0;font-family:{SER};font-weight:400;font-size:56px;line-height:1.1">What our people love most</h2>
<a href="#" style="font-size:17px;font-weight:600;color:{RED};text-decoration:underline;text-underline-offset:6px;padding:12px 0">See all snacks</a></div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:72px;border-bottom:1px solid {RULE}"><div>{left}</div><div>{right}</div></div>
</section>

<section style="background:{WARM};padding:120px 0 128px">
<div style="max-width:1100px;margin:0 auto">
<div style="display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:72px;align-items:end;margin-bottom:80px">
<h2 style="margin:0;font-family:{SER};font-weight:400;font-size:60px;line-height:1.08">Every packet pays the woman who made it.</h2>
<p style="margin:0;font-size:20px;line-height:1.65;color:{SOFT}">When you buy a packet, the money goes back to the kitchen it came from. These are some of the kitchens.</p></div>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:56px;align-items:start">
{person(0,'Sunita Devi, Madhubani, Bihar','Makes the thekua. Has cooked this recipe for 22 years.')}
{person(1,'Kavita Kumari, Gaya, Bihar','Makes the laddoo. Learned it from her mother in law.',top=56)}
{person(2,'Lakshmi Devi, Bhagalpur, Bihar','Makes the anarsa for Diwali and for the rest of the year.',top=112)}
</div></div></section>

<section style="background:{RED};color:{WHITE};position:relative">
<div style="height:10px;border-bottom:1px solid {WHITE}66"></div>
<div style="max-width:900px;margin:0 auto;padding:104px 0 112px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:26px">
<h2 style="margin:0;font-family:{SER};font-weight:400;font-size:72px;line-height:1.05">Come and taste it.</h2>
<p style="margin:0;font-size:21px;line-height:1.6;max-width:600px">Pick a packet of thekua or shakarpara. It will be at your door in a few days, made by someone who has been making it for years.</p>
<a href="#" style="display:inline-flex;align-items:center;height:56px;padding:0 36px;background:{WHITE};color:{RED};font-size:17px;font-weight:700;margin-top:8px">Shop the snacks</a></div>
</section>
{sari_band(24,RED,WHITE,GOLD,'sb3')}
<footer style="padding:36px 40px;display:flex;align-items:center;justify-content:space-between;font-size:15px;color:{SOFT}"><span style="font-family:'Kaushan Script',cursive;font-size:30px;color:{RED}">Taste of Mom</span><span>Authentic East Indian snacks, made by village women.</span></footer>
</div>
<div style="width:56px;flex:none;position:relative">{sari_side(56,RED,WHITE,GOLD,'sr')}</div>
</div>'''
    css="body{margin:0}a{text-decoration:none;color:inherit}a:hover{opacity:.78}"
    return page('Taste of Mom, sari border direction', 4700, css, "family=Young+Serif&amp;family=Geist:wght@400;500;600;700&amp;family=Kaushan+Script", body)

open('project/SariBorder.dc.html','w').write(build())

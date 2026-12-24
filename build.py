import math, os, shutil
from xml.sax.saxutils import escape as e
SERIF="Georgia, 'Times New Roman', serif"; SANS="Inter, 'Segoe UI', Helvetica, Arial, sans-serif"
NAME="RAJ GAHOI"
STATS=[("164+","Merged PRs"),("35","Public repos"),("265","LeetCode"),("400+","Unit tests"),("5","Languages")]
WORK=[("Valkey GLIDE","Rust  ·  C++  ·  Linux Foundation",["Core contributor to the official multi-language driver:","WATCH abort handling, replica routing, telemetry."],"https://github.com/valkey-io/valkey-glide/pulls?q=is%3Apr+author%3ARajGahoi"),
 ("valkey-probe","Rust  ·  Go",["Cluster diagnostic CLI for hash-slot skew, key","imbalance and node health across 16,384 slots."],"https://github.com/RajGahoi/valkey-probe"),
 ("Python iCalendar","Python  ·  RFC 5545",["Serialization optimizations and vTimeZone fault","tolerance in the standard Python calendar library."],"https://github.com/PyCalendar/icalendar/pulls?q=is%3Apr+author%3ARajGahoi"),
 ("TrustNest","React  ·  TypeScript  ·  Node",["Verified property marketplace with a fraud-prevention","pipeline and trust scoring across 140+ listings."],"https://rajgahoi.github.io/trustnest/")]
ROMAN=["I","II","III","IV"]
STACK=[("Languages","Rust   ◆   C++   ◆   Python   ◆   Go   ◆   TypeScript   ◆   SQL"),("Infrastructure","Valkey   ◆   Redis   ◆   PostgreSQL   ◆   Docker   ◆   Kubernetes   ◆   Linux"),("Practice","gRPC   ◆   OpenTelemetry   ◆   FastAPI   ◆   React   ◆   GitHub Actions   ◆   PyTest")]
BUTTONS=[("github","GitHub","https://github.com/RajGahoi"),("linkedin","LinkedIn","https://www.linkedin.com/in/raj-gahoi/"),("leetcode","LeetCode","https://leetcode.com/u/raj_gahoi/"),("email","Email","mailto:gahoiraj01@gmail.com")]
THEMES={
 "emerald":dict(b0="#030F0B",b1="#0F2B22",tx="#F2ECDD",mu="#9FB3A8",hr="#2E4D40",g=("#F6E7BC","#CBA75B","#8E6C2C"),gold="#CBA75B",sh="#FFFFFF",glow=".22",cone="#FFFFFF",cop=".06",grain="1 1 1",gop=".10",green="#7FE0B0",foil=("#FFF4D6","#EBCB84","#B98B3C","#F6E0A4","#8C6527")),
 "midnight":dict(b0="#04070F",b1="#141D38",tx="#EEF1F8",mu="#98A2BC",hr="#2B3555",g=("#FFFFFF","#CBD3E6","#8390AE"),gold="#CBD3E6",sh="#FFFFFF",glow=".20",cone="#FFFFFF",cop=".07",grain="1 1 1",gop=".10",green="#7FE0B0",foil=("#FFFFFF","#DDE3F2","#9AA6C2","#EEF1FA","#6B7694")),
 "ivory":dict(b0="#F7F2E7",b1="#EBE3D0",tx="#1A1711",mu="#6C6556",hr="#D0C19B",g=("#D2B268","#A07C38","#6A4E1D"),gold="#9A7632",sh="#C9A25A",glow=".22",cone="#FFFFFF",cop=".75",grain="0 0 0",gop=".07",green="#2E9E6A",foil=("#E9C877","#C79A45","#8E6420","#DDB460","#5E4214"))}
def rosette(cx,cy,R,d,N,col,op,sw=.6):
    return "".join(f'<circle cx="{cx+d*math.cos(2*math.pi*k/N):.2f}" cy="{cy+d*math.sin(2*math.pi*k/N):.2f}" r="{R}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="{sw}"/>' for k in range(N))
def svg(K,w,h,body,label,extra="",css=""):
    r,g,b=K["grain"].split()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{e(label)}"><defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{K['b1']}"/><stop offset="1" stop-color="{K['b0']}"/></linearGradient>
<linearGradient id="gd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{K['g'][0]}"/><stop offset=".5" stop-color="{K['g'][1]}"/><stop offset="1" stop-color="{K['g'][2]}"/></linearGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{K['g'][0]}" stop-opacity=".9"/><stop offset=".3" stop-color="{K['g'][1]}" stop-opacity=".3"/><stop offset=".7" stop-color="{K['hr']}"/><stop offset="1" stop-color="{K['g'][1]}" stop-opacity=".5"/></linearGradient>
<radialGradient id="gl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{K['g'][1]}" stop-opacity="{K['glow']}"/><stop offset="1" stop-color="{K['g'][1]}" stop-opacity="0"/></radialGradient>
<radialGradient id="cone" cx=".5" cy="0" r=".9"><stop offset="0" stop-color="{K['cone']}" stop-opacity="{K['cop']}"/><stop offset="1" stop-color="{K['cone']}" stop-opacity="0"/></radialGradient>
<linearGradient id="fo" x1="0" y1="0" x2="0" y2="1">{foil(K)}</linearGradient><radialGradient id="dk" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="{K['b1']}"/><stop offset="1" stop-color="{K['b0']}"/></radialGradient>
<filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 {r}  0 0 0 0 {g}  0 0 0 0 {b}  1.1 0 0 0 -.42"/></filter>
<clipPath id="cp"><rect width="{w}" height="{h}" rx="14"/></clipPath>{extra}</defs><style>@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}{css}</style>
<rect width="{w}" height="{h}" rx="14" fill="url(#bg)"/><g clip-path="url(#cp)"><rect width="{w}" height="{h}" fill="url(#cone)"/></g>{body}<g clip-path="url(#cp)"><rect width="{w}" height="{h}" filter="url(#gr)" opacity="{K["gop"]}"/></g><rect x=".6" y=".6" width="{w-1.2}" height="{h-1.2}" rx="13.4" fill="none" stroke="url(#rim)" stroke-width="1.2"/></svg>'''
def caps(K,x,y,t,size=12,fill=None,anchor="start",ls=3.5):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{SANS}" font-size="{size}" font-weight="600" letter-spacing="{ls}" fill="{fill or K["mu"]}">{e(t.upper())}</text>'
def diamond(x,y,s): return f'<path transform="translate({x},{y})" d="M0 -{s}L{s} 0L0 {s}L-{s} 0Z" fill="url(#gd)"/>'
def rule(x,y,w,op=.75): return f'<rect x="{x}" y="{y-.5}" width="{w}" height="1" fill="url(#gd)" opacity="{op}"/>'

def hero(K):
    W,H=1200,676; cx,cy=600,288
    rot=lambda d,t,inner:f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="{d} {cx} {cy}" dur="{t}s" repeatCount="indefinite"/>{inner}</g>'
    corners="".join(f'<path d="M{x} {y+dy*26}L{x} {y}L{x+dx*26} {y}" fill="none" stroke="url(#gd)" stroke-width="1.6"/>' for x,y,dx,dy in [(12,12,1,1),(W-12,12,-1,1),(12,H-12,1,-1),(W-12,H-12,-1,-1)])
    ticks="".join(f'<line x1="{cx+170*math.cos(a):.1f}" y1="{cy+170*math.sin(a):.1f}" x2="{cx+(186 if i%6==0 else 178)*math.cos(a):.1f}" y2="{cy+(186 if i%6==0 else 178)*math.sin(a):.1f}" stroke="{K["gold"]}" stroke-opacity="{.9 if i%6==0 else .45}"/>' for i in range(180) for a in [math.radians(i*2)])
    nm=f'x="607" y="528" text-anchor="middle" font-family="{SERIF}" font-size="56" letter-spacing="15"'
    ex=f'<linearGradient id="sw" gradientUnits="userSpaceOnUse" x1="-500" y1="0" x2="-100" y2="0"><stop offset="0" stop-color="{K["sh"]}" stop-opacity="0"/><stop offset=".5" stop-color="{K["sh"]}" stop-opacity=".95"/><stop offset="1" stop-color="{K["sh"]}" stop-opacity="0"/><animate attributeName="x1" values="-500;1300;1300" keyTimes="0;.55;1" dur="10s" repeatCount="indefinite"/><animate attributeName="x2" values="-100;1700;1700" keyTimes="0;.55;1" dur="10s" repeatCount="indefinite"/></linearGradient>'
    body=f'''<g clip-path="url(#cp)"><ellipse cx="{cx}" cy="{cy}" rx="520" ry="330" fill="url(#gl)"/></g>
<rect x="22" y="22" width="{W-44}" height="{H-44}" rx="8" fill="none" stroke="{K['hr']}"/>{corners}
{caps(K,70,72,"Open to roles",10.5,K["tx"],ls=3)}<circle cx="56" cy="68" r="4" fill="{K['green']}"><animate attributeName="opacity" values="1;.35;1" dur="2.6s" repeatCount="indefinite"/></circle>{caps(K,1130,72,"Greater Noida, India",10.5,anchor="end",ls=3)}
<rect x="52" y="92" width="1096" height="1" fill="{K['hr']}"/>{diamond(600,92,3.5)}
{rot(360,420,rosette(cx,cy,108,57,84,K["gold"],.5))}{rot(-360,300,rosette(cx,cy,72,36,60,K["g"][0],.6))}{rot(360,600,ticks)}
<circle cx="{cx}" cy="{cy}" r="88" fill="url(#dk)" stroke="url(#gd)" stroke-width="1.6"/><circle cx="{cx}" cy="{cy}" r="82" fill="none" stroke="{K['hr']}"/>
<text x="{cx}" y="{cy+22}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="68" fill="{K['tx']}">RG</text>{diamond(cx,cy+46,3.5)}
<text {nm} fill="{K['tx']}">{NAME}</text><text {nm} fill="url(#sw)">{NAME}</text>
{rule(430,546,340)}{diamond(600,546,4)}
<text x="600" y="590" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="25" fill="{K['mu']}">Systems and distributed engineer</text>
{caps(K,600,628,"Valkey GLIDE contributor   ·   Rust   ·   C++   ·   Python",11,K["gold"],"middle",3.2)}'''
    return svg(K,W,H,body,"Raj Gahoi banner",ex)

def dials(K):
    W,H=1200,244; b=""
    for i,(n,l) in enumerate(STATS):
        cx=120+i*240; cy=110
        t="".join(f'<line x1="{cx+80*math.cos(a):.1f}" y1="{cy+80*math.sin(a):.1f}" x2="{cx+(90 if k%5==0 else 86)*math.cos(a):.1f}" y2="{cy+(90 if k%5==0 else 86)*math.sin(a):.1f}" stroke="{K["gold"]}" stroke-opacity="{.95 if k%5==0 else .45}"/>' for k in range(60) for a in [math.radians(k*6-90)])
        b+=f'<circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="{K["hr"]}"/>{t}<circle cx="{cx}" cy="{cy}" r="72" fill="url(#dk)" stroke="url(#gd)" stroke-width="1.3"/><circle cx="{cx}" cy="{cy}" r="66" fill="none" stroke="{K["hr"]}"/>{diamond(cx,cy-52,3)}'
        b+=f'<text x="{cx}" y="{cy+12}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="38" fill="{K["tx"]}">{e(n)}</text>'+caps(K,cx,cy+126,l,10.5,anchor="middle",ls=3)
    return svg(K,W,H,b,"Key metrics")

def header(K,eyebrow,title):
    b=caps(K,600,36,eyebrow,11.5,"url(#gd)","middle",4.5)+f'<text x="600" y="82" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="40" fill="{K["tx"]}">{e(title)}</text>'
    b+=rule(60,66,330)+rule(810,66,330)+diamond(60,66,3.5)+diamond(390,66,3)+diamond(810,66,3)+diamond(1140,66,3.5)
    return svg(K,1200,110,b,title)

def plaque(K,i,name,tags,desc):
    W,H=590,236
    b=f'<g clip-path="url(#cp)">{rosette(520,64,34,17,34,K["gold"],.5)}</g><circle cx="520" cy="64" r="58" fill="none" stroke="{K["hr"]}"/><circle cx="520" cy="64" r="17" fill="url(#dk)" stroke="url(#gd)"/><path transform="translate(520,64)" d="M-5 5L5 -5M0 -5H5V0" fill="none" stroke="{K["tx"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
    b+=f'<text x="38" y="66" font-family="{SERIF}" font-style="italic" font-size="30" fill="none" stroke="url(#gd)" stroke-width=".9">{ROMAN[i]}</text>'+caps(K,38+len(ROMAN[i])*18+22,62,tags,10,"url(#gd)",ls=2.6)
    b+=f'<text x="38" y="132" font-family="{SERIF}" font-style="italic" font-size="42" fill="{K["tx"]}">{e(name)}</text>'
    b+=rule(38,152,56)+f'<text x="38" y="184" font-family="{SANS}" font-size="15.5" fill="{K["mu"]}">{e(desc[0])}</text><text x="38" y="208" font-family="{SANS}" font-size="15.5" fill="{K["mu"]}">{e(desc[1])}</text>'
    return svg(K,W,H,b,name).replace('<clipPath id="cp"><rect width="1200"','<clipPath id="cp"><rect width="1200"')

def stack(K):
    b=""
    for i,(lab,line) in enumerate(STACK):
        y=44+i*76; b+=caps(K,600,y,lab,11,"url(#gd)","middle",4.5)+f'<text x="600" y="{y+34}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="25" fill="{K["tx"]}">{e(line).replace("◆","<tspan fill=%s%s%s font-size=%s14%s>◆</tspan>"%(chr(34),K["gold"],chr(34),chr(34),chr(34)))}</text>'
    return svg(K,1200,252,b,"Stack")

def button(K,label):
    w=176
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 48" width="{w}" height="48" role="img" aria-label="{label}"><defs><linearGradient id="gd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{K["g"][0]}"/><stop offset=".5" stop-color="{K["g"][1]}"/><stop offset="1" stop-color="{K["g"][2]}"/></linearGradient></defs><rect x=".5" y=".5" width="{w-1}" height="47" rx="23.5" fill="{K["b1"]}" stroke="url(#gd)"/>{caps(K,w/2-8,29,label,11.5,K["tx"],"middle",3)}<path transform="translate({w-34},24)" d="M-5 5L5 -5M0 -5H5V0" fill="none" stroke="{K["gold"]}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def footer(K):
    W,H=1200,320
    b=f'<g clip-path="url(#cp)"><ellipse cx="600" cy="120" rx="500" ry="220" fill="url(#gl)"/></g><rect x="22" y="22" width="{W-44}" height="{H-44}" rx="8" fill="none" stroke="{K["hr"]}"/>'
    b+=rosette(600,100,44,22,48,K["gold"],.55)+f'<circle cx="600" cy="100" r="70" fill="none" stroke="{K["hr"]}"/><circle cx="600" cy="100" r="30" fill="url(#dk)" stroke="url(#gd)"/><text x="600" y="108" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="24" fill="{K["tx"]}">RG</text>'
    b+=f'<text x="600" y="218" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="46" fill="{K["tx"]}">Let\'s build something fast and correct.</text>'
    b+=caps(K,600,262,"gahoiraj01@gmail.com",13.5,"url(#gd)","middle",4)+rule(480,277,240,.85)+diamond(600,277,3.5)
    return svg(K,W,H,b,"Contact")

import random
STACK=STACK+[("Pull requests to","Valkey   ◆   Uvicorn   ◆   Django REST framework   ◆   Pydantic-AI   ◆   ChromaDB")]
SPK="M0 -9Q0 0 9 0Q0 0 0 9Q0 0 -9 0Q0 0 0 -9Z"
def hero(K):
    W,H=1200,704; cx,cy=600,282; rnd=random.Random(8)
    dust=""
    for _ in range(26):
        d=rnd.uniform(7,13); b0=rnd.uniform(0,d)
        dust+=f'<circle cx="{rnd.randint(50,1150)}" cy="{rnd.randint(150,670)}" r="{rnd.uniform(.8,2):.1f}" fill="{K["gold"]}" opacity="0"><animateTransform attributeName="transform" type="translate" values="0 0;{rnd.randint(-16,16)} -{rnd.randint(70,150)}" dur="{d:.1f}s" begin="-{b0:.1f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.85;0" dur="{d:.1f}s" begin="-{b0:.1f}s" repeatCount="indefinite"/></circle>'
    sp="".join(f'<g transform="translate({x},{y}) scale({z})"><path class="sp" d="{SPK}" fill="{K["g"][0]}" style="animation-delay:-{i*.7:.1f}s"/></g>' for i,(x,y,z) in enumerate([(236,196,1.2),(972,168,1),(318,430,.8),(902,452,1.1),(452,118,.7),(768,128,.9),(160,330,.7),(1050,320,.8)]))
    bat="".join(f'<line x1="{cx+(120 if i%3==0 else 130)*math.cos(a):.1f}" y1="{cy+(120 if i%3==0 else 130)*math.sin(a):.1f}" x2="{cx+152*math.cos(a):.1f}" y2="{cy+152*math.sin(a):.1f}" stroke="{K["gold"]}" stroke-width="{5 if i%3==0 else 3}"/>' for i in range(12) for a in [math.radians(i*30-90)])
    tk="".join(f'<line x1="{cx+168*math.cos(a):.1f}" y1="{cy+168*math.sin(a):.1f}" x2="{cx+(180 if k%5==0 else 175)*math.cos(a):.1f}" y2="{cy+(180 if k%5==0 else 175)*math.sin(a):.1f}" stroke="{K["gold"]}" stroke-opacity="{.9 if k%5==0 else .45}"/>' for k in range(60) for a in [math.radians(k*6-90)])
    rot=lambda d,t,inner:f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="{d} {cx} {cy}" dur="{t}s" repeatCount="indefinite"/>{inner}</g>'
    hand=lambda ang,ln,wd:f'<path d="M{cx-wd} {cy+14}L{cx-wd*.6:.1f} {cy-ln*.35:.1f}L{cx} {cy-ln}L{cx+wd*.6:.1f} {cy-ln*.35:.1f}L{cx+wd} {cy+14}Z" transform="rotate({ang} {cx} {cy})" fill="url(#gd)" stroke="{K["b0"]}" stroke-width="1.6" paint-order="stroke"/>'
    corners="".join(f'<path d="M{x} {y+dy*26}L{x} {y}L{x+dx*26} {y}" fill="none" stroke="url(#gd)" stroke-width="1.6"/>' for x,y,dx,dy in [(12,12,1,1),(W-12,12,-1,1),(12,H-12,1,-1),(W-12,H-12,-1,-1)])
    nm='x="607" y="556" text-anchor="middle" font-family="%s" font-size="54" letter-spacing="14"'%SERIF
    ex=f'<linearGradient id="sw" gradientUnits="userSpaceOnUse" x1="-500" y1="0" x2="-100" y2="0"><stop offset="0" stop-color="{K["sh"]}" stop-opacity="0"/><stop offset=".5" stop-color="{K["sh"]}" stop-opacity=".95"/><stop offset="1" stop-color="{K["sh"]}" stop-opacity="0"/><animate attributeName="x1" values="-500;1300;1300" keyTimes="0;.55;1" dur="10s" repeatCount="indefinite"/><animate attributeName="x2" values="-100;1700;1700" keyTimes="0;.55;1" dur="10s" repeatCount="indefinite"/></linearGradient>'
    css=".sp{transform-box:fill-box;transform-origin:center;animation:sp 3.6s ease-in-out infinite}@keyframes sp{0%,100%{opacity:0;transform:scale(.2) rotate(0)}50%{opacity:1;transform:scale(1) rotate(45deg)}}.dr{animation:dr 2.4s ease-out .4s both}@keyframes dr{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
    body=f'''<g clip-path="url(#cp)"><ellipse cx="{cx}" cy="{cy}" rx="520" ry="330" fill="url(#gl)"/>{dust}</g>
<rect x="22" y="22" width="{W-44}" height="{H-44}" rx="8" fill="none" stroke="{K['hr']}"/>{corners}
<circle cx="56" cy="68" r="4" fill="{K['green']}"><animate attributeName="opacity" values="1;.35;1" dur="2.6s" repeatCount="indefinite"/></circle>{caps(K,70,72,"Open to roles",10.5,K["tx"],ls=3)}{caps(K,1130,72,"Greater Noida, India",10.5,anchor="end",ls=3)}
<rect x="52" y="92" width="1096" height="1" fill="{K['hr']}"/>{diamond(600,92,3.5)}{sp}
{rot(360,420,rosette(cx,cy,100,52,84,K["gold"],.5))}{rot(-360,300,rosette(cx,cy,66,34,60,K["g"][0],.6))}
<circle cx="{cx}" cy="{cy}" r="186" fill="none" stroke="{K['hr']}"/>{tk}{bat}
<circle cx="{cx}" cy="{cy-96}" r="26" fill="url(#dk)" stroke="url(#gd)" stroke-width="1.3"/><text x="{cx}" y="{cy-90}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="22" fill="{K['tx']}">RG</text>
<rect x="{cx-78}" y="{cy+84}" width="156" height="26" rx="13" fill="url(#dk)" stroke="{K['hr']}"/>{caps(K,cx,cy+101,"16,384 hash slots",9.5,K["gold"],"middle",2.2)}
{hand(305,66,6)}{hand(60,104,4.5)}
<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="60s" repeatCount="indefinite"/><line x1="{cx}" y1="{cy+34}" x2="{cx}" y2="{cy-150}" stroke="{K['b0']}" stroke-width="3.4" opacity=".6"/><line x1="{cx}" y1="{cy+34}" x2="{cx}" y2="{cy-150}" stroke="{K['gold']}" stroke-width="1.4"/><circle cx="{cx}" cy="{cy+30}" r="5" fill="{K['gold']}"/><circle cx="{cx}" cy="{cy-118}" r="3.4" fill="{K['gold']}"/></g>
<circle cx="{cx}" cy="{cy}" r="8" fill="url(#gd)" stroke="{K['b0']}" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="3" fill="{K['b0']}"/>
<text x="600" y="506" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="24" fill="{K['gold']}">Hello, I'm</text>
<text {nm} fill="{K['tx']}">{NAME}</text><text {nm} fill="url(#sw)">{NAME}</text>
<path class="dr" d="M410 588C455 568 500 604 560 586S650 572 700 590S770 584 792 572" pathLength="1" stroke-dasharray="1" stroke-dashoffset="0" fill="none" stroke="{K['gold']}" stroke-width="1.8" stroke-linecap="round"/>
<text x="600" y="634" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="25" fill="{K['mu']}">I build the quiet infrastructure that keeps fast things fast.</text>
{caps(K,600,668,"Valkey GLIDE contributor   ·   Rust   ·   C++   ·   Python",11,K["gold"],"middle",3.2)}'''
    return svg(K,W,H,body,"Raj Gahoi banner",ex,css)

def dials(K):
    W,H=1200,256; b=""; angs=[-38,22,-62,46,-12]
    for i,(n,l) in enumerate(STATS):
        cx=120+i*240; cy=112
        t="".join(f'<line x1="{cx+80*math.cos(a):.1f}" y1="{cy+80*math.sin(a):.1f}" x2="{cx+(90 if k%5==0 else 86)*math.cos(a):.1f}" y2="{cy+(90 if k%5==0 else 86)*math.sin(a):.1f}" stroke="{K["gold"]}" stroke-opacity="{.95 if k%5==0 else .45}"/>' for k in range(60) for a in [math.radians(k*6-90)])
        arc="".join(f'<line x1="{cx+56*math.cos(a):.1f}" y1="{cy+8+56*math.sin(a):.1f}" x2="{cx+62*math.cos(a):.1f}" y2="{cy+8+62*math.sin(a):.1f}" stroke="{K["gold"]}" stroke-opacity=".6"/>' for k in range(-4,5) for a in [math.radians(k*18-90)])
        needle=f'<g transform="rotate({angs[i]} {cx} {cy+8})"><animateTransform attributeName="transform" type="rotate" from="-75 {cx} {cy+8}" to="{angs[i]} {cx} {cy+8}" dur="1.9s" begin="{.3+i*.18:.2f}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".25 1.5 .4 1"/><path d="M{cx-3} {cy+8}L{cx} {cy-50}L{cx+3} {cy+8}Z" fill="url(#gd)" stroke="{K["b0"]}" stroke-width="1" paint-order="stroke"/></g>'
        b+=f'<circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="{K["hr"]}"/>{t}<circle cx="{cx}" cy="{cy}" r="72" fill="url(#dk)" stroke="url(#gd)" stroke-width="1.3"/><circle cx="{cx}" cy="{cy}" r="66" fill="none" stroke="{K["hr"]}"/>{arc}{needle}<circle cx="{cx}" cy="{cy+8}" r="5" fill="url(#gd)" stroke="{K["b0"]}"/>'
        b+=f'<text x="{cx}" y="{cy+48}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="30" fill="{K["tx"]}">{e(n)}</text>'+caps(K,cx,cy+132,l,10.5,anchor="middle",ls=3)
    return svg(K,W,H,b,"Key metrics")

def seal(K,x,y,txt):
    pts=" ".join(f"{x+(25+2.4*math.sin(14*a))*math.cos(a):.1f},{y+(25+2.4*math.sin(14*a))*math.sin(a):.1f}" for a in [i*math.pi/90 for i in range(180)])
    return f'<polygon points="{pts}" fill="url(#wax)" stroke="#3A0B14" stroke-opacity=".6"/><circle cx="{x}" cy="{y}" r="18" fill="none" stroke="{K["g"][1]}" stroke-opacity=".7"/><path d="M{x-14} {y-8}A16 16 0 0 1 {x+4} {y-17}" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="2" stroke-linecap="round"/><text x="{x}" y="{y+7}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="21" fill="{K["g"][0]}">{txt}</text>'
def plaque(K,i,name,tags,desc):
    W,H=590,240
    ex='<radialGradient id="wax" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="#B23A4C"/><stop offset=".6" stop-color="#7E1F2E"/><stop offset="1" stop-color="#521019"/></radialGradient>'
    b=f'<g clip-path="url(#cp)">{rosette(520,64,34,17,34,K["gold"],.5)}</g><circle cx="520" cy="64" r="58" fill="none" stroke="{K["hr"]}"/><circle cx="520" cy="64" r="17" fill="url(#dk)" stroke="url(#gd)"/><path transform="translate(520,64)" d="M-5 5L5 -5M0 -5H5V0" fill="none" stroke="{K["tx"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
    b+=seal(K,66,62,ROMAN[i])+caps(K,106,67,tags,10,"url(#gd)",ls=2.6)
    b+=f'<text x="38" y="140" font-family="{SERIF}" font-style="italic" font-size="42" fill="{K["tx"]}">{e(name)}</text>'
    b+=rule(38,160,56)+f'<text x="38" y="190" font-family="{SANS}" font-size="15.5" fill="{K["mu"]}">{e(desc[0])}</text><text x="38" y="214" font-family="{SANS}" font-size="15.5" fill="{K["mu"]}">{e(desc[1])}</text>'
    return svg(K,W,H,b,name,ex)

def stack(K):
    b=""
    for i,(lab,line) in enumerate(STACK):
        y=44+i*76; b+=caps(K,600,y,lab,11,"url(#gd)","middle",4.5)+f'<text x="600" y="{y+34}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="25" fill="{K["tx"]}">{e(line).replace("◆","<tspan fill=%s%s%s font-size=%s14%s>◆</tspan>"%(chr(34),K["gold"],chr(34),chr(34),chr(34)))}</text>'
    return svg(K,1200,len(STACK)*76+28,b,"Stack")

def footer(K):
    W,H=1200,340
    b=f'<g clip-path="url(#cp)"><ellipse cx="600" cy="120" rx="500" ry="230" fill="url(#gl)"/></g><rect x="22" y="22" width="{W-44}" height="{H-44}" rx="8" fill="none" stroke="{K["hr"]}"/>'
    b+=rosette(600,100,44,22,48,K["gold"],.55)+f'<circle cx="600" cy="100" r="70" fill="none" stroke="{K["hr"]}"/><circle cx="600" cy="100" r="30" fill="url(#dk)" stroke="url(#gd)"/><text x="600" y="108" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="24" fill="{K["tx"]}">RG</text>'
    b+=f'<text x="600" y="214" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="46" fill="{K["tx"]}">Let\'s build something fast and correct.</text>'
    b+=f'<text x="600" y="252" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="21" fill="{K["mu"]}">If you read this far, I would love to hear from you.  —  Raj</text>'
    b+=caps(K,600,296,"gahoiraj01@gmail.com",13.5,"url(#gd)","middle",4)+rule(480,310,240,.85)+diamond(600,310,3.5)
    return svg(K,W,H,b,"Contact")


STATS=[("164+","Merged PRs"),("35","Public repos"),("265","LeetCode solved"),("400+","Unit tests"),("5","Languages")]
SMALL=[("valkey-probe","Rust  ·  Go",["Cluster diagnostic CLI for hash-slot","skew, key imbalance and node health","across all 16,384 slots."],"https://github.com/RajGahoi/valkey-probe"),
 ("Python iCalendar","Python  ·  RFC 5545",["Serialization optimizations and","vTimeZone fault tolerance in the","standard Python calendar library."],"https://github.com/PyCalendar/icalendar/pulls?q=is%3Apr+author%3ARajGahoi"),
 ("TrustNest","React  ·  Node",["Verified property marketplace with a","fraud-prevention pipeline and trust","scoring across 140+ listings."],"https://rajgahoi.github.io/trustnest/")]
GLIDE_URL="https://github.com/valkey-io/valkey-glide/pulls?q=is%3Apr+author%3ARajGahoi"
def foil(K): return "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in zip((0,.38,.5,.64,1),K["foil"]))

def hero(K):
    W,H=1200,660; cx,cy=600,336; rnd=random.Random(4)
    dust=""
    for _ in range(34):
        d=rnd.uniform(7,13); b0=rnd.uniform(0,d)
        dust+=f'<circle cx="{rnd.randint(50,1150)}" cy="{rnd.randint(160,640)}" r="{rnd.uniform(.8,2.2):.1f}" fill="{K["g"][0]}" opacity="0"><animateTransform attributeName="transform" type="translate" values="0 0;{rnd.randint(-18,18)} -{rnd.randint(80,170)}" dur="{d:.1f}s" begin="-{b0:.1f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.9;0" dur="{d:.1f}s" begin="-{b0:.1f}s" repeatCount="indefinite"/></circle>'
    sp="".join(f'<g transform="translate({x},{y}) scale({z})"><path class="sp" d="{SPK}" fill="{K["g"][0]}" style="animation-delay:-{i*.7:.1f}s"/></g>' for i,(x,y,z) in enumerate([(130,210,1.3),(1070,190,1.1),(210,500,.9),(1000,520,1.2),(330,150,.7),(880,140,.9),(80,380,.7),(1120,380,.8)]))
    beams=""
    for a,w in [(-34,5),(-20,8),(-7,5),(8,8),(21,5),(34,7)]:
        x1=600+math.tan(math.radians(a))*760; x2=600+math.tan(math.radians(a+w))*760
        beams+=f'<polygon points="600,-30 {x1:.0f},690 {x2:.0f},690" fill="url(#beam)"/>'
    bat="".join(f'<line x1="{cx+(250 if i%3==0 else 262)*math.cos(a):.1f}" y1="{cy+(250 if i%3==0 else 262)*math.sin(a):.1f}" x2="{cx+292*math.cos(a):.1f}" y2="{cy+292*math.sin(a):.1f}" stroke="{K["gold"]}" stroke-opacity=".55" stroke-width="{6 if i%3==0 else 3.5}"/>' for i in range(12) for a in [math.radians(i*30-90)])
    tk="".join(f'<line x1="{cx+304*math.cos(a):.1f}" y1="{cy+304*math.sin(a):.1f}" x2="{cx+(322 if k%5==0 else 314)*math.cos(a):.1f}" y2="{cy+(322 if k%5==0 else 314)*math.sin(a):.1f}" stroke="{K["gold"]}" stroke-opacity="{.7 if k%5==0 else .35}"/>' for k in range(60) for a in [math.radians(k*6-90)])
    rot=lambda d,t,inner:f'<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="{d} {cx} {cy}" dur="{t}s" repeatCount="indefinite"/>{inner}</g>'
    from datetime import datetime, timedelta, timezone
    now_ist=datetime.now(timezone(timedelta(hours=5,minutes=30)))
    sec_ang=now_ist.second*6
    min_ang=(now_ist.minute+now_ist.second/60)*6
    hr_ang=((now_ist.hour%12)+now_ist.minute/60+now_ist.second/3600)*30
    anim_hand=lambda ang,dur,ln,wd:f'<g><animateTransform attributeName="transform" type="rotate" from="{ang:.2f} {cx} {cy}" to="{ang+360:.2f} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/><path d="M{cx-wd} {cy+20}L{cx-wd*.6:.1f} {cy-ln*.35:.1f}L{cx} {cy-ln}L{cx+wd*.6:.1f} {cy-ln*.35:.1f}L{cx+wd} {cy+20}Z" fill="url(#gd)" opacity=".55"/></g>'
    corners="".join(f'<path d="M{x} {y+dy*28}L{x} {y}L{x+dx*28} {y}" fill="none" stroke="url(#fo)" stroke-width="2"/>' for x,y,dx,dy in [(12,12,1,1),(W-12,12,-1,1),(12,H-12,1,-1),(W-12,H-12,-1,-1)])
    nm='x="609" y="388" text-anchor="middle" font-family="%s" font-size="122" font-weight="700" letter-spacing="18"'%SERIF
    ex=f'<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{K["g"][0]}" stop-opacity=".22"/><stop offset="1" stop-color="{K["g"][0]}" stop-opacity="0"/></linearGradient><filter id="bm" x="-20%" y="-10%" width="140%" height="120%"><feGaussianBlur stdDeviation="9"/></filter><filter id="hl" x="-10%" y="-50%" width="120%" height="200%"><feGaussianBlur stdDeviation="14"/></filter><linearGradient id="sw" gradientUnits="userSpaceOnUse" x1="-500" y1="0" x2="-100" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/><animate attributeName="x1" values="-500;1300;1300" keyTimes="0;.5;1" dur="8s" repeatCount="indefinite"/><animate attributeName="x2" values="-100;1700;1700" keyTimes="0;.5;1" dur="8s" repeatCount="indefinite"/></linearGradient>'
    css=".sp{transform-box:fill-box;transform-origin:center;animation:sp 3.6s ease-in-out infinite}@keyframes sp{0%,100%{opacity:0;transform:scale(.2) rotate(0)}50%{opacity:1;transform:scale(1) rotate(45deg)}}.dr{animation:dr 2.4s ease-out .4s both}@keyframes dr{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}.bm{animation:bm 7s ease-in-out infinite alternate}@keyframes bm{from{opacity:.55}to{opacity:1}}"
    body=f'''<g clip-path="url(#cp)"><ellipse cx="{cx}" cy="{cy}" rx="560" ry="360" fill="url(#gl)"/><g class="bm" filter="url(#bm)">{beams}</g>
{rot(360,500,rosette(cx,cy,250,130,96,K["gold"],.16))}{rot(-360,360,rosette(cx,cy,168,86,72,K["g"][0],.18))}
<circle cx="{cx}" cy="{cy}" r="330" fill="none" stroke="{K['gold']}" stroke-opacity=".4"/>{tk}{bat}{anim_hand(hr_ang,43200,170,9)}{anim_hand(min_ang,3600,250,6)}
<g><animateTransform attributeName="transform" type="rotate" from="{sec_ang:.2f} {cx} {cy}" to="{sec_ang+360:.2f} {cx} {cy}" dur="60s" repeatCount="indefinite"/><line x1="{cx}" y1="{cy+60}" x2="{cx}" y2="{cy-300}" stroke="{K['gold']}" stroke-opacity=".7" stroke-width="1.5"/><circle cx="{cx}" cy="{cy-250}" r="4.5" fill="{K['gold']}"/></g>
{dust}</g>
<rect x="22" y="22" width="{W-44}" height="{H-44}" rx="8" fill="none" stroke="{K['hr']}"/>{corners}
<circle cx="56" cy="68" r="4" fill="{K['green']}"><animate attributeName="opacity" values="1;.35;1" dur="2.6s" repeatCount="indefinite"/></circle>{caps(K,70,72,"Open to roles",10.5,K["tx"],ls=3)}{caps(K,1130,72,"Greater Noida, India",10.5,anchor="end",ls=3)}
<rect x="52" y="92" width="1096" height="1" fill="{K['hr']}"/>{diamond(600,92,3.5)}{sp}
<circle cx="{cx}" cy="150" r="32" fill="url(#dk)" stroke="url(#fo)" stroke-width="1.6"/><text x="{cx}" y="158" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="26" fill="{K['tx']}">RG</text>
<text x="600" opacity=".9" filter="url(#hl)" stroke="{K['b0']}" stroke-width="10"  y="262" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="30" fill="{K['b0']}">Hello, I'm</text><text x="600" y="262" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="30" fill="{K['gold']}">Hello, I'm</text>
<text {nm} fill="{K['b0']}" opacity=".85" filter="url(#hl)">{NAME}</text><text {nm} fill="url(#fo)">{NAME}</text><text {nm} fill="url(#sw)" opacity=".7">{NAME}</text>
<path class="dr" d="M380 424C440 402 500 440 570 420S690 404 760 426S820 420 840 410" pathLength="1" stroke-dasharray="1" stroke-dashoffset="0" fill="none" stroke="url(#fo)" stroke-width="2.4" stroke-linecap="round"/>
<text x="600" y="486" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="30" fill="{K['b0']}" stroke="{K['b0']}" stroke-width="12" opacity=".9" filter="url(#hl)">I build the quiet infrastructure that keeps fast things fast.</text><text x="600" y="486" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="30" fill="{K['tx']}">I build the quiet infrastructure that keeps fast things fast.</text>
<g filter="url(#hl)" opacity=".9">{caps(K,600,536,"Valkey GLIDE contributor   ·   Rust   ·   C++   ·   Python",12,K["b0"],"middle",3.4)}</g>{caps(K,600,536,"Valkey GLIDE contributor   ·   Rust   ·   C++   ·   Python",12,K["gold"],"middle",3.4)}
<rect x="{cx-70}" y="580" width="140" height="1" fill="url(#fo)"/>{caps(K,600,616,"Scroll to explore",9.5,anchor="middle",ls=4)}'''
    return svg(K,W,H,body,"Raj Gahoi banner",ex,css)

def stats(K):
    W,H=1200,230; cw=(W-80)/5; b=""
    for i,(n,l) in enumerate(STATS):
        cx=40+cw*i+cw/2; num=int("".join(ch for ch in n if ch.isdigit())); suf="".join(ch for ch in n if not ch.isdigit())
        if i: b+=f'<rect x="{40+cw*i:.0f}" y="40" width="1" height="130" fill="{K["hr"]}"/>{diamond(round(40+cw*i),105,3.2)}'
        t0=.5+i*.15; N=16; vals=[]
        for k in range(N+1):
            v=round(num*(1-(1-k/N)**3)); 
            if not vals or v!=vals[-1]: vals.append(v)
        T=len(vals)*.07
        attrs=f'x="{cx:.0f}" y="132" text-anchor="middle" font-family="{SERIF}" font-weight="700" font-size="84" letter-spacing="-2"'
        els=""
        for k,v in enumerate(vals[:-1]):
            els+=f'<text {attrs} fill="url(#fo)" opacity="0">{v}{suf}<set attributeName="opacity" to="1" begin="{t0+k*.07:.2f}s" dur=".07s"/></text>'
        els+=f'<text {attrs} fill="url(#fo)">{vals[-1]}{suf}<animate attributeName="opacity" from="0" to="0" begin="0s" dur="{t0+(len(vals)-1)*.07:.2f}s"/></text>'
        b+=els+caps(K,cx,176,l,11.5,anchor="middle",ls=3.4)
    return svg(K,W,H,b,"Key metrics")

def ticker(K):
    words=["Valkey GLIDE","Distributed systems","Rust","C++","Async runtimes","Python","Open source"]
    els=[];x=0
    while True:
        for k,t in enumerate(words): w=len(t)*25+10; els.append((x,w,t,k%2)); x+=w+80
        if x>=1300: break
    sw_=x; allx=els+[(a+sw_,w,t,s) for a,w,t,s in els]
    g="".join((f'<text x="{a:.0f}" y="68" font-family="{SERIF}" font-style="italic" font-weight="700" font-size="54" '+(f'fill="none" stroke="{K["gold"]}" stroke-width="1.3"' if s else 'fill="url(#fo)"')+f'>{e(t)}</text>{diamond(round(a+w+40),50,6)}') for a,w,t,s in allx)
    ex='<linearGradient id="mg"><stop offset="0" stop-color="#000"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="m"><rect width="1200" height="100" fill="url(#mg)"/></mask>'
    body=f'<g mask="url(#m)"><g><animateTransform attributeName="transform" type="translate" from="0 0" to="-{sw_:.0f} 0" dur="46s" repeatCount="indefinite"/>{g}</g></g>'
    return svg(K,1200,100,body,"Skills ticker",ex)

def glide(K):
    W,H=1200,390
    N={"c":(680,208,"your app","C",26),"p":(900,112,"primary","P",34),"r1":(900,300,"replica","R",34),"r2":(1092,208,"replica","R",34)}
    L=[("c","p",K["g"][0],2.4,"writes"),("c","r1",K["green"],2.8,"reads"),("p","r1",K["mu"],2.0,"repl"),("p","r2",K["mu"],2.2,"repl")]
    ln="".join(f'<line x1="{N[a][0]}" y1="{N[a][1]}" x2="{N[b][0]}" y2="{N[b][1]}" stroke="{K["gold"]}" stroke-opacity=".45" stroke-width="1.4"/>' for a,b,c,d,_ in L)
    pk=""
    for a,b,c,d,_ in L:
        pth=f"M{N[a][0]} {N[a][1]}L{N[b][0]} {N[b][1]}"
        for off in (0,d/2): pk+=f'<circle r="10" fill="{c}" opacity=".25"><animateMotion path="{pth}" dur="{d}s" begin="-{off:.1f}s" repeatCount="indefinite"/></circle><circle r="4.2" fill="{c}"><animateMotion path="{pth}" dur="{d}s" begin="-{off:.1f}s" repeatCount="indefinite"/></circle>'
    nd=""
    for k,(x,y,lab,ch,r) in N.items():
        nd+=f'<g clip-path="url(#cp)"></g><circle cx="{x}" cy="{y}" r="{r+16}" fill="none" stroke="{K["gold"]}" stroke-opacity=".5"><animate attributeName="r" values="{r+4};{r+26}" dur="3.2s" begin="-{random.random()*3:.1f}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".7;0" dur="3.2s" repeatCount="indefinite"/></circle>'+rosette(x,y,r*.6,r*.3,26,K["gold"],.55)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="url(#gd)" stroke-width="1.4"/><circle cx="{x}" cy="{y}" r="{r*.5:.0f}" fill="url(#dk)" stroke="{K["hr"]}"/><text x="{x}" y="{y+6}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-weight="700" font-size="{int(r*.62)}" fill="{K["tx"]}">{ch}</text>'+caps(K,x,y+r+26,lab,10,K["mu"],"middle",2.6)
    pills="";px=56
    for t in ["5/5 CI green","DCO signed","Linux Foundation project"]:
        w=len(t)*7.6+30; pills+=f'<g transform="translate({px},316)"><rect width="{w:.0f}" height="32" rx="16" fill="none" stroke="url(#gd)"/><text x="{w/2:.0f}" y="21" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="600" letter-spacing="1" fill="{K["tx"]}">{t}</text></g>'; px+=w+10
    ex='<radialGradient id="wax" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="#B23A4C"/><stop offset=".6" stop-color="#7E1F2E"/><stop offset="1" stop-color="#521019"/></radialGradient>'
    body=f'''<g clip-path="url(#cp)"><g opacity=".5">{rosette(900,208,190,95,72,K["gold"],.16)}</g><ellipse cx="900" cy="208" rx="360" ry="230" fill="url(#gl)"/></g>
{seal(K,86,84,"I")}{caps(K,128,89,"Rust  ·  C++  ·  Linux Foundation",11,"url(#gd)",ls=3)}
<text x="52" y="186" font-family="{SERIF}" font-style="italic" font-weight="700" font-size="76" fill="url(#fo)">Valkey GLIDE</text>
<rect x="56" y="210" width="84" height="2" fill="url(#fo)"/>
<text x="56" y="256" font-family="{SANS}" font-size="19" fill="{K['mu']}">Core contributor to the official multi-language driver:</text>
<text x="56" y="284" font-family="{SANS}" font-size="19" fill="{K['mu']}">WATCH abort handling, replica routing and telemetry.</text>
{pills}{ln}{pk}{nd}'''
    return svg(K,W,H,body,"Valkey GLIDE",ex)

def card(K,i,name,tags,desc):
    W,H=390,290
    ex='<radialGradient id="wax" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="#B23A4C"/><stop offset=".6" stop-color="#7E1F2E"/><stop offset="1" stop-color="#521019"/></radialGradient>'
    b=f'<g clip-path="url(#cp)">{rosette(338,62,28,14,30,K["gold"],.5)}</g><circle cx="338" cy="62" r="48" fill="none" stroke="{K["hr"]}"/><circle cx="338" cy="62" r="15" fill="url(#dk)" stroke="url(#gd)"/><path transform="translate(338,62)" d="M-4.5 4.5L4.5 -4.5M0 -4.5H4.5V0" fill="none" stroke="{K["tx"]}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>'
    b+=seal(K,62,62,ROMAN[i+1])+caps(K,102,67,tags,9.5,"url(#gd)",ls=2.4)
    b+=f'<text x="30" y="146" font-family="{SERIF}" font-style="italic" font-weight="700" font-size="38" fill="url(#fo)">{e(name)}</text>{rule(30,166,52)}'
    for j,t in enumerate(desc): b+=f'<text x="30" y="{200+j*24}" font-family="{SANS}" font-size="14.5" fill="{K["mu"]}">{e(t)}</text>'
    return svg(K,W,H,b,name,ex)

def footer(K):
    W,H=1200,430
    b=f'<g clip-path="url(#cp)"><ellipse cx="600" cy="150" rx="560" ry="260" fill="url(#gl)"/><g opacity=".6">{rosette(600,160,150,75,72,K["gold"],.2)}</g></g><rect x="22" y="22" width="{W-44}" height="{H-44}" rx="8" fill="none" stroke="{K["hr"]}"/>'
    b+=caps(K,600,92,"Let's work together",12,K["gold"],"middle",5)
    b+=f'<text x="600" y="214" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-weight="700" font-size="132" fill="{K["b0"]}" opacity=".8" filter="url(#hl)">Let\'s talk.</text><text x="600" y="214" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-weight="700" font-size="132" fill="url(#fo)">Let\'s talk.</text>'
    b+=f'<text x="600" y="274" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="26" fill="{K["mu"]}">If you read this far, I would love to hear from you.  —  Raj</text>'
    b+=f'<g transform="translate(410,312)"><rect width="380" height="62" rx="31" fill="url(#fo)"/><rect x="3" y="3" width="374" height="56" rx="28" fill="none" stroke="{K["b0"]}" stroke-opacity=".25"/><text x="190" y="39" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="700" letter-spacing="3.5" fill="{K["b0"]}">GAHOIRAJ01@GMAIL.COM</text></g>'
    return svg(K,W,H,b,"Contact",'<filter id="hl" x="-10%" y="-50%" width="120%" height="200%"><feGaussianBlur stdDeviation="12"/></filter>')

def button(K,label,primary=False):
    w=176; fill='url(#fo)' if primary else K["b1"]; txt=K["b0"] if primary else K["tx"]; ar=K["b0"] if primary else K["gold"]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 48" width="{w}" height="48" role="img" aria-label="{label}"><defs><linearGradient id="gd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{K["g"][0]}"/><stop offset=".5" stop-color="{K["g"][1]}"/><stop offset="1" stop-color="{K["g"][2]}"/></linearGradient><linearGradient id="fo" x1="0" y1="0" x2="0" y2="1">{foil(K)}</linearGradient></defs><rect x=".5" y=".5" width="{w-1}" height="47" rx="23.5" fill="{fill}" stroke="url(#gd)"/>{caps(K,w/2-8,29,label,11.5,txt,"middle",3)}<path transform="translate({w-34},24)" d="M-5 5L5 -5M0 -5H5V0" fill="none" stroke="{ar}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

for name,K in THEMES.items():
    d=f"themes/{name}/assets"; os.makedirs(d,exist_ok=True)
    out={"hero":hero(K),"stats":stats(K),"ticker":ticker(K),"glide":glide(K),"h-work":header(K,"Things I've made","Built, shipped, merged"),"h-stack":header(K,"My toolbox","What I work with"),"h-activity":header(K,"Contribution graph","A year of building"),"stack":stack(K),"footer":footer(K)}
    for i,(n,t,dsc,_) in enumerate(SMALL): out[f"card-{i+1}"]=card(K,i,n,t,dsc)
    for j,(k,l,_) in enumerate(BUTTONS): out[f"btn-{k}"]=button(K,l,j==0)
    for n,s in out.items(): open(f"{d}/{n}.svg","w",encoding="utf-8").write(s)
btn="\n  ".join(f'<a href="{u}"><img src="assets/btn-{k}.svg" height="48" alt="{l}"></a>' for k,l,u in BUTTONS)
cd=lambda i:f'<a href="{SMALL[i][3]}"><img src="assets/card-{i+1}.svg" width="100%" alt="{SMALL[i][0]}"></a>'
readme=f'''<div align="center">
  <img src="assets/hero.svg" width="100%" alt="Raj Gahoi">
</div>

<p align="center">
  {btn}
</p>

<img src="assets/stats.svg" width="100%" alt="Key metrics">
<img src="assets/ticker.svg" width="100%" alt="Skills">

<br>

<img src="assets/h-work.svg" width="100%" alt="Selected work">
<a href="{GLIDE_URL}"><img src="assets/glide.svg" width="100%" alt="Valkey GLIDE"></a>
<table>
<tr>
<td width="33%">{cd(0)}</td>
<td width="33%">{cd(1)}</td>
<td width="33%">{cd(2)}</td>
</tr>
</table>

<img src="assets/h-stack.svg" width="100%" alt="Toolbox">
<img src="assets/stack.svg" width="100%" alt="Stack">

<br>

<img src="assets/h-activity.svg" width="100%" alt="Contribution graph">
<div align="center">
  <img src="assets/pacman.svg" width="100%" alt="Contribution graph">
</div>

<br>

<a href="mailto:gahoiraj01@gmail.com"><img src="assets/footer.svg" width="100%" alt="Contact"></a>
'''
for name in THEMES: open(f"themes/{name}/README.md","w",encoding="utf-8").write(readme)
shutil.copytree("themes/emerald/assets","assets",dirs_exist_ok=True); open("README.md","w",encoding="utf-8").write(readme)

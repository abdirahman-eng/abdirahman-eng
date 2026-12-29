"""Regenerate the profile's original art and modular toolkit labels.

Pure Python standard library. Vendor SVGs are separately attributed in
assets/toolkit/vendor. All mathematical art is decorative, not simulation data.
"""
from pathlib import Path
from xml.sax.saxutils import escape
import math as m
import re

ASSETS = Path(__file__).resolve().parents[1] / "assets"
PALETTES = {"light": ("#f7f5ef", "#101b2d", "#155a9f"), "dark": ("#101b2d", "#f7f5ef", "#8bbce9")}
STYLE = """<style>
.spin{transform-box:fill-box;transform-origin:center;animation:spin 48s linear infinite}
.sway{transform-box:fill-box;transform-origin:center;animation:sway 18s ease-in-out infinite}
.flow{stroke-dasharray:12 9;animation:flow 9s linear infinite}
.pulse{animation:pulse 5s ease-in-out infinite}
.reveal{stroke-dasharray:240;stroke-dashoffset:0;animation:reveal 13s ease-in-out infinite}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes sway{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
@keyframes flow{to{stroke-dashoffset:-126}}
@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}
@keyframes reveal{0%,100%{stroke-dashoffset:0}50%{stroke-dashoffset:20}}
@media(prefers-reduced-motion:reduce){.spin,.sway,.flow,.pulse,.reveal{animation:none!important;stroke-dashoffset:0}}
</style>"""
def svg(w,h,body,style="",desc=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><desc>{escape(desc)}</desc>{style}{body}</svg>'
def path(points,colour,width=.8,opacity=.7,cls=""):
    coords=" ".join(f"{x:.2f},{y:.2f}" for x,y in points)
    return f'<polyline class="{cls}" points="{coords}" stroke="{colour}" stroke-width="{width}" fill="none" opacity="{opacity}"/>'
def hero(bg,ink,blue):
    s=[f'<rect width="900" height="300" fill="{bg}"/>',
       f'<g stroke="{blue}" opacity=".12">']
    for x in range(485,885,24): s.append(f'<path d="M{x} 17V283"/>')
    for y in range(20,285,24): s.append(f'<path d="M483 {y}H880"/>')
    s.append('</g>')
    s.append(f'<g fill="none" stroke="{blue}" opacity=".3"><circle cx="688" cy="148" r="115"/><circle cx="688" cy="148" r="128" stroke-dasharray="2 7"/><path d="M540 148H836 M688 12V284" stroke-dasharray="3 5"/></g>')
    s.append('<g class="sway">')
    for j in range(36):
        v=2*m.pi*j/36; pts=[]
        for i in range(151):
            u=2*m.pi*i/150
            r=1.5+.57*m.cos(v+1.35*m.sin(2*u))
            x,y,z=r*m.cos(u),r*m.sin(u),.57*m.sin(v+1.35*m.sin(2*u))
            pts.append((688+57*(x+.42*y),148+45*(.42*y-z-.38*x)))
        s.append(path(pts,blue,.85,.68))
    s.append('</g>')
    s.append(f'<g fill="{ink}"><text x="30" y="40" font-family="monospace" font-size="12" letter-spacing="2">ABDIRAHMAN MOHAMED</text><text x="30" y="115" font-family="Georgia,serif" font-weight="bold" font-size="48">Engineering</text><text x="30" y="170" font-family="Georgia,serif" font-weight="bold" font-size="48">across disciplines.</text><text x="30" y="220" font-family="monospace" font-size="12" letter-spacing="1.1">MECHANICAL / ELECTRICAL / AEROSPACE</text></g><path d="M30 243H110 M30 277H870" stroke="{blue}" stroke-width="1.5"/><circle class="pulse" cx="120" cy="243" r="2.8" fill="{blue}"/>')
    return svg(900,300,"".join(s),STYLE,"Decorative computationally generated modulated torus, with slow oscillatory rotation.")
def disciplines(bg,ink,blue):
    s=[f'<rect width="900" height="172" fill="{bg}"/>']
    for i,label in enumerate(("Aerospace","Electronics","Robotics","Systems engineering")):
        cx=112.5+225*i
        s.append(f'<g transform="translate({cx} 68)"><path d="M-83 0H83 M0 -55V55" stroke="{blue}" stroke-dasharray="3 5" opacity=".24"/>')
        if i==0:
            for j in range(12):
                radius=1.13+j*.085; pts=[]
                for k in range(121):
                    t=2*m.pi*k/120; z=radius*complex(m.cos(t),m.sin(t))-.08+.10j; w=z+1/z
                    pts.append((w.real*27,-w.imag*24))
                s.append(path(pts,blue,.85,.62,"flow" if j%3==0 else ""))
        elif i==1:
            for j in range(10):
                pts=[(-78+156*k/120,43*m.sin(2*m.pi*(2.1*k/120+j/17))*m.exp(-1.5*k/120)) for k in range(121)]
                s.append(path(pts,blue,.8,.56,"flow" if j in (1,4,7) else ""))
        elif i==2:
            s.append('<g class="sway">')
            for j in range(12):
                p=j*m.pi/18
                pts=[(62*m.sin(3*t+p),47*m.sin(2*t)) for t in (2*m.pi*k/160 for k in range(161))]
                s.append(path(pts,blue,.75,.49))
            s.append('</g>')
        else:
            nodes=[(59*m.cos(2*m.pi*k/28),50*m.sin(2*m.pi*k/28)) for k in range(28)]
            for k,(x,y) in enumerate(nodes):
                for off in (7,11):
                    x2,y2=nodes[(k+off)%28]
                    s.append(f'<path class="{"flow" if (k+off)%7==0 else ""}" d="M{x:.2f} {y:.2f}L{x2:.2f} {y2:.2f}" stroke="{blue}" stroke-width=".7" opacity=".45"/>')
                s.append(f'<circle class="{"pulse" if k%4==0 else ""}" cx="{x:.2f}" cy="{y:.2f}" r="1.8" fill="{blue}"/>')
        s.append(f'</g><text x="{cx}" y="145" text-anchor="middle" font-family="Georgia,serif" font-size="17" fill="{ink}">{escape(label)}</text>')
        if i<3:s.append(f'<path d="M{225*(i+1)} 14V155" stroke="{blue}" opacity=".22"/>')
    s.append(f'<path d="M24 164H876" stroke="{blue}" stroke-width="1.2"/>')
    return svg(900,172,"".join(s),STYLE,"Four decorative mathematical illustrations: aerospace flow, electronics oscillation, robotic motion, and system connectivity.")

HEADINGS={
"about":'<circle cx="22" cy="22" r="16"/><ellipse cx="22" cy="22" rx="8" ry="16"/><ellipse cx="22" cy="22" rx="16" ry="8"/><path d="M3 22H41M22 3V41"/>',
"education":'<path d="M5 37H39M7 7V37M7 34L15 22L22 26L37 7M10 12H36M10 18H36M10 24H36M10 30H36"/><circle cx="15" cy="22" r="2"/><circle cx="37" cy="7" r="2"/>',
"toolkit":'<path d="M22 3L40 13V31L22 41L4 31V13ZM4 13L22 23L40 13M22 23V41M22 3V23M4 31L40 13M40 31L4 13"/><circle cx="22" cy="23" r="2"/>',
"projects":'<path d="M5 37L22 4L39 37ZM5 37L22 25L39 37M22 4V25M13 21H31M13 21L22 37L31 21"/><circle cx="22" cy="25" r="2"/>',
"certifications":'<circle cx="22" cy="22" r="17"/><circle cx="22" cy="22" r="13"/><path d="M14 22L20 28L31 15"/>',
"publications":'<path d="M6 7H22V37H6ZM22 7H38V37H22ZM10 13H18M10 19H18M10 25H18M26 13H34M26 19H34M26 25H34"/>',
"roles":'<path d="M22 8V22M7 22H37M7 22V33M22 22V33M37 22V33"/><circle cx="22" cy="6" r="4"/><circle cx="7" cy="36" r="4"/><circle cx="22" cy="36" r="4"/><circle cx="37" cy="36" r="4"/>',
"links":'<circle cx="22" cy="22" r="5"/><circle cx="6" cy="8" r="3"/><circle cx="38" cy="8" r="3"/><circle cx="6" cy="36" r="3"/><circle cx="38" cy="36" r="3"/><path d="M9 10L18 19M35 10L26 19M9 34L18 25M35 34L26 25"/>'}
def heading(motif):
    st=STYLE+'<style>.ink{stroke:#155a9f}@media(prefers-color-scheme:dark){.ink{stroke:#8bbce9}}</style>'
    return svg(44,44,f'<g class="ink reveal" stroke-width="1.1" fill="none" stroke-linejoin="round" stroke-linecap="round">{motif}</g>',st,"Decorative geometric heading emblem.")

# Real logos are vendored; specialist monograms are original, not official brand logos.
TOOLS={
"solidworks":("SolidWorks","SW","#f18a80",None),
"fusion":("Autodesk|Fusion","F","#ffd077",None),
"ansys-structural":("Ansys|Structural","A","#ffb71b","ansys"),
"ansys-fluent":("Ansys|Fluent","A","#ffb71b","ansys"),
"abaqus":("Abaqus","ABQ","#8bbce9",None),
"simulink":("Simulink","SL","#d1e5f4",None),
"simscape":("Simscape","SC","#8bbce9",None),
"python":("Python","PY","#d1e5f4","python"),
"cpp":("C++ (Arduino)","C++","#d1e5f4","cpp"),
"lua":("Lua","LUA","#d1e5f4","lua"),
"matlab":("MATLAB","M","#d1e5f4","matlab"),
"web":("Web|Development","</>","#8bbce9",None),
"github":("GitHub","GH","#d1e5f4","github"),
"excel":("Microsoft Excel","X","#77d4a5",None),
"granta":("Granta|EduPack","GE","#ffd077",None),
"arduino":("Arduino","A","#77d4a5","arduino"),
"betaflight":("Betaflight","BF","#ffd077",None),
"ardupilot":("ArduPilot","AP","#8bbce9",None),
"expresslrs":("ExpressLRS","ELRS","#77d4a5",None)}
def tool(label,mark,colour,vendor):
    st='<style>.label{fill:#101b2d}.panel{fill:#f7f5ef}@media(prefers-color-scheme:dark){.label{fill:#f7f5ef}.panel{fill:#101b2d}}</style>'
    body='<rect class="panel" width="94" height="81" rx="5"/><rect x="23" y="3" width="48" height="48" rx="8" fill="#101b2d" stroke="#426286" stroke-width=".6"/>'
    if vendor:
        raw=(ASSETS/"toolkit"/"vendor"/(vendor+".svg")).read_text()
        raw=re.sub(r'<\?xml[^>]*\?>','',raw).strip()
        # Embed the actual source vector; set nested viewport dimensions.
        start=raw.index("<svg"); end=raw.index(">",start); opening=raw[start:end+1]
        opening=re.sub(r'\s(?:width|height|x|y)="[^"]*"','',opening)
        opening=opening[:-1]+' x="27" y="7" width="40" height="40">'
        body+=opening+raw[end+1:]
    else:
        body+=f'<path d="M29 14V9H34 M60 45H65V40" stroke="{colour}" stroke-width=".6" fill="none" opacity=".65"/><text x="47" y="32" fill="{colour}" text-anchor="middle" font-family="Arial,sans-serif" font-size="{17 if len(mark)<=3 else 13}" font-weight="700">{escape(mark)}</text>'
    for i,line in enumerate(label.split("|")):
        body+=f'<text x="47" y="{65+12*i}" class="label" text-anchor="middle" font-family="Arial,sans-serif" font-size="10.3">{escape(line)}</text>'
    return svg(94,81,body,st,label.replace("|"," "))
if __name__=="__main__":
    for mode,palette in PALETTES.items():
        for name,fn in (("hero",hero),("disciplines",disciplines)):
            (ASSETS/f"{name}-{mode}.svg").write_text(fn(*palette),encoding="utf-8")
    for name,motif in HEADINGS.items():
        target=ASSETS/"headings"/f"{name}.svg";target.parent.mkdir(parents=True,exist_ok=True);target.write_text(heading(motif),encoding="utf-8")
    for name,params in TOOLS.items():
        target=ASSETS/"toolkit"/f"{name}.svg";target.parent.mkdir(parents=True,exist_ok=True);target.write_text(tool(*params),encoding="utf-8")

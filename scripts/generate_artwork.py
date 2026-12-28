"""Regenerate the decorative profile SVGs using only Python's standard library.

Run from any directory: python scripts/generate_artwork.py
The images are mathematical illustrations, not engineering simulation results.
"""
import math as m
from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parents[1] / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
PALETTES = {
    "light": ("#f7f5ef", "#101b2d", "#155a9f"),
    "dark": ("#101b2d", "#f7f5ef", "#8bbce9"),
}


def hero(bg, ink, blue):
    # The modulated toroidal wireframe from the approved header.
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="340" viewBox="0 0 900 340"><rect width="900" height="340" fill="{bg}"/><defs><clipPath id="c"><rect x="450" y="0" width="450" height="340"/></clipPath></defs>']
    s.append(f'<g stroke="{blue}" opacity=".12">' + ''.join(f'<path d="M{x} 20V320"/>' for x in range(470,900,25)) + ''.join(f'<path d="M450 {y}H900"/>' for y in range(20,340,25)) + '</g>')
    s.append(f'<g clip-path="url(#c)" fill="none" stroke="{blue}" stroke-width=".85">')
    for j in range(85):
        v = 2*m.pi*j/85
        pts = []
        for i in range(361):
            u = 2*m.pi*i/360
            r = 1.65+.78*m.cos(v+1.1*m.sin(u))
            x, y, z = r*m.cos(u), r*m.sin(u), .78*m.sin(v+1.1*m.sin(u))
            X, Y = 690+94*(x+.48*y), 170+66*(.48*y-z-.36*x)
            pts.append(f'{X:.2f},{Y:.2f}')
        s.append('<polyline points="'+' '.join(pts)+'" opacity=".65"/>')
    s.append('</g>')
    s.append(f'<g fill="{ink}"><text x="30" y="43" font-family="monospace" font-size="12" letter-spacing="2">ENGINEERING / COMPUTATION / SYSTEMS</text><text x="30" y="130" font-family="Georgia,serif" font-weight="bold" font-size="53">Engineering</text><text x="30" y="190" font-family="Georgia,serif" font-weight="bold" font-size="53">across disciplines.</text><text x="30" y="270" font-family="monospace" font-size="12" letter-spacing="1">FORM / FUNCTION / SYSTEMS</text></g><path d="M30 228H100 M30 305H870" stroke="{blue}" stroke-width="2"/><text x="870" y="326" text-anchor="end" font-family="monospace" font-size="10" fill="{ink}">FIG. 01 — MODULATED TORUS</text></svg>')
    return ''.join(s)


def trace(points, colour, width=.85, opacity=.7):
    coords = " ".join(f"{x:.2f},{y:.2f}" for x,y in points)
    return f'<polyline points="{coords}" fill="none" stroke="{colour}" stroke-width="{width}" opacity="{opacity}"/>'


def disciplines(bg, ink, blue):
    """Four original geometric motifs: flow, oscillation, motion, connectivity."""
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="186" viewBox="0 0 900 186"><rect width="900" height="186" fill="{bg}"/>']
    for i, label in enumerate(("Aerospace", "Electronics", "Robotics", "Systems engineering")):
        cx = 112.5 + 225*i
        s.append(f'<g transform="translate({cx} 73)">')
        # Fine crosshair gives all four mathematically constructed motifs a common datum.
        s.append(f'<path d="M-83 0H83 M0 -58V58" stroke="{blue}" stroke-dasharray="3 5" opacity=".24"/>')
        if i == 0:
            # Conformal mapping of concentric circles: stylised aerodynamic geometry.
            for j in range(16):
                radius = 1.11 + j*.065
                points=[]
                for k in range(241):
                    t=2*m.pi*k/240
                    z=radius*complex(m.cos(t),m.sin(t))-.08+.10j
                    w=z+1/z
                    points.append((w.real*27,-w.imag*25))
                s.append(trace(points,blue,.8,.64))
        elif i == 1:
            # Phase-shifted damped oscillations.
            for j in range(17):
                points=[]
                for k in range(241):
                    x=-78+156*k/240
                    u=k/240
                    y=47*m.sin(2*m.pi*(2.1*u+j/25))*m.exp(-1.6*u)
                    points.append((x,y))
                s.append(trace(points,blue,.77,.62))
        elif i == 2:
            # Family of Lissajous motion trajectories.
            for j in range(17):
                p=j*m.pi/24
                points=[(63*m.sin(3*t+p),50*m.sin(2*t)) for t in (2*m.pi*k/320 for k in range(321))]
                s.append(trace(points,blue,.72,.47))
        else:
            # Circular network: modular arithmetic controls its edge topology.
            nodes=[(60*m.cos(2*m.pi*k/38),54*m.sin(2*m.pi*k/38)) for k in range(38)]
            for k,(x,y) in enumerate(nodes):
                for offset in (9,13):
                    x2,y2=nodes[(k+offset)%len(nodes)]
                    s.append(f'<path d="M{x:.2f} {y:.2f}L{x2:.2f} {y2:.2f}" stroke="{blue}" stroke-width=".7" opacity=".46"/>')
                s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.8" fill="{blue}"/>')
        s.append('</g>')
        s.append(f'<text x="{cx}" y="158" text-anchor="middle" font-family="Georgia,serif" font-size="18" fill="{ink}">{escape(label)}</text>')
        if i < 3:
            s.append(f'<path d="M{225*(i+1)} 15V165" stroke="{blue}" opacity=".22"/>')
    s.append(f'<path d="M24 175H876" stroke="{blue}" stroke-width="1.2"/></svg>')
    return ''.join(s)


if __name__ == "__main__":
    for mode, palette in PALETTES.items():
        for name, generator in (("hero", hero), ("disciplines", disciplines)):
            (ASSETS / f"{name}-{mode}.svg").write_text(generator(*palette), encoding="utf-8")

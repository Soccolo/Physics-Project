#!/usr/bin/env python3
"""Generate all physics-site diagrams as standalone themed SVG files."""
import os, math

INK   = "#1B2A4A"   # primary indigo
DEEP  = "#0A1428"
CYAN  = "#2E9B9B"   # darker cyan for lines on white
CYAN2 = "#5BC8C8"
AMBER = "#C77D24"
RED   = "#B7410E"
GREY  = "#8A93A6"
RULE  = "#D7DBE4"
PAPER = "#FAFBFE"

os.makedirs("dist/img", exist_ok=True)

def save(name, w, h, body, vb=None):
    vb = vb or f"0 0 {w} {h}"
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" font-family="Iowan Old Style, Palatino, Georgia, serif">
<style>
.lbl{{font-size:15px;fill:{INK}}} .sm{{font-size:12px;fill:{GREY}}} .ax{{stroke:{INK};stroke-width:1.4}}
.gr{{stroke:{RULE};stroke-width:.8}} .cy{{stroke:{CYAN};fill:none;stroke-width:2.2}}
.cy2{{stroke:{CYAN2};fill:none;stroke-width:2}} .am{{stroke:{AMBER};fill:none;stroke-width:2.2}}
.rd{{stroke:{RED};fill:none;stroke-width:2.2}} .dash{{stroke-dasharray:5 4}}
.fill-cy{{fill:{CYAN}}} .fill-am{{fill:{AMBER}}} .fill-rd{{fill:{RED}}} .fill-ink{{fill:{INK}}}
text{{fill:{INK}}}
</style>
<rect x="0" y="0" width="{w}" height="{h}" fill="{PAPER}"/>
{body}
</svg>'''
    with open(f"dist/img/{name}.svg","w") as f:
        f.write(svg)
    print("wrote", name)

def arrow(x1,y1,x2,y2,cls="ax",head=7):
    ang=math.atan2(y2-y1,x2-x1)
    a1=ang+math.pi-0.4; a2=ang+math.pi+0.4
    hx1,hy1=x2+head*math.cos(a1),y2+head*math.sin(a1)
    hx2,hy2=x2+head*math.cos(a2),y2+head*math.sin(a2)
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}"/>'
            f'<polygon points="{x2},{y2} {hx1:.1f},{hy1:.1f} {hx2:.1f},{hy2:.1f}" fill="{INK if "ax" in cls or "ink" in cls else CYAN}"/>')

# ============================================================ MECHANICS
# 1. Phase space: a single point + its trajectory (SHO ellipse)
def phase_space():
    cx,cy=210,170; b=[]
    b.append('<line x1="40" y1="170" x2="400" y2="170" class="ax"/>')
    b.append('<line x1="210" y1="310" x2="210" y2="30" class="ax"/>')
    b.append(f'{arrow(40,170,400,170)}{arrow(210,310,210,30)}')
    b.append(f'<text x="406" y="175" class="lbl">q</text><text x="200" y="24" class="lbl">p</text>')
    # ellipse trajectory
    pts=[]
    for i in range(101):
        t=2*math.pi*i/100
        x=cx+110*math.cos(t); y=cy-70*math.sin(t)
        pts.append(f"{x:.1f},{y:.1f}")
    b.append(f'<polyline points="{" ".join(pts)}" class="cy"/>')
    # the state point + arrow showing flow
    px,py=cx+110*math.cos(0.9),cy-70*math.sin(0.9)
    b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" class="fill-cy"/>')
    tx,ty=px-30*math.sin(0.9),py-30*math.cos(0.9)
    b.append(arrow(px,py,tx-8,ty-18,"cy",8))
    b.append(f'<text x="{px+10:.0f}" y="{py-6:.0f}" class="lbl">state (q, p)</text>')
    b.append(f'<text x="250" y="110" class="sm">trajectory =</text><text x="250" y="126" class="sm">flow through phase space</text>')
    save("phase-space",440,330,"\n".join(b))

# 2. Lorentz force: B into page, v, circular motion, F centripetal
def lorentz():
    cx,cy=230,170; r=95; b=[]
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" class="cy2 dash"/>')
    # B into page crosses
    for gx in range(70,400,46):
        for gy in range(60,290,46):
            if (gx-cx)**2+(gy-cy)**2 > (r+8)**2 or (gx-cx)**2+(gy-cy)**2 < (r-50)**2:
                b.append(f'<text x="{gx}" y="{gy}" class="sm" text-anchor="middle">×</text>')
    # particle on circle
    th=-0.6; px,py=cx+r*math.cos(th),cy+r*math.sin(th)
    b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="7" class="fill-cy"/>')
    b.append(f'<text x="{px+8:.0f}" y="{py-8:.0f}" class="lbl">q</text>')
    # velocity (tangent)
    vx,vy=-math.sin(th),math.cos(th)
    b.append(arrow(px,py,px+70*vx,py+70*vy,"cy",8))
    b.append(f'<text x="{px+70*vx+6:.0f}" y="{py+70*vy:.0f}" class="lbl" fill="{CYAN}">v</text>')
    # force toward centre
    fx,fy=(cx-px),(cy-py); fl=math.hypot(fx,fy)
    b.append(arrow(px,py,px+55*fx/fl,py+55*fy/fl,"am",8))
    b.append(f'<text x="{px+30*fx/fl-20:.0f}" y="{py+30*fy/fl+4:.0f}" class="lbl" fill="{AMBER}">F = qv×B</text>')
    b.append(f'<text x="40" y="36" class="sm">B into page (×)  ·  speed constant, only direction bends</text>')
    save("lorentz-force",470,330,"\n".join(b))

# ============================================================ LAGRANGIAN
# 3. Principle of least action: true path + varied paths
def least_action():
    b=[]; x0,y0,x1,y1=60,250,420,110
    b.append(f'<circle cx="{x0}" cy="{y0}" r="6" class="fill-ink"/><text x="{x0-10}" y="{y0+24}" class="lbl">A (t₁)</text>')
    b.append(f'<circle cx="{x1}" cy="{y1}" r="6" class="fill-ink"/><text x="{x1-12}" y="{y1-14}" class="lbl">B (t₂)</text>')
    # varied paths (grey)
    for k,amp in [(-55,1),(-25,1),(30,1),(60,1)]:
        pts=[]
        for i in range(61):
            s=i/60; x=x0+(x1-x0)*s; y=y0+(y1-y0)*s + amp*math.sin(math.pi*s)
            pts.append(f"{x:.1f},{y:.1f}")
        b.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{GREY}" stroke-width="1.2" stroke-dasharray="4 4"/>')
    # true path (cyan, straight-ish geodesic here)
    pts=[]
    for i in range(61):
        s=i/60; x=x0+(x1-x0)*s; y=y0+(y1-y0)*s
        pts.append(f"{x:.1f},{y:.1f}")
    b.append(f'<polyline points="{" ".join(pts)}" class="cy"/>')
    b.append(f'<text x="200" y="165" class="lbl" fill="{CYAN}">true path: δS = 0</text>')
    b.append(f'<text x="150" y="300" class="sm">dashed: nearby imagined paths — all have larger action S = ∫L dt</text>')
    save("least-action",470,330,"\n".join(b))

# 4. Phase-space flow / symplectic: vector field of SHO + area preservation
def symplectic():
    cx,cy=200,165; b=[]
    b.append(f'{arrow(40,165,370,165)}{arrow(200,300,200,30)}')
    b.append(f'<text x="375" y="170" class="lbl">q</text><text x="190" y="24" class="lbl">p</text>')
    # vector field: dq/dt=p, dp/dt=-q  (clockwise)
    for gx in range(90,320,55):
        for gy in range(70,265,48):
            q=(gx-cx)/45.0; p=-(gy-cy)/45.0
            dq,dp=p,-q; L=math.hypot(dq,dp) or 1; sc=16
            x2=gx+sc*dq/L; y2=gy-sc*(dp/L)*-1  # screen y inverted
            x2=gx+sc*dq/L; y2=gy+sc*(-dp)/L
            b.append(arrow(gx,gy,x2,y2,"cy2",5))
    # a little area blob carried by the flow (two positions)
    b.append(f'<rect x="250" y="95" width="34" height="26" fill="{AMBER}" opacity="0.30" stroke="{AMBER}"/>')
    b.append(f'<rect x="118" y="120" width="26" height="34" fill="{AMBER}" opacity="0.30" stroke="{AMBER}"/>')
    b.append(f'<text x="210" y="320" class="sm">flow rotates phase space; the amber area is preserved (Liouville)</text>')
    save("symplectic-flow",420,335,"\n".join(b))

# ============================================================ EM / GAUGE
# 5. E and B from potentials; gauge transform leaves fields unchanged (schematic)
def gauge():
    b=[]
    # two panels: potentials (varying) -> same fields
    b.append(f'<rect x="30" y="50" width="180" height="210" rx="8" fill="none" stroke="{RULE}"/>')
    b.append(f'<rect x="300" y="50" width="180" height="210" rx="8" fill="none" stroke="{RULE}"/>')
    b.append(f'<text x="120" y="40" text-anchor="middle" class="lbl">potentials (φ, A)</text>')
    b.append(f'<text x="390" y="40" text-anchor="middle" class="lbl">fields (E, B)</text>')
    # gauge 1
    b.append(f'<text x="50" y="95" class="sm">choice 1:  φ, A</text>')
    b.append(f'<text x="50" y="150" class="sm">choice 2:  φ − ∂χ/∂t,</text>')
    b.append(f'<text x="78" y="168" class="sm">A + ∇χ</text>')
    b.append(f'<text x="50" y="220" class="sm">(any χ you like)</text>')
    # arrows to same field box
    b.append(arrow(212,100,298,140,"cy2",7))
    b.append(arrow(212,160,298,150,"cy2",7))
    b.append(f'<text x="372" y="150" text-anchor="middle" class="lbl" fill="{CYAN}">same E, B</text>')
    b.append(f'<text x="255" y="290" text-anchor="middle" class="sm">the potentials carry extra information the fields never use — the gauge freedom</text>')
    save("gauge-freedom",510,310,"\n".join(b))

# 6. Aharonov-Bohm: solenoid with B inside, B=0 outside, two electron paths enclosing flux
def aharonov():
    cx,cy=230,165; b=[]
    # solenoid (flux region)
    b.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="{CYAN}" opacity="0.18" stroke="{CYAN}"/>')
    for a in range(0,360,45):
        x=cx+13*math.cos(math.radians(a)); y=cy+13*math.sin(math.radians(a))
        b.append(f'<text x="{x:.0f}" y="{y+4:.0f}" text-anchor="middle" class="sm" fill="{CYAN}">•</text>')
    b.append(f'<text x="{cx}" y="{cy-36}" text-anchor="middle" class="sm" fill="{CYAN}">B ≠ 0 (flux Φ)</text>')
    # source and screen
    b.append(f'<circle cx="60" cy="{cy}" r="6" class="fill-ink"/><text x="40" y="{cy+24}" class="sm">electron</text>')
    b.append(f'<line x1="400" y1="80" x2="400" y2="250" stroke="{INK}" stroke-width="3"/><text x="408" y="170" class="sm">screen</text>')
    # two paths around the solenoid
    b.append(f'<path d="M60 {cy} Q 230 60 400 165" class="cy" fill="none"/>')
    b.append(f'<path d="M60 {cy} Q 230 270 400 165" class="am" fill="none"/>')
    b.append(f'<text x="150" y="92" class="sm" fill="{CYAN}">path 1</text>')
    b.append(f'<text x="150" y="250" class="sm" fill="{AMBER}">path 2</text>')
    b.append(f'<text x="120" y="300" class="sm">B = 0 along both paths, yet the enclosed flux shifts the interference</text>')
    save("aharonov-bohm",470,320,"\n".join(b))

# ============================================================ RELATIVITY
# 7. Light clock: stationary vs moving (time dilation)
def light_clock():
    b=[]
    # stationary clock
    b.append(f'<text x="95" y="40" text-anchor="middle" class="lbl">at rest</text>')
    b.append(f'<line x1="60" y1="70" x2="130" y2="70" class="ax"/><line x1="60" y1="250" x2="130" y2="250" class="ax"/>')
    b.append(f'<line x1="95" y1="70" x2="95" y2="250" class="cy"/>')
    b.append(arrow(95,160,95,120,"cy",6))
    b.append(f'<text x="100" y="270" text-anchor="middle" class="sm">light bounces straight up</text>')
    # moving clock: diagonal path
    ox=300
    b.append(f'<text x="{ox+70}" y="40" text-anchor="middle" class="lbl">moving past you</text>')
    b.append(f'<line x1="{ox}" y1="70" x2="{ox+60}" y2="70" class="ax"/><line x1="{ox+80}" y1="250" x2="{ox+140}" y2="250" class="ax"/>')
    b.append(f'<line x1="{ox+30}" y1="70" x2="{ox+110}" y2="250" class="am"/>')
    b.append(f'<text x="{ox+70}" y="270" text-anchor="middle" class="sm">longer diagonal path</text>')
    b.append(f'<text x="{ox+70}" y="290" text-anchor="middle" class="sm">— same c, so more time per tick</text>')
    save("light-clock",480,310,"\n".join(b))

# 8. Spacetime / light cone with timelike, spacelike, lightlike
def light_cone():
    cx,cy=210,180; b=[]
    b.append(f'{arrow(cx,330,cx,30)}{arrow(40,cy,400,cy)}')
    b.append(f'<text x="{cx-4}" y="24" class="lbl">t</text><text x="406" y="{cy+5}" class="lbl">x</text>')
    # light cone lines (45 deg)
    b.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+140}" y2="{cy-140}" stroke="{AMBER}" stroke-width="2"/>')
    b.append(f'<line x1="{cx}" y1="{cy}" x2="{cx-140}" y2="{cy-140}" stroke="{AMBER}" stroke-width="2"/>')
    b.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+140}" y2="{cy+140}" stroke="{AMBER}" stroke-width="2"/>')
    b.append(f'<line x1="{cx}" y1="{cy}" x2="{cx-140}" y2="{cy+140}" stroke="{AMBER}" stroke-width="2"/>')
    b.append(f'<polygon points="{cx},{cy} {cx+120},{cy-120} {cx-120},{cy-120}" fill="{CYAN}" opacity="0.12"/>')
    b.append(f'<polygon points="{cx},{cy} {cx+120},{cy+120} {cx-120},{cy+120}" fill="{CYAN}" opacity="0.12"/>')
    b.append(f'<text x="{cx+8}" y="{cy-100}" class="sm" fill="{CYAN}">future (timelike)</text>')
    b.append(f'<text x="{cx-115}" y="{cy+108}" class="sm" fill="{CYAN}">past</text>')
    b.append(f'<text x="{cx+95}" y="{cy-126}" class="sm" fill="{AMBER}">light</text>')
    b.append(f'<text x="320" y="{cy-8}" class="sm">spacelike:</text><text x="320" y="{cy+10}" class="sm">no causal link</text>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="5" class="fill-ink"/><text x="{cx+6}" y="{cy+18}" class="sm">here, now</text>')
    save("light-cone",440,360,"\n".join(b))

# ============================================================ QUANTUM
# 9. State vector as a vector in 2D (Bloch-ish / superposition)
def state_vector():
    cx,cy=170,250; b=[]
    b.append(f'{arrow(cx,cy,cx,40,"ax")}{arrow(cx,cy,360,cy,"ax")}')
    b.append(f'<text x="{cx-22}" y="48" class="lbl">|1⟩</text><text x="366" y="{cy+5}" class="lbl">|0⟩</text>')
    ang=math.radians(58); L=180
    ex,ey=cx+L*math.cos(ang),cy-L*math.sin(ang)
    b.append(arrow(cx,cy,ex,ey,"cy",9))
    b.append(f'<text x="{ex-30}" y="{ey-10}" class="lbl" fill="{CYAN}">|ψ⟩ = α|0⟩ + β|1⟩</text>')
    # projections
    b.append(f'<line x1="{ex:.0f}" y1="{ey:.0f}" x2="{ex:.0f}" y2="{cy}" class="gr dash"/>')
    b.append(f'<line x1="{ex:.0f}" y1="{ey:.0f}" x2="{cx}" y2="{ey:.0f}" class="gr dash"/>')
    b.append(f'<text x="{(cx+ex)/2-8:.0f}" y="{cy+18}" class="sm">|α|² → P(0)</text>')
    b.append(f'<text x="{cx-40}" y="{(cy+ey)/2:.0f}" class="sm" text-anchor="end">|β|² → P(1)</text>')
    # arc
    b.append(f'<path d="M {cx+50} {cy} A 50 50 0 0 0 {cx+50*math.cos(ang):.0f} {cy-50*math.sin(ang):.0f}" fill="none" stroke="{GREY}"/>')
    save("state-vector",400,300,"\n".join(b))

# ============================================================ STAT MECH
# 10. Microstates -> macrostate (gas in box, few vs many arrangements)
def microstates():
    b=[]
    def box(x,y,pts,label):
        s=[f'<rect x="{x}" y="{y}" width="120" height="90" fill="none" stroke="{INK}" stroke-width="1.4"/>']
        for (px,py) in pts:
            s.append(f'<circle cx="{x+px}" cy="{y+py}" r="4" class="fill-cy"/>')
        s.append(f'<text x="{x+60}" y="{y+112}" text-anchor="middle" class="sm">{label}</text>')
        return "".join(s)
    # ordered: all in one corner
    ordered=[(12,12),(24,14),(16,24),(28,26),(20,34)]
    b.append(box(40,60,ordered,"few ways (low entropy)"))
    # disordered: spread
    import random; random.seed(3)
    spread=[(random.randint(10,110),random.randint(10,80)) for _ in range(5)]
    b.append(box(240,60,spread,"many ways (high entropy)"))
    b.append(arrow(168,105,238,105,"cy2",8))
    b.append(f'<text x="203" y="98" text-anchor="middle" class="sm" fill="{CYAN}">S = k ln Ω</text>')
    b.append(f'<text x="200" y="225" text-anchor="middle" class="sm">systems drift toward macrostates with more microstates — that is the arrow of time</text>')
    save("microstates",420,245,"\n".join(b))

# 11. Boltzmann distribution curve
def boltzmann():
    b=[]; x0,y0=60,250; W,H=330,210
    b.append(f'{arrow(x0,y0,x0+W,y0)}{arrow(x0,y0,x0,y0-H)}')
    b.append(f'<text x="{x0+W+4}" y="{y0+5}" class="lbl">E</text><text x="{x0-46}" y="{y0-H+12}" class="lbl">P(E)</text>')
    pts=[]
    for i in range(0,301):
        E=i/300*5; x=x0+ i/300*W; y=y0-160*math.exp(-E)
        pts.append(f"{x:.1f},{y:.1f}")
    b.append(f'<polyline points="{" ".join(pts)}" class="cy"/>')
    # two temperature curves
    for lam,c,lab,yo in [(0.5,CYAN2,"low T",40),(2.0,AMBER,"high T",0)]:
        pts=[]
        for i in range(0,301):
            E=i/300*5; x=x0+i/300*W; y=y0-160*math.exp(-E/lam) if lam<1 else y0-90*math.exp(-E/lam)
            pts.append(f"{x:.1f},{y:.1f}")
    b.append(f'<text x="{x0+120}" y="{y0-150}" class="sm" fill="{CYAN}">P(E) ∝ e^(−E/kT)</text>')
    b.append(f'<text x="{x0+60}" y="{y0+30}" class="sm">high-energy states exponentially suppressed</text>')
    save("boltzmann",430,300,"\n".join(b))

# ============================================================ THERMODYNAMICS
# 12. Heat engine schematic (hot res -> engine -> cold res, work out)
def heat_engine():
    b=[]
    b.append(f'<rect x="40" y="40" width="300" height="44" rx="6" fill="{RED}" opacity="0.18" stroke="{RED}"/>')
    b.append(f'<text x="190" y="68" text-anchor="middle" class="lbl" fill="{RED}">hot reservoir  T_H</text>')
    b.append(f'<rect x="40" y="270" width="300" height="44" rx="6" fill="{CYAN}" opacity="0.18" stroke="{CYAN}"/>')
    b.append(f'<text x="190" y="298" text-anchor="middle" class="lbl" fill="{CYAN}">cold reservoir  T_C</text>')
    b.append(f'<circle cx="190" cy="177" r="52" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>')
    b.append(f'<text x="190" y="182" text-anchor="middle" class="lbl">engine</text>')
    b.append(arrow(190,86,190,123,"rd",8))
    b.append(f'<text x="200" y="110" class="sm" fill="{RED}">Q_H in</text>')
    b.append(arrow(190,231,190,268,"cy",8))
    b.append(f'<text x="200" y="255" class="sm" fill="{CYAN}">Q_C out</text>')
    b.append(arrow(242,177,330,177,"am",8))
    b.append(f'<text x="300" y="168" text-anchor="middle" class="lbl" fill="{AMBER}">work W</text>')
    b.append(f'<text x="190" y="345" text-anchor="middle" class="sm">W = Q_H − Q_C   ·   efficiency η = 1 − Q_C/Q_H ≤ 1 − T_C/T_H</text>')
    save("heat-engine",380,360,"\n".join(b))

# 13. The four laws as a ladder / PV diagram for first law
def pv_diagram():
    b=[]; x0,y0=70,260; W,H=320,210
    b.append(f'{arrow(x0,y0,x0+W,y0)}{arrow(x0,y0,x0,y0-H)}')
    b.append(f'<text x="{x0+W+4}" y="{y0+5}" class="lbl">V</text><text x="{x0-30}" y="{y0-H+12}" class="lbl">P</text>')
    # isotherm PV=const
    pts=[]
    for i in range(0,201):
        V=0.6+i/200*3.2; x=x0+(V-0.6)/3.2*W*0.92; y=y0-(2.4/V)*70
        if y>y0-H+6: pts.append(f"{x:.1f},{y:.1f}")
    b.append(f'<polyline points="{" ".join(pts)}" class="cy"/>')
    b.append(f'<text x="{x0+150}" y="{y0-150}" class="sm" fill="{CYAN}">isotherm  (PV = const)</text>')
    # shaded work area under a segment
    b.append(f'<text x="{x0+60}" y="{y0+30}" class="sm">area under the curve = work done by the gas</text>')
    save("pv-diagram",430,310,"\n".join(b))

# ============================================================ ECONOPHYSICS
# 14. Wealth as Hamiltonian: kinetic(liquid) <-> potential(reserves)
def wealth_hamiltonian():
    cx,cy=210,160; b=[]
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="130" ry="80" fill="none" stroke="{GREY}" stroke-dasharray="4 4"/>')
    b.append(f'<rect x="40" y="135" width="120" height="50" rx="8" fill="{CYAN}" opacity="0.16" stroke="{CYAN}"/>')
    b.append(f'<text x="100" y="158" text-anchor="middle" class="sm" fill="{CYAN}">liquid capital</text>')
    b.append(f'<text x="100" y="174" text-anchor="middle" class="sm" fill="{CYAN}">(kinetic)</text>')
    b.append(f'<rect x="260" y="135" width="120" height="50" rx="8" fill="{AMBER}" opacity="0.16" stroke="{AMBER}"/>')
    b.append(f'<text x="320" y="158" text-anchor="middle" class="sm" fill="{AMBER}">reserves</text>')
    b.append(f'<text x="320" y="174" text-anchor="middle" class="sm" fill="{AMBER}">(potential)</text>')
    b.append(arrow(165,150,255,150,"cy2",7))
    b.append(arrow(255,170,165,170,"am",7))
    b.append(f'<text x="210" y="60" text-anchor="middle" class="lbl">total wealth conserved</text>')
    b.append(f'<text x="210" y="80" text-anchor="middle" class="sm">H = kinetic + potential</text>')
    save("wealth-hamiltonian",420,270,"\n".join(b))

# 15. Fat tails: gaussian vs power-law
def fat_tails():
    b=[]; x0,y0=60,250; W,H=340,210
    b.append(f'{arrow(x0,y0,x0+W,y0)}{arrow(x0,y0,x0,y0-H)}')
    b.append(f'<text x="{x0+W+4}" y="{y0+5}" class="lbl">return</text><text x="{x0-34}" y="{y0-H+12}" class="lbl">P</text>')
    cxp=x0+W*0.42
    # gaussian
    pts=[]
    for i in range(0,301):
        x=x0+i/300*W; z=(x-cxp)/40; y=y0-150*math.exp(-z*z/2)
        pts.append(f"{x:.1f},{y:.1f}")
    b.append(f'<polyline points="{" ".join(pts)}" class="cy2"/>')
    # fat-tailed (heavier power-law tail, clearly distinct)
    pts=[]
    for i in range(0,301):
        x=x0+i/300*W; z=(x-cxp)/40; y=y0-150*(1+z*z/1.4)**(-1.3)
        pts.append(f"{x:.1f},{y:.1f}")
    b.append(f'<polyline points="{" ".join(pts)}" class="rd"/>')
    b.append(f'<text x="{cxp+10}" y="{y0-150}" class="sm" fill="{CYAN2}">Gaussian</text>')
    b.append(f'<text x="{x0+W-86}" y="{y0-58}" class="sm" fill="{RED}">fat tail (Lévy)</text>')
    b.append(f'<text x="{x0+30}" y="{y0+30}" class="sm">real returns have far heavier tails than the bell curve — bigger crashes</text>')
    save("fat-tails",440,300,"\n".join(b))

phase_space(); lorentz(); least_action(); symplectic(); gauge(); aharonov()
light_clock(); light_cone(); state_vector(); microstates(); boltzmann()
heat_engine(); pv_diagram(); wealth_hamiltonian(); fat_tails()
print("ALL DIAGRAMS DONE")

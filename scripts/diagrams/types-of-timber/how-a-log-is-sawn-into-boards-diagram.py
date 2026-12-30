import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1500,'A log sawn straight through gives boards with rings lying flat. A log sawn in quarters gives boards with rings standing up')
SAP,HE,G,CUT='#f0dfbb','#dcae74','#b07f45','#3a2818'
def log(cx,cy,R,i):
    s.circ(cx,cy,R,'#8a6a45','bark',3); s.circ(cx,cy,R-16,SAP,'log',2); s.circ(cx,cy,R-62,HE,'log',0)
    for r in range(34,R-20,34): s.raw(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{G}" stroke-width="2.6"/>')
    s.raw(f'<clipPath id="k{i}"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>')
R=330; cy=520
s.text('Sawn straight through',450,100,68,'middle',LEAD); s.text('Quarter sawn',1350,100,68,'middle',LEAD)
log(450,cy,R,1); s.raw('<g clip-path="url(#k1)">')
for k in range(-3,5): s.ln((100,cy+(k-.5)*84),(800,cy+(k-.5)*84),7,CUT)
s.raw('</g>')
log(1350,cy,R,2); c=1350
for q in range(4):
    a=math.radians(45+90*q); u=(math.cos(a),math.sin(a)); v=(-u[1],u[0]); a0,a1=math.radians(90*q),math.radians(90*q+90)
    s.raw(f'<clipPath id="q{q}"><path d="M{c} {cy}L{c+R*math.cos(a0):.1f} {cy+R*math.sin(a0):.1f}A{R} {R} 0 0 1 {c+R*math.cos(a1):.1f} {cy+R*math.sin(a1):.1f}z"/></clipPath><g clip-path="url(#q{q})">')
    for k in range(-3,3):
        o=(k+.5)*70; s.ln((c+v[0]*o-u[0]*10,cy+v[1]*o-u[1]*10),(c+v[0]*o+u[0]*400,cy+v[1]*o+u[1]*400),6,CUT)
    s.raw('</g>')
s.ln((c-R,cy),(c+R,cy),8,CUT); s.ln((c,cy-R),(c,cy+R),8,CUT)
# one board from each, end on, with its face
def bd(x,y,kind):
    W,H,dx,dy=520,120,150,-130; c1=PAL['oak']; n='b'+kind
    s.poly([(x,y),(x+W,y),(x+W+dx,y+dy),(x+dx,y+dy)],shade(c1,1.1),n+'f',2.8); s.poly([(x+W,y),(x+W+dx,y+dy),(x+W+dx,y+dy+H),(x+W,y+H)],shade(c1,.88),n+'s',2.8); s.rect(x,y,W,H,c1,n,2.8)
    s.raw(f'<clipPath id="e{kind}"><rect x="{x}" y="{y}" width="{W}" height="{H}"/></clipPath><g clip-path="url(#e{kind})">')
    if kind=='f':
        for r in range(150,620,34): s.raw(f'<ellipse cx="{x+W/2}" cy="{y+H+170}" rx="{r*1.5:.0f}" ry="{r}" fill="none" stroke="{G}" stroke-width="3"/>')
    else:
        for k in range(17): s.raw(f'<path d="M{x-10+k*33} {y+H}q10 -60 4 -{H}" fill="none" stroke="{G}" stroke-width="3"/>')
    s.raw('</g>')
    P=lambda u,v:(x+W*u+dx*v,y+dy*v)
    if kind=='f':
        for w,v in ((.06,.38),(.13,.62),(.2,.86)):          # the arched grain on the face of a flat-sawn board
            s.raw('<path d="M'+'L'.join(f'{x_:.0f} {y_:.0f}' for x_,y_ in (P(.5+w*t,v*(1-abs(t)**2.6)) for t in np.linspace(-1,1,25)))+f'" fill="none" stroke="{G}" stroke-width="2.6"/>')
        for u in (.07,.14,.21,.79,.86,.93): s.ln(P(u,.02),P(u,.98),2.6,G)
    else:
        for k in range(1,16): s.ln(P(k/16,.02),P(k/16,.98),2.4,G)
bd(120,1130,'f'); bd(1020,1130,'q')
s.label('Rings lie flat',290,1390,(340,1200),'bf',frm='t'); s.label('Rings stand up',1160,1390,(1250,1200),'bq',frm='t')
s.text('More likely to cup',450,1470,54,'middle',LEAD); s.text('Stays flatter',1350,1470,54,'middle',LEAD)
s.finish(out(__file__))

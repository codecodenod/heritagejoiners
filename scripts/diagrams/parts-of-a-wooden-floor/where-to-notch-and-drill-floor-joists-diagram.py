import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
JO='#e6c894'; NO='#a63a22'; GR='#7f9a6b'; BL='#c99a4a'; BR='#c98a6d'
s=Svg(1800,1180,'Where a floor joist can be notched and drilled, shown as a share of the span')
L,R=110,1690; span=R-L; y0,y1=420,700; h=y1-y0; X=lambda f:L+f*span
s.rect(L-80,y1,80,190,BR,'sup'); s.rect(R,y1,80,190,BR,'sup')
s.rect(L-80,y0,span+160,h,JO,'joist',3)
for a,b,c,n in ((.07,.25,GR,'notch zone'),(.75,.93,GR,'notch zone r'),(.25,.40,BL,'hole zone'),(.60,.75,BL,'hole zone r')): s.raw(f'<path d="M{X(a):.0f} {y0+2}H{X(b):.0f}V{y1-2}H{X(a):.0f}z" fill="{c}" fill-opacity=".5"/>'); s.hit.append(([(X(a),y0),(X(b),y0),(X(b),y1),(X(a),y1)],n))
s.ln((L-80,(y0+y1)/2),(R+80,(y0+y1)/2),2.4,'#8a6943','16 12')
for f in (.14,.86):
    s.raw(f'<path d="M{X(f)-34:.0f} {y0-3}V{y0+h/8:.0f}H{X(f)+34:.0f}V{y0-3}" fill="{BG}" stroke="{LINE}" stroke-width="3"/>'); s.hit.append(([(X(f)-34,y0-3),(X(f)+34,y0-3),(X(f)+34,y0+h/8),(X(f)-34,y0+h/8)],'notch'))
for f in (.325,.675): s.circ(X(f),(y0+y1)/2,h/8,BG,'hole',3)
for f in (0,.07,.25,.40,.60,.75,.93,1): s.ln((X(f),y1+14),(X(f),y1+58),3)
s.ln((L,y1+36),(R,y1+36),3)
for f,t in ((.07,'7%'),(.25,'25%'),(.40,'40%')): s.text(t,X(f),y1+112,48,'middle')
for f,t in ((.60,'40%'),(.75,'25%'),(.93,'7%')): s.text(t,X(f),y1+112,48,'middle')
s.text('Share of the span, measured from each support',900,y1+186,46,'middle')
s.label('Notch: 1/8 of depth at most',60,130,(X(.14),y0+17),'notch',size=52)
s.label('Hole: 1/4 of depth at most',1070,130,(X(.675),(y0+y1)/2-8),'hole',size=52)
s.label('Leave the middle',900,300,(X(.5),y0+70),'joist',a='middle')
# key
for x,c,t in ((230,GR,'Notches here'),(1000,BL,'Holes here')):
    s.raw(f'<path d="M{x} 1040h70v70h-70z" fill="{c}" fill-opacity=".6" stroke="{LINE}" stroke-width="2.4"/>'); s.text(t,x+95,1094,56)
s.finish(out(__file__))

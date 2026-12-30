import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1330,'Three slices through a mortice and tenon. One held with wedges. One with the peg holes set out of line. One with the peg driven in, pulling the shoulder tight')
A,B,W=PAL['oak'],PAL['oak_light'],'#c08b4e'; G=PAL['grain']
def vg(x0,x1,y0,y1,n):
    for k in range(n):
        x=x0+(x1-x0)*(k+.6)/n; d=(y1-y0)*(.03+.05*((k*7)%5)); s.ln((x,y0+d),(x,y1-d*.6),1.8,G)
def hg(x0,x1,y0,y1,n):
    for k in range(n):
        y=y0+(y1-y0)*(k+.6)/n; d=(x1-x0)*(.03+.05*((k*7)%5)); s.ln((x0+d,y),(x1-d*.6,y),1.8,G)
def panel(x,h1,h2,gap=0,flare=0,through=True):
    s.text(h1,x+290,92,62,'middle',PAL['heading']); s.text(h2,x+290,160,62,'middle',PAL['heading']) if h2 else 0
    px0,px1=x+95,x+345; y0,y1=250,1060; ty0,ty1=505,805
    s.rect(px0,y0,px1-px0,y1-y0,A,'post'); vg(px0,px1,y0,ty0-50,4); vg(px0,px1,ty1+50,y1,4)
    end=px0 if through else px0+40
    # the mortice, then the tenon in it
    s.poly([(end,ty0-flare),(px1,ty0),(px1,ty1),(end,ty1+flare)],'#6b4a2c','gap')
    r0=px1+gap; tl=end+gap
    s.poly([(tl,ty0),(r0,ty0),(r0,ty0-55),(x+560,ty0-55),(x+560,ty1+55),(r0,ty1+55),(r0,ty1),(tl,ty1)],B,'rail'); hg(tl,x+560,ty0,ty1,6)
    return px0,px1,ty0,ty1,r0
# wedged
px0,px1,ty0,ty1,r0=panel(20,'Wedged','',flare=44)
for q in ([(px0-14,ty0-46),(px1-70,ty0-10),(px1-70,ty0),(px0-14,ty0)],[(px0-14,ty1+46),(px1-70,ty1+10),(px1-70,ty1),(px0-14,ty1)]): s.poly(q,W,'wedge')
s.label('Wedges',45,1200,(px0+40,ty1+20),'wedge'); s.label('Tenon',330,1280,(px1-60,ty1-70),'rail')
# pegged, holes out of line
px0,px1,ty0,ty1,r0=panel(620,'Pegged:','holes out of line',gap=26,through=False)
cy=(ty0+ty1)/2; hx=px0+130; r=44
s.circ(hx+26+30,cy,r,'#6b4a2c','thole'); s.raw(f'<circle cx="{hx}" cy="{n1(cy)}" r="{r}" fill="none" stroke="{LINE}" stroke-width="5" stroke-dasharray="13 10"/>'); s.hit.append(([(hx-r-7,cy-14),(hx-r+7,cy-14),(hx-r+7,cy+14),(hx-r-7,cy+14)],'phole'))
s.poly([(px1,ty0-55),(r0,ty0-55),(r0,ty0),(px1,ty0)],'#e9b3a6','open',0); s.poly([(px1,ty1),(r0,ty1),(r0,ty1+55),(px1,ty1+55)],'#e9b3a6','open',0)
s.label('Post hole',640,1200,(hx-r,cy),'phole'); s.label('Tenon hole',830,1280,(hx+62,cy+10),'thole'); s.label('Gap',1100,1200,((px1+r0)/2,ty1+28),'open')
# pegged, tight
px0,px1,ty0,ty1,r0=panel(1220,'Pegged:','pulled up tight',through=False)
hx=px0+130; s.circ(hx,cy,r,W,'peg',3.2); s.circ(hx,cy,r*.5,W,'peg',1.4)
ay=ty0-105; s.ln((px1+190,ay),(px1+40,ay),7,LEAD); s.poly([(px1+14,ay),(px1+56,ay-24),(px1+56,ay+24)],LEAD,'arrow',0)
s.label('Oak peg',1290,1200,(hx,cy+20),'peg'); s.label('No gap',1560,1280,(px1+2,ty1+28),'rail')
s.finish(out(__file__))

import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
import random; random.seed(3)
s=Svg(1800,1180,'End views of the same nominal timber: 50 by 100 sawn, about 44 by 94 once planed, and 38 by 89 CLS with rounded corners')
K=6.2; G='#c79f63'; top=300
def dim(a,b,vert):
    s.ln(a,b,4,LEAD)
    for p in (a,b): s.ln((p[0]-16,p[1]),(p[0]+16,p[1]),4,LEAD) if vert else s.ln((p[0],p[1]-16),(p[0],p[1]+16),4,LEAD)
def panel(i,h,note,w,d,kind):
    ox=600*i; cx=ox+375; bx,by=cx-25*K,top; x,y=cx-w*K/2,top+(100-d)*K/2
    s.text(h,ox+300,105,72,'middle',LEAD); s.text(note,ox+300,185,54,'middle')
    if kind!='sawn': s.raw(f'<rect x="{bx:.0f}" y="{by}" width="{50*K:.0f}" height="{100*K:.0f}" fill="none" stroke="{LEAD}" stroke-width="3.5" stroke-dasharray="14 12"/>')
    r=0 if kind!='cls' else 3*K
    if kind=='sawn':
        j=lambda: random.uniform(-1.8,1.8); pts=[(x+w*K*t,y+j()) for t in np.linspace(0,1,22)]+[(x+w*K+j(),y+d*K*t) for t in np.linspace(0,1,44)]+[(x+w*K*(1-t),y+d*K+j()) for t in np.linspace(0,1,22)]+[(x+j(),y+d*K*(1-t)) for t in np.linspace(0,1,44)]
    else:
        pts=[]
        for px,py,a0 in ((x+r,y+r,180),(x+w*K-r,y+r,270),(x+w*K-r,y+d*K-r,0),(x+r,y+d*K-r,90)): pts+=[(px+r*math.cos(math.radians(a0+a)),py+r*math.sin(math.radians(a0+a))) for a in ((0,) if not r else range(0,91,15))]
    s.poly(pts,PAL['softwood'],kind,3); s.raw(f'<clipPath id="c{i}"><path d="M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in pts)+f'z"/></clipPath><g clip-path="url(#c{i})">'+''.join(f'<circle cx="{cx-190+40*i}" cy="{top+50*K+60}" r="{q}" fill="none" stroke="{G}" stroke-width="{3 if q%68 else 5}"/>' for q in range(34,660,34))+'</g>'); s.poly(pts,'none','',3); s.hit.pop()
    dim((bx-38,y),(bx-38,y+d*K),True); dim((x,by+100*K+42),(x+w*K,by+100*K+42),False)
    s.text(f'{d}',bx-62,top+50*K+18,56,'end'); s.text(f'{w}',cx,by+100*K+112,56,'middle')
panel(0,'Sawn','Rough faces',50,100,'sawn'); panel(1,'Planed','Smooth all round',44,94,'planed'); panel(2,'CLS','Rounded corners',38,89,'cls')
for x in (600,1200): s.ln((x,50),(x,1060),3,'#d9c8a8')
s.text('Sizes in mm. Dashed line shows 50 x 100 sawn',900,1140,52,'middle',LEAD)
s.finish(out(__file__))

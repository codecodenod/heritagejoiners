import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
import random; random.seed(11)
s=Svg(1800,1410,'The corner of four sheet materials: plywood in crossed layers, OSB in flat strands, chipboard in small chips and MDF in fine fibres')
LX,LY,H=1.25,.8,.24
for (x,y),h,n in (((0,0),'Plywood','Thin layers, glued crossways'),((900,0),'OSB','Flat strands, pressed and glued'),((0,700),'Chipboard','Small chips and glue'),((900,700),'MDF','Fine wood fibres and glue')):
    s.text(h,x+450,y+105,72,'middle',LEAD); s.text(n,x+450,y+178,52,'middle')
def cam(x,y): s.cam(-32,27,540,(x+277,y+655))
def pt(k,a,b): return {'top':V(a,b,H),'side':V(a,0,b),'end':V(0,a,b)}[k]
def line(a,b,lw,col): s.ln(s.pr(a),s.pr(b),lw,col)
CLIP=0
def bits(k,na,sz,cols,z0=0,z1=H,line=False):
    """Scatter flakes on one face, trimmed at its edges. sz gives the length range, the width range and how much they turn."""
    global CLIP; CLIP+=1; A,B0,B1={'top':(LX,0,LY),'side':(LX,z0,z1),'end':(LY,z0,z1)}[k]
    J=lambda q: 'M'+'L'.join('%.0f %.0f'%s.pr(pt(k,*p)) for p in q)+'z'
    s.raw(f'<clipPath id="f{CLIP}"><path d="{J([(0,B0),(A,B0),(A,B1),(0,B1)])}"/></clipPath><g clip-path="url(#f{CLIP})"'+(' stroke="#a9763a" stroke-width="1.4"' if line else '')+'>'); by={c:[] for c in cols}
    for _ in range(na):
        l,w=random.uniform(*sz[0]),random.uniform(*sz[1]); an=random.gauss(0,sz[2]); ca,sa=math.cos(an),math.sin(an); c=(random.uniform(0,A),random.uniform(B0,B1)); col=random.choice(cols)
        d=J([(c[0]+u*l/2*ca-v*w/2*sa,c[1]+u*l/2*sa+v*w/2*ca) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))])
        if line: s.raw(f'<path d="{d}" fill="{col}"/>')
        else: by[col].append(d)
    for c,d in by.items():
        if d: s.raw(f'<path d="{"".join(d)}" fill="{c}"/>')
    s.raw('</g>')
    q=[s.pr(pt(k,*p)) for p in ((0,0),(A,0),(A,LY if k=='top' else H),(0,LY if k=='top' else H))]; s.poly(q,'none','',2.6); s.hit.pop()
# plywood: five layers, the top ones cut back to show the grain turning
cam(0,0); t=H/5; back=(0,0,0,.2,.42)
for i in range(5):
    x0=back[i]; along=i%2==0; c=PAL['oak_light'] if along else PAL['oak']; s.box((x0,0,i*t),(LX,LY,(i+1)*t),c,'ply',2.4); g='#b98a50'; z=(i+1)*t
    if i>=2:
        a,b=x0,(back[i+1] if i<4 else LX)
        if along:
            for v in np.linspace(.06,LY-.06,9): line(V(a+.02,v,z),V(b-.0,v,z),2,g)
        else:
            for u in np.linspace(a+.04,b-.03,4): line(V(u,.02,z),V(u,LY-.02,z),2,g)
    if along:
        for v in (.35,.68): line(V(x0+.03,0,i*t+t*v),V(LX-.03,0,i*t+t*v),1.7,g)
        for v in np.linspace(.04,LY-.04,17): line(V(x0,v,i*t+t*.4),V(x0,v,i*t+t*.6),2.4,g)
    else:
        for u in np.linspace(x0+.04,LX-.04,26): line(V(u,0,i*t+t*.4),V(u,0,i*t+t*.6),2.4,g)
        for v in (.35,.68): line(V(x0,.03,i*t+t*v),V(x0,LY-.03,i*t+t*v),1.7,g)
# OSB
cam(900,0); s.box((0,0,0),(LX,LY,H),'#d9ac68','osb',2.6)
OC=('#e6c288','#dbb070','#cf9c56','#eed09c','#c98f4a')
bits('top',220,((.16,.32),(.03,.06),.55),OC,line=True); bits('side',120,((.07,.099),(.008,.014),.12),('#a9763a','#efd29e','#8f5f2c')); bits('end',90,((.05,.09),(.008,.014),.12),('#94652f','#e0bd84','#7d5226'))
# chipboard: fine at the faces, coarse in the middle
cam(0,700); s.box((0,0,0),(LX,LY,H),'#d9bd8c','chip',2.6)
CC=('#b98d55','#eedab2','#a5794a','#c9a56c')
bits('top',230,((.012,.024),(.006,.012),1.5),CC); bits('side',190,((.03,.055),(.012,.022),.5),CC,.05,H-.05); bits('end',110,((.03,.055),(.012,.022),.5),('#9a7140','#d9bd8c','#8a6236'),.05,H-.05)
bits('side',70,((.012,.02),(.006,.01),.5),CC,0,.05); bits('side',70,((.012,.02),(.006,.01),.5),CC,H-.05,H)
# MDF
cam(900,700); s.box((0,0,0),(LX,LY,H),'#b8905f','mdf',2.6)
bits('side',90,((.012,.022),(.004,.006),.2),('#a37c4c','#c6a072')); bits('end',50,((.012,.022),(.004,.006),.2),('#8f6b40','#ab8555')); bits('top',110,((.014,.024),(.004,.006),1.5),('#b18857','#cda87a'))
s.ln((900,50),(900,1360),3,'#d9c8a8'); s.ln((50,705),(1750,705),3,'#d9c8a8')
s.finish(out(__file__))

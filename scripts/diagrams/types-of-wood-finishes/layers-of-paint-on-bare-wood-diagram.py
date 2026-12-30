import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1180,'Painted wood with each layer stepped back: bare wood, knotting over the knot, primer, undercoat and two top coats')
s.cam(-16,34,690,(152,900))
W,D,H=2.4,.62,.24; WOOD=PAL['softwood']
s.box((0,0,0),(W,D,H),WOOD,'wood')
for y in (.07,.15,.45,.54): s.ln(s.pr(V(.03,y,H)),s.pr(V(1.0,y+.01,H)),2,'#c9a874')
for z in (.05,.1,.15,.2): s.ln(s.pr(V(.02,0,z)),s.pr(V(W-.02,0,z+.006)),1.8,'#c9a874')
def disc(cx,cy,r,z,col,name,lw=2.2,k=1): s.poly([s.pr(V(cx+r*k*math.cos(t),cy+r*math.sin(t),z)) for t in np.linspace(0,6.283,30)[:-1]],col,name,lw)
for r,c in ((.075,'#c08c52'),(.05,'#96612f'),(.022,'#6f4522')): disc(.2,.3,r,H,c,'knot',1.8,1.25)
disc(.62,.3,.15,H,'#d9a45c','knotting',2.4,1.2)
for r,c in ((.07,'#a8703a'),(.045,'#8a5729')): disc(.62,.3,r,H,c,'knotted',1.4,1.25)
T=.034; z=H
for x,c,n in ((.95,PAL['painted'],'primer'),(1.3,'#cfc9bc','undercoat'),(1.65,shade(PAL['underlay'],1.12),'top1'),(2.0,PAL['underlay'],'top2')):
    s.box((x,0,z),(W,D,z+T),c,n); z+=T
s.label('Bare knot',40,330,V(.2,.32,H),'knot',frm='b')
s.label('Knotting',400,235,V(.66,.43,H),'knotting',frm='b')
s.label('Undercoat',790,170,V(1.47,.5,H+2*T),'undercoat',frm='b')
s.label('Second top coat',1250,95,V(2.2,.5,H+4*T),'top2',frm='b')
s.label('Bare wood',60,1110,V(.3,.05,H),'wood',frm='t')
s.label('Primer',640,1110,V(1.12,.08,H+T),'primer',frm='t')
s.label('First top coat',1120,1110,V(1.82,.08,H+3*T),'top1',frm='t')
s.finish(out(__file__))

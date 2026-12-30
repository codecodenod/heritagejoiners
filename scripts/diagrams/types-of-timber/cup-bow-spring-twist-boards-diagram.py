import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1290,'Four boards that have moved as they dried: cupped across the width, bowed along the face, sprung along the edge and twisted end to end')
L,W,T=1.5,.42,.07; C=PAL['oak']; N=24
def board(o,f,name):
    """f(u,v,w) gives a point on the warped board: u along the length, v across the width, w up through the thickness, each 0 to 1."""
    T_=np.linspace(0,1,19); s.cam(-32,27,530,o)
    def face(col,*edges): s.poly([s.pr(f(*e(k))) for e in edges for k in T_],shade(C,col),name,0)
    face(1.1,lambda t:(t,0,1),lambda t:(1,t,1),lambda t:(1-t,1,1),lambda t:(0,1-t,1))
    face(1,lambda t:(t,0,0),lambda t:(1-t,0,1))
    face(.86,lambda t:(0,t,0),lambda t:(0,1-t,1))
    def path(fn,n=19,lw=2.8,col=LINE): s.raw('<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in (s.pr(f(*fn(t))) for t in np.linspace(0,1,n)))+f'" fill="none" stroke="{col}" stroke-width="{lw}" stroke-linecap="round" stroke-linejoin="round"/>')
    for v in (.14,.27,.4,.54,.68,.84): path(lambda t,v=v:(.03+.94*t,v,1),lw=2,col='#b98a50')
    for e in (lambda t:(t,0,0),lambda t:(t,0,1),lambda t:(t,1,1),lambda t:(0,t,0),lambda t:(0,t,1),lambda t:(1,t,1),lambda t:(0,0,t),lambda t:(0,1,t),lambda t:(1,0,t)): path(e)
def dash(a,b): s.ln(s.pr(a),s.pr(b),4.5,LEAD,'16 13')
P=lambda u,v,w: V(L*u,W*v,T*w)
def tw_(u,v,w):
    a=math.radians(30)*u; y,z=W*(v-.5),T*w; return V(L*u,W*.5+y*math.cos(a)-z*math.sin(a),y*math.sin(a)+z*math.cos(a))
for (x,y),h,n in (((0,0),'Cup','Hollow across the width'),((900,0),'Bow','Curved along the face'),((0,640),'Spring','Curved along the edge'),((900,640),'Twist','One end out of line')):
    s.text(h,x+450,y+105,72,'middle',LEAD); s.text(n,x+450,y+178,54,'middle')
board((172,570),lambda u,v,w:P(u,v,w)+V(0,0,.085*(2*v-1)**2),'cup'); dash(V(0,0,.085+T),V(0,W,.085+T))
board((1072,570),lambda u,v,w:P(u,v,w)+V(0,0,.17*(1-(2*u-1)**2)),'bow'); dash(V(0,0,0),V(L,0,0))
board((172,1210),lambda u,v,w:P(u,v,w)+V(0,.17*(1-(2*u-1)**2),0),'spring'); dash(V(0,0,T),V(L,0,T))
board((1072,1210),tw_,'twist'); dash(V(L,0,0),V(L,0,T)); dash(V(L,0,T),V(L,W,T))
s.ln((900,50),(900,1240),3,'#d9c8a8'); s.ln((50,640),(1750,640),3,'#d9c8a8')
s.finish(out(__file__))

import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
import random; random.seed(7)
s=Svg(1800,1330,'The end of a log showing the bark, sapwood, heartwood, growth rings, pith and rays, with a drying split')
BK,SAP,HE,G='#8a6a45','#f0dfbb','#cf9f62','#b07f45'
C=(700,730); R=450; DX,DY=490,-190
def ring(r,wob=1): return [(C[0]+(r+wob*(r/R)*(9*math.sin(3*a+.6)+6*math.sin(5*a+2)))*math.cos(a)*.93,C[1]+(r+wob*(r/R)*(9*math.sin(3*a+.6)+6*math.sin(5*a+2)))*math.sin(a)) for a in np.linspace(0,2*math.pi,73)[:-1]]
out_=ring(R)
def hull(p):
    p=sorted(set((round(x,1),round(y,1)) for x,y in p)); h=[]
    def half(q):
        k=[]
        for t in q:
            while len(k)>1 and (k[-1][0]-k[-2][0])*(t[1]-k[-2][1])-(k[-1][1]-k[-2][1])*(t[0]-k[-2][0])<=0: k.pop()
            k.append(t)
        return k[:-1]
    return half(p)+half(p[::-1])
s.poly(hull(out_+[(x+DX,y+DY) for x,y in out_]),BK,'bark',3)
for k in range(46):                                          # bark furrows run along the trunk
    a=random.uniform(-1.95,.95); t0=random.uniform(.02,.8); t1=min(.98,t0+random.uniform(.08,.25)); x,y=C[0]+R*.93*math.cos(a)*1.0,C[1]+R*math.sin(a)
    s.ln((x+DX*t0+4,y+DY*t0),(x+DX*t1,y+DY*t1),random.choice((3,4,5)),'#6b4a2c')
s.poly(out_,BK,'bark',3); s.poly(ring(R-34),SAP,'sap',2.6); s.poly(ring(R-124),HE,'heart',2.6)
for r in list(range(30,R-124,31))+[R-95,R-64]:
    p=ring(r); s.raw('<path d="M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in p)+f'z" fill="none" stroke="{G if r<R-124 else "#d2b27a"}" stroke-width="3"/>')
for k in range(22):
    a=k*2*math.pi/22+.12; r0=60+40*(k%3); r1=R-140-30*(k%2); s.ln((C[0]+r0*math.cos(a)*.93,C[1]+r0*math.sin(a)),(C[0]+r1*math.cos(a)*.93,C[1]+r1*math.sin(a)),2,'#e6c08a')
a=-.62; tip=(C[0]+150*math.cos(a)*.93,C[1]+150*math.sin(a)); e=(C[0]+(R-36)*math.cos(a)*.93,C[1]+(R-36)*math.sin(a)); nx,ny=-math.sin(a),math.cos(a)
s.poly([tip,(e[0]+nx*17,e[1]+ny*17),(e[0]-nx*17,e[1]-ny*17)],'#4b3421','split',2)
s.circ(C[0],C[1],13,'#6b4a2c','pith')
P=lambda r,a: (C[0]+r*math.cos(a)*.93,C[1]+r*math.sin(a))
s.label('Bark',1440,1130,(1290,700),'bark'); s.label('Split',850,90,P(318,a),'split')
s.label('Sapwood',60,170,P(R-80,-2.25),'sap'); s.label('Heartwood',40,1260,P(R-190,2.3),'heart')
s.label('Pith',40,745,(C[0]-4,C[1]),'pith'); s.label('Growth ring',560,1300,P(247,1.62),'heart'); s.label('Ray',1180,1270,P(262,4*2*math.pi/22+.12-.0-0.31),'heart')
s.finish(out(__file__))

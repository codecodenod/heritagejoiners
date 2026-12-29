import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
JO='#dcb67e'; NOG='#ecd0a0'; PL='#b98a52'; BR='#c98a6d'; CON='#cfc9bc'; DECK='#e6d6b4'; UND='#9fb08c'; OAK='#d9a566'; SK='#fffaf0'; DPC='#3b3a38'
s=Svg(1800,1760,'Cutaway diagram of a suspended timber ground floor with every part labelled')
s.cam(-32,27,425,(612,1230))
W,D,E=2.12,2.35,2.62
s.box((0,-.12,-.72),(E,D,-.62),CON,'oversite')
s.box((0,D,-.72),(E,D+.22,.16),BR,'wall')
for z in (-.62,-.52,-.42,-.32,-.22,-.12,-.02,.08): s.ln(s.pr(V(0,D,z)),s.pr(V(E,D,z)),1.4,'#a86d52')
for x in (.12,1.05):
    q=lambda a,b,c,d,col,lw: s.face([V(a,D-.001,b),V(c,D-.001,b),V(c,D-.001,d),V(a,D-.001,d)],col,'air brick',lw)
    q(x,-.52,x+.30,-.38,'#8b5a43',2)
    for i in range(5):
        for k in range(2): q(x+.03+i*.052,-.495+k*.055,x+.06+i*.052,-.46+k*.055,'#2b211b',0)
def sleeper(y0,n):
    s.box((0,y0,-.62),(W,y0+.11,-.24),BR,n)
    for r,z in enumerate((-.60,-.51,-.42)):
        for i in range(9):
            x=.10+i*.28+(r%2)*.14
            if x+.10<W-.04: s.face([V(x,y0-.001,z+.012),V(x+.10,y0-.001,z+.012),V(x+.10,y0-.001,z+.072),V(x,y0-.001,z+.072)],'#4d352a',n+' gap',0)
    s.box((0,y0-.012,-.24),(W,y0+.122,-.222),DPC,n+' dpc',1.2)
    s.box((0,y0,-.222),(W,y0+.10,-.16),PL,n+' plate')
sleeper(1.10,'mid'); sleeper(.06,'front')
xs=[.02+i*.40 for i in range(6)]; jw=.055; z0,z1=-.16,.02
for i in range(5,-1,-1):
    x=xs[i]
    if i<5:
        o=0 if i%2 else .055
        for y,n in ((1.52,'noggin'),(.55,'noggin f')): s.box((x+jw,y+o,z0+.02),(xs[i+1],y+o+.05,z1),NOG,n)
    s.box((x,.0,z0),(x+jw,D,z1),JO,f'joist{i}')
X2=xs[-1]+jw
s.box((.84,.62,.02),(X2,D,.05),DECK,'deck')
s.ln(s.pr(V(.84,1.22,.051)),s.pr(V(X2,1.22,.051)),1.8,'#a98a55'); s.ln(s.pr(V(1.44,.62,.051)),s.pr(V(1.44,1.22,.051)),1.8,'#a98a55')
s.box((1.14,1.02,.05),(X2,D,.066),UND,'underlay',2)
g=.09
s.box((1.44,1.34,.066),(X2,D-g,.094),OAK,'floor')
ys=[1.34+.152*i for i in range(7)]
for y in ys[1:6]: s.ln(s.pr(V(1.44,y,.095)),s.pr(V(X2,y,.095)),1.8,'#a97640')
for y,x in zip(ys[:6],(1.9,1.66,1.98,1.74,1.95,1.62)): s.ln(s.pr(V(x,y,.095)),s.pr(V(x,min(y+.152,D-g),.095)),1.8,'#a97640')
s.box((1.14,D,.0665),(E,D+.22,.80),'#efe5d3','plaster')
s.face([V(1.44,D-g,.095),V(X2,D-g,.095),V(X2,D,.095),V(1.44,D,.095)],'#6b4a2c','gap',1.5)
s.box((1.72,D-g-.02,.098),(X2,D,.29),SK,'skirting')
s.label('Skirting',1290,110,V(1.95,D-g-.021,.2),'skirting')
s.label('Expansion gap',560,110,V(1.58,D-g*.45,.095),'gap')
s.label('Outside wall',30,370,V(.72,D-.0005,.02),'wall')
s.label('Finished floor',1360,560,V(1.98,1.75,.095),'floor')
s.label('Underlay',1500,1010,V(1.72,1.14,.067),'underlay')
s.label('Floor deck',1470,1160,V(1.62,.74,.051),'deck')
s.label('Air brick',30,520,V(.27,D-.001,-.45),'air brick')
s.label('Joist',30,1330,V(.0195,.62,-.07),'joist0')
s.label('Noggin',30,1460,V(.27,.545+.08,z1),'noggin f')
s.label('Wall plate',60,1700,V(.24,.0598,-.195),'front plate')
s.label('Damp-proof course',400,1700,V(.72,.0475,-.231),'front dpc')
s.label('Sleeper wall',960,1700,V(1.20,.0598,-.28),'front')
s.label('Concrete',1370,1700,V(1.75,-.05,-.62),'oversite')
s.finish(out(__file__))

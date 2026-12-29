import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
OLD='#a98a63'; NEW='#ecca92'; NOG='#ecca92'; PL='#b98a52'; BR='#c98a6d'; MET='#4a463f'
s=Svg(1800,1330,'Diagram of old floor joists doubled up with new timber fixed alongside')
s.cam(-34,24,520,(790,1010))
W,D=1.42,2.0
def wall(y0,n):
    s.box((-.12,y0,-.52),(W,y0+.14,-.28),BR,n); 
    for z in (-.44,-.36): s.ln(s.pr(V(-.12,y0,z)),s.pr(V(W,y0,z)),1.6,'#a86d52')
    s.box((-.12,y0+.01,-.28),(W,y0+.13,-.20),PL,n+' plate')
wall(D-.16,'back'); wall(.02,'front')
w=.062; z0,z1=-.20,.06
pos=[.02,.60,1.18]
for i in (2,1,0):
    x=pos[i]
    if i<2:
        for y in (.60,1.30): s.box((x+2*w,y+.07*i,z0+.02),(pos[i+1],y+.055+.07*i,z1),NOG,f'nog{i+1}')
    # new timber on the left face so the fixings show, old one behind it
    s.box((x+w,0,z0),(x+2*w,D,z1),OLD,f'old{i}')
    s.box((x,0,z0),(x+w,D,z1),NEW,f'new{i}')
    for j in range(7):
        y=.18+j*.27; z=(-.12 if j%2 else -.01); p=s.pr(V(x-.001,y,z)); s.circ(p[0],p[1],8.5,MET,f'new{i}' if i else 'fix',1.5)
s.label('Old joist',330,160,V(pos[0]+1.5*w,1.22,z1),'old0')
s.label('New timber',60,320,V(pos[0]+.5*w,1.72,z1),'new0')
s.label('Fixings',60,1000,s.pr(V(pos[0]-.001,.18+4*.27,-.01)),'fix')
s.label('Noggin',1400,250,V(.98,1.397,z1),'nog2')
s.label('Wall plate',330,1285,V(.42,.0298,-.24),'front plate')
s.label('Both sit on the support',1000,1280,V(pos[1]+.6*w,-.0005,-.14),'new1')
s.finish(out(__file__))

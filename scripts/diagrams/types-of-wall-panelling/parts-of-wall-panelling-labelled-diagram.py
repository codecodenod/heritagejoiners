import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1560,'A panelled wall with the layers cut back to show the brick, the plaster, the battens and the framed panelling fixed over them')
s.cam(-30,17,690,(215,1235))
OAK=PAL['oak']; PN=PAL['oak_light']; SW=PAL['softwood']; XR=1.98; ZT=1.36
f=lambda x,z,y=0: s.pr(V(x,y,z))
for k in range(5): s.box((-.02,-.10-.09*k-.09,-.03),(XR,-.10-.09*k,0),PAL['deck'],'floor',1.8)
s.box((-.02,-.10,-.03),(XR,.12,0),PAL['deck'],'floor',1.8)
# brick, then plaster
s.box((0,.022,0),(XR,.125,ZT),PAL['brick'],'brick')
z=0; i=0
while z<ZT:
    if z: s.ln(f(0,z,.022),f(.36,z,.022),1.8,PAL['mortar']); s.ln(f(0,z,.022),f(0,z,.125),1.8,PAL['mortar'])
    x=(.11 if i%2 else .22)
    while x<.36: s.ln(f(x,z,.022),f(x,min(z+.075,ZT),.022),1.8,PAL['mortar']); x+=.225
    z+=.075; i+=1
s.box((.34,0,0),(XR,.022,ZT),PAL['plaster'],'plaster')
# battens on packers
for zb in (.94,.50,.07):
    for xp in (.515,): s.box((xp,-.020,zb-.012),(xp+.10,0,zb+.077),PAL['fibreboard'],'packer',1.8)
    s.box((.57,-.050,zb),(XR,-.020,zb+.065),SW,'batten')
    for xs in (.74,): s.circ(*f(xs,zb+.032,-.050),6,PAL['metal'],'batten',1.2)
# framed panelling, cut through a panel at x=XC
XC,Yf,Yb=.94,-.100,-.050; B0,B1,T0,T1=0,.20,.96,1.06; ST=.085
mun=[1.115,1.505]; bays=[(XC,mun[0]),(mun[0]+ST,mun[1]),(mun[1]+ST,XR-ST)]
s.box((XR-ST,Yf,0),(XR,Yb,T1),OAK,'stile')
def field(a,b,cut):
    m=.018; g=.052; a1=a if cut else a+g; yb,yo=-.071,-.093
    s.box((a,yb,B1),(b,-.058,T0),PN,'panel')
    for q in ([(a,B1),(b,B1),(b-g,B1+g),(a1,B1+g)],[(b,B1),(b,T0),(b-g,T0-g),(b-g,B1+g)],[(b,T0),(a,T0),(a1,T0-g),(b-g,T0-g)])+(() if cut else ([(a,T0),(a,B1),(a1,B1+g),(a1,T0-g)],)):
        s.poly([f(x,z,yb if (x in (a,b) and z in (B1,T0)) else yo) for x,z in q],shade(PN,.95),'bevel',1.8)
    s.poly([f(a1,B1+g,yo),f(b-g,B1+g,yo),f(b-g,T0-g,yo),f(a1,T0-g,yo)],PN,'panel',2)
for n,(a,b) in reversed(list(enumerate(bays))): field(a,b,n==0)
# socket in the middle of the last panel
xs=(bays[2][0]+bays[2][1])/2
s.box((xs-.073,-.104,.36),(xs+.073,-.093,.446),'#fffdf7','socket',2)
for d in (-.036,.036):
    q=f(xs+d,.413,-.104); s.circ(q[0],q[1],3.5,LINE,'socket',0)
    for e in (-.010,.010): q=f(xs+d+e,.390,-.104); s.circ(q[0],q[1],3.2,LINE,'socket',0)
for m in reversed(mun): s.box((m,Yf,B1),(m+ST,Yb,T0),OAK,'muntin')
s.box((XC,Yf,B0),(XR-ST,Yb,B1),OAK,'bottom rail'); s.box((XC,Yf,T0),(XR-ST,Yb,T1),OAK,'top rail')
# the cut end: panel sits in a groove in each rail
for z0,z1 in ((B1-.020,B1),(T0,T0+.020)): s.poly([f(XC,z0,-.071),f(XC,z0,-.058),f(XC,z1,-.058),f(XC,z1,-.071)],shade(PN,.88),'groove',1.8)
s.box((XC,-.122,T1),(XR,0,T1+.028),PN,'capping')
s.box((XC,-.122,0),(XR,Yf,.125),PN,'skirting')
s.ln(f(XC,.108,-.122),f(XR,.108,-.122),1.6)
s.label('Brick wall',30,95,f(.16,1.22,.022),'brick')
s.label('Plaster',400,95,f(.47,1.20),'plaster')
s.label('Capping',690,95,f(1.05,T1+.028,-.06),'capping')
s.label('Top rail',985,95,f(1.33,1.01,Yf),'top rail')
s.label('Muntin',1270,95,f(mun[1]+.045,.80,Yf),'muntin')
s.label('Stile',1610,95,f(XR-.04,.90,Yf),'stile')
s.label('Batten',60,1440,f(.655,.10,-.050),'batten')
s.label('Packer',30,1330,f(.540,.10,-.020),'packer')
s.label('Panel in a groove',300,1440,f(XC,B1-.008,-.0645),'groove')
s.label('Bottom rail',830,1530,f(1.03,.165,Yf),'bottom rail')
s.label('Skirting board',880,1440,f(1.30,.06,-.122),'skirting')
s.label('Raised panel',1300,1360,f(1.345,.40,-.093),'panel')
s.label('Socket',1560,1240,f(xs+.02,.372,-.104),'socket')
s.finish(out(__file__))

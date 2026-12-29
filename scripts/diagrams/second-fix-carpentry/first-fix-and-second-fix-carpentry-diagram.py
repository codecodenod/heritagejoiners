import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,2235,'The same corner of a room at first fix, with studs, noggins, joists and a door lining, and at second fix, with the door, architrave, skirting, window board and boxing in')
X=3.1; H=2.4; T=.10; Y=-1.7          # wall length, height, thickness, front edge of the floor
DL,DR,DH=.45,1.35,2.06; t=.034       # doorway and lining
W0,W1,Z0,Z1=-1.38,-.52,.95,2.05      # window in the outside wall
def at(oy): s.cam(-36,13,312,(388,oy))
def holed(P,Q,col,name):             # a wall with an opening through it, drawn in one piece so no seams show
    P=[s.pr(p) for p in P]; Q=[s.pr(p) for p in Q]; d=''.join('M'+'L'.join(f'{n1(x)} {n1(y)}' for x,y in q)+'z' for q in (P,Q))
    s.raw(f'<path d="{d}" fill="{col}" fill-rule="evenodd" stroke="{LINE}" stroke-width="2.4" stroke-linejoin="round"/>'); s.hit.append((P,name))

def window(face,name,sill):
    g=X+.13
    s.face([V(g,W0,Z0),V(g,W1,Z0),V(g,W1,Z1),V(g,W0,Z1)],'#dfe6e4','glass',2)
    m=(W0+W1)/2
    for a,b in ((W0,W0+.06),(m-.03,m+.03),(W1-.06,W1)): s.face([V(g,a,Z0),V(g,b,Z0),V(g,b,Z1),V(g,a,Z1)],PAL['painted'],'window frame',2)
    for a,b in ((Z0,Z0+.07),(Z1-.06,Z1)): s.face([V(g,W0,a),V(g,W1,a),V(g,W1,b),V(g,W0,b)],PAL['painted'],'window frame',2)
    s.face([V(X,W1,Z0),V(g,W1,Z0),V(g,W1,Z1),V(X,W1,Z1)],shade(face,.9),'reveal',2)
    s.face([V(X,W0,Z0),V(X,W1,Z0),V(g,W1,Z0),V(g,W0,Z0)],shade(sill,1.03),'reveal',2)
def outside(face,name,low):
    holed([V(X,Y,low),V(X,0,low),V(X,0,H),V(X,Y,H)],[V(X,W0,Z0),V(X,W1,Z0),V(X,W1,Z1),V(X,W0,Z1)],face,name)
    s.face([V(X,Y,low),V(X+.24,Y,low),V(X+.24,Y,H),V(X,Y,H)],PAL['mortar'],'wall end')
    s.face([V(X,Y,H),V(X+.24,Y,H),V(X+.24,T,H),V(X,T,H)],shade(PAL['mortar'],1.15),'wall top')
def lining(y):                       # y: how far the front edge stands proud of the studs, ready for the plaster
    s.box((DR-t,y,0),(DR,T,DH-t),PAL['softwood'],'lining')
    s.box((DL,y,DH-t),(DR,T,DH),PAL['softwood'],'lining')
    s.box((DL,y,0),(DL+t,T,DH-t),PAL['softwood'],'lining')

# ---------- first fix ----------
s.text('First fix: before the plasterer',30,75,68,'start',PAL['heading'])
at(930); low=-.22
window(PAL['brick'],'brick',PAL['mortar']); outside(PAL['brick'],'brick',low)
d=''
def seg(a,b):
    global d
    p,q=s.pr(V(X,*a)),s.pr(V(X,*b)); d+=f'M{n1(p[0])} {n1(p[1])}L{n1(q[0])} {n1(q[1])}'
z=low; i=0
while z<H-.01:
    zt=min(z+.1,H); spans=[(Y,0)] if zt<=Z0+.001 or z>=Z1-.001 else [(Y,W0),(W1,0)]
    for a,b in spans:
        if z>low: seg((a,z),(b,z))
        y=Y+.11*(i%2)+.11
        while y<b:
            if y>a+.02 and y<b-.02: seg((y,z),(y,zt))
            y+=.22
    z+=.1; i+=1
s.raw(f'<path d="{d}" stroke="#a4674b" stroke-width="1.5" fill="none"/>')
# floor: joists at the front, boards at the back
s.face([V(0,Y,low),V(X,Y,low),V(X,0,low),V(0,0,low)],'#cdbb9c','void',0)
for x in (2.86,2.46,2.06,1.66,1.26,.86,.46,.06): s.box((x,Y,low),(x+.05,0,-.024),PAL['joist'],'joist')
yb=-.92
s.box((0,yb,-.024),(X,0,0),PAL['deck'],'boards')
for y in (-.74,-.555,-.37,-.185): s.ln(s.pr(V(0,y,0)),s.pr(V(X,y,0)),1.8,'#a98a63')
# stud wall, one side boarded
def board(a,b,c,e): s.face([V(a,T,c),V(b,T,c),V(b,T,e),V(a,T,e)],PAL['plasterboard'],'plasterboard',0)
board(0,DL,0,H); board(DR,X,0,H); board(DL,DR,DH,H)
SW=PAL['new_timber']
s.box((DR,0,0),(X,T,.045),SW,'plate'); 
bays=[(X-.045,None),(2.62,1.18),(2.2,1.28),(1.78,1.18),(DR+.045,1.28),(DR,None)]
s.box((bays[0][0],0,.045),(X,T,H-.045),SW,'stud')
for (r,_),(l,nz) in zip(bays,bays[1:]):
    if nz: s.box((l+.045,.0,nz),(r,T,nz+.045),SW,'noggin')
    s.box((l,0,.045),(l+.045,T,H-.045),SW,'stud')
s.box((DL,0,DH),(DR,T,DH+.05),SW,'stud'); s.box((.88,0,DH+.05),(.925,T,H-.045),SW,'stud')
lining(-.016)
s.box((0,0,0),(DL,T,.045),SW,'plate')
s.box((DL-.045,0,.045),(DL,T,H-.045),SW,'stud'); s.box((DL-.09,0,.045),(DL-.045,T,H-.045),SW,'stud')
s.box((.045,0,1.18),(DL-.09,T,1.225),SW,'noggin'); s.box((0,0,.045),(.045,T,H-.045),SW,'stud')
s.box((0,0,H-.045),(X,T,H),SW,'plate')
def pipe(x,y,r,col,name):
    a,b=s.pr(V(x,y,0)),s.pr(V(x,y,H-.06)); w=r*s.sc
    s.poly([(a[0]-w,a[1]),(a[0]+w,a[1]),(b[0]+w,b[1]),(b[0]-w,b[1])],col,name)
pipe(X-.10,-.10,.055,'#cfc9bc','pipe'); pipe(X-.235,-.05,.014,'#c08a5a','pipe small')
s.label('Door lining',30,215,s.pr(V(.62,-.016,DH-t/2)),'lining')
s.label('Stud',30,420,s.pr(V(.022,0,1.60)),'stud')
s.label('Noggin',30,640,s.pr(V(.16,0,1.202)),'noggin')
s.label('Floor joist',30,1040,s.pr(V(.085,Y,-.13)),'joist')
s.label('Pipes',1430,75,s.pr(V(X-.10,-.155,2.16)),'pipe')

# ---------- second fix ----------
s.text('Second fix: after the plasterer',30,1168,68,'start',PAL['heading'])
at(2023); P=PAL['plaster']; SK=PAL['painted']; low=-.1
window(P,'plaster',PAL['painted']); outside(P,'plaster',low)
s.box((0,Y,low),(X,0,0),PAL['oak'],'floor')
for k in range(1,12): s.ln(s.pr(V(0,Y+k*.142,0)),s.pr(V(X,Y+k*.142,0)),1.6,PAL['grain'])
random_x=(.7,1.9,1.2,2.5,.4,1.6,2.2,.9,1.4,2.7,.6,2.0)
for k,x in enumerate(random_x): s.ln(s.pr(V(x,Y+k*.142,0)),s.pr(V(x,min(0,Y+(k+1)*.142),0)),1.6,PAL['grain'])
s.face([V(0,0,0),V(0,T,0),V(0,T,H),V(0,0,H)],shade(P,.9),'wall end')
s.face([V(x,0,z) for x,z in ((0,0),(DL,0),(DL,DH),(DR,DH),(DR,0),(X,0),(X,H),(0,H))],P,'plaster')
s.face([V(0,0,H),V(X,0,H),V(X,T,H),V(0,T,H)],shade(PAL['plasterboard'],.95),'wall top')
s.box((DR-t,0,0),(DR,T,DH-t),PAL['softwood'],'lining')
for q in (((DL,DH-t),(DR,DH-t),(DR,DH),(DL,DH)),((DL,0),(DL+t,0),(DL+t,DH-t),(DL,DH-t))): s.face([V(x,0,z) for x,z in q],PAL['softwood'],'lining')
# door: four panels, hung on the left
a,b,z0,z1=DL+t+.003,DR-t-.003,.008,DH-t-.003; O=PAL['oak']; y=.004
s.face([V(a,y,z0),V(b,y,z0),V(b,y,z1),V(a,y,z1)],O,'door')
m=(a+b)/2
for pa,pb in ((a+.105,m-.045),(m+.045,b-.105)):
    for qa,qb in ((.22,.86),(1.05,z1-.11)): s.face([V(pa,y,qa),V(pb,y,qa),V(pb,y,qb),V(pa,y,qb)],PAL['oak_light'],'door',2)
for hz in (.24,1.02,1.80): s.box((DL+t-.012,-.028,hz-.05),(DL+t+.010,-.004,hz+.05),PAL['metal'],'hinge',1.6)
s.box((b-.075,-.012,.93),(b-.035,.002,1.09),PAL['metal'],'handle',1.6); s.box((b-.17,-.055,1.0),(b-.04,-.035,1.022),PAL['metal'],'handle',1.6)
# architrave with mitred corners
rv,aw,ad=.010,.075,.020; zi,zo=DH-rv,DH-rv+aw
def leg(xi,xo,n):
    q=[(xi,0),(xo,0),(xo,zo),(xi,zi)]; s.solid([V(x,-ad,z) for x,z in q],[V(x,0,z) for x,z in q],SK,n)
leg(DR-rv,DR-rv+aw,'architrave')
s.solid([V(DL+rv,-ad,zi),V(DR-rv,-ad,zi),V(DR-rv+aw,-ad,zo),V(DL+rv-aw,-ad,zo)],[V(DL+rv,0,zi),V(DR-rv,0,zi),V(DR-rv+aw,0,zo),V(DL+rv-aw,0,zo)],SK,'architrave')
leg(DL+rv,DL+rv-aw,'architrave')
# skirting, window board and boxed-in pipes
sk=.16; q=.27
s.box((X-.018,Y,0),(X,-q,sk),SK,'skirting'); s.box((DR-rv+aw,-.018,0),(X-q,0,sk),SK,'skirting'); s.box((0,-.018,0),(DL+rv-aw,0,sk),SK,'skirting')
s.box((X-.055,W0-.06,Z0-.028),(X+.125,W1+.06,Z0),SK,'window board')
B=PAL['softwood']
s.box((X-q,-q,0),(X,0,H),B,'boxing')
fx=X-q-.001; s.face([V(fx,-q+.045,.62),V(fx,-.045,.62),V(fx,-.045,1.0),V(fx,-q+.045,1.0)],shade(B,1.05),'access panel',2)
for yy,zz in ((-q+.07,.655),(-.07,.655),(-q+.07,.965),(-.07,.965)): s.circ(*s.pr(V(fx,yy,zz)),3.2,LINE,'access panel',0)
s.box((X-q-.018,-q-.018,0),(X,0,sk),SK,'skirting')
s.label('Architrave',30,1330,s.pr(V(DL+rv-aw/2,-ad,1.93)),'architrave')
s.label('Door',30,1560,s.pr(V(a+.05,y,1.42)),'door')
s.label('Handle',30,1790,s.pr(V(b-.11,-.055,1.012)),'handle')
s.label('Boxing in',1430,1168,s.pr(V(X-q/2,-q,2.16)),'boxing')
s.label('Skirting',890,2205,s.pr(V(2.1,-.018,.07)),'skirting')
s.label('Window board',1370,2205,s.pr(V(X-.055,-.95,Z0-.014)),'window board')
s.finish(out(__file__))

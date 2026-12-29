import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1690,'The timbers round a doorway in a stud wall, and a close-up of the door stud running down to the floor beside the sole plate')
SW=PAL['new_timber']; k=.52; W=45*k; ox,fl=60,1480
X=lambda mm: ox+mm*k
Z=lambda mm: fl-mm*k
def R(x0,z0,x1,z1,c,n): s.rect(X(x0),Z(z1),(x1-x0)*k,(z1-z0)*k,c,n)
s.text('The opening',X(0),90,68,'start',PAL['heading']); s.text('At the floor',1190,90,68,'start',PAL['heading'])
L=2020; a,b=560,1400                     # wall length, opening
s.rect(X(-40),fl,(L+80)*k,34,PAL['deck'],'floor')
R(0,2400,L,2445,SW,'head plate')
R(0,0,a-45,45,SW,'sole plate'); R(b+45,0,L,45,SW,'sole plate')
for x in (0,a-90,b+45,L-45): R(x,45,x+45,2400,SW,'second stud' if x in (a-90,b+45) else 'stud')
R(a-45,0,a,2400,SW,'door stud'); R(b,0,b+45,2400,SW,'door stud')
R(a,2070,b,2115,SW,'door head')
for x in (820,1110): R(x,2115,x+45,2400,SW,'short stud')
for z in (800,1600): R(45,z,a-90,z+45,SW,'noggin'); R(b+90,z,L-45,z+45,SW,'noggin')
LI=PAL['softwood']; g=12
R(a+g,0,a+g+32,2070-g,LI,'lining'); R(b-g-32,0,b-g,2070-g,LI,'lining'); R(a+g,2070-g-32,b-g,2070-g,LI,'lining')
for z in (250,1020,1800): R(a,z,a+g,z+70,PAL['grain'],'packer'); R(b-g,z,b,z+70,PAL['grain'],'packer')
s.label('Door head',X(790),560,(X(1240),Z(2092)),'door head',frm='t')
s.label('Short stud',X(700),175,(X(842),Z(2260)),'short stud')
s.label('Lining',X(800),800,(X(b-g-16),Z(1330)),'lining')
s.label('Packer',X(790),1010,(X(b-g/2),Z(1055)),'packer')
s.label('Sole plate',X(20),1640,(X(230),Z(22)),'sole plate')
s.label('Full-height door stud',X(640),1640,(X(a-22),Z(120)),'door stud')
# close-up in 3D
s.cam(-32,24,1600,(1385,1180)); T=.095; w=.045; h=.36
def brk(x0,x1,z0,n):                     # a stud broken off at the top
    P=[(x0,0),(x1,0),(x1,T),(x0,T)]
    s.box((x0,0,z0),(x1,T,h),SW,n)
s.box((-.05,-.09,-.018),(.222,.16,0),PAL['deck'],'floorboards')
s.ln(s.pr(V(-.05,-.02,0)),s.pr(V(.222,-.02,0)),2,'#a98a63'); s.ln(s.pr(V(-.05,.125,0)),s.pr(V(.222,.125,0)),2,'#a98a63')
s.box((w,0,0),(.222,T,w),SW,'plate'); brk(w,2*w,w,'second'); brk(0,w,0,'full')
s.label('Second stud',1440,400,V(w*1.5,0,.27),'second')
s.label('Door stud',1190,260,V(w/2,0,.30),'full')
s.label('Sole plate',1450,1450,V(.17,0,.024),'plate')
s.finish(out(__file__))

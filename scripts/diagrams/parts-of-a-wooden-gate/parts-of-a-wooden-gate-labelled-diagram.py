import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
import random; random.seed(4)
s=Svg(1800,2140,'The back of a wooden garden gate hung between two posts, with the ground cut away to show the concrete round the posts')
s.cam(-25,13,735,(560,1575))
W,Zb,Zt=.95,.05,1.70; w=.095; F=.045              # gate width, bottom, top, timber width, frame thickness
SW=PAL['new_timber']; BO=PAL['oak']; PO=PAL['joist']; MET=PAL['metal']; SOIL='#c2a77c'
xa,xb,yc,yf,low=-.42,1.40,.05,.62,-.62
s.face([V(xa,yc,0),V(xb,yc,0),V(xb,yf,0),V(xa,yf,0)],'#e2d8c0','ground')
s.face([V(xa,yc,low),V(xa,yf,low),V(xa,yf,0),V(xa,yc,0)],shade(SOIL,.86),'soil side')
s.face([V(xa,yc,low),V(xb,yc,low),V(xb,yc,0),V(xa,yc,0)],SOIL,'soil')
for _ in range(110):
    x,z=random.uniform(xa+.03,xb-.03),random.uniform(low+.03,-.03); s.circ(*s.pr(V(x,yc,z)),random.uniform(2,4.5),'#a48a60','soil',0)
P0,P1=(-.125,-.025),(W+.025,W+.125)                # hanging post, closing post
def post(p,n):
    a,b=p; m=.10
    s.face([V(a-m,yc,-.54),V(b+m,yc,-.54),V(b+m,yc,.0),V(b,yc,.035),V(a,yc,.035),V(a-m,yc,.0)],PAL['concrete'],'concrete')
    for _ in range(26):
        x,z=random.uniform(a-m+.02,b+m-.02),random.uniform(-.52,-.02); s.circ(*s.pr(V(x,yc,z)),random.uniform(2.5,5),'#aaa497','concrete',0)
    s.box((a,0,-.46),(b,.10,1.80),PO,n)
    i=.022; s.solid([V(a,0,1.80),V(b,0,1.80),V(b,.10,1.80),V(a,.10,1.80)],[V(a+i,i,1.835),V(b-i,i,1.835),V(b-i,.10-i,1.835),V(a+i,.10-i,1.835)],PO,n)
post(P1,'closing post')
# boards on the far side, then braces, ledges and the frame
s.box((0,F,Zb),(W,F+.02,Zt),BO,'boards')
for k in range(1,10):
    x=k*W/10; s.ln(s.pr(V(x,F,Zb)),s.pr(V(x,F,Zt)),2.2,'#9c7038')
    for d in (.35,.65): s.ln(s.pr(V(x-W/10*d,F,Zb+.10+.07*((k*3)%4))),s.pr(V(x-W/10*d,F,Zt-.12-.08*((k*5)%4))),1.3,'#c69558')
B0,M0=.17,.835                                     # underside of the bottom and middle ledges
def brace(z0,z1):
    a,b,d=w+.012,W-w-.012,.150
    q=[(a,z0),(a+d,z0),(b,z1),(b-d,z1)]; s.solid([V(x,.004,z) for x,z in q],[V(x,F,z) for x,z in q],PAL['oak_light'],'brace')
brace(B0+w,M0); brace(M0+w,Zt-w)
for z in (B0,M0): s.box((w,.002,z),(W-w,F,z+w),SW,'ledge' if z==M0 else 'low ledge')
s.box((W-w,0,Zb),(W,F,Zt),SW,'closing stile')
s.box((w,0,Zt-w),(W-w,F,Zt),SW,'top rail')
s.box((0,0,Zb),(w,F,Zt),SW,'hanging stile')
# bolt on the middle ledge
zc=M0+w/2
s.box((W-.235,-.006,zc-.028),(W-.02,0,zc+.028),MET,'bolt',1.8); s.box((W-.225,-.024,zc-.010),(W+.075,-.006,zc+.010),'#6b655a','bolt',1.8)
for x in (W-.20,W-.075,W+.045): s.box((x,-.03,zc-.026),(x+.024,-.004,zc+.026),MET,'bolt',1.6)
s.box((W-.145,-.055,zc-.012),(W-.125,-.02,zc+.012),MET,'bolt',1.6)
post(P0,'hanging post')
for z,n in ((Zt-w/2,'hinge'),(B0+w/2,'low hinge')):
    s.box((P0[0]+.028,-.007,z-.095),(P0[1]-.012,0,z+.095),MET,n,1.8)
    q=[(P0[1]-.012,-.034),(.40,-.013),(.415,0),(.40,.013),(P0[1]-.012,.034)]
    s.solid([V(x,-.010,z+d) for x,d in q],[V(x,-.002,z+d) for x,d in q],MET,n,1.8)
    s.box((P0[1]-.016,-.020,z-.060),(P0[1]+.008,0,z+.060),MET,n,1.8)
    for x in (.06,.16,.26,.36): s.circ(*s.pr(V(x,-.010,z)),4,'#a39c8e',n,0)
    for d in (-.07,.07): s.circ(*s.pr(V(P0[0]+.05,-.007,z+d)),4,'#a39c8e',n,0)
f=lambda x,z,y=0: s.pr(V(x,y,z))
s.label('Top rail',560,90,f(.55,Zt-w/2),'top rail')
s.label('Closing stile',850,90,f(W-w/2,1.45),'closing stile')
s.label('Closing post',1420,330,f(P1[0]+.06,1.62),'closing post')
s.label('Boards',1420,620,f(.80,1.13,F),'boards')
s.label('Bolt',1480,870,f(W-.06,zc,-.024),'bolt')
s.label('Gap underneath',760,2105,f(.62,.0,.12),'ground')
s.label('Concrete',1500,1560,f(P1[1]+.05,-.20,yc),'concrete')
s.label('Hanging post',30,520,f(P0[0]+.03,1.33),'hanging post')
s.label('T hinge',30,270,f(.12,Zt-w/2,-.010),'hinge')
s.label('Hanging stile',30,730,f(.03,1.12),'hanging stile')
s.label('Brace',30,960,f(.30,1.075,.004),'brace')
s.label('Ledge',30,1130,f(.24,M0+w/2,.002),'ledge')
s.label('Foot of brace',30,1320,f(.165,B0+w+.030,.004),'brace')
s.finish(out(__file__))

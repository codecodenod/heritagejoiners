import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1290,'A mortice and tenon joint at the top corner of a door, pulled apart, with the parts labelled')
A,B,DK=PAL['oak'],PAL['oak_light'],'#6b4a2c'; G=PAL['grain']
s.cam(-32,24,530,(520,870)); w=.56; t=.34; H=.62; X=1.36; a,b=t/3,2*t/3
def grain(p,q,n,step,lw=1.8):
    p,q,step=V(*p),V(*q),V(*step)
    for k in range(n):
        d=(q-p)*(.03+.04*((k*7)%5)); s.ln(s.pr(p+step*k+d),s.pr(q+step*k-d*.7),lw,G)
# rail, with its tenon and haunch
s.box((X,0,0),(X+.62,t,H),B,'rail'); grain((X+.02,0,.08),(X+.62,0,.08),6,(0,0,.095)); grain((X+.02,.06,H),(X+.62,.06,H),3,(0,.1,0))
for k in range(5): s.ln(s.pr(V(X,.03,.06+.12*k)),s.pr(V(X,a-.02,.1+.12*k)),1.6,G)
s.box((X-w,a,.05),(X,b,.42),B,'tenon'); grain((X-w,a,.11),(X,a,.11),3,(0,0,.11))
s.box((X-.13,a,.42),(X,b,H),B,'haunch')
# stile, with the mortice right through it
s.box((0,0,-.62),(w,t,.86),A,'stile'); grain((.07,0,-.6),(.07,0,.84),5,(.105,0,0)); grain((0,.05,-.6),(0,.05,.84),1,(0,.1,0)); grain((0,b+.05,-.6),(0,b+.05,.84),1,(0,.1,0))
f=.03
s.face([V(0,a,.05-f),V(0,b,.05-f),V(0,b,.42+f),V(0,a,.42+f)],DK,'mortice')
q=[V(0,b,.05-f),V(0,b,.42+f),V(0,b-.045,.42+f-.02),V(0,b-.045,.05+f)]
s.face(q,'#8a6238','mortice',1.6)
# line where the rail will finish
s.ln(s.pr(V(0,0,H)),s.pr(V(w,0,H)),2.2,LINE,'10 9'); s.ln(s.pr(V(0,0,H)),s.pr(V(0,t,H)),2.2,LINE,'10 9')
# wedges, ready to go in
for z0,z1,up in ((.42-.02,.42+f+.02,1),(.05-f-.02,.05+.02,0)):
    x0,x1=-.52,-.16; tip=z0+.012 if up else z1-.012
    pr=[(x0,z0),(x1,z0),(x1,z0+.012),(x0,z1)] if up else [(x0,z0),(x1,z1-.012),(x1,z1),(x0,z1)]
    s.ext(pr,lambda u,v,k: V(u,k,v),a,b,PAL['new_timber'],'wedge')
s.label('Stile',250,150,V(.2,0,.78),'stile',frm='r')
s.label('Mortice',45,400,V(0,(a+b)/2,.3),'mortice')
s.label('Wedges',45,1160,V(-.42,a,.045),'wedge')
s.label('Haunch',880,250,V(X-.13,(a+b)/2,.53),'haunch')
s.label('Rail',1500,200,V(X+.42,.17,H),'rail')
s.label('Shoulder',1400,1040,V(X,a/2,.2),'rail')
s.label('Tenon',1010,1160,V(X-.33,a,.2),'tenon')
s.finish(out(__file__))

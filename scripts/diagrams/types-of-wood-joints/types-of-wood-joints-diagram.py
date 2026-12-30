import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1610,'Nine wood joints pulled apart so you can see how they fit: butt, mitre, halving, housing, mortice and tenon, dowelled, dovetail, tongue and groove, and splice')
A,B,DK=PAL['oak'],PAL['oak_light'],'#6b4a2c'; G=PAL['grain']
xy=lambda u,v,w: V(u,v,w)          # plan shape, thickness up
xz=lambda u,v,w: V(u,w,v)          # shape seen from the front, pushed back
def cell(i,j,t,dx=0,dy=0,sc=205):
    s.text(t,300+600*i,84+530*j,58,'middle',PAL['heading']); s.cam(-32,27,sc,(300+600*i+dx,355+530*j+dy))
def grain(a,b,n,step,lw=1.4):
    a,b,step=V(*a),V(*b),V(*step)
    for k in range(n):
        d=(b-a)*(.04+.05*((k*7)%5)); s.ln(s.pr(a+step*k+d),s.pr(b+step*k-d*.7),lw,G)
def post(hole=None):
    s.box((0,0,-.78),(.5,.44,.86),A,'post')
    grain((0,.07,-.76),(0,.07,.84),4,(0,.1,0)); grain((.1,0,-.76),(.1,0,.84),4,(.1,0,0))
def rail(g,L=1.35,z=.26):
    s.box((-g-L,0,-z),(-g,.44,z),B,'rail'); grain((-g-L,0,-z+.1),(-g,0,-z+.1),4,(0,0,.11)); grain((-g-L,.1,z),(-g,.1,z),3,(0,.12,0))
# 1 butt
cell(0,0,'Butt joint',90,30); post(); rail(.32,1.25)
# 2 mitre
cell(1,0,'Mitre joint',-25,95,225); w=.42; t=.3; g=.05
s.ext([(g,0),(1.55,0),(1.55,w),(w+g,w)],xy,0,t,B,'b'); s.ext([(0,g),(w,w+g),(w,1.55),(0,1.55)],xy,0,t,A,'a')
grain((.35,.1,t),(1.5,.1,t),3,(.1,.1,0)); grain((.1,.35,t),(.1,1.5,t),3,(.1,.1,0)); grain((.1,0,.08),(1.5,0,.08),3,(0,0,.08)); grain((0,.1,.08),(0,1.5,.08),3,(0,0,.08))
# 3 halving
cell(2,0,'Halving joint',-45,50,215); L=.95; w=.24; t=.34
s.ext([(-L,0),(L,0),(L,t),(w,t),(w,t/2),(-w,t/2),(-w,t),(-L,t)],xz,-w,w,B,'low'); grain((-L,-w,.08),(L,-w,.08),2,(0,0,.07))
u=.5; yz=lambda a,b,c: V(c,a,b+u)
s.ext([(-L,0),(-w,0),(-w,t/2),(w,t/2),(w,0),(L,0),(L,t),(-L,t)],yz,-w,w,A,'up'); grain((-w,-L,u+.23),(-w,L,u+.23),2,(0,0,.06)); grain((-w+.1,-L,u+t),(-w+.1,L,u+t),3,(.13,0,0))
# 4 housing
cell(0,1,'Housing joint',70,30); t=.3; z0,z1=-.1,.12
s.ext([(0,-.78),(t,-.78),(t,.86),(0,.86),(0,z1),(.12,z1),(.12,z0),(0,z0)],xz,0,.95,A,'side'); grain((0,.1,-.76),(0,.1,z0-.02),5,(0,.18,0)); grain((0,.1,z1+.02),(0,.1,.84),5,(0,.18,0))
s.box((-1.35,0,z0),(-.2,.95,z1),B,'shelf'); grain((-1.35,.12,z1),(-.2,.12,z1),5,(0,.17,0)); grain((-1.35,0,z0+.07),(-.2,0,z0+.07),2,(0,0,.07))
# 5 mortice and tenon
cell(1,1,'Mortice and tenon',90,30); post(); s.face([V(0,.15,-.17),V(0,.29,-.17),V(0,.29,.17),V(0,.15,.17)],DK,'mortice')
g=.62; s.box((-g,.15,-.17),(-g+.4,.29,.17),B,'tenon'); rail(g,1.05)
# 6 dowels
cell(2,1,'Dowelled joint',90,30); post()
circ=lambda x,y,z,r: [V(x,y+r*math.cos(a),z+r*math.sin(a)) for a in np.linspace(0,6.28,24)]
for z in (-.14,.14): s.face(circ(0,.22,z,.055),DK,'hole')
g=.55; rail(g,1.05)
for z in (-.14,.14): s.cyl((-g-.02,.22,z),(-g+.36,.22,z),.05,PAL['softwood'],'dowel')
rail(g,1.05)
# 7 dovetail
cell(0,2,'Dovetail joint',-62,90,214); t=.2; H=.84; g=.42; n=3; pt=H/n; a,b=.07,.045
s.box((0,t,0),(t,1.45,H),A,'pins'); grain((0,t,.08),(0,1.4,.08),8,(0,0,.1))
edge=[0]+[pt*k for k in range(1,n)]+[H]
def pin(c,half=0):
    lo,hi=c-a/2-(0 if half==1 else 0),c+a/2
    q=[(0,c-a/2),(t,c-a/2-b),(t,c+a/2+b),(0,c+a/2)]
    if half==1: q=[(0,0),(t,0),(t,a/2+b),(0,a/2)]
    if half==2: q=[(0,H-a/2),(t,H-a/2-b),(t,H),(0,H)]
    s.ext(q,xz,0,t,A,'pin')
pin(0,1); pin(pt); pin(2*pt); pin(H,2)
pr=[(1.45,0),(1.45,H),(t,H)]
for k in range(n,0,-1):
    hi,lo=(k*pt),( (k-1)*pt)
    pr+=[(t,hi-a/2-b),(0,hi-a/2),(0,lo+a/2),(t,lo+a/2+b)]
pr+=[(t,0)]
s.ext(pr,xz,-g-t,-g,B,'tails'); grain((t+.08,-g-t,.08),(1.42,-g-t,.08),8,(0,0,.1))
# 8 tongue and groove
cell(1,2,'Tongue and groove',10,85,205); w=.62; t=.28; tg=.13; g=.2
s.ext([(g,0),(g+w,0),(g+w,t),(g,t),(g,.19),(g+tg+.02,.19),(g+tg+.02,.09),(g,.09)],xz,0,1.35,B,'gr'); grain((g+.08,0,t),(g+.08,1.35,t),5,(.11,0,0))
s.ext([(-w,0),(0,0),(0,.095),(tg,.095),(tg,.185),(0,.185),(0,t),(-w,t)],xz,0,1.35,A,'to'); grain((-w+.08,0,t),(-w+.08,1.35,t),5,(.11,0,0))
# 9 splice
cell(2,2,'Splice or scarf',-40,30,215); w=.4; t=.42
s.ext([(.18,0),(1.3,0),(1.3,t),(.88,t)],xz,0,w,B,'n'); grain((.45,0,.08),(1.28,0,.08),2,(.12,0,.1)); grain((.95,.08,t),(1.28,.08,t),3,(0,.11,0))
s.ext([(-1.25,0),(-.12,0),(.58,t),(-1.25,t)],xz,0,w,PAL['old_timber'],'o'); grain((-1.2,0,.08),(-.12,0,.08),4,(.09,0,.1)); grain((-1.2,.08,t),(.5,.08,t),3,(0,.11,0))
s.finish(out(__file__))

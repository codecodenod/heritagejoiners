import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
SASH=PAL['oak']; FR=PAL['softwood']; MET=PAL['metal']; GL='#d5e3e6" fill-opacity=".55'   # see-through glass
s=Svg(1800,1880,'Labelled diagram of a timber casement window seen from outside, with one casement open')
s.cam(-34,10,915,(405,1590))
W,H=1.24,1.36; j=.062; D=.11; m0,m1=W/2-.031,W/2+.031; t0,t1=.93,.99; h0=.055
def box(x0,x1,y0,y1,z0,z1,c,n,lw=2.4): s.box((x0,y0,z0),(x1,y1,z1),c,n,lw)
def light(x0,x1,z0,z1,n,bar=True,f=lambda p:p,st=.056,bot=.075):
    g=.004; x0+=g; x1-=g; z0+=g; z1-=g; y0,y1=0,.046
    b=lambda a,b_,c,d,nm,l=2.4: s.box((a,y0,c),(b_,y1,d),SASH,n+' '+nm,l,f)
    if n!='open': b(x1-st,x1,z0,z1,'stile r')
    else: b(x0,x0+st,z0,z1,'stile')          # swung round, so the hinge side is now the far side
    b(x0+st,x1-st,z1-st,z1,'top'); b(x0+st,x1-st,z0,z0+bot,'bottom')
    s.face([f(V(a,.022,c)) for a,c in ((x0+st,z0+bot),(x1-st,z0+bot),(x1-st,z1-st),(x0+st,z1-st))],GL,n+' glass',1.8)
    if bar: zc=(z0+bot+z1-st)/2; s.box((x0+st,.008,zc-.011),(x1-st,.038,zc+.011),SASH,n+' bar',2,f)
    if n!='open': b(x0,x0+st,z0,z1,'stile')
    else: b(x1-st,x1,z0,z1,'stile r')
# frame and lights, far side first
box(W-j,W,0,D,h0,H,FR,'jamb r'); box(j,W-j,0,D,H-j,H,FR,'head')
box(m1,W-j,0,D,t0,t1,FR,'transom'); light(m1,W-j,t1,H-j,'fixed',False,bot=.056)
box(m1,W-j,.05,D,h0-.004,h0+.012,FR,'rebate',2)
box(m0,m1,0,D,h0,H-j,FR,'mullion')
box(j,m0,0,D,t0,t1,FR,'transom l')
light(j,m0,t1,H-j,'fan',False,bot=.056); light(j,m0,h0,t0,'shut')
box(0,j,0,D,h0,H,FR,'jamb'); box(0,W,0,D,H-j,H,FR,'head')
# sloping sill
A=[(-.075,-.02),(-.075,.018),(.0,h0),(D,h0),(D,-.02)]
s.solid([V(-.05,y,z) for y,z in A],[V(W+.05,y,z) for y,z in A],PAL['joist'],'sill')
# hinges on the shut light and the fanlight
def knuckle(x,z,n='hinge'):
    s.box((x-.009,-.018,z-.045),(x+.009,.0,z+.045),MET,n,2)
    for q in (-.015,.015): s.ln(s.pr(V(x-.009,-.018,z+q)),s.pr(V(x+.009,-.018,z+q)),2,'#d9d2c4')
for z in (.19,.80): knuckle(j+.002,z)
for x in (.17,.49): s.box((x-.045,-.018,H-j-.009),(x+.045,0,H-j+.009),MET,'top hinge',2)
# peg and stay
sx=W-j-.20; s.box((sx-.05,.052,h0+.012),(sx+.05,.088,h0+.017),MET,'peg',1.8); s.box((sx-.007,.063,h0+.017),(sx+.007,.077,h0+.05),MET,'peg',1.8)
# open casement, hung on the right
th=math.radians(80); hp=V(W-j-.002,-.006,0); dv=V(-math.cos(th),-math.sin(th),0); nb=V(-math.sin(th),math.cos(th),0)
f=lambda p: hp+dv*p[0]+nb*p[1]+V(0,0,p[2]); w=W-j-m1
light(0,w,h0+.004,t0,'open',True,f)
pv=f(V(.24,.052,h0+.045)); e=V(sx,.07,h0+.045); u=(e-pv)/np.linalg.norm(e-pv); e2=e+u*.05
def bar3(a,b,h=.013): s.face([a+V(0,0,-h),b+V(0,0,-h),b+V(0,0,h),a+V(0,0,h)],MET,'stay',2)
bar3(pv,e2); p=s.pr(pv); s.circ(p[0],p[1],11,MET,'stay',2)
for r in (.45,.72): p=s.pr(pv+(e2-pv)*r); s.circ(p[0],p[1],4.5,'#d9d2c4','stay',0)
zc=.62; s.face([f(V(a,.0465,c)) for a,c in ((w-.052,zc-.06),(w-.020,zc-.06),(w-.020,zc+.06),(w-.052,zc+.06))],MET,'fastener',2)
s.box((w-.045,.047,zc-.012),(w-.027,.075,zc+.012),MET,'fastener',2,f); s.box((w-.045,.064,zc-.13),(w-.027,.076,zc+.012),'#5a554c','fastener',2,f)
s.label('Fanlight',30,150,V(.30,.0,t1+.03),'fan bottom')
s.label('Head',560,150,V(.62,0,H-.031),'head')
s.label('Fixed light',960,150,V(.86,.022,t1+.16),'fixed glass')
s.label('Jamb',30,400,V(.028,0,1.12),'jamb')
s.label('Hinge',30,680,V(j+.002,-.018,.80),'hinge')
s.label('Glazing bar',30,950,V(.24,.008,.503),'shut bar')
s.label('Stile',30,1230,V(j+.034,0,.36),'shut stile')
s.label('Bottom rail',30,1820,V(.24,0,h0+.04),'shut bottom')
s.label('Sill',480,1820,V(.42,-.075,-.002),'sill')
s.label('Mullion',690,1820,V(W/2,0,.24),'mullion')
s.label('Peg',1010,1820,V(sx-.036,.07,h0+.017),'peg')
s.label('Casement stay',1220,1820,pv+(e2-pv)*.18,'stay')
s.label('Transom',1500,400,V(.92,0,(t0+t1)/2),'transom')
s.label('Casement',1500,640,f(V(w-.028,.046,.86)),'open stile r')
s.label('Fastener',1510,1080,f(V(w-.036,.0765,.53)),'fastener')
s.finish(out(__file__))

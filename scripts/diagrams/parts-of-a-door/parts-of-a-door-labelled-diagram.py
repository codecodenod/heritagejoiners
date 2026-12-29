import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
OAK='#e6b982'; PAN='#ecc994'; WALL='#efe5d3'; LIN='#ecd9b4'; MET='#4a463f'; SK='#f8f3e8'
s=Svg(1800,2250,'Labelled diagram of the parts of a door and its frame')
s.cam(-27,9,830,(560,2010))
W=.84; H=2.06; T=.13; t=.036; aw=.075; ad=.02
s.face([V(-.75,-.95,0),V(1.45,-.95,0),V(1.45,T,0),V(-.75,T,0)],'#e3d5bd','floor',0)
s.face([V(0,T,0),V(W,T,0),V(W,T+.9,0),V(0,T+.9,0)],'#d8c8ad','floor2',0)
wz=2.30
s.face([V(-.62,0,0),V(0,0,0),V(0,0,wz),V(-.62,0,wz)],WALL,'wall',0)
s.face([V(W,0,0),V(1.42,0,0),V(1.42,0,wz),V(W,0,wz)],WALL,'wall',0)
s.face([V(0,0,H),V(W,0,H),V(W,0,wz),V(0,0,wz)],WALL,'wall',0)
s.face([V(t,T,0),V(W-t,T,0),V(W-t,T,H-t),V(t,T,H-t)],'#e6dac3','beyond',0)
s.box((W-t,0,0),(W,T,H),LIN,'jamb')
sy0=.046; sy1=.078
s.box((W-t-.014,sy0,0),(W-t,sy1,H-t),'#e0c594','stop')
K=lambda y,z: V(W-t-.001,y,z)
s.face([K(.008,.93),K(.034,.93),K(.034,1.06),K(.008,1.06)],MET,'keep')
s.face([K(.014,.975),K(.028,.975),K(.028,1.015),K(.014,1.015)],'#1f1c18','keep',0)
s.box((t,sy0,H-t-.014),(W-t,sy1,H-t),'#e0c594','stop')
s.face([V(0,0,H-t),V(W,0,H-t),V(W,0,H),V(0,0,H)],LIN,'head')
s.face([V(0,0,0),V(t,0,0),V(t,0,H-t),V(0,0,H-t)],LIN,'jamb left')
rv=.012
for a,b in ((-.62,rv-aw),(W-rv+aw,1.42)): s.box((a,-.018,0),(b,0,.15),SK,'skirting')
z0,z1=H-rv,H-rv+aw
def leg(xi,xo,n):
    q=[(xi,0),(xo,0),(xo,z1),(xi,z0)]; s.solid([V(x,-ad,z) for x,z in q],[V(x,0,z) for x,z in q],SK,n)
leg(W-rv,W-rv+aw,'architrave'); leg(rv,rv-aw,'architrave left')
s.solid([V(rv,-ad,z0),V(W-rv,-ad,z0),V(W-rv+aw,-ad,z1),V(rv-aw,-ad,z1)],[V(rv,0,z0),V(W-rv,0,z0),V(W-rv+aw,0,z1),V(rv-aw,0,z1)],SK,'architrave head')
th=math.radians(74); dv=V(math.cos(th),-math.sin(th),0); nb=V(math.sin(th),math.cos(th),0)
hp=V(t+.003,-.004,0); dw=W-2*t-.006; dz0=.012; dz1=H-t-.004; dt=.04
f=lambda p: hp+dv*p[0]+nb*p[1]+V(0,0,p[2])
def db(x0,x1,z0,z1,y0,y1,col,name,lw=2.4): s.box((x0,y0,z0),(x1,y1,z1),col,name,lw,f)
st=.105; h=dz1
s.box((0.002,.012,dz0),(dw-.002,dt,dz1),PAN,'leaf',0,f)
s.face([f(V(0,.012,dz1)),f(V(dw,.012,dz1)),f(V(dw,dt,dz1)),f(V(0,dt,dz1))],shade(OAK,1.05),'leaf')
rails=[(dz0,.235,'bottom rail'),(.83,1.03,'middle rail'),(h-.115,h,'top rail')]
mx0,mx1=dw/2-.05,dw/2+.05
for (za,zb) in ((.235,.83),(1.03,h-.115)):
    for xa,xb in ((st,mx0),(mx1,dw-st)):
        s.face([f(V(xa,.012,za)),f(V(xb,.012,za)),f(V(xb,.012,zb)),f(V(xa,.012,zb))],shade(PAN,.93),'panel')
        i=.035; s.face([f(V(xa+i,.006,za+i)),f(V(xb-i,.006,za+i)),f(V(xb-i,.006,zb-i)),f(V(xa+i,.006,zb-i))],shade(PAN,1.04),'panel',1.8)
def front(xa,xb,za,zb,name,col=OAK): db(xa,xb,za,zb,0,.012,col,name)
for za,zb in ((.235,.83),(1.03,h-.115)): front(mx0,mx1,za,zb,'muntin')
for za,zb,n in rails: front(st,dw-st,za,zb,n)
front(0,st,dz0,dz1,'hanging stile')
db(dw-st,dw,dz0,dz1,0,dt,OAK,'closing stile')
E=lambda y,z:f(V(dw+.0005,y,z))
s.face([E(.009,.945),E(.031,.945),E(.031,1.045),E(.009,1.045)],MET,'latch'); s.box((dw,.013,.98),(dw+.014,.027,1.01),'#8d877b','latch',2,f)
cx=dw-.058
s.face([f(V(cx+.026*math.cos(a),-.001,.995+.026*math.sin(a))) for a in np.linspace(0,2*math.pi,25)[:-1]],MET,'handle')
db(cx-.125,cx+.012,.985,1.007,-.052,-.036,'#5a554c','handle')
for z in (.24,1.02,1.80):
    s.box((hp[0]-.012,-.030,z-.05),(hp[0]+.008,-.006,z+.05),MET,'hinge')
    for k in (-.017,.017): s.ln(s.pr(V(hp[0]-.012,-.030,z+k)),s.pr(V(hp[0]+.008,-.030,z+k)),2,'#d9d2c4')
q=lambda x,z:f(V(x,-.0005,z))
s.label('Architrave',30,330,V(rv-aw/2,-ad,1.90),'architrave left')
s.label('Hinge',30,640,V(hp[0]-.002,-.030,1.80),'hinge')
s.label('Hanging stile',30,860,q(st/2,1.45),'hanging stile')
s.label('Muntin',30,1080,q((mx0+mx1)/2,1.25),'muntin')
s.label('Panel',30,1290,f(V(st+.1,.005,.55)),'panel')
s.label('Bottom rail',30,1560,q(.22,.13),'bottom rail')
s.label('Skirting',30,2190,V(-.45,-.018,.07),'skirting')
s.label('Top rail',30,110,q(.30,h-.05),'top rail')
s.label('Lining head',900,110,V(.52,0,H-t/2-.007),'head')
s.label('Door stop',1420,330,V(W-t-.007,sy0,1.75),'stop')
s.label('Lining jamb',1420,560,V(W-t/2-.006,0,1.55),'jamb')
s.label('Strike plate',1420,1010,K(.021,.945),'keep')
s.label('Latch',1420,1340,E(.020,.955),'latch')
s.label('Handle',1420,1560,f(V(cx-.10,-.0525,.996)),'handle')
s.label('Middle rail',1420,1760,q(.40,.87),'middle rail')
s.label('Closing stile',900,2190,q(dw-st/2,.12),'closing stile')
s.finish(out(__file__))

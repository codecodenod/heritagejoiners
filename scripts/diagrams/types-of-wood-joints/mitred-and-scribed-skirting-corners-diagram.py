import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1300,'The same inside corner of a room twice. With mitred skirting a gap opens when the timber shrinks. With scribed skirting one board runs to the wall and the other is cut to fit over its shape')
A,B,R=PAL['oak'],PAL['oak_light'],PAL['trouble']; LL=(1.26,.86); D=.2
arc=[(.05+.125*math.cos(t),.40+.17*math.sin(t)) for t in np.linspace(0,math.pi/2,9)]
P=[(D,0),(D,.385),(.175,.40)]+arc[1:]+[(.05,.62),(0,.62)]
def fc(q,col,name,m,lw=0):
    c=shade(col,1+.13*max(0,m[2])-.14*abs(m[0])); s.poly([s.pr(p) for p in q],c,name,1.2,c)
def board(way,end,col,name):
    """way 0 runs along the left wall, way 1 along the right. end(d) is how far short of the corner it stops."""
    L=LL[way]; pt=(lambda a,d,z: V(-a,-d,z)) if way==0 else (lambda a,d,z: V(-d,-a,z))
    for (d0,z0),(d1,z1) in zip(P,P[1:]):
        m=V(0,-(z1-z0),d0-d1) if way==0 else V(-(z1-z0),0,d0-d1); m=m/np.linalg.norm(m)
        fc([pt(L,d0,z0),pt(end(d0),d0,z0),pt(end(d1),d1,z1),pt(L,d1,z1)],col,name,m)
    for d,z in (P[0],P[1],P[2],P[-2],P[-1]): s.ln(s.pr(pt(L,d,z)),s.pr(pt(end(d),d,z)),2)
    s.raw('<path d="M'+'L'.join('%s %s'%tuple(map(n1,s.pr(pt(end(d),d,z)))) for d,z in P)+f'" fill="none" stroke="{LINE}" stroke-width="2.6" stroke-linejoin="round"/>')
    m=V(-1,0,0) if way==0 else V(0,-1,0)
    s.poly([s.pr(pt(L,d,z)) for d,z in P]+[s.pr(pt(L,0,0))],shade(col,1-.14*abs(m[0])),name,2.6)
def room(ox):
    s.cam(-58,27,560,(ox,600)); H=.98; L,M=LL
    s.face([V(-L,-M,0),V(0,-M,0),V(0,0,0),V(-L,0,0)],PAL['deck'],'floor')
    s.face([V(-L,0,0),V(0,0,0),V(0,0,H),V(-L,0,H)],PAL['plaster'],'wall'); s.face([V(0,-M,0),V(0,0,0),V(0,0,H),V(0,-M,H)],shade(PAL['plaster'],.95),'wall')
s.text('Mitred',450,92,64,'middle',PAL['heading']); s.text('Scribed',1350,92,64,'middle',PAL['heading'])
room(440); gp=lambda d: d+.02+.16*d
s.poly([s.pr(V(-d-.02-.16*d,-d,z)) for d,z in P]+[s.pr(V(-d,-d-.02-.16*d,z)) for d,z in P[::-1]],R,'gap',0)
board(0,gp,A,'left'); board(1,gp,B,'right')
room(1340); board(0,lambda d:0,A,'runs'); board(1,lambda d:d+.30,B,'cut')
a,b=s.pr(V(-.1,-.66,.84)),s.pr(V(-.1,-.30,.84)); s.ln(a,(b[0]+(a[0]-b[0])*.12,b[1]+(a[1]-b[1])*.12),7,LEAD)
u=V(b[0]-a[0],b[1]-a[1]); u/=np.linalg.norm(u); w=V(-u[1],u[0]); b=V(*b); s.poly([tuple(b),tuple(b-u*42+w*24),tuple(b-u*42-w*24)],LEAD,'arrow',0)
s.cam(-58,27,560,(440,600)); s.label('Gap opens up',250,1240,s.pr(V(-.226,-.226,.2)),'gap')
s.cam(-58,27,560,(1340,600)); s.label('Runs to the wall',920,1240,s.pr(V(-.62,-D,.2)),'runs'); s.label('Cut to fit it',1440,1160,s.pr(V(-D,-.68,.17)),'cut')
s.finish(out(__file__))

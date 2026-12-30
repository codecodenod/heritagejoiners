import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
import random
def many(segs,lw,col): s.raw('<path d="'+''.join(f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}' for a,b in segs)+f'" stroke="{col}" stroke-width="{lw}" stroke-linecap="round" fill="none"/>')
s=Svg(1800,1420,'Sanding with the grain against sanding across it, and the scratches left by coarse, medium and fine sandpaper')
OAK=PAL['oak']; RED=PAL['trouble']
def board(x,y,w,h,n,seed):
    s.rect(x,y,w,h,OAK,'wood'); r=random.Random(seed)
    for i in range(1,n):
        yy=y+h*i/n+r.uniform(-5,5); b=r.uniform(-9,9)
        s.raw(f'<path d="M{x+6} {yy:.1f}Q{x+w/2} {yy+b:.1f} {x+w-6} {yy+r.uniform(-3,3):.1f}" stroke="{PAL["grain"]}" stroke-width="2" fill="none"/>')
def block(x,y,w,h):
    s.rect(x,y,w,h,'#c9a06a','block'); s.rect(x+12,y+12,w-24,h-24,'#d8b684','block',1.6)
def arrow(a,b,col):
    s.ln(a,b,9,col); d=math.atan2(b[1]-a[1],b[0]-a[0])
    for p,sg in ((b,1),(a,-1)):
        q=[(p[0]-sg*34*math.cos(d+t),p[1]-sg*34*math.sin(d+t)) for t in (.5,-.5)]; s.poly([p]+q,col,'arrow',0)
s.text('With the grain',450,100,72,'middle',LEAD); s.text('Across the grain',1350,100,72,'middle',RED)
board(60,150,780,330,9,3); board(960,150,780,330,9,3)
r=random.Random(5)
q=[]
for i in range(26):
    y=r.uniform(170,460); x=r.uniform(75,420); q.append(((x,y),(x+r.uniform(120,330),y)))
many(q,1.6,'#f6dfb6'); q=[]
for i in range(30):
    x=r.uniform(985,1715); y=r.uniform(162,250); q.append(((x,y),(x+r.uniform(-14,14),y+r.uniform(130,215))))
many(q,2.6,RED)
block(350,255,200,120); block(1290,215,120,200)
arrow((140,315),(330,315),LEAD); arrow((570,315),(760,315),LEAD)
arrow((1240,180),(1240,450),RED); arrow((1460,180),(1460,450),RED)
s.text('Scratches hide in the lines',450,560,54,'middle'); s.text('Every scratch shows up',1350,560,54,'middle')
s.ln((50,630),(1750,630),3,'#d9c8a8')
s.text('Work from coarse to fine',900,730,72,'middle',LEAD)
for k,(g,n,lw,cnt,ln_) in enumerate((('Coarse, 40 grit','Takes off the old finish',4.6,46,(60,150)),('Medium, 80 grit','Takes out those scratches',2.3,90,(40,110)),('Fine, 120 grit','Smooth, ready to coat',1,120,(25,70)))):
    x=50+k*580; w=540; s.rect(x,860,w,300,shade(OAK,1.03+.03*k),'wood'); r=random.Random(20+k); q=[]
    for i in range(cnt):
        a=r.uniform(x+12,x+w-ln_[1]-12); y=r.uniform(875,1145); q.append(((a,y),(a+r.uniform(*ln_),y)))
    many(q,lw,shade(PAL['grain'],.84 if k==0 else .92 if k==1 else 1.05))
    s.text(g,x+w/2,830,56,'middle'); s.text(n,x+w/2,1235,46,'middle')
s.text('Each grit takes out the marks left by the one before',900,1350,56,'middle',LEAD)
s.finish(out(__file__))

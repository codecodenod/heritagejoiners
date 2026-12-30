import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
import random; random.seed(4)
s=Svg(1800,1450,'A softwood tree with needles and a cone beside a hardwood tree with broad leaves and an acorn, and the timbers that come from each')
GR,GD,BK=PAL['zone_ok'],PAL['underlay'],PAL['old_timber']
def twig(a,b,lw=9): s.ln(a,b,lw,'#6b4a2c')
s.text('Softwood',450,100,72,'middle',LEAD); s.text('Hardwood',1350,100,72,'middle',LEAD); s.ln((900,50),(900,1410),3,'#d9c8a8')
# conifer: five skirts of branches, bottom one first
cx=290; s.poly([(cx-24,800),(cx+24,800),(cx+34,960),(cx-34,960)],BK,'trunk1')
for k in range(5):
    top=160+k*112; bot=top+250; w=92+k*37; n=6; pts=[(cx,top)]
    for i in range(n+1):
        x=cx+w-2*w*i/n; pts.append((x,bot-(16 if i in(0,n) else 0)))
        if i<n: pts.append((x-w/n,bot-34))
    layers=globals().setdefault('LAY',[]); layers.append(pts)
for pts in LAY[::-1]: s.poly(pts,GR,'conifer',2.8)
s.ln((90,962),(500,962),4)
# broadleaf
cx=1208; s.poly([(cx-34,700),(cx+34,700),(cx+52,960),(cx-52,960)],BK,'trunk2'); s.ln((cx,760),(cx-96,640),22,BK); s.ln((cx,740),(cx+96,620),22,BK)
blobs=[(cx,300,130),(cx-120,360,120),(cx+120,360,120),(cx-150,500,125),(cx+150,500,125),(cx-80,620,110),(cx+80,620,110),(cx,470,150)]
for x,y,r in blobs: s.circ(x,y,r,GD,'broad',5.4)
for x,y,r in blobs: s.circ(x,y,r-2.4,GD,'broad',0)
for x,y in ((cx-90,330),(cx+70,290),(cx-150,480),(cx+130,470),(cx-20,430),(cx+10,590),(cx-100,610),(cx+110,600)): s.raw(f'<path d="M{x-44} {y+10}q22 -34 44 -6q22 -30 44 0" stroke="{GR}" stroke-width="5" fill="none" stroke-linecap="round"/>')
s.ln((990,962),(1426,962),4)
# needles and cone
tx,ty=560,330
twig((tx,ty+210),(tx+230,ty))
for k in range(12):
    t=k/11; x,y=tx+230*t,ty+210-210*t
    s.ln((x,y),(x-52,y-66),7,GR); s.ln((x,y),(x+66,y+44),7,GR)
s.hit.append(([(tx-50,ty+150),(tx+180,ty-70),(tx+300,ty+40),(tx+60,ty+260)],'needles'))
kx,ky=690,760
s.poly([(kx+78*math.cos(a),ky+122*math.sin(a)) for a in np.linspace(0,6.28,40)[:-1]],'#b98a52','cone',2.8)
for r in range(5):
    for c in range(-2,3):
        x=kx+c*32+(16 if r%2 else 0); y=ky-84+r*40
        if ((x-kx)/72)**2+((y+20-ky)/114)**2<.92: s.raw(f'<path d="M{x-16} {y}q16 34 32 0" stroke="{LINE}" stroke-width="2.6" fill="none"/>')
twig((kx,ky-122),(kx,ky-168),10)
# oak leaf and acorn
lx,ly=1590,420
half=[(0,-190),(34,-170),(44,-140),(30,-116),(66,-110),(84,-76),(60,-48),(40,-40),(82,-18),(92,22),(64,46),(38,42),(66,74),(60,108),(30,116),(14,150)]
leaf=[(lx+a,ly+b) for a,b in half]+[(lx-a,ly+b) for a,b in half[::-1]]
def smooth(p):
    n=len(p); d=f'M{(p[0][0]+p[-1][0])/2:.0f} {(p[0][1]+p[-1][1])/2:.0f}'
    for i in range(n): q=p[(i+1)%n]; d+=f'Q{p[i][0]:.0f} {p[i][1]:.0f} {(p[i][0]+q[0])/2:.0f} {(p[i][1]+q[1])/2:.0f}'
    return d+'z'
s.raw(f'<path d="{smooth(leaf)}" fill="{GD}" stroke="{LINE}" stroke-width="2.8"/>'); s.hit.append((leaf,'leaf'))
s.ln((lx,ly-160),(lx,ly+210),5,'#5f7350')
for y,w in ((-90,52),(0,62),(86,40)):
    for g in (-1,1): s.ln((lx,ly+y+22),(lx+g*w,ly+y-14),3.4,'#5f7350')
ax,ay=1590,790
s.raw(f'<path d="M{ax-50} {ay}C{ax-50} {ay+80} {ax-22} {ay+118} {ax} {ay+136}C{ax+22} {ay+118} {ax+50} {ay+80} {ax+50} {ay}z" fill="{PAL['oak']}" stroke="{LINE}" stroke-width="2.8"/>'); s.hit.append(([(ax-48,ay),(ax+48,ay),(ax,ay+130)],'acorn'))
s.raw(f'<path d="M{ax-62} {ay+6}Q{ax} {ay-92} {ax+62} {ay+6}Q{ax} {ay+30} {ax-62} {ay+6}z" fill="#a8814f" stroke="{LINE}" stroke-width="2.8"/>'); twig((ax,ay-44),(ax+16,ay-92),10)
s.label('Needles',580,190,(tx+130,ty+60),'needles'); s.label('Cone',620,985,(kx,ky+70),'cone')
s.label('Broad leaves',1430,190,(lx-10,ly-110),'leaf'); s.label('Acorn',1510,1020,(ax,ay+80),'acorn')
# boards
def board(x,y,c,g):
    s.poly([(x,y),(x+700,y),(x+740,y-44),(x+40,y-44)],shade(c,1.08),'b',2.6); s.rect(x,y,700,46,c,'b',2.6); s.poly([(x+700,y),(x+740,y-44),(x+740,y+2),(x+700,y+46)],shade(c,.9),'b',2.6)
    for k in range(3): s.ln((x+60+k*70,y-12-k*11),(x+560+k*40,y-12-k*11),2.2,g)
board(80,1160,PAL['softwood'],'#d2ab66'); board(980,1160,PAL['oak'],'#a97640')
for i,t in enumerate(('Redwood, whitewood,','Douglas fir, larch')): s.text(t,450,1320+i*72,58,'middle')
for i,t in enumerate(('Oak, ash, beech,','sapele, iroko')): s.text(t,1350,1320+i*72,58,'middle')
s.finish(out(__file__))

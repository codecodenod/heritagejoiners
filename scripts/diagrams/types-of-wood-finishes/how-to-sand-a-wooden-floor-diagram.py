import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1500,'Plan of a room showing the floor sander running along the boards, the edge sander round the walls and the corners finished by hand')
X0,Y0,X1,Y1=120,190,1680,1080; E=120
MAIN='#e4bd86'; EDGE=PAL['zone_other']; HAND='#8a5a34'
s.rect(X0-34,Y0-34,X1-X0+68,Y1-Y0+68,PAL['plaster'],'wall')
s.rect(X0,Y0,X1-X0,Y1-Y0,EDGE,'edge')
s.rect(X0+E,Y0+E,X1-X0-2*E,Y1-Y0-2*E,MAIN,'main',0)
# chimney breast
CX0,CX1,CY=700,1100,310
s.poly([(CX0-E,Y0+E),(CX1+E,Y0+E),(CX1+E,CY+E),(CX0-E,CY+E)],EDGE,'edge',0)
n=11
for i in range(1,n): y=Y0+(Y1-Y0)*i/n; s.ln((X0,y),(X1,y),1.8,shade(PAL['grain'],.85))
import random; r=random.Random(2)
for i in range(n):
    x=X0+r.uniform(300,1250); s.ln((x,Y0+(Y1-Y0)*i/n),(x,Y0+(Y1-Y0)*(i+1)/n),1.8,shade(PAL['grain'],.85))
for i in range(n):
    y=Y0+(Y1-Y0)*(i+.5)/n
    for x in (330,820,1310):
        for d in (-18,18): s.raw(f'<circle cx="{x+d*.0:.0f}" cy="{y+d:.0f}" r="5" fill="{PAL["metal"]}"/>')
s.rect(CX0,Y0-34,CX1-CX0,CY-Y0+34,PAL['plaster'],'breast'); s.rect(CX0+90,CY-60,CX1-CX0-180,60,PAL['metal'],'fire')
c=62
for x,y,sx,sy in ((X0,Y0,1,1),(X1,Y0,-1,1),(X0,Y1,1,-1),(X1,Y1,-1,-1),(CX0,Y0,-1,1),(CX1,Y0,1,1)): s.poly([(x,y),(x+sx*c,y),(x,y+sy*c)],HAND,'corner')
# doorway in the bottom wall
s.rect(1260,Y1,230,34,MAIN,'door')
def arrow(a,b,col=LEAD,both=True):
    s.ln(a,b,9,col); d=math.atan2(b[1]-a[1],b[0]-a[0])
    for p,sg in ((b,1),(a,-1)) if both else ((b,1),):
        s.poly([p]+[(p[0]-sg*36*math.cos(d+t),p[1]-sg*36*math.sin(d+t)) for t in (.5,-.5)],col,'arrow',0)
for y in (560,900): arrow((290,y),(1510,y))
# floor sander from above
def sander(x,y):
    s.rect(x-10,y-70,150,140,'#8d8a84','sander'); s.rect(x+140,y-56,34,112,PAL['metal'],'sander'); s.circ(x+62,y,40,'#a5a29b','sander')
    s.ln((x-10,y-30),(x-190,y-30),12,PAL['metal']); s.ln((x-10,y+30),(x-190,y+30),12,PAL['metal']); s.ln((x-190,y-52),(x-190,y+52),16,LINE)
sander(860,730)
# edge sander
s.circ(X1-66,650,56,'#8d8a84','edger'); s.circ(X1-66,650,26,'#a5a29b','edger'); s.ln((X1-90,600),(X1-130,540),14,PAL['metal']); s.ln((X1-42,600),(X1-20,540),14,PAL['metal'])
s.label('Corners by hand',60,90,(X0+20,Y0+20),'corner',frm='b')
s.label('Edge sander round the walls',1740,90,(X1-60,330),'edge','end','b')
s.label('Floor sander, along the boards',60,1215,(910,775),'sander',frm='t')
s.label('Punch the nail heads down first',1740,1310,(1310,815),'main','end','t')
for x,col,t in ((60,MAIN,'Floor sander'),(610,EDGE,'Edge sander'),(1140,HAND,'By hand')):
    s.rect(x,1385,56,56,col); s.text(t,x+78,1432,54)
s.finish(out(__file__))

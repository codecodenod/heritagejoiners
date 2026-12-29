import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1640,'Three ways of building a wooden gate, each seen from the front, from the back and from above: ledged and braced, boards fixed over a frame, and boards set inside a frame')
BO=PAL['oak']; SW=PAL['new_timber']; LE=PAL['oak_light']; W,H=400,470
def boards(x,y,w,h,n=6):
    for i in range(n): s.rect(x+i*w/n,y,w/n,h,BO,'board',2)
def braces(x,y,w,ys):
    for lo,hi in ys: s.poly([(x+4,lo),(x+70,lo),(x+w-4,hi),(x+w-70,hi)],LE,'brace')
cols=(70,690,1310); f=42
for t,x in zip(('Ledged and braced','Boards over a frame','Boards in a frame'),(40,640,1250)): s.text(t,x,95,58,'start',PAL['heading'])
def row(t,y): s.text(t,40,y,52)
row('Front',190); y=215
boards(cols[0],y,W,H); boards(cols[1],y,W,H); x=cols[2]
s.rect(x,y,f,H,SW,'stile'); s.rect(x+W-f,y,f,H,SW,'stile'); s.rect(x+f,y,W-2*f,f,SW,'rail'); boards(x+f,y+f,W-2*f,H-f,5)
row('Back',780); y=805
x=cols[0]; boards(x,y,W,H); L=[y+45,y+214,y+385]
braces(x+18,y,W-36,((L[2],L[1]+f),(L[1],L[0]+f)))
for z in L: s.rect(x+18,z,W-36,f,LE,'ledge')
for x in cols[1:]:
    boards(x+f,y,W-2*f,H,5); L=[y,y+214,y+385]
    braces(x+f,y,W-2*f,((L[2],L[1]+f),(L[1],L[0]+f)))
    for z in L: s.rect(x+f,z,W-2*f,f,SW if z==y else LE,'ledge')
    s.rect(x,y,f,H,SW,'stile'); s.rect(x+W-f,y,f,H,SW,'stile')
row('From above',1375); y=1410; bw=470
def grain(x,y,w,h): s.ln((x+4,y+4),(x+w-4,y+h-4),1.6,PAL['grain']); s.ln((x+w-4,y+4),(x+4,y+h-4),1.6,PAL['grain'])
x=cols[0]-30; s.rect(x+16,y+26,bw-32,34,LE,'ledge')
for i in range(6): s.rect(x+i*bw/6,y+60,bw/6,28,BO,'board')
x=cols[1]-30
for a in (x,x+bw-76): s.rect(a,y,76,60,SW,'stile'); grain(a,y,76,60)
s.rect(x+76,y+26,bw-152,34,LE,'ledge')
for i in range(6): s.rect(x+i*bw/6,y+60,bw/6,28,BO,'board')
x=cols[2]-30
s.rect(x+76,y+20,bw-152,34,LE,'ledge')
for a in (x,x+bw-76): s.rect(a,y+4,76,80,SW,'stile'); grain(a,y+4,76,80)
n=5; g=(bw-152+36)/n
for i in range(n): s.rect(x+58+i*g,y+54,g,26,BO,'board')
s.text('No frame',cols[0]-30,1575,50); s.text('Boards on the face',cols[1]-30,1575,50); s.text('Boards in a groove',cols[2]-30,1575,50)
s.finish(out(__file__))

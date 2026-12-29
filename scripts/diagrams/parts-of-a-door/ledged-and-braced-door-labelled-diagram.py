import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
OAK='#dcae74'; LED='#eac890'; BR='#e4bd82'; MET='#3f3b35'; FR='#ecd9b4'
s=Svg(1800,2050,'Labelled diagram of the back of a ledged and braced door')
x0,x1,y0,y1=520,1280,150,1860
s.rect(x0-78,y0-78,x1-x0+156,78,FR,'frame head'); s.rect(x0-78,y0,72,y1-y0+14,FR,'frame'); s.rect(x1+6,y0,72,y1-y0+14,FR,'frame r')
n=6; w=(x1-x0)/n
for i in range(n):
    s.rect(x0+i*w,y0+6,w,y1-y0-6,OAK,'board')
    s.ln((x0+i*w+7,y0+8),(x0+i*w+7,y1-2),1.6,'#a97c45')
    for j,d in enumerate((.35,.62)): s.ln((x0+(i+d)*w,y0+150+90*((i+j)%3)),(x0+(i+d)*w,y1-170-120*((i*2+j)%3)),1.4,'#c69558')
L=[(y0+150,150),(y0+790,150),(y1-300,150)]
a,b=x0+26,x1-26
def brace(ylow,yhigh):   # foot at the hinge side (left), top at the latch side
    dx=150; s.poly([(a+20,ylow),(a+20+dx,ylow),(b-20,yhigh),(b-20-dx,yhigh)],BR,'brace',2.8)
brace(L[1][0],L[0][0]+150); brace(L[2][0],L[1][0]+150)
for i,(y,h) in enumerate(L):
    s.rect(a,y,b-a,h,LED,'ledge',2.8)
    for q in range(n):
        cx=x0+(q+.5)*w
        for yy in (y+34,y+h-34):
            if i==1 or cx>x0+470 or True: s.circ(cx,yy,5,'#7e5630','ledge',0)
for y,h in (L[0],L[2]):   # T hinges
    c=y+h/2
    s.rect(x0-60,c-70,40,140,MET,'hinge plate'); s.circ(x0-8,c,17,MET,'hinge',2)
    s.poly([(x0+4,c-24),(x0+390,c-12),(x0+418,c),(x0+390,c+12),(x0+4,c+24)],MET,'hinge',2)
    for q in (60,170,280,370): s.circ(x0+q,c,6,'#a39c8e','hinge',0)
c=L[1][0]+75   # thumb latch
s.rect(x1-190,c-9,262,18,MET,'latch',2); s.rect(x1-96,c-46,26,92,MET,'latch',2); s.rect(x1+34,c-42,22,72,MET,'keep',2); s.circ(x1-178,c,12,MET,'latch',2)
s.rect(300,y1+14,1200,20,'#cdbb9c','floor',0)
s.label('Frame',40,120,(x0-42,y0+70),'frame')
s.label('T hinge',40,470,(x0+90,L[0][0]+75),'hinge')
s.label('Hinge side',40,1010,(x0-40,1080),'frame')
s.label('Foot of brace',40,1340,(a+110,L[2][0]-40),'brace')
s.label('Boards',1430,300,(x1-60,y0+90),'board')
s.label('Ledge',1430,520,(x1-90,L[0][0]+110),'ledge')
s.label('Brace',1430,760,(b-190,L[0][0]+290),'brace')
s.label('Latch',1430,1010,(x1-83,c),'latch')
s.label('Ledge',1430,1330,(x1-90,L[2][0]+60),'ledge')
s.label('Latch side',1430,1700,(x1+42,1640),'frame r')
s.finish(out(__file__))

import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1420,'Measuring for a garden gate: the opening measured at the top, middle and bottom, and the gate made smaller to leave a gap for the hinges, the latch and the ground')
BO=PAL['oak']; SW=PAL['new_timber']; LE=PAL['oak_light']; PO=PAL['joist']; MET=PAL['metal']; BR=PAL['brick']; G=1180
def wall(x,w,y0):
    s.rect(x,y0,w,G-y0+30,BR,'wall'); y=y0; i=0
    while y<G+30:
        if y>y0: s.ln((x,y),(x+w,y),1.6,PAL['mortar'])
        xx=x+(w*.6 if i%2 else w*.3); s.ln((xx,y),(xx,min(y+42,G+30)),1.6,PAL['mortar']); y+=42; i+=1
def opening(ox):
    wall(ox,130,210); s.rect(ox+680,260,84,G-260+30,PO,'post')
    s.poly([(ox+130,G+8),(ox+680,G-22),(ox+680,G+40),(ox+130,G+40)],PAL['concrete'],'ground'); s.rect(ox,G+40,764,22,PAL['concrete'],'ground low')
def dim(a,b,y,t):
    s.ln((a+6,y),(b-6,y),4.5,PAL['heading'])
    for x,d in ((a+6,1),(b-6,-1)): s.poly([(x,y),(x+d*26,y-13),(x+d*26,y+13)],PAL['heading'],'arrow',0)
    s.text(t,(a+b)/2,y-26,56,'middle')
A,B=40,990
s.text('Measure the opening',A,95,66,'start',PAL['heading']); s.text('Make the gate smaller',B,95,66,'start',PAL['heading'])
opening(A)
for y,t in ((400,'Top'),(700,'Middle'),(1010,'Bottom')): dim(A+130,A+680,y,t)
opening(B); x,y,w,h=B+130+52,330,550-52-38,G-22-330-44; f=52
s.rect(B+130,250,34,G-250+3,SW,'fixing timber')
for i in range(6): s.rect(x+i*w/6,y,w/6,h,BO,'board')
s.poly([(x+f+4,y+h-110),(x+f+92,y+h-110),(x+w-f-4,y+f),(x+w-f-92,y+f)],LE,'brace')
s.rect(x+f,y,w-2*f,f,SW,'rail'); s.rect(x+f,y+h-110,w-2*f,f,LE,'ledge'); s.rect(x,y,f,h,SW,'stile'); s.rect(x+w-f,y,f,h,SW,'stile')
for b in (y+f/2,y+h-84):
    s.rect(B+134,b-42,26,84,MET,'hinge',2); s.poly([(B+158,b-15),(x+170,b-6),(x+180,b),(x+170,b+6),(B+158,b+15)],MET,'hinge',2)
s.hit.append(([(B+164,y),(x,y),(x,y+h),(B+164,y+h)],'gap h')); s.hit.append(([(x+w,y),(B+680,y),(B+680,y+h),(x+w,y+h)],'gap l')); s.hit.append(([(x,y+h),(x+w,y+h),(x+w,G-16),(x,G+6)],'gap g'))
s.label('Hinge gap',B+140,215,(x-9,310+200),'gap h')
s.label('Latch gap',B+500,215,(x+w+19,310+60),'gap l')
s.label('Gap underneath',B+190,1370,(x+w*.55,y+h+22),'gap g')
s.label('Check both sides are upright',A+20,1370,(A+720,1120),'post')
s.finish(out(__file__))

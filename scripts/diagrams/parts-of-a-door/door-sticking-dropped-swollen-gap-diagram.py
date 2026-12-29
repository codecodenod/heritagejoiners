import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
OAK='#dcae74'; PAN='#ecc994'; FR='#fffaf0'; MET='#3f3b35'; RED='#a63a22'; GAP='#5d5140'
s=Svg(1800,1360,'How to read the gap round a door: an even gap, a dropped door and a swollen door')
Wd,Hd=400,900; y0=230
def panel(x,title,fn,wide=0,hx=0):
    w=tw(title,64); s.raw(f'<path d="{tpath(title,x+Wd/2-w/2,100,64)}" fill="{INK}"/>')
    s.rect(x-60,y0-60,Wd+120,60,FR,'head'); s.rect(x-60,y0,60,Hd+6,FR,'hinge jamb'); s.rect(x+Wd,y0,60,Hd+6,FR,'latch jamb')
    s.rect(x,y0,Wd,Hd,GAP,'gap',0); s.rect(x-80,y0+Hd,Wd+160,26,'#cdbb9c','floor',0)
    g=11; a,b,c,d=x+g,y0+g,x+Wd-g+wide,y0+Hd-g
    q=lambda X,Y:fn(X,Y,x)
    s.poly([q(a,b),q(c,b),q(c,d),q(a,d)],OAK,'leaf',2.8)
    m=62; mid=(a+c)/2
    for xa,xb in ((a+m,mid-24),(mid+24,c-m)):
        for ya,yb in ((b+m,b+470),(b+580,d-110)): s.poly([q(xa,ya),q(xb,ya),q(xb,yb),q(xa,yb)],PAN,'panel',2.2)
    p=q(c-32,b+525); s.circ(p[0],p[1],15,MET,'knob',2)
    for hy in (150,740):
        s.rect(x-9+(hx if hy==150 else 0),y0+hy-38,22,76,MET,'hinge',0)
    return q
same=lambda X,Y,x:(X,Y)
X1,X2,X3=100,700,1300
panel(X1,'Good',same)
A=math.radians(1.42)
def drop(X,Y,x):
    cx,cy=x+11,y0+740; dx,dy=X-cx,Y-cy
    return (cx+dx*math.cos(A)-dy*math.sin(A), cy+dx*math.sin(A)+dy*math.cos(A))
def mark(x,y0_,y1_): s.ln((x,y0_),(x,y1_),13,RED)
panel(X2,'Dropped',drop,0,8)
mark(X2+Wd,y0+16,y0+130); s.ln((X2+Wd-120,y0+Hd),(X2+Wd-6,y0+Hd),13,RED)
panel(X3,'Swollen',same,13)
mark(X3+Wd,y0+20,y0+Hd-20)
def note(ls,x):
    for i,t in enumerate(ls): s.raw(f'<path d="{tpath(t,x+Wd/2-tw(t,50)/2,1230+i*64,50)}" fill="{INK}"/>')
note(['Same gap down both','sides and over the top'],X1); note(['Top hinge has pulled,','so two corners rub'],X2); note(['Rubs all the way','down the latch side'],X3)
s.finish(out(__file__))

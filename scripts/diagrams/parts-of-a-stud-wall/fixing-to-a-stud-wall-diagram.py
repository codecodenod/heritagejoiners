import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1215,'Three ways of fixing a bracket to a stud wall, seen from the side: a screw into the stud, a hollow wall fixing, and a plain screw in plasterboard that pulls out')
PB=PAL['plasterboard']; SW=PAL['new_timber']; MET='#8d8a83'; RED=PAL['trouble']; y0,y1=290,1060
def wall(ox,timber):
    s.rect(ox,y0,30,y1-y0,PB,'far board')
    s.rect(ox+30,y0,170,y1-y0,SW if timber else '#f4eee0','stud' if timber else 'cavity')
    if timber:
        for x in (62,96,134,168): s.ln((ox+x,y0+8),(ox+x,y1-8),1.6,PAL['grain'])
    s.rect(ox+200,y0,34,y1-y0,PB,'board')
def bracket(ox,cy,dx=0,tilt=0):
    a=math.radians(tilt); bx,by=ox+234+dx,cy+150
    R=lambda x,y:(bx+x*math.cos(a)-y*math.sin(a), by+x*math.sin(a)+y*math.cos(a))
    s.poly([R(0,-190),(R(18,-190)),R(18,0),R(0,0)],MET,'bracket')
    s.poly([R(18,-190),R(225,-190),R(225,-172),R(18,-172)],MET,'bracket')
    s.poly([R(18,-30),R(200,-172),R(222,-172),R(18,-8)],MET,'bracket')
    s.poly([R(6,-226),R(238,-226),R(238,-190),R(6,-190)],PAL['oak'],'shelf')
    return R
def screw(x0,x1,y,col='#5a554c'):
    s.poly([(x0,y-7),(x1-26,y-7),(x1,y),(x1-26,y+7),(x0,y+7)],col,'screw',1.8); s.rect(x0-8,y-15,12,30,col,'screw',1.8)
    for x in np.arange(min(x0,x1)+22,max(x0,x1)-30,13): s.ln((x,y-9),(x+5,y+9),1.8)
def rscrew(xh,xt,y):                       # head on the right, point on the left
    s.poly([(xh,y-7),(xt+26,y-7),(xt,y),(xt+26,y+7),(xh,y+7)],'#5a554c','screw',1.8); s.rect(xh-4,y-15,12,30,'#5a554c','screw',1.8)
    for x in np.arange(xt+30,xh-6,13): s.ln((x,y-9),(x+5,y+9),1.8,'#fbf7ee')
A,B,C=50,620,1235
for ox,h in ((A,'Into the stud'),(B,'Hollow wall fixing'),(C,'Plain screw')): s.text(h,ox,100,64,'start',PAL['heading'])
cy=620
wall(A,True); R=bracket(A,cy)
for y in (cy-5,cy+118): rscrew(A+254,A+62,y)
wall(B,False); R=bracket(B,cy)
for y in (cy-5,cy+118):
    s.poly([(B+198,y-9),(B+150,y-44),(B+138,y-36),(B+120,y),(B+138,y+36),(B+150,y+44),(B+198,y+9)],'#b9b4a8','fixing',2)
    rscrew(B+254,B+96,y)
wall(C,False)
for y in (cy-5,):                             # the hole the screw has torn
    s.poly([(C+200,y-30),(C+212,y-12),(C+204,y+4),(C+216,y+22),(C+200,y+34),(C+236,y+52),(C+228,y+20),(C+236,y),(C+226,y-22),(C+236,y-46)],'#f4eee0','hole',2,RED)
R=bracket(C,cy,30,13)
p=R(4,-155); 
s.poly([(p[0]+22,p[1]-3),(p[0]-70,p[1]-24),(p[0]-92,p[1]-22),(p[0]-73,p[1]-10),(p[0]+18,p[1]+12)],RED,'loose screw',1.8)
q=R(4,-32); s.poly([(q[0]+22,q[1]-3),(q[0]-30,q[1]-16),(q[0]-52,q[1]-14),(q[0]-33,q[1]-2),(q[0]+18,q[1]+12)],RED,'loose screw',1.8)
s.label('Stud',A,220,(A+80,370),'stud')
s.label('Plasterboard',A+160,220,(A+217,400),'board')
s.label('Spreads behind',B+20,220,(B+140,cy-22),'fixing')
s.text('Heavy things',A,1160,56); s.text('Light things',B,1160,56); s.text('Pulls out',C,1160,56,'start',RED)
s.finish(out(__file__))

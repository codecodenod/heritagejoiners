import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
import random; random.seed(7)
s=Svg(1800,1370,'Three ways of giving a gate something solid to hang on or close against: a post concreted in the ground, a timber fixed to a brick wall, and a timber planed to suit a leaning concrete post')
SW=PAL['new_timber']; BR=PAL['brick']; CO=PAL['concrete']; RED=PAL['trouble']; SOIL='#c2a77c'; G=820
A,B,C=40,640,1240
for t,x in (('In the ground',A),('On a wall',B),('On a concrete post',C)): s.text(t,x,95,58,'start',PAL['heading'])
# post in the ground
s.rect(A,G,520,390,SOIL,'soil')
for _ in range(60): s.circ(random.uniform(A+10,A+510),random.uniform(G+12,G+380),random.uniform(2,4.5),'#a48a60','soil',0)
px=A+205; pw=110
s.poly([(px-95,G),(px,G-26),(px+pw,G-26),(px+pw+95,G),(px+pw+95,G+325),(px-95,G+325)],CO,'concrete')
for _ in range(46): s.circ(random.uniform(px-85,px+pw+85),random.uniform(G+10,G+318),random.uniform(2.5,5),'#aaa497','concrete',0)
s.poly([(px,215),(px+pw/2,175),(px+pw,215),(px+pw,G+270),(px,G+270)],SW,'post')
for x in (px+26,px+58,px+86): s.ln((x,235),(x,G+255),1.5,PAL['grain'])
s.raw(f'<path d="M{px} {G-62}Q{px+30} {G-74} {px+55} {G-64}T{px+pw} {G-66}V{G+40}Q{px+80} {G+54} {px+52} {G+42}T{px} {G+48}z" fill="{RED}" fill-opacity=".55"/>'); s.hit.append(([(px,G-62),(px+pw,G-62),(px+pw,G+42),(px,G+42)],'rot'))
s.label('Sloping top sheds rain',A,1310,(px+pw+45,G+30),'concrete',size=52)
s.label('Rots first',A+335,640,(px+88,G-20),'rot',size=52)
# timber on a wall
y0=200; bw=240; s.rect(B,y0,bw,G+100-y0,BR,'brick'); y=y0; i=0
while y<G+100:
    if y>y0: s.ln((B,y),(B+bw,y),2,PAL['mortar'])
    for xx in ((80,200) if i%2 else (140,)): s.ln((B+xx,y),(B+xx,min(y+50,G+100)),2,PAL['mortar'])
    y+=50; i+=1
s.rect(B+bw,y0+50,104,G-y0-70,SW,'wall timber')
for x in (28,56,80): s.ln((B+bw+x,y0+70),(B+bw+x,G-40),1.5,PAL['grain'])
s.rect(B,G+100,520,40,CO,'ground')
s.rect(B+bw,G+20,280,80,CO,'path')
for y in (330,530,730):
    s.rect(B+70,y-9,bw+8,18,'#8d8a83','fixing',2); s.rect(B+bw+66,y-22,16,44,'#8d8a83','fixing',2); s.rect(B+46,y-15,70,30,'#8d8a83','fixing',2)
s.label('Fixed deep in the brick',B-10,1050,(B+100,730),'fixing',size=52)
s.label('Timber upright',B+190,178,(B+bw+52,430),'wall timber',size=52)
# timber planed to a leaning concrete post
lean=58; s.poly([(C+60,200),(C+200,200),(C+200+lean,G+100),(C+60+lean,G+100)],CO,'concrete post')
for _ in range(70):
    y=random.uniform(215,G+85); o=lean*(y-200)/(G-100); s.circ(random.uniform(C+72,C+188)+o,y,random.uniform(2,4),'#aaa497','concrete post',0)
xr=C+360; s.poly([(C+200+3.8,250),(xr,250),(xr,G+20),(C+200+lean*(G-180)/(G-100),G+20)],SW,'packed timber')
s.ln((xr-26,270),(xr-26,G),1.5,PAL['grain']); s.ln((xr-58,270),(xr-58,G),1.5,PAL['grain'])
s.rect(C,G+100,520,40,CO,'ground'); s.rect(C+262,G+20,258,80,CO,'path')
s.ln((xr+40,200),(xr+40,G+10),4,PAL['heading'],'20 14')
s.label('Leans',C+10,1050,(C+130,740),'concrete post',size=52)
s.label('Planed to fit',C+215,1050,(C+290,690),'packed timber',size=52)
s.text('Upright',xr+40,185,52,'middle')
s.finish(out(__file__))

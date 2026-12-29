import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
JO='#dcb67e'; BD='#d9a566'; MET='#6f6a60'; RED='#a63a22'
s=Svg(1800,1120,'Why a floorboard squeaks: a loose nail lets the board move, and a screw pulls it back down')
def panel(x0,title,good):
    s.text(title,x0+400,95,68,'middle')
    jx=x0+300; top=470 if good else 470
    s.rect(jx,top,200,430,JO,'joist'+('g' if good else 'b'),2.8)
    for i in range(1,6): s.raw(f'<path d="M{jx+10} {top+i*74}Q{jx+100} {top+i*74-60} {jx+190} {top+i*74}" stroke="#b58d58" stroke-width="2.4" fill="none"/>')
    lift=0 if good else 34; y=top-90-lift; n='board'+('g' if good else 'b')
    # two boards meeting off the joist, tongue and groove
    s.poly([(x0+40,y),(x0+620,y),(x0+620,y+32),(x0+650,y+32),(x0+650,y+58),(x0+620,y+58),(x0+620,y+90),(x0+40,y+90),(x0+58,y+60),(x0+30,y+34)],BD,n,2.8)
    y2=top-90; s.poly([(x0+624,y2),(x0+780,y2),(x0+762,y2+34),(x0+790,y2+60),(x0+780,y2+90),(x0+624,y2+90),(x0+624,y2+60),(x0+654,y2+60),(x0+654,y2+30),(x0+624,y2+30)],shade(BD,1.08),n+'2',2.8)
    cx=jx+100
    if good:
        s.poly([(cx-26,y),(cx+26,y),(cx+9,y+24),(cx-9,y+24)],MET,'screw',1.5); s.rect(cx-8,y+24,16,230,MET,'screw',1.5)
        for i in range(9): s.ln((cx-15,y+112+i*16),(cx+15,y+104+i*16),4,'#3f3b35')
        s.poly([(cx-8,y+254),(cx+8,y+254),(cx,y+280)],MET,'screw',1.5)
    else:
        s.rect(cx-20,y-10,40,10,MET,'nail',1.5); s.rect(cx-7,y,14,300,MET,'nail',1.5)
        s.ln((cx-15,top+4),(cx-15,top+176),6,RED); s.ln((cx+15,top+4),(cx+15,top+176),6,RED)
        for dx in (150,):
            a=cx-190; s.ln((a,y-36),(a,y-150),9,RED); s.ln((a,y-150),(a-20,y-122),9,RED); s.ln((a,y-150),(a+20,y-122),9,RED); s.ln((a,y-36),(a-20,y-64),9,RED); s.ln((a,y-36),(a+20,y-64),9,RED)
panel(40,'Squeaks',False); panel(960,'Fixed',True)
b=40; g=960; top=470
s.label('Gap',60,640,(b+330,top-16),None)
s.label('Loose nail',60,1050,(b+400,top+120),'nail')
s.label('Joist',620,1050,(b+470,top+330),'jointb' if False else 'joistb')
s.label('Boards rub',560,250,(b+640,top-79),'boardb2')
s.label('Board pulled tight',980,1050,(g+330,top-20),'boardg')
s.label('Screw',1580,700,(g+400,top+60),'screw')
s.finish(out(__file__))

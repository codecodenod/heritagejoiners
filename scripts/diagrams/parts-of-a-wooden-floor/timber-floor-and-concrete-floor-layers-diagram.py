import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
JO='#dcb67e'; PL='#b98a52'; BR='#c98a6d'; CON='#cfc9bc'; DECK='#e6d6b4'; UND='#9fb08c'; OAK='#d9a566'; DPC='#2f2e2c'
s=Svg(1800,1790,'A timber floor and a concrete floor compared, each sliced through to show the layers')
L,R=60,1120; LX=1230
def boards(y,h):
    s.rect(L,y,R-L,h,OAK,'floor'); 
    for x in (L+250,L+500,L+750,L+1000): s.ln((x,y),(x,y+h),2,'#8f6231')
s.text('Timber floor',L,95,72,col='#7e5630')
y=150; boards(y,42); s.rect(L,y+42,R-L,20,UND,'under'); s.rect(L,y+62,R-L,44,DECK,'deck')
yj=y+106; s.rect(L,yj+215,R-L,60,PL,'plate'); s.rect(L,yj+275,R-L,16,DPC,'dpc',0); s.rect(L,yj+291,R-L,230,BR,'sleeper')
for r in range(4):
    yy=yj+291+r*57.5; s.ln((L,yy),(R,yy),1.6,'#a86d52')
    for i in range(8):
        x=L+60+i*140+(r%2)*70
        if r<3 and x+70<R: s.rect(x,yy+12,70,34,'#4d352a','void',0)
for x in (L+70,L+390,L+710,L+960):
    s.rect(x,yj,62,215,JO,'joist',2.8)
    for i in range(1,4): s.raw(f'<path d="M{x+6} {yj+i*52}Q{x+31} {yj+i*52-22} {x+56} {yj+i*52}" stroke="#b58d58" stroke-width="2" fill="none"/>')
s.rect(L,yj+521,R-L,70,CON,'concrete')
def lab(t,y,p,part): s.label(t,LX,y,p,part)
lab('Finished floor',120,(1060,y+21),'floor'); lab('Underlay',215,(1090,y+52),'under'); lab('Floor deck',310,(1060,y+84),'deck')
lab('Joist',430,(L+991,yj+90),'joist'); lab('Wall plate',540,(1080,yj+245),'plate'); lab('Damp-proof course',640,(1090,yj+283),'dpc')
lab('Sleeper wall',750,(1095,yj+343),'sleeper'); lab('Concrete',860,(1070,yj+556),'concrete')
Y=1010
s.text('Concrete floor',L,Y+60,72,col='#7e5630')
y=Y+115; boards(y,42); s.rect(L,y+42,R-L,30,UND,'under2'); s.rect(L,y+72,R-L,14,DPC,'dpm',0); s.rect(L,y+86,R-L,34,'#e4e0d6','level')
s.rect(L,y+120,R-L,290,CON,'slab')
import random; random.seed(4)
for _ in range(70):
    x=random.uniform(L+18,R-18); yy=random.uniform(y+140,y+392); s.raw(f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="{random.uniform(3,9):.0f}" fill="#b3ac9d"/>')
s.rect(L,y+410,R-L,190,'#bda68b','hard')
for r in range(4):
    for i in range(14):
        x=L+20+i*76+(r%2)*36; 
        if x+56<R: s.poly([(x,y+430+r*42),(x+22,y+420+r*42),(x+52,y+428+r*42),(x+46,y+452+r*42),(x+12,y+454+r*42)],'#a58b6d' if (i+r)%3 else '#c2ad93','hard',1.2)
s.label('Finished floor',LX,Y+90,(1060,y+21),'floor'); s.label('Underlay',LX,Y+185,(1090,y+57),'under2')
s.label('Membrane',LX,Y+280,(1060,y+79),'dpm'); s.label('Levelling layer',LX,Y+375,(1090,y+103),'level')
s.label('Concrete',LX,Y+520,(1060,y+260),'slab'); s.label('Hardcore',LX,Y+720,(1080,y+585),'hard')
s.finish(out(__file__))

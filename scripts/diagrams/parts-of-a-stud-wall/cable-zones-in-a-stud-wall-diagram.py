import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1500,'Where cables are likely to run in a wall: along the top, down the corners, and straight up, down and across from a socket or switch')
k=.43; x0,y0=130,250; Wd,Ht=3580,2400
X=lambda mm: x0+mm*k
Y=lambda mm: y0+mm*k                       # measured down from the ceiling
AM='#e6c78a'
s.rect(X(0),Y(0),Wd*k,Ht*k,PAL['plaster'],'wall',3)
def zone(a,b,c,d,n): s.rect(X(a),Y(b),(c-a)*k,(d-b)*k,AM,n,0)
zone(0,0,Wd,150,'top'); zone(0,0,150,Ht,'left'); zone(Wd-150,0,Wd,Ht,'right')
SX,SY,PX,PY=1010,1200,2330,1950             # switch and socket centres
zone(SX-43,0,SX+43,Ht,'switch up'); zone(0,SY-43,Wd,SY+43,'switch across')
zone(PX-73,0,PX+73,Ht,'socket up'); zone(0,PY-43,Wd,PY+43,'socket across')
s.raw(f'<path d="M{X(0)} {Y(0)}H{X(Wd)}V{Y(Ht)}H{X(0)}z" fill="none" stroke="{LINE}" stroke-width="3"/>')
s.rect(X(0),Y(Ht)-62,Wd*k,62,PAL['painted'],'skirting')
s.rect(X(0)-40,Y(Ht),Wd*k+80,26,PAL['oak'],'floor')
def plate(cx,cy,w,h,n): s.rect(X(cx)-w/2,Y(cy)-h/2,w,h,'#fffdf7',n,3)
plate(SX,SY,62,62,'switch'); s.rect(X(SX)-12,Y(SY)-18,24,36,PAL['plasterboard'],'switch',2)
plate(PX,PY,112,66,'socket')
for d in (-28,28):
    s.rect(X(PX)+d-4,Y(PY)-20,8,13,LINE,'socket',0); s.rect(X(PX)+d-15,Y(PY)+4,9,8,LINE,'socket',0); s.rect(X(PX)+d+6,Y(PY)+4,9,8,LINE,'socket',0)
s.label('150mm from the ceiling',500,120,(X(1500),Y(75)),'top',a='start')
s.label('150mm from the corner',300,Y(1720),(X(75),Y(1560)),'left')
s.label('Switch',X(1190),Y(960),(X(SX)+18,Y(SY)-8),'switch')
s.label('Socket',X(2540),Y(1690),(X(PX)+40,Y(PY)-10),'socket')
s.raw(f'<path d="M130 1378h70v70h-70z" fill="{AM}" stroke="{LINE}" stroke-width="2.4"/>'); s.text('Expect cables here. Do not drill.',225,1432,56)
s.finish(out(__file__))

import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
import random
s=Svg(1800,1330,'Clear varnish outside cracks, lets water behind it and peels. Woodstain soaks in and wears away slowly, so a new coat goes straight over')
OAK=PAL['oak']; RAIN=PAL['rain']; RED=PAL['trouble']
def drop(x,y,k=1): s.raw(f'<path d="M{x} {y-26*k:.1f}C{x+6*k:.1f} {y-10*k:.1f} {x+13*k:.1f} {y-2*k:.1f} {x+13*k:.1f} {y+7*k:.1f}A{13*k:.1f} {13*k:.1f} 0 0 1 {x-13*k:.1f} {y+7*k:.1f}C{x-13*k:.1f} {y-2*k:.1f} {x-6*k:.1f} {y-10*k:.1f} {x} {y-26*k:.1f}z" fill="{RAIN}" stroke="{LINE}" stroke-width="2.2"/>')
def wood(x,y,w,h):
    s.rect(x,y,w,h,OAK,'wood')
def grain(x,y,w,h,n):
    r=random.Random(int(x)+1)
    for i in range(1,n):
        yy=y+h*i/n; s.raw(f'<path d="M{x+4} {yy:.1f}Q{x+w/2} {yy+r.uniform(-10,10):.1f} {x+w-4} {yy+r.uniform(-4,4):.1f}" stroke="{PAL["grain"]}" stroke-width="2" fill="none"/>')
s.text('Clear varnish',450,105,76,'middle',RED); s.text('Woodstain',1350,105,76,'middle',LEAD)
Y=640; H=330
# left
X=50;W=800
wood(X,Y,W,H)
g=[(230,Y),(240,Y+70),(300,Y+112),(400,Y+128),(520,Y+120),(620,Y+92),(700,Y+54),(730,Y)]
s.poly(g,'#8f8a80','grey',0); s.poly([(300,Y),(316,Y+32),(400,Y+52),(500,Y+48),(570,Y+28),(600,Y)],RAIN,'water',0)
grain(X,Y,W,H,8); s.ln((X,Y),(X+W,Y))
F='#f0dcae'; t=34
s.poly([(X,Y),(X,Y-t),(290,Y-t),(300,Y-t+10),(296,Y)],F,'film')
s.poly([(330,Y-6),(322,Y-t-8),(400,Y-t-34),(480,Y-t-82),(520,Y-t-128),(556,Y-t-112),(520,Y-t-46),(440,Y-t+2),(380,Y-16)],F,'flap')
s.poly([(640,Y),(632,Y-t+8),(646,Y-t),(X+W,Y-t),(X+W,Y)],F,'film')
s.poly([(570,Y-2),(566,Y-22),(606,Y-26),(612,Y-2)],F,'chip')
for x,y in ((130,300),(270,390),(215,470),(420,330),(610,400),(720,310),(790,450)): drop(x,y,1.25)
# right
X=950
wood(X,Y,W,H); r=random.Random(4)
s.poly([(X,Y)]+[(x,Y+76+r.uniform(-14,14)) for x in np.linspace(X,X+W,22)]+[(X+W,Y)],'#a2583a','soak',0)
grain(X,Y,W,H,8); s.ln((X,Y),(X,Y+H)); s.ln((X+W,Y),(X+W,Y+H))
s.poly([(X,Y),(X,Y-5),(1180,Y-5),(1330,Y-2),(1400,Y-2),(1400,Y)],'#b4694a','thin',2)
s.poly([(1400,Y),(1400,Y-20),(X+W,Y-20),(X+W,Y)],'#8a4229','fresh')
# brush
s.poly([(1402,Y-20),(1398,Y-95),(1500,Y-120),(1512,Y-24)],'#d9c39a','bristles')
for k in (.25,.5,.75): s.ln((1398+102*k,Y-95-25*k),(1402+110*k,Y-22),1.6)
s.poly([(1392,Y-95),(1386,Y-132),(1492,Y-158),(1502,Y-122)],PAL['metal'],'ferrule')
s.poly([(1412,Y-140),(1396,Y-190),(1330,Y-330),(1358,Y-344),(1440,Y-206),(1468,Y-154)],PAL['joist'],'handle')
for x,y in ((1010,300),(1130,400),(1050,480),(1210,330),(1600,340),(1700,440)): drop(x,y,1.25)
s.label('Sun cracks it',60,225,(294,Y-22),'film',frm='b')
s.label('Loose varnish',500,225,(540,Y-t-108),'flap',frm='b')
s.label('Rain gets behind',60,1080,(410,Y+26),'water',frm='t')
s.label('Grey, damp wood',330,1180,(610,Y+66),'grey',frm='t')
s.label('Wears away slowly',960,225,(1160,Y-2),'thin',frm='b')
s.label('New coat',1520,225,(1640,Y-10),'fresh',frm='b')
s.label('Colour is in the wood',960,1080,(1200,Y+40),'soak',frm='t')
s.text('Has to come off to start again',450,1275,54,'middle',RED); s.text('Clean it and coat over it',1350,1275,54,'middle',LEAD)
s.ln((900,50),(900,1290),3,'#d9c8a8')
s.finish(out(__file__))

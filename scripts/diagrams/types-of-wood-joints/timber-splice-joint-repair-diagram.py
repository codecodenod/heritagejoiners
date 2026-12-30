import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1740,'Two window posts cut through to show a splice. Cut straight across, water sits in the joint. Cut on a slope, water runs out. Below, a long scarf joint in an oak beam')
O,N,R=PAL['old_timber'],PAL['new_timber'],PAL['trouble']; RN=PAL['rain']
def vg(x0,x1,y0,y1,n,c):
    for k in range(n):
        x=x0+(x1-x0)*(k+.6)/n; d=(y1-y0)*(.04+.05*((k*7)%5)); s.ln((x,y0+d),(x,y1-d*.6),1.8,c)
def drop(x,y,r=15,c=RN,nm='water'):
    s.raw(f'<path d="M{n1(x)} {n1(y-r*1.9)}C{n1(x+r*.5)} {n1(y-r)} {n1(x+r)} {n1(y-r*.4)} {n1(x+r)} {n1(y+r*.2)}A{r} {r} 0 0 1 {n1(x-r)} {n1(y+r*.2)}C{n1(x-r)} {n1(y-r*.4)} {n1(x-r*.5)} {n1(y-r)} {n1(x)} {n1(y-r*1.9)}z" fill="{c}" stroke="{LINE}" stroke-width="2.2"/>'); s.hit.append(([(x-r*.7,y-r*.7),(x+r*.7,y-r*.7),(x+r*.7,y+r*.8),(x-r*.7,y+r*.8)],nm))
def sill(x):
    s.poly([(x-150,985),(x+350,905),(x+350,1010),(x-150,1050)],PAL['oak_light'],'sill')
x=330
s.text('Cut straight across',450,92,64,'middle',PAL['heading']); s.text('Cut on a slope',1350,92,64,'middle',PAL['heading'])
sill(x); s.poly([(x,600),(x+250,600),(x+250,925),(x,963)],N,'new'); s.rect(x,170,250,430,O,'old'); vg(x,x+250,170,600,5,'#7d623f'); vg(x,x+250,600,925,5,PAL['grain'])
s.poly([(x-3,588),(x+150,592),(x+150,608),(x-3,612)],R,'wet',0)
for y in (250,370,490): drop(x-34,y)
drop(x-34,592,17,RN,'sit')
x=1230
sill(x); a=(x,690); b=(x+250,440)
s.poly([a,b,(x+250,925),(x,963)],N,'new2'); s.poly([(x,170),(x+250,170),b,a],O,'old2'); vg(x,x+250,170,430,5,'#7d623f'); vg(x,x+250,700,925,5,PAL['grain'])
for y in (250,370,490,610,730,850): drop(x-34,y,nm='run')
s.text('Outside',60,400,50); s.text('Outside',960,400,50)
s.label('Old timber',640,330,(330+190,330),'old'); s.label('New timber',640,800,(330+190,780),'new')
s.label('Water sits',30,770,(330+20,600),'wet')
s.label('Runs off',905,900,(1230-34,852),'run'); s.label('Sill',760,1000,(330+290,960),'sill')
# scarf in a beam
Y=1290; H=210
s.text('A long scarf joint in a beam',900,1190,64,'middle',PAL['heading'])
x0,x1=480,1320
s.poly([(60,Y),(x1,Y),(x1-0,Y+34),(x0,Y+H-34),(x0,Y+H),(60,Y+H)],O,'beam'); s.poly([(x1,Y),(1740,Y),(1740,Y+H),(x0,Y+H),(x0,Y+H-34),(x1,Y+34)],N,'newb')
for k in range(4): s.ln((90+30*k,Y+32+46*k),(440+[250,120,30,-30][k],Y+32+46*k),1.8,'#7d623f'); s.ln((1370-[0,60,190,330][k],Y+60+38*k),(1700-20*k,Y+60+38*k),1.8,PAL['grain'])
for px in (700,900,1100):
    py=Y+34+(H-68)*(x1-px)/(x1-x0); s.circ(px,py,24,'#c08b4e','peg',3); s.circ(px,py,11,'#c08b4e','peg',1.3)
s.label('Old oak',120,1690,(240,Y+150),'beam'); s.label('New oak',1440,1690,(1560,Y+150),'newb'); s.label('Pegs or bolts',900,1690,(900,Y+H/2+8),'peg','middle')
s.finish(out(__file__))

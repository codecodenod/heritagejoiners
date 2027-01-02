import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1470,'A pair of glazed doors in a door casing under a steel beam, with the packers, casing, hinges, stile, glazing bar, top rail, glass, handle and the top and bottom bolts labelled')
B0,B1,TOP,FL=400,1400,70,1300; O0,O1,OT=490,1310,230
PALE='#b9b5ac'; GL='#cfdde4'; DK=PAL['metal']
s.rect(B0,TOP,B1-B0,FL-TOP,PAL['brick'],'brick')
d=[]; r=0
for y in range(TOP+34,FL,34):
    d.append(f'M{B0+2} {y}H{B1-2}'); d+=[f'M{x} {y-33}V{y}' for x in range(B0+24+(r%2)*36,B1-2,72)]; r+=1
s.raw(f'<path d="{"".join(d)}" stroke="{PAL["mortar"]}" stroke-width="1.5" fill="none"/>')
s.rect(B0+34,OT-76,B1-B0-68,76,'#9a5140','beam'); s.ln((B0+34,OT-62),(B1-34,OT-62),2); s.ln((B0+34,OT-14),(B1-34,OT-14),2)
s.rect(O0,OT,O1-O0,FL-OT,BG,'gap')
# casing and packers
C=PAL['softwood']; k=24; t=34
for y in (330,680,1030,1230):
    for x in (O0,O1-k): s.rect(x,y,k,42,PAL['oak'],'packer',2)
for x in (700,1060): s.rect(x,OT,46,20,PAL['oak'],'packer',2)
s.rect(O0+k,OT+20,O1-O0-2*k,t,C,'casing'); s.rect(O0+k,OT+20+t,t,FL-OT-20-t,C,'casing'); s.rect(O1-k-t,OT+20+t,t,FL-OT-20-t,C,'casing')
# doors
x0,x1=O0+k+t+6,O1-k-t-6; y0,y1=OT+20+t+6,FL-14; w=(x1-x0-7)/2
def door(x):
    s.rect(x,y0,w,y1-y0,DK,'door'); st=40; a=y0+46; b=y1-58; n=5; bar=14; h=(b-a-bar*(n-1))/n
    for i in range(n): s.rect(x+st,a+i*(h+bar),w-2*st,h,GL,'glass',1.8)
    for i in range(n-1): s.hit.append(([(x+st,a+i*(h+bar)+h),(x+w-st,a+i*(h+bar)+h),(x+w-st,a+(i+1)*(h+bar)),(x+st,a+(i+1)*(h+bar))],'bar'))
    for i,f in ((1,.3),(3,.62)): s.ln((x+st+22,a+i*(h+bar)+h*.72),(x+st+62,a+i*(h+bar)+h*.28),2,'#f4f8fa')
    s.hit.append(([(x+st,y0),(x+w-st,y0),(x+w-st,y0+46),(x+st,y0+46)],'top rail')); return a,h,bar
a,h,bar=door(x0); door(x0+w+7)
for y in (y0+84,(y0+y1)/2-38,y1-160):
    s.rect(x0-13,y,18,76,PALE,'hinge',2); s.rect(x1-5,y,18,76,PALE,'hinge',2)
mid=x0+w+3.5; hy=(y0+y1)/2+20
for sg in (-1,1):
    s.rect(mid+sg*24-9,hy-16,18,32,PALE,'handle',2); s.rect(min(mid+sg*24,mid+sg*86),hy-6,62,12,PALE,'handle',2)
# bolts on the right-hand door
bx=mid+15
s.rect(bx+5,OT+34,8,40,PALE,'bolt1',1.8); s.rect(bx,y0+8,18,96,PALE,'bolt1',2); s.rect(bx+5,y1-20,8,44,PALE,'bolt2',1.8); s.rect(bx,y1-104,18,96,PALE,'bolt2',2)
s.rect(B0-40,FL,B1-B0+80,46,PAL['joist'],'floor'); s.rect(bx+5,FL,8,10,PALE,'bolt2',1.6)
s.label('Steel beam',30,140,(470,OT-38),'beam')
s.label('Packer',30,370,(O0+12,351),'packer')
s.label('Casing',30,560,(O0+k+17,540),'casing')
s.label('Hinge',30,790,(x0-4,(y0+y1)/2),'hinge')
s.label('Stile',30,990,(x0+22,970),'door')
s.label('Glazing bar',30,1190,(x0+110,a+4*h+3.5*bar),'bar')
s.label('Top rail',1770,200,(x1-120,y0+22),'top rail','end','l')
s.label('Top bolt',1770,420,(bx+10,y0+70),'bolt1','end','l')
s.label('Glass',1770,620,(x1-130,590),'glass','end','l')
s.label('Handle',1770,830,(mid+70,hy),'handle','end','l')
s.label('Bottom bolt',1770,1210,(bx+10,y1-60),'bolt2','end','l')
s.label('The two doors meet here',900,1435,(mid-20,y1-150),'door','middle','t')
s.finish(out(__file__))

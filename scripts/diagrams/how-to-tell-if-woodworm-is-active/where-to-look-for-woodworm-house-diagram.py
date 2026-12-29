import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1660,'A house cut open to show where woodworm is usually found')
BR=PAL['brick']; J=PAL['joist']; OAK=PAL['oak']; WAL='#f6eedd'; TILE='#9c7f6c'; WET=PAL['rain']; OLD=PAL['old_timber']
L,R=470,1330; wl=60; EA=560; F1=920; F0=1320; AX,AY=900,90
# ground and rooms
s.rect(345,1350,L-345,260,'#cdbb9c','ground',0); s.rect(R,1350,1455-R,260,'#cdbb9c','ground',0)
s.poly([(L,EA),(AX,AY+60),(R,EA)],WAL,'loft',0)
s.rect(L,EA,R-L,F1-EA,WAL,'upstairs',0); s.rect(L,F1+76,R-L,F0-F1-76,WAL,'downstairs',0); s.rect(L,F0,R-L,240,'#e3d5bb','void',0)
s.rect(L,1560,R-L,50,PAL['concrete'],'concrete')
# rafters and tiles
def band(a,b,o1,o2,c,n):
    dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy); nx,ny=-dy/l,dx/l
    s.poly([(a[0]+nx*o1,a[1]+ny*o1),(b[0]+nx*o1,b[1]+ny*o1),(b[0]+nx*o2,b[1]+ny*o2),(a[0]+nx*o2,a[1]+ny*o2)],c,n)
E1,E2=(400,610),(1400,610); A=(AX,AY)
band(E1,A,0,46,J,'rafter'); band(A,E2,0,46,J,'rafter'); band(E1,A,-22,0,TILE,'tiles'); band(A,E2,-22,0,TILE,'tiles')
s.poly([(AX-22,AY-26),(AX+22,AY-26),(AX+22,AY+74),(AX-22,AY+74)],OAK,'ridge')
for px,py in ((640,428),(1112,428)): s.rect(px,py,48,66,OAK,'purlin')
# ceiling joist with loft hatch, first floor and ground floor
s.rect(L,EA-6,R-L,38,J,'ceiling joist'); s.rect(1010,EA-8,130,42,'#fffaf0','hatch')
# walls
for x in (L-wl,R):
    s.rect(x,EA+34,wl,1610-EA-34,BR,'wall')
    for i in range(1,25):
        y=EA+34+i*41
        if y<1610: s.ln((x,y),(x+wl,y),1.6,PAL['mortar'])
s.rect(AX-14,EA+32,28,F1-EA-32,PAL['plaster'],'partition')
def floor(y,n,nb):
    s.rect(L,y,R-L,22,OAK,nb)
    for x in range(L+86,R,86): s.ln((x,y),(x,y+22),1.8,'#8f6231')
    s.rect(L-34,y+22,R-L+68,54,J,n,2.8)
    for k in (12,30,42): s.ln((L-20,y+22+k),(R+20,y+22+k),1.4,PAL['grain'])
floor(F1,'joist1','boards1'); floor(F0,'joist0','boards0')
for x in (L-8,AX-40,R-62):                                   # sleeper walls and wall plates
    s.rect(x+4,F0+100,62,140,BR,'sleeper'); s.rect(x-6,F0+76,82,24,PAL['wall_plate'],'plate')
# upstairs: bed and bathroom
s.rect(540,825,250,44,'#fffaf0','bed'); s.rect(540,869,250,26,OLD,'bed'); s.rect(520,770,24,150,OLD,'bed'); s.rect(786,810,20,110,OLD,'bed')
s.poly([(985,800),(1290,800),(1268,900),(1010,900)],'#fffdf7','bath',2.8); s.rect(972,786,330,20,'#fffdf7','bath'); s.rect(1030,900,18,20,PAL['metal'],'bath',0); s.rect(1230,900,18,20,PAL['metal'],'bath',0)
s.ln((1262,786),(1262,720),9,PAL['metal']); s.ln((1262,720),(1222,720),9,PAL['metal'])
s.raw(f'<path d="M940 {F1+3}Q1010 {F1-16} 1080 {F1+3}z" fill="{WET}"/>')
for x,y in ((985,F1+100),(1010,F1+130),(972,F1+150)): s.raw(f'<path d="M{x} {y}q-13 22 0 30q13 -8 0 -30z" fill="{WET}" stroke="{LINE}" stroke-width="1.5"/>')
# downstairs: stairs with cupboard under, old chest and chair
n=8; sx,ex=860,1290; top,bot=F1+76,F0
pts=[(sx,bot)]
for i in range(n): pts+=[(sx+(ex-sx)*i/n,bot-(bot-top)*(i+1)/n),(sx+(ex-sx)*(i+1)/n,bot-(bot-top)*(i+1)/n)]
s.poly([(sx+70,bot),(ex+40,top+36),(ex+40,bot)],'#efe0c2','cupboard'); s.poly(pts+[(ex+40,top),(ex+40,top+44),(sx+60,bot)],OAK,'stairs',2.8)
s.rect(1150,1180,130,140,OAK,'door'); s.circ(1168,1254,8,PAL['metal'],'door',1.5)
s.rect(520,1190,230,112,OLD,'chest',2.8); s.rect(508,1174,254,18,OLD,'chest'); s.ln((520,1246),(750,1246),2.4); s.circ(592,1219,7,PAL['metal'],'chest',1); s.circ(680,1219,7,PAL['metal'],'chest',1); s.circ(592,1274,7,PAL['metal'],'chest',1); s.circ(680,1274,7,PAL['metal'],'chest',1)
s.rect(526,1302,18,18,OLD,'chest'); s.rect(726,1302,18,18,OLD,'chest')
# loft: stored chair and basket
s.rect(770,EA-86,16,80,OLD,'chair'); s.rect(850,EA-58,16,52,OLD,'chair'); s.rect(770,EA-60,96,14,OLD,'chair'); s.rect(770,EA-150,14,92,OLD,'chair'); s.rect(770,EA-150,80,14,OLD,'chair'); s.rect(770,EA-116,74,10,OLD,'chair'); s.rect(838,EA-150,12,92,OLD,'chair')
s.poly([(905,EA-84),(1000,EA-84),(986,EA-6),(919,EA-6)],'#d9b98a','basket')
for i in range(1,4): s.ln((907+i*3,EA-84+i*20),(998-i*3,EA-84+i*20),2)
for i in range(1,5): s.ln((905+i*19,EA-84),(919+i*13.4,EA-6),1.6)
# damp getting in at the eaves and through the wall
for x,y in ((392,960),(374,1010),(392,1060)): s.raw(f'<path d="M{x} {y}q-14 24 0 33q14 -9 0 -33z" fill="{WET}" stroke="{LINE}" stroke-width="1.5"/>')
# labels
a='end'
s.label('Roof timbers',400,230,(716,314),'rafter',a); s.label('Purlins',330,380,(662,462),'purlin',a)
s.label('Joist ends',330,900,(L-14,F1+48),'joist1',a)
s.label('Old furniture',395,1130,(530,1220),'chest',a); s.label('Floorboards',360,1290,(L+30,F0+12),'boards0',a)
s.label('Wall plate',330,1560,(L+20,F0+88),'plate',a)
s.label('Wicker baskets',1290,170,(952,EA-50),'basket'); s.label('Loft hatch',1450,350,(1110,EA+14),'hatch')
s.label('Under baths',1440,870,(1290,F1+11),'boards1'); s.label('Stairs',1470,1050,(1262,top+20),'stairs')
s.label('Cupboard',1470,1210,(1306,1230),'cupboard'); s.label('Floor joists',1470,1440,(1200,F0+48),'joist0')
s.finish(out(__file__))

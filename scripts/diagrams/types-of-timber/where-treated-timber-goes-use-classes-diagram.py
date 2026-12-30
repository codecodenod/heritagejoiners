import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1710,'A house, a deck and a fence cut through, coloured to show which timber is under cover, which is outdoors off the ground and which is in the ground')
U2,U3,U4=PAL['zone_other'],PAL['rain'],PAL['zone_ok']; BR,CO=PAL['brick'],PAL['concrete']; GY=1160
s.poly([(0,GY),(1800,GY),(1800,1360),(0,1360)],'#d8c6a2','ground',0); s.ln((0,GY),(1800,GY),4)
# house walls, footings, roof
for x in (150,800): s.rect(x-20,1270,110,60,CO,'foot',2.6); s.rect(x,560,70,710,BR,'wall',2.6)
for x in (150,800):
    for k in range(1,18): s.ln((x+2,560+k*39.4),(x+68,560+k*39.4),2,PAL['mortar'])
ridge=(510,215)
def raf(g):
    f=lambda x,y:(510+g*x,y); s.poly([f(0,215),f(0,280),f(372,590),f(420,590),f(420,562)],U2,'rafter',2.8)
raf(-1); raf(1); s.rect(494,196,32,100,U2,'ridge',2.6)
for g in (-1,1):
    for k in range(6):
        t=.1+k*.165; x,y=510+g*420*t,215+347*t; n=(g*.637,-.771); d=(g*.771,.637); a=22
        s.poly([(x+n[0]*2-d[0]*a,y+n[1]*2-d[1]*a),(x+n[0]*2+d[0]*a,y+n[1]*2+d[1]*a),(x+n[0]*24+d[0]*a,y+n[1]*24+d[1]*a),(x+n[0]*24-d[0]*a,y+n[1]*24-d[1]*a)],U2,'batten',2.4)
s.rect(76,556,18,84,U3,'fascia',2.6); s.rect(926,556,18,84,U3,'fascia',2.6)
s.rect(150,560,720,40,U2,'ceiling',2.6)
# ground floor: boards on joists, a stud wall on a sole plate
s.rect(220,1000,580,22,PAL['softwood'],'floor',2.4)
for k in range(6): s.rect(238+k*104,1022,34,96,U2,'joist',2.6)
s.rect(516,966,204,34,U2,'sole',2.6)
for x in (520,602,684): s.rect(x,600,32,366,PAL['softwood'],'stud',2.4)
# cladding on the outside wall
s.rect(870,660,16,380,U3,'cbatten',2.2)
for k in range(5): s.poly([(886,660+k*76),(900,660+k*76),(916,742+k*76),(886,742+k*76)],U3,'clad',2.6)
# deck
for x in (1040,1330): s.rect(x-28,1250,96,70,CO,'pad',2.4); s.rect(x,1052,40,250,U4,'dpost',2.6)
s.rect(985,1000,440,58,U4,'djoist',2.8)
for k in range(6): s.rect(985+k*74,972,66,28,U3,'dboard',2.6)
# fence, seen from the end
s.rect(1556,1100,140,220,CO,'fpad',2.4); s.rect(1600,600,52,700,U4,'fpost',2.8)
for y in (680,860,1040): s.rect(1560,y,40,56,U3,'rail',2.6)
s.rect(1534,620,26,500,U3,'fboard',2.6)
s.label('Battens',60,150,(510-420*.265-.637*13,215+347*.265-.771*13),'batten'); s.label('Rafter',800,190,(660,372),'rafter')
s.label('Fascia',1010,520,(935,600),'fascia'); s.label('Cladding',1030,720,(897,770),'clad')
s.label('Sole plate',232,925,(545,984),'sole',frm='b'); s.label('Floor joist',300,1262,(463,1080),'joist')
s.label('Deck boards',1010,890,(1092,986),'dboard'); s.label('Deck joist',1105,1222,(1205,1035),'djoist')
s.label('Fence boards',1290,500,(1547,660),'fboard'); s.label('Fence post',1450,1412,(1626,1270),'fpost')
for i,(c,a,b) in enumerate(((PAL['softwood'],'Use Class 1','indoors and dry'),(U2,'Use Class 2','under cover, may get damp'),(U3,'Use Class 3','outdoors, off the ground'),(U4,'Use Class 4','in the ground, or holding things up'))):
    y=1462+i*70; s.rect(250,y-42,56,50,c,'key',2.6); s.text(a,335,y,54); s.text(b,680,y,54)
s.finish(out(__file__))

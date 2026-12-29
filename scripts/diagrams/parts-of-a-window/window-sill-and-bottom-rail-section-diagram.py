import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
SASH=PAL['oak']; SILL='#c98f58'; BEAD=PAL['painted']; ST='#d8d0bf'; GL='#c3d8de'
s=Svg(1800,1640,'Slice through the bottom of a timber window, showing the sill, drip groove, bottom rail and window board')
P=lambda *q:[(x,y) for x,y in q]
# wall below, stone sill on top of the outer brick
s.rect(520,1290,470,190,PAL['brick'],'brick',2.8); s.ln((520,1385),(990,1385),2.4,PAL['mortar']); s.ln((750,1290),(750,1385),2.4,PAL['mortar'])
s.rect(1040,1090,190,390,PAL['brick'],'inner brick',2.8); [s.ln((1040,y),(1230,y),2.4,PAL['mortar']) for y in (1185,1280,1375)]
s.rect(1230,935,44,545,PAL['plaster'],'plaster',2.8)
s.poly(P((330,1178),(690,1112),(690,1092),(1040,1092),(1040,1290),(450,1290),(450,1268),(412,1268),(412,1290),(330,1290)),ST,'stone sill',2.8)
# timber sill: slopes to the outside, groove under the nose
s.poly(P((540,1012),(1000,905),(1000,880),(1150,880),(1150,935),(1230,935),(1230,1090),(646,1090),(646,1062),(608,1062),(608,1090),(540,1090)),SILL,'timber sill',2.8)
for a,b,c in ((700,1010,1190),(640,1040,1180),(860,1068,1200)): s.ln((a,b),(c,b+3),1.6,'#a87443')
# glass, then the bottom rail with its rebate, putty outside
s.poly(P((886,330),(894,316),(904,334),(904,618),(886,618)),GL,'glass',2.6)
s.poly(P((800,620),(904,620),(904,575),(950,575),(962,590),(990,600),(990,900),(800,944)),SASH,'bottom rail',2.8)
for x in (840,890,945): s.ln((x,650),(x+3,890),1.6,'#b98a4f')
s.poly(P((800,619),(886,619),(886,505)),BEAD,'putty',2.6)
# staff bead and window board inside
s.poly(P((1002,880),(1002,800),(1044,800),(1056,812),(1056,880)),BEAD,'staff bead',2.8)
s.poly(P((1100,880),(1590,880),(1606,896),(1606,918),(1590,934),(1150,934),(1150,906),(1100,906)),PAL['oak_light'],'window board',2.8)
# rain
for x,y in ((300,430),(420,570),(260,720),(520,450),(560,660),(400,840),(660,560),(690,380)): s.ln((x,y),(x+26,y+62),5,PAL['rain'])
s.raw(f'<path d="M548 1104l-4 34M545 1158l-2 22" stroke="{PAL["rain"]}" stroke-width="7" stroke-linecap="round" fill="none"/>')
s.text('Outside',230,250,66,'start',PAL['heading']); s.text('Inside',1310,250,66,'start',PAL['heading'])
s.label('Glass',1200,420,(895,420),'glass')
s.label('Putty',560,330,(862,590),'putty')
s.label('Bottom rail',1200,580,(960,720),'bottom rail')
s.label('Staff bead',1200,740,(1030,836),'staff bead')
s.label('Window board',1370,1060,(1450,906),'window board')
s.label('Plaster',1400,1240,(1252,1160),'plaster')
s.label('Timber sill',60,960,(596,1040),'timber sill')
s.label('Drip groove',60,1090,(627,1076),None)
s.label('Stone sill',60,1430,(480,1210),'stone sill')
s.label('Brick',620,1580,(640,1430),'brick')
s.finish(out(__file__))

import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
OAK='#dcae74'; SILL='#c98f58'; MET='#8d9296'; ST='#d3cdc0'
s=Svg(1800,1500,'Section through the bottom of an external door, showing the sill, weather bar and weatherboard')
P=lambda *q:[(x,y) for x,y in q]
s.poly(P((230,1190),(620,1190),(620,1330),(230,1330)),ST,'step',2.8)          # step
s.poly(P((620,1130),(1230,1130),(1230,1330),(620,1330)),'#c9a48c','brick',2.8)
s.poly(P((1230,1010),(1640,1010),(1640,1060),(1230,1060)),'#e6cf9f','floor',2.8); s.rect(1230,1060,410,270,'#e4dccb','sub',2.8)
# sill: sloping outside, level under the door
s.poly(P((520,1090),(850,1010),(1230,1010),(1230,1130),(600,1130),(600,1116),(576,1116),(576,1130),(520,1130)),SILL,'sill',2.8)
for q in ((640,1100,1200),(700,1070,1190),(860,1040,1200)): s.ln((q[0],q[1]),(q[2],q[1]+3),1.6,'#a87443')
# weather bar
s.rect(940,948,16,108,MET,'bar',2.4)
# bottom rail of the door, rebated over the bar
s.poly(P((880,300),(1110,300),(1110,992),(968,992),(968,930),(880,930)),OAK,'rail',2.8)
s.ln((880,300),(960,280),2.8); s.ln((960,280),(1030,318),2.8); s.ln((1030,318),(1110,300),2.8)
for x in (930,985,1045): s.ln((x,350),(x+4,890),1.6,'#b98a4f')
s.rect(956,952,12,34,'#2f2c28','seal',0)
# weatherboard
s.poly(P((880,700),(820,730),(700,850),(690,872),(690,905),(716,905),(716,889),(744,889),(744,905),(880,905)),'#e9c58c','weatherboard',2.8)
# rain
for x,y in ((330,420),(420,560),(300,700),(520,430),(560,640),(430,830),(640,520)): s.ln((x,y),(x+26,y+62),5,'#8fb0c4')
s.raw('<path d="M690 935l-4 40M690 1000l-2 34" stroke="#8fb0c4" stroke-width="7" stroke-linecap="round" fill="none"/>')
def head(t,x,y): s.raw(f'<path d="{tpath(t,x,y,66)}" fill="#7e5630"/>')
head('Outside',230,240); head('Inside',1310,240)
s.label('Bottom rail',1310,520,(1060,560),'rail')
s.label('Seal',1310,760,(962,968),'seal')
s.label('Weatherboard',60,1010,(800,800),'weatherboard')
s.label('Drip groove',60,1130,(730,897),None)
s.label('Sill',820,1440,(800,1075),'sill')
s.label('Weather bar',1100,1440,(948,1030),'bar')
s.label('Step',300,1440,(380,1260),'step')
s.label('Floor',1480,900,(1540,1035),'floor')
s.finish(out(__file__))

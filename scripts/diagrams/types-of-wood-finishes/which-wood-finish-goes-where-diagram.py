import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1440,'A house with one side cut away, showing which finish suits the windows, front door, gate, handrail, stairs, floor, skirting, worktop and an old table')
OAK=PAL['oak']; RED='#a2583a'; G=1230; F1=790; GF=G-30; XL,XM,XR=440,740,1350
s.rect(0,G,1800,64,PAL['underlay'],'ground',0); s.ln((0,G),(1800,G))
s.poly([(XL-44,370),((XL+XR)/2,70),(XR+44,370)],'#8d7a68','roof')
s.rect(XL,370,XM-XL,G-370,PAL['brick'],'brick')
d=[]; r=0
for y in range(400,G,30):
    d.append(f'M{XL+2} {y}H{XM-2}'); d+=[f'M{x} {max(y-30,372)}V{y}' for x in range(XL+20+(r%2)*32,XM-2,64)]; r+=1
s.raw(f'<path d="{"".join(d)}" stroke="{PAL["mortar"]}" stroke-width="1.4" fill="none"/>')
s.rect(XM,370,XR-XM,G-370,PAL['plaster'],'room'); s.rect(XR-30,370,30,G-370,PAL['brick'],'wall'); s.rect(XM,370,XR-XM-30,22,PAL['plasterboard'],'ceiling')
# front window and door
s.rect(490,440,200,230,PAL['painted'],'window')
for y in (460,560):
    s.rect(510,y,160,92,'#cfdde4','glass'); s.ln((590,y),(590,y+92))
s.rect(474,670,232,22,PAL['painted'],'window')
s.rect(490,810,200,G-810,RED,'frame'); s.rect(508,828,164,G-848,shade(RED,1.15),'door')
for y,h in ((850,110),(980,84),(1084,96)):
    for x in (524,598): s.rect(x,y,58,h,shade(RED,.95),'door',2)
s.circ(662,1034,8,PAL['metal']); s.rect(470,G-20,240,20,PAL['concrete'],'step')
# first floor, skirting and table
s.rect(1078,F1,XR-30-1078,34,PAL['joist'],'boards'); s.rect(1078,F1-30,XR-30-1078,30,PAL['painted'],'skirting')
T='#8a5a34'; s.rect(1138,640,160,18,T,'table'); s.rect(1150,658,136,34,'#9b683e','table'); s.rect(1154,692,14,98,T,'table'); s.rect(1268,692,14,98,T,'table'); s.circ(1218,675,6,PAL['metal'],'knob')
# stairs, with a sloping handrail
n=9; sx=(1078-778)/n; sy=(GF-F1)/n
pts=[(778,GF)]
for i in range(n): pts+=[(778+i*sx,GF-(i+1)*sy),(778+(i+1)*sx,GF-(i+1)*sy)]
s.poly(pts+[(1078,F1+78),(836,GF)],shade(OAK,1.06),'stairs')
hr=lambda x: GF-150-(x-778)*sy/sx
for i in range(n):
    s.ln((778+i*sx-4,GF-(i+1)*sy),(778+(i+1)*sx,GF-(i+1)*sy),7,shade(OAK,.72))
    if i: s.rect(778+i*sx+12,hr(778+i*sx+15),6,GF-(i+1)*sy-hr(778+i*sx+15),PAL['metal'],'spindle',1)
s.poly([(778,hr(778)+10),(1082,hr(1082)+10),(1082,hr(1082)-16),(778,hr(778)-16)],OAK,'handrail')
s.rect(764,GF-190,24,190,OAK,'newel'); s.rect(1072,F1-190,24,190,OAK,'newel')
# ground floor, kitchen unit and worktop
s.rect(XM,GF,XR-30-XM,30,OAK,'floor')
for x in range(XM+66,XR-30,74): s.ln((x,GF),(x,G),1.8)
s.rect(1120,1024,200,GF-1024,PAL['painted'],'unit'); s.ln((1220,1050),(1220,GF-14)); s.circ(1204,1110,6,PAL['metal'],'knob'); s.circ(1236,1110,6,PAL['metal'],'knob'); s.rect(1104,998,216,27,shade(OAK,.9),'worktop')
# gate
for x in (200,386): s.rect(x,950,28,G-950,PAL['old_timber'],'post')
for i in range(6): s.rect(230+i*26,1000,24,G-1020,'#b98a5e','gate',2)
for y in (1040,1150): s.rect(230,y,155,24,'#a2774c','gate',2)
def L(part,fin,x,y,p,name,a='start',frm=None):
    s.label(part,x,y,p,name,a,frm); s.text(fin,x,y+60,50,a,LEAD)
L('Windows','paint or stain',30,540,(500,535),'window')
L('Front door','paint or stain',30,850,(515,845),'door')
L('Garden gate','woodstain',165,1355,(308,1100),'gate',frm='t')
L('Handrail','hard wax oil',1770,470,(1040,hr(1040)),'handrail','end','l')
L('Old table','wax or polish',1770,630,(1288,650),'table','end','l')
L('Skirting','paint',1770,790,(1300,774),'skirting','end','l')
L('Stairs','hard wax oil',1770,930,(990,930),'stairs','end','l')
L('Worktop','oil',1770,1080,(1300,1011),'worktop','end','l')
L('Floor','hard wax oil or lacquer',1770,1355,(1180,1215),'floor','end','l')
s.finish(out(__file__))

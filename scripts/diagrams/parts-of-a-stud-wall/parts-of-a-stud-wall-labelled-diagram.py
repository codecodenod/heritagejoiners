import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1640,'A timber stud wall opened up in layers, from the bare frame on the left to the finished wall on the right, with a doorway in it')
s.cam(-25,13,372,(340,1320))
L=3.35; H=2.4; T=.095; B=.0125; W=.045               # length, height, stud depth, board, stud thickness
DL,DR,DH=.52,1.36,2.06; t=.032                       # doorway and lining
SW=PAL['new_timber']; PB=PAL['plasterboard']; WOOL='#e3cb7c'
# floor: joists showing at the front, boards behind
Y=-.80; YB=-.42; low=-.21
s.face([V(0,YB,low),V(L,YB,low),V(L,YB,0),V(0,YB,0)],'#cdbb9c','void',0)
for x in (3.25,2.85,2.45,2.05,1.65,1.25,.85,.45,.05): s.box((x,Y,low),(x+W,YB+.02,-.022),PAL['joist'],'joist')
s.box((0,YB,-.022),(L,.55,0),PAL['deck'],'boards')
for y in (-.28,-.14,0,.14,.28,.42): s.ln(s.pr(V(0,y,0)),s.pr(V(L,y,0)),1.8,'#a98a63')
# far board
def back(a,b,c,e): s.face([V(a,T,c),V(b,T,c),V(b,T,e),V(a,T,e)],PB,'far board',0)
back(0,DL,0,H); back(DR,L,0,H); back(DL,DR,DH,H)
# frame, drawn from right to left
s.box((DR+W,0,0),(L,T,W),SW,'sole plate')
studs=[L-W,2.955,2.555,2.155,1.755,DR+W]
s.box((studs[0],0,W),(L,T,H-W),SW,'stud')
def wool(a,b,z0,z1):
    s.face([V(a,.02,z0),V(b,.02,z0),V(b,.02,z1),V(a,.02,z1)],WOOL,'insulation',1.6)
    z=z0+.05
    while z<z1-.03:
        pts=[s.pr(V(a+.025+(b-a-.05)*k/8,.02,z+.018*math.sin(k*2.1+z*37))) for k in range(9)]
        s.raw('<path d="M'+'L'.join(f'{n1(p)} {n1(q)}' for p,q in pts)+'" stroke="#b99d49" stroke-width="1.8" fill="none" stroke-linejoin="round"/>'); z+=.075
for i,(r,l) in enumerate(zip(studs,studs[1:])):
    if i in (2,3):                                    # insulated bays
        zz=[W,.80,.80+W,1.60,1.60+W,H-W]
        for a,b in ((0,1),(2,3),(4,5)): wool(l+W,r,zz[a],zz[b])
    for z in (.80,1.60): s.box((l+W,0,z),(r,T,z+W),SW,'noggin')
    s.box((l,0,W),(l+W,T,H-W),SW,'stud')
s.box((DR,0,0),(DR+W,T,H-W),SW,'door stud')
# lining
s.box((DR-t,-B-.003,0),(DR,T+B,DH-t),PAL['softwood'],'lining')
s.box((DL,-B-.003,DH-t),(DR,T+B,DH),PAL['softwood'],'lining')
s.box((DL,-B-.003,0),(DL+t,T+B,DH-t),PAL['softwood'],'lining')
s.box((DL,0,DH),(DR,T,DH+W),SW,'door head')
s.box((.92,0,DH+W),(.92+W,T,H-W),SW,'short stud')
s.box((DL-W,0,0),(DL,T,H-W),SW,'door stud')
s.box((0,0,0),(DL-W,T,W),SW,'sole plate')
s.box((DL-2*W,0,W),(DL-W,T,H-W),SW,'second stud')
for z in (.80,1.60): s.box((W,0,z),(DL-2*W,T,z+W),SW,'noggin')
s.box((0,0,W),(W,T,H-W),SW,'stud')
s.box((0,0,H-W),(L,T,H),SW,'head plate')
# ceiling joists sitting over the head plate
for x in (3.25,2.85,2.45,2.05,1.65,1.25,.85,.45,.05): s.box((x,0,H),(x+W,.42,H+.15),PAL['joist'],'ceiling joist')
# near side: board, then skim, then skirting
b0=2.1775; k0=2.80; g0=2.98
s.box((b0,-B,.01),(L,0,H),PB,'plasterboard')
for z in np.arange(.15,2.35,.30):
    for x in (b0+.02,2.5775): s.circ(*s.pr(V(x,-B,z)),3,'#8c857a','plasterboard',0)
s.box((k0,-B-.004,.01),(L,-B,H),PAL['plaster'],'skim')
s.box((g0,-B-.024,0),(L,-B-.004,.17),PAL['painted'],'skirting')
f=lambda x,z,y=0: s.pr(V(x,y,z))
s.label('Ceiling joist',30,190,f(.472,H+.08),'ceiling joist')
s.label('Head plate',30,350,f(.25,H-W/2),'head plate')
s.label('Short stud',480,80,f(.942,2.2),'short stud')
s.label('Door head',790,80,f(1.2,DH+W/2),'door head')
s.label('Insulation',1096,80,f(2.02,2.0,.02),'insulation')
s.label('Plasterboard',1424,80,f(2.70,2.25,-B),'plasterboard')
s.label('Skim',1610,760,f(3.1,1.45,-B-.004),'skim')
s.label('Stud',30,600,f(.022,1.80),'stud')
s.label('Noggin',30,790,f(.25,1.622),'noggin')
s.label('Door stud',30,1000,f(DL-W/2,1.15),'door stud')
s.label('Sole plate',30,1200,f(.25,.022),'sole plate')
s.label('Floor joist',60,1590,f(.072,-.12,Y),'joist')
s.label('Door lining',460,1590,f(DR-t,.40,.05),'lining')
s.label('Floorboards',860,1590,f(1.72,0,-.2),'boards')
s.label('Skirting',1300,1590,f(3.12,.09,-B-.024),'skirting')
s.finish(out(__file__))

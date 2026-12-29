import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1290,'Six kinds of gate ironmongery: T hinge, hook and band hinge, ring latch, auto latch, padlock bolt and drop bolt')
BO=PAL['oak']; PO=PAL['joist']; MET=PAL['metal']; LT='#7d776b'; HO=PAL['oak_light']
def panel(i,j,t): x,y=40+i*600,40+j*620; s.text(t,x,y+55,60,'start',PAL['heading']); return x,y+95
def timber(x,y,left=True,split=130):       # the post on one side and the gate on the other
    if left: s.rect(x,y,split,440,PO,'post'); g=x+split+16; gw=520-split-16
    else: s.rect(x+520-split,y,split,440,PO,'post'); g=x; gw=520-split-16
    n=round(gw/92)
    for k in range(n): s.rect(g+k*gw/n,y,gw/n,440,BO,'board',2)
    return g,gw
def scr(*p):
    for x,y in p: s.circ(x,y,6.5,'#b9b4a8','screw',1.4)
def ledge(g,gw,y,h=104): s.rect(g+8,y,gw-16,h,HO,'ledge')
# T hinge
x,y=panel(0,0,'T hinge'); g,gw=timber(x,y); ledge(g,gw,y+168); c=y+220
s.rect(x+52,c-105,64,210,MET,'plate'); s.rect(x+112,c-62,30,124,LT,'knuckle')
s.poly([(x+140,c-42),(x+458,c-14),(x+478,c),(x+458,c+14),(x+140,c+42)],MET,'strap'); scr((x+84,c-76),(x+84,c),(x+84,c+76),(x+190,c),(x+270,c),(x+350,c),(x+430,c))
# hook and band
x,y=panel(1,0,'Hook and band'); g,gw=timber(x,y); ledge(g,gw,y+168); c=y+220
s.rect(x+20,c-78,92,156,MET,'hook plate'); s.rect(x+100,c+22,44,26,LT,'hook'); s.rect(x+118,c-74,22,100,LT,'pin')
s.poly([(x+108,c-30),(x+452,c-30),(x+478,c-14),(x+478,c+4),(x+452,c+20),(x+108,c+20)],MET,'band'); s.rect(x+108,c-38,42,66,MET,'eye')
s.rect(x+119,c-74,20,38,LT,'pin'); scr((x+44,c-50),(x+88,c-50),(x+44,c+50),(x+88,c+50),(x+200,c-5),(x+320,c-5),(x+440,c-5)); s.circ(x+260,c-5,13,'#b9b4a8','bolt head',2)
# ring latch
x,y=panel(2,0,'Ring latch'); g,gw=timber(x,y,False); ledge(g,gw,y+168); c=y+220
s.rect(g+150,c-58,116,116,MET,'plate'); s.raw(f'<circle cx="{g+208}" cy="{c+22}" r="46" fill="none" stroke="{LINE}" stroke-width="19"/><circle cx="{g+208}" cy="{c+22}" r="46" fill="none" stroke="{LT}" stroke-width="14"/>'); s.circ(g+208,c-22,15,LT,'spindle')
s.rect(g+262,c-34,178,24,LT,'bar'); s.rect(g+318,c-62,24,84,MET,'guard'); s.poly([(x+410,c-70),(x+440,c-46),(x+440,c+34),(x+410,c+34),(x+410,c-8),(x+424,c-8),(x+424,c-36),(x+410,c-36)],MET,'catch'); s.rect(x+438,c-78,46,122,MET,'catch plate'); scr((x+461,c-54),(x+461,c+20),(g+170,c+42),(g+247,c+42),(g+170,c-42),(g+247,c-42))
# auto latch
x,y=panel(0,1,'Auto latch'); g,gw=timber(x,y,False); ledge(g,gw,y+168); c=y+220
s.rect(x+410,c-46,86,92,MET,'striker plate'); s.rect(g+286,c-11,150,22,LT,'striker')
s.poly([(g+130,c-66),(g+300,c-66),(g+300,c-14),(g+322,c-14),(g+322,c+58),(g+130,c+58)],MET,'latch body'); s.poly([(g+226,c-46),(g+282,c-46),(g+296,c-14),(g+296,c+18),(g+262,c+18),(g+262,c-12),(g+226,c-20)],LT,'latch arm'); s.circ(g+242,c-32,9,'#b9b4a8','pivot',1.6); s.circ(g+236,c+34,14,BG,'padlock hole',2)
scr((g+154,c-42),(g+154,c+34),(x+474,c-26),(x+474,c+26))
# padlock bolt
x,y=panel(1,1,'Padlock bolt'); g,gw=timber(x,y,False); ledge(g,gw,y+168); c=y+220
s.rect(g+96,c-44,264,88,MET,'bolt plate'); s.rect(g+110,c-15,340,30,LT,'bolt bar')
for a in (g+130,g+300,x+424): s.rect(a,c-38,34,76,MET,'staple')
s.rect(g+212,c+12,26,56,LT,'hasp'); s.circ(g+225,c+54,9,BG,'padlock hole',2); scr((g+112,c-30),(g+344,c-30),(g+112,c+30),(g+344,c+30))
# drop bolt
x,y=panel(2,1,'Drop bolt')
for k in range(6): s.rect(x+k*520/6,y,520/6,330,BO,'board',2)
s.rect(x+8,y+210,504,84,HO,'ledge'); s.rect(x,y+356,520,84,PAL['concrete'],'ground'); c=x+260
s.rect(c-44,y+40,88,262,MET,'bolt plate'); s.rect(c-15,y+22,30,378,LT,'bolt bar')
for a in (y+66,y+244): s.rect(c-38,a,76,32,MET,'staple')
s.poly([(c-13,y+30),(c+13,y+30),(c+84,y+30),(c+84,y+54),(c-13,y+54)],LT,'handle'); s.rect(c-34,y+356,68,18,MET,'socket'); s.rect(c-15,y+340,30,60,LT,'bolt bar'); scr((c-32,y+112),(c+32,y+112),(c-32,y+222),(c+32,y+222))
s.finish(out(__file__))

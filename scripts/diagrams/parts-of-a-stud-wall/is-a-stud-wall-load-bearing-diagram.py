import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1330,'Two houses cut through: in one the floor joists meet on top of the internal wall and there is a wall above it, in the other the joists run alongside the wall and nothing sits on it')
BR=PAL['brick']; SW=PAL['new_timber']; JO=PAL['joist']; PB=PAL['plasterboard']
G=1130; F=690; C=250                        # ground floor, first floor and upstairs ceiling levels
def stud(x,y0,y1,n):
    s.rect(x-34,y0,12,y1-y0,PB,n); s.rect(x+22,y0,12,y1-y0,PB,n); s.rect(x-22,y0,44,y1-y0,SW,n)
    s.rect(x-22,y0,44,20,SW,n); s.rect(x-22,y1-20,44,20,SW,n)
def house(ox,h):
    s.text(h,ox,100,66,'start',PAL['heading'])
    for x in (ox,ox+760): s.rect(x,C-40,60,G+60-C+40,BR,'brick')
    s.rect(ox+60,G,700,60,PAL['concrete'],'floor')
def boards(ox): s.rect(ox+60,F-22,700,22,PAL['deck'],'deck')
def ceil(ox,y): s.rect(ox+60,y,700,14,PB,'ceiling')
# left: joists meet on the wall, wall above
a=50; house(a,'Often holding weight'); m=a+410
s.rect(m-40,F,380+10,66,JO,'joist'); s.rect(a+40,F,m+40-a-40,66,shade(JO,.93),'joist left')
boards(a); ceil(a,F+66); stud(m,F+66,G,'wall'); stud(m,C,F-22,'wall above')
# right: joists run alongside, nothing above
b=930; house(b,'Often just a divider'); n=b+410
for x in range(b+84,b+750,104): 
    s.rect(x,F,34,66,JO,'joist'); s.ln((x+3,F+3),(x+31,F+63),1.6,PAL['grain']); s.ln((x+31,F+3),(x+3,F+63),1.6,PAL['grain'])
boards(b); ceil(b,F+66); stud(n,F+80,G,'wall')
s.label('Wall above',a+72,400,(m,480),'wall above')
s.label('Joists meet',a+76,930,(m-50,F+34),'joist left',size=52); s.text('on the wall',a+76,990,52)
s.label('No wall above',b+110,480,(n,F-11),'deck')
s.label('Joists run',b+76,930,(b+84+104+17,F+34),'joist',size=52); s.text('alongside',b+76,990,52)
s.text('Clues only. Have it checked before you cut anything.',900,1290,56,'middle')
s.finish(out(__file__))

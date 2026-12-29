import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1560,'Looking down on a stud wall, with plasterboard joints landing on the studs at 400mm and 600mm centres, and missing the stud when the frame is set out wrong')
k=.64; X0=130; SW=PAL['new_timber']; PB=PAL['plasterboard']; RED=PAL['trouble']
X=lambda mm: X0+mm*k
def stud(c,y):
    a=X(c)-15; s.rect(a,y,30,78,SW,'stud'); s.ln((a+3,y+3),(a+27,y+75),1.6,PAL['grain']); s.ln((a+27,y+3),(a+3,y+75),1.6,PAL['grain'])
def dim(a,b,y,t,up=True):
    s.ln((X(a),y),(X(b),y),3); s.ln((X(a),y-16),(X(a),y+16),3); s.ln((X(b),y-16),(X(b),y+16),3)
    s.text(t,(X(a)+X(b))/2,y-22 if up else y+62,50,'middle')
def row(y,head,centres,bad=False):
    s.text(head,X0-15,y,64,'start',PAL['heading'])
    w=y+185                                         # top of the far board
    dim(0,1200,w-32,'1200mm board'); dim(1200,2400,w-32,'1200mm board' if y<100 else '')
    s.rect(X(0),w,X(2400)-X(0),20,PB,'far board')
    for c in centres: stud(c,w+20)
    s.rect(X(0),w+98,X(1200)-X(0)-2,22,PB,'board'); s.rect(X(1200)+2,w+98,X(2400)-X(1200)-2,22,PB,'board')
    s.rect(X(1200)-2,w-1,4,22,LINE,'joint far',0)
    return w
E=2400-23
w=row(90,'Studs at 400mm centres',(23,400,800,1200,1600,2000,E)); dim(400,800,w+160,'400mm',False)
s.circ(X(1200),w+109,30,'none','ring',5); s.text('Joint on the stud',X(1200)+60,w+178,52)
w=row(590,'Studs at 600mm centres',(23,600,1200,1800,E)); dim(600,1200,w+160,'600mm',False)
s.circ(X(1200),w+109,30,'none','ring',5); s.text('Joint on the stud',X(1200)+60,w+178,52)
w=row(1090,'Set out wrong',(23,445,890,1335,1780,2225,E))
s.raw(f'<circle cx="{X(1200):.0f}" cy="{w+109}" r="30" fill="none" stroke="{RED}" stroke-width="7"/>'); s.text('Nothing behind the joint',X(1200)+60,w+178,52,'start',RED)
s.finish(out(__file__))

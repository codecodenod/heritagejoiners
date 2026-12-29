import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1520,'Six styles of wall panelling: shaker, raised panels, panel mouldings, board and batten, tongue and groove, and horizontal boards')
P=PAL['painted']; PD=shade(P,.955); OAK=PAL['oak']; OL=PAL['oak_light']; SW=PAL['softwood']; W,H=520,590
def panel(i,j,t):
    x,y=40+i*600,40+j*740; s.text(t,x,y+52,60,'start',PAL['heading']); y+=88
    s.rect(x,y,W,H,PAL['plaster'],'wall'); return x,y
def foot(x,y,c): s.rect(x-2,y+H-56,W+4,56,c,'skirting'); s.rect(x-10,y+H,W+20,18,OAK,'floor')
def bay(n,st): w=(W-st*(n+1))/n; return [(st+k*(w+st),w) for k in range(n)]
# shaker
x,y=panel(0,0,'Shaker'); t=y+210; s.rect(x,t,W,H-210,P,'frame')
for a,w in bay(3,44): s.rect(x+a,t+46,w,H-210-56-92,PD,'panel',2); s.ln((x+a+4,t+50),(x+a+w-4,t+50),4,'#d9cfbc')
s.rect(x-4,t-14,W+8,16,P,'cap'); foot(x,y,P)
# raised panels
x,y=panel(1,0,'Raised panels'); s.rect(x,y,W,H,OAK,'frame')
for a,w in bay(3,40):
    for t,h in ((y+40,120),(y+200,H-200-56-40)):
        s.rect(x+a,t,w,h,OL,'panel',2); g=24; s.rect(x+a+g,t+g,w-2*g,h-2*g,OL,'field',2)
        for u,v in ((0,0),(1,0),(0,1),(1,1)): s.ln((x+a+u*w,t+v*h),(x+a+(w-g if u else g),t+(h-g if v else g)),1.6)
foot(x,y,OAK)
# panel mouldings
x,y=panel(2,0,'Panel mouldings')
def mould(a,b,w,h):
    s.rect(a,b,w,h,P,'moulding',2); s.rect(a+13,b+13,w-26,h-26,PAL['plaster'],'inside',2); s.raw(f'<path d="M{n1(a+6)} {n1(b+6)}h{n1(w-12)}v{n1(h-12)}h{n1(12-w)}z" fill="none" stroke="#cbbda3" stroke-width="1.6"/>')
s.rect(x-2,y+318,W+4,26,P,'dado rail'); s.ln((x,y+332),(x+W,y+332),1.6)
for a,w in bay(2,38): mould(x+a,y+36,w,246); mould(x+a,y+378,w,122)
foot(x,y,P)
# board and batten
x,y=panel(0,1,'Board and batten'); t=y+120; s.rect(x,t,W,H-120,PD,'board')
for k in range(6): s.rect(x+k*(W-26)/5,t+60,26,H-180,P,'batten',2)
s.rect(x,t,W,62,P,'rail'); s.rect(x-6,t-16,W+12,18,P,'shelf')
for k in range(5): s.circ(x+(k+.5)*(W-26)/5+13,t+32,9,OAK,'peg',2)
foot(x,y,P)
# tongue and groove
x,y=panel(1,1,'Tongue and groove'); t=y+210; s.rect(x,t,W,H-210,SW,'boards'); n=11
for k in range(1,n): s.ln((x+k*W/n-3,t),(x+k*W/n-3,y+H-56),1.8); s.ln((x+k*W/n+3,t),(x+k*W/n+3,y+H-56),1.8,'#c4a878')
s.rect(x-6,t-16,W+12,26,SW,'capping'); foot(x,y,SW)
# horizontal boards
x,y=panel(2,1,'Horizontal boards'); n=7; hh=(H-56)/n
for k in range(n):
    s.rect(x,y+k*hh,W,hh,OL if k%2 else OAK,'board',2.4)
    for q in (.3,.62): a=((k*83+int(q*170))%150); s.ln((x+20+a,y+(k+q)*hh),(x+W-160+a*.8,y+(k+q)*hh+3),1.5,PAL['grain'])
for k,c in ((0,.36),(1,.7),(2,.22),(3,.55),(4,.8),(5,.4),(6,.62)): s.ln((x+c*W,y+k*hh),(x+c*W,y+(k+1)*hh),2.2)
foot(x,y,OAK)
s.finish(out(__file__))

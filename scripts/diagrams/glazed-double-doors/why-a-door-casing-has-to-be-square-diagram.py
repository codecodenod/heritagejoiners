import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1330,'Two pairs of glazed doors. In a square casing the gap between them is even and the tops line up. In a casing with one side leaning the gap opens at the top and the doors are out of line')
GL='#cfdde4'; DK=PAL['metal']; C=PAL['softwood']; RED=PAL['trouble']; FL=1130; OT=330
def leaf(B,th,sg,w,h):
    """B is the bottom corner on the hinge side. sg is the way the door runs from there: 1 to the right, -1 to the left."""
    u=(math.sin(th),-math.cos(th)); l=(sg*math.cos(th),sg*math.sin(th)); P=lambda a,b:(B[0]+l[0]*a+u[0]*b,B[1]+l[1]*a+u[1]*b)
    s.poly([P(0,0),P(w,0),P(w,h),P(0,h)],DK,'door'); st,bar,n=30,11,5; a=46; p=(h-a-36-bar*(n-1))/n
    for i in range(n): y=a+i*(p+bar); s.poly([P(st,y),P(w-st,y),P(w-st,y+p),P(st,y+p)],GL,'glass',1.6)
    s.poly([P(w-46,h*.5-5),P(w-46,h*.5+5),P(w-10,h*.5+5),P(w-10,h*.5-5)],'#b9b5ac','handle',1.6); return P(w,0),P(w,h)
def panel(X,lean):
    s.rect(X,OT-80,790,FL-OT+80,PAL['brick'],'brick'); d=[]; r=0
    for y in range(OT-50,FL,30): d.append(f'M{X+2} {y}H{X+788}'); d+=[f'M{x} {y-29}V{y}' for x in range(X+20+(r%2)*32,X+788,64)]; r+=1
    s.raw(f'<path d="{"".join(d)}" stroke="{PAL["mortar"]}" stroke-width="1.4" fill="none"/>')
    x0,x1=X+110,X+670; t=30
    s.poly([(x0,OT),(x1+lean,OT),(x1,FL),(x0,FL)],BG,'hole'); s.poly([(x0,OT),(x1+lean,OT),(x1+lean-2,OT+t),(x0,OT+t)],C,'head'); s.poly([(x0,OT+t),(x0+t,OT+t),(x0+t,FL),(x0,FL)],C,'leg')
    k=lean*(FL-OT-t)/(FL-OT); s.poly([(x1-t,FL),(x1,FL),(x1+k,OT+t),(x1+k-t,OT+t)],C,'leg2')
    w=(x1-x0-2*t-12-10)/2; h=FL-OT-t-34; th=math.atan(lean/(FL-OT))
    A0,A1=(x0+t+6+w,FL-12),(x0+t+6+w,FL-12-h); u=(math.sin(th),-math.cos(th)); Bq=(x1-t-6,FL-12); q0=(Bq[0]-w*math.cos(th),Bq[1]-w*math.sin(th)); q1=(q0[0]+h*u[0],q0[1]+h*u[1])
    s.poly([A0,q0,q1,A1],RED if lean else PAL['zone_ok'],'mid',0)
    leaf((x0+t+6,FL-12),0,1,w,h); leaf(Bq,th,-1,w,h); return A0,A1,q0,q1,x1
s.rect(0,FL,1800,40,PAL['joist'],'floor',0); s.ln((0,FL),(1800,FL))
L=panel(60,0); R=panel(950,48)
s.text('Casing square',455,100,72,'middle',LEAD); s.text('Casing leaning',1345,100,72,'middle',RED)
s.label('Tops line up',170,205,(L[1][0]-30,L[1][1]+14),'door',frm='b')
s.label('Gap opens up',1000,205,((R[1][0]+R[3][0])/2,R[1][1]+60),'mid',frm='b')
s.label('Out of line',1440,205,(R[3][0]+26,R[3][1]+14),'door',frm='b')
s.label('Same gap all the way',455,1275,((L[0][0]+L[2][0])/2,930),'mid','middle','t')
s.label('This side leans',1345,1275,(R[4]-8,1000),'leg2','middle','t')
s.finish(out(__file__))

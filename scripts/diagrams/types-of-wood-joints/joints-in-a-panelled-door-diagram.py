import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1720,'A four panel door with the joints inside it showing: haunched tenons, pairs of tenons, wedges, stub tenons and loose panels in grooves')
F,T,W=PAL['softwood'],PAL['oak'],'#a9733c'; G=PAL['grain']
x0,x1,y0,y1=600,1200,70,1650; S=112; TR=118; LR=(880,1070); BR=(1440,1650); MU=(856,944)
def hg(a,b,c,d,n):
    for k in range(n):
        y=c+(d-c)*(k+.6)/n; e=(b-a)*(.03+.05*((k*7)%5)); s.ln((a+e,y),(b-e*.6,y),1.6,G)
def vg(a,b,c,d,n):
    for k in range(n):
        x=a+(b-a)*(k+.6)/n; e=(d-c)*(.03+.04*((k*7)%5)); s.ln((x,c+e),(x,d-e*.6),1.6,G)
def dash(x,y,w,h): s.raw(f'<path d="M{x} {y}h{w}v{h}h{-w}z" fill="none" stroke="{LINE}" stroke-width="2.2" stroke-dasharray="11 8"/>')
rails=[(y0,y0+TR),LR,BR]
s.rect(x0,y0,S,y1-y0,F,'stile'); s.rect(x1-S,y0,S,y1-y0,F,'stile')
for a,b in rails: s.rect(x0+S,a,x1-x0-2*S,b-a,F,'rail'); hg(x0+S,x1-S,a,b,3)
for a,b in ((y0+TR,LR[0]),(LR[1],BR[0])):
    s.rect(MU[0],a,MU[1]-MU[0],b-a,F,'muntin'); vg(MU[0],MU[1],a,b,3)
    for p,q in ((x0+S,MU[0]),(MU[1],x1-S)):
        s.rect(p,a,q-p,b-a,'#f6ead0','panel'); s.rect(p+34,a+34,q-p-68,b-a-68,'#fbf3e0','panel',1.8)
        for c in ((p,a,p+34,a+34),(q,a,q-34,a+34),(p,b,p+34,b-34),(q,b,q-34,b-34)): s.ln(c[:2],c[2:],1.8)
        dash(p-15,a-15,q-p+30,b-a+30)
    for yy in (a-46,b): s.rect(MU[0]+14,yy,MU[1]-MU[0]-28,46,T,'stub'); 
def tenon(a,b):
    for sd in (0,1):
        X=x0 if sd==0 else x1-S
        s.rect(X,a,S,b-a,T,'tenon'); hg(X,X+S,a,b,2 if b-a<80 else 3)
        for up in (0,1):
            y=a if up else b; k=-1 if up else 1; o=x0-6 if sd==0 else x1+6; i=X+S-30 if sd==0 else X+30
            s.poly([(o,y),(i,y),(i,y+4*k),(o,y+24*k)],W,'wedge',1.8)
tenon(y0+48,y0+TR-4); tenon(LR[0]+20,LR[0]+76); tenon(LR[1]-76,LR[1]-20); tenon(BR[0]+20,BR[0]+76); tenon(BR[1]-116,BR[1]-60)
for X in (x0+S-30,x1-S): s.rect(X,y0+2,30,44,T,'haunch',2); s.rect(X,BR[1]-34,30,32,T,'haunch',2)
s.label('Haunch',210,130,(x0+S-15,y0+22),'haunch',frm='r'); s.label('Wedge',190,330,(x0+20,y0+TR+3),'wedge')
s.label('Loose panel',95,600,(780,560),'panel'); s.label('Pair of tenons',95,860,(x0+50,LR[0]+48),'tenon'); s.label('Stile',300,1320,(x0+55,1270),'stile')
s.label('Tenon',1380,130,(x1-55,y0+80),'tenon'); s.label('Panel groove',1330,420,(1103,420),'stile') 
s.label('Stub tenon',1330,800,(900,903),'stub'); s.label('Middle rail',1330,1000,(1010,975),'rail'); s.label('Muntin',1330,1300,(900,1270),'muntin')
s.finish(out(__file__))

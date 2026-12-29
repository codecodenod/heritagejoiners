import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1640,'Panelling up a staircase wall. The rails follow the slope, the stiles stay upright, and the height stays the same all the way up')
k=.535; X0,G=45,1490; P=PAL['oak']; PN=PAL['oak_light']; L=3200; a,b=665,2310; m=195/235
X=lambda x: X0+x*k
Z=lambda z: G-z*k
base=lambda x: 0 if x<a else m*(x-a) if x<b else 1365
def band(lo,hi,x0,x1,col,name,lw=2.4):
    xs=[x0]+[q for q in (a,b) if x0<q<x1]+[x1]
    s.poly([(X(x),Z(base(x)+hi)) for x in xs]+[(X(x),Z(base(x)+lo)) for x in reversed(xs)],col,name,lw)
s.poly([(X(0),Z(1500)),(X(0),G),(X(L),G),(X(L),Z(2560)),(X(2050),Z(2560)),(X(800),Z(1500))],PAL['plaster'],'wall',0)
band(150,900,0,L,P,'frame')
ST=80; st=[0,a-ST/2]+[a+(b-a)/3*i-ST/2 for i in (1,2)]+[b-ST/2,L-ST]
for i,(u,v) in enumerate(zip(st,st[1:])):
    u+=ST; xs=[u,v]; n='slanted panel' if 0<i<4 else 'level panel'
    band(235,815,u,v,PN,n,2.2); g=38; s.poly([(X(u+g),Z(base(u+g)+815-g)),(X(v-g),Z(base(v-g)+815-g)),(X(v-g),Z(base(v-g)+235+g)),(X(u+g),Z(base(u+g)+235+g))],PN,n,1.6)
for u in st:
    for x in (u,u+ST):
        if 0<x<L: s.ln((X(x),Z(base(x)+235)),(X(x),Z(base(x)+815)),2.2)
    s.hit.append(([(X(u),Z(base(u)+235)),(X(u+ST),Z(base(u+ST)+235)),(X(u+ST),Z(base(u+ST)+815)),(X(u),Z(base(u)+815))],'stile'))
band(815,900,b+1,L,P,'level rail'); band(815,900,a,b,P,'sloping rail'); band(815,900,0,a,P,'level rail')
band(900,932,0,L,PN,'capping')
band(0,150,0,a,PN,'skirting'); band(0,150,b,L,PN,'skirting')
s.poly([(X(a),Z(150)),(X(b),Z(1365+150)),(X(b),Z(1365-245)),(X(960),G),(X(a),G)],PN,'string')
pts=[(900,0)]
for i in range(7): pts+=[(900+235*i,195*(i+1))]+([(900+235*(i+1),195*(i+1))] if i<6 else [])
pts+=[(L,1365),(L,1365-190),(2440,1365-190),(2440-1175/m,0)]
s.poly([(X(x),Z(z)) for x,z in pts],PAL['softwood'],'stairs',2.8)
for i in range(7):
    x=900+235*i; z=195*(i+1); e=235 if i<6 else L-x; s.rect(X(x-24),Z(z),(e+24)*k,30*k,PAL['deck'],'tread',2.2)
s.rect(X(0)-10,G,L*k+20,26,PAL['deck'],'floor')
def arrow(x):
    y0,y1=Z(base(x)+896),Z(base(x)+4) ; s.ln((X(x),y0+6),(X(x),y1-6),5,PAL['heading'])
    for y,d in ((y0,1),(y1,-1)): s.poly([(X(x),y),(X(x)-13,y+d*28),(X(x)+13,y+d*28)],PAL['heading'],'arrow',0)
    s.hit.append(([(X(x)-8,y0),(X(x)+8,y0),(X(x)+8,y1),(X(x)-8,y1)],'arrow'))
for x in (330,1487,2760): arrow(x)
s.label('Same height all the way up',60,560,(X(1487),Z(base(1487)+560)),'arrow') 
s.label('Sloping top rail',200,330,(X(1700),Z(base(1700)+857)),'sloping rail')
s.label('Capping',200,190,(X(2100),Z(base(2100)+916)),'capping')
s.label('Slanted panel',1230,1290,(X(2040),Z(base(2040)+420)),'slanted panel')
s.label('Stile stays upright',1130,1420,(X(st[3]+40),Z(base(st[3]+40)+400)),'stile')
s.label('Wall string',700,1610,(X(1400),Z(base(1400)+95)),'string')
s.label('Skirting',60,1610,(X(200),Z(70)),'skirting')
s.finish(out(__file__))

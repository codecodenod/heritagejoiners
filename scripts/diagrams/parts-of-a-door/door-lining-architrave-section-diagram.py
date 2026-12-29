import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
OAK='#dcae74'; LIN='#ecd9b4'; STUD='#d9b98a'; PB='#e9e6df'; SK='#fffaf0'; MET='#4a463f'
s=Svg(1800,1480,'Plan view through a door lining, showing the parts behind the architrave')
k=5.6; X=lambda x:150+x*k; Y=lambda y:1110-y*k     # y=0 is the wall face the door opens from
def R(x0,y0,x1,y1,c,n,lw=2.8): s.rect(X(x0),Y(y1),(x1-x0)*k,(y1-y0)*k,c,n,lw)
D=120
# wall
R(-16,0,76,14,PB,'plasterboard'); R(-16,D-14,76,D,PB,'plasterboard')
R(28,14,76,D-14,STUD,'stud')
for i in range(5): # end grain
    r=60+i*62; s.raw(f'<path d="M{X(28)+4:.0f} {Y(14)-r:.0f}Q{X(52):.0f} {Y(14)-r-70:.0f} {X(76)-4:.0f} {Y(14)-r:.0f}" stroke="#b58d58" stroke-width="2.4" fill="none"/>')
R(76,24,86,48,'#c9a878','packer'); R(76,D-48,86,D-24,'#c9a878','packer')
L0,L1=86,118
R(L0,0,L1,D,LIN,'lining')
for y in (36,D-36):
    s.ln((X(L1)-4,Y(y)),(X(46),Y(y)),5,'#6b655a'); s.ln((X(L1)-3,Y(y)-13),(X(L1)-3,Y(y)+13),7,'#6b655a')
R(L1,43,L1+13,78,'#e0c594','stop')
# leaf, 40 thick, 3mm margin, broken off at the right
gx=L1+3; e=X(268)
pts=[(X(gx),Y(1)),(X(gx),Y(41)),(e,Y(41)),(e-26,Y(28)),(e+22,Y(16)),(e,Y(1))]
s.poly(pts,OAK,'leaf',2.8)
for y in (9,17,25,33): s.ln((X(gx+34),Y(y)),(e-34,Y(y+.6)),1.8,'#b98a4f')
# hinge let into both
R(L1-2.6,1,L1,31,MET,'hinge',0); R(gx,1,gx+2.6,31,MET,'hinge',0)
s.circ(X(L1+1.5),Y(-3.2),24,MET,'hinge',2.4)
# architraves
m=7
def arch(face,sg):
    p=[(L1-m,0),(L1-m,12),(L1-m-6,17),(L1-m-16,19),(L1-m-58,19),(L1-m-66,14),(L1-m-68,0)]
    s.poly([(X(x),Y(face+sg*y)) for x,y in p],SK,'architrave' if sg<0 else 'architrave far',2.8)
arch(0,-1); arch(D,1)
s.label('Plasterboard',40,120,(X(0),Y(D-7)),'plasterboard')
s.label('Architrave',560,120,(X(78),Y(D+10)),'architrave far')
s.label('Lining',960,120,(X(104),Y(100)),'lining')
s.label('Door stop',1240,300,(X(L1+7),Y(66)),'stop')
s.label('Door',1480,620,(X(236),Y(30)),'leaf')
s.label('Stud',40,1420,(X(52),Y(56)),'stud')
s.label('Packers',300,1420,(X(81),Y(32)),'packer')
s.label('Architrave',700,1420,(X(94),Y(-11)),'architrave')
s.label('Hinge',1130,1420,(X(L1+1.5),Y(-3.2)),'hinge')
s.finish(out(__file__))

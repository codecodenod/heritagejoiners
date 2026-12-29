import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1375,'Two walls cut through from the side. Panelling glued straight on follows a hollow in the wall. Panelling over battens and packers stays straight')
G=1290; Tp=200
def face(y): t=(y-Tp)/(G-Tp); return 30*math.exp(-((t-.50)/.17)**2)          # how far the plaster dips
ys=np.linspace(Tp,G,60)
def wall(x):
    s.rect(x,Tp,190,G-Tp,PAL['brick'],'brick'); y=Tp; i=0
    while y<G:
        if y>Tp: s.ln((x,y),(x+190,y),7,'#dcc9b6')
        if i%2: s.ln((x+92,y+3),(x+92,min(y+70,G)),7,'#dcc9b6')
        y+=72; i+=1
    s.rect(x,Tp,190,G-Tp,'none','brick'); xf=x+190+52
    s.poly([(x+190,Tp)]+[(xf-face(y),y) for y in ys]+[(x+190,G)],PAL['plaster'],'plaster')
    s.rect(x-10,G,760,46,PAL['deck'],'floor'); return xf
# straight on
s.text('Straight on the wall',50,110,70,'start',PAL['heading']); xf=wall(50)
q=[(xf-face(y)+16,y) for y in ys ]
for yc in (270,400,530,660,790,920,1050,1180):
    a=[(xf-face(y)-1,y) for y in np.linspace(yc-32,yc+32,9)]; s.poly(a+[(X+18,y) for X,y in reversed(a)],'#8d8779','adhesive',1.6)
s.poly(q+[(X+36,y) for X,y in reversed(q)],PAL['oak'],'panel'); s.ln((xf+53,Tp+6),(xf+53,G-8),4,PAL['trouble'],'16 14')
s.label('Brick',430,250,(150,300),'brick'); s.label('Plaster',430,400,(xf-28,420),'plaster')
s.label('Adhesive',430,1060,(xf+7,1050),'adhesive'); s.label('Panel',430,1210,(xf+34,1160),'panel')
s.text('The panel',430,690,56,'start',PAL['trouble']); s.text('follows the',430,755,56,'start',PAL['trouble']); s.text('hollow',430,820,56,'start',PAL['trouble'])
# over battens
X0=880; s.text('Over battens',X0,110,70,'start',PAL['heading']); xf=wall(X0); xb=xf+8; bw=62
for yc in (250,490,745,1000,1215):
    d=face(yc); s.rect(xf-d+0,yc-34,xb-(xf-d),68,PAL['fibreboard'],'packer',1.8)
    s.rect(xb,yc-46,bw,92,PAL['softwood'],'batten'); s.ln((xb,yc-46),(xb+bw,yc+46),1.4,PAL['grain']); s.ln((xb,yc+46),(xb+bw,yc-46),1.4,PAL['grain'])
    s.rect(xf-150,yc-13,110,26,'#d8d3c6','plug',1.6); s.rect(xf-138,yc-5,xb+bw-xf+132,10,PAL['metal'],'screw',1.2); s.rect(xb+bw-10,yc-15,10,30,PAL['metal'],'screw',1.2)
s.circ(xb+32,870,24,'#c98f5a','pipe',2.6); s.circ(xb+32,870,16,'#f1e3cf','pipe',1.6)
s.rect(xb+bw,Tp,36,G-Tp,PAL['oak'],'panel')
L=X0+430
s.label('Batten',L,300,(xb+34,226),'batten'); s.label('Screw and plug',L,460,(xf-70,490),'screw'); s.label('Packer',L,690,(xf-14,725),'packer')
s.label('Room for pipes',L,890,(xb+32,870),'pipe'); s.label('Panel stays',L,1090,(xb+bw+20,1120),'panel'); s.text('straight',L,1155,56)
s.finish(out(__file__))

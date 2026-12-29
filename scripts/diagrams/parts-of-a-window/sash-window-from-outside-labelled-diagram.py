import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
SASH=PAL['oak']; FR=PAL['softwood']; BR=PAL['brick']; ST='#d8d0bf'; GL='#d5e3e6'; PUT=PAL['painted']
s=Svg(1800,1900,'Labelled diagram of a sliding sash window seen from outside')
x0,x1,y0,y1=540,1260,330,1560          # brick opening
# brickwork
bx0,bx1,by0,by1=400,1400,190,1790
s.rect(bx0,by0,bx1-bx0,by1-by0,BR,'brick',0)
h=50; n=0; y=by0
while y<by1:
    s.ln((bx0,y),(bx1,y),2,PAL['mortar']); o=0 if n%2 else 75
    for x in range(bx0+o,bx1+1,150): s.ln((x,y),(x,min(y+h,by1)),2,PAL['mortar'])
    y+=h; n+=1
s.poly([(x0-90,y0-140),(x1+90,y0-140),(x1+30,y0),(x0-30,y0)],ST,'lintel',2.8)
s.rect(x0-70,y1,x1-x0+140,86,ST,'stone sill',2.8); s.ln((x0-70,y1+16),(x1+70,y1+16),1.6,'#a79d88')
s.rect(x0,y0,x1-x0,y1-y0,'#6d5f4c','mastic',2.4)
g=10; f=58                               # frame face showing past the bricks
s.poly([(x0+g,y0+g),(x0+g+f,y0+g+f),(x0+g+f,y1-66),(x0+g,y1-66)],FR,'outer lining',2.4)
s.poly([(x1-g,y0+g),(x1-g-f,y0+g+f),(x1-g-f,y1-66),(x1-g,y1-66)],FR,'outer lining r',2.4)
s.poly([(x0+g,y0+g),(x1-g,y0+g),(x1-g-f,y0+g+f),(x0+g+f,y0+g+f)],FR,'outer head',2.4)
a,b=x0+g+f,x1-g-f; top=y0+g+f; bot=y1-66; mid=(top+bot)/2; m=(a+b)/2; st=62
def pane(xa,xb,ya,yb,n,put=True):
    s.rect(xa,ya,xb-xa,yb-ya,PUT if put else shade(SASH,.86),n+' putty',2); s.poly([(xa+14,ya+14),(xb-14,ya+14),(xb-14,yb-14),(xa+14,yb-14)],GL,n+' glass',2)
    for p,q in (((xa,ya),(xa+14,ya+14)),((xb,ya),(xb-14,ya+14)),((xb,yb),(xb-14,yb-14)),((xa,yb),(xa+14,yb-14))): s.ln(p,q,1.6)
# lower sash sits further in, so the channel shows beside it
s.rect(a,mid,b-a,bot-mid,PAL['painted'],'parting bead',2.4)
la,lb=a+20,b-20
s.rect(la,mid,lb-la,bot-mid,SASH,'lower stile',2.6)
s.ln((la+st,mid),(la+st,bot),2); s.ln((lb-st,mid),(lb-st,bot),2); s.rect(la+st,bot-104,lb-la-2*st,104,SASH,'bottom rail',2.4)
s.rect(la+st,mid,lb-la-2*st,bot-104-mid,shade(SASH,.7),'shadow',0)
for xa,xb in ((la+st,m-13),(m+13,lb-st)): pane(xa,xb,mid+42,bot-104,'lower')
s.rect(m-13,mid+20,26,bot-104-mid-20,SASH,'lower bar',2.2)
# upper sash in front
s.rect(a,top,b-a,mid+34-top,SASH,'upper stile',2.6)
s.ln((a+st,top),(a+st,mid-14),2); s.ln((b-st,top),(b-st,mid-14),2); s.rect(a+st,top,b-a-2*st,66,SASH,'top rail',2.4)
for xa,xb in ((a+st,m-13),(m+13,b-st)): pane(xa,xb,top+66,mid-14,'upper')
s.rect(m-13,top+66,26,mid-14-top-66,SASH,'upper bar',2.2)
s.rect(a+st,mid-14,b-a-2*st,48,SASH,'meeting rail',2.4)
def curve(p,n=9):   # points along a smooth curve through four control points
    return [tuple((1-u)**3*p[0][i]+3*(1-u)**2*u*p[1][i]+3*(1-u)*u*u*p[2][i]+u**3*p[3][i] for i in (0,1)) for u in np.linspace(0,1,n)]
for xh,sg in ((a,1),(b,-1)):
    y=mid+34; h=lambda u,v:(xh+sg*st*u,y+v)
    s.poly([h(0,0),h(1,0),h(1,14)]+curve([h(.86,14),h(.50,22),h(.62,44),h(.80,50)])+curve([h(.80,50),h(1.0,62),h(.80,98),h(.34,100)])+[h(0,100)],SASH,'horn',2.6)
    s.ln((xh+3*sg,y),(xh+(st-3)*sg,y),5,SASH)
# timber sill
s.poly([(x0+g,bot),(x1-g,bot),(x1-g+4,y1-4),(x0+g-4,y1-4)],PAL['joist'],'timber sill',2.6); s.ln((x0+g,bot+20),(x1-g,bot+20),1.6,PAL['grain'])
s.label('Lintel',40,130,(x0+60,y0-70),'lintel')
s.label('Outer lining',40,420,(x0+g+28,560),'outer lining')
s.label('Stile',40,690,(a+30,730),'upper stile')
s.label('Horn',40,1010,(a+28,mid+80),'horn')
s.label('Glass',40,1240,(la+st+130,1170),'lower glass')
s.label('Bottom rail',40,1450,(la+st+110,bot-50),'bottom rail')
s.label('Timber sill',40,1850,(x0+200,y1-26),'timber sill')
s.label('Top rail',1424,130,(b-st-90,top+34),'top rail')
s.label('Mastic joint',1424,420,(x1-4,620),'mastic')
s.label('Glazing bar',1424,690,(m,700),'upper bar')
s.label('Meeting rails',1424,930,(b-st-110,mid+10),'meeting rail')
s.label('Putty',1424,1240,(lb-st-7,1210),'lower putty')
s.label('Brickwork',1424,1530,(1370,1480),'brick')
s.label('Stone sill',1424,1850,(x1+20,y1+52),'stone sill')
s.finish(out(__file__))

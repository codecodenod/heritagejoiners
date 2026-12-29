import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
import random
s=Svg(1800,1330,'Old woodworm holes, dark and worn with no fresh dust, beside active ones, pale and sharp with fresh dust below')
DUST='#f3e3bd'
def panel(x0,title,act):
    random.seed(7); n='a' if act else 'o'; W=780; y0=150; H=640
    s.text(title,x0+W/2,95,72,'middle',LEAD)
    col=PAL['softwood'] if act else PAL['joist']
    s.rect(x0,y0,W,H,col,'wood'+n,2.8)
    for i in range(1,11):                                   # grain
        y=y0+i*58; a=random.uniform(-14,14); b=random.uniform(-14,14)
        s.raw(f'<path d="M{x0+4} {y:.0f}C{x0+220} {y+a:.0f} {x0+520} {y+b:.0f} {x0+W-4} {y+a/2:.0f}" stroke="{PAL["grain"]}" stroke-width="2" fill="none"/>')
    holes=[(150,150,38),(330,95,34),(560,140,38),(660,270,34),(420,270,40),(210,360,36),(560,420,38),(340,500,36),(110,540,34)]
    for i,(hx,hy,r) in enumerate(holes):
        X,Y=x0+hx,y0+hy
        if act:
            s.circ(X,Y,r,'#f7e4b8','rim'+n+str(i),4.5); s.circ(X,Y-6,r-9,'#4a321d','hole'+n+str(i),0)
        else:
            s.circ(X,Y,r+9,'#a3794a','edge'+n+str(i),0); s.circ(X,Y,r,'#3a2a1c','hole'+n+str(i),0)
            s.raw(f'<path d="M{X-r*.6:.0f} {Y+r*.35:.0f}q{r*.6:.0f} {r*.5:.0f} {r*1.2:.0f} 0" stroke="#6d5236" stroke-width="7" stroke-linecap="round" fill="none"/>')
    sy=y0+H+150; s.rect(x0,sy,W,56,PAL['oak'],'shelf'+n,2.8)
    if act:
        for cx,w,h in ((x0+215,150,62),(x0+420,190,86),(x0+600,130,52)):
            s.poly([(cx-w/2,sy),(cx-w*.28,sy-h*.55),(cx-w*.08,sy-h),(cx+w*.1,sy-h*.96),(cx+w*.3,sy-h*.5),(cx+w/2,sy)],DUST,'dust',2.4)
        for _ in range(34):
            cx=random.choice((x0+215,x0+420,x0+600)); s.raw(f'<circle cx="{cx+random.uniform(-34,34):.0f}" cy="{random.uniform(sy-32,sy-8):.0f}" r="4" fill="#c9a869"/>')
        for hx,hy in ((210,360),(340,500),(560,420)):       # dust dropping from three holes
            for k in range(5): s.raw(f'<circle cx="{x0+hx+random.uniform(-9,9):.0f}" cy="{min(sy-95,y0+hy+70+k*52):.0f}" r="5" fill="{DUST}" stroke="#b08d50" stroke-width="1.6"/>')
panel(60,'Old',False); panel(960,'Active',True)
s.label('Dark hole',60,1120,(170,690),'holeo8'); s.label('Worn edge',530,1120,(663,580),'edgeo6')
s.label('No fresh dust',250,1240,(425,968),'shelfo')
s.label('Pale hole',960,1120,(1070,718),'rima8'); s.label('Sharp edge',1450,1120,(1553,583),'rima6')
s.label('Fresh, pale dust',1170,1240,(1385,900),'dust')
s.finish(out(__file__))

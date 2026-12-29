import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1200,'The paper test for woodworm: paste tissue paper over the holes, leave it through spring and summer, then look for new holes')
W,H,Y=440,640,170; HOL=[(110,130,17),(230,90,15),(330,170,18),(160,270,16),(290,330,18),(110,420,15),(330,480,17),(210,520,16)]
def panel(x,title,notes,paper,new):
    s.text(title,x+W/2,105,68,'middle',LEAD)
    s.rect(x,Y,W,H,PAL['joist'],'wood',2.8)
    for i in range(1,8):
        X=x+i*55; s.raw(f'<path d="M{X} {Y+3}C{X+12} {Y+200} {X-12} {Y+430} {X+4} {Y+H-3}" stroke="{PAL["grain"]}" stroke-width="2" fill="none"/>')
    for hx,hy,r in HOL: s.circ(x+hx,Y+hy,r,'#3a2a1c','hole',1.5)
    if paper:
        p=[(x+36,Y+40),(x+W-34,Y+34),(x+W-38,Y+H-44),(x+40,Y+H-38)]
        s.raw(f'<path d="M'+'L'.join(f'{a} {b}' for a,b in p)+f'z" fill="#fffdf7" fill-opacity=".86" stroke="{LINE}" stroke-width="2.6" stroke-linejoin="round"/>'); s.hit.append((p,'paper'))
        s.text('1 March',x+W/2,Y+H-70,50,'middle',LEAD)
    if new:
        for hx,hy,r in ((150,190,18),(275,250,19)):
            s.circ(x+hx,Y+hy,r,'#2e2016','new',3)
            s.raw(f'<circle cx="{x+hx}" cy="{Y+hy}" r="{r+17}" fill="none" stroke="{PAL["trouble"]}" stroke-width="7"/>')
        s.rect(x-20,Y+H+40,W+40,34,PAL['oak'],'shelf',2.6)
        for cx,w,h in ((150,110,34),(290,130,42)): s.poly([(x+cx-w/2,Y+H+40),(x+cx-w*.2,Y+H+40-h*.8),(x+cx+w*.05,Y+H+40-h),(x+cx+w*.28,Y+H+40-h*.6),(x+cx+w/2,Y+H+40)],'#f3e3bd','dust',2.4)
    for i,t in enumerate(notes): s.text(t,x+W/2,975+i*66,50,'middle')
A,B,C=80,680,1280
panel(A,'1. Cover',['Paste tissue paper','over the holes and','write the date on it'],False,False)
# the sheet going on, top edge stuck and the rest folded forward
p=[(A+36,Y+40),(A+W-34,Y+34),(A+W-36,Y+330),(A+38,Y+344)]
s.raw('<path d="M'+'L'.join(f'{a} {b}' for a,b in p)+f'z" fill="#fffdf7" fill-opacity=".86" stroke="{LINE}" stroke-width="2.6"/>'); s.poly([(A+38,Y+344),(A+W-36,Y+330),(A+W+22,Y+404),(A-14,Y+420)],'#efe5d3','fold')
panel(B,'2. Wait',['Leave it alone','through spring','and summer'],True,False)
panel(C,'3. Check',['New holes in the','paper mean it','is active'],True,True)
s.finish(out(__file__))

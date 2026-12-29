import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
import random; random.seed(11)
s=Svg(1800,1190,'Two joists cut through: one with woodworm holes only in the outer sapwood, one eaten right through')
W,H,Y=520,720,160; SAP='#f0dfbb'; HEART='#c99a5e'; HOL='#3f2c1b'
def joist(x,title,good):
    s.text(title,x+W/2,100,72,'middle',LEAD); n='g' if good else 'b'
    if good: edge=[(x,Y),(x+W,Y),(x+W,Y+H),(x,Y+H)]
    else: edge=[(x+10,Y+16),(x+90,Y),(x+170,Y+20),(x+260,Y+4),(x+350,Y+26),(x+430,Y+6),(x+W-24,Y+22),(x+W,Y+110),(x+W-26,Y+190),(x+W-4,Y+300),(x+W-34,Y+390),(x+W-6,Y+500),(x+W-30,Y+600),(x+W-10,Y+690),(x+W-70,Y+H),(x+330,Y+H-22),(x+220,Y+H),(x+110,Y+H-18),(x+18,Y+H),(x,Y+590),(x+24,Y+480),(x+2,Y+370),(x+28,Y+260),(x+4,Y+140)]
    s.poly(edge,SAP,'sap'+n,2.8); d='M'+'L'.join(f'{a} {b}' for a,b in edge)+'z'
    cx,cy,R=x+40,Y+H*.56,400
    s.raw(f'<clipPath id="c{n}"><path d="{d}"/></clipPath><g clip-path="url(#c{n})">')
    if good:
        s.raw(f'<circle cx="{cx}" cy="{cy:.0f}" r="{R}" fill="{HEART}"/>'); s.hit.append(([(cx+R*math.cos(a),cy+R*math.sin(a)) for a in np.linspace(-1.2,1.2,20)]+[(x,Y+H-40),(x,Y+60)],'heart'))
    for r in range(50,900,50): s.raw(f'<circle cx="{cx}" cy="{cy:.0f}" r="{r}" fill="none" stroke="{LINE if r==R and good else PAL["grain"]}" stroke-width="2.4"/>')
    pts=[]; k=0
    while len(pts)<(34 if good else 105) and k<9000:
        k+=1; X,YY=random.uniform(x+30,x+W-30),random.uniform(Y+34,Y+H-34); dd=math.hypot(X-cx,YY-cy)
        if good and not R+22<dd: continue
        if all(math.hypot(X-a,YY-b)>(34 if good else 38) for a,b in pts): pts.append((X,YY))
    for i,(X,YY) in enumerate(pts):
        r=random.uniform(9,13)
        if i%4==0:                                           # some tunnels are cut along their length
            a=random.uniform(-.6,.6)+1.57; l=26
            s.ln((X-l*math.cos(a),YY-l*math.sin(a)),(X+l*math.cos(a),YY+l*math.sin(a)),r*2,HOL) if not good else s.circ(X,YY,r,HOL,'hole'+n,0)
        else: s.circ(X,YY,r,HOL,'',0); s.hit.pop()
    s.raw('</g>'); s.poly(edge,'none','',2.8); s.hit.pop()
joist(120,'Outer edge only',True); joist(1160,'Right through',False)
s.label('Sapwood',700,330,(610,206),'sapg',frm='l'); s.label('Heartwood',700,620,(420,640),'heart')
def note(ls,x):
    for i,t in enumerate(ls): s.text(t,x+W/2,990+i*68,52,'middle')
note(['Holes stay in the pale','outer wood. The middle','is often still sound'],120); note(['Tunnels everywhere and','the edges crumble. It','needs new timber'],1160)
s.finish(out(__file__))

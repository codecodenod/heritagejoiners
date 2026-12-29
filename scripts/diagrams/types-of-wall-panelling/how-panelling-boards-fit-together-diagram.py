import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1390,'Six ways panelling boards meet, seen from the end: square edge, tongue and groove, V joint, beaded, shiplap and shadow gap')
A,B=PAL['oak'],PAL['oak_light']; T=132; W=800
def grain(x0,x1,y,c):
    for k in range(4):
        cx=(x0+x1)/2; r=60+k*46
        q=[(cx+r*1.5*math.cos(a),y+T+36-r*.62*math.sin(a)) for a in np.linspace(.12,math.pi-.12,16)]
        q=[p for p in q if x0+12<p[0]<x1-12 and y+14<p[1]<y+T-8]
        run=[]
        for p in q+[None]:
            if p and (not run or abs(p[0]-run[-1][0])<60): run.append(p)
            else:
                if len(run)>1: s.raw('<path d="M'+'L'.join(f'{n1(a)} {n1(b)}' for a,b in run)+f'" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>')
                run=[p] if p else []
def joint(i,j,t,note,kind):
    x,y=50+i*900,50+j*450; s.text(t,x,y+50,62,'start',PAL['heading']); y+=95; c=x+W/2-20; x1=x+W
    s.rect(x,y+T+2,W,70,PAL['softwood'],'batten')
    a,b=46,88; tg=46                       # tongue
    face=4; L=[(x,y)]; R=[]
    if kind=='square': L+=[(c,y),(c,y+T),(x,y+T)]; R=[(c+7,y),(x1,y),(x1,y+T),(c+7,y+T)]
    elif kind=='ship': L+=[(c-10,y),(c-10,y+64),(c+84,y+64),(c+84,y+T),(x,y+T)]; R=[(c+10,y),(x1,y),(x1,y+T),(c+91,y+T),(c+91,y+58),(c+10,y+58)]
    else:
        v=34 if kind=='v' else 0; gap=52 if kind=='shadow' else 0; tl=tg+gap
        if kind=='bead':
            r=32; L+=[(c-2*r-14,y),(c-2*r-14,y+24),(c-2*r-4,y+24)]+[(c-r-2+r*math.cos(q),y+r-r*math.sin(q)) for q in np.linspace(math.pi*.94,0,18)]
        elif v: L+=[(c-v,y),(c,y+v)]
        else: L+=[(c,y)]
        L+=[(c,y+a),(c+tl,y+a),(c+tl,y+b),(c,y+b),(c,y+T),(x,y+T)]
        g=c+5+gap; R=([(g,y+v),(g+v,y)] if v else [(g,y)])+[(x1,y),(x1,y+T),(c+5,y+T),(c+5,y+b+4),(g+tg+8,y+b+4),(g+tg+8,y+a-4),(g,y+a-4)]
        if gap: R=[(g,y),(x1,y),(x1,y+T),(g,y+T),(g,y+b+4),(g+tg+8,y+b+4),(g+tg+8,y+a-4),(g,y+a-4)]
    s.poly(L,A,'left'+kind,3); s.poly(R,B,'right'+kind,3); grain(x,c-(110 if kind=='bead' else 40),y,PAL['grain']); grain(c+130,x1,y,'#cfa871')
    s.text(note,x,y+T+70+62,50); return x,y,c
joint(0,0,'Square edge','A gap shows if the boards shrink','square')
x,y,c=joint(1,0,'Tongue and groove','Hides the gap and the nail','tg')
s.poly([(c+10,y+40),(c+20,y+48),(c-52,y+T+58),(c-60,y+T+52)],PAL['metal'],'nail',1.6)
joint(0,1,'V joint','The V hides the joint','v')
joint(1,1,'Beaded','The bead hides the joint','bead')
joint(0,2,'Shiplap','Each board laps over the next','ship')
joint(1,2,'Shadow gap','A gap left on purpose','shadow')
s.finish(out(__file__))

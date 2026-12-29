import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
SASH=PAL['oak']; FR=PAL['softwood']; ST='#d8d0bf'; GL='#d5e3e6'; PUT=PAL['painted']; RED=PAL['trouble']
s=Svg(1800,1560,'The bottom half of a timber window from outside, with the places where rot starts marked in red')
x0,x1,y1=470,1330,1230; bot=y1-96; top=150; st=92; a,b=x0+84,x1-84; m=(x0+x1)/2
# broken-off top edge, frame, lower sash, sill
s.rect(x0,top,x1-x0,y1-top,PAL['mortar'],'joint',0)
s.rect(x0+8,top,76,bot-top,FR,'lining',2.6); s.rect(x1-84,top,76,bot-top,FR,'lining r',2.6)
s.rect(a,top,b-a,bot-top,SASH,'stile',2.6); s.rect(a+st,bot-150,b-a-2*st,150,SASH,'bottom rail',2.4)
for xa,xb in ((a+st,m-19),(m+19,b-st)):
    s.rect(xa,top,xb-xa,bot-150-top,PUT,'putty',2.2); s.rect(xa+20,top,xb-xa-40,bot-170-top,GL,'glass',2.2)
s.rect(m-19,top,38,bot-150-top,SASH,'bar',2.2)
s.poly([(x0-30,top-60),(x1+30,top-60),(x1+30,top)]+[(x,top+(26 if i%2 else 5)) for i,x in enumerate(np.linspace(x1,x0,18))]+[(x0-30,top)],s.bg,'',0)
s.poly([(x0+8,bot),(x1-8,bot),(x1,y1),(x0,y1)],PAL['joist'],'timber sill',2.6)
s.rect(x0-90,y1,x1-x0+180,120,ST,'stone sill',2.8); s.ln((x0-90,y1+24),(x1+90,y1+24),1.6,'#a79d88')
# rot, drawn as soft patches with a dark edge
def patch(edge,corners,n):   # the ragged edge is rounded off, the corners follow the timber
    for _ in range(3): edge=[edge[0]]+[q for (p,r) in zip(edge,edge[1:]) for q in ((.75*p[0]+.25*r[0],.75*p[1]+.25*r[1]),(.25*p[0]+.75*r[0],.25*p[1]+.75*r[1]))]+[edge[-1]]
    s.poly(edge+corners,RED,n,2)
patch([(x0+8,bot-126),(x0+34,bot-104),(x0+52,bot-66),(x0+84,bot-58)],[(x0+84,bot),(x0+8,bot)],'foot')
patch([(x1-8,bot-108),(x1-34,bot-92),(x1-56,bot-52),(x1-84,bot-46)],[(x1-84,bot),(x1-8,bot)],'foot r')
patch([(a+st-20,bot-150),(a+st+66,bot-150),(a+st+100,bot-106),(a+st+44,bot-92),(a+st+10,bot-52),(a+st-40,bot-70),(a+st-60,bot-128),(a+st-20,bot-150)],[],'joint rot')
patch([(b-st+20,bot-150),(b-st-58,bot-150),(b-st-92,bot-110),(b-st-36,bot-88),(b-st,bot-58),(b-st+44,bot-76),(b-st+60,bot-124),(b-st+20,bot-150)],[],'joint rot r')
patch([(x0+176,bot),(x0+200,bot+34),(x0+120,bot+38),(x0+78,bot+70),(x0+3,bot+66)],[(x0+7,bot)],'sill end')
patch([(x1-150,bot),(x1-176,bot+30),(x1-104,bot+40),(x1-60,bot+66),(x1-3,bot+62)],[(x1-7,bot)],'sill end r')
patch([(m-220,y1),(m-180,y1-26),(m-70,y1-18),(m+20,y1-30),(m+130,y1-16),(m+210,y1-28),(m+240,y1)],[],'under')
s.ln((a+st+24,bot-159),(m-26,bot-159),11,RED); s.ln((m+26,bot-159),(b-st-24,bot-159),11,RED)
s.hit.append(([(m+26,bot-168),(b-st-24,bot-168),(b-st-24,bot-150),(m+26,bot-150)],'cracked putty'))
s.label('Foot of lining',30,880,(x0+36,bot-40),'foot')
s.label('Sill end',30,1130,(x0+60,bot+34),'sill end')
s.label('Rail joint',1470,880,(b-st+10,bot-110),'joint rot r')
s.label('Putty line',1470,640,(m+150,bot-159),'cracked putty')
s.label('Under the sill',700,1500,(m,y1-10),'under')
s.finish(out(__file__))

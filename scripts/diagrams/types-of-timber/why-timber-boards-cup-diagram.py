import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1560,'Boards cut from different parts of a log and the shape each one takes as it dries. The bark side of a board goes hollow')
SAP,HE,G='#f4e7cb','#ead0a2','#c79a5c'; B=PAL['oak']
cx,cy,R=520,640,450
s.text('Where it was in the log',520,100,64,'middle',LEAD); s.text('What happens as it dries',1370,100,64,'middle',LEAD)
s.circ(cx,cy,R,'#8a6a45','bark',3); s.circ(cx,cy,R-20,SAP,'log',2)
def rings(col,lw): return ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{lw}"/>' for r in range(30,R-24,34))
s.raw(rings(G,2.4))
def piece(pts,nm,i):
    s.poly(pts,B,nm,3.4); d='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in pts)+'z'
    s.raw(f'<clipPath id="w{i}"><path d="{d}"/></clipPath><g clip-path="url(#w{i})">'+rings('#a5743c',3)+'</g>'); s.poly(pts,'none','',3.4); s.hit.pop()
piece([(cx-230,cy-340),(cx+230,cy-340),(cx+230,cy-255),(cx-230,cy-255)],'top',1)
piece([(cx-390,cy-40),(cx-30,cy-40),(cx-30,cy+40),(cx-390,cy+40)],'mid',2)
piece([(cx+120,cy+110),(cx+280,cy+110),(cx+280,cy+270),(cx+120,cy+270)],'post',3)
# results
def ghost(x,y,w,h): s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{LEAD}" stroke-width="3" stroke-dasharray="12 11"/>')
def curved(x,y,w,h,lift,sh):
    f=lambda t: lift*(2*t-1)**2; T=np.linspace(0,1,25)
    top=[(x+sh+(w-2*sh)*t,y+lift-f(t)) for t in T]; bot=[(x+sh*.4+(w-.8*sh)*t,y+lift-f(t)+h) for t in T[::-1]]; return top+bot
X=1120; Y=330
ghost(X,Y,500,96); p=curved(X,Y-20,500,92,46,16); s.poly(p,B,'cup',3.4)
d='M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in p)+'z'; s.raw(f'<clipPath id="cu"><path d="{d}"/></clipPath><g clip-path="url(#cu)">'+''.join(f'<ellipse cx="{X+250}" cy="{Y+640}" rx="{r*1.5:.0f}" ry="{r}" fill="none" stroke="#a5743c" stroke-width="3"/>' for r in range(480,700,32))+'</g>'); s.poly(p,'none','',3.4); s.hit.pop()
Y2=720; ghost(X,Y2,500,96); s.rect(X+10,Y2+9,480,78,B,'flat',3.4)
for k in range(14): s.raw(f'<path d="M{X+30+k*34} {Y2+86}q9 -38 0 -76" fill="none" stroke="#a5743c" stroke-width="3"/>')
Y3=1060; ghost(X+150,Y3,200,200); q=[(X+155,Y3+5),(X+323,Y3+27),(X+345,Y3+195),(X+177,Y3+173)]; s.poly(q,B,'dia',3.4)
s.raw(f'<clipPath id="di"><path d="M'+'L'.join(f'{a} {b}' for a,b in q)+f'z"/></clipPath><g clip-path="url(#di)">'+''.join(f'<circle cx="{X+20}" cy="{Y3-110}" r="{r}" fill="none" stroke="#a5743c" stroke-width="3"/>' for r in range(140,470,32))+'</g>'); s.poly(q,'none','',3.4); s.hit.pop()
s.label('Bark side goes hollow',1080,235,(X+250,Y+46),'cup'); s.label('Heart side',1230,545,(X+250,Y+104),'cup')
s.label('Stays nearly flat',1160,920,(X+250,Y2+70),'flat'); s.label('Square turns to diamond',1100,1370,(X+250,Y3+160),'dia')
s.label('Edge board',30,190,(cx-190,cy-300),'top'); s.label('Quarter-sawn board',40,1230,(cx-300,cy+20),'mid'); s.label('Square post',640,1330,(cx+200,cy+230),'post')
s.text('Dashed lines show the size before drying',900,1500,54,'middle',LEAD)
s.finish(out(__file__))

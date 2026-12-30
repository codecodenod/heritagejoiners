import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1060,'Oily rags screwed up in a bin can catch fire. Hang them flat outside to dry, or soak them in water and seal them in a bag')
RED=PAL['trouble']; RAG='#d8b98a'; RAIN=PAL['rain']
for x in (600,1200): s.ln((x,50),(x,1010),3,'#d9c8a8')
s.text('Never do this',300,110,68,'middle',RED); s.text('Hang them flat',900,110,68,'middle',LEAD); s.text('Or soak and seal',1500,110,68,'middle',LEAD)
# bin with balled rags
def wisp(x,y,h,lw=8):
    s.raw(f'<path d="M{x} {y}C{x-46} {y-h*.3:.0f} {x+46} {y-h*.6:.0f} {x} {y-h}" stroke="{RED}" stroke-width="{lw}" fill="none" stroke-linecap="round"/>')
for x,h in ((215,170),(300,220),(385,170)): wisp(x,430,h)
def rag(cx,cy,r,seed):
    import random; q=random.Random(seed); pts=[(cx+(r+q.uniform(-.16,.12)*r)*math.cos(t),cy+(r*.8+q.uniform(-.14,.12)*r)*math.sin(t)) for t in np.linspace(0,6.283,15)[:-1]]
    s.poly(pts,RAG,'rag')
    for k in range(4):
        a=q.uniform(0,6.28); s.ln((cx+r*.15*math.cos(a),cy+r*.1*math.sin(a)),(cx+r*.72*math.cos(a+.4),cy+r*.55*math.sin(a+.4)),2)
s.poly([(130,520),(470,520),(470,560),(130,560)],shade(PAL['metal'],.8),'bin')
rag(215,500,78,1); rag(385,500,78,2); rag(300,470,88,3)
s.poly([(120,530),(480,530),(445,850),(155,850)],'#8d8a84','bin')
for x in (195,265,335,405): s.ln((x,560),(300+(x-300)*.82,830),2)
s.rect(108,508,384,30,'#a5a29b','bin')
s.text('They heat up and',300,935,52,'middle'); s.text('can catch fire',300,1000,52,'middle')
# washing line
G=850
s.rect(640,G,520,14,PAL['underlay'],'grass',0); s.ln((640,G),(1160,G))
for x in (665,1115): s.rect(x,300,22,G-300,PAL['joist'],'post')
s.raw(f'<path d="M687 340Q900 372 1115 340" stroke="{LINE}" stroke-width="5" fill="none"/>')
for x in (712,846,980):
    y=355-abs(x+55-900)*.03; s.poly([(x,y),(x+110,y),(x+106,y+250),(x+58,y+262),(x+4,y+248)],RAG,'cloth')
    s.ln((x+36,y+30),(x+32,y+225),2,PAL['grain']); s.ln((x+76,y+24),(x+74,y+232),2,PAL['grain'])
    for px in (x+14,x+88): s.rect(px,y-20,11,40,PAL['oak'],'peg',1.8)
s.raw(f'<path d="M700 700C760 670 800 730 860 700S960 670 1020 700S1080 720 1100 700" stroke="{RAIN}" stroke-width="7" fill="none" stroke-linecap="round"/>')
s.raw(f'<path d="M720 760C780 730 820 790 880 760S980 730 1060 760" stroke="{RAIN}" stroke-width="7" fill="none" stroke-linecap="round"/>')
s.text('Outside, one deep,',900,935,52,'middle'); s.text('air all round them',900,1000,52,'middle')
# bucket and sealed bag
s.poly([(1240,560),(1470,560),(1440,850),(1270,850)],'#a5a29b','bucket'); s.poly([(1240,560),(1470,560),(1464,615),(1246,615)],RAIN,'water')
s.raw(f'<path d="M1240 560C1250 430 1460 430 1470 560" stroke="{LINE}" stroke-width="6" fill="none"/>')
s.poly([(1285,552),(1310,520),(1362,508),(1410,528),(1424,560),(1290,560)],RAG,'rag')
s.poly([(1545,600),(1530,850),(1745,850),(1730,600),(1662,560),(1612,560)],'#cfdde4','bag'); s.poly([(1604,560),(1586,500),(1636,520),(1690,498),(1670,560)],'#cfdde4','bag'); s.rect(1600,552,74,18,PAL['oak'],'tie')
s.poly([(1572,800),(1580,735),(1640,712),(1700,740),(1708,800),(1640,826)],shade(RAG,.92),'rag')
s.text('Wet through, tied up',1500,935,52,'middle'); s.text('and out of the house',1500,1000,52,'middle')
s.finish(out(__file__))

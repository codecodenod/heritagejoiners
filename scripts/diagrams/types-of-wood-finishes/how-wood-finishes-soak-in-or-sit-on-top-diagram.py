import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1500,'Six slices of wood showing how each finish works: oil soaks in, hard wax oil soaks in and leaves a skin, wax is a thin layer, varnish is a clear film, woodstain colours the wood and paint is a solid film')
W,D,H=1.0,.5,.42; OAK=PAL['oak']
def wave(z,amp,seed,x0=0,x1=W):
    r=random.Random(seed); return [(x,z+amp*(r.random()-.5)) for x in np.linspace(x0,x1,15)]
def block(o,name,note,soak=None,film=None,top=OAK,grain=True):
    s.text(name,o[0]+0,o[1]-500,66,'middle',LEAD); s.text(note,o[0],o[1]-430,48,'middle')
    s.cam(-24,24,470,(o[0]-167,o[1]))
    s.box((0,0,0),(W,D,H),OAK,'wood')
    if soak:
        col,depth=soak
        e=wave(H-depth,.05,name); s.poly([s.pr(V(x,0,z)) for x,z in e]+[s.pr(V(W,0,H)),s.pr(V(0,0,H))],col,'soak',0)
        g=wave(H-depth,.05,name+'b',0,D); s.poly([s.pr(V(0,y,z)) for y,z in g]+[s.pr(V(0,D,H)),s.pr(V(0,0,H))],shade(col,.86),'soak',0)
        s.face([V(0,0,H),V(W,0,H),V(W,D,H),V(0,D,H)],shade(col,1.12),'soak')
    for z in np.linspace(.05,H-.05,6): s.ln(s.pr(V(0.02,0,z)),s.pr(V(W-.02,0,z+.012)),1.6,PAL['grain'])
    for a,b in ((V(0,0,0),V(W,0,0)),(V(0,0,0),V(0,0,H)),(V(W,0,0),V(W,0,H)),(V(0,D,0),V(0,D,H)),(V(0,0,0),V(0,D,0)),(V(0,0,H),V(W,0,H)),(V(0,0,H),V(0,D,H))): s.ln(s.pr(a),s.pr(b))
    z=H
    if film: s.box((0,0,H),(W,D,H+film[1]),film[0],'film'); z=H+film[1]; 
    if grain:
        for y in (.08,.16,.25,.33,.42): s.ln(s.pr(V(.05,y,z)),s.pr(V(W-.05,y+.012,z)),1.8,shade(PAL['grain'],.9))
import random
block((310,630),'Oil','Soaks into the wood',soak=('#c58a48',.15))
block((900,630),'Hard wax oil','Soaks in, leaves a skin',soak=('#c58a48',.1),film=('#efd3a0',.03))
block((1490,630),'Wax','A thin, soft layer',film=('#f3dfb4',.022))
block((310,1390),'Varnish','A clear film on top',film=('#f0dcae',.07))
block((900,1390),'Woodstain','Colours it, grain shows',soak=('#a2583a',.12),film=('#b4694a',.018))
block((1490,1390),'Paint','A solid film, no grain',film=(PAL['underlay'],.075),grain=False)
s.ln((50,760),(1750,760),3,'#d9c8a8')
for x in (605,1195): s.ln((x,60),(x,1440),3,'#d9c8a8')
s.finish(out(__file__))

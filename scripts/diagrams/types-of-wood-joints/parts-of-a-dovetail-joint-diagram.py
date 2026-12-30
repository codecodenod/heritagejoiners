import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1350,'A dovetail joint at the corner of a drawer, pulled apart, with the tails, pins and half pins labelled')
A,B=PAL['oak'],PAL['oak_light']; G=PAL['grain']; xz=lambda u,v,w: V(u,w,v)
s.cam(-32,25,610,(690,1010)); t=.2; H=.96; g=.5; n=3; pt=H/n; a,b=.075,.026
def grain(p,q,n,step,lw=1.8):
    p,q,step=V(*p),V(*q),V(*step)
    for k in range(n):
        d=(q-p)*(.03+.05*((k*7)%5)); s.ln(s.pr(p+step*k+d),s.pr(q+step*k-d*.7),lw,G)
s.box((0,t,0),(t,1.12,H),A,'front'); grain((0,t,.07),(0,1.1,.07),10,(0,0,.092)); grain((.06,t,H),(.06,1.1,H),2,(.08,0,0))
def pin(z,name,half=0):
    q=[(0,z-a/2),(t,z-a/2-b),(t,z+a/2+b),(0,z+a/2)]
    if half==1: q=[(0,0),(t,0),(t,a/2+b),(0,a/2)]
    if half==2: q=[(0,H-a/2),(t,H-a/2-b),(t,H),(0,H)]
    s.ext(q,xz,0,t,A,name)
pin(0,'half',1); pin(pt,'pin'); pin(2*pt,'pin'); pin(H,'half',2)
L=1.3; pr=[(L,0),(L,H),(t,H)]
for k in range(n,0,-1): pr+=[(t,k*pt-a/2-b),(0,k*pt-a/2),(0,(k-1)*pt+a/2),(t,(k-1)*pt+a/2+b)]
s.ext(pr+[(t,0)],xz,-g-t,-g,B,'tail'); grain((t+.06,-g-t,.07),(L-.02,-g-t,.07),10,(0,0,.092)); grain((t+.05,-g-t+.06,H),(L-.02,-g-t+.06,H),2,(0,.08,0))
s.label('Drawer front',90,170,V(0,.75,.7),'front')
s.label('Half pin',760,170,V(.1,0,H),'half')
s.label('Pin',300,1240,V(.1,0,pt),'pin')
s.label('Drawer side',1290,170,V(.95,-g-t,.8),'tail')
s.label('Tail',1130,1290,V(.12,-g-t,.16),'tail')
s.finish(out(__file__))

import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
import random; random.seed(3)
s=Svg(1800,1130,'A slice through a piece of timber showing the life cycle of woodworm: eggs in a crack, a grub tunnelling, the change near the surface and the beetle leaving by an exit hole')
W=PAL['softwood']; DUST='#f3e3bd'; HOL='#5b3d22'; BUG='#6a4327'; GRUB='#fffaf0'; T,B=340,860
s.rect(60,T,1680,B-T,W,'timber',2.8)
for i in range(1,9):
    y=T+i*58; a=random.uniform(-16,16); s.raw(f'<path d="M64 {y}C500 {y+a:.0f} 1200 {y-a:.0f} 1736 {y+a/2:.0f}" stroke="{PAL["grain"]}" stroke-width="2" fill="none"/>')
def tube(ctrl,w0,w1,fill,name):
    c=np.array(ctrl,float); P=[]
    for i in range(1,len(c)-2):
        for u in np.linspace(0,1,14,endpoint=i==len(c)-3): P.append(.5*((2*c[i])+(c[i+1]-c[i-1])*u+(2*c[i-1]-5*c[i]+4*c[i+1]-c[i+2])*u*u+(3*c[i]-c[i-1]-3*c[i+1]+c[i+2])*u**3))
    P=np.array(P); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.c_[-d[:,1],d[:,0]]; w=np.linspace(w0,w1,len(P))[:,None]/2
    s.poly([tuple(p) for p in np.r_[P+n*w,(P-n*w)[::-1]]],fill,name); return P
def specks(P,w,k):
    for _ in range(k):
        x,y=P[random.randrange(4,len(P)-2)]; s.raw(f'<circle cx="{x+random.uniform(-w,w):.0f}" cy="{y+random.uniform(-w,w):.0f}" r="3.6" fill="#c9a869"/>')
# crack with eggs
s.poly([(214,T),(262,T),(246,T+70),(236,T+112),(228,T+70)],HOL,'crack')
for x,y in ((236,T+66),(241,T+44),(231,T+30),(247,T+20)): s.raw(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="12" fill="{GRUB}" stroke="{LINE}" stroke-width="1.8"/>')
s.hit.append(([(222,T+10),(258,T+10),(250,T+80),(228,T+80)],'eggs'))
# first tunnel, packed with dust, with a grub at the working end
P=tube([(200,T+60),(240,T+116),(330,T+250),(480,T+330),(620,T+300),(760,T+330),(860,T+330),(900,T+330)],10,70,DUST,'tunnel'); specks(P[8:-14],14,80)
s.circ(880,T+330,70,HOL,'end',2.4)
def grub(cx,cy,r):
    A=np.linspace(math.radians(150),math.radians(395),30); w=np.concatenate([np.linspace(8,15,15),np.linspace(15,13,15)])
    o=[(cx+(r+k)*math.cos(a),cy+(r+k)*math.sin(a)) for a,k in zip(A,w)]; i=[(cx+(r-k)*math.cos(a),cy+(r-k)*math.sin(a)) for a,k in zip(A,w)]
    s.poly(o+i[::-1],GRUB,'grub',2.6)
    for j in range(4,28,4): s.ln(o[j],i[j],1.8)
    e=A[-1]; s.circ(cx+r*math.cos(e+.2),cy+r*math.sin(e+.2),13,BUG,'head',2)
grub(880,T+330,43)
# second tunnel, up to a chamber just under the surface
P=tube([(880,B-40),(930,B-70),(1040,B-150),(1110,T+210),(1130,T+110),(1130,T+60)],40,74,DUST,'tunnel2'); specks(P[3:-10],14,46)
s.raw(f'<ellipse cx="1130" cy="{T+84}" rx="50" ry="66" fill="{HOL}" stroke="{LINE}" stroke-width="2.4"/>')
s.poly([(1130+30*math.cos(a),T+86+50*math.sin(a)) for a in np.linspace(0,6.28,30)],'#f0dcb4','pupa')
for k in (-16,4,22): s.ln((1106,T+86+k),(1154,T+86+k),1.8)
s.circ(1130,T+50,15,'#e0c493','pupa',2)
# third tunnel, open at the top, with the beetle outside
P=tube([(1290,B-30),(1340,B-60),(1430,B-170),(1470,T+190),(1478,T+70),(1478,T),(1478,T-40)],40,66,DUST,'exit'); specks(P[3:-42],13,30)
tube([(1440,T+270),(1462,T+210),(1474,T+130),(1478,T),(1478,T-40)],63,66,HOL,'open')
s.poly([(1388,T),(1402,T-22),(1424,T-34),(1442,T-16),(1444,T)],DUST,'pile'); 
# beetle, side on, walking off to the right
bx,by=1610,T-62
for dx,k in ((-46,-16),(0,0),(44,18)): s.ln((bx+dx,by+26),(bx+dx+k-12,by+46),5,BUG); s.ln((bx+dx+k-12,by+46),(bx+dx+k,by+62),5,BUG)
s.poly([(bx+46+88*math.cos(a)*(1 if math.cos(a)>0 else 1.4)-40,by+42*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,24)]+[(bx+82,by+30),(bx-100,by+30)],'#7d5231','beetle',2.6)
for k in (8,20): s.ln((bx-100+k*1.2,by+k-6),(bx+50,by+k-10),1.8)
s.poly([(bx+50,by+30),(bx+48,by-34),(bx+78,by-40),(bx+108,by-14),(bx+112,by+30)],BUG,'beetle',2.6); s.circ(bx+112,by+20,14,BUG,'beetle',2.4)
s.ln((bx+118,by+10),(bx+146,by-12),4,BUG)
s.label('Eggs in a crack',60,230,(238,T+44),'eggs'); s.label('Pupa',1070,230,(1130,T+100),'pupa'); s.label('Beetle',1500,170,(1580,by-10),'beetle')
s.label('Tunnel packed with dust',60,1010,(480,T+331),'tunnel'); s.label('Grub',830,1010,(840,T+344),'grub'); s.label('Exit hole',1400,1010,(1476,T+70),'open')
s.finish(out(__file__))

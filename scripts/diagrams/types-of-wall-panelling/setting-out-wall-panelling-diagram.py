import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1690,'The same wall panelled twice. Started from one end it finishes with a thin strip and stiles land on the sockets. Set out first, the panels are even and line up with the window')
k=.4; X0=40; P=PAL['oak']; PN=PAL['oak_light']; RED=PAL['trouble']; L=4300; ST=90
def wall(Y,st,bad):
    G=Y+600; X=lambda mm: X0+mm*k; Z=lambda mm: G-mm*k
    s.rect(X0,Y,L*k,600,PAL['plaster'],'wall')
    a,b=1403,2897                                     # window sides
    s.rect(X(a),Y,(b-a)*k,Z(1090)-Y,PAL['painted'],'window frame'); 
    for c in (0,1): w=(b-a)*k/2; s.rect(X(a)+c*w+18,Y+0,w-30,Z(1090)-Y-24,'#d5e2e6','glass',2)
    s.rect(X(a)-14,Z(1090)-6,(b-a)*k+28,24,PAL['painted'],'sill')
    s.rect(X0,Z(1000),L*k,1000*k,P,'frame')
    for m,n in zip(st,st[1:]):
        w=(n-m-ST)*k; q=(X(m+ST),Z(910),w,(910-290)*k); s.rect(*q,PN,'thin' if w<90 else 'panel',2)
        if w>90: s.rect(q[0]+18,q[1]+18,w-36,q[3]-36,PN,'panel',1.6)
    for m in st: s.ln((X(m),Z(910)),(X(m),Z(290)),1.8) if m else None; s.ln((X(m+ST),Z(910)),(X(m+ST),Z(290)),1.8) if m<L-ST else None
    for m in st: s.hit.append(([(X(m),Z(910)),(X(m+ST),Z(910)),(X(m+ST),Z(290)),(X(m),Z(290))],'stile'))
    s.rect(X0-3,Z(1030),L*k+6,16,P,'capping'); s.rect(X0,Z(170),L*k,170*k,PN,'skirting'); s.rect(X0-10,G,L*k+20,22,PAL['deck'],'floor')
    for c in (1625,3205):
        s.rect(X(c)-36,Z(450)-21,72,42,'#fffdf7','socket',3)
        for d in (-18,18):
            for e,f in ((0,-9),(-6,6),(6,6)): s.rect(X(c)+d+e-2.5,Z(450)+f-3,5,6,LINE,'socket',0)
        if bad: s.raw(f'<circle cx="{n1(X(c))}" cy="{n1(Z(450))}" r="58" fill="none" stroke="{RED}" stroke-width="7"/>')
    if bad: s.raw(f'<path d="M{n1(X(4022))} {n1(Z(935))}H{n1(X(4228))}V{n1(Z(262))}H{n1(X(4022))}z" fill="none" stroke="{RED}" stroke-width="7"/>')
    return X,Z
s.text('Started from one end',40,90,68,'start',PAL['heading'])
X,Z=wall(120,[0,790,1580,2370,3160,3950,4210],True)
s.label('Socket on a stile',560,820,(X(1625),Z(415)),'socket'); s.label('Thin strip left over',1250,820,(X(4125),Z(330)),'thin')
p=(L-7*ST)/6+ST
s.text('Set out before anything is cut',40,930,68,'start',PAL['heading'])
X,Z=wall(960,[p*i for i in range(7)],False)
s.label('Even panels',90,1660,(X(400),Z(370)),'panel'); s.label('Socket inside a panel',500,1660,(X(1625),Z(415)),'socket'); s.label('Lines up with window',1180,1660,(X(2852),Z(500)),'stile')
s.finish(out(__file__))

"""Drawing tool for the labelled SVG diagrams on the guides. Read README.md in this folder first."""
import math, os, pathlib, numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
ROOT=pathlib.Path(__file__).resolve().parents[2]
F=TTFont(ROOT/'node_modules/@fontsource/source-serif-4/files/source-serif-4-latin-600-normal.woff')
GS=F.getGlyphSet(); CM=F.getBestCmap(); UPM=F['head'].unitsPerEm; HM=F['hmtx']
V=lambda *a: np.array(a,float)
def out(src):
    """Where a drawing is saved: same folder and file name as its source, under public/images/guides/."""
    p=pathlib.Path(src).resolve(); d=pathlib.Path(os.environ.get('DIAGRAM_OUT') or ROOT/'public/images/guides')/p.parent.name
    d.mkdir(parents=True,exist_ok=True); return str(d/(p.stem+'.svg'))
INK='#1a1814'; LINE='#3a2818'; LEAD='#7e5630'; BG='#fbf7ee'
# House colours. New drawings take their colours from here, so oak is always the same oak.
PAL=dict(oak='#dcae74', oak_light='#ecc994', softwood='#ecd9b4', joist='#dcb67e', new_timber='#ecd0a0', old_timber='#a98a63', wall_plate='#b98a52',
    painted='#fffaf0', plaster='#efe5d3', plasterboard='#e9e6df', brick='#c98a6d', mortar='#a86d52', concrete='#cfc9bc', deck='#e6d6b4',
    underlay='#9fb08c', membrane='#2f2e2c', metal='#4a463f', fibreboard='#a5825a', grain='#b58d58', trouble='#a63a22', heading='#7e5630',
    zone_ok='#7f9a6b', zone_other='#c99a4a', rain='#8fb0c4')
def n1(v):
    s=f'{v:.1f}'; return s[:-2] if s.endswith('.0') else s
def tw(t,size): return sum(HM[CM[ord(c)]][0] for c in t)*size/UPM
def tpath(t,x,y,size):
    k=size/UPM; out=[]
    for c in t:
        g=CM[ord(c)]; pen=SVGPathPen(GS,ntos=n1); GS[g].draw(TransformPen(pen,(k,0,0,-k,x,y))); out.append(pen.getCommands()); x+=HM[g][0]*k
    return ''.join(out)
def shade(h,f):
    c=[int(h[i:i+2],16) for i in (1,3,5)]; f=min(f,250/max(c)); return '#'+''.join(f'{max(0,min(255,round(v*f))):02x}' for v in c)
class Svg:
    def __init__(s,W,H,title,bg=BG): s.W,s.H=W,H; s.title=title; s.el=[]; s.hit=[]; s.lab=[]; s.bg=bg
    def poly(s,pts,fill,name='',lw=2.4,line=LINE):
        d='M'+'L'.join(f'{n1(x)} {n1(y)}' for x,y in pts)+'z'
        s.el.append(f'<path d="{d}" fill="{fill}"'+(f' stroke="{line}" stroke-width="{lw}" stroke-linejoin="round"' if lw else '')+'/>'); s.hit.append((pts,name))
    def rect(s,x,y,w,h,fill,name='',lw=2.4): s.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],fill,name,lw)
    def ln(s,a,b,lw=2.4,col=LINE,dash=None): s.el.append(f'<path d="M{n1(a[0])} {n1(a[1])}L{n1(b[0])} {n1(b[1])}" stroke="{col}" stroke-width="{lw}" stroke-linecap="round" fill="none"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def raw(s,x): s.el.append(x)
    def text(s,t,x,y,size=56,a='start',col=INK):
        w=tw(t,size); x0=x-(0 if a=='start' else w/2 if a=='middle' else w); s.raw(f'<path d="{tpath(t,x0,y,size)}" fill="{col}"/>')
        if x0<15 or x0+w>s.W-15: print('TEXT EDGE',t,round(x0),round(x0+w))
    def circ(s,x,y,r,fill,name='',lw=2.4):
        s.el.append(f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{n1(r)}" fill="{fill}" stroke="{LINE}" stroke-width="{lw}"/>'); s.hit.append(([(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,6.28,24)],name))
    def at(s,x,y):
        for pts,nm in reversed(s.hit):
            c=False; j=len(pts)-1
            for i in range(len(pts)):
                (xi,yi),(xj,yj)=pts[i],pts[j]
                if (yi>y)!=(yj>y) and x<(xj-xi)*(y-yi)/(yj-yi)+xi: c=not c
                j=i
            if c: return nm
    def cam(s,az,el,scale,o):
        a,e=math.radians(az),math.radians(el); s.sc,s.o=scale,o
        s.r=V(math.cos(a),math.sin(a),0); s.toc=V(math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)); s.u=np.cross(s.toc,s.r)
    def pr(s,p): p=np.asarray(p,float); return (s.o[0]+s.sc*float(p@s.r),s.o[1]-s.sc*float(p@s.u))
    def face(s,q,col,name='',lw=2.4): s.poly([s.pr(p) for p in q],col,name,lw)
    def solid(s,A,B,col,name='',lw=2.4):
        A=[np.asarray(p,float) for p in A]; B=[np.asarray(p,float) for p in B]; c=(sum(A)+sum(B))/(2*len(A)); n=len(A)
        for q in [A,B]+[[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n)]:
            nn=np.cross(q[1]-q[0],q[2]-q[1]); nn=nn/np.linalg.norm(nn)
            if nn@(sum(q)/len(q)-c)<0: nn=-nn
            if nn@s.toc<=1e-6: continue
            s.face(q,shade(col,1+.13*max(0,nn[2])-.14*abs(nn[0])),name,lw)
    def box(s,lo,hi,col,name='',lw=2.4,f=lambda p:p):
        x0,y0,z0=lo;x1,y1,z1=hi
        s.solid([f(V(x0,y0,z0)),f(V(x1,y0,z0)),f(V(x1,y1,z0)),f(V(x0,y1,z0))],[f(V(x0,y0,z1)),f(V(x1,y0,z1)),f(V(x1,y1,z1)),f(V(x0,y1,z1))],col,name,lw)
    def ext(s,prof,f,a,b,col,name='',lw=2.4):
        """Any shape pushed through from a to b, notches and all. f(u,v,w) places profile point (u,v) at depth w."""
        n=len(prof); P=[V(*p) for p in prof]; sg=1 if sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n))>0 else -1; fs=[]
        F=lambda p,w: np.asarray(f(p[0],p[1],w),float)
        def tint(m): return shade(col,1+.13*max(0,m[2])-.14*abs(m[0]))
        for i in range(n):
            p,q=P[i],P[(i+1)%n]; o=V(q[1]-p[1],p[0]-q[0])*sg; o=o/np.linalg.norm(o); m=F(p+o,a)-F(p,a); m=m/np.linalg.norm(m)
            if m@s.toc>1e-6: fs.append((float((F(p,a)+F(q,a)+F(p,b)+F(q,b))@s.toc),[F(p,a),F(q,a),F(q,b),F(p,b)],m))
        for _,q,m in sorted(fs,key=lambda t:t[0]): s.face(q,tint(m),name,lw)
        m=F(P[0],a)-F(P[0],b); m=m/np.linalg.norm(m); w=a if m@s.toc>0 else b
        s.face([F(p,w) for p in P],tint(m if w==a else -m),name,lw)
    def cyl(s,p0,p1,r,col,name='',lw=2.4):
        """A round bar from p0 to p1: a dowel or a peg."""
        p0,p1=np.asarray(p0,float),np.asarray(p1,float); d=(p1-p0)/np.linalg.norm(p1-p0); e=np.cross(d,V(0,0,1) if abs(d[2])<.9 else V(1,0,0)); e/=np.linalg.norm(e); g=np.cross(d,e)
        c=[[s.pr(p+r*(math.cos(t)*e+math.sin(t)*g)) for t in np.linspace(0,2*math.pi,25)[:-1]] for p in (p0,p1)]
        pts=sorted(set((round(x,2),round(y,2)) for k in c for x,y in k))
        def chain(q):
            h=[]
            for t in q:
                while len(h)>1 and (h[-1][0]-h[-2][0])*(t[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(t[0]-h[-2][0])<=0: h.pop()
                h.append(t)
            return h[:-1]
        s.poly(chain(pts)+chain(pts[::-1]),shade(col,.95),name,lw); s.poly(c[0] if -d@s.toc>0 else c[1],shade(col,1.05),name,lw)
    def label(s,t,x,y,p,part,a='start',frm=None,size=56): s.lab.append((t,x,y,p,part,a,frm,size))
    def finish(s,path):
        ok=True; L1=[];D=[];T=[];B=[]
        for t,x,y,p,part,a,frm,size in s.lab:
            q=s.pr(p) if len(p)==3 else p; w=tw(t,size); x0=x-(0 if a=='start' else w/2 if a=='middle' else w)
            got=s.at(*q)
            if got!=part: ok=False; print('MISS',t,'want',part,'got',got,[round(v) for v in q])
            top,bot=y-size*.72,y+size*.2; bb=(x0,top,x0+w,bot)
            if x0<20 or x0+w>s.W-20 or top<15 or bot>s.H-10: ok=False; print('EDGE',t,[round(v) for v in bb])
            for (t2,b2) in B:
                if bb[0]<b2[2] and b2[0]<bb[2] and bb[1]<b2[3] and b2[1]<bb[3]: ok=False; print('OVERLAP',t,t2)
            B.append((t,bb)); g=14; cy=(top+bot)/2-2
            if frm is None: frm='b' if q[1]>bot+50 else 't' if q[1]<top-50 else 'r' if q[0]>x0+w else 'l'
            cx=min(max(q[0],x0+22),x0+w-22)
            st={'b':(cx,bot+g-4),'t':(cx,top-g),'r':(x0+w+g,cy),'l':(x0-g,cy)}[frm]
            L1.append(f'M{n1(st[0])} {n1(st[1])}L{n1(q[0])} {n1(q[1])}'); D.append(q); T.append(tpath(t,x0,y,size))
        o=s.el+[f'<path d="{"".join(L1)}" stroke="#fffdf7" stroke-width="10" fill="none"/>',f'<path d="{"".join(L1)}" stroke="{LEAD}" stroke-width="4.5" fill="none"/>'] if L1 else list(s.el)
        o+=[f'<circle cx="{n1(x)}" cy="{n1(y)}" r="12.5" fill="{LEAD}" stroke="#fffdf7" stroke-width="4"/>' for x,y in D]
        if T: o.append(f'<path d="{"".join(T)}" fill="{INK}" stroke="{s.bg}" stroke-width="9" stroke-linejoin="round" paint-order="stroke"/>')
        out=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W} {s.H}" width="{s.W}" height="{s.H}" role="img"><title>{s.title}</title><path fill="{s.bg}" d="M0 0h{s.W}v{s.H}H0z"/>'+''.join(o)+'</svg>'
        open(path,'w').write(out); print(path.split('/')[-1],'ok' if ok else 'PROBLEMS',len(out)//1024,'KB')
def shots(files,out,w=900):
    from playwright.sync_api import sync_playwright
    h='<body style="margin:0;background:#888;display:flex;gap:10px;align-items:flex-start">'+''.join(f'<img src="file://{f}" style="width:{w}px">' for f in files)
    open(out+'.html','w').write(h)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':(w+10)*len(files),'height':600}); pg.goto('file://'+out+'.html'); pg.wait_for_timeout(300); pg.screenshot(path=out,full_page=True); b.close()

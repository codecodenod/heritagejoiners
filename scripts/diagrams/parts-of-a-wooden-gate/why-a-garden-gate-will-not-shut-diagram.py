import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1330,'Three gates that will not shut: one has dropped on its hinges, one is on a post that leans, and one has swollen')
BO=PAL['oak']; SW=PAL['new_timber']; LE=PAL['oak_light']; PO=PAL['joist']; MET=PAL['metal']; RED=PAL['trouble']; G=1040
def gate(ox,mode):
    x,y,w,h=ox+92,300,346,690; f=44
    if mode=='lean':
        k=62/(G-230); T=lambda px,py:(px+k*(G-py),py)
    else: T=lambda px,py:(px,py)
    if mode=='drop': q=lambda a,b:(x+a,y+b+50*a/w)
    elif mode=='lean': q=lambda a,b:T(x+a,y+b+a*.075)
    else: w=372; q=lambda a,b:(x+a,y+b)
    s.poly([T(ox+16,230),T(ox+72,230),T(ox+72,G),T(ox+16,G)],PO,'hanging post'); s.rect(ox+464,230,56,G-230,PO,'closing post')
    R=lambda a,b,c,d,col,n: s.poly([q(a,b),q(c,b),q(c,d),q(a,d)],col,n)
    for i in range(5): R(i*w/5,0,(i+1)*w/5,h,BO,'board')
    s.poly([q(f+4,h-104),q(f+80,h-104),q(w-f-4,f),q(w-f-80,f)],LE,'brace'); R(f,0,w-f,f,SW,'rail'); R(f,h-104,w-f,h-60,LE,'ledge'); R(0,0,f,h,SW,'stile'); R(w-f,0,w,h,SW,'closing stile')
    for b in (22,h-82):
        o=q(0,b); p=T(ox+44,o[1]); s.rect(p[0]-13,o[1]-36,26,72,MET,'hinge',2); e=q(140,b); s.poly([(p[0]+13,o[1]-13),(e[0],e[1]-5),(e[0]+8,e[1]),(e[0],e[1]+5),(p[0]+13,o[1]+13)],MET,'hinge',2)
    s.rect(ox,G,536,32,PAL['concrete'],'ground')
    return q,w,h
def ring(p,r=36): s.raw(f'<circle cx="{n1(p[0])}" cy="{n1(p[1])}" r="{r}" fill="none" stroke="{RED}" stroke-width="7"/>')
A,B,C=30,632,1234
for t,x in (('Gate has dropped',A),('Post is leaning',B),('Gate has swollen',C)): s.text(t,x,110,56,'start',PAL['heading'])
q,w,h=gate(A,'drop'); ring((q(w,h)[0]-8,G-2)); s.text('Drags at the far corner',A,1180,46); s.text('Wide gap at the top',A,1245,46)
q,w,h=gate(B,'lean'); ring((q(w,30)[0]+4,q(w,30)[1])); s.text('Hits the other post',B,1180,46); s.text('at the top',B,1245,46)
q,w,h=gate(C,'swell'); s.raw(f'<path d="M{C+464-3} {300}V{990}" stroke="{RED}" stroke-width="12" fill="none"/>'); s.text('Tight all the way down',C,1180,46); s.text('Worse in wet weather',C,1245,46)
s.finish(out(__file__))

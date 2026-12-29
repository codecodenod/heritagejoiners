import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,1420,'Two gates with the hinges on the left. In one the brace starts at the bottom hinge and holds the gate up. In the other it runs the wrong way and the gate has dropped')
BO=PAL['oak']; SW=PAL['new_timber']; LE=PAL['oak_light']; PO=PAL['joist']; MET=PAL['metal']; RED=PAL['trouble']; G=1210
def gate(ox,good):
    x,y,w,h=ox+120,330,500,830; drop=0 if good else 50; f=58
    q=lambda a,b:(x+a,y+b+drop*a/w)
    R=lambda a,b,c,d,col,n: s.poly([q(a,b),q(c,b),q(c,d),q(a,d)],col,n)
    s.rect(ox+30,250,72,G-250,PO,'post'); s.rect(ox+660,250,72,G-250,PO,'closing post')
    s.rect(ox,G,770,34,PAL['concrete'],'ground')
    for i in range(6): R(i*w/6,0,(i+1)*w/6,h,BO,'board')
    if good: s.poly([q(f+6,h-120),q(f+110,h-120),q(w-f-6,f),q(w-f-110,f)],LE,'brace',2.8)
    else: s.poly([q(f+6,f),q(f+110,f),q(w-f-6,h-120),q(w-f-110,h-120)],'#e3a48d','brace',2.8)
    R(f,0,w-f,f,SW,'rail'); R(f,h-120,w-f,h-62,SW,'ledge'); R(0,0,f,h,SW,'stile'); R(w-f,0,w,h,SW,'stile r')
    for b in (f/2,h-91):
        s.rect(ox+46,y+b-46,34,92,MET,'hinge plate',2); s.poly([q(-22,b-17),q(190,b-7),q(200,b),q(190,b+7),q(-22,b+17)],MET,'hinge' if b<100 else 'low hinge',2)
    return x,y,w,h,q
def arrow(a,b,col,w=26):
    a,b=V(*a),V(*b); d=(b-a)/np.linalg.norm(b-a); n=V(-d[1],d[0]); m=b-d*w*1.9
    s.poly([tuple(p) for p in (a+n*w*.42,m+n*w*.42,m+n*w,b,m-n*w,m-n*w*.42,a-n*w*.42)],col,'arrow',2)
A,B=40,960
s.text('Right way',A,95,70,'start',PAL['heading']); s.text('Wrong way',B,95,70,'start',RED)
x,y,w,h,q=gate(A,True)
arrow((x+w-29,205),(x+w-29,315),PAL['heading']); u=lambda t:(x+116+268*t,y+710-652*t); arrow(u(.74),u(.26),PAL['heading'],24)
s.text('Weight',x+w-70,195,52,'end')
x,y,w,h,q=gate(B,False)
arrow((x+w-29,205),(x+w-29,345),RED); s.text('Weight',x+w-70,195,52,'end')
s.raw(f'<circle cx="{x+w-14}" cy="{G-4}" r="34" fill="none" stroke="{RED}" stroke-width="7"/>')
s.label('Brace starts here',A+10,1370,(A+120+58+45,330+830-128),'brace')
s.label('Drops and drags',B+190,1370,(x+w-29,G-14),'stile r')
s.finish(out(__file__))

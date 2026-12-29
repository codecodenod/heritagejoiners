import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
SASH=PAL['oak']; FR=PAL['softwood']; MET=PAL['metal']; GL='#d5e3e6'; RED=PAL['trouble']; ROPE='#fffaf0'
s=Svg(1800,1440,'Three sliding sashes compared: hung on cords and weights, with a broken cord, and on spring balances')
Y0,Y1=230,1180; O=290; SH=440
def rope(*p):
    for w,c in ((13,LINE),(8,ROPE)):
        for a,b in zip(p,p[1:]): s.ln(a,b,w,c)
def weight(x,y): s.poly([(x-22,y+18),(x-10,y),(x+10,y),(x+22,y+18),(x+22,y+230),(x-22,y+230)],MET,'weight')
def light(x,y,fn=lambda a,b:(a,b)):
    q=lambda *p:[fn(a,b) for a,b in p]; w=O-12; x+=6
    s.poly(q((x,y),(x+w,y),(x+w,y+SH),(x,y+SH)),SASH,'sash',2.8)
    s.poly(q((x+46,y+40),(x+w-46,y+40),(x+w-46,y+SH-78),(x+46,y+SH-78)),GL,'glass',2.2)
def frame(x,title,box):
    b=84 if box else 0; t=26; L=x+(500-O)/2; Rr=L+O
    s.text(title,x+250,130,64,'middle')
    s.rect(L-t-b,Y0-t,O+2*(t+b),t,FR,'head',2.8)
    if box:
        for a in (L-t-b,Rr+t): s.rect(a,Y0,b,Y1-Y0,'#f3ead8','box',2.4)
        s.rect(L-t-b-10,Y0-t,10,Y1-Y0+t,PAL['old_timber'],'back',2); s.rect(Rr+t+b,Y0-t,10,Y1-Y0+t,PAL['old_timber'],'back',2)
    s.rect(L-t,Y0,t,Y1-Y0,PAL['new_timber'],'stile',2.6); s.rect(Rr,Y0,t,Y1-Y0,PAL['new_timber'],'stile',2.6)
    s.rect(L-t-b-20,Y1,O+2*(t+b+20),36,PAL['joist'],'sill',2.8)
    return L,Rr,t,b
def note(ls,x):
    for i,l in enumerate(ls): s.text(l,x+250,1320+i*64,50,'middle')
def pulley(x): s.circ(x,Y0+64,28,'#b9b2a4','pulley',2.6); s.circ(x,Y0+64,7,MET,'pulley',0)
# 1 cords and weights
L,Rr,t,b=frame(60,'Cords and weights',True); ys=520; light(L,ys)
for e,d in ((L,-1),(Rr,1)):
    px=e+d*t/2; wx=e+d*(t+b/2); rope((e-d*8,ys+96),(e-d*8,Y0+64)); rope((wx,Y0+64),(wx,760)); pulley(px+d*2); rope((e-d*8,Y0+62),(px-d*2,Y0+38),(px+d*12,Y0+36),(wx-d*8,Y0+46),(wx,Y0+68)); weight(wx,760)
note(['The weights balance','the sash'],60)
# 2 broken cord: the sash has dropped on one side
L,Rr,t,b=frame(650,'Broken cord',True); A=math.radians(-3.2); cx,cy=L+O/2,Y1-SH/2-14
rot=lambda x,y:(cx+(x-cx)*.965*math.cos(A)-(y-cy)*math.sin(A),cy+(x-cx)*.965*math.sin(A)+(y-cy)*math.cos(A))
light(L,Y1-SH-14,rot)
e,d=Rr,1; px=e+t/2; wx=e+t+b/2; ys=Y1-SH-30
rope((e-8,ys+96),(e-8,Y0+64)); rope((wx,Y0+64),(wx,560)); pulley(px+2); rope((e-8,Y0+62),(px-2,Y0+38),(px+12,Y0+36),(wx-8,Y0+46),(wx,Y0+68)); weight(wx,560)
e,d=L,-1; px=e-t/2; wx=e-t-b/2; pulley(px-2); weight(wx,Y1-236); rope((wx,Y1-236),(wx+14,Y1-300),(wx-6,Y1-352))
rope((L+16,Y1-SH+90),(L+16,Y1-SH-30),(L+26,Y1-SH-96))
for x,y in ((wx-6,Y1-352),(L+26,Y1-SH-96)):
    for q in (-12,0,12): s.ln((x+q*.3,y+4),(x+q,y-24),6,RED)
note(['One side drops and','the sash jams'],650)
# 3 spring balances
L,Rr,t,b=frame(1240,'Spring balances',False); ys=520; light(L,ys)
for e,d in ((L,1),(Rr,-1)):
    x=e+d*17; s.rect(x-4,ys+20,8,SH-20,'#c9c3b6','rod',1.8)
    for y in range(840,ys+SH-14,22): s.ln((x-5,y+9),(x+5,y),3,MET)
    s.rect(x-13,Y0+6,26,600,'#b9b2a4','balance',2.6); s.circ(x,Y0+26,5,MET,'balance',0); s.rect(x-15,ys+SH-14,30,14,MET,'foot',2)
note(['Sprung tubes, and','no weight box'],1240)
s.finish(out(__file__))

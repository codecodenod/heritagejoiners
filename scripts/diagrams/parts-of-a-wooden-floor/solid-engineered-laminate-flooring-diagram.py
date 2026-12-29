import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
OAK='#d9a566'; LT='#ecd2a2'; DK='#cda873'; HDF='#a5825a'
s=Svg(1800,1500,'Solid wood, engineered wood and laminate boards compared, seen from the end')
L,W=60,1000; LX=1200
def board(y,h,layers,title):
    s.text(title,L,y-34,68,col='#7e5630'); t=h*.38; b=h*.64
    yy=y
    for f,col,n in layers:
        hh=f*h; s.rect(L,yy,W,hh,col,n,2.2); yy+=hh
    # groove on the left, tongue on the right
    s.rect(L-2,y+t,34,b-t,BG,'groove',0); s.ln((L,y+t),(L+32,y+t),2.4); s.ln((L+32,y+t),(L+32,y+b),2.4); s.ln((L+32,y+b),(L,y+b),2.4)
    mid=[c for f,c,n in layers][len(layers)//2]; s.rect(L+W,y+t+3,30,b-t-6,mid,'tongue',2.2)
y=150; h=230
board(y,h,[(1,OAK,'solid')],'Solid wood')
for i in range(11): s.raw(f'<path d="M{L+70+i*86} {y+h-6}Q{L+150+i*80} {y+h*.35:.0f} {L+60+i*92} {y+8}" stroke="#a97640" stroke-width="2.4" fill="none"/>')
s.label('All one piece',LX,y+130,(L+900,y+120),'solid')
y=640; board(y,h,[(.24,OAK,'top'),(.15,LT,'ply'),(.15,DK,'ply'),(.15,LT,'ply'),(.15,DK,'ply'),(.16,LT,'ply')],'Engineered wood')
for i in range(12): s.ln((L+40+i*80,y+14),(L+90+i*80,y+16+(i%3)*8),2,'#a97640')
s.label('Real wood top',LX,640,(L+930,y+28),'top')
s.label('Glued layers',LX,790,(L+940,y+110),'ply')
y=1130; h2=170; board(y,h2,[(.05,'#f3efe4','wear'),(.09,'#b98652','print'),(.76,HDF,'core'),(.10,'#d9cfbb','back')],'Laminate')
import random; random.seed(2)
for _ in range(90): s.raw(f'<circle cx="{random.uniform(L+50,L+W-15):.0f}" cy="{random.uniform(y+34,y+h2-26):.0f}" r="2.6" fill="#8a6943"/>')
s.label('Clear hard layer',LX,1090,(L+880,y+4),'wear')
s.label('Printed picture',LX,1190,(L+930,y+16),'print')
s.label('Fibreboard',LX,1300,(L+900,y+100),'core')
s.label('Backing',LX,1410,(L+930,y+h2-8),'back')
s.finish(out(__file__))

import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from svgd import *
s=Svg(1800,900,'How damp timber has to be for woodworm: too dry below 12 per cent, possible from about 16 per cent')
X0,X1,Y,H=90,1710,330,230; px=lambda v:X0+(X1-X0)*v/30
s.text('Moisture in the timber',X0,100,68,col=LEAD)
for a,b,c,n in ((0,12,PAL['zone_ok'],'dry'),(12,16,PAL['zone_other'],'mid'),(16,30,PAL['trouble'],'wet')): s.rect(px(a),Y,px(b)-px(a),H,c,n,2.8)
s.text('Too dry',(px(0)+px(12))/2,Y+135,66,'middle','#fffdf7'); s.text('Woodworm can live',(px(16)+px(30))/2,Y+135,66,'middle','#fffdf7')
for v,t in ((0,'0'),(12,'12%'),(16,'16%'),(20,'20%'),(30,'30%')):
    s.ln((px(v),Y+H),(px(v),Y+H+30),5); s.text(t,min(max(px(v),X0+18),X1-50),Y+H+88,54,'middle')
s.ln((px(20),Y+H-46),(px(20),Y+H),5,'#fffdf7')
s.label('Heated room',X0,230,(px(8.5),Y+34),'dry'); s.label('Borderline',760,230,(px(14),Y+34),'mid')
s.label('Rot can start too, from about 20%',720,810,(px(21.5),Y+H-28),'wet',frm='t')
s.finish(out(__file__))

from fw2 import *
B='/tmp/w/raw/B24.mp4'; L='/tmp/w/raw/lady.mp4'
VF='eq=contrast=1.06:brightness=0.03:gamma=1.14:saturation=1.05'
S=grade(bigstill('/tmp/w/raw/tren-vagon-3187-4x.jpg',2300),1.08,.86)
def tilt(t):
    e=ease(t/1.6); return view(S,.62-.17*e,.78-.52*e,.60+.03*e-.022*max(0,t-.3))
def endg(t): e=1-(1-min(1,t/6))**1.6; return view(S,.47,.40-.05*e,.97-.14*e)
N=lambda en,tr,z=78: both(en,tr,z,44,190)
shots=[dict(src=B,ss=52.0,d=2.25,z=(1,1.04)),
 dict(src=B,ss=70.0,d=1.5,z=(1.0,1.05),tr=('zoom',.25)),
 dict(src=B,ss=75.0,d=1.75,tr=('xf',.33)),
 dict(src=B,ss=55.3,d=2.25,tr=('whip',.25)),
 dict(src=L,ss=3.7,d=2.0,tr=('whip',.25),z=(1,1.04)),
 dict(src=B,ss=30.4,d=1.25),
 dict(src=B,ss=33.35,d=2.0,z=(1,1.03)),
 dict(src=B,ss=37.6,d=1.25,z=(1.02,1.08)),
 dict(src=B,ss=51.8,d=1.5),
 dict(gen=tilt,d=2.75,tr=('lift',.33),bloom=.32),
 dict(src=L,ss=10.1,d=1.5,tr=('xf',.25)),
 dict(src=B,ss=67.9,d=1.5),
 dict(gen=endg,d=5.5,tr=('xf',.42),bloom=.32)]
t=[0]; [t.append(round(t[-1]+s['d'],3)) for s in shots]; b=lambda i:t[i]
title=text([('LAST TRAIN','pf',124,700,(246,214,138),6,-18),('TO VIENNA','pf',124,700,(246,214,138),6,14),("Viyana'ya Son Tren",'jost',46,400,IV,3,0)],190)
def cap(i,j,im,y=1230,d=.25,k=.6): 
    return [Scrim(b(i)+.02,b(j),y-90,y+620 if y+620<H else H-20,k,rin=.25,rout=.2),Txt(b(i)+d,b(j)-.06,im,y,rin=.45,rout=.18)]
over=cap(0,1,N('The briefcase was empty.','Çanta boştu.',84),1200,.75)+[
 Txt(b(1)+.2,b(2)+.05,N('Ten minutes earlier.','On dakika önce.',74),250),
 Scrim(b(2),b(3),170,760,.55,rin=.3,rout=.2),Txt(b(2)+.25,b(3)-.05,title,230)]+\
 cap(3,4,N('He came for the briefcase.','O, çanta için gelmişti.'))+cap(4,5,N('So did she.','Kadın da.',96))+\
 cap(6,7,N('Neither would let go.','İkisi de bırakmadı.'))+\
 cap(9,10,N(['The real treasure','was above them all along.'],'Asıl hazine hep tepelerindeydi.'),1290,.7)+[
 Label(b(9)+1.4,b(10)-.05,'3187/10+5','H 98 · Ø 92 cm',250),
 Sparks(b(9)+1.2,b(10),16,(150,200,930,1000),4,size=(14,42))]+\
 [Scrim(b(10)+.1,b(12)+.1,1200,1860,.6),Txt(b(10)+.3,b(12)-.05,N('Mission: changed.','Görev değişti.',96),1290),
 Scrim(b(12)+.1,99,760,1920,.7,rin=.7,col=(12,8,6)),Sparks(b(12)+.1,99,28,(100,150,980,1150),8),
 Txt(b(12)+.4,b(12)+2.8,both(['The only thing worth stealing','was already lit.'],'Çalınmaya değer tek şey zaten yanıyordu.',72,42),1110),
 Logo(b(12)+2.9,1150,0)]
go('/tmp/w/out/tren.mp4',shots,over,VF,[.1,.7,1.8,b(1)+1.2,b(2)+1.2,b(3)+1.2,b(4)+.1,b(4)+1.5,b(5)+.8,b(6)+1.4,b(7)+.5,b(8)+1.6,b(9)+.4,b(9)+2.5,b(10)+1,b(11)+.9,b(12)+1.7,b(12)+5.4])

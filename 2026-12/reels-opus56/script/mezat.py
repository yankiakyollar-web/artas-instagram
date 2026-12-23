from fw2 import *
A='/tmp/w/raw/A24.mp4'
VF='eq=contrast=1.08:brightness=0.03:gamma=1.22:saturation=.95,colorbalance=rs=-.05:bs=.06:rm=-.02:bm=.02:rh=.03:bh=-.04'
S=grade(bigstill('/tmp/w/raw/mezat-salon-4129-4x.jpg'),1.12,.8)
g_=S.mean(2,keepdims=True); S=np.clip(g_+(S-g_)*np.float32(.8)*np.array([.97,1,1.04],np.float32)+0,0,255).astype(np.uint8)
def endg(t): e=1-(1-min(1,t/6))**1.6; return view(S,.5,.42-.02*e,.96-.12*e)
def A_(en,tr,z=150,trs=46):
    en=[en] if isinstance(en,str) else en
    return text([(x,'anton',z,None,(250,248,242),2,-z*.28 if i<len(en)-1 else -z*.16) for i,x in enumerate(en)]+[(tr,'jost',trs,500,GOLD,1,0)],190)
shots=[dict(src=A,ss=57.8,d=2.4,z=(1.0,1.06),c=(.5,.3)),
 dict(src=A,ss=42.75,d=1.2,tr=('whip',.25),z=(1.0,1.05)),
 dict(src=A,ss=60.52,d=1.2,z=(1.02,1.06),c=(.5,.4)),
 dict(src=A,ss=45.95,d=1.2,tr=('whip',.25)),
 dict(src=A,ss=61.7,d=1.2,z=(1.06,1.1),c=(.5,.4)),
 dict(src=A,ss=63.6,d=2.4,z=(1,1.06),tr=('lift',.25)),
 dict(src=A,ss=66.62,d=3.0,z=(1,1.0),tr=('zoom',.25)),
 dict(src=A,ss=52.55,d=2.4,z=(1.0,1.08),c=(.5,.55),tr=('whip',.25)),
 dict(src=A,ss=50.55,d=1.2,z=(1.04,1.0)),
 dict(src=A,ss=55.1,d=2.1,z=(1.0,1.07),c=(.5,.45)),
 dict(gen=endg,d=5.7,tr=('xf',.42),bloom=.3)]
t=[0]; [t.append(round(t[-1]+s['d'],3)) for s in shots]
print(t)
b=lambda i: t[i]
SO=text([('SOLD.','anton',156,None,(250,248,242),2,0)],190); SA=text([('SATILDI.','anton',156,None,GOLD,2,0)],190); print(SO.shape,SA.shape)
over=[Txt(.42,2.2,A_('LOT 47','Vienna  ·  Viyana, 1962',250,46),1080,mode='slam',rout=.15),
 Txt(b(1)+.28,b(2),A_('BID ONE.','Birinci teklif.',170),1330,mode='slam',rout=0),
 Txt(b(3)+.28,b(4),A_('BID TWO.','İkinci teklif.',170),1330,mode='slam',rout=0),
 Scrim(b(5),b(6),1080,1660,.45,rout=.1),Txt(b(5)+.55,b(6)-.05,A_('THEN EVERYONE.','Sonra herkes.',170),1300,mode='slam',rout=.1),
 Label(b(6)+1.5,b(7)-.1,'4129/10','H 76 · Ø 109 cm',1120),
 Scrim(b(7),b(8),1130,1800,.6,rin=.2,rout=.1),Txt(b(7)+.3,b(8)-.05,A_(['ONE MAN NEVER','RAISED HIS HAND.'],'Bir adam elini hiç kaldırmadı.',132),1200,mode='slam',rout=.1),
 Txt(b(8)+.42,b(9),SO,1000,x=130,mode='slam',rout=0),Txt(b(8)+.42,b(9),SA,1000,x=130+SO.shape[1]-120+40,mode='slam',rout=0),
 Scrim(b(9),b(10)+.2,1130,1800,.6,rin=.2,rout=.2),Txt(b(9)+.15,b(10)-.02,A_(['HE HAD ALREADY','ORDERED HIS.'],'O çoktan sipariş etmişti.',132),1200,mode='slam',rout=.1),
 Scrim(b(10)+.1,99,760,1920,.7,rin=.7,col=(10,8,7)),Sparks(b(6)+1.2,b(7),14,(120,200,960,900),4,size=(14,40)),Sparks(b(10)+.2,99,28,(100,150,980,1150),8),
 Txt(b(10)+.45,b(10)+2.75,both(['Some lights you bid on.','Some you simply order.'],['Bazı ışıklar için yarışılır.','Bazıları sadece sipariş edilir.'],80,42),1090),
 Logo(b(10)+2.85,1150,0)]
go('/tmp/w/out/mezat.mp4',shots,over,VF,[.1,.6,1.5,b(1)+.7,b(2)+.6,b(3)+.8,b(4)+.8,b(5)+1.2,b(6)+.3,b(6)+2.6,b(7)+1.4,b(8)+.1,b(8)+.5,b(9)+1.2,b(10)+1.6,b(10)+3.4,b(10)+5.5])

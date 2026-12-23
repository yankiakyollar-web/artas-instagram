from fw2 import *
B='/tmp/w/raw/B24.mp4'; C='/tmp/w/raw/ny3195.mp4'
VF='eq=contrast=1.06:brightness=0.035:gamma=1.1:saturation=1.08'
VC='eq=contrast=1.08:brightness=0.02:gamma=1.14:saturation=1.06'
S=grade(np.array(Image.open('/tmp/w/raw/ny.png').convert('RGB')),1.08,.82)
def endg(t): e=1-(1-min(1,t/6))**1.6; return view(S,.5,.4-.09*e,.96-.17*e)
q=.6
shots=[dict(src=C,ss=.4,d=6*q,z=(1.05,1.0),c=(.5,.4),vf=VC),
 dict(src=B,ss=.7,d=q,z=(1,1.03)),dict(src=B,ss=19.4,d=q,z=(1,1.03)),
 dict(src=B,ss=4.4,d=q),dict(src=C,ss=5.35,d=q,z=(1.12,1.16),c=(.5,.42),vf=VC),
 dict(src=B,ss=7.1,d=4*q,z=(1.03,1.08),c=(.5,.45)),
 dict(src=B,ss=20.0,d=4*q,tr=('xf',.33)),
 dict(src=B,ss=11.75,d=5*q,tr=('xf',.33),z=(1,1.02)),
 dict(gen=endg,d=6.0,tr=('xf',.5),bloom=.32)]
t=[0]; [t.append(round(t[-1]+s['d'],3)) for s in shots]
over=[Scrim(0,3.57,1000,1720,.5,rin=.01,rout=.01)]
class Num:
    def __init__(s,i):
        s.t0=round(i*q*24)/24; s.t1=round((i+1)*q*24)/24; n=str(10-i); s.im=text([(n,'pf',430,500,(255,246,228),0,0)],200); s.y=930
    def draw(s,fr,t):
        d=t-s.t0
        if d>-.002 and t<s.t1-.002: blit(fr,s.im,(W-s.im.shape[1])/2,s.y,min(1,d/.06+.4)*(1-.35*ease((d-.35)/.25)),scale=1+.12*(1-eout(d/.3)))
over+=[Num(i) for i in range(10)]
over+=[Txt(.35,6*q-.05,both('Ten seconds to midnight.','Gece yarısına on saniye.',62,40),1450,rout=.15)]
m=t[5]
class Flash:
    def draw(s,fr,t):
        d=t-m
        if 0<=d<.45: k=(1-d/.45)**2*.5; fr[:]=cv2.addWeighted(fr,1-k,np.full_like(fr,(255,236,196)),k,0)
over+=[Flash(),Sparks(m,m+2.4,26,(80,150,1000,1400),5,size=(16,46)),
 Scrim(m+.2,m+2.5,1130,1700,.5),Txt(m+.3,m+2.2,both('Midnight.','Gece yarısı.',130,50),1200),
 Label(t[7]+.35,t[8]-.05,'3195/10','H 70 · Ø 100 cm',1420),
 Scrim(t[8]+.1,99,800,1920,.68,rin=.8,col=(12,9,10)),Sparks(t[8],99,30,(100,150,980,1150),9),
 Txt(t[8]+.4,t[8]+3.0,both(['We wish you a','Merry Christmas','& a Happy New Year.'],'Yeni yılınızı kutluyoruz.',84,50),1040),
 Logo(t[8]+3.1,1150,0)]
go('/tmp/w/out/ny.mp4',shots,over,VF,[.08,.7,1.9,3.1,3.8,4.4,5.0,5.6,6.02,7.2,8.5,10.2,11.2,12.6,t[8]+.2,t[8]+1.8,t[8]+4,t[8]+5.8])

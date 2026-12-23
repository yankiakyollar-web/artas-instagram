from fw2 import *
A='/tmp/w/raw/A24.mp4'
win=np.array(Image.open('/tmp/w/raw/win.png').convert('RGB').resize((W,H)))
# frosted version of the glass: blurred glow behind + real ice texture re-used from the frosty zones
rng=np.random.default_rng(5); wf=win.astype(np.float32); hp=wf-cv2.GaussianBlur(wf,(0,0),30)
tex=np.zeros_like(wf); wt=np.zeros((H,W,1),np.float32)+1e-3
src=[(145,1240,190,360),(300,1470,560,150),(145,210,230,240),(660,1450,230,150),(150,900,60,300)]
for i in range(420):
    x,y,w,h=src[rng.integers(0,4)]; s=int(rng.integers(120,min(w,h)+1)) if min(w,h)>125 else min(w,h)
    a=rng.integers(x,x+w-s+1); b=rng.integers(y,y+h-s+1); p=hp[b:b+s,a:a+s]; p=np.rot90(p,rng.integers(0,4)); p=p[:,::-1] if rng.random()<.5 else p
    X=rng.integers(130,930-s//2); Y=rng.integers(190,1640-s//2); s2=min(s,W-X,H-Y); p=p[:s2,:s2]
    m=np.minimum.outer(np.hanning(s)[:s2],np.hanning(s)[:s2])[...,None].astype(np.float32)**1.5
    tex[Y:Y+s2,X:X+s2]+=p*m; wt[Y:Y+s2,X:X+s2]+=m
tex=tex/wt**.72
glow=cv2.GaussianBlur(wf,(0,0),48); frost=np.clip(glow*.82+np.array([26,32,46])+tex*1.25,0,255)
# melt field: starts at the lamps, crystalline edge
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
d=np.hypot((xx-535)/330,(yy-800)/640); nz=cv2.GaussianBlur(tex.mean(2),(0,0),2.2); nz=nz/(nz.std()+1e-3)
n2=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),45); n2/=n2.std(); field=d-nz*.045+n2*.09
pane=np.zeros((H,W),np.float32); cv2.fillPoly(pane,[np.array([[142,190],[918,345],[932,1590],[130,1655]],np.int32)],1.); pane=cv2.GaussianBlur(pane,(0,0),5)
frost8=(frost*pane[...,None]+wf*(1-pane[...,None])).astype(np.uint8)
lamps=np.exp(-(np.hypot((xx-535)/300,(yy-700)/230))**2)
def g0(t):
    r=.05+1.55*eout((t-.1)/2.3)**1.15 if t>.1 else .05
    m=np.clip((r-field)/.13,0,1); m=(m*m*(3-2*m))[...,None]; rim=(np.exp(-((r-.02-field)/.05)**2)*pane*(1-np.clip((t-1.5)/.8,0,1)))[...,None]
    k=.62+.38*ease(t/1.2)+.02*np.sin(t*9)
    w=wf*(1-lamps[...,None]*(1-k)); f=frost8*(1-m)+w*m+rim*np.array([70,62,50])+lamps[...,None]*np.array([26,17,7])*(1-m)
    return f.clip(0,255).astype(np.uint8)
VF='eq=contrast=1.06:brightness=0.035:saturation=1.08,vignette=PI/7'
shots=[dict(gen=g0,d=3.6,z=(1.0,1.13),c=(.5,.36),bloom=.3),
 dict(src=A,ss=.35,d=2.3,z=(1.02,1.08),tr=('xf',.42)),
 dict(src=A,ss=4.95,d=1.9,z=(1,1.03),tr=('xf',.33)),
 dict(src=A,ss=7.3,d=3.4,z=(1,1.05),c=(.5,.4)),
 dict(src=A,ss=19.1,d=1.8,tr=('zoom',.33)),
 dict(src=A,ss=11.2,d=2.9,tr=('xf',.33),z=(1,1.03)),
 dict(src=A,ss=23.25,d=3.95,tr=('xf',.42),vf='eq=contrast=1.05:brightness=0.05:saturation=1.1')]
over=[Snow(0,3.9,120),Snow(3.6,6.1,90,seed=4,k=.6),
 Scrim(.3,3.9,1130,1650,.62),Txt(.45,3.75,both(['All the way home,','she thought of one light.'],'Yol boyunca tek bir ışığı düşündü.',76,42),1180),
 Txt(4.0,5.95,text([('CHRISTMAS EVE','jost',46,500,IV,14,8),('Noel arifesi','jost',40,400,GOLD,2,0)],170),1330),
 Txt(6.1,7.75,both('The house was dark.','Ev karanlıktı.',80,42),1290,rout=.12),
 Scrim(8.6,11.3,1100,1640,.5),Txt(8.7,11.0,both('Until now.','Şimdiye kadar.',108,48),1220),
 Label(9.4,11.0,'3189/24','H 110 · Ø 112 cm',1130),
 Scrim(12.9,16.3,1080,1760,.66),Txt(13.15,15.85,both(['Winter,','lit from within.'],'Kış, içeriden aydınlanır.',104,48),1140),
 Scrim(15.9,99,860,1920,.72,rin=.7,col=(14,9,6)),Sparks(9.0,11.1,16,(120,250,960,1000),3,size=(14,40)),Sparks(12.7,99,26,(120,260,960,1150),7),Logo(16.35,1165,0)]
go('/tmp/w/out/eve.mp4',shots,over,VF,[.05,.5,1.0,1.5,2.6,3.7,4.9,6.9,7.7,8.2,9.8,10.9,11.05,12.2,14.6,16.0,17.2,19.3])

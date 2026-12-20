from lib import *
art=Image.open(ART+'rhino.png').convert('RGB').crop((0,135,1400,1110))
RW=980; s=RW/1400; h=round(975*s)
a=np.asarray(art.resize((RW,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,40,2))).astype(np.float32)
paper=np.median(a[-30:].reshape(-1,3),0)
b=np.zeros((H,W,3),np.float32)+paper
y0=500; x0=(W-RW)//2
reg=a.copy()
yy=np.arange(h)[:,None,None]; xx=np.arange(RW)[None,:,None]
m=np.clip(np.minimum(np.minimum(yy,h-1-yy),np.minimum(xx,RW-1-xx))/30,0,1)
b[y0:y0+h,x0:x0+RW]=reg*m+paper*(1-m)
n=np.random.default_rng(7).normal(0,1,(H//2,W//2)).astype(np.float32)
n=np.asarray(Image.fromarray(((n*25)+128).clip(0,255).astype(np.uint8)).resize((W,H),Image.BICUBIC)).astype(np.float32)-128
b+=n[...,None]*0.15
back=y0+round((300-135)*s)
b=put(b,'3109-10',x0+round(560*s),-20,back+30,glow=0.6,TH=70)
save_dark(b,'Rhinoceros, 1515. Ten lights, today.','Gergedan, 1515. On ışık, bugün.',('3109/10','·','H 95','·','Ø 95 cm'),'r26-3109-rhino.jpg',kicker=('RENAISSANCE',))

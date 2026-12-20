from lib import *
art=Image.open(ART+'adam.png').convert('RGB').crop((250,0,826,636))  # 576 wide
s=W/576; h=round(636*s)
art=art.resize((W,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))
a=np.asarray(art).astype(np.float32)
y0=H-h+40
b=np.zeros((H,W,3),np.float32)
top=a[:30].mean(0)  # per column plaster
top=np.asarray(Image.fromarray(top[None].clip(0,255).astype(np.uint8)).resize((W,1)).filter(ImageFilter.GaussianBlur(40))).astype(np.float32)[0]
b[:]=top[None]*0.98
b[y0:]=a[:H-y0]
yy=np.arange(H)[:,None,None]; m=np.clip((yy-y0)/60,0,1)
b[:y0+60]=b[:y0+60]*m[:y0+60]+top[None]*(1-m[:y0+60])
# crack texture noise
n=np.random.default_rng(5).normal(0,1,(H//3,W//3)).astype(np.float32)
n=np.asarray(Image.fromarray(((n*25)+128).clip(0,255).astype(np.uint8)).resize((W,H),Image.BICUBIC)).astype(np.float32)-128
b+=n[...,None]*0.12
gx=round((535-250)*s); gy=y0+round(283*s)
print(gx,gy)
b=warmglow(b,gx,gy-330,560,0.22)
b=put(b,'3189-24',gx,-20,gy-22+20,glow=0.9,TH=45)
save_dark(b,'The first spark.','İlk kıvılcım.',('3189/24','·','H 110','·','Ø 112 cm'),'r24-3189-adam.jpg',kicker=('RENAISSANCE',))

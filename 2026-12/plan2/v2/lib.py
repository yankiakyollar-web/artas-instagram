import sys, importlib.util, numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont
sys.argv=['x','/tmp/w5/out/','/tmp/w5/']
sp=importlib.util.spec_from_file_location('wk','/tmp/w4/week2v2.py'); wk=importlib.util.module_from_spec(sp); sp.loader.exec_module(wk)
sp=importlib.util.spec_from_file_location('vv','/tmp/w4/vivid.py'); VV=importlib.util.module_from_spec(sp); sp.loader.exec_module(VV)
W,H=1080,1350; P='/home/user/artas-avize/public/images/products/'
ART='/mnt/project-files/artas/video/ronesans-reels/art/'
FD='/mnt/project-files/artas/linkedin/fonts/'
def F(n,s): return ImageFont.truetype(FD+n,s)
def cut(code,TH=12):
    a=np.asarray(Image.open(P+code+'.webp').convert('RGB')).astype(np.float32)
    edge=np.median(np.concatenate([a[:8].reshape(-1,3),a[:,:8].reshape(-1,3),a[:,-8:].reshape(-1,3)]),0)
    d=(a-edge).max(2); al=np.clip((d-TH)/40,0,1)
    ys,xs=np.where(al>0.3); a=a[ys.min():ys.max()+1, xs.min():xs.max()+1]; al=al[ys.min():ys.max()+1, xs.min():xs.max()+1]
    return a,al
def put(base,code,cx,top,h,glow=0.8,shadow=0.0,tint=None,TH=None,bloomk=True):
    a,al=cut(code,TH or (26 if code.startswith('fl') else 12)); s=h/a.shape[0]; w=round(a.shape[1]*s)
    im=np.asarray(Image.fromarray(a.astype(np.uint8)).resize((w,h),Image.LANCZOS)).astype(np.float32)
    im=VV.vivid_product(im)
    if tint is not None: im=im*np.array(tint)
    m=np.asarray(Image.fromarray((al*255).astype(np.uint8)).resize((w,h),Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)[...,None]/255
    x0=int(cx-w/2)
    # clip to canvas
    xa,ya=max(0,x0),max(0,top); xb,yb=min(W,x0+w),min(H,top+h)
    im=im[ya-top:yb-top, xa-x0:xb-x0]; m=m[ya-top:yb-top, xa-x0:xb-x0]
    if shadow>0:
        sm=np.zeros((H,W),np.float32); sm[ya:yb,xa:xb]=m[...,0]
        sm=np.asarray(Image.fromarray((sm*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(28))).astype(np.float32)/255
        sm=np.roll(np.roll(sm,30,0),18,1)
        base=base*(1-shadow*sm[...,None])
    reg=base[ya:yb,xa:xb]
    base[ya:yb,xa:xb]=reg*(1-m)+im*m
    pm=np.zeros((H,W),np.float32); pm[ya:yb,xa:xb]=m[...,0]
    return VV.bloom(base,pm,200,glow) if bloomk else base
def warmglow(base,cx,cy,r,k=0.35,col=(255,200,130)):
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    t=np.clip(1-np.sqrt((x-cx)**2+(y-cy)**2)/r,0,1)**2
    return base+(np.array(col)-base)*t[...,None]*k*0.5+np.array(col)*t[...,None]*k*0.25
def ctext(d,y,t,f,c,x=None):
    w=d.textlength(t,font=f); d.text(((W-w)/2 if x is None else x,y),t,font=f,fill=c)
def save(base,en,tr,code,out,kicker=None,sharp=40):
    im=Image.fromarray(base.clip(0,255).astype(np.uint8))
    return wk.finish(im,en,tr,code,out,kicker=kicker,sharp=sharp)
def wall(col,vig=0.55,tex=6,seed=1):
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    r=np.sqrt(((x-W/2)/W)**2+((y-H*0.4)/H)**2)
    t=np.clip(1-r*1.5,0,1)[...,None]**1.3
    c=np.array(col,np.float32)
    b=c*(1-vig)+c*vig*t*1.6
    n=np.random.default_rng(seed).normal(0,1,(H//4,W//4)).astype(np.float32)
    n=np.asarray(Image.fromarray(((n*30)+128).clip(0,255).astype(np.uint8)).resize((W,H),Image.BICUBIC)).astype(np.float32)-128
    return b+n[...,None]*tex/30
def frame(base,x0,y0,x1,y1,t=34):
    # gilded frame: gradient bevel
    a=base
    for i in range(t):
        f=i/t; lum=0.55+0.45*np.sin(f*np.pi)  # rounded profile
        g=np.array([196,156,88])*lum+np.array([60,40,10])*(1-lum)
        a[y0+i:y1-i, x0+i]=g; a[y0+i:y1-i, x1-1-i]=g*0.8
        a[y0+i, x0+i:x1-i]=g*1.1; a[y1-1-i, x0+i:x1-i]=g*0.7
    # inner shadow line
    a[y0+t:y0+t+4, x0+t:x1-t]*=0.4
    return a
def shadow_box(base,x0,y0,x1,y1,k=0.6,r=30,dy=16):
    m=np.zeros((H,W),np.float32); m[y0+dy:y1+dy,x0+6:x1+6]=1
    m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
    return base*(1-k*m[...,None])
def paste_art(base,name,box,x0,y0,w,h,grade=1.0):
    im=Image.open(ART+name).convert('RGB').crop(box).resize((w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,40,2))
    a=np.asarray(im).astype(np.float32)*grade
    base[y0:y0+h,x0:x0+w]=a
    return base
def save_dark(base,en,tr,code,out,kicker=None,col=(70,52,30)):
    im=save(base,en,tr,None,out)
    d=ImageDraw.Draw(im)
    d.text((52,50),' '.join(code),font=ImageFont.truetype(wk.SER,20),fill=col)
    if kicker:
        f=ImageFont.truetype(wk.SANS,18); kt='  '.join(kicker); w=d.textlength(kt,font=f); d.text((W-52-w,52),kt,font=f,fill=col)
    im.save('/tmp/w5/out/'+out,quality=96,subsampling=0)
_cache={}
def cut2(code,TH=14):
    if code in _cache: return _cache[code]
    src=Image.open(P+code+'.webp').convert('RGB'); a=np.asarray(src).astype(np.float32)
    edge=np.median(np.concatenate([a[:8].reshape(-1,3),a[:,:8].reshape(-1,3),a[:,-8:].reshape(-1,3)]),0)
    lum=a.mean(2)
    bl=np.asarray(Image.fromarray(lum.clip(0,255).astype(np.uint8)).filter(ImageFilter.BoxBlur(10))).astype(np.float32)
    hf=np.abs(lum-bl)
    fg=((hf>10)|(lum>200)).astype(np.uint8)*255
    fg=Image.fromarray(fg).resize((a.shape[1]//4,a.shape[0]//4),Image.BOX).point(lambda v:255 if v>20 else 0).filter(ImageFilter.MaxFilter(9))
    fg=np.asarray(fg.resize((a.shape[1],a.shape[0]))).astype(np.float32)/255
    wbg=1-fg
    sm=lambda x: np.asarray(Image.fromarray(x.astype(np.float32)).resize((a.shape[1]//8,a.shape[0]//8),Image.BILINEAR)).astype(np.float32)
    small=[sm(a[...,c]*wbg) for c in range(3)]; ws=sm(wbg)
    def gaussian_filter(x,r):
        x=x.astype(np.float64); k=int(r)
        for _ in range(3):
            for ax in (0,1):
                p=np.pad(x,[(k+1,k) if i==ax else (0,0) for i in range(2)],mode='edge')
                c=np.cumsum(p,axis=ax)
                x=(np.take(c,range(2*k+1,c.shape[ax]),axis=ax)-np.take(c,range(0,c.shape[ax]-2*k-1),axis=ax))/(2*k+1)
        return x.astype(np.float32)
    ws2=gaussian_filter(ws,18)+1e-4
    bgs=np.stack([gaussian_filter(s,18)/ws2 for s in small],2)
    bg=np.asarray(Image.fromarray(bgs.clip(0,255).astype(np.uint8)).resize((a.shape[1],a.shape[0]),Image.BICUBIC)).astype(np.float32)
    d=(a-bg).max(2); al=np.clip((d-TH)/35,0,1)
    ys,xs=np.where(al>0.3); a=a[ys.min():ys.max()+1, xs.min():xs.max()+1]; al=al[ys.min():ys.max()+1, xs.min():xs.max()+1]
    _cache[code]=(a,al); return a,al
cut=cut2
import os
TRY='/home/user/artas-avize/public/tryon/pieces/'
def cut3(code,TH=14):
    k=('t',code)
    if k in _cache: return _cache[k]
    a,al=cut2(code,TH)
    if os.path.exists(TRY+code+'.webp'):
        t=Image.open(TRY+code+'.webp').convert('RGBA')
        r=t.size[0]/t.size[1]; r2=a.shape[1]/a.shape[0]
        if abs(r-r2)<0.01:
            ta=np.asarray(t.split()[3].resize((a.shape[1],a.shape[0]),Image.BICUBIC)).astype(np.float32)/255
            al=np.clip(ta*1.05,0,1)
        else: print('tryon ratio mismatch',code,r,r2)
    _cache[k]=(a,al); return a,al
cut=cut3

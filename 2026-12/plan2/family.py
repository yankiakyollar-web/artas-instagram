import sys, importlib.util, numpy as np
from PIL import Image, ImageFilter, ImageDraw
sys.argv=['x','/tmp/w4/out/','/tmp/w4/']
sp=importlib.util.spec_from_file_location('wk','/tmp/w4/week2v2.py'); wk=importlib.util.module_from_spec(sp); sp.loader.exec_module(wk)
sp=importlib.util.spec_from_file_location('vv','/tmp/w4/vivid.py'); VV=importlib.util.module_from_spec(sp); sp.loader.exec_module(VV)
W,H=1080,1350; P='/home/user/artas-avize/public/images/products/'
def bg():
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    r=np.sqrt(((x-W/2)/W)**2+((y-H*0.42)/H)**2)
    t=np.clip(1-r*1.6,0,1)[...,None]
    return np.array([14,12,10])+(np.array([70,55,38])-np.array([14,12,10]))*t**1.6
def cut(code,TH=10):
    a=np.asarray(Image.open(P+code+'.webp').convert('RGB')).astype(np.float32)
    edge=np.median(np.concatenate([a[:8].reshape(-1,3),a[:,:8].reshape(-1,3),a[:,-8:].reshape(-1,3)]),0)
    d=(a-edge).max(2); al=np.clip((d-TH)/40,0,1)
    ys,xs=np.where(al>0.3); a=a[ys.min():ys.max()+1, xs.min():xs.max()+1]; al=al[ys.min():ys.max()+1, xs.min():xs.max()+1]
    return a,al
def put(base,code,cx,top,h):
    a,al=cut(code,26 if code.startswith('fl') else 12); s=h/a.shape[0]; w=round(a.shape[1]*s)
    im=np.asarray(Image.fromarray(a.astype(np.uint8)).resize((w,h),Image.LANCZOS)).astype(np.float32)
    im=VV.vivid_product(im)
    m=np.asarray(Image.fromarray((al*255).astype(np.uint8)).resize((w,h),Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)[...,None]/255
    x0=int(cx-w/2); reg=base[top:top+h,x0:x0+w]
    base[top:top+h,x0:x0+w]=reg*(1-m)+im*m
    pm=np.zeros((H,W),np.float32); pm[top:top+h,x0:x0+w]=m[...,0]
    return VV.bloom(base,pm,200,0.8)
slides=[
 ('cover',[('fl3125-6-1',200,130,900),('3125-8',590,170,420),('w3125-2',910,250,300),('3125-6',640,640,330)],'One family, four pieces.','Tek aile, dört parça.',None),
 ('3125-8',[('3125-8',540,170,640)],'The chandelier.','Avize.',('3125/8','·','H 63','·','Ø 77 cm')),
 ('3125-6',[('3125-6',540,160,720)],'Its smaller sister.','Küçük kardeşi.',('3125/6','·','H 58','·','Ø 63 cm')),
 ('w3125-2',[('w3125-2',540,190,700)],'The wall sconce.','Aplik.',('W3125/2','·','H 42','·','Ø 40 cm')),
 ('fl3125-6-1',[('fl3125-6-1',540,110,940)],'The floor lamp.','Lambader.',('FL3125/6+1','·','H 161','·','Ø 63 cm')),
]
for i,(key,items,en,tr,code) in enumerate(slides):
    b=bg()
    for c,cx,top,h in items: b=put(b,c,cx,top,h)
    im=Image.fromarray(b.clip(0,255).astype(np.uint8))
    wk.finish(im,en,tr,code,f'2026-12-25-3125-{i+1}.jpg',kicker=(f'{i+1} / 5',))

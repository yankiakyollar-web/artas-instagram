import sys; WHICH=sys.argv[1]
from lib import *
def flat(col,vig=0.25,grad=None):
    y,x=np.mgrid[0:H,0:W].astype(np.float32)
    r=np.sqrt(((x-W/2)/W)**2+((y-H*0.42)/H)**2)
    t=np.clip(1-r*1.4,0,1)[...,None]
    c=np.array(col,np.float32)
    return c*(1-vig)+c*vig*(0.6+t*0.9)
def bigword(b,word,font,size,y,col,alpha=1.0,outline=0,x=None,track=0):
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); f=F(font,size)
    if track:
        tw=sum(d.textlength(ch,font=f) for ch in word)+track*(len(word)-1); xx=(W-tw)/2 if x is None else x
        for ch in word:
            d.text((xx,y),ch,font=f,fill=255,stroke_width=0); xx+=d.textlength(ch,font=f)+track
    else:
        w=d.textlength(word,font=f); d.text(((W-w)/2 if x is None else x,y),word,font=f,fill=255)
    if outline:
        e=im.filter(ImageFilter.MinFilter(outline*2+1)); m=(np.asarray(im).astype(np.float32)-np.asarray(e).astype(np.float32))/255
    else: m=np.asarray(im).astype(np.float32)/255
    m=m[...,None]*alpha
    return b*(1-m)+np.array(col)*m
import sys
which=WHICH
if which=='23':
    b=flat((238,229,212),0.18)
    b=bigword(b,'TURQUOISE','Bodoni.ttf',150,350,(24,128,126),1.0,track=0)
    b=put(b,'3148-28',540,-30,1060,glow=0.25)
    save_dark(b,'Turquoise, borrowed from the Bosphorus.','Turkuaz, Boğaz’dan ödünç.',('3148/28','·','H 140','·','Ø 125 cm'),'m23-3148-turquoise.jpg',kicker=('MARGINAL',),col=(24,100,98))
if which=='24':
    b=flat((14,24,44),0.5)
    rng=np.random.default_rng(11)
    sn=Image.new('L',(W,H),0); d=ImageDraw.Draw(sn)
    for i in range(420):
        x,y=rng.uniform(0,W),rng.uniform(0,H); r=rng.choice([1.2,1.8,2.6,3.5],p=[.45,.3,.17,.08])
        d.ellipse([x-r,y-r,x+r,y+r],fill=int(rng.uniform(120,255)))
    sn=np.asarray(sn.filter(ImageFilter.GaussianBlur(0.8))).astype(np.float32)[...,None]/255
    b=bigword(b,'24','Bodoni.ttf',900,40,(200,170,110),0.9,outline=3)
    b=warmglow(b,540,560,520,0.35)
    b=put(b,'3189-24',540,-20,930,glow=1.0)
    b=b*(1-sn*0.85)+255*sn*0.85
    save(b,'First snow, first light.','İlk kar, ilk ışık.',('3189/24','·','H 110','·','Ø 112 cm'),'m24-3189-snow.jpg',kicker=('MARGINAL',))
if which=='25':
    b=np.zeros((H,W,3),np.float32)
    cols=[(122,148,122),(214,160,150),(32,46,82),(201,152,72)]
    cells=[(0,0,540,500),(540,0,1080,500),(0,500,540,1000),(540,500,1080,1000)]
    codes=[('3125-8',0.78),('3125-6',0.86),('w3125-2',0.80),('fl3125-6-1',0.94)]
    for (x0,y0,x1,y1),c,(code,k) in zip(cells,cols,codes):
        b[y0:y1,x0:x1]=c
    b[1000:]=(20,18,16)
    for (x0,y0,x1,y1),(code,k) in zip(cells,codes):
        a,al=cut(code); hh=(y1-y0)*k; s=min((x1-x0)*0.88/a.shape[1],hh/a.shape[0]); h=int(a.shape[0]*s)
        b=put(b,code,(x0+x1)/2,y0+int(((y1-y0)-h)/2),h,glow=0.3,TH=(80 if code.startswith('w') else None))
    labels=['3125/8','3125/6','W3125/2','FL3125/6+1']
    im=Image.fromarray(b.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    for (x0,y0,x1,y1),l in zip(cells,labels):
        d.text((x0+26,y0+24),l,font=F('Inter.ttf',20),fill=(255,250,240))
    b=np.asarray(im).astype(np.float32)
    save(b,'One family, four colours of the same rose.','Tek aile, aynı gülün dört rengi.',None,'m25-3125-pop.jpg',kicker=None)
if which=='26':
    b=flat((112,16,24),0.45)
    b=bigword(b,'ROSSO','Bodoni.ttf',300,980-330,(150,30,38),1.0)
    b=warmglow(b,540,600,600,0.25,(255,150,120))
    b=put(b,'3109-10',540,-60,1080,glow=0.6)
    save(b,'Ten lights, dressed in red.','Kırmızılar içinde on ışık.',('3109/10','·','H 95','·','Ø 95 cm'),'m26-3109-rosso.jpg',kicker=('MARGINAL',))

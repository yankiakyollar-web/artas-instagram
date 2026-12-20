from lib import *
b=wall((30,44,34),vig=0.5,tex=7,seed=3)
b=warmglow(b,540,300,900,0.18)
fr=[('3125-8',60,90,700,560),('fl3125-6-1',730,90,1020,1040),('3125-6',60,600,380,1040),('w3125-2',410,600,700,1040)]
for code,x0,y0,x1,y1 in fr:
    b=shadow_box(b,x0,y0,x1,y1,k=0.65,r=22,dy=14)
    t=28; ix0,iy0,ix1,iy1=x0+t,y0+t,x1-t,y1-t
    yy,xx=np.mgrid[iy0:iy1,ix0:ix1].astype(np.float32)
    cx,cy=(ix0+ix1)/2,(iy0+iy1)/2
    r=np.sqrt(((xx-cx)/(ix1-ix0))**2+((yy-cy)/(iy1-iy0))**2)
    tt=np.clip(1-r*1.5,0,1)[...,None]**1.5
    b[iy0:iy1,ix0:ix1]=np.array([16,13,10])+np.array([75,58,40])*tt
    a,al=cut(code)
    pad=24; aw,ah=ix1-ix0-2*pad,iy1-iy0-2*pad
    s=min(aw/a.shape[1],ah/a.shape[0]); h=int(a.shape[0]*s)
    top=iy0+pad+(ah-h)//2
    b=put(b,code,(ix0+ix1)/2,top,h,glow=0.7)
    b=frame(b,x0,y0,x1,y1,t=t)
save(b,'The family portrait.','Aile portresi.',('3125/8','·','3125/6','·','W3125/2','·','FL3125/6+1'),'r25-3125-aile.jpg',kicker=('RENAISSANCE',))

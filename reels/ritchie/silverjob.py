"""The Silver Job — ARTAS F3114/10+5 Reels editor. python3 silverjob.py clipdir out_video.mp4
Timeline locked to caper.py (100 bpm, beat 0.6 s)."""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
CD=sys.argv[1]; OUT=sys.argv[2]
C={'c1':f'{CD}/c1-plan-VAHdguor1Po.mp4','c2':f'{CD}/c2-soygun-VAHdhMwrFHI.mp4','c3':f'{CD}/c3-sabah-VAHdhOtv0E0.mp4'}
ANTON='/tmp/fonts/Anton-Regular.ttf'; INTER='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
INTI='/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf'
def F(p,s): return ImageFont.truetype(p,s)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
rng=np.random.default_rng(7)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
VIG=(1-0.55*np.clip(((xx-W/2)/(W*.65))**2+((yy-H/2)/(H*.65))**2,0,1))[...,None]
def read(clip,ss,dur,speed=1.0):
    vf=f'setpts={1/speed}*PTS,fps={FPS},scale=-2:{H}:flags=lanczos,crop={W}:{H},unsharp=5:5:0.4'
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',C[clip],'-t',str(dur*speed+0.4),'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=len(raw)//(W*H*3); a=np.frombuffer(raw,np.uint8)[:n*W*H*3].reshape(n,H,W,3)
    need=int(round(dur*FPS)); return [a[min(i,n-1)] for i in range(need)]
def still(clip,t):
    return np.asarray(Image.open(subprocess.run(['true']) and None or _grab(clip,t)))
def _grab(clip,t):
    p=f'/tmp/rj/_g_{clip}_{t}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',C[clip],'-frames:v','1',p]); return p
def src_still(clip,t): return np.asarray(Image.open(_grab(clip,t)).convert('RGB'))
def fit(img,box):  # crop box (src coords) -> W x H
    return np.asarray(Image.fromarray(img).resize((W,H),Image.LANCZOS,box=box))
def silver(a):  # pull warm (brass-looking) tones in the chandelier area back to silver; flames stay
    f=a.astype(np.float32); m=f.mean(axis=2,keepdims=True); mx=f.max(axis=2,keepdims=True)
    warm=np.clip((f[...,0:1]-f[...,2:3]-12)/40,0,1)*(mx<235)
    reg=np.clip((H*0.50-yy)/(H*0.08),0,1)[...,None]
    k=warm*reg*0.8; return f*(1-k)+(m*np.array([1.0,1.0,1.03]))*k
def grade(a,sat=0.92,cool=0.0):
    f=a.astype(np.float32)/255; m=f.mean(axis=2,keepdims=True); f=m+(f-m)*sat
    f=np.clip((f-0.5)*1.10+0.5,0,1)  # contrast
    sh=np.clip(1-f.mean(axis=2,keepdims=True)*2,0,1)  # teal shadows
    f=f+sh*np.array([-0.025,0.005,0.03])*(1+cool)
    f=255*f*(0.45+0.55*VIG)
    return f+rng.normal(0,5.5,(H,W,1)).astype(np.float32)
# ---------- text layers ----------
def layer(): return Image.new('RGBA',(W,H),(0,0,0,0))
def card(name,tag,tr,pos='low',col=(244,236,220)):
    L=layer(); d=ImageDraw.Draw(L); y0=H-610 if pos=='low' else 230
    fN=F(ANTON,150); fT=F(INTER,40); fR=F(INTI,36)
    x=70
    d.rectangle([x,y0+10,x+16,y0+330],fill=(226,183,64,255))
    d.text((x+44,y0),name,font=fN,fill=col+(255,))
    d.text((x+48,y0+205),tag,font=fT,fill=(244,236,220,255))
    d.text((x+48,y0+262),tr,font=fR,fill=(226,183,64,255))
    sh=L.filter(ImageFilter.GaussianBlur(10)); S=layer(); S.paste((0,0,0,200),(0,0),sh.split()[3])
    return np.asarray(Image.alpha_composite(S,L)).astype(np.float32)
def centered(lines,y,shadow=True):
    L=layer(); d=ImageDraw.Draw(L)
    for t,fp,s,col,dy in lines:
        f=F(fp,s); d.text(((W-d.textlength(t,font=f))/2,y+dy),t,font=f,fill=col)
    if not shadow: return np.asarray(L).astype(np.float32)
    sh=L.filter(ImageFilter.GaussianBlur(12)); S=layer(); S.paste((0,0,0,210),(0,0),sh.split()[3])
    return np.asarray(Image.alpha_composite(S,L)).astype(np.float32)
def over(a,L,al=1.0,dx=0):
    if al<=0: return a
    if dx: L=np.roll(L,int(dx),axis=1)
    m=L[...,3:4]/255*al; return a*(1-m)+L[...,:3]*m
WHITE=(244,236,220,255); GOLD=(226,183,64,255)
TITLE=centered([('THE SILVER JOB',ANTON,170,WHITE,0),('Gümüş Vurgun',INTI,50,GOLD,215)],int(H*0.16))
CARDS=[card('BIG TONY','Muscle. Soft spot for crystal.','Kas gücü. Kristale zaafı var.'),
       card('THE PROFESSOR','Has a plan. Always a bad one.','Planı var. Hep kötü bir plan.'),
       card('PRETTY BOY','Only came for the lighting.','Sadece ışık için geldi.')]
CH=card('THE CHANDELIER','F3114/10+5. Not for nicking.','Çalınacak gibi değil.')
CHANGE=centered([('CHANGE OF PLAN.',ANTON,150,WHITE,0),('Plan değişti.',INTI,46,GOLD,190)],H-640)
MORNING=centered([('NEXT MORNING',ANTON,70,WHITE,0),('Ertesi sabah',INTI,38,GOLD,92)],180)
E1=centered([("Some things",ANTON,120,WHITE,0),("you don't steal.",ANTON,120,WHITE,140)],int(H*0.20))
E2=centered([("You order them.",ANTON,120,GOLD,0)],int(H*0.20)+300)
E3=centered([('Bazı şeyler çalınmaz.',INTI,44,WHITE,0),('Sipariş edilir.',INTI,44,WHITE,60)],int(H*0.20)+470)
_s=Image.open('/tmp/rj/strip.png').convert('RGB'); _sa=np.asarray(_s).astype(np.float32)
_al=np.clip((_sa.max(axis=2)-40)/60,0,1)
STRIP=np.concatenate([_sa,_al[...,None]*255],axis=2); SL=np.zeros((H,W,4),np.float32); SL[H-470:H-270]=STRIP
INFO=centered([('F3114/10+5  ·  H 120  ·  Ø 90 cm',INTER,36,WHITE,0),('artasavize.com',INTER,34,GOLD,56)],H-250,shadow=False)
# ---------- timeline ----------
frames=[]
def push(fr): frames.append(np.clip(fr,0,255).astype(np.uint8))
def seg_clip(clip,ss,dur,speed=1.0,fx=None,sat=0.92,fix=False):
    for i,f in enumerate(read(clip,ss,dur,speed)):
        t=i/FPS; a=silver(f) if fix else f.astype(np.float32); a=grade(a,sat)
        if fx: a=fx(a,t)
        push(a)
def seg_freeze(img,dur,box0,box1,layerL,sat=0.45,flash=True,slide=True,fix=False):
    for i in range(int(round(dur*FPS))):
        t=i/FPS; k=sm(t/0.18)
        box=tuple(b0+(b1-b0)*k for b0,b1 in zip(box0,box1))
        a=fit(img,box).astype(np.float32)
        if fix: a=silver(a)
        a=grade(a,sat)
        if flash and i<2: a=a*0.3+255*0.7
        dx=(1-sm(t/0.22))*-W*0.6 if slide else 0
        a=over(a,layerL,min(1,t/0.12) if not slide else 1.0,dx)
        push(a)
FULL=(0,0,768,1344)
# 1  0.0-2.4 title
def f1(a,t):
    if t<1.2: return a
    al=1.0; s=1+0.25*(1-sm((t-1.2)/0.15))
    L=TITLE if s<=1.001 else np.asarray(Image.fromarray(TITLE.astype(np.uint8)).resize((int(W*s),int(H*s))).crop((int((W*s-W)/2),int(H*0.16*(s-1)),int((W*s-W)/2)+W,int(H*0.16*(s-1))+H))).astype(np.float32)
    if t<1.27: a=a*0.4+255*0.6
    return over(a,L,al)
seg_clip('c1',0.0,2.4,fx=f1)
# 2  2.4-4.8 the plan
seg_clip('c1',3.0,2.4)
# 3-5 freeze name cards 4.8-9.6
fz=src_still('c1',14.3)
boxes=[(0,440,300,973),(222,400,522,933),(468,410,768,943)]
for b,cd in zip(boxes,CARDS): seg_freeze(fz,1.6,FULL,b,cd)
# 6  9.6-11.4 chandelier look-up
seg_clip('c1',8.4,1.8)
# 7  11.4-12.0 dazzled faces, punch-in
seg_clip('c1',13.9,0.6,fx=lambda a,t:(a*0.35+255*0.65) if t<0.07 else a)
# 8  12.0-14.4 sneaking in (night)
seg_clip('c2',0.0,2.4)
# 9  14.4-15.6 torches find the chandelier
seg_clip('c2',3.2,1.2)
# 10 15.6-17.6 freeze: the chandelier card (colour)
seg_freeze(src_still('c2',4.4),2.0,FULL,(40,0,728,1204),CH,sat=0.95)
# 11 17.6-19.6 ladder
seg_clip('c2',7.2,2.0)
# 12 19.6-20.4 reaching
seg_clip('c2',11.0,0.8)
# 13 20.4-21.6 freeze: change of plan
seg_freeze(src_still('c2',13.6),1.2,(0,0,768,1344),(34,100,734,1344),CHANGE,sat=0.3,slide=False)
# 14 21.6-24.0 next morning
seg_clip('c3',0.3,2.4,fix=True,fx=lambda a,t:over(a,MORNING,min(1,t/0.25)*(1-sm((t-1.9)/0.4))))
# 15 24.0-26.4 the toast
seg_clip('c3',6.8,2.4,fix=True)
# 16 26.4-32.4 end card over dimmed toast freeze
last=src_still('c3',9.2)
for i in range(int(6.0*FPS)):
    t=i/FPS; z=1+0.04*sm(t/6)
    cw,chh=768/z,1344/z; box=((768-cw)/2,(1344-chh)/2*0.4,(768+cw)/2,(1344-chh)/2*0.4+chh)
    a=grade(silver(fit(last,box).astype(np.float32)),0.85)
    a=a*(1-0.62*sm(t/0.6))
    a=over(a,E1,sm((t-0.2)/0.25))
    a=over(a,E2,sm((t-2.4)/0.12)); 
    if 2.4<=t<2.47: a=a*0.5+255*0.5
    a=over(a,E3,sm((t-2.8)/0.4))
    a=over(a,SL,sm((t-3.4)/0.5)); a=over(a,INFO,sm((t-3.7)/0.5))
    a=a*(1-sm((t-5.4)/0.6))
    push(a)
print('frames',len(frames),len(frames)/FPS)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','medium','-crf','19','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
for f in frames: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()

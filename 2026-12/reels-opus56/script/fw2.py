# Shared edit engine for the "Opus 5.6" ARTAS Reels redesign: 1080x1920, 24 fps
import cv2, numpy as np, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, features
W,H,FPS=1080,1920,24
cv2.setNumThreads(2)
FD='/tmp/fonts/'
FN=dict(pfi='PlayfairDisplay-Italic%5Bwght%5D.ttf',pf='PlayfairDisplay%5Bwght%5D.ttf',jost='Jost%5Bwght%5D.ttf',
        anton='Anton-Regular.ttf',cg='CormorantGaramond%5Bwght%5D.ttf',cgi='CormorantGaramond-Italic%5Bwght%5D.ttf')
def font(k,s,w=None):
    f=ImageFont.truetype(FD+FN[k],s)
    if w and k!='anton': f.set_variation_by_axes([w])
    return f
IV=(255,248,234); GOLD=(236,196,110); SOFT=(228,214,190)
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def eout(x): x=min(1,max(0,x)); return 1-(1-x)**3
# ---------- text: lines=[(text,fontkey,size,weight,color,tracking,gap_after)]
LN=['lnum','kern','liga']
def tw(s,f,tr): return sum(f.getlength(c) for c in s)+tr*(len(s)-1) if tr else f.getlength(s)
def text(lines,shadow=150,align='c',maxw=960):
    ms=[]
    for s,k,z,w,c,tr,g in lines:
        f=font(k,z,w)
        while tw(s,f,tr)>maxw: z-=2; f=font(k,z,w)
        a,d=f.getmetrics(); ms.append((s,f,c,tr,g,tw(s,f,tr),a+d))
    pad=60; ww=int(max(m[5] for m in ms))+2*pad; hh=int(sum(m[6]+m[4] for m in ms))+2*pad
    im=Image.new('RGBA',(ww,hh),(0,0,0,0)); d=ImageDraw.Draw(im); y=pad
    for s,f,c,tr,g,l,h in ms:
        x=(ww-l)/2 if align=='c' else pad
        if tr:
            for ch in s: d.text((x,y),ch,font=f,fill=c+(255,)); x+=f.getlength(ch)+tr
        else: d.text((x,y),s,font=f,fill=c+(255,),features=LN if features.check('raqm') else None)
        y+=h+g
    return shadowed(im,shadow)
def shadowed(im,sh=150):
    a=np.array(im); al=a[...,3]
    b=np.maximum(cv2.GaussianBlur(al,(0,0),22)*1.5,cv2.GaussianBlur(al,(0,0),5)*.9).clip(0,255)*(sh/255)
    af=al/255.; ba=b/255.; oa=af+ba*(1-af)
    rgb=a[...,:3]*(af/np.maximum(oa,1e-4))[...,None]
    return np.dstack([rgb,oa*255]).clip(0,255).astype(np.uint8)
def blit(fr,rgba,x,y,op=1.0,wipe=None,scale=1.0):
    if op<=0.003: return
    if scale!=1.0:
        h,w=rgba.shape[:2]; r=cv2.resize(rgba,(int(w*scale),int(h*scale)),interpolation=cv2.INTER_LINEAR)
        x+=(w-r.shape[1])/2; y+=(h-r.shape[0])/2; rgba=r
    x=int(round(x)); y=int(round(y)); h,w=rgba.shape[:2]
    x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    s=rgba[y0-y:y1-y,x0-x:x1-x]; a=s[...,3].astype(np.float32)*(op/255)
    if wipe is not None and wipe<1:
        xs=np.linspace(0,1,w)[x0-x:x1-x]; a=a*np.clip((wipe*1.35-xs)/.35,0,1).astype(np.float32)[None]
    a=a[...,None]; d=fr[y0:y1,x0:x1]
    d[:]=(d*(1-a)+s[...,:3]*a).astype(np.uint8)
class Txt:
    """soft left-to-right reveal, slight rise, soft exit"""
    def __init__(s,t0,t1,img,y,x=None,rin=.55,rout=.3,mode='wipe'):
        s.t0,s.t1,s.im,s.y,s.rin,s.rout,s.mode=t0,t1,img,y,rin,rout,mode
        s.x=(W-img.shape[1])/2 if x is None else x-60
    def draw(s,fr,t):
        if not s.t0<=t<s.t1: return
        p=(t-s.t0)/s.rin; o=min(1,(s.t1-t)/s.rout) if s.rout else 1
        if s.mode=='wipe': blit(fr,s.im,s.x,s.y+14*(1-eout(p)),ease(o),wipe=eout(min(1,p*.8)) if p<1.25 else None)
        elif s.mode=='slam':
            q=min(1,(t-s.t0)/.16); blit(fr,s.im,s.x,s.y,min(1,q*1.5)*ease(o),scale=1+.35*(1-eout(q)))
        else: blit(fr,s.im,s.x,s.y,ease(p)*ease(o))
class Label:
    """product code beside the chandelier, with a drawn gold hairline"""
    def __init__(s,t0,t1,code,dim,y,side='l'):
        s.t0,s.t1=t0,t1
        im=text([(code,'jost',44,500,IV,3,0),(dim,'jost',30,400,GOLD,2,0)],170,'l'); s.im=im; s.y=y
        s.x=84 if side=='l' else W-84-(im.shape[1]-120); 
    def draw(s,fr,t):
        if not s.t0<=t<s.t1: return
        o=ease(min(1,(s.t1-t)/.3)); p=eout((t-s.t0)/.5); L=int(116*p)
        x=int(s.x)-24
        if L>1: d=fr[int(s.y)-4:int(s.y)-4+L,x:x+3]; d[:]=(d*(1-o)+np.array(GOLD)*o).astype(np.uint8)
        blit(fr,s.im,s.x-60,s.y-60,o,wipe=eout((t-s.t0-.12)/.6))
class Scrim:
    def __init__(s,t0,t1,y0,y1,k=.55,rin=.4,rout=.4,col=(8,6,6),hold=False):
        s.t0,s.t1,s.rin,s.rout=t0,t1,rin,rout; y=np.arange(H,dtype=np.float32)
        if y1>=H: m=np.clip((y-y0)/(H-y0),0,1); m=np.clip(m*1.8,0,1); m=m*m*(3-2*m)
        else: c=(y0+y1)/2; r=(y1-y0)/2; m=np.clip(1-((y-c)/r)**2,0,1)
        s.m=(m*k); s.idx=np.where(s.m>.004)[0]; s.col=np.array(col,np.float32)
    def draw(s,fr,t):
        if not s.t0<=t<s.t1: return
        o=ease((t-s.t0)/s.rin)*ease((s.t1-t)/s.rout) if s.rout else ease((t-s.t0)/s.rin)
        a,b=s.idx[0],s.idx[-1]+1
        k=(1-s.m[a:b]*o)[:,None,None].astype(np.float32); fr[a:b]=(fr[a:b]*k+s.col*(1-k)).astype(np.uint8)
# ---------- logos
def key(p):
    a=np.array(Image.open(p).convert('RGB')).astype(np.float32); al=a.max(2); al=np.clip((al-14)/200,0,1)
    ys,xs=np.where(al>.2); y0,y1,x0,x1=ys.min()-3,ys.max()+4,xs.min()-3,xs.max()+4
    rgb=np.clip(a/np.maximum(a.max(2,keepdims=True)/255.,.05),0,255)
    # keep hue; whites stay white, golds bright
    return np.dstack([rgb,al*255]).astype(np.uint8)[y0:y1,x0:x1]
def logos(h=196):
    out=[]
    for f in ('logo-artas-avize.png','logo-artas-chandelier-en.png'):
        k=key('/tmp/w/'+f); w=int(k.shape[1]*h/k.shape[0]); out.append(np.array(Image.fromarray(k).resize((w,h),Image.LANCZOS)))
    g=44; ww=out[0].shape[1]+out[1].shape[1]+2*g+120; c=np.zeros((h+190,ww,4),np.uint8)
    c[60:60+h,60:60+out[0].shape[1]]=out[0]; x=60+out[0].shape[1]+g
    c[75:45+h,x-1:x+1]=GOLD+(200,); c[60:60+h,x+g:x+g+out[1].shape[1]]=out[1]
    im=Image.fromarray(c); d=ImageDraw.Draw(im); f=font('jost',34,400); s='artasavize.com'; l=tw(s,f,5); xx=(ww-l)/2
    for ch in s: d.text((xx,60+h+34),ch,font=f,fill=SOFT+(255,)); xx+=f.getlength(ch)+5
    return shadowed(im,170)
class Logo:
    def __init__(s,t0,y,end): 
        s.im=logos(); s.t0,s.y,s.end=t0,y,end; s.x=(W-s.im.shape[1])/2
        s.core=(s.im[...,:3].max(2)>120)&(s.im[...,3]>120)
    def draw(s,fr,t):
        if t<s.t0: return
        p=(t-s.t0)/.9; im=s.im; q=(t-s.t0-.7)/1.1
        if 0<q<1:
            im=im.copy(); h,w=im.shape[:2]; xx=np.arange(w)[None]+np.arange(h)[:,None]*.5
            g=np.exp(-((xx-(q*(w+400)-200))/55)**2)*s.core
            im[...,:3]=(im[...,:3]+(255-im[...,:3])*(g*.95)[...,None]).astype(np.uint8)
        blit(fr,im,s.x,s.y,ease(p),scale=.965+.035*eout(p))
def star(r):
    n=r*2+1; y,x=np.mgrid[-r:r+1,-r:r+1].astype(np.float32); d=np.hypot(x,y)
    g=np.exp(-(d/(r*.16))**2)+.55*np.exp(-(abs(x)/(r*.035+.6)))*np.exp(-abs(y)/(r*.3))+.55*np.exp(-(abs(y)/(r*.035+.6)))*np.exp(-abs(x)/(r*.3))
    return np.clip(g*np.clip(1-d/r,0,1),0,1)
def addlight(fr,m,x,y,col,k):
    h,w=m.shape; x=int(x-w/2); y=int(y-h/2); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    d=fr[y0:y1,x0:x1]; a=(m[y0-y:y1-y,x0-x:x1-x]*k)[...,None]
    d[:]=np.clip(d+a*np.array(col,np.float32),0,255).astype(np.uint8)
class Sparks:
    def __init__(s,t0,t1,n,box,seed=1,col=(255,214,140),drift=-22,size=(10,34)):
        r=np.random.default_rng(seed); s.t0,s.t1=t0,t1; s.col=col; s.dr=drift
        s.p=[(r.uniform(box[0],box[2]),r.uniform(box[1],box[3]),int(r.uniform(*size)*r.uniform(.5,1)),r.uniform(0,6.28),r.uniform(1.2,3)) for _ in range(n)]
        s.st={k:star(max(4,k)) for k in {q[2] for q in s.p}}
    def draw(s,fr,t):
        if not s.t0<=t<s.t1: return
        o=ease((t-s.t0)/.8)*ease((s.t1-t)/.4) 
        for x,y,z,ph,sp in s.p:
            k=max(0,np.sin(ph+t*sp))**3
            if k>.03: addlight(fr,s.st[z],x+6*np.sin(ph+t),y+s.dr*(t-s.t0),s.col,k*o)
class Snow:
    def __init__(s,t0,t1,n=130,seed=2,wind=60,k=.75):
        r=np.random.default_rng(seed); s.t0,s.t1,s.w,s.k=t0,t1,wind,k
        z=r.power(2.2,n)*0+r.uniform(0,1,n)**2.2; s.z=z; s.x=r.uniform(0,W,n); s.y=r.uniform(0,H,n); s.ph=r.uniform(0,6.28,n)
        s.r=(2+z*13); s.v=170+z*420; s.g={}
    def draw(s,fr,t):
        if not s.t0<=t<s.t1: return
        o=min(1,(s.t1-t)/.25)
        for x,y,z,r,v,ph in zip(s.x,s.y,s.z,s.r,s.v,s.ph):
            q=int(r)+1
            if q not in s.g:
                R=q*2; yy,xx=np.mgrid[-R:R+1,-R:R+1]; s.g[q]=np.exp(-(np.hypot(xx,yy)/(q*.75))**2.4).astype(np.float32)
            X=(x+s.w*(1+z)*t+18*np.sin(ph+t*1.3))%(W+60)-30; Y=(y+v*t)%(H+60)-30
            addlight(fr,s.g[q],X,Y,(205,220,250),o*s.k*(.8-.5*z))
# ---------- clips
def clip(src,ss,n,vf='',pre='minterp'):
    """n frames of a 24 fps source starting at ss, upscaled + graded"""
    f=(vf+',' if vf else '')+f'scale={W}:{H}:flags=lanczos:force_original_aspect_ratio=increase,crop={W}:{H},unsharp=5:5:0.55:5:5:0'
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{ss+.004:.4f}','-i',src,'-an','-vf',f,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,bufsize=W*H*3)
    last=None
    for i in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3:
            print('SHORT',src,ss,i,n,file=sys.stderr)
            while i<n: yield last; i+=1
            return
        last=np.frombuffer(b,np.uint8).reshape(H,W,3); yield last
    p.stdout.close(); p.wait()
def warp(fr,z,cx=.5,cy=.5,dx=0,dy=0):
    """zoom z>=1 about (cx,cy), sub-pixel smooth; clamped inside the frame"""
    if z<=1.0001 and not dx and not dy: return fr
    x=np.clip(cx*W*(1-1/z)+dx,0,W-W/z); y=np.clip(cy*H*(1-1/z)+dy,0,H-H/z)
    M=np.float32([[z,0,-x*z],[0,z,-y*z]]); return cv2.warpAffine(fr,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def bloom(fr,k=.25,th=170):
    s=cv2.resize(fr,(W//8,H//8),interpolation=cv2.INTER_AREA); g=np.clip(s.astype(np.float32)-th,0,255)*(255/(255-th))
    g=cv2.GaussianBlur(g,(0,0),7)*np.array([1,.82,.6],np.float32)*k
    g=cv2.resize(g.clip(0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR); return cv2.add(fr,g)
def shotgen(s,vf):
    """s: dict(src|gen, ss, d, z=(a,b), c=(cx,cy)), yields frames incl. tail"""
    n=round((s['d']+s.get('tail',0))*FPS)+1; a,b=s.get('z',(1,1)); cx,cy=s.get('c',(.5,.5)); fz=s.get('freeze')
    if 'gen' in s: it=(s['gen'](i/FPS) for i in range(n))
    elif 'still' in s: im=s['still']; it=(im for _ in range(n))
    else: it=clip(s['src'],s['ss'],n if not s.get('sp') else int(n*s['sp'])+2,s.get('vf',vf))
    if s.get('sp') and s['sp']>1:
        src=it
        def fast():
            k=-1; f=None
            for i in range(n):
                while k<int(i*s['sp']+1e-6): f=next(src); k+=1
                yield f
        it=fast()
    N=max(1,n-1); e=s.get('ez',lambda x:x)
    for i,f in enumerate(it):
        z=a+(b-a)*e(i/N); f=warp(f,z,cx,cy) if z>1.0001 else f
        if s.get('bloom',.22): f=bloom(f,s.get('bloom',.22))
        if 'post' in s: f=s['post'](f if f.flags.writeable else f.copy(),i/FPS)
        yield f
def render(out,shots,over,vf='',stills=None,crf=15):
    """shots[i]['tr']=(kind,len) = transition INTO shot i, overlapping the previous shot's tail"""
    T=0
    for i,s in enumerate(shots):
        s['t0']=T; T+=s['d']; s['tail']=shots[i+1].get('tr',('cut',0))[1] if i+1<len(shots) else 0
    N=round(T*FPS); print(out,'dur',round(T,3),'cuts',[round(s['t0'],3) for s in shots])
    p=None
    if stills is None:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf',str(crf),'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','2',out],stdin=subprocess.PIPE)
    want=None if stills is None else {round(x*FPS) for x in stills}; got=[]
    prev=None; f=0
    for i,s in enumerate(shots):
        g=shotgen(s,vf); n=round((s['t0']+s['d'])*FPS)-f; k,L=s.get('tr',('cut',0)); Ln=round(L*FPS)
        for j in range(n):
            fr=next(g)
            if j<Ln and prev is not None:
                o=next(prev,None)
                if o is not None:
                    x=(j+1)/(Ln+1)
                    if k=='xf': fr=cv2.addWeighted(o,1-ease(x),fr,ease(x),0)
                    elif k=='whip':
                        e=ease(x); sh=int(e*W); z=np.hstack([o,fr])[:,sh:sh+W]; kb=int(90*np.sin(np.pi*x))|1; fr=cv2.blur(z,(kb,1))
                    elif k=='zoom':
                        a=warp(o,1+.7*x**2); b=warp(fr,1+.35*(1-x)**2); fr=cv2.addWeighted(a,1-ease(x),b,ease(x),0)
                    elif k=='lift':
                        e=ease(x); sh=int(e*H); z=np.vstack([o,fr])[sh:sh+H]; kb=int(110*np.sin(np.pi*x))|1; fr=cv2.blur(z,(1,kb))
            t=f/FPS
            if want is None or f in want:
                fr=fr.copy()
                for ov in over: ov.draw(fr,t)
                if p: p.stdin.write(fr.tobytes())
                else: got.append((t,fr))
            f+=1
            if want is not None and f>max(want): break
        prev=g
        if want is not None and f>max(want): break
    if p: p.stdin.close(); p.wait()
    else:
        c=min(6,len(got)); r=-(-len(got)//c); sh=np.zeros((r*640,c*360,3),np.uint8)
        for i,(t,fr) in enumerate(got):
            m=cv2.resize(fr,(360,640),interpolation=cv2.INTER_AREA); m=m.copy(); cv2.putText(m,f'{t:.2f}',(6,22),0,.6,(0,255,0),1); sh[i//c*640:i//c*640+640,i%c*360:i%c*360+360]=m
        cv2.imwrite(out.replace('.mp4','.jpg'),sh[...,::-1])
def both(en,tr,size=72,trs=40,sh=175,enk='pfi',w=500):
    en=[en] if isinstance(en,str) else en; tr=[tr] if isinstance(tr,str) else tr
    L=[(x,enk,size,w,IV,0,-14 if i<len(en)-1 else 10) for i,x in enumerate(en)]+[(x,'jost',trs,400,GOLD,1,-6) for x in tr]
    return text(L,sh)
def go(out,shots,over,vf,stl):
    if len(sys.argv)>1 and sys.argv[1]=='s': render(out,shots,over,vf,[float(x) for x in sys.argv[2:]] or stl)
    else: render(out,shots,over,vf)
def bigstill(p,w=1900):
    i=Image.open(p).convert('RGB'); i=i.resize((w,int(i.height*w/i.width)),Image.LANCZOS); return np.array(i)
def view(im,cx,cy,vw):
    """window of width vw (fraction of image) centred at cx,cy"""
    h,w=im.shape[:2]; z=W/(vw*w); vh=vw*w*H/W; x=min(max(cx*w-vw*w/2,0),w-vw*w); y=min(max(cy*h-vh/2,0),max(0,h-vh))
    return cv2.warpAffine(im,np.float32([[z,0,-x*z],[0,z,-y*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def grade(im,b=1.0,g=1.0):
    l=(np.clip((np.arange(256)/255.)**g*b,0,1)*255).astype(np.uint8); return l[im]

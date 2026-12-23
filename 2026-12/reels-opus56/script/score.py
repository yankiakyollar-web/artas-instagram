import sys; sys.path.insert(0,'/tmp/w/s')
from compose import track,save,n
import subprocess,numpy as np
from scipy.signal import lfilter
SR=48000
def syn(tracks,bpm,name):
    save(tracks,bpm,f'/tmp/w/mus/{name}.mid')
    subprocess.run(['fluidsynth','-ni','-q','-g','0.7','-r','48000','-F',f'/tmp/w/mus/{name}.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f'/tmp/w/mus/{name}.mid'],check=True,capture_output=True)
C=lambda *x:[n(i) for i in x]
def chord(l,t,d,ns,v): l+= [(t,d,p,v) for p in ns]
def eve():
    b=lambda s:s*1.2 # 72bpm
    cel,st,hp,bs,bl,pn,ch=[],[],[],[],[],[],[]
    for k,x in enumerate(['A5','D6','F6','E6','D6','A5','C6','D6']): cel.append((b(.25)+k*.5,1,n(x),62+k))
    for k,x in enumerate(['A5','G5','F5','E5','D5']): cel.append((b(3.6)+k*.55,1,n(x),56-3*k))
    chord(st,0,b(3.4),C('D3','A3','F4'),52); chord(st,b(3.5),b(2.5),C('A#2','F3','D4'),50); chord(st,b(6),b(1.8),C('A2','E3'),40)
    on=b(8.45)
    hp+=[(b(8.05)+k*.05,1,n(x),66+k*2) for k,x in enumerate(['D3','F#3','A3','D4','F#4','A4','D5','F#5','A5','D6'])]
    for t,d,c in [(8.45,2.75,('D3','A3','D4','F#4','A4')),(11.2,1.8,('B2','F#3','D4','F#4','B4')),(13.0,1.5,('G2','D3','B3','D4','G4')),(14.5,1.5,('A2','E3','A3','C#4','G4')),(16.0,3.85,('D3','A3','D4','F#4','A4','D5'))]:
        chord(st,b(t),b(d),C(*c),86); chord(ch,b(t),b(d),C(*c[1:]),62); bs.append((b(t),b(d),n(c[0]),78))
    mel=[('F#5',8.45,.8),('A5',9.25,.4),('D6',9.65,1.5),('C#6',11.2,.5),('B5',11.7,.5),('A5',12.2,.8),('B5',13.0,.7),('D6',13.7,.8),('E6',14.5,.8),('C#6',15.3,.7),('D6',16.0,2.5)]
    for x,t,d in mel: pn.append((b(t),b(d),n(x),88)); bl.append((b(t),b(d),n(x)+12,48))
    for t0,c in [(8.45,('D4','A4','F#4','A4')),(11.2,('B3','F#4','D4','F#4')),(13.0,('G3','D4','B3','D4')),(14.5,('A3','E4','C#4','E4'))]:
        for k in range(6 if t0<9 else 4): hp.append((b(t0)+k*.5,.6,n(c[k%4]),58))
    hp+=[(b(16)+k*.12,3,n(x),62) for k,x in enumerate(['D4','A4','D5','F#5','A5','D6'])]
    syn([track(0,8,cel,95,110,72),track(1,48,st,88,110,64),track(2,46,hp,88,100,46),track(3,14,bl,60,120,80),track(4,43,bs,80,70,64),track(5,0,pn,92,95,60),track(6,52,ch,62,120,64)],72,'eve')
def mezat():
    b=lambda s:s/.6 # 100bpm
    ce,br,st,bs,tp,dr,pz=[],[],[],[],[],[],[]
    ost=['D3','D3','F3','D3','A3','D3','G3','F3']
    def os(a,z,v,up=0):
        for k in range(int(round((z-a)*2))): ce.append((a+k*.5,.42,n(ost[k%8])+up,v+(8 if k%4==0 else 0)))
    os(1,4,64); os(4,8,74); os(8,12,82,0); os(12,16,92); 
    chord(br,.33,2.2,C('D2','A2','D3'),112); tp.append((.33,2,n('D2'),120)); dr.append((.33,2,49,90))
    for beat,c,v in [(6,('D3','F3','A3'),96),(10,('F3','A3','C4'),104),(12,('A#2','D3','F3','A#3'),110),(16,('D2','A2','D3','F3','A3','D4'),124)]:
        chord(br,beat,1.4,C(*c),v); tp.append((beat,1.5,n('D2'),v)); dr.append((beat,2,49 if beat>=12 else 55,v-15))
    for k in range(4,16):
        dr+=[(k,.1,36,92 if k%2==0 else 66),(k+.5,.1,42,52)]; 
        if k%2: dr.append((k,.1,37,74))
    bs+=[(k,1.9,n(x),88) for k,x in zip(range(4,16,2),['D2','D2','F2','D2','A#1','C2'])]
    for k,x in enumerate(['A3','C4','D4','E4','F4','G4']): st.append((8+k*1.33,1.6,n(x),56+k*8))
    # macro + reveal 9.6-12.6 lush
    chord(st,16,3,C('D3','A3','F4','A4','D5'),88); chord(st,19,2,C('A#2','F3','D4','F4','A4'),80)
    pz+=[(16+k*.5,.4,n(x),66) for k,x in enumerate(['D5','F5','A5','D6','C6','A5','F5','A5','A#5','A5'])]
    # quiet man 12.6-15: only low pulse
    for k in range(4): tp.append((21+k,.8,n('D2'),66)); 
    st+=[(21,4,n('D3'),52),(21,4,n('A3'),46)]; ce+=[(21+k*.5,.4,n(['D3','A2'][k%2]),50) for k in range(8)]
    # gavel at 15.44, hat tip 16.2
    chord(br,b(15.44),1,C('D2','A2','D3','F3'),118)
    for k in range(27,31): dr+=[(k,.1,36,90),(k+.5,.1,42,55)]
    os(27,30.5,84); bs+=[(27,1.9,n('A#1'),88),(29,1.6,n('C2'),88)]
    chord(st,b(18.3),b(5.6),C('D3','A3','D4','F4','A4'),74); bs.append((b(18.3),8,n('D2'),80)); chord(br,b(18.3),2.5,C('D2','A2','D3'),88); dr.append((b(18.3),3,49,80))
    pz+=[(b(18.3)+k*.5,.9,n(x),58) for k,x in enumerate(['D5','A5','F5','A5','C6','A5','F5','E5','D5'])]
    chord(br,b(21.15),2.5,C('D3','A3','D4','F#4'),80); chord(st,b(21.15),4,C('F#4','A4','D5'),70); tp.append((b(21.15),2,n('D2'),84))
    syn([track(0,42,ce,105,50,58),track(1,61,br,96,75,64),track(2,48,st,86,95,70),track(3,33,bs,95,40,64),track(4,46,pz,88,95,76),track(8,47,tp,104,80,64),track(9,0,dr,98,35,64)],100,'mezat')
def ny():
    b=lambda s:s/.6
    pz,st,bl,hp,tp,bs,pn,br,dr=[],[],[],[],[],[],[],[],[]
    sc=['E4','F#4','G#4','A4','B4','C#5','D5','D#5','E5','F5']
    for k in range(10):
        pz+=[(k,.4,n(sc[k]),60+k*5),(k+.5,.4,n('B3'),42+k*3)]
        st.append((k,1,n(sc[k])-12,40+k*7)); bl.append((k,1,n(sc[k])+24,44+k*3))
        if k>=6: tp+=[(k+j*.25,.25,n('E2'),58+(k-6)*13+j*2) for j in range(4)]
    chord(br,8,2,C('B2','D#3','F#3','A3'),70)
    m=10
    chord(br,m,3,C('A2','E3','A3','C#4','E4'),112); tp.append((m,2,n('A2'),118)); dr.append((m,3,49,110))
    hp+=[(m-.4+j*.05,1,n(x),76) for j,x in enumerate(['A3','C#4','E4','A4','C#5','E5','A5','C#6'])]
    # waltz-like 3/4 over 0.6 s beats from 6.0s; bars of 3 beats
    bars=[('A2','C#4','E4','A4'),('F#2','C#4','F#4','A4'),('D3','D4','F#4','A4'),('E3','D4','G#4','B4')]
    mel=[('E6',0,2),('C#6',2,1),('F#6',3,2),('E6',5,1),('D6',6,1),('C#6',7,1),('B5',8,1),('C#6',9,1),('D6',10,1),('B5',11,1)]
    for i,c in enumerate(bars):
        t=m+i*3; bs.append((t,2.5,n(c[0])-0,84)); chord(st,t,3,C(*c),76)
        for j in (1,2): chord(pz,t+j,.4,C(*c[1:]),56)
    for x,t,d in mel: pn.append((m+t,d,n(x)-12,92)); bl.append((m+t,d,n(x),62))
    f=b(13.8)-1
    f=22; chord(st,f+1,b(5.9),C('A2','E3','A3','C#4','E4','A4'),84); bs.append((f+1,8,n('A2')-12,84)); chord(br,f+1,3,C('A3','C#4','E4'),70)
    for k,x in enumerate(['C#6','E6','A6','G#6','E6','F#6','E6','C#6','A5']): bl.append((f+1+k*.67,1.5,n(x),60)); pn.append((f+1+k*.67,1.2,n(x)-12,72))
    t=b(16.9); hp+=[(t+k*.1,3,n(x),66) for k,x in enumerate(['A3','E4','A4','C#5','E5','A5','C#6','E6'])]
    syn([track(0,45,pz,96,85,60),track(1,48,st,88,105,64),track(2,14,bl,64,115,78),track(3,46,hp,90,100,46),track(4,43,bs,84,70,64),track(5,0,pn,88,95,58),track(6,60,br,80,95,64),track(8,47,tp,100,80,64),track(9,0,dr,80,60,64)],100,'ny')
def tren():
    b=lambda s:s*2 # 120
    T=[0,2.25,3.75,5.5,7.75,9.75,11.0,13.0,14.25,15.75,18.5,20.0,21.5,27.0]; X=[b(t) for t in T]
    vb,bs,br,st,gt,dr,tp=[],[],[],[],[],[],[]
    chord(st,0,4.5,C('E3','B3','G4','D#5'),66); tp.append((0,2,n('E2'),104)); vb+=[(1+k*.5,.8,n(x),64) for k,x in enumerate(['B5','G5','E5','B4','D#5'])]
    walk=['E2','G2','A2','A#2','B2','D3','B2','A2']; riff=[('E3',0,.5),('F#3',.5,.5),('G3',1,.5),('F#3',1.5,.5),('E3',2,1),('B2',3,1)]
    def groove(a,z,v):
        for k in range(int(z-a)):
            t=a+k; bs.append((t,.9,n(walk[k%8]),88)); dr.extend([(t,.1,42,60),(t+.66,.1,42,44)])
            if k%2: dr.append((t,.1,38,54))
            if k%4==0: dr.append((t,.1,36,84))
        for r in range(0,int(z-a),4):
            for p,t,d in riff:
                if a+r+t<z: gt.append((a+r+t,d,n(p),v))
    groove(X[1],X[6],80)
    chord(br,X[2]+.3,1.5,C('E3','G3','B3','D#4'),104); dr.append((X[2]+.3,2,49,80))
    chord(br,X[4],1.2,C('E3','G3','A#3','D#4'),86); vb+=[(X[4]+k*.5,.6,n(x),78) for k,x in enumerate(['B5','A#5','A5','G5','F#5','G5'])]
    # standoff: drone + heartbeat, rising
    chord(st,X[6],b(3.25),C('E2','B2','E3'),66); st+=[(X[6]+k*1.6,1.7,n(x),58+k*9) for k,x in enumerate(['G4','G#4','A4','A#4'])]
    tp+=[(X[6]+k*1.0+o,.5,n('E2'),74+k*5) for k in range(6) for o in (0,.3)]
    tp.append((X[8]+.2,2,n('E2'),116)); st+=[(X[8]+.6,2.4,n(x),46) for x in ('E3','A#3')]
    h=X[9]; chord(br,h+1,3,C('C3','G3','C4','E4','B4'),112); chord(st,h,5.5,C('C3','G3','C4','E4','G4','B4'),86); dr.append((h+1,3,49,104)); bs.append((h,5,n('C2'),84))
    vb+=[(h+1+k*.5,.6,n(x),70) for k,x in enumerate(['E6','B5','G5','E5','G5','B5','E6','D6','B5'])]
    groove(X[10],X[12],70); 
    f=X[12]; chord(st,f,b(5.4),C('E3','B3','E4','G4','B4'),74); bs+=[(f+k,.9,n(walk[k%8]),70) for k in range(5)]; dr+=[(f+k,.1,42,40) for k in range(5)]
    vb+=[(f+k*.5,.8,n(x),62) for k,x in enumerate(['B5','A#5','A5','G5','F#5','E5','G5','B5'])]
    g=X[12]+5.8; chord(br,g,3.5,C('E3','B3','E4','G4','D#5','F#5'),98); tp.append((g,2,n('E2'),100)); dr.append((g,3,49,76)); vb.append((g,3,n('B5'),72)); bs.append((g,4,n('E2'),84))
    syn([track(0,11,vb,94,95,80),track(1,32,bs,98,40,64),track(2,61,br,98,85,64),track(3,48,st,86,105,60),track(4,26,gt,84,65,42),track(8,47,tp,102,85,64),track(9,0,dr,86,42,64)],120,'tren')
# ---- effects + mix
rng=np.random.default_rng(3)
def noise(d): return rng.normal(0,1,int(d*SR))
def lp(x,a): return lfilter([a],[1,a-1],x)
def hp_(x,a): return x-lp(x,a)
def ad(n_,a,r): t=np.arange(n_)/SR; return np.clip(t/a,0,1)*np.exp(-t/r)
def whoosh(d=.5): x=noise(d); N=len(x); e=np.sin(np.pi*np.linspace(0,1,N))**2; return lp(hp_(x,.02),.12)*e*1.6
def boom(d=1.6): t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(46*t+18*(1-np.exp(-t*9))/9*2))*np.exp(-t*2.6)*1.1
def click(): t=np.arange(int(.05*SR))/SR; return (np.sin(2*np.pi*2100*t)*.5+noise(.05)[:len(t)]*.4)*np.exp(-t*110)
def tick(hi=1): t=np.arange(int(.07*SR))/SR; return (np.sin(2*np.pi*(1500 if hi else 1050)*t)+.5*np.sin(2*np.pi*3700*t))*np.exp(-t*85)*.6
def bell(f=523,d=3.5):
    t=np.arange(int(d*SR))/SR; return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in [(.5,.5,.8),(1,1,1.1),(1.19,.5,1.5),(1.5,.35,1.8),(2,.5,2.3),(2.74,.25,3.2),(4.1,.12,5)])*.4
def shimmer(d=1.8):
    x=np.zeros(int(d*SR)); 
    for i in range(22):
        s=int(rng.uniform(0,d*.55)*SR); f=rng.choice([3136,3520,3951,4186,4699,5274,6272]); t=np.arange(len(x)-s)/SR; x[s:]+=np.sin(2*np.pi*f*t)*np.exp(-t*7)*rng.uniform(.03,.1)
    return x
def ice(d=1.6):
    x=np.zeros(int(d*SR))
    for i in range(70):
        s=int(d*rng.beta(1.3,2)*SR*.9); L=int(.03*SR); 
        if s+L<len(x): x[s:s+L]+=hp_(noise(.03),.4)[:L]*np.exp(-np.linspace(0,9,L))*rng.uniform(.05,.3)
    return x+lp(noise(d),.05)*np.sin(np.pi*np.linspace(0,1,len(x)))*.25
def wind(d): x=lp(noise(d),.012)*4.5; t=np.arange(len(x))/SR; return x*(.6+.4*np.sin(t*1.7))*np.clip(t/.3,0,1)*np.clip((d-t)/.6,0,1)
def steps(d):
    x=np.zeros(int(d*SR)); 
    for s in np.arange(.2,d-.2,.55): i=int(s*SR); k=int(.18*SR); x[i:i+k]+=lp(hp_(noise(.18),.05),.3)[:k]*np.sin(np.pi*np.linspace(0,1,k))**1.5*.8
    return x
def crack(): t=np.arange(int(.35*SR))/SR; return (lp(noise(.35),.5)[:len(t)]*np.exp(-t*60)*1.6+np.sin(2*np.pi*210*t)*np.exp(-t*26)*1.3+np.sin(2*np.pi*640*t)*np.exp(-t*50)*.6)
def firework(): 
    x=np.zeros(int(2.4*SR)); b_=lp(noise(2.4),.03)*7*np.exp(-np.arange(len(x))/SR*3.2); x+=b_
    for i in range(60): s=int(rng.uniform(.25,1.7)*SR); L=int(.02*SR); x[s:s+L]+=noise(.02)[:L]*np.exp(-np.linspace(0,7,L))*rng.uniform(.05,.22)
    return x
def crowd(d): x=lp(hp_(noise(d),.03),.09)*1.1; t=np.arange(len(x))/SR; return x*(.6+.4*lp(noise(d),.0004)*30)*np.clip(t/.3,0,1)*np.clip((d-t)/.4,0,1)
def train(d):
    x=lp(noise(d),.012)*4*np.clip(np.linspace(0,8,int(d*SR)),0,1)
    for s in np.arange(0,d-.3,.72):
        for o in (0,.13): i=int((s+o)*SR); k=int(.07*SR); x[i:i+k]+=lp(noise(.07),.2)[:k]*np.exp(-np.linspace(0,8,k))*1.6
    return x
def thud(): t=np.arange(int(.5*SR))/SR; return np.sin(2*np.pi*70*t)*np.exp(-t*11)*1.2+lp(noise(.5),.25)[:len(t)]*np.exp(-t*30)
def glass(f=2350): t=np.arange(int(1.6*SR))/SR; return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*k)*a for r,a,k in [(1,.5,3),(1.51,.3,4),(2.32,.25,6)])*.5
import io
FX=dict(
 eve=(19.85,[(wind(6.2),0,.5),(ice(),.1,.9),(shimmer(),1.0,.7),(steps(2.4),3.7,.5),(click(),8.42,1.1),(boom(),8.45,.35),(shimmer(),8.5,1),(shimmer(),11.2,.6),(shimmer(),16.5,.6)]),
 mezat=(24.0,[(crowd(8),2.4,.28),(click(),.18,1),(boom(),.2,.8),(whoosh(),2.2,.6),(shimmer(1.2),3.9,.7),(whoosh(),4.6,.6),(shimmer(1.2),6.1,.9),(whoosh(),7.0,.6),(whoosh(),9.4,.7),(shimmer(),10.0,1),(whoosh(),12.4,.5),(crack(),15.44,1.5),(boom(),15.44,.6),(crack(),15.98,1.0),(whoosh(),18.1,.4),(shimmer(),18.6,.8),(shimmer(),21.2,.7)]),
 ny=(19.8,[(tick(k%2==0),k*.6,.75+.04*k) for k in range(10)]+[(click(),t,.35) for t in (.5,.8,1.2,1.6,2.0,2.9)]+[(bell(440),6.0,1.0),(bell(440),7.8,.6),(bell(440),9.6,.45),(boom(),6.0,.7),(firework(),6.15,.8),(firework(),7.3,.55),(firework(),8.6,.35),(shimmer(),6.1,1),(shimmer(),11,.7),(shimmer(),13.9,.8),(shimmer(),17,.7)]),
 tren=(27.0,[(thud(),.02,.9),(train(3.4),2.2,.5),(train(12),5.5,.12),(whoosh(),2.05,.6),(whoosh(),5.3,.6),(whoosh(),7.55,.6),(thud(),14.35,1.1),(whoosh(),15.6,.6),(shimmer(),16.6,1),(glass(),19.3,.45),(glass(2093),20.7,.45),(shimmer(),21.7,.7),(shimmer(),24.5,.7)]))
def mix(name):
    d,ev=FX[name]; N=int(d*SR)
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/w/mus/{name}.wav','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
    m=np.frombuffer(raw,np.float32).reshape(-1,2)[:N].astype(float); m=np.pad(m,((0,N-len(m)),(0,0)))
    m*=.5/np.sqrt((m**2).mean())*.28; fx=np.zeros((N+SR*6,2))
    for i,(s,t,g) in enumerate(ev):
        k=int(t*SR); p=.5+(.18 if i%2 else -.18)*(len(s)<SR*2); fx[k:k+len(s)]+=(s*g*.42)[:,None]*np.array([1-p,p])*2**.5
    # short hall on effects
    L=int(.9*SR); ir=noise(.9)*np.exp(-np.arange(L)/SR*6); from scipy.signal import fftconvolve
    wet=np.stack([fftconvolve(fx[:,c],ir)[:len(fx)] for c in (0,1)],1)*.012; o=m+(fx+wet)[:N]
    f=int(.8*SR); o[-f:]*=np.linspace(1,0,f)[:,None]**1.3; o=np.tanh(o*.9)
    import wave; w=wave.open(f'/tmp/w/mus/{name}_mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32000).astype(np.int16).tobytes()); w.close()
    rms=[round(20*np.log10(np.sqrt((o[int(i*SR):int((i+1)*SR)]**2).mean())+1e-6)) for i in range(int(d))]; print(name,'per-sec dB',rms)
if __name__=='__main__':
    for x in sys.argv[1:]: globals()[x](); mix(x)

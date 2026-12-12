# music + synthesised SFX for The Silver Job. python3 mix.py music.wav video.mp4 out.mp4
import sys, subprocess, numpy as np, wave
SR=48000
def readwav(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
mus=readwav(sys.argv[1]); N=int(32.4*SR)
mus=mus[:N] if len(mus)>=N else np.pad(mus,((0,N-len(mus)),(0,0)))
fade=np.ones(N); fs=int(31.0*SR); fade[fs:]=np.linspace(1,0,N-fs); mus*=fade[:,None]
rng=np.random.default_rng(3); out=mus*0.8
def add(sig,t,g=1.0):
    i=int(t*SR); s=sig[:max(0,min(len(sig),N-i))]; out[i:i+len(s)]+=g*s[:,None]
def lp(x,a):  # one-pole lowpass
    y=np.empty_like(x); acc=0.0
    for i,v in enumerate(x): acc+=a*(v-acc); y[i]=acc
    return y
def whoosh(d=0.35):
    n=int(d*SR); x=rng.normal(0,1,n).astype(np.float32); env=np.sin(np.linspace(0,np.pi,n))**2
    return lp(x,0.08)*env*0.9
def shutter():
    n=int(0.09*SR); x=rng.normal(0,1,n)*np.exp(-np.linspace(0,9,n)); y=x.copy()
    m=int(0.05*SR); y[m:]+=rng.normal(0,1,n-m)*np.exp(-np.linspace(0,12,n-m))*0.8
    return (y*0.5).astype(np.float32)
def scratch():
    n=int(0.45*SR); t=np.arange(n)/SR; f=900*np.exp(-t*5)+120
    ph=np.cumsum(2*np.pi*f/SR); x=np.sign(np.sin(ph))*0.3+rng.normal(0,0.25,n)
    return (lp(x,0.25)*np.exp(-t*3)).astype(np.float32)
for t in (4.8,6.4,8.0,15.6): add(whoosh(),t-0.3,0.35); add(shutter(),t,0.9)
add(shutter(),1.2,0.6); add(shutter(),11.4,0.6)
add(scratch(),20.35,0.9)
# duck music during the record-scratch stop
out=np.clip(out,-1,1)
pk=np.abs(out).max(); out=out/pk*0.89
w=wave.open('/tmp/rj/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[2],'-i','/tmp/rj/mix.wav','-map','0:v','-map','1:a','-c:v','copy',
  '-af','loudnorm=I=-14:TP=-1.5','-c:a','aac','-b:a','192k','-shortest',sys.argv[3]])
print('ok')

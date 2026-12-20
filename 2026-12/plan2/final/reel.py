import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
clip,out,ten,ttr,een,etr,code=sys.argv[1:8]
W,H=1080,1920
SERI='/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf'
SER='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
IV=(243,238,229);GOLD=(205,176,124)
strip=np.asarray(Image.open('/tmp/w4/strip.png').convert('RGB')).astype(np.float32)
ref=np.median(np.concatenate([strip[:,:60],strip[:,-60:]],1),axis=1,keepdims=True)
al=np.clip(((strip-ref).max(2)-10)/50,0,1)[...,None]
col=np.where(al>0.02,(strip-ref*(1-al))/np.maximum(al,0.02),0)
logo=Image.fromarray(np.concatenate([np.clip(col,0,255),al*255],2).astype(np.uint8),'RGBA')
def ctext(d,y,t,f,c):
    w=d.textlength(t,font=f);d.text(((W-w)/2,y),t,font=f,fill=c)
def grad(top,h0,h1,a):
    g=Image.new('RGBA',(W,H),(0,0,0,0));px=g.load()
    for y in range(h0,h1):
        t=(y-h0)/(h1-h0); t=1-t if top else t
        v=int(a*t)
        for x in range(0,W): px[x,y]=(8,6,4,v)
    return g
# title
import os
TB=os.environ.get('TBOT')
if TB:
    T=grad(False,H-700,H,210);d=ImageDraw.Draw(T);Y=H-330
else:
    T=grad(True,0,460,200);d=ImageDraw.Draw(T);Y=100
ctext(d,Y,ten,ImageFont.truetype(SERI,62),IV)
d.line([(W/2-40,Y+90),(W/2+40,Y+90)],fill=GOLD,width=2)
ctext(d,Y+108,ttr,ImageFont.truetype(SERI,42),(214,206,192))
T.save('/tmp/w4/reels/ov_t.png')
# end
E=grad(False,H-900,H,235);d=ImageDraw.Draw(E)
ctext(d,H-620,een,ImageFont.truetype(SERI,58),IV)
ctext(d,H-540,etr,ImageFont.truetype(SERI,40),(214,206,192))
E.alpha_composite(logo,(0,H-430))
ctext(d,H-200,code,ImageFont.truetype(SER,30),GOLD)
ctext(d,H-150,'artasavize.com',ImageFont.truetype(SER,28),(190,182,170))
E.save('/tmp/w4/reels/ov_e.png')
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',clip]))
es=dur-3.2
fc=(f"[0:v]scale=1098:1920,crop=1080:1920,setsar=1[v];"
    f"[1:v]format=rgba,fade=in:st=0.7:d=0.5:alpha=1,fade=out:st=3.4:d=0.6:alpha=1[t];"
    f"[2:v]format=rgba,fade=in:st={es}:d=0.7:alpha=1[e];"
    f"[v][t]overlay=0:0:enable='lt(t,4.1)'[a];[a][e]overlay=0:0:enable='gte(t,{es})'[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i',clip,'-loop','1','-t',str(dur),'-i','/tmp/w4/reels/ov_t.png','-loop','1','-t',str(dur),'-i','/tmp/w4/reels/ov_e.png',
 '-filter_complex',fc,'-map','[o]','-map','0:a?','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True)

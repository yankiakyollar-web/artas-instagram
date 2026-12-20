import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
O = sys.argv[1]
SER='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
SERI='/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'
SANS='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
GOLD=(205,176,124); IV=(243,238,229); MIST=(168,160,148)
items=[('2026-12-23-3148-yali.jpg','3148','3148/28','Turquoise, borrowed from the Bosphorus.','Turkuaz, Boğaz’dan ödünç.'),
('2026-12-25-3125-1.jpg','3125-aile','3125  ·  ONE FAMILY  ·  TEK AİLE','Swipe through the family in our new post.','Yeni gönderide aileyi kaydırarak görün.')]
def ctext(d,y,t,f,c):
    w=d.textlength(t,font=f); d.text(((1080-w)/2,y),t,font=f,fill=c)
for src,key,kick,en,tr in items:
    im=Image.open(O+src).convert('RGB')
    bg=im.resize((1080,1920)).filter(ImageFilter.GaussianBlur(60))
    bg=Image.blend(bg,Image.new('RGB',bg.size,(11,10,9)),0.82)
    bg.paste(im.resize((880,1100),Image.LANCZOS),(100,250))
    d=ImageDraw.Draw(bg)
    d.rectangle((99,249,980,1350),outline=GOLD,width=1)
    ctext(d,150,kick,ImageFont.truetype(SANS,30),GOLD)
    fe=ImageFont.truetype(SERI,44 if len(en)<40 else 36); ctext(d,1400,en,fe,IV)
    ctext(d,1464,tr,ImageFont.truetype(SER,32),MIST)
    ctext(d,1620,'GET A QUOTE: LINK IN BIO',ImageFont.truetype(SANS,30),GOLD)
    ctext(d,1665,'Teklif için: link bio’da',ImageFont.truetype(SERI,30),MIST)
    d.line((440,1725,640,1725),fill=GOLD,width=1)
    ctext(d,1745,'artasavize.com/instagram',ImageFont.truetype(SANS,24),MIST)
    bg.save(O+f'hikaye-{key}.jpg',quality=93)

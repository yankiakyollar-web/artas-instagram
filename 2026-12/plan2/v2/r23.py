from lib import *
b=wall((22,62,62))
fx0,fy0,fx1,fy1=70,470,1010,1060
b=shadow_box(b,fx0,fy0,fx1,fy1)
b=paste_art(b,'venus.png',(0,0,1400,880),fx0+34,fy0+34,fx1-fx0-68,fy1-fy0-68,grade=0.92)
b=frame(b,fx0,fy0,fx1,fy1)
b=warmglow(b,540,430,700,0.30)
b=put(b,'3148-28',540,-10,1000,glow=0.9,shadow=0.5)
save(b,'Turquoise, borrowed from the Bosphorus.','Turkuaz, Boğaz’dan ödünç.',('3148/28','·','H 140','·','Ø 125 cm'),'r23-3148-venus.jpg',kicker=('RENAISSANCE',))

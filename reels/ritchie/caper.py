# Original caper groove for "The Silver Job" (ARTAS F3114 Reels). 100 bpm, 4/4, E minor.
# Bars (2.4 s each): 1 intro hit/title | 2 plan | 3-4 freeze name cards (stop-time) | 5 look-up + chandelier card
# 6-9 heist (full groove, break at end of 9) | 10-11 morning tea (posh strings) | 12-13 end card + sting
import sys; sys.path.insert(0,'/tmp/w/mus')
from compose import track, save, n
bpm=100
bass=[];dr=[];org=[];gtr=[];brass=[];strg=[];vib=[];pizz=[]
riff=[('E2',0,.4),('E2',.5,.3),('G2',1,.4),('E2',1.5,.4),('A2',2,.4),('Bb2',2.5,.4),('B2',3,.4),('D3',3.5,.4)]
riff2=[('A2',0,.4),('A2',.5,.3),('C3',1,.4),('A2',1.5,.4),('B2',2,.4),('D3',2.5,.4),('D#3',3,.4),('F#3',3.5,.4)]
def groove(o,loud=1.0,fill=False):
    for k in range(4):
        dr.append((o+k,0.1,42,int(70*loud))); dr.append((o+k+0.5,0.1,42,int(55*loud)))
    dr.extend([(o,0.2,36,int(105*loud)),(o+1.75,0.2,36,int(80*loud)),(o+2.5,0.2,36,int(95*loud)),(o+1,0.2,38,int(105*loud)),(o+3,0.2,38,int(110*loud))])
    if fill: dr.extend([(o+3+k*0.25,0.1,[38,45,47,50][k],95) for k in range(4)])
def stab(o,notes,v=100,d=0.25):
    for x in notes: brass.append((o,d,n(x),v))
def org_ch(o,notes,d=0.3,v=70):
    for x in notes: org.append((o,d,n(x),v)); org.append((o+1.5,d,n(x),v-10))
Em=['E4','G4','B4','D5']; Am=['A4','C5','E5','G5']; B7=['B3','D#4','F#4','A4']
# bar 1: intro — snare roll into big hit + title
o=0
dr += [(o+k*0.125,0.1,38,40+k*4) for k in range(16)] + [(o+2,0.3,49,120),(o+2,0.3,36,120)]
stab(o+2,['E3','B3','E4','G4','B4'],120,1.6); bass.append((o+2,1.8,n('E1'),115))
# bar 2: plan — groove starts
o=4; groove(o,0.9); bass += [(o+t,d,n(p),100) for p,t,d in riff]; org_ch(o,Em)
gtr += [(o+0.5,0.15,n('E4'),80),(o+1.5,0.15,n('G4'),80),(o+2.5,0.15,n('B4'),80),(o+3.5,0.15,n('Bb4'),80)]
# bars 3-4: stop-time freezes at beats 8, 10.66, 13.33 (=4.8s, 6.4s, 8.0s); each a hit then silence with bass tick
for f in (8, 8+8/3, 8+16/3):
    stab(f,['E4','G4','Bb4','D5'],115,0.35); dr += [(f,0.3,49,110),(f,0.2,36,110)]
    bass.append((f,0.3,n('E2'),110))
    vib += [(f+0.4+k*0.12,0.6,n(x),60) for k,x in enumerate(['E6','G6','B6'])]
    dr += [(f+1.33,0.1,42,50),(f+1.83,0.1,42,50)]
# bar 5: look up + chandelier card — suspense: tremolo strings + vibes cascade, ending in hit at beat 19
o=16
for x in ['E4','B4','E5']: strg.append((o,3,n(x),70))
vib += [(o+k*0.25,0.8,n(x),70) for k,x in enumerate(['B5','D6','E6','G6','B6','D7','E7','G7'])]
dr += [(o+k*0.25,0.1,38,30+k*6) for k in range(12)]
stab(o+3,['E3','B3','E4','G4','B4'],120,0.9); dr += [(o+3,0.3,49,120),(o+3,0.2,36,120)]
# bars 6-9: heist — full groove, guitar twang lead, brass answers
for b in range(4):
    o=20+b*4; r = riff2 if b==2 else riff
    groove(o,1.0,fill=(b==1))
    bass += [(o+t,d,n(p),105) for p,t,d in r]
    org_ch(o, Am if b==2 else (B7 if b==3 else Em))
lead=[('B4',20,0.5),('D5',20.5,0.5),('E5',21,1),('G5',22.5,0.5),('F#5',23,0.5),('E5',23.5,0.5),
      ('B4',24,0.5),('D5',24.5,0.5),('E5',25,0.75),('D5',25.75,0.25),('B4',26,1),('A4',27,0.5),('B4',27.5,0.5),
      ('C5',28,0.5),('E5',28.5,0.5),('A5',29,1),('G5',30,0.5),('E5',30.5,0.5),('C5',31,1),
      ('D#5',32,0.5),('F#5',32.5,0.5),('A5',33,0.75)]
gtr += [(t,d,n(p),95) for p,t,d in lead]
stab(23,['E4','G4','B4'],100); stab(27,['E4','G4','B4'],100); stab(31,['A4','C5','E5'],100)
# end of bar 9: everything stops at beat 34 (record scratch added in mix) -> 1.9 beats silence
# bars 10-11: morning tea — posh string quartet waltz-ish in E major (comic contrast), pizz bass
o=36
tea=[('B2',['E4','G#4','B4']),('A2',['E4','A4','C#5']),('F#2',['D#4','A4','B4']),('E2',['E4','G#4','B4'])]
for i,(bn,ch) in enumerate(tea):
    t=o+i*2
    pizz.append((t,0.4,n(bn),85)); pizz.append((t+1,0.4,n(bn)+7,70))
    for x in ch: strg.append((t,1.9,n(x),62))
melt=[('G#5',36,1),('B5',37,1),('A5',38,1.5),('G#5',39.5,0.5),('F#5',40,1),('A5',41,1),('G#5',42,2)]
strg += [(t,d,n(p),82) for p,t,d in melt]
# bars 12-13: end card — groove returns softer, ends on sting at beat 50
o=44; groove(o,0.75); bass += [(o+t,d,n(p),95) for p,t,d in riff]; org_ch(o,Em,v=60)
o=48
stab(o,['E3','B3','E4','G4','B4','D5'],118,0.4); dr += [(o,0.3,49,120),(o,0.2,36,120)]
stab(o+2,['E3','B3','E4','G4','B4','D#5'],110,3.5); bass.append((o+2,3.5,n('E1'),110)); dr += [(o+2,4,49,90)]
vib += [(o+2+k*0.15,2.5,n(x),65) for k,x in enumerate(['E6','G#6','B6','D#7'])]
save([track(0,33,bass,110,30,60),track(9,0,dr,105,40,64),track(1,17,org,70,60,40),track(2,27,gtr,92,70,84),
      track(3,61,brass,100,60,64),track(4,48,strg,88,90,70),track(5,11,vib,75,100,90),track(6,45,pizz,85,70,56)],
     bpm,'/tmp/w/mus/caper.mid'); print('ok')

import mido, sys
TPQ=480
def track(ch, prog, ns, vol, rev=80, pan=64, cho=0):
    ev=[(0,mido.Message('program_change',channel=ch,program=prog)),
        (0,mido.Message('control_change',channel=ch,control=7,value=vol)),
        (0,mido.Message('control_change',channel=ch,control=10,value=pan)),
        (0,mido.Message('control_change',channel=ch,control=93,value=cho)),
        (0,mido.Message('control_change',channel=ch,control=91,value=rev))]
    for o,d,p,v in ns:
        ev.append((int(o*TPQ),mido.Message('note_on',channel=ch,note=p,velocity=max(1,min(127,int(v))))))
        ev.append((int((o+d)*TPQ),mido.Message('note_off',channel=ch,note=p,velocity=0)))
    ev.sort(key=lambda e:(e[0],e[1].type=='note_on'))
    t=mido.MidiTrack();last=0
    for at,m in ev: t.append(m.copy(time=at-last)); last=at
    return t
N=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def n(s):
    # 'F#5' -> midi
    b=N[s[0]]; i=1
    while i<len(s) and s[i] in '#b': b+=1 if s[i]=='#' else -1; i+=1
    return b+12*(int(s[i:])+1)
def save(tracks,bpm,path):
    mf=mido.MidiFile(ticks_per_beat=TPQ)
    t0=mido.MidiTrack(); t0.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm))); mf.tracks.append(t0)
    for t in tracks: mf.tracks.append(t)
    mf.save(path)


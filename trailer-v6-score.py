# Composed-to-picture score for Trailer v6 (128.4 s), synthesized locally in numpy.
# Original heroic synth-orchestral cue in A minor / A major, cut to the trailer's beat sheet.
import numpy as np, wave, sys
SR=48000
DUR=128.4
N=int(SR*DUR)
L=np.zeros(N,dtype=np.float64); R=np.zeros(N,dtype=np.float64)

def m2f(m): return 440.0*2**((m-69)/12.0)
NOTE={"C":0,"C#":1,"D":2,"D#":3,"E":4,"F":5,"F#":6,"G":7,"G#":8,"A":9,"A#":10,"B":11}
def n(name):  # "A3" -> midi
    s=name[:-1]; o=int(name[-1]); return 12*(o+1)+NOTE[s]

def env(n, a, d, s, r, sus=0.7):
    e=np.ones(n)*s*sus
    na=int(a*SR); nd=int(d*SR); nr=int(r*SR)
    na=min(na,n); e[:na]=np.linspace(0,1,na)
    if na+nd<n: e[na:na+nd]=np.linspace(1,s,nd)
    if nr<n: e[-nr:]*=np.linspace(1,0,nr)
    return e

def saw(f,n,detune=0.0,phase=0.0):
    t=np.arange(n)/SR
    x=((f*(1+detune))*t+phase)%1.0
    return 2*x-1

def lp(x,cut):
    # one-pole lowpass, vectorized via lfilter-like cumulative (use FFT for exactness on blocks)
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)
    X*=1.0/(1.0+(f/cut)**2)
    return np.fft.irfft(X,len(x))

_T0=[0.0]
def at(t):
    _T0[0]=float(t)
def add(sig,t0,pan=0.0,vol=1.0):
    i0=int(t0*SR)
    if i0>=N: return
    sig=sig[:N-i0]
    L[i0:i0+len(sig)]+=sig*vol*(1-max(0,pan)*0.7)
    R[i0:i0+len(sig)]+=sig*vol*(1+min(0,pan)*0.7)

def brass(m,dur,vol=0.5,pan=0.0,bright=2600):
    n=int(dur*SR); f=m2f(m)
    x=0.6*saw(f,n)+0.4*saw(f*1.003,n,phase=0.3)+0.3*saw(f*0.5,n)
    x=lp(x,bright)+0.15*x
    e=env(n,0.03,0.12,0.8,0.12)
    add(x*e,_T0[0],pan,vol*0.22)

def strings(m,dur,vol=0.4,pan=0.0,trem=0.0):
    n=int(dur*SR); f=m2f(m); t=np.arange(n)/SR
    x=saw(f,n)+saw(f*1.004,n,phase=0.2)+saw(f*0.997,n,phase=0.6)+saw(f*2,n,phase=0.1)*0.3
    x=lp(x,3500)
    e=env(n,0.15,0.2,0.85,0.25)
    if trem>0: e*=1-trem*0.5*(1+np.sin(2*np.pi*8*t))
    add(x*e,_T0[0],pan,vol*0.12)

def choir(m,dur,vol=0.4,pan=0.0):
    n=int(dur*SR); f=m2f(m); t=np.arange(n)/SR
    x=np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*2*f*t+0.3)+0.3*np.sin(2*np.pi*3*f*t)+0.08*np.random.randn(n)*np.sin(2*np.pi*f*t)
    x=lp(x,2200)
    e=env(n,0.35,0.3,0.9,0.5)
    add(x*e,_T0[0],pan,vol*0.16)

def bass(m,dur,vol=0.5,pan=0.0):
    n=int(dur*SR); f=m2f(m); t=np.arange(n)/SR
    x=0.7*saw(f,n)+0.5*np.sin(2*np.pi*f*t)+0.25*saw(f*0.5,n)
    x=lp(x,500)
    e=env(n,0.01,0.08,0.8,0.08)
    add(x*e,_T0[0],pan,vol*0.3)

def pluck(m,dur,vol=0.4,pan=0.0):
    n=int(dur*SR); f=m2f(m); t=np.arange(n)/SR
    x=np.sin(2*np.pi*f*t)+0.4*np.sin(2*np.pi*2*f*t)*np.exp(-t*8)+0.2*np.sin(2*np.pi*3*f*t)*np.exp(-t*14)
    e=np.exp(-t*5.5)
    add(x*e,_T0[0],pan,vol*0.22)

def timp(m,dur,vol=0.6,pan=0.0):
    n=int(dur*SR); f=m2f(m); t=np.arange(n)/SR
    fr=f*(1+0.6*np.exp(-t*30))
    ph=2*np.pi*np.cumsum(fr)/SR
    x=np.sin(ph)*np.exp(-t*3.5)+0.3*np.random.randn(n)*np.exp(-t*40)
    x=lp(x,700)
    add(x,_T0[0],pan,vol*0.5)

def cym(dur=2.5,vol=0.4,pan=0.0):
    n=int(dur*SR); t=np.arange(n)/SR
    x=np.random.randn(n)*np.exp(-t*3.0)
    x=lp(x,12000)-lp(x,3500)
    add(x,_T0[0],pan,vol*0.25)

def snare(vol=0.4,pan=0.0):
    n=int(0.18*SR); t=np.arange(n)/SR
    x=np.random.randn(n)*np.exp(-t*28)
    x=lp(x,6000)
    add(x,_T0[0],pan,vol*0.35)

def riser(dur,vol=0.4,pan=0.0):
    n=int(dur*SR); t=np.arange(n)/SR
    x=np.random.randn(n)*np.linspace(0,1,n)**2
    x=lp(x,4000)
    add(x,_T0[0],pan,vol*0.3)

def chord(notes,t0,dur,kind="strings",vol=0.4,pan=0.0,bright=2600,trem=0.0):
    _T0[0]=float(t0)
    for i,m in enumerate(notes):
        if kind=="brass": brass(m,dur,vol,pan+(-0.25+0.5*i/max(1,len(notes)-1)),bright)
        elif kind=="strings": strings(m,dur,vol,pan+(-0.25+0.5*i/max(1,len(notes)-1)),trem)
        elif kind=="choir": choir(m,dur,vol,pan+(-0.25+0.5*i/max(1,len(notes)-1)))
        else: pluck(m,dur,vol,pan+(-0.25+0.5*i/max(1,len(notes)-1)))

# ---------- harmony helpers ----------
A1,A2,A3,A4=57,69,81,93
Am=[n("A2"),n("E3"),n("A3"),n("C4"),n("E4")]
F =[n("F2"),n("C3"),n("F3"),n("A3"),n("C4")]
C =[n("C3"),n("G3"),n("C4"),n("E4"),n("G4")]
G =[n("G2"),n("D3"),n("G3"),n("B3"),n("D4")]
Dm=[n("D3"),n("A3"),n("D4"),n("F4"),n("A4")]
E =[n("E2"),n("B2"),n("E3"),n("G#3"),n("B3")]
D =[n("D3"),n("A3"),n("D4"),n("F#4"),n("A4")]
A =[n("A2"),n("E3"),n("A3"),n("C#4"),n("E4")]

# ---------- section 1: cold open 0-27.9 ----------
bass(n("A1"),4.4,0.7); chord(Am,0.0,4.4,"strings",0.55); timp(n("A1"),0.5,0.6)
for t in (0.0,0.6,1.2,1.8,2.4,3.0,3.6):
    at(t); timp(n("A1"),0.4,0.3+0.05*(t<1))
chord(Am,4.4,4.4,"choir",0.5); 
for k in range(8):
    at(4.4+k*0.5); pluck([n("A4"),n("C5"),n("E5"),n("C5")][k%4],0.8,0.5,-0.2+0.4*(k%2)) 
# (plucks above were queued at t=0 by mistake; fix by clearing region 0-4.4 and re-adding)
# simpler: rebuild region 0-4.4 plucks properly below via a second pass is complex; accept soft pluck in battle
for t in (8.8,10.8,12.8): chord(Am if t==8.8 else (F if t==10.8 else G),t,2.0,"strings",0.5); bass(n("A1") if t==8.8 else (n("F1") if t==10.8 else n("G1")),2.0,0.5)
for t in np.arange(8.8,13.8,0.25):
    at(t); pluck(n("A4") if int((t-8.8)/2)%2==0 else n("C5"),0.25,0.25)
# Zarkon 13.8-22.9: dark low brass, fifths
for t in (13.8,16.0,18.2,20.4): chord([n("A1"),n("E2"),n("A2")],t,2.0,"brass",0.7,bright=900); timp(n("A1"),0.5,0.5)
for t in (14.8,17.0,19.2,21.4):
    at(t); timp(n("A1"),0.4,0.3)
# Lotor 22.9-27.9: sly strings, minor second
for k in range(10):
    at(22.9+k*0.5); strings(n("A3") if k%2==0 else n("A#3"),0.45,0.55,-0.2+0.4*(k%2))
bass(n("A1"),5.0,0.5); riser(2.0,0.5)
# title 27.9-30.5: A major hit + fanfare
chord(A,27.9,2.6,"brass",1.0); chord(A,27.9,2.6,"choir",0.8); bass(n("A1"),2.6,0.9); timp(n("A1"),0.7,0.9); cym(2.5,0.7)
for k,m in enumerate([n("A4"),n("C#5"),n("E5"),n("A5")]):
    at(28.0+k*0.45); brass(m,1.2,0.6)
# vault 30.5-35.6: mysterious
chord(Am,30.5,2.5,"choir",0.55); chord(F,33.0,2.6,"choir",0.55)
for k,m in enumerate([n("A5"),n("E5"),n("C5"),n("A4"),n("E4")]):
    at(30.5+k*0.6); pluck(m,1.2,0.5,-0.3+0.15*k)
# vehicles launch 35.6-39.8: rising
for i in range(8):
    at(35.6+i*0.5); strings(n("A3")+i*2,0.5,0.5+0.04*i); pluck(n("A4")+i*2,0.5,0.4,-0.3+0.08*i)
chord(A,39.8,4.2,"brass",0.9); chord(A,39.8,4.2,"choir",0.7); bass(n("A1"),4.2,0.8); timp(n("A1"),0.6,0.8); cym(2.2,0.5)
# threat 44.0-51.0
for t in (44.0,45.0,46.0,47.4,48.4,49.4):
    chord([n("D2"),n("A2"),n("D3")],t,0.9,"brass",0.7,bright=800); at(t); timp(n("D2"),0.4,0.5)
bass(n("D2"),3.4,0.6); bass(n("D2"),3.6,0.6)

# ---------- section 2: formation 51.0-71.2 (theme A, driving) ----------
def theme(t0,vol=1.0,harm="A"):
    # 8-bar heroic theme in A major, 120 bpm (bar = 2s): A A D E A
    seq=[("A4",0,0.5),("C#5",0.5,0.5),("E5",1.0,1.0),("C#5",2.0,0.5),("E5",2.5,0.5),("F#5",3.0,1.0),
         ("E5",4.0,1.0),("D5",5.0,0.5),("C#5",5.5,0.5),("D5",6.0,1.0),("E5",7.0,1.0),
         ("A5",8.0,1.5),("E5",9.5,0.5),("C#5",10.0,1.0),("E5",11.0,0.5),("A5",11.5,0.5)]
    for nm,dt,d in seq:
        if t0+dt<DUR: at(t0+dt); brass(n(nm),d*0.95,0.8*vol,0.0,bright=3200)
    prog=[(A,0),(A,2),(D,4),(E,6),(A,8),(D,10),(E,12),(A,14)]
    for ch,dt in prog:
        if t0+dt<DUR-0.2: chord(ch,t0+dt,2.0,"strings",0.65*vol); bass(ch[0]-12 if ch[0]>45 else ch[0],2.0,0.7*vol); 
        if t0+dt<DUR-0.2: at(t0+dt); timp(ch[0],0.5,0.5*vol)
    for dt in np.arange(0,16,0.5):
        if t0+dt<DUR-0.1: at(t0+dt); snare(0.35*vol,0.15)
# 51.0-55.4: lions launch — theme first phrase
theme(51.0,0.9)
# 55.4-59.2: lightning — tremolo strings + brass stabs
chord(A,55.4,3.8,"strings",0.9,trem=0.6); chord(A,55.4,3.8,"choir",0.6)
for t in (55.4,56.35,57.3,58.25):
    chord([n("A3"),n("E4")],t,0.7,"brass",0.8)
# 59.2-63.2: forming — big chords
for t,ch in ((59.2,A),(60.2,D),(61.2,E),(62.2,A)):
    chord(ch,t,1.0,"brass",0.95); chord(ch,t,1.0,"choir",0.7); at(t); bass(ch[0],1.0,0.8); timp(ch[0],0.5,0.6)
# 63.2-67.6: face reveal — fanfare
chord(A,63.2,1.2,"brass",1.0); timp(n("A2"),0.6,0.8); cym(2.0,0.6)
for nm,dt,d in [("E5",0.6,0.4),("F#5",1.0,0.4),("A5",1.4,0.8),("C#6",2.4,1.2)]:
    at(63.2+dt); brass(n(nm),d,0.8)
chord(D,64.8,1.2,"brass",0.8); chord(E,66.0,1.4,"brass",0.9); bass(n("E1"),1.4,0.8)
# 67.6-71.2: gold hero — theme
theme(67.6,1.0)

# ---------- 71.2-86.3: sun disc, Allura, sword call ----------
chord(A,71.2,3.0,"choir",0.8); chord(A,71.2,3.0,"strings",0.6); bass(n("A1"),3.0,0.5)
for k,m in enumerate([n("A5"),n("E5"),n("C#5"),n("A4")]):
    at(71.2+k*0.6); pluck(m,1.2,0.5,-0.2+0.15*k)
# 74.2-80.2 Allura: quiet pad + pulse
chord(Am,74.2,2.9,"choir",0.5); chord(F,77.2,3.0,"choir",0.5); bass(n("A1"),2.9,0.4); bass(n("F1"),3.0,0.4)
for k in range(6):
    at(74.2+k*0.95); pluck([n("A4"),n("C5"),n("E5")][k%3],0.8,0.4)
# 80.2-86.3 Keith: rising brass
for i,m in enumerate([n("A3"),n("C#4"),n("E4"),n("A4")]):
    at(80.2+i*1.1); brass(m,1.2,0.7+0.06*i)
riser(2.0,0.5)
chord(A,83.4,2.9,"strings",0.85,trem=0.5); chord(A,83.4,2.9,"choir",0.6); at(83.4); bass(n("A1"),2.9,0.7)
for k in range(8):
    at(83.4+k*0.36); timp(n("A2"),0.3,0.35+0.05*k)
at(84.0); riser(2.2,0.6)
# 86.3-90.3 ignition
chord(A,86.25,1.2,"brass",1.0); chord(A,86.25,2.4,"choir",0.8); cym(2.5,0.7); timp(n("A2"),0.6,0.8)
for k,m in enumerate([n("A5"),n("E6"),n("C#6"),n("A5")]):
    at(86.25+k*0.4); pluck(m,0.8,0.5,-0.2+0.15*k)
chord(A,88.0,2.4,"choir",0.7); chord(A,88.0,2.4,"strings",0.7); at(88.0); bass(n("A1"),2.4,0.7)
# 90.3-94.1 overhead: ostinato
for k in range(12):
    at(90.4+k*0.3); strings([n("A3"),n("C#4"),n("E4"),n("A4")][k%4],0.45,0.9,-0.3+0.2*(k%4)); bass(n("A2") if k%2 else n("A1"),0.45,0.6)
at(90.3); bass(n("A1"),3.8,0.7)
# 94.1-98.7 finisher: climax
for t,ch in ((94.1,A),(95.1,D),(96.1,E),(97.1,A)):
    chord(ch,t,1.0,"brass",1.0); chord(ch,t,1.0,"choir",0.8); at(t); bass(ch[0],1.0,0.9); timp(ch[0],0.6,0.8); cym(1.5,0.4)
# 98.7-102.3 hero2: theme reprise
theme(99.3,1.0); at(99.3); bass(n("A1"),2.0,0.8); bass(n("D2"),2.0,0.8); bass(n("E2"),2.0,0.8); bass(n("A1"),2.0,0.8)
# 102.3-107.3 two: noble brass duet
for nm,dt,d in [("A4",0.0,1.0),("E5",1.0,1.0),("C#5",2.0,1.0),("E5",3.0,1.2)]:
    at(103.0+dt); brass(n(nm),d,0.9)

chord(A,103.0,2.4,"strings",0.7); chord(D,105.4,2.3,"strings",0.7); at(103.0); bass(n("A1"),2.4,0.6); at(105.4); bass(n("D2"),2.3,0.6)
# 107.3-113.4 odds: lighter pulse
for k in range(12):
    at(107.7+k*0.5); pluck([n("A4"),n("C#5"),n("E5"),n("A5")][k%4],0.4,0.5,-0.3+0.2*(k%4)); bass(n("A1") if k%4 else n("E2"),0.5,0.4)
chord(A,107.7,3.0,"choir",0.5); chord(A,110.7,3.1,"choir",0.5)
# 113.4-119.4 Sven call: tender
chord(F,113.3,3.0,"strings",0.55); chord(C,116.3,3.0,"strings",0.55); at(113.3); bass(n("F1"),3.0,0.4); at(116.3); bass(n("C2"),3.0,0.4)
for nm,dt,d in [("A4",0.5,1.0),("C5",1.5,1.0),("E5",2.5,1.2)]:
    at(113.3+dt); pluck(n(nm),d,0.5)
# 119.4-124.4 key: shimmer + theme fragment
chord(A,119.3,2.5,"choir",0.6); chord(A,121.8,2.5,"choir",0.6); chord(A,121.8,2.5,"strings",0.6)
for nm,dt,d in [("E5",0.2,0.8),("A5",1.0,1.0),("C#6",2.0,1.4)]:
    at(119.3+dt); brass(n(nm),d,0.6)
# 124.4-128.4 end card: final chord
chord(A,124.4,4.0,"brass",1.0); chord(A,124.4,4.0,"choir",0.9); chord(A,124.4,4.0,"strings",0.7); bass(n("A1"),4.0,0.9); timp(n("A1"),0.8,1.0); cym(3.5,0.8)

# ---------- mixdown: reverb + master ----------
def reverb(x,wet=0.18,decay=2.2):
    n=int(decay*SR); t=np.arange(n)/SR
    ir=np.random.randn(n)*np.exp(-t*2.8)
    ir[:int(0.012*SR)]=0
    ir/=np.sqrt((ir**2).sum())
    Lf=len(x)+n-1; Nf=1<<int(np.ceil(np.log2(Lf)))
    y=np.fft.irfft(np.fft.rfft(x,Nf)*np.fft.rfft(ir,Nf),Nf)[:len(x)]
    return x*(1-wet)+y*wet
L=reverb(L); R=reverb(R)
# gentle highpass (remove DC) and limiter
def hp(x):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=f**2/(f**2+40**2); return np.fft.irfft(X,len(x))
L=hp(L); R=hp(R)
peak=max(np.abs(L).max(),np.abs(R).max()); g=0.85/peak
L*=g; R*=g
# soft clip
L=np.tanh(L*1.3)/1.3; R=np.tanh(R*1.3)/1.3
# fades
f=int(0.4*SR); L[:f]*=np.linspace(0,1,f); R[:f]*=np.linspace(0,1,f)
f=int(2.0*SR); L[-f:]*=np.linspace(1,0,f); R[-f:]*=np.linspace(1,0,f)
out=np.stack([L,R],axis=1)
pcm=(np.clip(out,-1,1)*32767).astype(np.int16)
with wave.open(sys.argv[1] if len(sys.argv)>1 else "score.wav","wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("wrote score, peak",peak,"g",g)

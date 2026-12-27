# Episode 1 v4 score: composed-to-picture synth-orchestral cue, synthesized locally in numpy.
# Melodic fragments follow the 1984 theme's contour (G5-C#6-D6 opening, A4-A#4, A5 motif, F4/D5, A-major resolution).
import numpy as np, wave, sys, json
SR=48000
P=json.load(open("/private/var/folders/pp/xv88lxz13wbc57hsj_nnvw5c0000gn/T/opencode/hf_test/ep1/edit_plan.json"))
ST={}; _t=0.0
for s in P["shots"]: ST[s["id"]]=_t; _t+=s["dur"]
DUR=round(_t+0.3,2); N=int(SR*DUR)
L=np.zeros(N,dtype=np.float64); R=np.zeros(N,dtype=np.float64)
def m2f(m): return 440.0*2**((m-69)/12.0)
NOTE={"C":0,"C#":1,"D":2,"D#":3,"E":4,"F":5,"F#":6,"G":7,"G#":8,"A":9,"A#":10,"B":11}
def n(name):
    s=name[:-1]; o=int(name[-1]); return 12*(o+1)+NOTE[s]
def env(n_, a, d, s, r, sus=0.7):
    e=np.ones(n_)*s*sus
    na=int(a*SR); nd=int(d*SR); nr=int(r*SR); na=min(na,n_); e[:na]=np.linspace(0,1,na)
    if na+nd<n_: e[na:na+nd]=np.linspace(1,s,nd)
    if nr<n_: e[-nr:]*=np.linspace(1,0,nr)
    return e
def saw(f,n_,detune=0.0,phase=0.0):
    t=np.arange(n_)/SR; x=((f*(1+detune))*t+phase)%1.0; return 2*x-1
def lp(x,cut):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1.0/(1.0+(f/cut)**2); return np.fft.irfft(X,len(x))
_T0=[0.0]
def at(t): _T0[0]=float(t)
def add(sig,t0,pan=0.0,vol=1.0):
    i0=int(t0*SR)
    if i0>=N: return
    sig=sig[:N-i0]; L[i0:i0+len(sig)]+=sig*vol*(1-max(0,pan)*0.7); R[i0:i0+len(sig)]+=sig*vol*(1+min(0,pan)*0.7)
def brass(m,dur,vol=0.5,pan=0.0,bright=2600):
    n_=int(dur*SR); f=m2f(m); x=0.6*saw(f,n_)+0.4*saw(f*1.003,n_,phase=0.3)+0.3*saw(f*0.5,n_); x=lp(x,bright)+0.15*x
    add(x*env(n_,0.03,0.12,0.8,0.12),_T0[0],pan,vol*0.22)
def strings(m,dur,vol=0.4,pan=0.0,trem=0.0):
    n_=int(dur*SR); f=m2f(m); t=np.arange(n_)/SR
    x=saw(f,n_)+saw(f*1.004,n_,phase=0.2)+saw(f*0.997,n_,phase=0.6)+saw(f*2,n_,phase=0.1)*0.3; x=lp(x,3500)
    e=env(n_,0.15,0.2,0.85,0.25)
    if trem>0: e*=1-trem*0.5*(1+np.sin(2*np.pi*8*t))
    add(x*e,_T0[0],pan,vol*0.12)
def choir(m,dur,vol=0.4,pan=0.0):
    n_=int(dur*SR); f=m2f(m); t=np.arange(n_)/SR
    x=np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*2*f*t+0.3)+0.3*np.sin(2*np.pi*3*f*t)+0.08*np.random.randn(n_)*np.sin(2*np.pi*f*t)
    x=lp(x,2200); add(x*env(n_,0.35,0.3,0.9,0.5),_T0[0],pan,vol*0.16)
def bass(m,dur,vol=0.5,pan=0.0):
    n_=int(dur*SR); f=m2f(m); t=np.arange(n_)/SR
    x=0.7*saw(f,n_)+0.5*np.sin(2*np.pi*f*t)+0.25*saw(f*0.5,n_); x=lp(x,500); add(x*env(n_,0.01,0.08,0.8,0.08),_T0[0],pan,vol*0.3)
def pluck(m,dur,vol=0.4,pan=0.0):
    n_=int(dur*SR); f=m2f(m); t=np.arange(n_)/SR
    x=np.sin(2*np.pi*f*t)+0.4*np.sin(2*np.pi*2*f*t)*np.exp(-t*8)+0.2*np.sin(2*np.pi*3*f*t)*np.exp(-t*14)
    add(x*np.exp(-t*5.5),_T0[0],pan,vol*0.22)
def timp(m,dur,vol=0.6,pan=0.0):
    n_=int(dur*SR); f=m2f(m); t=np.arange(n_)/SR; fr=f*(1+0.6*np.exp(-t*30)); ph=2*np.pi*np.cumsum(fr)/SR
    x=np.sin(ph)*np.exp(-t*3.5)+0.3*np.random.randn(n_)*np.exp(-t*40); x=lp(x,700); add(x,_T0[0],pan,vol*0.5)
def cym(dur=2.5,vol=0.4,pan=0.0):
    n_=int(dur*SR); t=np.arange(n_)/SR; x=np.random.randn(n_)*np.exp(-t*3.0); x=lp(x,12000)-lp(x,3500); add(x,_T0[0],pan,vol*0.25)
def snare(vol=0.4,pan=0.0):
    n_=int(0.18*SR); t=np.arange(n_)/SR; x=np.random.randn(n_)*np.exp(-t*28); x=lp(x,6000); add(x,_T0[0],pan,vol*0.35)
def riser(dur,vol=0.4,pan=0.0):
    n_=int(dur*SR); t=np.arange(n_)/SR; x=np.random.randn(n_)*np.linspace(0,1,n_)**2; x=lp(x,4000); add(x,_T0[0],pan,vol*0.3)
def chord(notes,t0,dur,kind="strings",vol=0.4,pan=0.0,bright=2600,trem=0.0):
    _T0[0]=float(t0)
    for i,m in enumerate(notes):
        p=pan+(-0.25+0.5*i/max(1,len(notes)-1))
        if kind=="brass": brass(m,dur,vol,p,bright)
        elif kind=="strings": strings(m,dur,vol,p,trem)
        elif kind=="choir": choir(m,dur,vol,p)
        else: pluck(m,dur,vol,p)
Am=[n("A2"),n("E3"),n("A3"),n("C4"),n("E4")]; F=[n("F2"),n("C3"),n("F3"),n("A3"),n("C4")]; C=[n("C3"),n("G3"),n("C4"),n("E4"),n("G4")]
G=[n("G2"),n("D3"),n("G3"),n("B3"),n("D4")]; Dm=[n("D3"),n("A3"),n("D4"),n("F4"),n("A4")]; E=[n("E2"),n("B2"),n("E3"),n("G#3"),n("B3")]
D=[n("D3"),n("A3"),n("D4"),n("F#4"),n("A4")]; A=[n("A2"),n("E3"),n("A3"),n("C#4"),n("E4")]
def cue(t0,dur,notes,kind="strings",vol=0.5,bright=2600,trem=0.0): chord(notes,t0,dur,kind,vol,0.0,bright,trem)
def low(t0,dur,vol=0.6): at(t0); bass(n("A1"),dur,vol)
def S(sid): return ST[sid]

# COLD OPEN
cue(S("01_battle"),S("02_sven")-S("01_battle"),Am,"strings",0.8); low(S("01_battle"),S("02_sven")-S("01_battle"),0.8); at(S("01_battle")); timp(n("A1"),0.5,0.7)
for k in range(8): at(S("01_battle")+k*0.5); timp(n("A1"),0.35,0.45)
cue(S("01_battle")+0.1,4.0,[n("A3"),n("E4"),n("A4"),n("C5")],"brass",0.55,1600)
cue(S("02_sven"),3.3,Am,"choir",0.7); low(S("02_sven"),3.3,0.5)
for k,(nm,dt,d) in enumerate((("G5",0.1,0.7),("C#6",0.8,0.5),("D6",1.3,0.9))): at(S("02_sven")+dt); pluck(n(nm),d,0.7,-0.15+0.1*k)
cue(S("03_deck"),2.3,Dm,"strings",0.7,trem=0.3); cue(S("03_deck")+2.3,2.2,E,"strings",0.8,trem=0.4); low(S("03_deck"),2.3,0.5); low(S("03_deck")+2.3,2.2,0.5)
for t in (0,2.1,4.2,6.3,8.2): cue(S("04_zarkon")+t,2.0,[n("A1"),n("E2"),n("A2")],"brass",0.85,bright=800); at(S("04_zarkon")+t); timp(n("A1"),0.5,0.6)
for t in (1.0,3.1,5.2,7.3): at(S("04_zarkon")+t); timp(n("A1"),0.35,0.4)
cue(S("04_zarkon"),9.4,Am,"choir",0.45)
for k in range(11): at(S("04b_lotor")+k*0.5); strings(n("A3") if k%2==0 else n("A#3"),0.5,0.7,-0.2+0.4*(k%2))
low(S("04b_lotor"),5.4,0.55); cue(S("04b_lotor"),5.4,Am,"strings",0.5,trem=0.5); at(S("04b_lotor")+3.5); riser(1.9,0.6)
cue(S("title"),3.2,A,"brass",1.0); cue(S("title"),3.2,A,"choir",0.9); low(S("title"),3.2,0.9); at(S("title")); timp(n("A1"),0.7,0.9); cym(2.6,0.7)
for k,m in enumerate((n("A4"),n("C#5"),n("E5"),n("A5"))): at(S("title")+0.1+k*0.42); brass(m,1.2,0.7)
# ACT ONE
cue(S("05_pidge"),3.4,Am,"choir",0.65); cue(S("05_pidge")+3.4,3.3,F,"choir",0.65); low(S("05_pidge"),3.4,0.45); low(S("05_pidge")+3.4,3.3,0.45)
for k,m in enumerate((n("A5"),n("E5"),n("C5"),n("A4"),n("E4"),n("A4"),n("C5"))): at(S("05_pidge")+k*0.85); pluck(m,1.0,0.55,-0.3+0.1*k)
cue(S("06_deck"),5.2,Am,"strings",0.6); cue(S("06_deck")+5.2,5.2,F,"strings",0.6); low(S("06_deck"),5.2,0.45); low(S("06_deck")+5.2,5.2,0.45)
cue(S("06b_warm"),3.2,A,"choir",0.55); cue(S("06b_warm")+3.2,3.2,D,"choir",0.55); at(S("06b_warm")+0.2); cym(1.6,0.35)
for k,m in enumerate((n("E5"),n("A5"),n("C#6"))): at(S("06b_warm")+0.2+k*0.9); pluck(m,1.0,0.5,-0.2+0.2*k)
cue(S("06c_keith"),3.2,Am,"strings",0.6); cue(S("06c_keith")+3.2,3.2,E,"strings",0.6); low(S("06c_keith"),3.2,0.5); low(S("06c_keith")+3.2,3.2,0.5)
cue(S("06d_pidge"),3.1,Dm,"strings",0.6); cue(S("06d_pidge")+3.1,3.1,Am,"strings",0.6); low(S("06d_pidge"),3.1,0.45); low(S("06d_pidge")+3.1,3.1,0.45)
for k,m in enumerate((n("A4"),n("A#4"),n("A4"))): at(S("06d_pidge")+0.4+k*0.7); pluck(m,0.7,0.5,-0.1+0.1*k)
cue(S("06e_keith"),5.4,Am,"choir",0.7); low(S("06e_keith"),5.4,0.45)
for k,(nm,dt,d) in enumerate((("G5",0.2,0.6),("C#6",0.8,0.5),("D6",1.3,1.4))): at(S("06e_keith")+dt); pluck(n(nm),d,0.65,-0.15+0.1*k)
cue(S("06f_narr"),4.6,F,"choir",0.7); cue(S("06f_narr"),4.6,Am,"strings",0.6); low(S("06f_narr"),4.6,0.5)
for k,m in enumerate((n("A4"),n("E5"),n("A5"),n("E5"),n("C#5"),n("E5"),n("A5"))): at(S("07_allura")+0.2+k*1.15); brass(m,1.1,0.55)
cue(S("07_allura"),4.2,A,"strings",0.65); cue(S("07_allura")+4.2,4.2,A,"strings",0.65); cue(S("07b_keith"),4.7,D,"strings",0.65); cue(S("07b_keith")+4.7,4.7,E,"strings",0.7)
cue(S("07c_allura"),6.4,A,"strings",0.65)
for t,ch in ((S("07_allura"),A),(S("07_allura")+4.2,A),(S("07b_keith"),D),(S("07b_keith")+4.7,E),(S("07c_allura"),A)): at(t); bass(ch[0],4.2,0.55)
at(S("07c_allura")+4.4); riser(1.8,0.5)
for t in np.arange(0,8.6,1.2): cue(S("08a_hunk")+t,1.1,[n("D2"),n("A2"),n("D3")],"brass",0.8,bright=800); at(S("08a_hunk")+t); timp(n("D2"),0.35,0.5)
cue(S("08a_hunk"),8.0,Dm,"strings",0.6,trem=0.4)
cue(S("09_allura"),2.7,Am,"strings",0.7); cue(S("09_allura")+2.7,2.7,E,"strings",0.75); low(S("09_allura"),2.7,0.55); low(S("09_allura")+2.7,2.7,0.55)
for k in range(10): at(S("09_allura")+k*0.5); snare(0.35,0.15)
for i,m in enumerate((n("A3"),n("C#4"),n("E4"),n("A4"),n("C#5"),n("E5"))): at(S("09b_keith")+i*1.1); brass(m,1.2,0.6+0.05*i)
cue(S("09b_keith"),7.4,Am,"strings",0.6,trem=0.3); at(S("09b_keith")+5.5); riser(1.8,0.6)
for k,(nm,dt,d) in enumerate((("A4",0.0,0.4),("C#5",0.4,0.4),("E5",0.8,0.9),("C#5",1.7,0.4),("E5",2.1,0.6))): at(S("09c_launch")+dt); brass(n(nm),d,0.8)
cue(S("09c_launch"),2.9,A,"strings",0.75); low(S("09c_launch"),2.9,0.8); at(S("09c_launch")); timp(n("A1"),0.5,0.7)
for t in (0,1.2,2.4): cue(S("10_manticore")+t,1.1,[n("D2"),n("A2"),n("D3")],"brass",0.85,bright=800); at(S("10_manticore")+t); timp(n("D2"),0.35,0.55)
cue(S("11_hunk"),3.2,Am,"strings",0.6); cue(S("11_hunk")+3.2,3.2,G,"strings",0.6); low(S("11_hunk"),3.2,0.5); low(S("11_hunk")+3.2,3.2,0.5)
for k,m in enumerate((n("E5"),n("D5"),n("C5"),n("D5"),n("E5"))): at(S("11_hunk")+0.1+k*0.6); pluck(m,0.5,0.5,-0.2+0.1*k)
for k in range(20): at(S("11b_keith")+k*0.52); strings((n("A3"),n("C#4"),n("E4"),n("A4"))[k%4],0.5,0.7,-0.3+0.2*(k%4)); bass(n("A2") if k%2 else n("A1"),0.5,0.55)
cue(S("11b_keith"),5.2,Am,"choir",0.6); cue(S("11b_keith")+5.2,5.2,F,"choir",0.6)
cue(S("11c_pidge"),2.7,Am,"brass",0.6,1600); at(S("11c_pidge")); cym(1.5,0.5); at(S("11c_pidge")); timp(n("A1"),0.4,0.6)
for i,m in enumerate((n("A3"),n("C#4"),n("E4"),n("A4"),n("C#5"),n("E5"),n("A5"))): at(S("11d_keith")+i*0.95); brass(m,1.1,0.6+0.05*i)
cue(S("11d_keith"),7.4,Am,"strings",0.65,trem=0.4); at(S("11d_keith")+5.7); riser(1.8,0.65)
# FORMATION
def theme(t0,vol=1.0):
    seq=(("A4",0,0.5),("C#5",0.5,0.5),("E5",1.0,1.0),("C#5",2.0,0.5),("E5",2.5,0.5),("F#5",3.0,1.0),
         ("E5",4.0,1.0),("D5",5.0,0.5),("C#5",5.5,0.5),("D5",6.0,1.0),("E5",7.0,1.0),
         ("A5",8.0,1.5),("E5",9.5,0.5),("C#5",10.0,1.0),("E5",11.0,0.5),("A5",11.5,0.5))
    for nm,dt,d in seq:
        if t0+dt<DUR: at(t0+dt); brass(n(nm),d*0.95,0.8*vol,0.0,3200)
    for ch,dt in ((A,0),(A,2),(D,4),(E,6),(A,8),(D,10),(E,12),(A,14)):
        if t0+dt<DUR-0.2: chord(ch,t0+dt,2.0,"strings",0.65*vol); at(t0+dt); bass(ch[0],2.0,0.7*vol); timp(ch[0],0.5,0.5*vol)
    for dt in np.arange(0,16,0.5):
        if t0+dt<DUR-0.1: at(t0+dt); snare(0.35*vol,0.15)
theme(S("12_form_a"),0.9)
cue(S("12_form_b"),4.4,A,"strings",0.9,trem=0.6); cue(S("12_form_b"),4.4,A,"choir",0.65)
for t in (0,1.1,2.2,3.3): cue(S("12_form_b")+t,0.8,[n("A3"),n("E4")],"brass",0.8)
for k in range(16): at(S("12_form_c")+k*0.26); strings(n("A3")+k*2,0.4,0.65+0.02*k,-0.3+0.04*k); pluck(n("A4")+k*2,0.4,0.5,-0.3+0.04*k)
low(S("12_form_c"),4.2,0.7)
for t,ch in ((S("12_form_d"),A),(S("12_form_d")+1.0,D),(S("12_form_e"),E),(S("12_form_e")+1.1,A),(S("12_form_e")+2.1,D),(S("12_form_e")+2.9,E)):
    cue(t,1.0,ch,"brass",0.95); cue(t,1.0,ch,"choir",0.75); at(t); bass(ch[0],1.0,0.85); timp(ch[0],0.5,0.65)
cue(S("12d_narr"),2.2,A,"brass",1.0); cue(S("12d_narr"),2.2,A,"choir",0.9); at(S("12d_narr")); timp(n("A2"),0.6,0.85); cym(2.0,0.65)
for nm,dt,d in (("E5",0.2,0.4),("F#5",0.6,0.4),("A5",1.0,1.2)): at(S("12d_narr")+dt); brass(n(nm),d,0.8)
# THROW / VAULT
for t,ch in ((S("13_throw"),A),(S("13_throw")+1.0,D),(S("13_throw")+2.0,E),(S("13_throw")+3.0,A)): cue(t,1.0,ch,"brass",0.95); cue(t,1.0,ch,"choir",0.75); at(t); bass(ch[0],1.0,0.85); timp(ch[0],0.5,0.65); cym(1.4,0.35)
cue(S("13_throw")+4.0,1.7,Am,"strings",0.7); low(S("13_throw")+4.0,1.7,0.55)
for i,m in enumerate((n("A3"),n("C#4"),n("E4"),n("A4"),n("C#5"))): at(S("14_vault")+i*1.05); brass(m,1.1,0.65+0.05*i)
cue(S("14_vault"),6.4,Am,"strings",0.65,trem=0.3); at(S("14_vault")+4.5); riser(1.8,0.6)
cue(S("14b_narr"),3.3,A,"choir",0.85); cue(S("14b_narr")+3.3,3.3,D,"choir",0.8); cue(S("14b_narr"),6.6,A,"strings",0.6); low(S("14b_narr"),6.6,0.55)
for k,(nm,dt,d) in enumerate((("A5",0.2,0.9),("E5",1.0,0.8),("C#5",1.9,0.8),("A4",2.8,1.2))): at(S("14b_narr")+dt); pluck(n(nm),d,0.6,-0.25+0.12*k)
for i,m in enumerate((n("A3"),n("C#4"),n("E4"),n("A4"),n("C#5"),n("E5"))): at(S("15_fleet")+i*1.02); brass(m,1.1,0.7+0.05*i)
cue(S("15_fleet"),6.4,A,"choir",0.75); cue(S("15_fleet"),6.4,A,"strings",0.7,trem=0.3); at(S("15_fleet")+4.7); riser(1.6,0.65)
# CHARGE / SHIELD
for t,ch in ((S("16a_hunk"),D),(S("16a_hunk")+1.0,E),(S("16a_hunk")+2.0,A),(S("16a_hunk")+3.0,D),(S("16a_hunk")+4.0,E),(S("16a_hunk")+5.0,A),(S("16a_hunk")+5.9,E)):
    cue(t,1.0,ch,"brass",0.95); cue(t,1.0,ch,"choir",0.75); at(t); bass(ch[0],1.0,0.85); timp(ch[0],0.5,0.65)
cue(S("17b_blast"),3.2,A,"strings",0.85,trem=0.5); cue(S("17b_blast"),3.2,A,"choir",0.8); low(S("17b_blast"),3.2,0.7); at(S("17b_blast")); cym(2.0,0.6); at(S("17b_blast")); timp(n("A1"),0.6,0.8)
cue(S("17b_blast")+3.2,3.1,E,"strings",0.85,trem=0.5); cue(S("17b_blast")+3.2,3.1,E,"choir",0.8); low(S("17b_blast")+3.2,3.1,0.7)
for k in range(12): at(S("18_now")+k*0.52); strings((n("A3"),n("C#4"),n("E4"),n("A4"))[k%4],0.5,0.75,-0.3+0.2*(k%4)); bass(n("A2") if k%2 else n("A1"),0.5,0.6)
cue(S("18_now"),6.4,A,"choir",0.65); at(S("18_now")+4.8); riser(1.8,0.7)
# SWORD
for i,m in enumerate((n("A3"),n("C#4"),n("E4"),n("A4"),n("C#5"),n("E5"),n("A5"))): at(S("18b_sword")+i*0.9); brass(m,1.1,0.7+0.05*i)
cue(S("18b_sword"),6.4,A,"strings",0.7,trem=0.4); at(S("18b_sword")+5.0); riser(1.5,0.7)
cue(S("19_ignite"),1.2,A,"brass",1.0); cue(S("19_ignite"),2.2,A,"choir",0.85); at(S("19_ignite")); cym(2.5,0.7); at(S("19_ignite")); timp(n("A2"),0.6,0.85)
for k,m in enumerate((n("A5"),n("E6"),n("C#6"),n("A5"))): at(S("19_ignite")+0.1+k*0.45); pluck(m,0.8,0.55,-0.2+0.15*k)
for k in range(15): at(S("19b_rays")+k*0.29); strings((n("A3"),n("C#4"),n("E4"),n("A4"))[k%4],0.42,0.8,-0.3+0.2*(k%4)); bass(n("A2") if k%2 else n("A1"),0.42,0.6)
cue(S("19b_rays"),4.4,A,"choir",0.65)
for t,ch in ((S("19c_clash"),A),(S("19c_clash")+0.9,D),(S("19c_clash")+1.8,E)): cue(t,0.95,ch,"brass",1.0); cue(t,0.95,ch,"choir",0.8); at(t); bass(ch[0],0.95,0.9); timp(ch[0],0.5,0.8); cym(1.3,0.4)
for t,ch in ((S("19d_fin"),A),(S("19d_fin")+0.9,D),(S("19d_fin")+1.8,E),(S("19d_fin")+2.7,A),(S("19d_fin")+3.5,A)): cue(t,0.95,ch,"brass",1.0); cue(t,0.95,ch,"choir",0.85); at(t); bass(ch[0],0.95,0.9); timp(ch[0],0.5,0.8); cym(1.3,0.45)
# FACE / ACT THREE
cue(S("20_face"),2.0,F,"choir",0.8); cue(S("20_face")+2.0,2.0,C,"choir",0.75); cue(S("20_face"),4.0,F,"strings",0.6); low(S("20_face"),4.0,0.5)
for nm,dt,d in (("A4",0.2,0.9),("C5",1.1,0.9),("E5",2.1,1.3)): at(S("20_face")+dt); pluck(n(nm),d,0.6,-0.1+0.1*dt)
cue(S("21_narr"),2.4,Am,"choir",0.8); cue(S("21_narr")+2.4,2.5,F,"choir",0.8); cue(S("21_narr"),4.9,Am,"strings",0.65); low(S("21_narr"),2.4,0.55); low(S("21_narr")+2.4,2.5,0.55)
for k,(nm,dt,d) in enumerate((("A5",0.2,0.8),("E5",1.0,0.8),("A5",1.9,0.9),("C#6",2.8,0.9))): at(S("21_narr")+dt); brass(n(nm),d,0.65)
for i in range(8): at(S("21b_vehicles")+i*0.31); strings(n("A3")+i*2,0.4,0.7+0.03*i,-0.3+0.08*i); pluck(n("A4")+i*2,0.4,0.5,-0.3+0.08*i)
low(S("21b_vehicles"),2.6,0.65)
cue(S("21c_vvoltron"),4.4,A,"brass",0.95); cue(S("21c_vvoltron"),4.4,A,"choir",0.85); cue(S("21c_vvoltron"),4.4,A,"strings",0.7); low(S("21c_vvoltron"),4.4,0.85); at(S("21c_vvoltron")); timp(n("A1"),0.6,0.8); cym(2.2,0.55)
for k,m in enumerate((n("E5"),n("A5"),n("C#6"))): at(S("21c_vvoltron")+0.2+k*0.9); brass(m,1.0,0.7)
for nm,dt,d in (("A4",0.0,0.7),("E5",0.7,0.7),("C#5",1.4,0.7),("E5",2.1,1.2)): at(S("22_two")+dt); brass(n(nm),d,0.9)
cue(S("22_two"),1.9,A,"strings",0.75); cue(S("22_two")+1.9,1.9,D,"strings",0.75); low(S("22_two"),1.9,0.65); low(S("22_two")+1.9,1.9,0.65)
# TAG
cue(S("23_coran"),3.2,F,"strings",0.7); cue(S("23_coran")+3.2,3.2,C,"strings",0.7); low(S("23_coran"),3.2,0.5); low(S("23_coran")+3.2,3.2,0.5)
for nm,dt,d in (("A4",0.3,0.9),("C5",1.2,0.9),("E5",2.1,1.1)): at(S("23_coran")+dt); pluck(n(nm),d,0.6,-0.1+0.1*dt)
cue(S("23b_keith"),3.2,D,"strings",0.7); cue(S("23b_keith")+3.2,3.2,A,"strings",0.75); low(S("23b_keith"),3.2,0.5); low(S("23b_keith")+3.2,3.2,0.5)
cue(S("24_key"),3.4,Am,"choir",0.8); cue(S("24_key")+3.4,3.5,A,"choir",0.85); cue(S("24_key")+3.4,3.5,A,"strings",0.7); low(S("24_key"),3.4,0.5); low(S("24_key")+3.4,3.5,0.65)
for nm,dt,d in (("E5",0.2,0.8),("A5",1.0,0.9),("C#6",1.9,1.4)): at(S("24_key")+dt); brass(n(nm),d,0.65)
cue(S("endcard"),4.6,A,"brass",1.0); cue(S("endcard"),4.6,A,"choir",0.95); cue(S("endcard"),4.6,A,"strings",0.75); low(S("endcard"),4.6,0.9); at(S("endcard")); timp(n("A1"),0.8,1.0); cym(3.6,0.8)
def reverb(x,wet=0.18,decay=2.4):
    n_=int(decay*SR); t=np.arange(n_)/SR; ir=np.random.randn(n_)*np.exp(-t*2.6); ir[:int(0.012*SR)]=0; ir/=np.sqrt((ir**2).sum())
    Nf=1<<int(np.ceil(np.log2(len(x)+n_-1))); y=np.fft.irfft(np.fft.rfft(x,Nf)*np.fft.rfft(ir,Nf),Nf)[:len(x)]; return x*(1-wet)+y*wet
L=reverb(L); R=reverb(R)
def hp(x):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=f**2/(f**2+40**2); return np.fft.irfft(X,len(x))
L=hp(L); R=hp(R); peak=max(np.abs(L).max(),np.abs(R).max()); g=0.85/peak; L*=g; R*=g
L=np.tanh(L*1.3)/1.3; R=np.tanh(R*1.3)/1.3
f=int(0.4*SR); L[:f]*=np.linspace(0,1,f); R[:f]*=np.linspace(0,1,f); f=int(2.0*SR); L[-f:]*=np.linspace(1,0,f); R[-f:]*=np.linspace(1,0,f)
out=np.stack([L,R],axis=1); pcm=(np.clip(out,-1,1)*32767).astype(np.int16)
with wave.open(sys.argv[1] if len(sys.argv)>1 else "score.wav","wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("wrote score",DUR,"peak",round(float(peak),2))

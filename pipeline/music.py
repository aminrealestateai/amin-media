import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
import sys
sr=48000; bpm=124; beat=60/bpm; D=float(sys.argv[1]); HIT=float(sys.argv[2]); OUT=sys.argv[3]; N=int(sr*D)
L=np.zeros(N); Rr=np.zeros(N)
rng=np.random.default_rng(3)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*sr); n=min(len(sig),N-i)
    if n<=0: return
    L[i:i+n]+=sig[:n]*g*(1-max(pan,0)); Rr[i:i+n]+=sig[:n]*g*(1+min(pan,0))
def env(n,a,d):
    t=np.arange(n)/sr; e=np.minimum(t/a if a>0 else 1,1)*np.exp(-t/d); return e
def note(m): return 440*2**((m-69)/12)
def lp(x,f): b,a=butter(2,f/(sr/2)); return lfilter(b,a,x)
def hp(x,f): b,a=butter(2,f/(sr/2),'high'); return lfilter(b,a,x)
# drums
def kick():
    n=int(.35*sr);t=np.arange(n)/sr; f=50+120*np.exp(-t*35); ph=2*np.pi*np.cumsum(f)/sr
    return np.sin(ph)*np.exp(-t*9)*1.0
def hat(o=False):
    n=int((.18 if o else .05)*sr); return hp(rng.standard_normal(n),7000)*env(n,0.001,.06 if o else .012)*.25
def clap():
    n=int(.2*sr); x=lp(hp(rng.standard_normal(n),900),5000); e=np.zeros(n)
    for k in [0,.01,.02]: i=int(k*sr); e[i:]+=np.exp(-np.arange(n-i)/sr*40)
    return x*e*.22
K,H,HO,C=kick(),hat(),hat(True),clap()
# chords Am F C G (2 bars each = 8 beats)
prog=[[57,60,64,69],[53,57,60,65],[48,52,55,60],[55,59,62,67]]
bass=[45,41,48,43]
def pluck(f,dur=.35):
    n=int(dur*sr);t=np.arange(n)/sr
    x=(np.sign(np.sin(2*np.pi*f*t))*.3+np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*env(n,.002,.12)
    return lp(x,3500)*.11
def pad(ch,dur):
    n=int(dur*sr);t=np.arange(n)/sr;x=np.zeros(n)
    for m in ch:
        for dt in (-.08,.08): x+=np.sin(2*np.pi*note(m+12)*(1+dt/100)*t)+.3*np.sin(2*np.pi*note(m)*2.001*t)
    e=np.minimum(t/.6,1)*np.minimum((dur-t)/.4,1); return lp(x*e,2500)*.025
def sub(f,dur):
    n=int(dur*sr);t=np.arange(n)/sr;return np.sin(2*np.pi*f*t)*env(n,.005,dur*.6)*.35
nb=int(D/beat)+1
for b in range(nb):
    t=b*beat; bar=b//4; ci=(bar//2)%4
    intro=t<beat*8  # first 2 bars: no kick (build)
    if not intro: add(K,t,g=.9)
    add(H,t+beat/2,pan=.3); 
    if b%2==1 and not intro: add(C,t,pan=-.1)
    if b%4==3: add(HO,t+beat/2,pan=.3,g=.8)
    for s in range(4): add(H,t+s*beat/4,pan=-.3,g=.35)
    # bass offbeat
    if not intro: add(sub(note(bass[ci]),beat*.45),t+beat/2)
    # arp 16ths
    ch=prog[ci]
    for s in range(4):
        m=ch[(b*4+s)%4]+12; add(pluck(note(m)),t+s*beat/4,pan=(.4 if s%2 else -.4))
    if b%8==0: add(pad(ch,beat*8),t)
mix=np.stack([L,Rr],1)
# delay/echo for width
d=int(beat*.75*sr); mix[d:,0]+=mix[:-d,1]*.18; mix[d:,1]+=mix[:-d,0]*.18
# riser at 15.5s into card reveal + impact at 16s
n=int(1.5*sr);t=np.arange(n)/sr;ris=hp(rng.standard_normal(n),2000)*(t/1.5)**2*.12
add(ris,HIT-1.5); add(K*1.2,HIT,g=1.2)
mix[:,0]+=0;mix=np.stack([L,Rr],1) if False else mix
# fade
t=np.arange(N)/sr; f=np.minimum(t/0.3,1)*np.minimum((D-t)/1.5,1); mix*=f[:,None]
mix/=np.max(np.abs(mix))*1.05
mix=np.tanh(mix*1.4)/np.tanh(1.4)*.89
wavfile.write(OUT,sr,(mix*32767).astype(np.int16))

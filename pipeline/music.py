"""Synth background music (strings/violin styles: violin, violin_pop; arabic also uses violin). Usage: music.py DURATION HIT_TIME OUT.wav [style]
styles: house (124bpm deep house), tropical (106bpm marimba), cinematic (92bpm piano+strings), arabic (100bpm hijaz oud + darbuka), pop (118bpm bright)"""
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter, fftconvolve
D=float(sys.argv[1]); HIT=float(sys.argv[2]); OUT=sys.argv[3]; STYLE=sys.argv[4] if len(sys.argv)>4 else 'house'
sr=48000; N=int(sr*D); L=np.zeros(N); Rr=np.zeros(N); rng=np.random.default_rng(5)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*sr); n=min(len(sig),N-i)
    if n<=0 or i<0: return
    L[i:i+n]+=sig[:n]*g*(1-max(pan,0)); Rr[i:i+n]+=sig[:n]*g*(1+min(pan,0))
def tt(d): return np.arange(int(d*sr))/sr
def env(n,a,d): t=np.arange(n)/sr; return np.minimum(t/a if a>0 else 1,1)*np.exp(-t/d)
def nf(m): return 440*2**((m-69)/12)
def lp(x,f): b,a=butter(2,min(f/(sr/2),.99)); return lfilter(b,a,x)
def hp(x,f): b,a=butter(2,f/(sr/2),'high'); return lfilter(b,a,x)
def kick(g=1.0):
    t=tt(.35); f=48+120*np.exp(-t*35); return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*9)*g
def hat(dec=.012,g=.25): n=int(.08*sr); return hp(rng.standard_normal(n),7000)*env(n,.001,dec)*g
def clap(g=.22):
    n=int(.2*sr); x=lp(hp(rng.standard_normal(n),900),5000); e=np.zeros(n)
    for k in [0,.01,.02]: i=int(k*sr); e[i:]+=np.exp(-np.arange(n-i)/sr*40)
    return x*e*g
def shaker(): n=int(.09*sr); return hp(rng.standard_normal(n),5000)*env(n,.02,.03)*.12
def sub(f,d): t=tt(d); return np.sin(2*np.pi*f*t)*env(len(t),.005,d*.6)*.35
def marimba(f,d=.5): t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*4*t)*np.exp(-t*30))*np.exp(-t*7)*.16
def piano(f,d=1.6): t=tt(d); x=sum(np.sin(2*np.pi*f*k*t)/k**1.3 for k in range(1,6)); return x*env(len(t),.003,.55)*.07
def pluck(f,d=.35): t=tt(d); x=(np.sign(np.sin(2*np.pi*f*t))*.3+np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*env(len(t),.002,.12); return lp(x,3500)*.11
def oud(f,d=.6):
    t=tt(d); fb=f*(1+.01*np.exp(-t*30)); ph=2*np.pi*np.cumsum(fb)/sr
    x=sum(np.sin(k*ph)/k for k in range(1,8))*env(len(t),.002,.18); return lp(x,2600)*.12
def pad(ch,d,g=.025,bright=2500):
    t=tt(d); x=np.zeros(len(t))
    for m in ch:
        for dt in (-.1,.1): x+=np.sin(2*np.pi*nf(m)*(1+dt/100)*t)+.3*np.sin(2*np.pi*nf(m)*2.003*t)
    e=np.minimum(t/.8,1)*np.minimum((d-t)/.5,1); return lp(x*np.clip(e,0,1),bright)*g
def doum(): t=tt(.3); return np.sin(2*np.pi*(70+60*np.exp(-t*25))*t)*np.exp(-t*10)*.7
def tek(): n=int(.08*sr); return (hp(rng.standard_normal(n),2500)*.5+np.sin(2*np.pi*900*np.arange(n)/sr))*env(n,.001,.02)*.22
def boom(): t=tt(1.5); return (np.sin(2*np.pi*(38+40*np.exp(-t*6))*t)*np.exp(-t*2.5)+lp(rng.standard_normal(len(t)),300)*np.exp(-t*4)*.3)*.8

def bp(x,lo,hi): b,a=butter(2,[lo/(sr/2),min(hi/(sr/2),.99)],'band'); return lfilter(b,a,x)
def violin(f,d,g=.09,vib=True):
    t=tt(d+.25); n=len(t); v=np.where(t>.18,1,t/.18)*(0.006 if vib else 0)
    fi=f*(1+v*np.sin(2*np.pi*5.6*t+rng.random()*6))
    out=np.zeros(n)
    for det in (-.004,0,.0045):
        ph=2*np.pi*np.cumsum(fi*(1+det))/sr+rng.random()*6
        out+=sum(np.sin(k*ph)/k**1.15 for k in range(1,18))
    body=lp(out,5200)*.5+bp(out,250,600)*.6+bp(out,900,1400)*.5+bp(out,2300,3400)*.45
    bow=hp(rng.standard_normal(n),3000)*.02
    e=np.minimum(t/.09,1)*np.clip((d+.25-t)/.25,0,1)*(1-.12*np.exp(-t*6))
    return (body+bow)*e*g
def strings(ch,d,g=.035):
    t=tt(d); n=len(t); out=np.zeros(n)
    for m in ch:
        for det in (-.006,-.002,.002,.006):
            f=nf(m)*(1+det)*(1+.003*np.sin(2*np.pi*5*t+rng.random()*6)); ph=2*np.pi*np.cumsum(f)/sr
            out+=sum(np.sin(k*ph)/k for k in range(1,10))
    e=np.minimum(t/.9,1)*np.clip((d-t)/.7,0,1); return lp(out,3000)*e*g/len(ch)
def melody(notes,start,beat,g=.09,shift=0):
    tm=start
    for m,b in notes:
        if m is not None: add(violin(nf(m+shift),b*beat*.98,g),tm,.1)
        tm+=b*beat

if STYLE=='house':
    bpm=124; beat=60/bpm; prog=[[57,60,64,69],[53,57,60,65],[48,52,55,60],[55,59,62,67]]; bass=[45,41,48,43]
    for b in range(int(D/beat)+1):
        t=b*beat; ci=(b//8)%4; intro=b<8
        if not intro: add(kick(.9),t)
        add(hat(),t+beat/2,.3)
        if b%2==1 and not intro: add(clap(),t,-.1)
        for s in range(4): add(hat(g=.09),t+s*beat/4,-.3)
        if not intro: add(sub(nf(bass[ci]),beat*.45),t+beat/2)
        for s in range(4): add(pluck(nf(prog[ci][(b*4+s)%4]+12)),t+s*beat/4,.4 if s%2 else -.4)
        if b%8==0: add(pad(prog[ci],beat*8),t)
elif STYLE=='tropical':
    bpm=106; beat=60/bpm; prog=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]]; bass=[48,43,45,41]
    pat=[0,2,1,2,0,1,2,1]
    for b in range(int(D/beat)+1):
        t=b*beat; ci=(b//4)%4; intro=b<4
        if not intro and b%2==0: add(kick(.8),t)
        if not intro and b%2==1: add(clap(.16),t,.1)
        for s in range(4): add(shaker(),t+s*beat/4,.35 if s%2 else -.35)
        if not intro: add(sub(nf(bass[ci]),beat*.8),t)
        for s in range(2): add(marimba(nf(prog[ci][pat[(b*2+s)%8]]+12)),t+s*beat/2,-.3 if s else .3)
        if b%4==0: add(pad([m+12 for m in prog[ci]],beat*4,.015,3500),t)
elif STYLE=='cinematic':
    bpm=92; beat=60/bpm; prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
    for b in range(int(D/beat)+1):
        t=b*beat; ci=(b//4)%4
        if b%4==0: add(pad([m-12 for m in prog[ci]]+prog[ci],beat*4,.03,1800),t); add(sub(nf(prog[ci][0]-24),beat*3),t)
        if b%8==0 and b>0: add(boom(),t,g=.6)
        for s in range(2): add(piano(nf(prog[ci][(b*2+s)%3]+12)),t+s*beat/2,.25 if s else -.25)
        if b>=8 and b%2==0: add(doum()*.5,t)
elif STYLE=='arabic':
    bpm=100; beat=60/bpm; scale=[62,63,66,67,69,70,72,74]
    mel=[0,1,2,1,3,2,1,0, 4,3,2,3,4,5,4,2, 0,1,2,4,3,2,1,0, 7,6,5,4,3,2,1,0]
    dar=['D','','T','','T','D','T','']
    for b in range(int(D/beat)+1):
        t=b*beat
        if b%8==0: add(pad([50,57,62],beat*8,.02,1500),t)
        for s in range(2):
            st=(b*2+s)%8; tm=t+s*beat/2
            if b>=2:
                if dar[st]=='D': add(doum(),tm)
                if dar[st]=='T': add(tek(),tm,.2)
        if b%2==0: add(sub(nf(38),beat*1.5),t)
        for s in range(2): add(oud(nf(scale[mel[(b*2+s)%32]])),t+s*beat/2,-.2 if s else .2)
        if b>=8 and b%2==0: add(violin(nf(scale[mel[(b*2)%32]]+12),beat*1.9,.06),t,.15)
elif STYLE=='violin':
    bpm=84; beat=60/bpm; prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
    mel=[(76,1.5),(74,.5),(72,1),(71,1),(72,2),(69,2),(72,1.5),(71,.5),(69,1),(67,1),(64,4),
         (69,1),(71,1),(72,1),(74,1),(76,2),(77,1),(76,1),(74,1.5),(72,.5),(71,1),(74,1),(72,4)]
    for b in range(int(D/beat)+1):
        t=b*beat; ci=(b//4)%4
        if b%4==0: add(strings([m-12 for m in prog[ci]]+prog[ci],beat*4),t); add(sub(nf(prog[ci][0]-24),beat*3.5)*.8,t)
        for s in range(2): add(piano(nf(prog[ci][(b*2+s)%3]+12))*.6,t+s*beat/2,.3 if s else -.3)
        if b>=8 and b%4==0: add(doum()*.35,t)
    total=0; i=0
    while total<D:
        seg=mel; melody(seg,beat*4+total,beat); total+=sum(b for _,b in seg)*beat
elif STYLE=='violin_pop':
    bpm=110; beat=60/bpm; prog=[[60,64,67],[67,71,74],[69,72,76],[65,69,72]]; bass=[48,55,57,53]
    mel=[(79,.5),(81,.5),(79,1),(76,1),(74,.5),(76,.5),(79,2),(None,1),(81,.5),(83,.5),(84,1),(83,1),(81,.5),(79,.5),(76,2),(None,1),
         (77,1),(76,.5),(74,.5),(72,1),(74,1),(76,2),(79,2),(77,.5),(76,.5),(74,1),(72,1),(71,1),(72,3),(None,1)]
    for b in range(int(D/beat)+1):
        t=b*beat; ci=(b//4)%4; intro=b<4
        if not intro: add(kick(.75),t)
        if b%2==1 and not intro: add(clap(.16),t)
        for s in range(2): add(hat(g=.1),t+s*beat/2+beat/4,.3)
        if not intro: add(sub(nf(bass[ci]),beat*.45),t); add(sub(nf(bass[ci]),beat*.45),t+beat/2)
        if b%4==0: add(strings(prog[ci],beat*4,.03),t)
        add(pluck(nf(prog[ci][b%3]+12))*.7,t+beat/2,-.3)
    total=0
    while total<D:
        melody(mel,beat*4+total,beat,.08); total+=sum(b for _,b in mel)*beat
elif STYLE=='epic':
    bpm=90; beat=60/bpm; prog=[[50,57,62,65],[46,53,58,62],[53,60,65,69],[48,55,60,64]]
    def organ(ch,d,g=.03):
        t=tt(d); out=np.zeros(len(t))
        for m in ch:
            f=nf(m)
            for k,a in ((1,1),(2,.6),(3,.35),(4,.3),(6,.15),(8,.1)): out+=a*np.sin(2*np.pi*f*k*t*(1+.0015*np.sin(2*np.pi*.3*t)))
        e=np.minimum(t/1.2,1)*np.clip((d-t)/.6,0,1); return lp(out,2200)*e*g/len(ch)
    def brass(m,d,g=.06):
        t=tt(d); f=nf(m); ph=2*np.pi*f*t; x=sum(np.sin(k*ph)/k for k in range(1,14))
        cut=400+2200*np.minimum(t/(d*.7),1); out=np.zeros(len(t)); seg=int(.05*sr)
        for i in range(0,len(t),seg): out[i:i+seg]=lp(x[max(0,i-2000):i+seg],cut[i])[-len(x[i:i+seg]):]
        e=np.minimum(t/.5,1)*np.clip((d-t)/.4,0,1); return out*e*g
    def taiko(g=1.0):
        t=tt(.9); return (np.sin(2*np.pi*(55+35*np.exp(-t*18))*t)*np.exp(-t*5)+lp(rng.standard_normal(len(t)),900)*np.exp(-t*14)*.5)*g
    nb=int(D/beat)+1
    for b in range(nb):
        t=b*beat; ci=(b//4)%4; inten=min(1,b/12)
        if b%4==0:
            add(organ(prog[ci],beat*4),t); add(sub(nf(prog[ci][0]-12),beat*3.8)*.55,t)
            if b>=4: add(brass(prog[ci][0],beat*4,.05+.04*inten),t,-.15); add(brass(prog[ci][1],beat*4,.04+.03*inten),t,.15)
        if b>=2:
            pat=[0,1,2,1]
            for s in range(4): add(violin(nf(prog[ci][pat[s]]+12),beat/4*.7,.05+.03*inten,vib=False),t+s*beat/4,.35 if s%2 else -.35)
        if b>=4:
            if b%4 in (0,2): add(taiko(.55+.35*inten),t)
            if b%4==3: add(taiko(.4),t+beat/2); add(taiko(.45),t+beat*.75)
            if b%8==7: [add(taiko(.3+.1*k),t+k*beat/4) for k in range(4)]
        if b>=8 and b%8==0: add(boom()*.6,t)
    hi=[(74,2),(72,1),(70,1),(69,4),(74,2),(76,1),(77,1),(76,4)]
    tm=beat*8
    while tm<D:
        for m,bb in hi: add(strings([m-12,m],bb*beat*.98,.03),tm); tm+=bb*beat
else:  # pop
    bpm=118; beat=60/bpm; prog=[[60,64,67],[67,71,74],[69,72,76],[65,69,72]]; bass=[48,55,57,53]
    for b in range(int(D/beat)+1):
        t=b*beat; ci=(b//4)%4; intro=b<4
        if not intro: add(kick(.85),t)
        if b%2==1: add(clap(.2),t)
        for s in range(2): add(hat(g=.14),t+s*beat/2+beat/4,.3)
        if not intro: add(sub(nf(bass[ci]),beat*.4),t+beat/2); add(sub(nf(bass[ci]),beat*.4),t)
        for s in range(4): add(pluck(nf(prog[ci][s%3]+12+(12 if s==3 else 0))),t+s*beat/4,.35 if s%2 else -.35)
        if b%4==0: add(pad(prog[ci],beat*4,.02,4000),t)
mix=np.stack([L,Rr],1)
bt=60/{'house':124,'tropical':106,'cinematic':92,'arabic':100,'pop':118,'violin':84,'violin_pop':110,'epic':90}.get(STYLE,124)
d=int(bt*.75*sr); mix[d:,0]+=mix[:-d,1]*.16; mix[d:,1]+=mix[:-d,0]*.16
n=int(1.5*sr); t=np.arange(n)/sr; ris=hp(rng.standard_normal(n),2000)*(t/1.5)**2*.1
i=int((HIT-1.5)*sr)
if i>0: mix[i:i+n,0]+=ris[:N-i]; mix[i:i+n,1]+=ris[:N-i]
bm=boom()*.7; i=int(HIT*sr); k=min(len(bm),N-i); mix[i:i+k,0]+=bm[:k]; mix[i:i+k,1]+=bm[:k]
irn=int(2.4*sr); it=np.arange(irn)/sr
for ch in (0,1):
    ir=lp(rng.standard_normal(irn),6000)*np.exp(-it/.55); ir[:int(.02*sr)]=0; ir/=np.sqrt(np.sum(ir**2))
    wet=fftconvolve(mix[:,ch],ir)[:N]; mix[:,ch]=mix[:,ch]+wet*(.35 if STYLE.startswith('violin') or STYLE in ('cinematic','arabic','epic') else .18)
tt_=np.arange(N)/sr; f=np.minimum(tt_/0.3,1)*np.minimum((D-tt_)/1.5,1); mix*=f[:,None]
mix/=np.max(np.abs(mix))*1.05; mix=np.tanh(mix*1.4)/np.tanh(1.4)*.89
wavfile.write(OUT,sr,(mix*32767).astype(np.int16))

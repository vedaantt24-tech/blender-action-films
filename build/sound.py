"""All music and effects are synthesised here - nothing sampled, nothing to license."""
import json,numpy as np,subprocess
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=48000; W=json.load(open('words.json')); w=lambda i:W[i][1]; D=27.23; N=int(D*SR); rng=np.random.default_rng(4)
fx=np.zeros((N+SR*4,2)); mu=np.zeros((N+SR*4,2))
def filt(x,lo=None,hi=None):
    if lo: x=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),x)
    return x
def add(b,x,t,g=1,pan=0):
    i=max(0,int(t*SR)); x=x[:len(b)-i]; b[i:i+len(x),0]+=x*g*(1-max(0,pan)); b[i:i+len(x),1]+=x*g*(1+min(0,pan))
T=lambda d:np.arange(int(d*SR))/SR; nz=lambda d:rng.standard_normal(int(d*SR))
def boom(d=1.4,f0=95,f1=32): t=T(d); f=f1+(f0-f1)*np.exp(-t*14); return np.tanh(2.2*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.2))+filt(nz(d),200,3500)*np.exp(-t*14)*.5
def whoosh(d=.35,c=1800): t=T(d); e=np.sin(np.pi*(t/d)**1.6)**2; return filt(nz(d),c*.35,c*1.6)*e
def clang(d=1.1): t=T(d); return sum(np.sin(2*np.pi*f*t+k)*np.exp(-t*(3+k*1.1)) for k,f in enumerate((1130,1787,2543,3391,4720,6210)))/4+filt(nz(d),4000)*np.exp(-t*40)*.6
def shing(d=.8): t=T(d); return sum(np.sin(2*np.pi*(f*t+350*t*t)) for f in(2900,3710,5230))/5*np.exp(-t*4.5)*np.minimum(1,t*60)+filt(nz(d),5000)*np.exp(-t*9)*.3
def glitch(d=.4): t=T(d); f=rng.choice([420,880,1320,1760,2640],size=int(d*32)+1)[(t*32).astype(int)]; return np.sign(np.sin(2*np.pi*f*t))*(rng.random(int(d*40)+1)>.35)[(t*40).astype(int)]*np.exp(-t*4)*.35
def ping(f=1320,d=.6): t=T(d); return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*8)*.4
def fire(d): x=filt(nz(d),150,1300); return x*(.6+.4*np.interp(T(d),np.arange(0,d+.05,.05),rng.random(int(d/.05)+2)[:len(np.arange(0,d+.05,.05))]))
def riser(d): t=T(d); return filt(nz(d),600)*(t/d)**3*.5+np.sin(2*np.pi*np.cumsum(110*2**(2.2*t/d))/SR)*(t/d)**2*.35
def step(): t=T(.16); return filt(nz(.16),60,900)*np.exp(-t*38)+np.sin(2*np.pi*70*t)*np.exp(-t*30)
def crumble(d=1.3): 
    x=np.zeros(int(d*SR)); 
    for _ in range(46): i=int(rng.random()**1.7*(d-.1)*SR); n=int(rng.uniform(.02,.09)*SR); x[i:i+n]+=filt(rng.standard_normal(n),150,rng.uniform(900,3500))*np.exp(-np.linspace(0,6,n))*rng.uniform(.3,1)
    return x
# --- effects, each on its picture hit
add(fx,fire(D),0,.05)
for a,b,f in((0,2.3,1.25),(8.0,9.7,1.19),(24.8,26.0,1.2)):
    t=a
    while t<b: add(fx,step(),t,.5); t+=.5/f
add(fx,boom(),0,.55); add(fx,whoosh(.3),2.36,.3)
add(fx,riser(.75),w(14)-.72,.4); add(fx,boom(1.8,70,28),w(14)+.05,.9); add(fx,whoosh(.8,900),w(14),.5)
c3=w(16)-.05
for h in(.62,1.30): add(fx,whoosh(.24,2600),c3+h-.14,.6); add(fx,clang(.6),c3+h,.22); add(fx,boom(.6,120,45),c3+h,.6)
add(fx,whoosh(.32,1500),w(24)-.05,.6); add(fx,boom(1.4,110,34),w(24)+.25,1.0); add(fx,crumble(.6),w(24)+.27,.35)
add(fx,boom(1.6,60,30),w(32),.55); add(fx,whoosh(.5,700),w(34)+.05,.35)
add(fx,whoosh(.2,1200),w(38)-.08,.35); add(fx,shing(),w(44),.5); add(fx,boom(),w(48),.75); add(fx,fire(.8)*np.exp(-T(.8)*3),w(48),.6)
add(fx,whoosh(.35,2000),w(54)-.1,.5); add(fx,shing(),w(54)+.12,.42); add(fx,boom(2.0,55,24),w(57),1.0)
add(fx,whoosh(.55,1300),w(60)-.05,.45); add(fx,clang(),w(62),.75); add(fx,boom(),w(62),1.0)
add(fx,whoosh(.6,1000),w(63),.55); add(fx,boom(1.6,120,30),w(66)-.06,1.1); add(fx,crumble(1.5),w(66)-.05,1.0)
add(fx,glitch(.5),w(71),.32); add(fx,ping(),w(71)+.12,.3); add(fx,glitch(.35),w(78)+.02,.3); add(fx,ping(1760),w(78)+.16,.3)
for n,i in enumerate((82,83,84)): add(fx,ping(880*(1+.25*n)),w(i),.45); add(fx,boom(.6,90,40),w(i),.5+.2*n)
add(fx,riser(1.5),w(84)-.55,.5); add(fx,whoosh(.45,1500),w(85)+.02,.6)
h=w(88)-.12; add(fx,clang(1.4),h,.85); add(fx,boom(2.4,130,26),h,1.35); add(fx,whoosh(.9,900),h+.08,.6); add(fx,crumble(1.0),h+.1,.4)
add(fx,boom(1.6,50,26),w(94)+.42,.9); add(fx,crumble(.8),w(94)+.3,.35); add(fx,whoosh(.35,900),w(97)-.2,.4)
# --- score: dark synth in D minor, 100 bpm, drops out before the hits
beat=.6; chords=[(73.4,87.3,110),(58.3,73.4,87.3),(65.4,82.4,98),(55,69.3,82.4)]
def pad(fs,d):
    t=T(d); x=sum(np.sign(np.sin(2*np.pi*f*q*t))*.5+np.sin(2*np.pi*f*2*q*t) for f in fs for q in(.997,1.004)); return filt(x,40,650)*np.minimum(1,t*4)*np.minimum(1,(d-t)*4)/6
for n in range(int(D/2.4)+1): add(mu,pad(chords[n%4],2.5),n*2.4,.32)
def kick(): t=T(.35); return np.sin(2*np.pi*np.cumsum(45+110*np.exp(-t*30))/SR)*np.exp(-t*9)
def pluck(f): t=T(.3); return filt(np.sign(np.sin(2*np.pi*f*t)),100,2200)*np.exp(-t*13)
arp=[4,6,8,6,4,6,9,8]
q=0; t=0
while t<D-.1:
    quiet=w(69)-.1<t<w(82)-.05 or w(62)+.2<t<w(63)-.05 or w(84)<t<h
    f=chords[int(t/2.4)%4]
    if not quiet and t>w(8):
        if q%4==0: add(mu,kick(),t,.7)
        if q%2==1: add(mu,filt(nz(.05),7000)*np.exp(-T(.05)*70),t,.16,.3)
    if not quiet: add(mu,pluck(f[q%3]*(4 if q%8>4 else 2)),t,.075,(-1)**q*.4)
    elif w(69)<t<w(82) and q%4==0: add(mu,np.sin(2*np.pi*50*T(.25))*np.exp(-T(.25)*16),t,.9)      # heartbeat
    t+=beat/4; q+=1
fx,mu=fx[:N],mu[:N]; _,v=wavfile.read('audio/voice.wav'); v=(v if v.ndim==1 else v[:,0]).astype(float)/32768; v=np.pad(v,(0,max(0,N-len(v))))[:N]
env=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); duck=1/(1+9*env)
fx=np.tanh(fx*.55); mix=v[:,None]*1.0+fx*.42*(1/(1+3*env))[:,None]+mu*.42*duck[:,None]; mix/=max(1,np.abs(mix).max()/.97)
wavfile.write('audio/mix_raw.wav',SR,(mix*32767).astype(np.int16))
subprocess.run('ffmpeg -v error -y -i audio/mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 audio/mix.wav'.split(),check=True)
rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); print('voice',round(rms(v),1),'fx',round(rms(fx*.42),1),'music',round(rms(mu*.42),1))

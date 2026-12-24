"""Part 1 soundtrack: effects follow the shot list, music follows the story's mood. All synthesised."""
import json,numpy as np,subprocess,re
src=open('sound.py').read(); src=src[:src.index('# --- effects')].replace("open('words.json')","open('story/words.json',encoding='utf8')").replace("D=27.23","D=%r"%(json.load(open("story/dur.json"))+.55)); exec(src)
C=json.load(open('story/cuts.json')); c=C['cuts']
def lay(*L):
    n=max(int(o*SR)+len(x) for x,o in L); y=np.zeros(n); [y.__setitem__(slice(int(o*SR),int(o*SR)+len(x)),y[int(o*SR):int(o*SR)+len(x)]+x) for x,o in L]; return y
def tone(f,d,k=6,h=.4): t=T(d); return (np.sin(2*np.pi*f*t)+h*np.sin(4*np.pi*f*t))*np.exp(-t*k)
def sweep(a,b,d): t=T(d); return np.sin(2*np.pi*np.cumsum(np.geomspace(a,b,len(t)))/SR)*np.sin(np.pi*t/d)**.7
def roar(d=1.1): t=T(d); f=70+45*np.sin(np.pi*t/d)+9*np.sin(2*np.pi*27*t); x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)); return filt(x+.9*filt(nz(d),150,900),70,1500)*np.sin(np.pi*(t/d)**.6)**.8*.7
def splash(): return filt(nz(.6),500,6000)*np.exp(-T(.6)*6)*.8
def ice(): x=np.zeros(int(.9*SR)); [x.__setitem__(slice(i,i+n),x[i:i+n]+tone(rng.uniform(2200,6500),n/SR,30)[:n]) for i,n in((int(rng.random()*.6*SR),int(.2*SR)) for _ in range(16))]; return x*.35+filt(nz(.9),3000)*np.exp(-T(.9)*5)*.18
def crack(): return filt(nz(.25),900,7000)*np.exp(-T(.25)*32)+tone(2900,.25,30)*.4
def glassy(): x=crumble(1.6)*.35; [x.__setitem__(slice(i,i+9600),x[i:i+9600]+tone(rng.uniform(2500,8200),.2,24)[:9600]*rng.uniform(.2,.6)) for i in (int(rng.random()**1.6*1.3*SR) for _ in range(46))]; return x+np.pad(filt(nz(.5),1500)*np.exp(-T(.5)*11),(0,len(x)-int(.5*SR)))
def steps(): x=np.zeros(int(1.3*SR)); s=step(); [x.__setitem__(slice(i,i+len(s)),s) for i in (int(q*SR) for q in(0,.29,.58,.87))]; return x
F={'boom':(lambda:boom(1.6,85,30),.62),'steps':(steps,.42),'rise':(lambda:sweep(60,260,.8)+filt(nz(.8),100,700)*np.linspace(0,1,int(.8*SR))**2*.6,.42),'ping':(lambda:ping(1175),.42),'stamp':(lambda:lay((boom(.7,140,48),0),(clang(.6)*.35,0)),.7),'tick':(lambda:tone(1900,.06,70),.55),'zap':(lambda:glitch(.22),.42),'bang':(lambda:lay((boom(.5,150,55),0),(crumble(.5)*.3,0)),.85),'smash':(lambda:crumble(1.2),.75),
'shimmer':(lambda:lay(*[(tone(f,.8,4)*.25,i*.05) for i,f in enumerate((1318,1661,1975,2637))]),.45),'whoosh':(lambda:whoosh(.34,1700),.55),'thud':(lambda:boom(.35,110,50),.5),'clank':(lambda:clang(.35),.35),'spin':(lambda:np.concatenate([tone(2600,.045,90)*.6 for _ in range(16)]),.22),'honk':(lambda:np.concatenate([tone(392,.09,8,.8),tone(523,.22,8,.8)]),.28),'growl':(lambda:roar(.8)*.6,.42),'roar':(lambda:roar(1.3),.95),'slam':(lambda:lay((boom(.35,170,60),0),(crack()*.5,0)),.7),'screech':(lambda:sweep(2600,1300,.45)*.5+filt(nz(.45),2000,5000)*.1,.32),
'riser':(lambda:riser(1.1),.42),'buzz':(lambda:filt(np.sign(np.sin(2*np.pi*100*T(1.4))),80,2400)*.12,.6),'beep':(lambda:tone(1480,.13,9,.1),.36),'freeze':(ice,.62),'crack':(crack,.6),'heart':(lambda:boom(.28,62,42),.9),'clang':(lambda:clang(1.0),.55),'skid':(lambda:sweep(900,420,.35)*.3+filt(nz(.35),800,3000)*np.exp(-T(.35)*6)*.4,.45),'boing':(lambda:np.sin(2*np.pi*np.cumsum(260+130*np.sin(2*np.pi*13*T(.5))*np.exp(-T(.5)*5))/SR)*np.exp(-T(.5)*6),.42),'rustle':(lambda:filt(nz(.35),2500)*np.abs(np.sin(2*np.pi*17*T(.35)))*.5,.4),'crunch':(lambda:lay(*[(crack()*.5,i*.06) for i in range(3)]),.5),'splash':(splash,.7),
'glug':(lambda:sweep(190,430,.16),.6),'pop':(lambda:lay((sweep(300,900,.09),0),(splash(),.03)),.6),'swish':(lambda:whoosh(.22,3200),.4),'fire':(lambda:fire(1.2)*np.sin(np.pi*T(1.2)/1.2)**.5,.6),'shove':(lambda:lay((boom(.4,140,55),0),(whoosh(.2,900),0)),.8),'laugh':(lambda:np.zeros(10),0),'click':(lambda:np.concatenate([tone(3200,.03,90),tone(2300,.04,80)]),.4),'hush':(lambda:-0*T(.1),0),'rip':(lambda:filt(nz(.7),150,2600)*np.exp(-T(.7)*3)*(rng.random(int(.7*90)+1)[(T(.7)*90).astype(int)]),1.0),
'drone':(lambda:filt(np.sign(np.sin(2*np.pi*41*T(2.6)))+np.sin(2*np.pi*43.5*T(2.6)),30,320)*np.sin(np.pi*T(2.6)/2.6),.5),'whimper':(lambda:np.concatenate([sweep(700,430,.24),sweep(640,380,.32)]),.36),'shrink':(lambda:sweep(900,140,.5),.4),'meow':(lambda:sweep(620,980,.17).tolist()+sweep(980,560,.25).tolist(),.3),'whisper':(lambda:filt(nz(1.7),2200,7500)*np.abs(np.sin(2*np.pi*3.1*T(1.7)))*.35,.5),'glass':(glassy,1.0)}
for n,t in [q for s_ in C['sfx'] for q in s_]:
    f,g=F[n]; x=np.asarray(f(),float)
    if len(x)>20: e=min(240,len(x)//4); x[-e:]*=np.linspace(1,0,e); add(fx,x,t,g,rng.uniform(-.25,.25))
for t in C['ink']: add(fx,boom(2.0,120,26),t,.8)
# --- score by section: (start, bpm, chords, drums, arp level, pad level)
at=lambda p:next(W[i][1] for i in range(len(W)) if [re.sub(r'\W','',q[0].lower()) for q in W[i:i+len(p.split())]]==p.split())
Dm=[(73.4,87.3,110),(58.3,73.4,87.3),(65.4,82.4,98),(55,69.3,82.4)]; Fj=[(87.3,110,130.8),(65.4,82.4,98),(73.4,87.3,110),(58.3,73.4,87.3)]
SEC=[(0,100,Dm,1,.08,.32),(at('my name is'),112,Fj,1,.10,.16),(at('after our parents'),100,Dm,0,.05,.34),(at('i had one'),118,Fj,1,.10,.15),(at('and then there was kade'),104,Dm,1,.09,.28),(at('on the morning'),96,Dm,0,.07,.30),(at('at lunch kade'),112,Dm,1,.09,.28),(at('i didnt want to fight'),96,Dm,0,.05,.26),(at('tore'),92,Dm,2,.07,.44),(at('for one second'),92,Dm,0,.03,.42),(at('i didnt wait'),126,Dm,1,.10,.30),(at('claire wasnt'),84,Dm,0,.05,.26),(at('at 1158'),76,Dm,3,.02,.38),(D,0,0,0,0,0)]
def pad(fs,d):
    t=T(d); x=sum(np.sign(np.sin(2*np.pi*f*q*t))*.5+np.sin(2*np.pi*f*2*q*t) for f in fs for q in(.997,1.004)); return filt(x,40,650)*np.minimum(1,t*4)*np.minimum(1,(d-t)*4)/6
def kick(): t=T(.35); return np.sin(2*np.pi*np.cumsum(45+110*np.exp(-t*30))/SR)*np.exp(-t*9)
def pluck(f): t=T(.3); return filt(np.sign(np.sin(2*np.pi*f*t)),100,2200)*np.exp(-t*13)
hat=filt(nz(.05),7000)*np.exp(-T(.05)*70); clap=filt(nz(.16),900,5000)*np.exp(-T(.16)*26)
for (a,bpm,ch,dr,ar,pl),(b,*_) in zip(SEC,SEC[1:]):
    bt=60/bpm; q=0; t=a
    while t<b-.02:
        if q%16==0: add(mu,pad(ch[q//16%4],min(bt*4.05,b-t+.12)),t,pl)
        f=ch[q//16%4]
        if dr in(1,2):
            if q%(4 if dr==1 else 8)==0: add(mu,kick(),t,.7)
            if q%2==1 and dr==1: add(mu,hat,t,.15,.3)
            if q%8==4: add(mu,clap,t,.16)
        if dr==3 and q%8 in(0,1): add(mu,np.sin(2*np.pi*50*T(.25))*np.exp(-T(.25)*16),t,.9)
        if ar and (q%2==0 or dr==1): add(mu,pluck(f[q%3]*(4 if q%8>4 else 2)),t,ar,(-1)**q*.4)
        t+=bt/4; q+=1
fx,mu=fx[:N],mu[:N]; _,v=wavfile.read('story/voice.wav'); v=(v if v.ndim==1 else v[:,0]).astype(float)/32768; v=np.pad(v,(0,max(0,N-len(v))))[:N]
wa=int((at('cracking theyre here')+.42)*SR); wb=wa+int(.72*SR); gw=np.interp(np.arange(N),[wa-1500,wa+1500,wb-2500,wb],[1,2.7,2.7,1]); v=v*gw; dk=1-.45*(gw-1)/1.7   # lift the whispered line, pull the bed down under it
env=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); fx=np.tanh(fx*.55); tt=np.arange(N)/SR; end=np.clip((D-tt)/.35,0,1)
mu=mu*dk[:,None]; fx=fx*dk[:,None]
mix=(v[:,None]+fx*.56*(1/(1+3*env))[:,None]+mu*.40*(1/(1+9*env))[:,None])*end[:,None]; mix/=max(1,np.abs(mix).max()/.97)
wavfile.write('story/mix_raw.wav',SR,(mix*32767).astype(np.int16)); subprocess.run('ffmpeg -v error -y -i story/mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 story/mix.wav'.split(),check=True)
rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); print('voice',round(rms(v),1),'fx',round(rms(fx*.56),1),'music',round(rms(mu*.40),1),'cues',sum(map(len,C['sfx'])))

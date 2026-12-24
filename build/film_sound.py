"""Music + effects + voice -> NAME/mix.wav.   FILM=name python film_sound.py
Effects come from the shot list (NAME/cuts.json). The music plan is SEC in NAME_score.py (copy TEMPLATE_score.py)."""
import os; FILM=os.environ['FILM']
s=open('sound2.py',encoding='utf8').read(); i=s.index("for n,t in [q for s_ in C['sfx']")
head=s[:i].replace('story/',FILM+'/'); exec(head)
SEG=json.load(open(FILM+'/seg.json',encoding='utf8')); sg=lambda i:max(0,SEG[i][1]-.05)
def choir(d=1.8):
    t=T(d); x=sum(np.sin(2*np.pi*f*q*t+.25*np.sin(2*np.pi*5.2*t+f)) for f in(293.7,440,587.3,740) for q in(.996,1,1.004)); return filt(x+filt(nz(d),600,2600)*.25,180,3200)*np.minimum(1,t*3)*np.minimum(1,(d-t)*1.6)/9
def chain_(): x=np.zeros(int(.8*SR)); [x.__setitem__(slice(i,i+n),x[i:i+n]+(tone(rng.uniform(1700,4200),n/SR,34)*rng.uniform(.3,1))[:n]) for i,n in((int(rng.random()**.8*.6*SR),int(.15*SR)) for _ in range(15))]; return x*.5
def thunder(): t=T(2.2); return filt(nz(2.2),30,420)*np.exp(-t*1.8)*(1+.6*np.sin(2*np.pi*7*t+2*np.sin(9*t)))*1.6+np.pad(crack(),(0,len(t)-int(.25*SR)))*.9
def birds(): x=np.zeros(int(1.6*SR)); [x.__setitem__(slice(i,i+len(q)),x[i:i+len(q)]+q*rng.uniform(.4,1)) for i,q in((int(rng.random()*1.2*SR),sweep(rng.uniform(2600,3400),rng.uniform(3600,5200),.09)) for _ in range(14))]; return x*.4
def laugh():  x=np.zeros(int(.95*SR)); [x.__setitem__(slice(int(i*.15*SR),int(i*.15*SR)+int(.11*SR)),(filt(np.sign(np.sin(2*np.pi*np.cumsum(np.linspace(430-i*18,330-i*16,int(.11*SR)))/SR)),500,2600)*np.sin(np.pi*T(.11)/.11))[:int(.11*SR)]) for i in range(6)]; return x*.5
def env_(x,d): return x*np.sin(np.pi*T(d)/d)**.5
F.update({'choir':(choir,.62),'chain':(chain_,.55),'thunder':(thunder,.62),'birds':(birds,.4),'laugh':(laugh,.34),'wind':(lambda:env_(filt(nz(2.4),250,1100)*(1+.5*np.sin(2*np.pi*.9*T(2.4))),2.4)*.5,.5),'rumble':(lambda:env_(filt(nz(2.6),28,130),2.6)*1.5,.75),'rain':(lambda:env_(filt(nz(2.8),2500,9000),2.8)*.16,.6),
 'laser':(lambda:lay((sweep(3200,240,.7)*.7,0),(filt(nz(.7),1500,8000)*np.exp(-T(.7)*4)*.5,0)),.5),'toast':(lambda:lay((tone(1650,.3,14),0),(tone(950,.08,40),.0)),.5),'sizzle':(lambda:env_(filt(nz(1.8),3500)*(.6+.4*rng.random(int(1.8*60)+1)[(T(1.8)*60).astype(int)]),1.8)*.22,.55),'scribble':(lambda:filt(nz(.8),2500,7000)*np.abs(np.sin(2*np.pi*9*T(.8)))*.35,.45),'scratch':(lambda:filt(nz(.3),1200,5000)*np.abs(np.sin(2*np.pi*21*T(.3)))*.6,.45)})
def siren(): t=T(1.5); return np.sin(2*np.pi*np.cumsum(620+260*np.sin(2*np.pi*.95*t))/SR)*np.sin(np.pi*t/1.5)**.6*.5
def drain(): t=T(1.3); return (np.sin(2*np.pi*np.cumsum(900*np.exp(-t*1.7)+60*np.sin(2*np.pi*(6+9*t)*t))/SR)*.6+filt(nz(1.3),300,2600)*.4)*np.sin(np.pi*t/1.3)**.7
F.update({'siren':(siren,.20),'drain':(drain,.5),'crumble':(lambda:crumble(.8)*.6,.55),'door':(lambda:lay((boom(.3,120,60),0),(tone(620,.2,12)*.3,.02)),.5)})
F['rain']=(F['rain'][0],.30)
def bed(a,b,g,lo,hi):                                            # steady rain under the storm scenes
    n=int((b-a)*SR); x=filt(nz(6.0),lo,hi); m=len(x); y=np.concatenate([x]*(n//m+1))[:n]; f=int(.8*SR); w=np.ones(n); w[:f]=np.linspace(0,1,f); w[-f:]=np.linspace(1,0,f); add(fx,y*w,a,g,0)
miss=sorted({n for q in C['sfx'] for n,_ in q}-set(F)); assert not miss,miss
body=s[i:]; a=body.index("SEC=["); b=body.index("def pad("); 
Hp='[(98,123.5,146.8),(73.4,92.5,110),(82.4,98,123.5),(65.4,82.4,98)]'       # G D Em C, warm
SECS=open(FILM+'_score.py',encoding='utf8').read()+chr(10)
w_=lambda p:at(p)
body=body[:a]+SECS+body[b:]
j=body.index("wa=int((at('cracking"); k=body.index("env=np.convolve"); body=body[:j]+body[k:]
body=body.replace("mu=mu*dk[:,None]; fx=fx*dk[:,None]\n","").replace('story/',FILM+'/'); exec(body)

MODE['neon']=((.20,.07,.34),(.010,.012,.05),.85,(.5,.6,1),.35,300,900,(.55,.25,1)); MODE['storm2']=((.07,.08,.20),(.008,.010,.035),.8,(.5,.6,1),.3,280,850,(.25,.50,1)); MODE['heaven']=((1,.60,.34),(.05,.07,.30),.68,(1,.78,.52),1.15,230,480,(1,.70,.35)); MODE['starry']=((.10,.12,.34),(.012,.014,.07),.85,(.7,.75,1),.5,330,800,(1,.72,.40)); MODE['alarm']=((.40,.03,.05),(.06,.005,.02),.8,(1,.5,.4),.5,260,480,(1,.15,.10)); MODE['dusk2']=((1,.42,.24),(.10,.08,.34),.8,(1,.62,.40),1.7,340,800,(1,.5,.45))
_pre0=PRE; LC=[0]
def PRE():
    _pre0(); LC[0]=0; NLENS[0]=0; WB.clear(); WB.update({'zx','lg','fg',*('s%d'%i for i in range(6))}); ACN[0]=0; HQ.clear(); FREE.clear()
    for o in [*ARO,*RN,*DN]: hide(o,True)
RINGG=lambda t,loc,r0,r1,n=3,sp=.8,rot=(90,0,0):[show('wave%d'%i,loc,rot,r0+(r1-r0)*((t*sp+i/n)%1)) for i in range(n)]
Z=noah
def WR(d=-1.24): return hand(noah,True,d)
def ZAP(t,r=.9,n=4,e=220,col='c'): p=WR(); CRACKLE(col,p,t,r,n); light((.10,.70,1) if col=='c' else (1,.6,.15),(p.x-.4,p.y-2.0,p.z+.8),e*(.7+.3*math.sin(t*31)))
def LCK(t,s='99:00:00',col='g',sc=.42,dz=1.15,left=False): p=hand(lyra,left); lx=lyra.root.location.x; HOLO(s,col,(lx+(p.x-lx)*.38,p.y-.35,p.z+dz+.05*math.sin(t*3)),sc)
def ZCK(s,col='c',sc=.40,dz=1.1,dx=0): p=WR(-1.7); lx=noah.root.location.x; HOLO(s,col,(lx+(p.x-lx)*.45+dx*.4,p.y-.4,p.z+dz),sc)
def spin(t,a='7',hz=24): q=random.Random(int(t*hz)); return '%02d:%02d:%02d'%(q.randint(0,99),q.randint(0,59),q.randint(0,59))
def cd(sec): sec=max(0,int(math.ceil(sec))); return '%02d:%02d:%02d'%(sec//3600,sec//60%60,sec%60)
def npc(L,t,hold=True):                                              # passers-by with their wrist clocks
    for i,(c,x,y,r,s) in enumerate(L): 
        put(c,(x,y,0),r,.98,aL=(88+4*math.sin(t*2+i),-14),aR=(12,12),head=(12,-10+5*math.sin(t*1.6+i)),lean=5)
        if s: p=hand(c,True); HOLO(s,'c',(p.x,p.y-.35,p.z+.95),.34)
def HERO(t,rot=0,**k): return dict(dict(aR=(16,16),aL=(16,18),head=(-2,8*math.sin(t*1.7)),lean=2*math.sin(t*1.5),side=1.5*math.sin(t*1.9)),**k)
def wet(t,c=(0,2,0),n=1): B_['puds'].set((t*2.1)%.45,(c[0],c[1],.05),1.6,9,(12,9,.1),life=.45)
def ELITE(L,t,sip=True):
    for i,(c,x,y,r,s) in enumerate(L):
        put(c,(x,y,0),r,1,mouth='grin',op=.3*pulse(t+i,9),aL=(92+4*math.sin(t*2+i),-12),aR=(70+20*math.sin(t*2.4+i),20),head=(-8,8*math.sin(t*1.7+i)),lean=-4+2*math.sin(t*2+i)); p=hand(c,True); HOLO(s,'g',(p.x,p.y-.35,p.z+1.0),.36)

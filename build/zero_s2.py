_RAIN=lambda t:rain(t,(0,13,-3),32,10,15)
def TWO(t,lr=0,rot=(-44,44),lk={},zk={},op=0,x=1.85,y=2.4,mz=''):     # the two of them on the ledge
    put(lyra,(x,y,0),rot[0],1,mouth='flat',op=op,**{**dict(aR=(20,16),aL=(16,16),lean=3+2*math.sin(t*1.7),head=(-2,5*math.sin(t*1.6)),side=1.5*math.sin(t*1.4)),**lk}); put(noah,(-x,y,0),rot[1],mouth=mz,**{**dict(aR=(18,18),aL=(24,18),lean=2*math.sin(t*1.9),head=(-2,-4+4*math.sin(t*1.5)),side=1.5*math.sin(t*1.7)),**zk})
def GL(e=300,x=1.8): light((1,.70,.30),(x,-1.4,6),e)
@shot(sg(69),'ledge','storm2',[('thud',.35),('clang',.4),('rain',.6)])
def _(u,d,k,t):                                                   # crash landing
    f=u-.35; z=ss((f+.35)/.35); b=hit(f,1,5); _RAIN(t); [put(c,(x,2.6,9*(1-z*z)),r,1,**(dict(mouth='grit') if c is noah else dict(mouth='flat',op=.8)),drop=.8*b+.35*ss(f/.1)*(1-ss((f-.7)/.5)),lR=L(20,64,ss(f/.1))*(1-ss((f-.7)/.5)),lL=-20*(1-ss((f-.7)/.5)),aR=(L(150,40,z),40),aL=(L(150,40,z),40),lean=L(-10,24,ss(f/.1))*(1-ss((f-.7)/.5)),head=(10*b,0)) for c,x,r in((noah,-1.7,16),(lyra,1.7,-16))]; smoke(f,(0,2.4,.2),.7); B_['puds'].set(f,(0,2,.1),5,9,(4,1,.1)); GL(400); cam_((1.8-1.6*k,-5.6,1.6),(0,3,L(5.6,3.4,z)),26,-7+7*k,hit(f,.35))
@shot('narrow maintenance ledge beneath','ledge','storm2',[('rain',0),('drone',.2)])
def _(u,d,k,t):                                                   # pull back: tiny ledge, giant pillars
    _RAIN(t); TWO(t,zk=dict(aR=(60,-20),lean=14,head=(16,0)),lk=dict(head=(0,30*math.sin(t*2)))); light((.2,.5,1),(-6,6,6),900); cam_((L(-1,-4.4,k),L(-6,-11,k),L(3,1.4,k)),(0,5,L(4,5.6,k)),L(26,21,k),-2+4*k)
@shot('shadow of the giant','ledge','storm2',[('hush',0),('buzz',.4)])
def _(u,d,k,t):                                                   # flat against the steel
    _RAIN(t); [put(c,(x,4.6,0),r,1,aR=(14,50),aL=(14,50),lean=-6,head=(-4,h+8*math.sin(t*4))) for c,x,r,h in((noah,-3.9,10,20),(lyra,-2.0,-6,-20))]; BEAM(2,(6,16,13),(L(8,-2,k),9,-1),2.2); light((.85,.92,1),(L(8,0,k),7,3),500); cam_((.2-.8*k,-3.4,3.2),(-2.7,4.4,4.0),27,-3+3*k)
@shot(sg(70),'ledge','storm2',[('siren',.3),('buzz',.1),('buzz',1.2)])
def _(u,d,k,t):                                                   # searchlights comb the rain
    _RAIN(t); [BEAM(2+i,(x,18,16),(x+9*math.sin(t*1.4+i*2.6),13,-4),2.6) for i,x in((0,-6),(1,7))]; DRONE(0,(-6+5*k,18,12),t); DRONE(1,(7-5*k,20,13),t); TWO(t,rot=(170,190),lk=dict(aR=(20,20),head=(-10,10)),zk=dict(head=(-12,-10))); light((.85,.92,1),(7*math.sin(t*1.4),9,5),700); cam_((-1.6+1.8*k,-5.4,2.6),(0,10,5.6),24,-4+5*k)
@shot(sg(71),'ledge','storm2',[('swish',.2),('zap',.6),('zap',1.6)])
def _(u,d,k,t):                                                   # yanks the arm back, panting
    _RAIN(t); z=ss((u-.1)/.2); q=.5+.5*math.sin(t*9); TWO(t,zk=dict(aL=(L(90,60,z),L(0,-24,z)),aR=(L(20,50,z),L(16,-30,z)),lean=L(-4,18,z)+4*q,head=(L(0,10,z),-10),drop=.12*q),lk=dict(aL=(L(80,20,z),0),lean=4)); ZAP(t,.9,5,220); GL(220); cam_((-1.2+1.2*k,-4.6+.4*k,3.0),(-.2,2.6,4.0),28,4-4*k,.02)
@shot('at the cracked black','ledge','storm2',[('zap',.1),('zap',.8),('buzz',.3)])
def _(u,d,k,t):                                                   # macro: static crawling over black glass
    put(noah,(-1.3,2.6,0),24,mouth='grit',aL=(96+2*math.sin(t*30),-6),aR=(76,-20),head=(16,-10),lean=6); _RAIN(t); ZAP(t,.8,6,200); cam_((-.8+1.4*k,-1.6+.2*k,3.8),(.1,1.6,4.0),33,-6+7*k,.015)
@shot(sg(72),'ledge','storm2',[('honk',.1)])
def _(u,d,k,t):                                                   # shakes the wrist at her
    _RAIN(t); o=talk(t); TWO(t,mz='grit' if o>.35 else '',zk=dict(aL=(96+12*math.sin(t*13),-4),aR=(40+20*o,44),lean=10+5*o,head=(-4,-6+8*math.sin(t*5))),lk=dict(head=(2,8))); ZAP(t,.8,4,200); GL(200); cam_((1.0-1.2*k,-4.2+.4*k,3.3),(0,2.6,4.2),29,-4+5*k,.02)
@shot(sg(73),'ledge','storm2',[('ping',.6),('zap',1.5)])
def _(u,d,k,t):                                                   # 99 next to 0
    _RAIN(t); TWO(t,mz='grit' if talk(t)>.4 else '',zk=dict(aL=(92,-2),aR=(90,14),lean=8,head=(-2,-8)),lk=dict(aR=(70,24),head=(0,8))); HOLO('99:00:00','g',(1.35,.9,6.2),.42); HOLO('00:00:00','c',(-1.35,.9,6.2+.05*math.sin(t*20)),.42); ZAP(t,.7,3,120); GL(240); cam_((-.8+1.0*k,-5.4+.6*k,3.6),(0,2.6,4.8),27,3-4*k)
@shot(sg(74),'ledge','storm2',[('hush',.2),('shimmer',.8)])
def _(u,d,k,t):                                                   # breath out, glow dims
    _RAIN(t); z=ss(u/1.4); put(lyra,(0,2.6,0),L(-22,-6,k),1,wide=1,aR=(L(76,14,z),L(30,14,z)),aL=(16,16),lean=2+4*z,head=(L(-6,10,z),4*math.sin(t*2)),side=2*math.sin(t*1.6)); p=hand(lyra); light((1,.7,.28),(p.x,p.y-1.8,p.z+1),L(460,90,z)); LCK(t,sc=.42*(1-.98*z)) if z<.97 else None; cam_((.9-.8*k,-3.4+.3*k,3.6),(0,2.6,4.2),30,3-3*k)
@shot(sg(75),'ledge','storm2',[('shimmer',.4),('heart',.6)])
def _(u,d,k,t):                                                   # eyes up, straight into his
    _RAIN(t); put(lyra,(0,2.4,0),6,1,wide=1.1,aR=(14,14),aL=(14,14),head=(L(12,-3,ss(u/.5)),0),lean=5); GL(340,1.0); cam_((-.5+.4*k,-1.8+.5*k,4.2),(0,2.4,4.6),36,-2+2*k)
@shot(sg(76),'ledge','storm2',[('shimmer',.2)])
def _(u,d,k,t):                                                   # hand to chest: Lyra
    _RAIN(t); z=ss(u/.3); TWO(t,op=.6*talk(t),lk=dict(aR=(L(20,74,z),L(16,-48,z)),head=(-3,6)),zk=dict(aL=(60,-10),head=(0,-6))); GL(360); cam_((-1.0+1.1*k,-3.8+.4*k,3.6),(.4,2.6,4.3),30,-3+3*k)
@shot(sg(77),'ledge','storm2',[('heart',1.4)])
def _(u,d,k,t):                                                   # she knows his name
    _RAIN(t); z=ss((t-at('of a glitch')-.7)/.25); TWO(t,op=.6*talk(t),lk=dict(aR=(L(60,92,z)+6*math.sin(t*6)*(1-z),L(30,6,z)),lean=6+4*z,head=(-3,6+6*math.sin(t*3)*(1-z)))); ZAP(t,.6,3,100); GL(340); cam_((1.2-1.4*k,-4.2+.5*k,3.4),(.1,2.6,4.2),29,4-5*k)
@shot(sg(78),'ledge','storm2',[('freeze',.05),('heart',.5)])
def _(u,d,k,t):                                                   # freezes, then steps back
    _RAIN(sg(78) if u<.55 else t); z=ss((u-.7)/.3); put(noah,(0,2.6+.6*z,0),14,mouth='grit' if u>.75 and talk(t)>.3 else '',aL=(60,L(-10,40,z)),aR=(20,L(20,44,z)),lean=L(2,-10,z),head=(0,-4+(6*math.sin(t*6) if u>.7 else 0))); light((.3,.6,1),(-1.6,-.6,6),320); cam_((-.8+.8*k,-3.0+.4*k,3.8),(0,2.6,4.4),32,-4+4*k)
@shot(sg(80),'core','starry',[('clang',.3),('shimmer',.5)])
def _(u,d,k,t):                                                   # flash: her father forging the first clock
    CRYSTAL(t,n=60); put(fath,(0,5.6,.5),0,1.12,aL=(96,-10),aR=(L(60,120,abs(math.sin(t*4))),-20),lean=10,head=(16,0)); p=hand(fath,True); [show('wave%d'%i,(p.x,p.y-.2,p.z+.4),(90*i,30*t*(i+1),0),.8+.25*i) for i in range(3)]; B_['gob'].set((t*2)%.5,(p.x,p.y-.3,p.z+.4),3,8,life=.5); light((1,.7,.25),(0,1.6,6),520); cam_((-1.4+1.6*k,-2.8+.4*k,3.2),(0,6,5.2),27,-4+5*k)
@shot(sg(81),'void','void',[('swish',.2),('ping',.7),('shimmer',1.0)])
def _(u,d,k,t):                                                   # glowing files flip past; his stops
    q=eo(u/1.1); show('zfile',(0,1.6,L(-6,4.6,ss((u-.5)/.5))),(4*math.sin(t*2),0,6*math.sin(t*1.6)),1.15); put(lyra,(2.4,3.4,0),-40,1,wide=1.25,aR=(L(20,92,ss((u-.8)/.3)),0),aL=(76,-44),head=(0,8),lean=6); [show('soda%d'%i,(-9,-9,-9)) for i in range(0)]; digits(lambda i,a,b:((-5+10*a,4+4*b,14-(t*5+a*31)%16),.5,0),60); light((.1,.6,1),(.4,-1,5.6),420); cam_((-1.4+1.6*k,-4.2+.3*k,3.4),(.4,2.4,4.4),28,-5+6*k)
@shot('your face on it','ledge','storm2',[('zap',.1)])
def _(u,d,k,t):                                                   # him, stunned
    _RAIN(t); put(noah,(0,2.5,0),14,mouth='',aL=(L(20,70,ss(u/.5)),-30),aR=(20,16),lean=-3,head=(0,-6+3*math.sin(t*3))); GL(240); cam_((-.6+.4*k,-2.6+.2*k,3.9),(0,2.5,4.5),33,-2)
@shot(sg(82),'ledge','storm2',[('rain',0),('rumble',.1)])
def _(u,d,k,t):                                                   # rain on concrete, drips between them
    _RAIN(t); B_['puds'].set((t*2.2)%.45,(0,0,.05),2,9,(10,2,.1),life=.45); TWO(t,lk=dict(head=(-14,0)),zk=dict(head=(-14,0))); cam_((-3+1.6*k,-7.4+.6*k,L(1.0,2.2,k)),(0,4,5.0),24,-6+4*k)
@shot(sg(83),'lower','neon',[('siren',0),('siren',1.0),('whoosh',.8)])
def _(u,d,k,t):                                                   # patrol tears past down the avenue
    rain(t); wet(t); y=60-46*k; [DRONE(i,(x,y+3*i,3.0+.6*i),t,0,22) for i,x in enumerate((-2.4,1.2,3.6))]; BEAM(0,(-2.4,y,3),(-2.4,y-16,0),2.2); light((1,.05,.03) if int(t*7)%2 else (.1,.3,1),(0,y-3,4),2200); cam_((2.2-1.0*k,-5,1.2),(0,16,4.0),23,-5+4*k,.03+.10*ss((k-.7)*4))
@shot(sg(84),'ledge','storm2',[('ping',.8)])
def _(u,d,k,t):                                                   # "not your natural life"
    _RAIN(t); o=talk(t); TWO(t,op=.7*o,lk=dict(aR=(70+20*math.sin(t*5),40),aL=(50,30),lean=5+3*o,head=(-3,6+6*math.sin(t*4))),zk=dict(aR=(76,-46),aL=(76,-46))); ZAP(t,.5,2,80); GL(300); cam_((-1.6+1.4*k,-4.4+.4*k,3.4),(.1,2.6,4.2),28,-4+4*k)
@shot('lyra said stepping closer','ledge','storm2',[('steps',.1),('thunder',.9)])
def _(u,d,k,t):                                                   # close now, over the storm
    amb('storm2',1+1.6*hit(u-.9,1,5)); _RAIN(t); z=ss(u/.8); put(lyra,(L(1.9,.95,z),2.4,0),-48,1,wide=1.08,mouth='flat',op=.7*talk(t),aR=(60,10),aL=(20,20),lean=10,head=(-4,8),**{}); put(noah,(-1.2,2.4,0),46,mouth='',aL=(24,16),aR=(20,20),lean=2,head=(0,-6)); GL(330,1.4); cam_((1.0-1.0*k,-3.6+.4*k,3.7),(0,2.5,4.4),31,3-4*k)
@shot(sg(85),'void','void',[('clang',.15)])
def _(u,d,k,t):                                                   # a battery with a face behind it
    show('battery',(0,1.4,.6),(0,0,10*math.sin(t*2)),1.15*back(min(1,u/.2))+.01); [VIS.__setitem__(o,False) for o in btl]; light((.1,.7,1),(0,-1.4,4),260); put(stu[1],(-2.6,4,0),16,.98,aL=(90,-10),head=(10,0)); put(stu[2],(2.6,4,0),-16,.98,aL=(90,-10),head=(10,0)); cam_((-.7+.6*k,-4.6,3.0),(0,2,3.0),29,-3)
@shot(sg(86),'lower','neon',[('drain',.6),('glug',.8),('glug',1.4)])
def _(u,d,k,t):                                                   # years siphoned off their wrists
    rain(t,(0,10,0),18,8); A_=((stu[1],-2.4,3.4,10),(stu[2],2.4,3.4,-10),(stu[4],0,5.4,0)); n=max(1,60*(1-ss(u/2.6)))
    for i,(c,x,y,r) in enumerate(A_): put(c,(x,y,0),r,1,wide=1.2,mouth='flat',op=.4,aL=(98,-14),aR=(40,40),lean=8,head=(12,4*math.sin(t*3+i)),drop=.15*k); p=hand(c,True); HOLO('%02d:00:00'%int(n*(.5+.2*i)+1),'c',(p.x,p.y-.4,p.z+1.0),.38)
    P_=[hand(c,True) for c,*_ in A_]; digits(lambda i,a,b:(lambda q,s_:(tuple(s_.lerp(Vector((3,60,60)),q*q)+Vector((math.sin(q*9+i),0,math.cos(q*7+i)))*.7*q),.36+.9*q,0))(((t*.7+a)%1),P_[i%3]),110); light((.1,.7,1),(0,.6,5),360); cam_((-1.6+1.8*k,-5.4+.4*k,2.8),(0,4,4.8),26,-4+4*k)
@shot('shorted fifty sixty years','void','void',[('shrink',.2),('tick',.6),('tick',1.0)])
def _(u,d,k,t):                                                   # battery bars go out one by one
    n=4-min(3,int(u/.45)); show('battery',(0,1.6,.7),(0,0,-8+16*k),1.5); [VIS.__setitem__(o,i>=n) for i,o in enumerate(btl)]; HOLO('-%d YEARS'%min(60,int(u*46)),'r',(0,.6,6.2),.62); p=(0,1.4,5.6); digits(lambda i,a,b:(lambda q:((math.sin(i*3+q*6)*(.4+q*2),1.8,5.2+q*8),.4*(1-q*.4),0))((t*.9+a)%1),60); light((.1,.7,1) if n>1 else (1,.1,.05),(0,-1.6,4),260); cam_((.8-.9*k,-4.8+.3*k,3.2),(0,1.6,4.0),28,4-5*k)
@shot('and the clockwork council','vista','neon',[('riser',0),('whoosh',.3)])
def _(u,d,k,t):                                                   # rivers of light climb the Spire
    rain(t,(0,14,0),30,16,24); digits(lambda i,a,b:(lambda q,x0:((L(x0*.6,9,q**.6)+1.2*math.sin(q*8+i),L(18+12*b,90,q),L(-10,56,q*q)),2.4,0))(((t*.45+a)%1),-34+68*b),170); light((.1,.7,1),(6,60,20),9000); cam_((-1.6+2.0*k,-5,L(2,5,k)),(4,60,L(8,26,k)),23,-4+4*k)
@shot('up into the upper','upper','heaven',[('choir',.1),('laugh',.6)])
def _(u,d,k,t):                                                   # and pour into the towers
    show('clouds'); skyclock('sky0',(-15,58,30),t*4); digits(lambda i,a,b:(lambda q:((2+(6-4*q)*math.cos(i+q*7),64+(6-4*q)*math.sin(i+q*7),L(-4,80,q)),1.7,0))((t*.6+a)%1),150); cam_((-3+3*k,-4,L(5,9,k)),(2,60,L(14,34,k)),23,5-5*k)
@shot(sg(87),'ledge','storm2',[('heart',.1),('heart',.7)])
def _(u,d,k,t):                                                   # chest goes cold
    _RAIN(t); z=ss(u/.4); f=t-sg(88); put(noah,(0,2.5,0),10,mouth='grit' if f>0 and talk(t)>.3 else '',aR=(L(20,72,z),L(16,-46,z)),aL=(30,20),lean=L(0,8,z),head=(L(0,8,z)-12*ss(f/.2),-4+4*math.sin(t*4))); B_['frost'].set((t*1.2)%1,(0,1.6,3.6),1,1,life=1); light((.3,.65,1),(-1.6,-.8,5.4),380); cam_((.8-.9*k,-3.0+.3*k,3.7),(0,2.5,4.3),32,3-3*k)
@shot(sg(89),'bridge','heaven',[('laugh',.3),('shimmer',.7)])
def _(u,d,k,t):                                                   # the rich, forever young
    show('clouds',(0,0,-5)); ELITE([(claire,-2.4,3.4,20,'96:00:00'),(vale,2.4,3.4,-20,'94:00:00')],t); z=ss((u-.5)/.6); B_['gob'].set((t*1.1)%1,(0,3,4),3,-2,(4,1,1),life=1); cam_((-1.2+1.4*k,-5.0+.4*k,3.0),(0,3.4,4.5),27,-3+3*k)
@shot('looking down at her','ledge','storm2',[('ping',.4)])
def _(u,d,k,t):                                                   # disgust
    _RAIN(t); put(lyra,(0,2.5,0),-10,1,wide=.95,mouth='flat',op=.2,aR=(70+4*math.sin(t*3),4),aL=(20,40),head=(14,10+3*math.sin(t*3)),lean=5); LCK(t,sc=.5,dz=1.1); GL(320,.8); cam_((.9-1.1*k,-3.4+.3*k,3.8),(-.2,2.4,4.4),30,4-5*k)
@shot('with pure disgust','ledge','storm2',[('swish',.3)])
def _(u,d,k,t):                                                   # swats at it; it won't go away
    _RAIN(t); z=math.sin(max(0,min(1,(u-.2)/.35))*3.14); put(lyra,(0,2.5,0),4,1,wide=.95,mouth='flat',op=.5*z,aR=(74,6),aL=(L(20,96,z),L(30,-40,z)),head=(10-14*z,-14*z),lean=6); LCK(t,sc=.46*(1+.25*math.sin(t*40)*z)); GL(320,.8); cam_((-.8+.7*k,-3.2,3.7),(0,2.4,4.4),31,-4+5*k,.02*z)
@shot(sg(90),'ledge','storm2',[('ping',.8)])
def _(u,d,k,t):                                                   # shows him
    _RAIN(t); TWO(t,op=.6*talk(t),lk=dict(aR=(88,14),lean=7,head=(-2,8)),zk=dict(head=(-6,-8),lean=6)); LCK(t,sc=.44,dz=1.2); GL(320); cam_((-1.0+1.0*k,-4.0+.4*k,3.4),(.2,2.6,4.5),29,-3+3*k)
@shot(sg(91),'lower','neon',[('whoosh',.2),('glug',.7)])
def _(u,d,k,t):                                                   # a whole crowd, all fading to grey
    rain(t); L_=((stu[0],-4.0,5.0),(stu[1],-2.0,3.6),(stu[2],2.0,3.6),(stu[3],4.0,5.0),(stu[4],0,5.6)); z=ss(u/1.8); [put(c,(x,y,0),-x*4,1,wide=1.2,mouth='flat',op=.5,aL=(100+10*math.sin(t*5+i),4),aR=(40,40),lean=10,head=(L(-4,20,z),6*math.sin(t*3+i)),drop=.35*z,lR=24*z,lL=-14*z) for i,(c,x,y) in enumerate(L_)]; P_=[hand(c,True) for c,*_ in L_]; digits(lambda i,a,b:(lambda q,s_:(tuple(s_+Vector((math.sin(q*8+i)*q,2*q,11*q))),.45,0))(((t*.8+a)%1),P_[i%5]),130); amb('neon',1-.4*z); cam_((1.8-1.8*k,-5.6,2.4),(0,5,L(4.4,6.4,k)),25,4-4*k)
@shot('and forced them onto','core','starry',[('chain',.1),('riser',.2),('boom',1.4)])
def _(u,d,k,t):                                                   # sixteenth birthday in the glass tower: years rammed into her arm
    CRYSTAL(t,n=40); z=ss(u/1.4); put(lyra,(0,5.8,.5),0,1,wide=1.3,mouth='flat',op=.7*pulse(t,20),aR=(L(40,20,z),L(30,96,z)),aL=(L(40,20,z),L(30,96,z)),lean=-8,head=(-14,8*math.sin(t*14)),drop=.1); p=hand(lyra); [ARC('g',(math.cos(a)*7,8+math.sin(a)*2,L(9,4,b)),(p.x,p.y,p.z),t,.8) for a,b in((0,0),(1,.4),(2.2,.8),(3.1,.3))]; HOLO('%02d:00:00'%min(99,int(16+83*z)),'g',(0,3.6,7.8),.62); put(fath,(-4.6,8,.5),40,1.1,aL=(96,-10),head=(0,-6)); light((1,.66,.2),(0,2.4,6),700+500*pulse(t,18)); cam_((1.4-1.6*k,-2.4+.4*k,3.0),(0,6,5.4),26,5-6*k,.04)
@shot(sg(92),'ledge','storm2',[('zap',.6)])
def _(u,d,k,t):                                                   # holds up the sparking wrist
    _RAIN(t); z=ss((u-.5)/.3); TWO(t,mz='grit' if u<1.4 and talk(t)>.35 else '',zk=dict(aL=(L(40,120,z),-4),aR=(30,30),lean=6,head=(-4,-8)),lk=dict(head=(-2,8))); ZCK('00:00:00','c',.42,1.0,.1) if z>.5 else None; ZAP(t,.9,5,240); GL(200); cam_((1.2-1.2*k,-4.2+.4*k,3.4),(-.1,2.6,4.5),29,4-4*k,.015)
@shot(sg(94),'ledge','storm2',[('zap',.2)])
def _(u,d,k,t):                                                   # leans in; cyan on her face
    _RAIN(t); put(lyra,(.5,2.5,0),-30,1,wide=1.25,aR=(L(20,80,ss(u/.5)),-10),aL=(20,20),lean=14,head=(4,6+3*math.sin(t*3))); put(noah,(-2.0,2.2,0),64,aL=(98,0),aR=(20,20)); ZAP(t,.7,4,320); cam_((.2-.4*k,-3.0+.3*k,3.8),(0,2.4,4.3),32,-3+4*k)
@shot(sg(95),'ledge','storm2',[('ping',.7)])
def _(u,d,k,t):                                                   # "doesn't lose time"
    _RAIN(t); TWO(t,op=.7*talk(t),lk=dict(aR=(84,20),aL=(L(30,84,ss((u-.6)/.3)),20),lean=8,head=(-4,8+5*math.sin(t*4)))); ZAP(t,.6,3,120); GL(300); cam_((-1.2+1.2*k,-4.0+.4*k,3.6),(.2,2.6,4.3),30,-3+3*k)
@shot(sg(96),'void','void',[('riser',0),('zap',.8),('glug',.4)])
def _(u,d,k,t):                                                   # red pipes latch onto his arm at midnight
    put(noah,(0,3,0),0,mouth='grit',aL=(20,96),aR=(40,60),lean=-8,head=(-6,20+6*math.sin(t*12)),side=4*math.sin(t*9)); p=WR(); [ARC('r',(9,5+i,8-2.4*i),tuple(p),t,.9) for i in range(4)]; digits(lambda i,a,b:(lambda q:((p.x+q*8,p.y+q*3,p.z+math.sin(q*7+i)*.9*q+q*2),.5,0))((t*1.2+a)%1),70); light((1,.08,.05),(3,.6,6),800); cam_((-1.4+1.4*k,-4.4+.4*k,3.0),(.8,3,4.4),27,-5+5*k,.04)
@shot('your wrist did something','void','void',[('zap',.2),('boom',1.2)])
def _(u,d,k,t):                                                   # ...and blue pushes back up the pipes
    z=ss((u-.6)/.7); put(noah,(0,3,0),L(0,16,z),mouth='grit',aL=(L(20,92,z),L(96,20,z)),aR=(40,60),lean=L(-8,10,z),head=(-6,L(20,-4,z))); p=WR(); [ARC('r' if (i+3*(1-z))>3 else 'c',tuple(p),(9,5+i,8-2.4*i),t,1.1) for i in range(4)]; [ARC('c',tuple(p),(9-i,6,2+2*i),t,1.2) for i in range(int(5*z))]; bW.set(u-1.2 if u>1.2 else None,tuple(p),.9,False,False); light((.1,.7,1),(p.x-.5,p.y-2.4,p.z+1),300+1200*z); cam_((1.4-1.6*k,-4.8+.4*k,3.0),(.6,3,4.4),27,5-6*k,.05)
@shot(sg(97),'void','void',[('riser',0),('choir',.4)])
def _(u,d,k,t):                                                   # reversed: digits stream INTO him
    put(noah,(0,3.4,0),0,mouth='',aL=(94,-6),aR=(50,50),lean=-2,head=(-6,6*math.sin(t*3))); p=WR(); digits(lambda i,a,b:(lambda q:((p.x+math.cos(i)*9*q,p.y+2*q,p.z+math.sin(i*1.7)*6*q),.3+.5*q,0))(1-((t*1.1+a)%1)),140); ZAP(t,1.1,6,420); show('wave0',(p.x,p.y-.1,p.z),(0,0,0),4*(1-(u*1.4)%1)+.1); cam_((-.9+1.0*k,-4.6+.5*k,3.2),(.2,3,4.4),28,-6+7*k,.02)
@shot(sg(98),'ledge','storm2',[('zap',.3),('zap','lamp post'),('buzz','lamp post')])
def _(u,d,k,t):                                                   # a fat blue spark leaps across
    f=t-at('jumped from my'); _RAIN(t); TWO(t,x=1.4,zk=dict(aL=(94,L(-4,10,ss(f/.2))),lean=4-6*hit(f,1,4),head=(0,-8)),lk=dict(lean=-6*ss(f/.2),head=(-2,-20*ss(f/.3)))); p=WR(); ZAP(t,.8+.6*ss(f/.3),5,200); [ARC('c',tuple(p),(4.1,4.2,8.9),t,1.6) for _ in range(3)] if 0<f else None; light((.1,.7,1),(2,1,7),300+1500*ss(f/.1)*pulse(t,30)); cam_((-1.8+2.0*k,-5.4+.3*k,3.0),(.8,3,L(4.4,5.6,k)),26,-5+5*k,.02+hit(f,.12))
@shot(sg(99),'ledge','storm2',[('buzz',.1),('ping',.3)])
def _(u,d,k,t):                                                   # dead lamp blazes
    z=ss(u/.2)*(1 if u<.2 or int(t*15)%6 else .4); _RAIN(t); show('lmp0',(4.1,4.2,8.7)); amb('storm2',1+.8*z); TWO(t,rot=(-20,60),lk=dict(aR=(130,-34),head=(-14,-16),lean=-8),zk=dict(aR=(130,-30),aL=(40,30),head=(-14,-4))); light((.75,.90,1),(3.6,1.2,7.6),900*z); cam_((-1.4+1.4*k,-5.6,2.2),(1.0,3,5.4),25,5-5*k)
@shot('blindingly bright before exploding','ledge','storm2',[('riser',0),('smash',1.1),('glass',1.1),('bang',1.15)])
def _(u,d,k,t):                                                   # and bursts
    f=t-at('before exploding')-.35; _RAIN(t); show('lmp0',(4.1,4.2,8.7),(0,0,0),1+.25*max(0,1+f)) if f<0 else None; B_['glz'].set(f,(4.1,4,8.6),7,9); B_['spark'].set(f,(4.1,4,8.6),6,9); bW.set(f if f>0 else None,(4.1,3.8,8.6),1.0,False,False); TWO(t,rot=(30,40),lk=dict(aR=(140,-34),aL=(130,-30),lean=16*ss(f/.1),drop=.4*ss(f/.1),lR=30*ss(f/.1)),zk=dict(aR=(140,-34),aL=(130,-30),lean=16*ss(f/.1),drop=.4*ss(f/.1),lL=30*ss(f/.1))); light((.75,.9,1),(3.4,1.4,7.6),(1000 if f<0 else 2600*hit(f,1,4))+80); cam_((1.6-1.6*k,-5.8,2.4),(1.0,3,5.6),25,-5+5*k,hit(f,.3))
@shot(sg(100),'ledge','storm2',[('choir',.2),('zap',.6)])
def _(u,d,k,t):                                                   # Void Clock
    _RAIN(t); put(lyra,(1.7,2.8,0),-40,1,wide=1.25,mouth='flat',op=.4*talk(t,16),aR=(60,0),aL=(20,30),lean=-2,head=(-2,8)); put(noah,(-1.2,2.2,0),30,mouth='',aL=(92,-6),aR=(30,30),head=(8,-8)); ZAP(t,1.1,6,340); cam_((1.4-1.4*k,-4.0+.3*k,3.5),(0,2.5,4.3),30,4-4*k)
@shot(sg(101),'void','void',[('riser',0),('shimmer',1.0)])
def _(u,d,k,t):                                                   # hero low angle: city's time bending toward one boy
    z=ss(u/2.6); put(noah,(0,4,0),0,1.05,mouth='',aL=(L(20,150,z),L(20,30,z)),aR=(30,40),lean=-4,head=(-8,4*math.sin(t*2)),lR=10,lL=-10); p=WR(); digits(lambda i,a,b:(lambda q:((p.x+math.cos(i)*12*q,p.y+6*q,p.z+math.sin(i*1.7)*8*q-2*q),.4+.7*q,0))(1-((t*.8+a)%1)),170); ZAP(t,1.2,6,500); HOLO('00:00:00','c',(0,9,10.6),1.3); cam_((-1.8+1.8*k,-4.6,1.0),(0,4,L(4.4,6.2,k)),25,-7+7*k)
@shot(sg(102),'over','alarm',[('chain',.2),('clang',.8)])
def _(u,d,k,t):                                                   # what the Council does: closing ranks
    rain(t); q=ss(u/1.6); [put(eg[i],(x*L(1.8,1,q),L(12,6.4,q),0),-x*6,1.05,**walk(t+i*.2,1.7,24*(1-q)),) for i,x in enumerate((-4.6,-1.6,1.6,4.6))]; [DRONE(i,(x,9,8),t,-x*4,16) for i,x in((0,-4),(1,4))]; put(noah,(0,2,0),180,aR=(60,60),aL=(60,60),lean=-10,head=(0,20*math.sin(t*4))); ZAP(t,.6,3,90); light((1,.05,.03),(0,4,8),900*pulse(t,8)); cam_((1.6-1.6*k,-6.0,2.2),(0,6,4.8),24,5-5*k,.02)
@shot(sg(103),'void','void',[('shrink',.4),('hush',1.4)])
def _(u,d,k,t):                                                   # erased: he breaks up into digits
    z=ss((u-.3)/1.3); put(noah,(0,3,0),0,1,mouth='grit',aR=(L(20,70,z),40),aL=(L(20,70,z),40),lean=-6,head=(-6,0)) if z<.55 else None; digits(lambda i,a,b:((1.4*(a-.5)*2*(1+3*z*z)+z*4*b,3-.6*b,.3+4.8*b+3*z*z*a),.42*(1-z)+.001,0) if z>.05+.5*a else None,170); HOLO('00:00:00','c',(0,2,4.4),.6*(1-z)+.001) if z>.55 else None; light((.1,.6,1),(0,-.6,5),400*(1-z)); amb('void',1-.4*z); cam_((-.8+.8*k,-4.4,3.0),(0,3,3.6),28,-3+3*k)
@shot(sg(104),'ledge','storm2',[('zap',.2),('zap',1.2),('zap',2.1)])
def _(u,d,k,t):                                                   # blue lines dance across his fingers
    _RAIN(t); put(noah,(0,2.6,0),4,mouth='',aL=(L(84,96,.5+.5*math.sin(t*2)),-20),aR=(84,-20),head=(16,6*math.sin(t*2)),lean=7); a,b=hand(noah,True),hand(noah); [ARC('c',tuple(a),tuple(b),t,.8) for _ in range(3)]; CRACKLE('c',tuple(a),t,.7,4); CRACKLE('c',tuple(b),t,.5,2); light((.1,.7,1),(0,-1.2,5),260+80*math.sin(t*23)); cam_((.9-1.0*k,-3.2+.4*k,4.2),(0,2.3,4.0),31,4-5*k)
@shot(sg(105),'ledge','storm2',[('hush',0)])
def _(u,d,k,t):                                                   # okay, say I believe you
    _RAIN(t); j=t>sg(107); TWO(t,mz='grit' if talk(t)>.4 else '',zk=dict(aL=(L(30,60,ss(u/.3)),40),aR=(L(30,60,ss(u/.3)),40) if not j else (92+8*math.sin(t*9),-2),lean=6 if not j else 12,head=(-3,-8+6*math.sin(t*4))),lk=dict(head=(2,10),aR=(20,16))); ZAP(t,.5,2,80); GL(280); cam_((-1.0+1.2*k,-4.4+.5*k,3.4),(0,2.6,4.2),29,-3+4*k)
@shot(sg(108),'ledge','storm2',[('hush',0),('heart',.3)])
def _(u,d,k,t):                                                   # looks away
    _RAIN(t); put(lyra,(0,2.5,0),L(-20,10,k),1,wide=1.1,aR=(16,14),aL=(16,14),head=(L(-2,10,k),L(8,-24,ss(u/.6))),lean=2); GL(260,1.4); cam_((.4-.2*k,-2.8+.2*k,4.0),(0,2.5,4.5),33,2)
@shot(sg(109),'ledge','storm2',[('heart',.3),('heart',1.1),('heart',1.8)])
def _(u,d,k,t):                                                   # the mask slips
    _RAIN(t); z=ss(u/1.2); put(lyra,(0,2.4,0),6,1,wide=L(1.05,1.4,z),aR=(L(16,76,z),L(14,-40,z)),aL=(L(16,70,z),L(14,-46,z)),head=(6+3*math.sin(t*2),4*math.sin(t*3)),lean=6,side=1.5*math.sin(t*22)*z); GL(230,1.4); cam_((-.6+.5*k,-3.0+.7*k,3.8),(0,2.4,4.4),32,-3+3*k)
@shot(sg(110),'ledge','storm2',[('ping',.9),('zap',1.2)])
def _(u,d,k,t):                                                   # tap, tap on the hologram
    _RAIN(t); b=max(hit(u-h,1,9) for h in(.9,1.4)); put(lyra,(0,2.5,0),-6,1,aR=(76,4),aL=(L(20,88,ss(u/.6))+8*b,-22),head=(12,8),lean=6); LCK(t,sc=.52*(1+.10*b),dz=1.1); GL(300,.6); cam_((.8-.9*k,-3.4+.4*k,3.9),(-.2,2.3,4.6),31,3-4*k)
@shot(sg(111),'void','void',[('buzz',.1),('zap',.5),('zap',1.0)])
def _(u,d,k,t):                                                   # gold stutters
    b=int(t*19)%4==0; HOLO(spin(t) if b else '99:00:00','g',(0,1.4+.1*b,5.0),.80*(1.06 if b else 1)); put(lyra,(0,4.6,0),0,1,wide=1.3,aR=(80,20),aL=(20,20),head=(6,0)); light((1,.66,.22),(0,-.6,6.4),260*(.4 if b else 1)); cam_((-.8+.8*k,-4.2+.4*k,4.0),(0,2,4.7),29,-4+4*k,.03*b)
@shot(sg(112),'void','void',[('heart',.1),('heart',.9),('zap',2.6)])
def _(u,d,k,t):                                                   # and something red behind it
    f=t-at('hidden counter'); z=ss((f+.4)/.5); b=int(t*17)%5==0; HOLO('99:00:00','g',(-.2*z,1.4,5.4+.9*z),.72*(1-.25*z)*(1.05 if b else 1)); HOLO('04:12:00','r',(0,2.4-.8*z,4.8),.80*z*(.96+.08*math.sin(t*6))) if z>.02 else None; put(lyra,(0,5,0),0,1,wide=1.3,aR=(80,20),aL=(20,20),head=(8,0)); light((1,L(.6,.05,z),L(.2,.03,z)),(0,-.6,5.6),300); cam_((1.0-1.1*k,-4.6+.9*k,3.8),(0,2,4.9),29,5-5*k,.02*b)
@shot('dull red' if False else 'counter pulsing dull red','void','void',[('heart',.1),('heart',.75)])
def _(u,d,k,t):                                                   # pulse
    HOLO('04:12:00','r',(0,1.2,4.8),.62+.06*math.sin(t*7)); put(lyra,(0,4.4,0),0,1,wide=1.35,aR=(80,20),head=(8,0)); light((1,.05,.03),(0,-.8,5.4),260+160*math.sin(t*7)); cam_((-.4+.4*k,-3.8+.4*k,4.4),(0,2,4.7),31,-3)
@shot(sg(113),'ledge','alarm',[('boom',.05),('tick',.5)])
def _(u,d,k,t):                                                   # 04:12:00
    f=u-.03; _RAIN(t); HOLO('04:12:00','r',(0,.6,6.0),.72+.3*hit(f,1,7)); TWO(t,zk=dict(aL=(20,20),lean=-6,head=(-6,-8)),lk=dict(aR=(80,10),head=(8,8))); light((1,.05,.03),(0,-1.8,7),170+260*hit(f,1,4)); cam_((.6-.4*k,-5.0,3.4),(0,2.6,4.7),28,-3,hit(f,.1))
@shot(sg(114),'ledge','storm2',[('tick',.1),('tick',.6),('tick',1.1),('tick',1.6)])
def _(u,d,k,t):                                                   # seconds peel off
    _RAIN(t); put(noah,(0,2.5,0),20,mouth='grit' if k>.4 else '',aL=(30,20),aR=(20,16),lean=4,head=(L(-4,2,k),-10)); HOLO('04:11:%02d'%(59-int(u*2)%60),'r',(1.1,.8,5.6),.36); light((1,.08,.05),(1.4,-.8,5),300*pulse(t,12)+80); cam_((-.7+.6*k,-3.0+.4*k,3.8),(.2,2.4,4.6),32,-3+3*k)
@shot(sg(115),'ledge','storm2',[('whisper',.2)])
def _(u,d,k,t):                                                   # failsafe
    _RAIN(t); TWO(t,op=.45*talk(t,16),lk=dict(aR=(74,-20),aL=(70,-30),lean=8,head=(8,6)),zk=dict(lean=8,head=(2,-8))); LCK(t,'04:11:5%d'%(9-int(t)%10),'r',.36,1.0); light((1,.10,.06),(1.0,-1.0,5.4),120); cam_((1.0-1.0*k,-3.8+.4*k,3.5),(.2,2.5,4.3),30,3-3*k)
@shot(sg(116),'core','alarm',[('clang',.3),('zap',1.0),('riser',.6)])
def _(u,d,k,t):                                                   # her father's hand on the switch
    CRYSTAL(t,n=30); z=ss((u-.4)/.3); put(fath,(-2.2,5.4,.5),34,1.12,aL=(L(40,96,z),-6),aR=(20,20),head=(0,-8),lean=6); held('stopw',fath,left=True,rot=(90,0,0),scale=1.2); swh.rotation_euler.y=t*6; put(lyra,(2.2,5.8,.5),-20,1,wide=1.35,mouth='flat',op=.5,aR=(60,60),aL=(60,60),lean=-10,head=(-6,0)); p=hand(fath,True); [ARC('r',tuple(p),(2.2,5.2,4.2),t,.8) for _ in range(3)] if u>.9 else None; HOLO('99:00:00' if u<1.2 else spin(t),'g' if u<1.2 else 'r',(2.2,4.4,7.4),.42); light((1,.10,.05),(0,2.0,7.6),190); cam_((-1.0+1.4*k,-2.4+.4*k,3.4),(0,5.6,5.2),26,-4+5*k,.02)
@shot('and i die when','ledge','storm2',[('heart',.2),('heart',.9),('heart',1.6)])
def _(u,d,k,t):                                                   # says it flat
    _RAIN(t); put(lyra,(0,2.4,0),-6,1,wide=1.05,mouth='flat',op=.5*talk(t,17),aR=(16,14),aL=(16,14),head=(L(6,-3,k),4*math.sin(t*1.5)),lean=4); light((1,.10,.06),(-1.6,-.8,5),260*(.6+.4*math.sin(t*7))); cam_((.5-.4*k,-2.7+.4*k,4.0),(0,2.4,4.5),33,2-2*k)
@shot(sg(117),'ledge','storm2',[('hush',.2),('stamp',1.9)])
def _(u,d,k,t):                                                   # four, not ninety-nine
    _RAIN(t); j=t>sg(118)-.05; f=t-sg(118); TWO(t,op=.6*talk(t),lk=dict(aR=(84,24),aL=(20,20),lean=6,head=(-2,8))); HOLO('04:11:48','r',(1.0,1.0,6.4),.44) if not j else HOLO('99:00:00','g',(1.0,1.0,6.4-4*max(0,f-.2)**2),.44*(1-.6*ss((f-.2)/.6))); ARC('r',(-.2,.8,6.8),(2.2,.8,6.0),t,.6) if j else None; light((1,.10,.06),(1.0,-1.2,6),120); cam_((-1.2+1.2*k,-4.4+.4*k,3.4),(.2,2.6,4.7),29,-3+3*k)
@shot(sg(119),'ledge','storm2',[('heart',.1),('heart',.6)])
def _(u,d,k,t):                                                   # throat tightens
    _RAIN(t); put(noah,(0,2.4,0),14,mouth='grit',aR=(L(20,100,ss(u/.3)),L(16,-40,ss(u/.3))),aL=(20,16),head=(4,-6),lean=5); light((1,.10,.06),(1.6,-.8,5),240); cam_((-.4+.3*k,-2.5+.2*k,4.0),(0,2.4,4.6),35,-2)
@shot(sg(120),'ledge','storm2',[('honk',.1)])
def _(u,d,k,t):                                                   # he points back up at the bridge
    _RAIN(t); o=talk(t); z=ss((u-.5)/.25); TWO(t,mz='grit' if o>.3 else '',zk=dict(aR=(L(60,140,z),L(30,30,z)),aL=(50+10*o,40),lean=8+4*o,head=(-8*z,-8+6*math.sin(t*5))),lk=dict(head=(8,14),aR=(18,14))); GL(240); cam_((1.4-1.6*k,-4.4+.4*k,3.3),(-.1,2.6,4.4),28,4-5*k,.015)
@shot('knowing your failsafe would','over','neon',[('laser',.2),('zap',.7)])
def _(u,d,k,t):                                                   # flash: her swing, red leaking from her wrist
    rain(t); z=ss((u-.15)/.12); put(lyra,(0,3,0),L(-30,20,z),1,mouth='flat',op=.4,aR=(L(120,92,z),L(-30,40,z)),aL=(20,30),tw=L(20,-24,z),lean=L(-4,10,z)); p=hand(lyra); CRACKLE('r',tuple(p),t,.9,6); raysat((p.x,4,p.z),max(0,u-.2),t,.16); light((1,.25,.10),(p.x,p.y-3,p.z+1),240); cam_((-.9+1.0*k,-3.8,3.0),(.1,2.8,4.2),28,-5+7*k,.05)
@shot(sg(121),'over','neon',[('boom',.7),('heart',.9)])
def _(u,d,k,t):                                                   # flash: one white boot onto the bridge; the red clock wakes
    f=u-.7; rain(t); wet(t); put(lyra,(0,6-1.4*ss(u/.9),0),0,1,**walk(t,1.1,22)); [show('wave%d'%i,(0,4.2,.08),(90,0,0),.3+5*max(0,f-.15*i)) for i in range(3)] if f>0 else None; HOLO('04:12:00','r',(0,3.4,6.6),.55*ss(f/.2)+.001) if f>0 else None; light((1,.08,.05),(0,2,4),900*hit(f,1,1.2)); cam_((1.4-1.2*k,-3.2,L(.8,2.4,k)),(0,5,L(1.6,4.6,k)),27,-6+6*k,hit(f,.08))
@shot('she said softly giving','ledge','storm2',[('shimmer',1.2)])
def _(u,d,k,t):                                                   # tired, stubborn smile
    _RAIN(t); z=ss((u-.9)/.4); put(lyra,(0,2.4,0),L(-14,-2,k),1,wide=L(.9,1.0,z),mouth='grin' if z>.4 else 'flat',op=.12*z,aR=(16,14),aL=(16,14),head=(L(8,-3,z),L(10,-2,z)+3*math.sin(t*2)),lean=3,side=3*math.sin(t*1.4)); GL(340,1.2); cam_((-.6+.5*k,-2.8+.4*k,4.0),(0,2.4,4.5),33,-2+2*k)
@shot(sg(122),'bridge','heaven',[('hush',0),('clang',.8)])
def _(u,d,k,t):                                                   # a girl behind glass
    show('clouds',(0,0,-5)); show('bar0',(0,2.2,0)); put(lyra,(0,3.2,0),0,1,aR=(L(20,86,ss((u-.3)/.4)),14),aL=(L(20,86,ss((u-.5)/.4)),14),head=(8,8*math.sin(t*1.5)),lean=5); cam_((1.4-1.6*k,-4.4+.4*k,3.2),(0,3,4.2),28,3-3*k)
@shot('watching my father steal','core','starry',[('glug',.3),('laugh',.8),('glug',1.1)])
def _(u,d,k,t):                                                   # he conducts the stolen lifetimes like an orchestra
    CRYSTAL(t,n=0); digits(lambda i,a,b:(lambda q:((L(-14+28*b,0,q)+math.sin(q*9+i),12-5*(1-q),L(-1,9,q)),.7,0))((t*.6+a)%1),150); put(fath,(0,5,.5),180,1.12,aR=(130+26*math.sin(t*4),30),aL=(130-26*math.sin(t*4),30),head=(-16,10*math.sin(t*2)),lean=-6); put(lyra,(-4.4,2.4,0),160,1,aR=(20,16),aL=(20,16),head=(4,-10)); light((1,.7,.28),(0,7,6),800); cam_((1.8-1.6*k,-6.4,2.2),(0,10,6.0),24,-4+4*k)
@shot(sg(123),'ledge','storm2',[('tick',.3),('tick',.9),('tick',1.5)])
def _(u,d,k,t):                                                   # last four hours
    _RAIN(t); TWO(t,op=.55*talk(t,18),lk=dict(aR=(78,0),head=(L(10,-4,k),6),lean=6)); LCK(t,'04:11:2%d'%(9-int(u*2)%10),'r',.38,1.0); light((1,.14,.08),(1.0,-1.2,5.6),120); cam_((-1.1+1.1*k,-3.8+.4*k,3.5),(.3,2.5,4.3),30,-3+3*k)
@shot('spending them breaking the','ledge','storm2',[('stamp',.5),('boom',.6)])
def _(u,d,k,t):                                                   # fist closes round the red light
    _RAIN(t); z=ss((u-.45)/.12); put(lyra,(0,2.4,0),6,1,wide=.95,mouth='flat',op=.7*talk(t),aR=(L(70,104,z),L(20,-10,z)),aL=(20,20),lean=8+4*z,head=(-5,3)); p=hand(lyra); CRACKLE('g',tuple(p),t,.7,int(5*z)); light((1,.7,.25),(p.x+.4,p.y-2,p.z+1),180+420*z); cam_((.8-.8*k,-3.2+.4*k,3.6),(0,2.3,4.4),31,4-5*k,hit(u-.5,.08))
@shot(sg(124),'ledge','storm2',[('clang',.3),('heart',.4)])
def _(u,d,k,t):                                                   # something clicks
    _RAIN(t); f=u-.3; put(noah,(0,2.4,0),10,mouth='grit' if f>0 else '',aR=(L(20,56,ss(f/.2)),20),aL=(L(20,56,ss(f/.2)),20),head=(L(14,-6,ss(f/.15)),-4),lean=L(8,2,ss(f/.15))); show('wave0',(0,1.8,3.4),(0,0,0),.2+3*max(0,f)) if f>0 else None; ZAP(t,.8,5,260); cam_((-.6+.5*k,-3.2+.5*k,3.4),(0,2.4,4.2),32,-3+3*k,hit(f,.05))
@shot(sg(125),'ledge','storm2',[('swish',.4),('thunder',1.6)])
def _(u,d,k,t):                                                   # cap tug, chin up
    _RAIN(t); z=ss((u-.3)/.25)*(1-ss((u-1.3)/.3)); amb('storm2',1+2.0*hit(u-1.6,1,4)); put(noah,(0,2.4,0),L(16,-8,k),mouth='',aR=(L(20,150,z),L(16,-16,z)),aL=(20,20),head=(L(4,-26,ss((u-1.2)/.5)),4*math.sin(t*2)),lean=-3); light((.5,.7,1),(-1.6,-.6,6),300); cam_((.8-.8*k,-3.2+.3*k,3.0),(0,2.4,4.6),31,3-3*k)
@shot('toward the golden spire','vista','storm2',[('thunder',.4),('choir',.3)])
def _(u,d,k,t):                                                   # the Spire, lightning behind it
    b=hit(u-.4,1,3)+hit(u-1.0,1,5); amb('storm2',1+2.2*b); rain(t,(0,14,0),30,16,24); put(noah,(-1.6,1.4,0),180,aR=(16,16),aL=(16,16),head=(-20,0)); put(lyra,(1.4,1.4,0),180,1,aR=(16,16),aL=(16,16),head=(-20,0)); [ARC('w',(9+x,110,96),(9+x*2.4,116,46),0,1,6) for x in(-6,5)] if b>.35 else None; light((1,.68,.3),(9,96,60),30000); cam_((-1.4+1.6*k,-6.6,1.8),(8,80,L(22,42,ss(k))),22,-5+5*k)
@shot(sg(126),'ledge','storm2',[('zap',.9),('zap',1.6)])
def _(u,d,k,t):                                                   # stop talking about dying
    _RAIN(t); z=ss((u-1.2)/.3); TWO(t,mz='grit' if talk(t)>.35 else '',zk=dict(aL=(L(40,134,z),L(20,4,z)),aR=(40,30),lean=8,head=(-6,-8)),lk=dict(head=(0,8+4*math.sin(t*2)),wide=1.0) if False else dict(head=(0,8))); ZAP(t,.8+.6*z,4+int(4*z),220+200*z); GL(220); cam_((1.2-1.3*k,-4.4+.5*k,3.0),(-.1,2.6,4.4),29,4-5*k,.02*z)
@shot(sg(127),'ledge','storm2',[('stamp',.2),('boom',.9),('choir',1.0)])
def _(u,d,k,t):                                                   # shoulder to shoulder, both wrists lit
    f=u-.9; z=ss((f+.2)/.2); _RAIN(t); put(noah,(-1.15,2.6,0),10,mouth='grit',aL=(L(30,128,z),L(20,0,z)),aR=(30,30),lean=4,head=(-8,2),lR=10,lL=-10); put(lyra,(1.25,2.6,0),-10,1,wide=1,mouth='flat',op=.2,aR=(L(30,128,z),L(20,0,z)),aL=(30,30),lean=4,head=(-8,-2),lR=10,lL=-10); p,q=WR(-1.7),hand(lyra); CRACKLE('c',tuple(p),t,.9,6); CRACKLE('g',tuple(q),t,.8,5); [ARC('w',tuple(p),tuple(q),t,.8) for _ in range(2)] if z>.8 else None; light((.6,.8,1),(0,-1,6.4),200+700*z); cam_((-.9+.9*k,-4.8+.6*k,1.8),(0,2.6,4.6),28,-4+4*k,hit(f,.10))
@shot(sg(128),'lower','neon',[('beep',.5),('beep',1.4),('beep',2.3)])
def _(u,d,k,t):                                                   # three checkpoints: barrier, barrier, barrier
    rain(t); j=min(2,int(u/1.4)); f=u-1.4*j; [show(n,(0,y,0),(0,0,0),1) for n,y in(('bar0',8),('bar1',16))]; put(stu[1],(-1.0,5.6,0),180,1,aR=(150,20),aL=(150,20)); put(eg[0],(3.2,6,0),-60,1.04,aR=(92,0),aL=(20,20)); put(eg[1],(-3.8,7,0),50,1.04,aL=(92,0),aR=(20,20)); show('wave0',(-1.0,5.6,.4+4.6*((u*.8)%1)),(0,0,0),1.4); HOLO(['CHECK 1','CHECK 2','CHECK 3'][j],'r' if f<.7 else 'g',(0,5,7.6),.8); light((1,.1,.06) if f<.7 else (1,.66,.2),(0,3,7),600); cam_((-2.2+2.4*k,-5.6,3.0),(0,8,4.8),25,-4+5*k)
@shot('and a biometric pass','void','void',[('beep',.2),('buzz',.8)])
def _(u,d,k,t):                                                   # palm scanner says no
    put(stu[2],(-.8,3,0),14,1,wide=1.2,mouth='flat',op=.4,aL=(96,-8),aR=(20,20),head=(4,-6)); [show('wave%d'%i,(.2,1.2,3.9),(0,0,0),.5+.35*i+.1*math.sin(t*8)) for i in range(3)]; HOLO('DENIED' if u>.75 else 'SCAN','r' if u>.75 else 'c',(.6,.8,6.0),.5); light((1,.06,.04) if u>.75 else (.1,.6,1),(.6,-1,5),420); cam_((.8-.8*k,-4.0,3.4),(0,2.4,4.3),29,3-3*k)
@shot(sg(129),'lower','neon',[('steps',0),('steps',.8)])
def _(u,d,k,t):                                                   # sprint through the alley
    rain(t); wet(t); y=14-6.2*u; [put(c,(x,y+dy,0),0,1,**(dict(mouth='grit') if c is noah else dict(mouth='flat',op=.3)),**run(t+i*.15,head=(-4,16*math.sin(t*3+i)))) for i,(c,x,dy) in enumerate(((noah,-1.1,0),(lyra,1.3,.8)))]; BEAM(2,(5,y+10,12),(4*math.sin(t*2),y+4,0),1.8); light((1,.1,.5),(3,y-3,5),420); light((.1,.6,1),(-3,y-3,4),420,True); cam_((1.8-1.8*k,y-7.0,1.4),(0,y,4.0),25,-6+7*k,.05)
@shot('behind the old power','lower','storm2',[('clank',.2),('hush',.3)])
def _(u,d,k,t):                                                   # rusted freight doors
    rain(t,(0,2,0),14,6); show('gdoors',(0,8,0)); [put(c,(x,4.2,0),180,1,aR=(a,8),aL=(20,20),head=(-6,8*math.sin(t*3+x)),lean=2) for c,x,a in((noah,-1.2,20),(lyra,1.3,L(20,90,ss(u/.5))))]; light((1,.25,.12),(0,5.6,5),360); cam_((-1.8+1.8*k,-3.6+.6*k,2.4),(0,8,4.6),25,-4+4*k)
@shot('and blew the lock','lower','storm2',[('zap',.3),('boom',.75),('clang',.8),('smash',.8)])
def _(u,d,k,t):                                                   # one arc
    f=u-.75; z=ss((f+.4)/.2); rain(t,(0,2,0),14,6); show('gdoors',(0,8,0)); GDL[0].location.x=0; [setattr(e.location,'x',sx*3.4*ss((f-.1)/.5)) for e,sx in zip(GDL,(-1,1))]; put(noah,(-1.2,3.6,0),180,mouth='grit',aL=(L(40,96,z),L(20,0,z)),aR=(40,40),lean=6-12*hit(f,1,4),lR=14,lL=-14); p=WR(); [ARC('c',tuple(p),(0,7.3,3.7),t,1.5) for _ in range(4)] if -.25<f<.35 else None; ZAP(t,1,5,300); bO.set(f if f>0 else None,(0,7,3.7),.8,False,False); B_['spark'].set(f,(0,7,3.7),7,9); put(lyra,(2.0,3.8,0),170,1,aR=(130*ss(f/.1),-20),lean=-8*ss(f/.1)); light((.3,.75,1),(0,5.4,4.6),300+3000*hit(f,1,3)); cam_((1.8-1.7*k,-3.8+.6*k,2.4),(0,8,4.4),25,5-6*k,hit(f,.3))
@shot('with a single arc','lower','storm2',[('zap',.1),('steps',.4),('rumble',.6)])
def _(u,d,k,t):                                                   # blows on his wrist, they step in
    rain(t,(0,1,0),14,5); show('gdoors',(0,3.4,0)); [setattr(e.location,'x',sx*3.6) for e,sx in zip(GDL,(-1,1))]; put(noah,(-1.2,5.2,0),10,mouth='',aL=(L(96,30,ss((u-.9)/.4)),-22),aR=(20,20),head=(L(14,-4,ss((u-.9)/.4)),-4)); ZAP(t,.7,4,200); put(lyra,(1.3,5.4,0),-14,1,wide=.95,mouth='grin',op=.05,aR=(76,-46),aL=(76,-46),head=(0,10*math.sin(t*2))); light((1,.6,.25),(1.6,1.6,6),300); cam_((-.9+.8*k,-3.6+.3*k,3.2),(0,5,4.0),27,3-3*k)
@shot(sg(130),'vista','storm2',[('riser',0),('rumble',.1),('wind',.3)])
def _(u,d,k,t):                                                   # platform shoots up through the storm
    z=L(2,34,k*k); rain(t*1.6,(0,6,z-6),26,14,18); show('plat',(0,5,z)); [put(c,(x,4.4,z),180 if c is lyra else 170,1,aR=(40,40),aL=(40,40),lean=6,head=(-20,0),lR=14,lL=-14,drop=.12) for c,x in((noah,-1.4),(lyra,1.4))]; light((1,.6,.3),(0,1.6,z+5),500); cam_((2.6-2.4*k,-6.6,z+L(4,-1.4,k)),(0,6,z+L(1.0,3.6,k)),24,-7+8*k,.05)
@shot('through the clouds the','upper','heaven',[('whoosh',.3),('choir',.7),('hush',.6)])
def _(u,d,k,t):                                                   # bursts out of the cloud tops into gold
    q=eo((u-.2)/1.2); z=L(-9,3,q); show('clouds'); smoke(u-.25,(0,2,-1),2.4); show('plat',(0,2,z)); [put(c,(x,1.4,z),180,1,aR=(L(60,120,q),30),aL=(L(60,30,q),30),lean=-4,head=(-12,8*math.sin(t*2+x))) for c,x in((noah,-1.4),(lyra,1.4))]; skyclock('sky0',(-15,58,30),t); skyclock('sky1',(17,48,22),t,1,-15); light((1,.75,.42),(0,-2,8),620*q); cam_((3.2-2.6*k,-8.4,L(4.6,5.4,k)),(0,26,L(4,12,q)),23,-5+5*k,.03*(1-q))
@shot(sg(131),'upper','heaven',[('choir',0),('shimmer',.8),('shimmer',2.0)])
def _(u,d,k,t):                                                   # the palace
    show('clouds'); skyclock('sky0',(-17,62,34),t); skyclock('sky1',(19,50,26),t,1,-15); skyclock('sky2',(-4,44,13),t); cam_((L(-9,7,ss(k)),L(-6,6,k),L(6,13,k)),(1,56,L(18,26,k)),22,L(6,-5,k))
@shot('like a palace made','upper','heaven',[('shimmer',.3)])
def _(u,d,k,t):                                                   # faces lit gold, mouths open
    show('clouds',(0,0,-4)); show('plat',(0,3,0)); put(noah,(-1.4,2.6,0),16,mouth='',aR=(20,20),aL=(L(20,84,ss(u/.6)),20),head=(-12,14*math.sin(t*1.3)),lean=-3); put(lyra,(1.4,2.6,0),-12,1,wide=.95,aR=(20,20),aL=(20,20),head=(-2,-8+6*math.sin(t*1.5))); light((1,.75,.42),(-2,-2.4,7),520); cam_((1.0-1.0*k,-4.4+.4*k,3.0),(0,2.6,4.4),28,3-3*k)
@shot(sg(132),'upper','heaven',[('wind',0),('shimmer',.6)])
def _(u,d,k,t):                                                   # platforms glide past
    show('clouds'); show('plat',(L(-7,2,k),22,6+.6*math.sin(t)),(0,0,0),.7); skyclock('sky0',(-17,62,30),t); cam_((L(-12,-6,k),6+4*k,L(7,10,k)),(0,38,L(10,12,k)),24,-6+6*k)
@shot(sg(133),'upper','heaven',[('tick',.2),('tick',.8),('tick',1.4),('tick',2.0),('drone',0)])
def _(u,d,k,t):                                                   # sun-sized clocks running backwards
    show('clouds'); skyclock('sky0',(0,44,20),t*2,1.6); skyclock('sky1',(-20,60,30),t,1.2,14); skyclock('sky2',(18,52,12),t,1.2,-14); light((1,.7,.3),(0,34,20),9000); cam_((-3+5*k,L(-2,8,k),L(5,11,k)),(0,44,L(15,19,k)),24,-5+6*k)
@shot(sg(134),'upper','heaven',[('ping',.6)])
def _(u,d,k,t):                                                   # she points out the white tower
    show('clouds',(0,0,-4)); show('plat',(0,3,0)); z=ss((u-.2)/.35); put(lyra,(1.0,1.8,0),150,1,aR=(20,20),aL=(L(20,118,z),L(20,10,z)),head=(-10,0),lean=-2); put(noah,(-1.6,1.8,0),176,aR=(20,20),aL=(20,20),head=(-14,-6)); light((1,.75,.42),(0,-2,8),420); cam_((-1.6+1.6*k,-5.4+.4*k,3.4),(1,24,L(7,13,k)),24,-3+3*k)
@shot(sg(135),'upper','heaven',[('tick',.4),('heart',.8),('tick',1.4),('heart',1.8)])
def _(u,d,k,t):                                                   # checks the wrist: red under gold
    show('clouds',(0,0,-4)); show('plat',(0,3,0)); q=ss((u-.8)/.4); put(lyra,(0,2.6,0),-8,1,wide=1.1,aR=(80,4),aL=(20,20),head=(14,8),lean=5); p=hand(lyra); HOLO('99:00:00','g',(p.x+.2,p.y-.2,p.z+1.0+.8*q),.42*(1-.35*q)); HOLO('01:48:%02d'%(59-int(u*2)%60) if u>2.6 else '01:48:00','r',(p.x+.2,p.y-.5,p.z+1.0),.46*q+.001); light((1,.15,.08),(p.x+.6,p.y-2.4,p.z+1),90*q+10); cam_((.9-1.0*k,-3.6+.4*k,3.8),(-.1,2.4,4.6),30,4-4*k)
@shot(sg(136),'core','starry',[('choir',.1),('shimmer',.8)])
def _(u,d,k,t):                                                   # the core crystal
    show('stars'); CRYSTAL(t,n=170); light((.7,.85,1),(0,7,8),1600); cam_((3.4-3.8*k,L(-9,0,k),L(2.0,5.4,k)),(0,12,L(6,8.6,k)),L(22,26,k),-7+8*k)
@shot(sg(137),'upper','heaven',[('hush',0)])
def _(u,d,k,t):                                                   # sounds easy
    show('clouds',(0,0,-4)); show('plat',(0,3,0)); put(noah,(0,2.6,0),10,mouth='',aR=(L(20,56,ss(u/.3)),L(20,56,ss(u/.3))),aL=(L(20,56,ss(u/.3)),L(20,56,ss(u/.3))),head=(-3,-6+8*math.sin(t*4)),lean=-4); light((1,.75,.42),(2,-2,7),300); cam_((-.6+.5*k,-3.4,3.7),(0,2.6,4.3),31,-2)
@shot(sg(138),'upper','heaven',[('steps',.1),('ping',.6),('smash',1.0),('whoosh',1.5)])
def _(u,d,k,t):                                                   # acts it out: walk, touch, break, leave
    show('clouds',(0,0,-4)); show('plat',(0,3,0)); j=sum(t>x for x in(at('touch the crystal break'),at('break it and'),at('and leave')-.05)); f=u; put(noah,(-.6,2.6,0),[6,6,6,50][j],mouth='grit' if talk(t)>.4 else '',**[walk(t,2.2,30),dict(aR=(94,-4),aL=(20,20),lean=8),dict(aR=(L(150,70,pulse(t,18)),-10),aL=(L(150,70,pulse(t,18)),-10),lean=14),dict(aR=(98,L(-10,60,ss(math.sin(t*9)))),aL=(20,20),lean=-4)][j],head=(-4,6)); put(lyra,(2.4,3.4,0),-34,1,wide=.9,aR=(76,-46),aL=(76,-46),head=(4,10)); light((1,.75,.42),(2,-2,7),320); cam_((.9-1.0*k,-4.8+.4*k,3.2),(.3,2.8,4.1),28,3-4*k)
@shot(sg(139),'bridge','heaven',[('stamp',.2),('stamp',.5),('clang',.9)])
def _(u,d,k,t):                                                   # twelve elite guards
    show('clouds',(0,0,-5)); [put(eg[i],((i-2.5)*2.1,8+(i%2)*2.2,0),0,1.05,aR=(20,8),aL=(L(20,86,ss((u-.6-.05*i)/.2)),L(8,-10,ss((u-.6-.05*i)/.2))),lR=4,lL=-4,head=(0,3*math.sin(t*2+i))) for i in range(6)]; vdoor((0,18,0),0); light((1,.7,.3),(0,2,9),220); cam_((-2.4+2.6*k,-3.6+.5*k,L(2.0,3.6,k)),(0,9,4.8),25,-4+4*k)
@shot(sg(140),'bridge','heaven',[('ping',.5),('shimmer',1.4)])
def _(u,d,k,t):                                                   # seventy-plus on every wrist
    show('clouds',(0,0,-5)); X=L(-3.0,3.0,ss(k)); [(put(eg[i],((i-1)*2.6,5,0),-(i-1)*5,1.05,aL=(92,-10),aR=(20,8),head=(0,0)),(lambda p:HOLO('7%d:00:00'%(2+3*i),'g',(p.x-.1,p.y-1.0,p.z+1.6),.36))(hand(eg[i],True))) for i in range(3)]; light((1,.7,.3),(X,0,8),130); cam_((X-.4,-1.2,3.8),(X,5,4.6),28,-4+8*k)
@shot('which means their shields','bridge','heaven',[('zap',.3),('clang',.5),('riser',.9)])
def _(u,d,k,t):                                                   # shield shatters, instantly back
    show('clouds',(0,0,-5)); q=(u*.9)%1; put(eg[0],(0,4.4,0),0,1.08,aL=(88,-8),aR=(60,30),lean=6,lR=16,lL=-16); eg[0].shl.scale=(back(min(1,max(0,(q-.35)/.2))) if q>.35 else max(.001,1-q*8),)*3; B_['gob'].set(u%1.11-.02,(1.2,2.6,4.2),6,6); light((1,.7,.25),(.8,-.6,6),130); cam_((1.4-1.4*k,-3.0,3.2),(.3,4,4.2),29,5-5*k,.02)

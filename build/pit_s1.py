@shot(0,'street','night',[('shimmer',.1),('hush',1.4)])
def _(u,d,k,t):                                                   # the fused crown spins down and goes dark
    z=1-ss((u-.7)/1.1); show('stars',(0,0,0)); show('fullcrown',(0,3.4,8.6-2.6*ss((u-.9)/1.0)),(12+26*(1-z),0,u*(60+260*z)),.75); [put(c,(x,3,0),-x*8,1,**(dict(mouth='grit') if c is noah and z>.5 else {}),aR=(0,158*z+16) if x>0 else (18,18),aL=(0,158*z+16) if x<0 else (18,18),head=(-14*z+4,10*math.sin(t*2+x)),lean=-3+6*(1-z)+2*math.sin(t*3),drop=.14*(1-z)*abs(math.sin(t*4))) for c,x in((noah,-1.5),(rina,1.5))]; light((1,.88,.62),(0,1.4,9),1500*z+60); B_['dust'].set((t*.7)%1.3,(0,3.4,8),1.6,2*(1-z),life=1.3); cam_((1.5-1.4*k,-7.0+.7*k,1.5),(0,3.4,5.4),26,-6+5*k)
@shot('stopped glowing','street','night',[('steps',0),('thud',.75),('honk',.9)])
def _(u,d,k,t):                                                   # group tackle: war's over!
    z=ss(u/.75); q=hit(u-.75,1,4); [put(c,(L(X,x,z),L(Y,y,z),.5*abs(math.sin(t*8+i))*z),L(-X*14,r,z),1,mouth='grin',op=.8,**mix(run(t+i*.2),dict(aR=(120+30*math.sin(t*9+i),-10),aL=(120-30*math.sin(t*9+i),-10),lean=10,head=(-8,10*math.sin(t*6+i))),z)) for i,(c,X,Y,x,y,r) in enumerate(((toby,-7,2,-2.0,2.4,40),(kade,7,2,2.1,2.4,-40),(maya,6,9,1.2,4.6,-14)))]; put(noah,(0,2.4,.35*q),6*math.sin(t*6),1,aR=(60,60),aL=(60,60),lean=-6+8*q,head=(-10,12*math.sin(t*5))); light((1,.8,.55),(1.6,-1,7),420); show('stars',(0,0,0)); cam_((-1.2+1.4*k,-6.4+.6*k,2.4),(0,2.6,4.2),27,4-5*k,.12*q)
@shot(sg(1),'chamber','void',[('riser',0),('boom','broke')])
def _(u,d,k,t):                                                   # flashback: the blast goes up
    f=t-at('broke the High'); z=ss(f/.15); [put(c,(x,4,0),-x*4,.96,**(dict(mouth='grit') if c is noah else {}),aR=(0,150),aL=(0,150),head=(-14,0),lean=-4+3*math.sin(t*16)) for c,x in((noah,-1.9),(rina,1.9))]; show('fullcrown',(0,4.6,8.8),(12,0,t*300),.8); show('shock',(0,5,0),(0,0,90*t),(1.5*z+.001,)*2+(1,)); bO.set(f if f>0 else None,(0,4.4,.5),1.2,True); light((1,.92,.72),(0,1.6,8),500+1800*z); cam_((-1.8+1.6*k,-9,1.0),(0,5,L(5,8.5,z)),23,6-6*k,.02+.2*hit(f,1,2))
@shot('obsidian ring we','street','burn',[('smash',.1),('glass',.2),('thunder',.3)])
def _(u,d,k,t):                                                   # the sky ring breaks
    f=u-.1; RING(t,(0,56,40),-20,1.6*max(.001,1-ss(f/.4)*.999),False,10); B_['obs'].set(f,(0,44,32),16,9,(34,6,10),life=2.6); show('shock',(0,54,-2),(0,0,60*t),(2.4*(1-ss(f/1.4))+.001,)*2+(1,)); bW.set(f if f>0 else None,(0,48,36),5,False); light((1,.92,.75),(0,26,22),7000*math.exp(-max(0,f)*1.4)); [put(stu[i],(x,y,0),180,1,aR=(150,20),aL=(150,20),drop=-.4*abs(math.sin(t*8+i)),head=(-22,0)) for i,x,y in((1,-2.4,5),(2,1.6,4),(4,4.6,8))]; cam_((1.4-1.2*k,-7.6,1.1),(0,20,12.4),22,-5+5*k,hit(f,.4))
@shot(sg(2),'pit','pit',[('chain',.1),('clang',.7),('smash','lock on')])
def _(u,d,k,t):                                                   # the lock: chains over the abyss tear apart
    f=t-at('lock on'); q=max(0,f); ocean(t); S_=((-13,10,9),(13,10,8)),((-13,16,4),(13,14,11)),((-12,12,14),(12,17,3)); [(chains(n_,a if f<0 else Vector(a).lerp(Vector(b),-.05),(b if f<0 else Vector(a).lerp(Vector(b),.45)-Vector((0,0,1+9*q*q))),.4+.5*abs(math.sin(t*22+i))*(f>-.5))) for i,(n_,(a,b)) in enumerate(zip(('chA','chB','chC'),S_))]; show('fullcrown',(0,13.5,7.5+.0-8*q*q),(70,0,40*t),.9); bO.set(f if f>0 else None,(0,12,8),1.4,False); B_['link'].set(f,(0,12,8),9,10,(12,2,4)); light((.55,.3,1),(0,8,3),2600); light((1,.8,.4),(0,8,9),900+2400*hit(f,1,3),True); cam_((-2.4+2.2*k,-5,3.6),(0,13,7),24,-7+6*k,.3*hit(f,1,3)+.03)
@shot('whatever was sleeping','pit','pit',[('drone',0),('heart',.3),('heart',.9),('boom','woke up'),('roar','woke up')])
def _(u,d,k,t):                                                   # a crown breaks the surface; a thousand eyes open
    f=t-at('woke up'); z=ss((u-.2)/1.6); amb('pit',.4+.6*ss(f/.2)); ocean(t,k=1+z); FS((0,18,L(-21,-11,z)+.4*math.sin(t*2)),0,3.4,t,crown=ss(f/.25)*1.25+.02,head=(L(34,-6,ss((f+.3)/.4)),0),aR=(150,40),aL=(150,40)); light((.5,.25,1),(0,9,6),900+2600*ss(f/.2)); B_['goo'].set(f,(0,15,-2),9,12,(8,3,.2)); cam_((2.6-2.2*k,-4.5+1.6*k,1.6),(0,17,L(1,5.4,z)),26,6-6*k,.02+.14*hit(f,1,1.5))
@shot(sg(3),'front','day',[('spin',0),('ping',.35)])
def _(u,d,k,t):                                                   # thumb to chest, shadow does the same
    z=back(u/.25); a=dict(aR=(L(20,74,z),L(6,-52,z)),aL=(50,44),head=(-6,-8+8*math.sin(t*8)),lean=-5,tw=-8); put(noah,(-.3,1.4,0),8,**a); shade.put(1,(1.0,4.4,0),4,1.4,9,1,t,**a); cam_((.9-.5*k,-4.8+.4*k,2.8),(.1,1.6,4.3),29,-4)
@shot(sg(4),'chamber','void',[('boom',.3),('shimmer',.4)])
def _(u,d,k,t):                                                   # two giants meet, crowns lock
    f=u-.3; z=ss(u/.3); shade.put(1,(L(-7,-3.0,z),6,0),L(80,48,z),1.8,15,1.3,t,lean=18,aL=(100,-6),aR=(30,40)); G((L(7,3.0,z),6,0),L(-80,-48,z),1.7,t,1.35,lean=18,aR=(100,-6),aL=(30,40)); bO.set(f if f>0 else None,(.8,4.6,7),1.0,True,False); B_['gold'].set(f,(0,4.6,7),8,5); B_['silver'].set(f,(0,4.6,7),8,5); show('fullcrown',(0,5,L(16,12.6,ss(f/.3))),(8,0,300*t),.7*ss(f/.2)+.001); light((1,.9,.75),(0,3,7),900+3000*hit(f,1,3)); cam_((1.4-1.4*k,-9.8,1.8),(0,6,6.6),24,-5+6*k,hit(f,.4))
@shot('destroyed the High','chamber','void',[('crack',.1),('smash',.3),('thud',.6)])
def _(u,d,k,t):                                                   # masks burst, down they go
    for i,x in enumerate((0,-3.9,3.9)):
        h=max(0,u-.25-.1*i); z=ss((h-.1)/.25); HC(i,(x,6+abs(x)*.25,0),-x*3,1.15,t,mask=h<=0,halo=h<=0,drop=.9*z,lR=70*z,lL=-24*z,lean=22*z,head=(18*z,8*math.sin(t*4+i)),aR=(L(70,20,z),16),aL=(L(70,20,z),16))
        if h>0: [show('mh%d%d'%(i,s_),(x+(s_*2-1)*(.34+2.2*h),4.8-1.6*h,max(.18,5.6+2*h-9*h*h)),(-90*min(1,h*2),(s_*2-1)*160*min(1,h*1.4),0),1.2) for s_ in(0,1)]
    light((1,.9,.7),(0,1.6,8),900); cam_((-1.4+1.4*k,-5.4,2.4),(0,5.4,4.0),27,5-5*k,hit(u-.25,.2)+hit(u-.6,.14))
@shot('and brought my mom','front','day',[('steps',0),('thud',.6)])
def _(u,d,k,t):                                                   # running hug with Mom on the drive
    z=ss(u/.55); q=ss((u-.5)/.2); put(elena,(1.0,3.4,.2*abs(math.sin(t*7))*q),L(-30,-52,q),1,mouth='grin',op=.5,aR=(L(80,80,q),L(40,-30,q)),aL=(L(80,80,q),L(40,-30,q)),lean=8*q,head=(4,16*q+6*math.sin(t*5)),side=4*math.sin(t*7)*q); put(noah,(L(-6,-.9,z),L(.6,2.6,z),.2*abs(math.sin(t*7))*q),L(68,58,z),.98,**mix(run(t),dict(aR=(84,-24),aL=(84,-24),lean=12,head=(-2,-14),side=-4*math.sin(t*7)),q)); put(dad,(3.8,7,0),-24,1.06,mouth='grin',op=.6,aR=(150+12*math.sin(t*13),12),aL=(150-12*math.sin(t*13),12),drop=-.2*abs(math.sin(t*8))); cam_((-.6+1.2*k,-5.0+.5*k,2.8),(.1,3,4.1),27,-4+4*k)
@shot(sg(5),'home','morn',[('birds',0),('glug',.6),('laugh',1.0)])
def _(u,d,k,t):                                                   # breakfast in full swing
    table(t); p={0:dict(aR=(L(70,118,PULL(t*.5,0)),-30),aL=(66,-20)),1:dict(aR=(76+8*math.sin(t*14),-26),aL=(70,-20),head=(18,-6)),2:dict(aR=(110+20*math.sin(t*6),10),aL=(66,-10),head=(-10,14*math.sin(t*5))),3:dict(aR=(80,-16),aL=(60+14*math.sin(t*7),20)),4:dict(aR=(60+20*math.sin(t*5),40),aL=(74,-10),lean=-4),5:dict(aR=(90,-10),aL=(70+10*math.sin(t*6),20)),6:dict(aR=(80+20*math.sin(t*9),0),aL=(30,20))}
    [put(c,(x,y,0),r,.94,**({} if c is noah else dict(mouth='grin',op=.5*pulse(t+i,11))),**{**dict(head=(4,12*math.sin(t*2.3+i)),lean=4+3*math.sin(t*3+i)),**p[i]}) for i,(c,x,y,r) in enumerate(FAM)]; light((1,.84,.58),(1,-2,8),420); cam_((-2.4+2.6*k,-9.2+.8*k,L(5.4,3.6,k)),(.4,3,3.7),27,5-6*k)
@shot('when the ground began','home','morn',[('rumble',0),('glass',.5)])
def _(u,d,k,t):                                                   # the glass walks across the table
    j=.05+.12*k; table(t,j); show('juice',(3.3+.3*k,.2,3.16+j*abs(math.sin(t*31))),(7*j*8*math.sin(t*29),7*j*8*math.sin(t*23),0),1.15); [show('wave%d'%i,(3.3+.3*k,.2,3.96),(90,0,0),.05+.26*((u*2.2+i*.33)%1)) for i in range(3)]; put(toby,(3.6,3.4,0),-4,.94,wide=1+.4*k,mouth='flat',op=.4*k,aR=(100,-20),aL=(70,-20),head=(16,6*math.sin(t*12)),lean=8); show('toast1',(2.9,1.9,4.5),(70,0,20),1); light((1,.84,.58),(4.6,-2,6),160); cam_((2.0+.8*k,-3.0+.5*k,3.9),(3.4,1.4,3.9),33,-6+8*k,.02+.06*k)
@shot(sg(6),'home','morn',[('heart',.1),('heart',.75),('rumble',.8)])
def _(u,d,k,t):                                                   # Noah drops down, palm to the boards
    z=ss(u/.3); b=hit((u-.1)%.65,1,6); put(noah,(-1.6,1.6,0),L(26,34,z),mouth='grit' if z>.5 else '',drop=.9*z,lR=70*z,lL=-30*z,lean=30*z,aR=(L(20,62,z),0),aL=(40,30),head=(L(0,14,z),16*z+4*math.sin(t*6))); [show('wave%d'%i,(-.9,.2,.07),(90,0,0),.3+4*((u/.65+i*.5)%1)) for i in range(2)]; put(rina,(1.6,3.6,0),-24,.96,wide=1.25,aR=(50,40),aL=(50,40),lean=-6,head=(18,-8)); light((.6,.35,1),(-.9,-.6,.8),300*b); cam_((.8-.6*k,-4.4+.4*k,1.6),(-.8,1.6,2.6),28,-6+5*k,.10*b)
@shot('like a heartbeat','home','morn',[('heart',.1),('heart',.75),('heart',1.4),('crack',1.0)])
def _(u,d,k,t):                                                   # boards jump with each beat; a violet seam opens
    b=hit((u-.1)%.65,1,6); [show('wave%d'%i,(.4,.6,.08),(90,0,0),.4+6*((u/.65+i*.33)%1)) for i in range(3)]; show('goo',(.4,.6,.0),(0,0,20*t),.15+.5*k+.12*b); bubbles(t,(.4,.6,0),.3+.4*k,.25); [put(c,(x,y,.30*b),r,.96,**({} if c is noah else dict(wide=1.3,mouth='flat',op=.4)),aR=(50+20*b,44),aL=(50+20*b,44),lean=-5,head=(26,-r*.4),lR=14,lL=-14) for c,x,y,r in((noah,-2.6,3.0,40),(rina,-.2,4.4,0),(kade,2.6,3.6,-34))]; light((.5,.25,1),(.4,.4,1.2),500*b+200*k); cam_((1.0-1.2*k,-3.6+.4*k,L(1.2,2.6,k)),(.2,2.2,1.9),28,5-7*k,.10*b)
@shot(sg(7),'home','morn',[('boing',.1),('splash','orange'),('glug','orange')])
def _(u,d,k,t):                                                   # toast slips, tumbles, plop
    f=t-at('into his orange'); q=ss((f+.75)/.75); table(t,.05); z=ss((f+.9)/.2); put(toby,(3.4,3.0,0),-2,.96,wide=1+.4*z,mouth='flat',op=.9*z,aR=(L(112,96,z),L(-20,20+30*z,z)),aL=(L(112,96,z),L(-20,20+30*z,z)),lean=8-10*z,head=(L(-4,18,z),4*math.sin(t*18))); 
    if f<.05: show('toast1',(L(3.4,4.35,q),L(1.5,.5,q),L(5.0,4.3,q)+.9*math.sin(3.14*q)),(L(70,20,q)+300*q,40*q,0),1.1)
    else: show('toast1',(4.37,.5,4.16+.05*math.sin(t*9)),(72,14*math.sin(t*4),0),.72)
    show('juice',(4.35,.5,3.16),(0,0,0),1.25); B_['juice'].set(f,(4.35,.5,4.4),3.6,10); light((1,.84,.58),(4.4,-2.4,6),200); cam_((2.6+.8*k,-3.4+.5*k,4.2),(3.4,1.6,4.2),32,-5+5*k,hit(f,.08))
@shot(sg(8),'home','morn',[('honk',.1),('rumble',1.2)])
def _(u,d,k,t):                                                   # hands up, innocent, juice dripping
    z=back(u/.2); o=talk(t); table(t,.08); put(toby,(3.4,3.0,0),8*math.sin(t*3),.96,wide=1.25,mouth='flat',op=.9*o,aR=(L(60,20,z),L(0,128+8*math.sin(t*8),z)),aL=(L(60,20,z),L(0,128-8*math.sin(t*8),z)),lean=-6+5*o,head=(-6,16*math.sin(t*6))); show('juice',(4.9,.5,3.16),(0,0,0),1.2); show('toast1',(4.92,.5,4.05),(72,10,0),.7); put(maya,(5.9,4.6,0),-34,.94,aR=(150,-24),aL=(10,14),head=(20,8*math.sin(t*4))); put(kade,(.9,4.4,0),34,.96,aR=(76,-46),aL=(76,-46),head=(2,-10+8*math.sin(t*3))); cam_((4.4-1.2*k,-3.8+.4*k,3.7),(3.4,3,4.3),29,4-5*k,.02)
@shot(sg(9),'home','morn',[('rip',.1),('splash',.4),('drone',.3)])
def _(u,d,k,t):                                                   # the floor melts open and the table goes
    z=eo((u-.1)/1.4); amb('morn',1-.4*z); show('goo',(1.4,1.2,.02),(0,0,10*t),.2+6.4*z); bubbles(t,(1.4,1.0,0),5*z,.7*z); TB.location.z=-1.6*z; 
    [put(c,(x-.8*z*(1 if x<2 else -1.4),y+1.4*z,.7*abs(math.sin(t*9+i))*z),r,.94,**(dict(mouth='grit') if c is noah else dict(mouth='flat',op=.9,wide=1.4)),aR=(L(40,140,z)+14*math.sin(t*12+i),50),aL=(L(40,140,z)-14*math.sin(t*12+i),50),lean=-14*z,lR=30*math.sin(t*11+i),lL=-30*math.sin(t*11+i),head=(16,0)) for i,(c,x,y,r) in enumerate(FAM[:5])]; show('juice',(3.3-.8*z,.7,3.16-3.2*z),(50*z,30*z,0)); show('pancakes',(4.7,1.6,3.16-3.0*z),(20*z,-24*z,0)); light((.5,.22,1),(1.4,0,1.4),900*z); cam_((-1.6+1.6*k,-7.6+.4*k,L(3.4,5.0,k)),(1.0,2.4,L(3.0,1.9,k)),26,-6+8*k,.05+.1*hit(u-.1,1,3))
@shot(sg(10),'home','morn',[('splash',.2),('glug',.7),('glug',1.3),('glug',1.9)])
def _(u,d,k,t):                                                   # low over the bubbling black; a chair rolls under
    amb('morn',.55); TB.location.z=-20; show('goo',(0,1,.02),(0,0,8*t),8); bubbles(t,(0,-.6,0),4.6,1.15); show('plate',(1.6-1.0*k,-1.6,.10+.05*math.sin(t*4)-.5*ss((k-.6)*3)),(14*math.sin(t*3),18*math.sin(t*2),0),1.1); put(toby,(1.8,5.4,2.0),-14,.94,wide=1.4,mouth='flat',op=.8,aR=(60,70+14*math.sin(t*9)),aL=(60,70-14*math.sin(t*9)),lean=10+6*math.sin(t*5),side=8*math.sin(t*6),head=(26,0)); show('crate',(1.8,5.4,-.7+.1*math.sin(t*3)),(4*math.sin(t*3),0,0),1.3); put(noah,(-2.4,5.4,2.0),16,.96,mouth='grit',aR=(60,64),aL=(100,-10),lean=8,head=(24,0)); show('crate' if False else 'pizza',(-9,-9,-9)); box_=None; light((.5,.22,1),(0,1,1.6),900); cam_((-2.2+2.8*k,-6.0+.5*k,1.0+.4*k),(0,2,1.9),27,7-9*k,.03)
@shot(sg(11),'home','morn',[('rise',.1),('whimper','sank')])
def _(u,d,k,t):                                                   # every shadow behind them starts going DOWN
    f=t-sg(12); z=ss((f+.8)/1.6); amb('morn',.6); TB.location.z=-20; show('goo',(0,3,.02),(0,0,6*t),8); A_=((noah,-3.6,2.6,shade),(toby,-1.2,3.2,tsh),(maya,1.2,3.2,msh),(kade,3.6,2.6,ksh))
    for i,(c,x,y,s_) in enumerate(A_):
        put(c,(x,y,0),-x*3,.92,**(dict(mouth='grit') if c is noah else dict(wide=1.35,mouth='flat',op=.6)),aR=(50,46),aL=(50,46),lean=6,head=(0,26*math.sin(t*5+i)),lR=16,lL=-16)
        if s_ is shade: shade.put(1,(x*1.1,6,-7.5*z),-x*2,1.35,9,1,t,aR=(150,16+10*math.sin(t*9)),aL=(150,16-10*math.sin(t*9)),head=(-20*z,0))
        else: sunk(s_,x*1.1,6.2,-7.5*z,-x*2,1.3,t,i)
    light((.5,.22,1),(0,4,2),900); cam_((1.6-1.4*k,-7.6+.6*k,L(3.2,2.2,z)),(0,3.8,L(4.6,3.0,z)),25,-4+4*k,.03)
@shot(sg(13),'home','morn',[('growl',.2),('splash',.9)])
def _(u,d,k,t):                                                   # Noah hauls on his own shadow's arms
    z=k; amb('morn',.55); TB.location.z=-20; show('goo',(0,3,.02),(0,0,6*t),8); bubbles(t,(0,3,0),3,.6); a=PULL(t,0); put(noah,(-.9,1.4,0),150,mouth='grit',aR=(84,-4),aL=(84,-4),lean=-16-8*a,lR=36,lL=-20,head=(10,0)); shade.put(1,(.5,4.2,-3.6-1.4*z+.5*a),-20,1.45,13,1.1,t,aR=(130+10*a,-6),aL=(130-10*a,20),head=(-16,8*math.sin(t*6)),lean=14); aS.set(False,(0,0,0),t,1); light((.6,.7,1),(1.5,1.6,5),500); cam_((2.6-1.2*k,-4.6+.4*k,2.8),(0,3,3.0),27,6-7*k,.05*a)
@shot('golden shadow Kades','home','morn',[('whimper',.1),('splash',.4)])
def _(u,d,k,t):                                                   # gold clawing at the boards
    amb('morn',.5); TB.location.z=-20; show('goo',(0,3,.02),(0,0,6*t),8); a=PULL(t,0); G((.4,3.2,-3.4-2.0*k+.4*a),0,1.5,t,1,aR=(118+16*math.sin(t*10),20),aL=(118-16*math.sin(t*10),20),lean=26,head=(-24,12*math.sin(t*7))); put(rina,(-2.8,2.6,0),58,.96,wide=1.35,mouth='flat',op=.9,aR=(90,-10),aL=(90,-10),lean=22,drop=.4,lR=50,lL=-26,head=(6,0)); B_['gold'].set((t*1.1)%1,(.4,2.8,1),2.4,3,life=1); light((1,.7,.25),(.6,.6,3.4),600); cam_((-.8+1.0*k,-4.2+.4*k,2.2),(-.2,3,2.8),28,-6+6*k,.04)
@shot('Kades flaming lion even','home','morn',[('roar',.1),('fire',.2),('splash',.8)])
def _(u,d,k,t):                                                   # lion dog-paddles
    amb('morn',.5); TB.location.z=-20; show('goo',(0,3,.02),(0,0,6*t),8); a=PULL(t,0); lion.put((.8,3.6,-1.4-1.9*k+.35*a),-16+8*math.sin(t*5),1.15,t,.9*a,1,0,14*math.sin(t*6)); put(kade,(-2.8,3.2,0),56,1,wide=1.3,mouth='flat',op=1,aR=(96,-8),aL=(96,-8),lean=20,drop=.3,lR=44,lL=-24); B_['goo'].set((t*1.6)%.7,(.8,1.6,.3),3,9,(2,1,.1),life=.7); light((1,.4,.06),(1.4,.4,4),700); cam_((1.4-1.4*k,-4.4+.4*k,2.0),(-.2,3.2,2.8),27,6-7*k,.04)
@shot('even my moms newly','home','morn',[('heart',.1),('whimper',.9)])
def _(u,d,k,t):                                                   # Mom and her shadow, hand in hand, slipping
    amb('morn',.5); TB.location.z=-20; show('goo',(0,3,.02),(0,0,6*t),8); z=ss((k-.55)/.4); put(elena,(-1.3,2.4,0),58,1,wide=1.35,mouth='flat',op=.5,aR=(L(70,84,z),0),aL=(L(76,92,z),-4),lean=18+6*z,drop=.35,lR=40,lL=-24,head=(4,-8)); BS(esh,(1.6,3.2,-1.8-2.6*z+.2*math.sin(t*6)),-54,1.15,aR=(L(80,130,z),-4),aL=(L(84,136,z),4),lean=10,head=(-14,6)); B_['silver'].set((t*.9)%1.1,(1.4,2.8,1),1.6,2,life=1.1); light((.7,.85,1),(1.6,.4,4),420); cam_((-.6+1.0*k,-3.6+.4*k,2.6),(.1,2.8,3.2),29,-4+4*k,.02)
@shot('all of them were','home','morn',[('drone',0),('glug',.5),('glug',1.1),('splash',1.6)])
def _(u,d,k,t):                                                   # straight down: a whirlpool of shadows
    amb('morn',.55); TB.location.z=-20; show('goo',(0,1,.02),(0,0,-160*u),7.5); drain(SWD,t,(0,1,.4),6.6,.42,.85,70); [show('wave%d'%i,(0,1,.12),(90,0,0),.4+6*(1-((u*.9+i*.25)%1))) for i in range(4)]; light((.5,.22,1),(0,1,4),500); cam_((.6*math.cos(u*.9),1-3.4+.8*k,L(12.4,9.0,k)),(0,1,0),27,L(-14,26,k),.04)
@shot('like water draining','home','morn',[('glug',.1),('glug',.5)])
def _(u,d,k,t):                                                   # down the plughole
    amb('morn',.5); TB.location.z=-20; show('goo',(0,1,.02),(0,0,-260*u),7.5); drain(SWD,t*1.3,(0,1,.5),5.4,.6,.75,80); [show('wave%d'%i,(0,1,.12),(90,0,0),.2+4*(1-((u*1.5+i*.25)%1))) for i in range(4)]; light((.5,.22,1),(0,0,3.4),420); cam_((-2.6+1.6*k,-4.6+1.2*k,2.4+1.4*k),(0,1.4,.6),27,12-22*k,.05)
@shot(sg(14),'home','morn',[('stamp',.05),('whoosh',.5)])
def _(u,d,k,t):                                                   # fingertips
    z=ss((u-.2)/.8); amb('morn',.55); TB.location.z=-20; show('goo',(0,3,.02),(0,0,20*t),8); put(rina,(L(2.6,2.0,z),2.6,-.3*z),-56,1,wide=1.35,mouth='flat',op=.95,aR=(L(60,96,z)+4*math.sin(t*14),-2),aL=(40,60),lean=24,lR=40,lL=-30,drop=.2,head=(-6,6)); put(noah,(L(-2.6,-2.0,z),2.6,0),56,mouth='grit',aL=(L(60,96,z)-4*math.sin(t*14),-2),aR=(40,60),lean=24,lR=-30,lL=40,drop=.2,head=(-6,-6)); G((4.4,5.4,-3.5*z),-30,1.35,t,1,aR=(150,20),aL=(150,20)); light((1,.72,.3),(2.6,.4,5.5),480); cam_((.6-.8*k,-4.8+.7*k,3.2),(0,2.7,3.9),29,-6+7*k,.04)
@shot('as her golden light','home','morn',[('zap',.1),('zap',.6),('shrink',1.2)])
def _(u,d,k,t):                                                   # her light stutters and goes out
    g=(1 if int(t*17)%3 else .15)*(1-ss((u-.9)/.5)); amb('morn',.55); TB.location.z=-20; show('goo',(0,3,.02),(0,0,20*t),8); put(rina,(.3,2.2,0),L(-20,4,k),1,wide=1.35,mouth='flat',op=.4,aR=(60,L(20,-20,k)),aL=(60,L(20,-20,k)),head=(L(-4,20,ss((u-1.0)/.4)),8*math.sin(t*4)),lean=6); G((.9,4.8,-5.2*ss((u-.5)/1.2)),-6,1.4,t,1,aR=(150,16),aL=(150,16),head=(-16,0)) if g>.1 or int(t*17)%2 else None; light((1,.7,.26),(1.0,-.4,5.4),900*g); cam_((-.8+.8*k,-3.4+.5*k,3.6),(.3,2.4,4.0),31,4-4*k)
@shot(sg(16),'home','morn',[('riser',0),('splash','materialized'),('boom','materialized')])
def _(u,d,k,t):                                                   # a claw. then the rest of it
    f=t-at('materialized from'); z=eo((f+.45)/1.1); amb('morn',.5-.15*z); TB.location.z=-20; show('goo',(0,3,.02),(0,0,20*t),8.4); bubbles(t,(0,4,0),4,1.2); FS((0,6.4,L(-12,-3.4,z)),0,1.75,t,crown=.2+.8*ss((f-.5)/.4),aR=(L(170,60,ss((f-.4)/.8)),30),aL=(L(170,60,ss((f-.5)/.8)),30),head=(L(20,6,z),0)); [put(c,(x-.6*u*(1 if x<0 else -1)*-1,.2,0),180,.9,aR=(60+50*z,50),aL=(60+50*z,50),lean=-16*z,head=(-18*z,0),lR=20,lL=-20) for c,x in((noah,-2.9),(rina,2.9))]; B_['goo'].set(f,(0,4.4,.4),8,12,(5,2,.2)); light((.5,.2,1),(0,2,6),600+1600*z); cam_((2.0-1.8*k,-8.2,1.4),(0,4,L(3,6.4,z)),24,-7+6*k,.03+.3*hit(f,1,2.4))
@shot(sg(17),'street','dusk',[('whoosh',.6),('smash',.9)])
def _(u,d,k,t):                                                   # Guild left, Syndicate right... a claw knocks both away
    f=u-.85; g=max(0,f); [put(c,(x+(9*g if True else 0),4-2*g,3.4*g-3*g*g),r+300*g,.94,aR=(96+30*g,6),aL=(20,20),lR=30*math.sin(t*20)*(g>0),lL=-30*math.sin(t*20)*(g>0),lean=6) for c,x,r in((gd[0],-3.4,24),(gd[1],-1.6,14),(syn[0],1.8,-14),(syn[1],3.6,-24))]; FS((L(-4,3,ss((u-.4)/.6)),11,-1.6),L(20,-20,k),2.0,t,aR=(L(110,96,ss(f/.1)),L(70,-30,ss((u-.65)/.25))),aL=(30,40),lean=10); bO.set(f if f>0 else None,(0,3.4,2),.7,False,False); light((.5,.2,1),(0,7,9),1600); cam_((-1.2+1.0*k,-7.4,1.6),(0,6,6.2),24,5-6*k,.05+hit(f,.3))
@shot(sg(18),'street','dusk',[('boom',.2),('boom',.9),('drone',0)])
def _(u,d,k,t):                                                   # colossal: over the rooftops
    z=ss(k*1.2); amb('dusk',.8); b=max(hit(u-.2,1,4),hit(u-.9,1,4)); FS((0,27-3*k,-3),0,6.2,t,aR=(20+20*z,40),aL=(20+20*z,40),head=(16,0),lean=6); [put(stu[i],(x,y-3.4*u,0),0,.96,wide=1.35,mouth='flat',op=.9,**run(t+i*.2,aR=(150,10),aL=(150,10))) for i,x,y in((1,-2.4,8),(2,1.8,10),(4,.1,14),(3,4.2,12))]; light((.5,.2,1),(0,14,20),9000); cam_((1.6-1.4*k,-8.4,1.0),(0,24,L(8,19,z)),21,-7+6*k,.02+.16*b)
@shot('made of ancient jagged','street','dusk',[('clang',.2),('crack',.8),('clank',1.3)])
def _(u,d,k,t):                                                   # crawl over the armour
    amb('dusk',.7); FS((0,12,-4),L(-24,20,k),3.0,t,aR=(30+10*math.sin(t*2),30),aL=(30,30),lean=8,crack=.0); light((.8,.7,1),(-4+8*k,4,11),1500); light((.45,.16,1),(5-6*k,8,3),1600,True); cam_((L(-4.4,3.8,ss(k)),1.4,L(3.6,7.4,k)),(L(-1.4,1.2,k),12,L(4.4,8.2,k)),29,L(12,-10,k),.02)
@shot('with a thousand glowing','street','dusk',[('ping',.1),('ping',.35),('ping',.6),('riser',.3)])
def _(u,d,k,t):                                                   # nothing but eyes
    amb('dusk',.35); FS((0,9,-4.2),6*math.sin(t),3.0,t,head=(12,10*math.sin(t*1.6)),lean=12,aR=(70,-10),aL=(70,-10)); light((.45,.16,1),(2,3,9),700); cam_((1.4-1.8*k,L(-1.0,1.6,k),L(6.4,8.2,k)),(0,9,L(6.6,8.8,k)),31,-6+10*k,.03)
@shot('wearing a crown that','street','dusk',[('shimmer',.2),('shimmer',.9)])
def _(u,d,k,t):                                                   # not silver... not gold
    q=[at('silver or gold but')-.1,at('gold but')-.1]; j=sum(t>x for x in q); amb('dusk',.4); FS((0,12,-7),0,3.0,t,crown=.5+.2*math.sin(t*9),head=(18,8*math.sin(t*1.5)),aR=(60,40),aL=(60,40)); y=5.4; g=max(0,t-q[1]-.35); show('hsilv',(-1.6*(1+2*max(0,t-q[0]-.4)),y,9.4-9*max(0,t-q[0]-.4)**2),(20,0,120*t),1.5*ss((t-q[0]+.3)/.2)+.001); show('hgold',(1.6*(1+2*g),y,9.4-9*g*g),(20,0,-120*t),1.5*ss((t-q[1]+.3)/.2)+.001); light((.8,.8,1),(-2,2,10),500); light((1,.75,.3),(2,2,10),500,True); cam_((-1.2+1.6*k,-3.6+.5*k,6.6),(0,8,9.6),28,5-6*k)
@shot('but bleeding violet','street','dusk',[('fire',.1),('boom',.2)])
def _(u,d,k,t):                                                   # violet fire pours up and drips down
    z=ss(u/.3); amb('dusk',.3); FS((0,10,-7),0,3.0,t,crown=.6+1.2*z,head=(20,6*math.sin(t*1.5)),aR=(60,40),aL=(60,40)); B_['vio'].set((t*1.1)%1.1,(0,8.6,10.4),2.6,9,(4,2,1),life=1.1); light((.36,.08,1),(0,5.4,13),2600*z); cam_((1.4-1.6*k,-1.6+.8*k,7.8),(0,9,11.0),28,-7+7*k,.03+.06*z)
@shot(sg(19),'street','night',[('slam',.05),('roar',.1)])
def _(u,d,k,t):                                                   # name card pose
    z=back(u/.25); FS((0,17,-3),0,3.6,t,crown=1.4,aR=(L(20,70,z),L(20,80,z)),aL=(L(20,70,z),L(20,80,z)),head=(10,0),lean=6*z); bW.set(u-.08 if u>.08 else None,(0,15,1),2.2,True); light((.45,.15,1),(0,8,16),6000); cam_((.4-.6*k,-7.6,1.0),(0,16,10.0),22,-6,hit(u-.05,.5))
@shot(sg(20),'void','void',[('choir',0),('ping','every rank'),('ping',1.7)])
def _(u,d,k,t):                                                   # ranks pour out of its open hands
    FS((0,13,-5),0,2.8,t,aR=(60,60),aL=(60,60),head=(20,0),open_=.35+.1*math.sin(t*5)); [show('tag'+l_,(x*(.3+.9*ss((u-h)/.5)),L(9,3.4,ss((u-h)/.5)),L(5,6.4+z_,ss((u-h)/.5))+.2*math.sin(t*3+i)),(0,30*math.sin(t*2+i),0),1.5*ss((u-h)/.35)+.001) for i,(l_,x,h,z_) in enumerate((('F',-2.6,.5,-.4),('C',0,.8,.9),('S',2.6,1.1,-.4)))]; light((.5,.2,1),(0,5,9),1500); cam_((-1.4+1.4*k,-6.0+.8*k,3.0),(0,7,6.4),26,5-5*k)
@shot('every beast and every','void','void',[('roar',.1),('shimmer','every crown')])
def _(u,d,k,t):                                                   # beasts, then crowns
    f=t-at('every crown originally'); FS((0,15,-5),0,3.0,t,aR=(70,64),aL=(70,64),head=(20,0),open_=.4); z=ss(u/.5); lion.put((L(0,-2.6,z),L(12,5,z),1.2*math.sin(3.14*min(1,u/.6))),L(0,18,z),1.0*z+.02,t,.8*pulse(t,6),1,0,0); q=ss(f/.5); show('hsilv',(1.0+1.2*q,L(12,4,q),L(6,7.4,q)),(20,0,120*t),1.6*q+.001); show('hgold',(3.4*q,L(12,4.6,q),L(6,5.4,q)),(20,0,-120*t),1.6*q+.001); light((1,.5,.2),(-1.6,2,6),500); light((.5,.2,1),(0,7,10),1600,True); cam_((1.4-1.4*k,-6.6+.7*k,2.6),(0,7,5.8),26,-5+5*k)
@shot(sg(21),'front','dusk',[('boom',.1),('stamp',.2)])
def _(u,d,k,t):                                                   # over the roof, one claw at them: "You broke the cage"
    amb('dusk',.6); z=ss(u/.3); FS((0,25,-4),0,5.0,t,aR=(L(30,98,z)+4*math.sin(t*9),L(30,4,z)),aL=(40,50),head=(18,4*math.sin(t*3)),lean=18*z); [put(c,(x,2+i*.4,0),180,1,aR=(60,46),aL=(60,46),lean=-14,head=(-24,0),lR=18*math.sin(t*4+i),lL=-18*math.sin(t*4+i)) for i,(c,x) in enumerate(((noah,-1.4),(rina,1.4),(toby,-4.2),(kade,4.4)))]; light((.45,.15,1),(0,12,14),4200); cam_((1.6-1.4*k,-8.6,1.2),(0,16,11.0),21,-5+5*k,.05*pulse(t,30))
@shot('shaking the glass out','street','dusk',[('glass',.2),('smash',.3),('glass',.9),('glass',1.5)])
def _(u,d,k,t):                                                   # every window on the street blows
    amb('dusk',.55); j=[.2,.7,1.2,1.7]; i=max([q for q,h in enumerate(j) if u>h] or [0]); f=u-j[i]; X=(-9.4,9.4,-9.4,9.4)[i]; Y=(6,12,18,8)[i]; B_['glass'].set(f,(X*.72,Y,6),7,9,(1,8,3),(-X*.35,-2,1)); B_['silver'].set(f-.05,(X*.6,Y+2,5),6,9,(1,6,3),(-X*.3,-2,1)); [show('wave%d'%q,(0,L(34,-4,z_),L(12,4,z_)),(0,0,0),1.5+7*z_) for q in range(4) for z_ in [((u*.8+q*.25)%1)]]; [put(c,(x,y,0),r,1,wide=1.3,mouth='flat',op=.8,aR=(150,30),aL=(150,30),drop=.4+.1*math.sin(t*20),lean=20,lR=40,lL=-10,head=(18,0)) for c,x,y,r in((maya,-1.4,3.4,10),(claire,1.6,4.2,-10))]; cam_((-1.0+1.4*k,-5.8,2.0),(0,10,5.4),23,5-7*k,.07+.2*hit(f,1,5))
@shot(sg(22),'front','dusk',[('drone',0),('whoosh',.6)])
def _(u,d,k,t):                                                   # bends down to us, palm opening
    amb('dusk',.5); z=ss(u/.8); FS((0,14,-6),0,3.0,t,lean=14+22*z,head=(-4,8*math.sin(t*1.4)),aR=(L(40,84,z),20),aL=(L(40,96,z)+4*math.sin(t*6),-4)); drain(SWD,t,(1.0,5.6,4.2),2.2,.6,.24,30); light((.45,.15,1),(1.4,2.4,6),900); cam_((-1.0+1.0*k,-3.4+.5*k,2.6),(.2,8,7.6),27,6-6*k,.03)
@shot(sg(23),'front','dusk',[('whoosh',.1),('boom',.35)])
def _(u,d,k,t):                                                   # one sweep flattens everyone
    f=u-.35; z=ss((u-.1)/.4); g=max(0,f); q=ss(g/.5); amb('dusk',.55); FS((0,18,-4),L(24,-24,z),3.2,t,aR=(L(100,92,z),L(80,-40,z)),aL=(30,40),lean=20,head=(8,L(30,-30,z))); [put(c,(x+3.4*q,2.6+(i%2)*1.4,1.5*math.sin(3.14*min(1,g/.6))),r-140*q,1,**(dict(mouth='grit') if c is noah else dict(mouth='flat',op=.95,wide=1.4)),aR=(130,60),aL=(130,60),lean=-40*q,lR=50*q,lL=-30*q) for i,(c,x,r) in enumerate(((noah,-2.4,10),(rina,-.6,0),(kade,1.2,0),(toby,-4.0,14)))]; B_['leaf'].set(f,(-3,3,1),6,5,(6,2,2),(8,0,1)); B_['goo'].set(f,(-3,4,3),6,9,(4,1,3),(8,0,0)); light((.45,.15,1),(L(-5,5,z),8,9),3000); cam_((-1.0+1.8*k,-7.0,1.8),(.4,6,5.6),24,L(-8,9,z),.04+.3*hit(f,1,4))
@shot('it took our shadows','front','dusk',[('rip',.05),('shrink',.4)])
def _(u,d,k,t):                                                   # the shadows peel off the ground and fly to the claw
    z=ss(u/.9); amb('dusk',.5); [put(c,(x,2.4,0),-x*6,.96,**(dict(mouth='grit') if c is noah else dict(mouth='flat',op=.8,wide=1.35)),aR=(20,80+20*math.sin(t*14+i)),aL=(20,80-20*math.sin(t*14+i)),lean=-10-6*math.sin(t*12+i),head=(-14,0)) for i,(c,x) in enumerate(((noah,-3.6),(rina,-1.2),(kade,1.2),(toby,3.6)))]; [sunk(s_,L(x,0,z*z),L(4.4,10,z),L(0,9,z*z),180*z*2,1.2*(1-.6*z),t,i) for i,(s_,x) in enumerate(((msh,-1.2),(ksh,1.2),(tsh,3.6)))]; shade.put(1,(L(-3.6,0,z*z),L(4.4,10,z),L(0,9,z*z)),200*z,1.2*(1-.5*z),12,1,t,aR=(150,20),aL=(150,20)); FS((0,20,-4),0,3.2,t,aR=(110,6),aL=(110,6),head=(10,0),open_=.5*z); light((.45,.15,1),(0,9,9),2600); cam_((1.4-1.4*k,-7.2,1.6),(0,6,5.6),24,-5+4*k,.05)
@shot(sg(24),'front','dusk',[('rip',.1),('clang',.2),('growl',.4)])
def _(u,d,k,t):                                                   # crown torn off, Noah dragged after it
    z=ss((u-.15)/1.2); amb('dusk',.5); put(noah,(-.4,2.0-.6*z,0),L(150,172,z),mouth='grit',aR=(150,L(20,0,z)),aL=(L(110,150,z),0),lean=18,lR=40*math.sin(t*8),lL=-40*math.sin(t*8),head=(-20,0)); shade.put(1,(.3,L(4.4,9,z),L(0,5.4,z*z)),L(0,-20,z),1.5*(1-.3*z),14,0.02,t,aR=(120,10+20*math.sin(t*10)),aL=(120,10-20*math.sin(t*10)),lean=20); show('hsilv',(.4-.4*z,L(4,11,z),L(8.8,13.4,z)),(40*z+20*math.sin(t*12),40*math.sin(t*9),200*t),1.4); B_['silver'].set((t*1.4)%.9,(.3,5,8),4,4,(1,2,1),(0,4,4),.9); light((.7,.8,1),(.4,2,9),700); cam_((1.8-1.6*k,-4.8,1.6),(0,4.4,L(4.8,7.0,z)),26,6-8*k,.05)
@shot(sg(25),'front','dusk',[('shrink',.1),('whimper',.4)])
def _(u,d,k,t):                                                   # gold blows away like sand
    z=ss(u/.8); amb('dusk',.55); put(rina,(-.2,2.0,0),L(130,20,ss(u/.4)),1,wide=1.35,mouth='flat',op=.7,aR=(L(90,60,z),L(0,-20,z)),aL=(L(90,60,z),L(0,-20,z)),head=(L(-8,14,z),0),lean=8); G((.9,4.4,0),0,1.45*(1-z)+.01,t,1,aR=(90,40),aL=(90,40)); B_['gold'].set(u,(.9,4.4,4),4,-3,(1.4,1,4),(3,3,2)); light((1,.7,.26),(1,2,6),900*(1-z)); cam_((-.9+.8*k,-3.8+.4*k,3.0),(.2,2.6,4.2),29,-4+4*k)
@shot(sg(26),'front','dusk',[('whimper',.1),('meow',.4),('hush',.8)])
def _(u,d,k,t):                                                   # lion shrinks to a kitten, then smoke
    z=ss(u/.85); amb('dusk',.6); s_=1.0*(1-z)+.05; lion.put((.5,2.8,0),-10,s_,t,.3,0,.4*z,10*math.sin(t*9)) if u<.95 else None; dsmoke(u-.7,(.5,2.6,.8),.42); put(kade,(-2.4,3.0,0),L(50,62,z),1,wide=1.35,mouth='flat',op=.9*z,aR=(90,-6),aL=(90,-6),lean=22,drop=.5,lR=60,lL=-30,head=(8,0)); light((1,.4,.06),(.6,1.2,2.4),500*(1-z)); cam_((1.0-1.0*k,-3.8+.4*k,1.8),(-.4,2.8,2.5),28,5-5*k)
@shot(sg(27),'street','dusk',[('riser',0),('boom',1.2),('splash',1.2)])
def _(u,d,k,t):                                                   # it folds itself down into the road
    z=ss((u-.3)/1.4); amb('dusk',.55); show('goo',(0,16,.03),(0,0,-90*u),8*(1-ss((u-1.9)/.5))+.01); FS((0,16,L(-3,-27,z*z)),40*z,3.4*(1-.3*z),t,aR=(L(60,166,z),30),aL=(L(60,166,z),30),head=(-10*z,0)); drain(SWD,t*1.4,(0,16,.6),9,.6,1.0,60); [put(c,(x,2,0),180,1,aR=(100,20),aL=(40,40),lean=12,head=(-10,0),lR=20,lL=-16) for c,x in((noah,-3.0),(rina,3.0))]; B_['goo'].set(u-1.6,(0,14,.4),9,12,(6,3,.2)); light((.45,.15,1),(0,9,6),3600); cam_((-1.6+1.4*k,-7.0,2.2),(0,12,L(9,3,z)),24,6-6*k,.05+.2*hit(u-1.6,1,3))
@shot('taking every shadow in','street','dusk',[('whoosh',.1),('drone',0),('whoosh',.9)])
def _(u,d,k,t):                                                   # every shadow in the city slides down the street
    amb('dusk',.5); swarm(SWD,lambda i,a,b:(lambda q:((-5.6+11.2*b,L(40,-1.5,q),.55+.5*abs(math.sin(t*9+i))),1.0,(80,0,180+20*math.sin(t*7+i))))((t*.55+a)%1)); [put(stu[i],(x,y,0),r,1,wide=1.4,mouth='flat',op=.9,aR=(L(20,90,PULL(t,i)),20),aL=(90,10),lean=26,head=(20,0),lR=36*math.sin(t*9+i),lL=-36*math.sin(t*9+i)) for i,x,y,r in((1,-3.4,6,20),(2,3.0,9,-20),(3,-1.2,14,0),(4,4.6,15,-14))]; light((.45,.15,1),(0,0,3),900); cam_((1.4-1.6*k,-7.4,3.2),(0,8,2.4),23,-8+9*k,.05)
@shot('city with it','hill','dusk',[('shrink',.1),('boom',.6)])
def _(u,d,k,t):                                                   # from the hill: the whole skyline drains, lights out
    z=ss(u/.9); amb('dusk',.9-.5*z); swarm(SWD,lambda i,a,b:(lambda q:((L(-60+120*a,0,q),L(40+50*b,55,q),L(2+14*b,-22,q)),2.6*(1-.6*q),(70,0,360*b)))(min(1,max(0,u*.9-.1*b)))); light((.45,.15,1),(0,46,-8),9000*(1-z)); put(noah,(-1.9,2,0),180,aR=(20,30),aL=(20,30),head=(-4,0),lean=-3); cam_((.6-.8*k,-6.8,5.4),(0,30,3.0),25,-3+3*k,.02)
@shot(sg(28),'street','flat',[('hush',0),('wind',.1)])
def _(u,d,k,t):                                                   # silence
    noshadow(); B_['sheet'].set((u*.8)%1.6+.05,(-6+7*u,3,1.0),1.0,.6,(2,1,1),(4,0,.3),1.7); [put(stu[i],(x,y,0),r,1,**GY(stu[i],t,i)) for i,x,y,r in((1,-2.8,8,10),(2,2.6,11,-20),(4,.2,17,0))]; cam_((-1.6+1.8*k,-5.6,2.0),(0,9,3.6),24,-2)
@shot(sg(29),'vault','flat',[('zap',.1),('shrink',.2),('clang',.7)])
def _(u,d,k,t):                                                   # guard shakes a dead spear
    noshadow(); amb('flat',.5); a=math.sin(t*22)*(u<.8); put(gd[0],(-.6,3,0),10,1,aR=(84+16*a,-10),aL=(70+16*a,-20),lean=8,head=(16,8*math.sin(t*5))); put(gd[1],(3.0,5,0),-20,.96,aR=(L(70,14,ss((u-.4)/.2)),10),aL=(150,-20),head=(20,0)); hide(gd[1].spear,u>.5); cam_((.8-.6*k,-4.6+.3*k,2.8),(0,3.2,3.9),28,-4)
@shot(sg(30),'street','flat',[('click',.1),('click',.35),('click',.6)])
def _(u,d,k,t):                                                   # click click click, nothing
    noshadow(); put(kade,(0,2.2,0),6,1,mouth='flat',op=.3,aR=(96+10*hit((u-.1)%.25,1,14),-24),aL=(80,-24),head=(12,0),lean=8); [setattr(e.scale,'z',.6) for e in kade.eyes]; B_['spark'].set((u-.1)%.25,(-.1,.5,4.0),1.2,8,life=.12); cam_((-.5+.4*k,-3.0,3.8),(0,2,4.1),31,4)
@shot(sg(31),'yard','flat',[('crack',.1),('clank',.3),('clank',.45)])
def _(u,d,k,t):                                                   # rank signs drop dead
    noshadow(); [show('tag'+l_,(x,2.6,max(.14,5.6-9*max(0,u-.08-.12*i)**2*2.2)),(-82*min(1,max(0,u-.08-.12*i)*2.2),20*i,0),1.3) for i,(l_,x) in enumerate((('F',-2.6),('C',0),('S',2.6)))]; [put(stu[i],(x,5.4,0),-x*3,.96,**GY(stu[i],t,i)) for i,x in((1,-2.4),(2,0),(4,2.4))]; cam_((.8-.7*k,-5.6,2.2),(0,3.4,3.2),27,-4,hit(u-.6,.06))
@shot(sg(32),'street','flat',[('steps',.1),('wind',.4)])
def _(u,d,k,t):                                                   # a whole street looking at its feet
    noshadow(); [put(c,(x,y,0),r+18*math.sin(t*.8+i),.98,**GY(c,t,i,lR=14*math.sin(t*2.2+i),lL=-14*math.sin(t*2.2+i))) for i,(c,x,y,r) in enumerate(((stu[1],-2.6,4,14),(stu[2],1.2,5.4,-8),(stu[3],4.0,7.6,-20),(stu[4],-4.4,8.4,24),(vale,-.8,9.6,0),(gd[2],2.4,12,0)))]; hide(gd[2].spear,True); cam_((-2.6+3.4*k,-5.4,L(3.8,2.6,k)),(0,6.6,3.0),25,4-6*k)
@shot('staring at their feet','street','flat',[('thud',.2),('thud',.6),('thud',1.0)])
def _(u,d,k,t):                                                   # stamping, checking under one shoe, then the other
    noshadow(); a=math.sin(t*7.8); put(stu[1],(0,2.6,0),10,1,wide=1.2,lR=max(0,70*a),lL=max(0,-70*a),aR=(20,50),aL=(20,50),head=(34,20*a),lean=16,side=6*a); put(stu[4],(3.4,6,0),L(0,200,k),.96,aR=(20,40),aL=(20,40),head=(30,0),lean=10); cam_((.9-.7*k,-5.4,L(1.0,2.6,k)),(.2,2.8,L(1.9,3.0,k)),26,-6+5*k)
@shot(sg(33),'street','flat',[('hush',0),('heart',.9),('heart',1.8)])
def _(u,d,k,t):                                                   # straight down on them: people, road, and nothing underneath
    noshadow(); [put(c,(x,y,0),r+10*math.sin(t+i),1,aR=(20,40),aL=(20,40),head=(14,24*math.sin(t*1.4+i)),lean=4,lR=8*math.sin(t*2+i),lL=-8*math.sin(t*2+i)) for i,(c,x,y,r) in enumerate(((noah,-1.6,3,20),(rina,1.6,2.4,-30),(kade,3.4,6,-10),(toby,-4.4,7.4,30),(maya,.4,9.4,0),(stu[2],-3.6,-.6,160)))]; cam_((1.2-1.6*k,-2.2+1.4*k,L(9.6,13.4,k)),(0,3.6,0),26,L(-10,12,k))

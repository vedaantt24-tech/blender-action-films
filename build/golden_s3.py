@shot(sg(97)-1.55,'chamber','void',[('heart',.2)])
def _(u,d,k,t):                                                   # "You grew so tall" - measures him with her hand
    z=ss(u/.4); MOM(t,(0,6.2,0),6,True,mouth='grin',op=.5*talk(t,16),aR=(L(84,128,z)+4*math.sin(t*5),L(20,6,z)),aL=(36,46),lean=12,head=(-2,8*math.sin(t*3))); put(noah,(-1.5,2.9,0),160,1.02,aR=(40,16),aL=(60,10),lean=6,head=(-8,6*math.sin(t*3))); light((1,.78,.48),(1.4,3.0,6.8),420); cam_((2.8-1.0*k,-1.8+.4*k,3.8),(-.2,5,4.4),28,4-4*k)
@shot(sg(97),'chamber','void',[('whoosh',0),('slam',.3),('glass',.4),('slam',.55),('slam',.8)])
def _(u,d,k,t):                                                   # white spears hammer down between them
    MOM(t,(0,9.4,0),0,True,wide=1.3,mouth='flat',op=.8,lean=-6,head=(-8,8*math.sin(t*9)))
    for i,x in enumerate((0,-2.2,2.2,-4.4,4.4)): h=.3+.12*i*(1.6 if i<3 else 1.3); show('wspear%d'%i,(x,5.6+.3*(i%2),max(-.4,(h-u)*70)),(4*math.sin(i*3),0,30*i),1.0)
    q=ss((u-.35)/.2); put(noah,(-.5,L(3.6,1.2,q),0),180,1,aR=(L(90,130,q),L(0,40,q)),aL=(L(60,130,q),L(10,40,q)),lean=L(12,-24,q),lR=30*q,lL=-10*q,head=(-10*q,0)); bW.set(u-.3 if u>.3 else None,(0,5.2,.3),.8,True); B_['shardb'].set(u-.34,(0,5,.4),9,13,(8,2,.2)); light((.85,.92,1),(0,4.4,5),900+2400*hit(u-.3,1,3)); cam_((2.0-1.4*k,-7.2,1.5),(0,5,4.6),24,-6+4*k,max(hit(u-h,.4) for h in(.3,.55,.8)))
@shot('shattering the glass','chamber','void',[('smash',.05),('glass',.3)])
def _(u,d,k,t):                                                   # shards rain past; he shields his face
    put(noah,(0,1.6-.5*k,0),L(150,20,ss(u/.3)),mouth='grit',aR=(130,-40),aL=(120,-34),lean=-16+6*k,lR=34,lL=-20,head=(14,8*math.sin(t*12)),side=6*math.sin(t*5)); B_['shardb'].set(u*.8+.05,(0,3.6,.6),7,9,(6,2,.4),(0,-5,2)); [show('wspear%d'%i,(x,6.4,-.4),(0,0,30*i),1.0) for i,x in enumerate((0,-2.2,2.2,-4.4,4.4))]; light((.85,.92,1),(0,4.6,5),1300); cam_((-1.0+1.2*k,-5.0,2.2),(0,2.4,4.0),27,7-8*k,.08*(1-k))
@shot(sg(98),'chamber','void',[('drone',0),('choir',.3)])
def _(u,d,k,t):                                                   # three figures float down
    z=eo(k*1.25); [HC(i,(x,8+abs(x)*.2,L(15+2*i,2.2,z)+.2*math.sin(t*2+i)),-x*4,1.35,t,aR=(30+20*math.sin(t*1.5+i),50),aL=(30+20*math.sin(t*1.6+i),50),lR=8,lL=-6,head=(12,4*math.sin(t*2+i))) for i,x in enumerate((0,-4.4,4.4))]; [put(c,(x,.6,0),180,.95,aR=(60,40),aL=(60,40),lean=-10,head=(-20,6*math.sin(t*3+i)),lR=16,lL=-16) for i,(c,x) in enumerate(((noah,-1.6),(rina,1.6)))]; light((.85,.92,1),(0,6,L(17,10,z)),1900); cam_((1.8-1.6*k,-8.6+.6*k,1.0),(0,8,L(9.5,6.0,z)),23,-7+6*k)
@shot('wearing spotless porcelain','chamber','void',[('shimmer',.2),('ping','platinum')])
def _(u,d,k,t):                                                   # slide past three masks; one tilts its head
    X=L(-4.6,4.2,ss(k)); [HC(i,(x,5,2.2+.1*math.sin(t*2+i)),-x*2,1.2,t*2,head=(4,L(0,22,ss((u-.5-.5*j)/.3))),aR=(20,24),aL=(20,24)) for j,(i,x) in enumerate(((1,-4.4),(0,0),(2,4.4)))]; light((.85,.92,1),(X+1.4,1,9),420); cam_((X-.8,-.4,6.8),(X+.3,5,7.1),36,-5+10*k)
@shot(sg(99),'chamber','void',[('boom',.1)])
def _(u,d,k,t):                                                   # names them: arms spread, halos blaze
    z=back(u/.25); [HC(i,(x,7+abs(x)*.3,2.0),-x*5,1.4,t*3,aR=(L(20,80,z),L(20,64,z)),aL=(L(20,80,z),L(20,64,z)),lean=6*z,head=(10,0)) for i,x in enumerate((0,-4.8,4.8))]; bW.set(u-.1 if u>.1 else None,(0,7.6,7),.8,False,False); light((.85,.92,1),(0,4,11),1300); cam_((-.8+.6*k,-6.4,1.2),(0,7,6.2),25,5,hit(u-.1,.25))
@shot(sg(100),'chamber','void',[('whoosh',.1),('boom',1.5)])
def _(u,d,k,t):                                                   # center one: palm sweeps aside. then at both of them
    q=ss((t-sg(101))/.3); f=ss((t-sg(102))/.25); HC(0,(0,5.4-1.2*k,1.5+.12*math.sin(t*2)),L(-14,8,k),1.2,t,aR=(L(96,L(84,100,f),q)+3*math.sin(t*8),L(40*math.sin(u*3),L(-40,20,f),q)),aL=(L(16,100,f),L(20,20,f)),lean=6+8*f,head=(8,L(-10,10,q)+4*math.sin(t*3))); HC(1,(-5,9,2.4),14,1.1,t,aR=(30,20),aL=(30,20)); HC(2,(5,9,2.4),-14,1.1,t,aR=(30,20),aL=(30,20)); light((.85,.92,1),(1.4,-.6,8),420); show('hsilv',(-2.6,2.4,6.2),(20,0,70*t),1.2*f+.001); show('hgold',(2.6,2.4,6.2),(20,0,-70*t),1.2*f+.001); cam_((1.2-1.4*k,-5.6+.5*k,2.6),(0,4.6,5.8),27,-4+4*k,hit(t-sg(102),.15))
@shot(sg(103),'chamber','void',[('chain',.05),('clang',.25),('whoosh','ripping')])
def _(u,d,k,t):                                                   # chains yank Rina off her feet
    f=t-at('ripping her'); q=ss(f/.3); a=ss((u-.05)/.2); put(rina,(.6*math.sin(t*4)*q,3.6+1.4*q,3.0*q+.2*math.sin(t*9)*q),0,1,wide=1.4,mouth='flat',op=.8,aR=(L(40,10,q),L(30,122,q)),aL=(L(40,10,q),L(30,122,q)),lR=40*math.sin(t*14)*q,lL=-40*math.sin(t*14)*q,lean=L(0,14,q),head=(-6,20*math.sin(t*8))); H=hand(rina); K_=hand(rina,True); A_,B2=Vector((-5,8,11)),Vector((5,8,11)); chains('chL',tuple(A_),tuple(A_.lerp(H,a)),.3*(1-q)); chains('chR',tuple(B2),tuple(B2.lerp(K_,a)),.3*(1-q)); G((0,6.6,0),0,1.4,t,1,aR=(120,40),aL=(120,40),lean=10*math.sin(t*9)); B_['link'].set(u-.22,(0,3.4,4.4),4,8); light((1,.72,.3),(0,2.0,8),700); cam_((-1.8+1.4*k,-6.6,L(2.8,2.2,q)),(0,4,L(4.2,7.0,q)),27,6-5*k,hit(u-.2,.15)+hit(f,.2))
@shot(sg(104),'chamber','void',[('chain',.1),('clang',.3),('skid',.7)])
def _(u,d,k,t):                                                   # chain round the chest, dragged backwards
    a=ss(u/.3); y=1.0+3.6*ss((u-.6)/2.0); ORB(t*2,(0,14.5,6.6),1.4); put(noah,(.2*math.sin(t*8),y,0),0,mouth='grit',aR=(76+10*math.sin(t*13),-46),aL=(76-10*math.sin(t*11),-46),lean=26,lR=48+6*math.sin(t*9),lL=16,head=(-6,14*math.sin(t*7)),drop=.2); chains('chA',(0,13.4,6.6),(0,L(13,y+.6,a),L(6.6,3.7,a)),.15*(1-a)); [chains(n_,(-.95*q_,y-.58,3.4+.16*j),(.95*q_,y-.58,3.75+.12*j),.06) for j,(n_,q_) in enumerate((('chL',1),('chR',-1)))] if a>.9 else None; B_['shardb'].set((t*1.4)%.8 if u>.6 else -1,(0,y-.6,.2),2.6,8,(2,.4,.1),(0,-3,1),.8); light((1,.72,.3),(1.6,y-3,5),420); light((.5,.4,1),(0,10,6),1100,True); cam_((1.4-1.2*k,-4.8+.8*k,1.8),(0,3+1.0*k,4.0),27,-6+4*k,.05+hit(u-.28,.2))
@shot(sg(105),'chamber','void',[('roar',0),('fire',.5),('whoosh','tidal')])
def _(u,d,k,t):                                                   # Kade throws a tidal wave of fire
    f=t-at('sending a tidal'); z=ss((f+.15)/.2); put(kade,(-1.9,.6,0),180,1.0,aR=(L(150,96,z),L(20,-10,z)),aL=(L(150,96,z),L(20,-10,z)),lean=L(-14,22,z),lR=36*z,lL=-36*z,head=(-8,0)); g=max(0,f); show('firewave',(0,2.6+6.4*min(1,g/1.0),0),(0,0,0),(1.15,1,.2+1.5*ss(g/.7))) if f>-.05 else None; [HC(i,(x,12,1.8+.8*ss((g-.7)/.3)),0,1.25,t,aR=(L(20,120,ss((g-.6)/.2)),-20),aL=(L(20,120,ss((g-.6)/.2)),-20),lean=-14*ss((g-.7)/.2)) for i,x in enumerate((0,-4.4,4.4))]; light((1,.36,.05),(0,3+6*min(1,g),7),1300*z); cam_((2.6-1.8*k,-8.4,3.0),(.4,7,4.4),25,-5+5*k,.05+.12*z*(1-k))
@shot(sg(106),'chamber','void',[('whoosh',.3),('pop',.9),('hush',1.0)])
def _(u,d,k,t):                                                   # Maya slides in, slings pellets
    y=ss(u/.6); f=u-.45; z=ss((f+.1)/.14); X=L(-4,.2,y); put(maya,(X,2.0,0),L(80,24,y),1,wide=1.1,mouth='flat',op=.6*z,aR=(L(170,70,z),L(-10,-20,z)),aL=(60,40),lean=L(-10,18,z),lR=44,lL=-34,drop=.4,head=(2,0),tw=L(-26,24,z)); 
    for i in range(3): g=f-.08*i; show(('lantern','ice','glowball')[i],(X+.6+(1.4*i-1)*g*2,1.4-5.2*g*.55,4.6+3.0*g-4*g*g),(400*g,300*g,0),.32) if 0<g<.8 else None
    smoke(u-1.0,(.4,3.6,.6),1.0); smoke_=0; light((.15,.95,.8),(-1.6,-.6,5),300); light((1,.4,.1),(3,8,5),900,True); cam_((1.6-1.2*k,-6.4,2.6),(.1,2,3.8),27,-6+6*k,hit(u-1.0,.15))
@shot(sg(107),'chamber','void',[('honk',.1),('whoosh',.4)])
def _(u,d,k,t):                                                   # full windup, wrench
    z=ss((u-.5)/.13); put(toby,(-.8,2.0,0),L(-60,10,z),.98,wide=1.2,mouth='flat',op=.9,aR=(L(190,60,z),L(20,-20,z)),aL=(L(90,20,z),L(10,40,z)),lR=L(70,-10,z),lL=L(-10,24,z),lean=L(-20,26,z),tw=L(-30,34,z),head=(0,L(50,-6,z))); f=u-.52
    if f<0: held('wrench',toby,rot=(0,0,0),scale=1.2)
    else: show('wrench',(.2+1.2*f,1.2-7*f*.8,4.8+1.0*f),(1100*f,0,40),1.2+2.0*f)
    light((1,.6,.25),(1.6,-.6,5),380); cam_((.8-.6*k,-6.0,2.4),(0,2,4.2),28,6-10*k,.03)
@shot('which actually bounced','chamber','void',[('spin',.1),('clang','loud clang'),('boing','loud clang')])
def _(u,d,k,t):                                                   # CLANG off the leader's mask
    f=t-at('loud clang'); q=max(-1,f); z=ss(f/.07); HC(0,(0,6,1.6),0,1.35,t,aR=(30+70*z,30),aL=(30+70*z,30),lean=-24*z*math.exp(-max(0,f)*.8),head=(-26*z+4*math.sin(t*40)*z*math.exp(-max(0,f)*3),10*math.sin(t*30)*z*math.exp(-max(0,f)*2))); 
    if f<0: show('wrench',(L(.3,2.4,-q),L(4.9,-1.4,-q),L(7.7,5,-q)),(1300*f,0,30),1.25)
    else: show('wrench',(.3-3.2*f,4.9-2.4*f,7.7+5*f-9*f*f),(1300*f,400*f,30),1.25)
    bO.set(f if f>0 else None,(.2,4.8,7.8),.4,False,False); B_['spark'].set(f,(.2,4.7,7.8),4.5,7); light((.85,.92,1),(1.4,1,8.6),420); cam_((-1.0+.8*k,-2.6+.6*k,5.6),(0,6,L(7.0,7.2,z)),30,-5+4*k,hit(f,.28))
@shot('bought me two','chamber','void',[('tick',.1),('tick',.5),('chain',.2)])
def _(u,d,k,t):                                                   # Noah gets his fingers under the chain
    put(noah,(0,3.6,0),L(-14,8,k),mouth='grit',aR=(80+16*math.sin(t*15),-44),aL=(80-16*math.sin(t*15),-44),lean=20,lR=36,lL=6,head=(-2,14*math.sin(t*7)),side=5*math.sin(t*9)); chains('chA',(0,13.4,6.6),(0,4.2,3.7),.1); chains('chL',(-.95,3.0,3.4),(.95,3.0,3.75),.06); chains('chR',(.95,3.0,3.56),(-.95,3.0,3.9),.06); light((1,.72,.3),(1.4,.4,5),380); light((.5,.4,1),(0,8,6),800,True); cam_((1.0-.8*k,-1.8+.3*k,3.0),(0,3.4,4.1),30,5-6*k,.03)
@shot(sg(108),'chamber','void',[('stamp',.15),('stamp',.45),('smash',.45)])
def _(u,d,k,t):                                                   # boots: one, two
    a=ss((u-.02)/.13); b=ss((u-.32)/.13); put(noah,(0,3.6,.0),0,mouth='grit',lR=L(64,20,a),lL=L(-50,-20,b),aR=(40,20),aL=(40,20),lean=10); B_['shardb'].set(u-.45,(.4,3,.2),4,10,(3,1,.1)); bW.set(u-.45 if u>.45 else None,(0,3,.1),.35,True,False); chains('chA',(0,13.4,6.6),(0,4.2,3.7),.0); light((.7,.8,1),(1.5,.6,2.4),260); cam_((-1.0+.4*k,-.8,.6),(0,3.6,1.2),32,-6,max(hit(u-.15,.12),hit(u-.45,.2)))
@shot(sg(109),'chamber','void',[('freeze',.1),('fire',.3)])
def _(u,d,k,t):                                                   # crown burns cold: mist pours off it
    z=ss(u/.5); put(noah,(0,2.8,0),0,mouth='grit',aR=(50+20*z,44),aL=(50+20*z,44),lean=12,head=(4,3*math.sin(t*26))); shade.put(1,(0,5.0,0),0,1.6+.15*z,13,1.15+.25*z*pulse(t,14),t,aR=(60*z,44),aL=(60*z,44)); aS.set(True,(0,5.2,0),t,1.4*z); B_['frost'].set((t*1.2)%1.1,(0,3.4,8),2.2,3,(2,1,1),(0,-1,-1.4),1.1); chains('chA',(0,13.4,6.6),(0,3.4,3.7),0); light((.6,.8,1),(0,2.4,10),1100*z); cam_((1.4-1.2*k,-5.0+.6*k,2.0),(0,3.4,L(4.6,6.0,z)),27,-6+6*k,.03*z)
@shot(sg(110),'chamber','void',[('boom',.1),('honk',.2)])
def _(u,d,k,t):                                                   # shouting, straining forward, turns to Rina
    f=t-sg(112); q=ss(f/.25); put(noah,(-.4,2.6,0),L(-6,52,q),mouth='grit',aR=(L(70+16*math.sin(t*12),40,q),L(40,30,q)),aL=(L(70-16*math.sin(t*12),110,q),40),lean=18+3*math.sin(t*14),lR=34,lL=-8,head=(L(-6,-10,q),6*math.sin(t*10))); shade.put(1,(-.8,5.0,0),0,1.55,12,1.2,t); chains('chA',(0,13.4,6.6),(-.4,3.2,3.7),0); G((5.2,7.4,0),-20,1.3,t,1); light((.65,.75,1),(-2,-.6,6),380); cam_((1.0-.9*k,-2.8+.3*k,3.2),(0,2.7,4.4),30,-5+6*k,.03)
@shot(sg(113),'chamber','void',[('stamp',.05)])
def _(u,d,k,t):                                                   # "Think!" fist to temple, then points at her
    o=talk(t); z=ss((t-sg(115))/.2); q=ss((t-sg(116))/.18); put(noah,(-2.0,2.6,0),L(20,46,q),mouth='grit' if o>.35 else '',aR=(L(L(134+10*math.sin(t*22),74,z),40,q),L(L(-28,-46,z),30,q)),aL=(L(L(30,50,z),102,q),L(L(30,40,z),0,q)),lean=16,lR=30,lL=-12,head=(-6,6*math.sin(t*9))); shade.put(1,(-3.0,5.0,0),20,1.5,12,1+.3*z*pulse(t,12),t); put(rina,(2.4,4.8,2.4+.2*math.sin(t*5)),-30,1,wide=1.3,aR=(14,128),aL=(14,128),lR=24*math.sin(t*8),lL=-24*math.sin(t*8),head=(2,-16)); H,K_=hand(rina),hand(rina,True); chains('chL',(-2.0,9,12),tuple(H)); chains('chR',(7,9,12),tuple(K_)); light((1,.72,.3),(3.4,2.0,8),520); light((.65,.75,1),(-3,-.4,6),380,True); cam_((-.4+1.0*k,-6.4+.8*k,2.2),(.1,3.4,5.2),28,5-6*k,.03)
@shot(sg(117),'chamber','void',[('chain',.1),('growl',.4),('shimmer','her teeth')])
def _(u,d,k,t):                                                   # Rina strains; gold starts running down the chains
    a=math.sin(t*16); z=ss(k*1.2); put(rina,(.12*a,4.6,2.4+.3*z),L(12,-4,k),1,wide=L(1.2,.9,z),mouth='flat',op=.35,aR=(20+4*a,L(150,112,z)),aL=(20-4*a,L(150,112,z)),lean=L(12,-4,z),head=(L(10,-6,z),5*a),lR=20+10*math.sin(t*7),lL=-10); H,K_=hand(rina),hand(rina,True); chains('chL',(-5,8,12),tuple(H)); chains('chR',(5,8,12),tuple(K_)); G((0,7.4,0),0,1.5,t,1.1+.3*z*pulse(t,12),aR=(120*z,50),aL=(120*z,50)); B_['gold'].set((t*1.1)%1.0,(0,4.6,7.4),3,4,(4,.6,2),life=1); light((1,.72,.3),(1,1.2,9),260+160*z); cam_((-1.0+.8*k,-.6+.5*k,5.0),(0,4.8,6.6),31,-4,.03+.04*z)
@shot(sg(118),'chamber','void',[('boom',.1),('choir',.1)])
def _(u,d,k,t):                                                   # "It shares it!" burst of gold
    z=ss(u/.12); put(rina,(0,4.4,2.7),0,1,wide=1.35,mouth='flat',op=.9,aR=(0,L(112,78,z)),aL=(0,L(112,78,z)),lean=-6,head=(-10,4*math.sin(t*20))); H,K_=hand(rina),hand(rina,True); chains('chL',(-7,8,9),tuple(H)); chains('chR',(7,8,9),tuple(K_)); G((0,7,0),0,1.65,t,1.4,aR=(90,70),aL=(90,70),head=(-10,0)); bO.set(u-.05 if u>.05 else None,(0,5.2,7),.7,False,False); B_['gold'].set(u-.05,(0,4,7),6,4); light((1,.74,.32),(1,1.0,9),420); cam_((.6-.6*k,-2.4+.5*k,4.6),(0,4.6,7.0),32,4,hit(u-.05,.2))
@shot(sg(119),'chamber','void',[('riser',0),('drone',.1)])
def _(u,d,k,t):                                                   # six hands go up; the light above them turns to a hammer
    z=ss(u/.8); [HC(i,(x,8+abs(x)*.2,2.0+.6*z),-x*4,1.4,t*3,aR=(L(30,158,z),L(30,16,z)),aL=(L(30,158,z),L(30,16,z)),lean=-10*z,head=(8,0)) for i,x in enumerate((0,-4.6,4.6))]; [show('wave%d'%i,(0,7,15.5+.2*i),(90+14*math.sin(t*3+i),0,0),(1+3.4*z)*(1-.18*i)) for i in range(4)]; light((.85,.93,1),(0,5.6,14),600+3600*z); [put(c,(x,.8,0),180,.9,aR=(130*z,30),aL=(130*z,30),lean=-12*z,head=(-24,0),lR=20,lL=-20) for c,x in((noah,-2),(rina,2))]; cam_((-1.8+1.6*k,-8.4,1.2),(0,7,L(6,8.6,z)),24,5-4*k,.02+.07*z)
@shot(sg(120),'chamber','void',[('hush',0),('heart',.2)])
def _(u,d,k,t):                                                   # lowers his head, sets his feet
    z=ss(u/.5); put(noah,(0,2.4,0),L(40,66,z),mouth='grit' if z>.5 else '',aR=(L(40,-40,z),24),aL=(L(40,70,z),20),lean=L(4,34,z),lR=L(10,-44,z),lL=L(-10,56,z),drop=.5*z,head=(L(0,-26,z),L(0,-16,z))); shade.put(1,(-1.8,4.0,0),L(40,66,z),1.45,13,1.2,t,lean=30*z,aR=(-40*z,24),aL=(70*z,20)); chains('chA',(-9,9,6.6),(-.4,2.8,3.4),0); light((1,.74,.32),(6,.4,5),900*z+200); light((.6,.7,1),(-2,-1.6,5),300,True); cam_((.6-.4*k,-5.0+1.0*k,2.4),(.2,2.6,3.9),28,-5+4*k)
@shot(sg(121),'chamber','void',[('whoosh',0),('chain',.1),('riser',.6)])
def _(u,d,k,t):                                                   # lunges into her golden light
    q=ss(u/1.5); X=L(-6,1.4,q); put(noah,(X,4.0,.5*math.sin(3.14*min(1,u/1.6))),80,mouth='grit',**mix(run(t),dict(aR=(150,-6),aL=(104,6),lR=-40,lL=60,lean=52,head=(-40,0)),ss((u-.7)/.3))); shade.put(1,(X-2.0,5.6,0),80,1.5,14,1.3,t,lean=40,aR=(140,0),aL=(110,0),lR=-40,lL=50); aS.set(True,(X-2.0,5.8,0),t,1.6); put(rina,(5.4,4.4,1.6*(1-q)+.4),-56,1,wide=1.3,mouth='flat',op=.7,aR=(96,-10),aL=(L(140,100,q),10),lean=10,head=(0,-6)); G((6.8,6.2,0),-50,1.5,t,1.35,aR=(100,0),aL=(100,0)); light((1,.75,.35),(4.6,2.4,6),1600); light((.6,.7,1),(X-1,1.4,6),500,True); cam_((X*.5+.4,-6.6+.6*k,2.6),(X*.5+1.3,4.2,4.6),25,L(9,-4,k),.06)
@shot(sg(122),'chamber','void',[('boom',.15),('smash',.15),('bang',.2)])
def _(u,d,k,t):                                                   # the two shadows crash together
    f=u-.18; z=ss(u/.18); shade.put(1,(L(-7,-3.0,z),6,0),L(80,48,z),1.8,15,1.3,t,lean=18,aL=(100,-6),aR=(30,40)); G((L(7,3.0,z),6,0),L(-80,-48,z),1.7,t,1.35,lean=18,aR=(100,-6),aL=(30,40)); bO.set(f if f>0 else None,(.8,4.6,7),1.1,True,False); bW.set(f if f>0 else None,(-.8,4.6,7),1.1,True); B_['gold'].set(f,(0,4.6,7),9,6); B_['silver'].set(f,(0,4.6,7),9,6); light((1,.9,.75),(0,3,7),1200+4200*hit(f,1,4)); cam_((1.4-1.2*k,-9.6,2.0),(0,6,6.0),24,-6+6*k,hit(f,.6))
@shot(sg(123),'chamber','void',[('shimmer',0),('whoosh',.2)])
def _(u,d,k,t):                                                   # silver and gold streams spiral
    f=t-sg(123); a=t*3.2; [hide(e,False) for e in()]; shade.put(1,(-2.7,6,0),46,1.55,14,1.25,t,aR=(30+12*math.sin(t*7),40),aL=(96-12*math.sin(t*7),0),lean=10); G((2.7,6,0),-46,1.45,t,1.3,aR=(96+12*math.sin(t*7),0),aL=(30-12*math.sin(t*7),40),lean=10); B_['silver'].set((t*1.1)%.9,(-2+math.cos(a),4.6,4+math.sin(a)*2),3,-7,(1,.5,1),(4,0,1),.9); B_['gold'].set((t*1.1+.4)%.9,(2-math.cos(a),4.6,4-math.sin(a)*2),3,-7,(1,.5,1),(-4,0,1),.9); light((.7,.8,1),(-2,2.6,6),650); light((1,.75,.35),(2,2.6,6),650,True); cam_((-1.0+1.6*k,-7.4+.5*k,2.0),(0,5.6,5.8),25,7-10*k,.03)
@shot(sg(126),'chamber','void',[('clang',.15),('stamp',.2)])
def _(u,d,k,t):                                                   # hands lock: Noah and Rina, grip
    z=ss(u/.16); put(noah,(-1.6,3,0),58,mouth='grit',aL=(L(40,118,z),L(20,4,z)),aR=(20,30),lean=10*z,lR=-20,lL=26,head=(-6,-20)); put(rina,(1.6,3,0),-58,1,wide=1.1,mouth='grin',op=.4,aR=(L(40,118,z),L(20,4,z)),aL=(20,30),lean=10*z,lR=26,lL=-20,head=(-6,20)); bW.set(u-.14 if u>.14 else None,(0,2.6,5),.4,False,False); shade.put(1,(-3.2,5.6,0),40,1.6,14,1.3,t); G((3.2,5.6,0),-40,1.5,t,1.3); light((1,.86,.6),(0,1.6,6.4),520); cam_((.6-.6*k,-4.2+.6*k,3.2),(0,3,4.8),30,-5,hit(u-.14,.18))
@shot(sg(127),'chamber','void',[('riser',0),('ping','fused'),('boom','fused')])
def _(u,d,k,t):                                                   # cracked silver + half gold rise and FUSE
    f=t-at('fused right'); z=ss((f+.5)/.5); r_=L(3.4,0,z); a=u*2.4; [put(c,(x,4.6,0),-x*16,.95,aR=(150 if x>0 else 30,10),aL=(150 if x<0 else 30,10),lean=-8,head=(-24,0),**(dict(mouth='grit') if c is noah else dict(mouth='flat',op=.5))) for c,x in((noah,-1.7),(rina,1.7))]
    if f<.04: show('hsilv',(-r_*math.cos(a),4.4+r_*math.sin(a)*.4,8.8),(16,0,200*t),2.0); show('hgold',(r_*math.cos(a),4.4-r_*math.sin(a)*.4,8.8),(16,0,200*t+0),2.0)
    else: show('fullcrown',(0,4.4,8.4),(16,0,170*t),.74*back(min(1,f/.25)+.0)+.001)
    bO.set(f if f>0 else None,(0,4,9),1.0,False,False); B_['gold'].set(f,(0,4.2,9),7,4); B_['silver'].set(f,(0,4.2,9),7,4); light((1,.88,.62),(0,2.8,11),500+900*z+2400*hit(f,1,3)); cam_((1.6-1.6*k,-6.2,1.6),(0,4.4,L(6.2,7.2,z)),26,-7+7*k,hit(f,.35))
@shot('into one complete','chamber','void',[('choir',0),('shimmer','spinning')])
def _(u,d,k,t):                                                   # orbit the whole crown
    a=R(-140+110*ss(k)); show('fullcrown',(0,4.4,9),(10*math.sin(t),8*math.cos(t),200*t),.95); [show('wave%d'%i,(0,4.4,9.6),(70+30*math.sin(t*1.4+i*2),40*math.cos(t+i),0),2.4+.5*i) for i in range(3)]; B_['gold'].set((t*.8)%1.3,(0,4.4,9),3,-2,life=1.3); B_['silver'].set((t*.8+.6)%1.3,(0,4.4,9),3,-2,life=1.3); [put(c,(x,4.6,0),0,.95,aR=(150,10),aL=(150,10),head=(-24,0)) for c,x in((noah,-1.6),(rina,1.6))]; light((1,.9,.65),(2,1.6,12),620); light((.65,.75,1),(-2,7,11),620,True); cam_((8.2*math.cos(a),4.4+8.2*math.sin(a),8.0+2.6*k),(0,4.4,8.8),29,-9+12*k)
@shot(sg(128),'chamber','void',[('glass',.25),('smash',.3),('boom',.3)])
def _(u,d,k,t):                                                   # chains burst
    f=u-.3; z=ss((f+.12)/.12); put(noah,(-1.5,3,0),10,mouth='grit',aR=(L(60,96,z),L(-40,70,z)),aL=(L(60,96,z),L(-40,70,z)),lean=L(16,-10,z),head=(L(8,-10,z),0),lR=16,lL=-16); put(rina,(1.6,3,0),-10,1,wide=1.2,mouth='flat',op=.9*z,aR=(L(130,96,z),L(-20,70,z)),aL=(L(130,96,z),L(-20,70,z)),lean=-8*z,lR=16,lL=-16)
    if f<0: chains('chA',(-7,9,8),(-1.5,2.5,3.7)); chains('chL',(-2,9,12),tuple(hand(rina))); chains('chR',(7,9,12),tuple(hand(rina,True)))
    B_['link'].set(f,(0,2.6,4.4),7,10,(3,.6,1)); B_['gold'].set(f,(0,2.4,4.4),6,9); bO.set(f if f>0 else None,(0,2.6,4.2),.8,False,False); show('fullcrown',(0,4.6,8.2),(12,0,240*t),.62); light((1,.88,.62),(0,.8,7.4),700+1800*hit(f,1,4)); cam_((-1.2+1.0*k,-5.4+.6*k,2.2),(0,3,4.8),28,5-6*k,hit(f,.35))
@shot(sg(129),'chamber','void',[('freeze',.1),('hush',.3)])
def _(u,d,k,t):                                                   # the Council recoil, stock still for a beat
    z=ss((u-.1)/.2); e=min(u,.4)+max(0,u-1.5); [HC(i,(x,7+abs(x)*.2+1.2*ss((u-1.5)/.8),2.0-.4*z),-x*4,1.35,sg(129)+e,aR=(L(158,54,z),L(16,34,z)),aL=(L(158,54,z),L(16,34,z)),lean=-12*z,head=(-14*z,2*math.sin(t*36)*z)) for i,x in enumerate((0,-4.6,4.6))]; light((1,.86,.6),(1.5,1.6,5),420*z); cam_((1.4-1.4*k,-5.8+.4*k,3.6),(0,7,6.8),25,-4)
@shot('for the very first','chamber','void',[('tick',.1),('tick',.8)])
def _(u,d,k,t):                                                   # a crack crawls across the leader's mask as he backs away
    y=5+1.8*k; HC(0,(0,y,1.4),8*math.sin(t*3),1.3,t*.3,aR=(58+3*math.sin(t*30),26),aL=(58-3*math.sin(t*30),26),lean=-8,head=(-2+2*math.sin(t*34),18*math.sin(t*4))); HC(1,(-4.6,y+3,1.6),20,1.2,t,aR=(56,26),aL=(56,26),lean=-8); HC(2,(4.6,y+3,1.6),-20,1.2,t,aR=(56,26),aL=(56,26),lean=-8); B_['frost'].set((u*1.2)%.9 if u>.6 else -1,(.5,y-1.2,7.2),.7,8,life=.9); light((1,.86,.6),(1.4,.6,5),420); cam_((-.8+.9*k,-1.6+.4*k,6.2),(0,5.6,7.0),34,5-3*k,.02)
@shot(sg(130),'chamber','void',[('rise',0),('boom','at once')])
def _(u,d,k,t):                                                   # everyone's shadow rises together
    z=eo((u-.1)/.9); A_=((noah,-1.1,3.0,shade),(rina,1.2,3.0,None),(toby,-5.4,4.6,tsh),(maya,-3.3,3.8,msh),(kade,3.4,3.8,ksh),(claire,5.5,4.6,clsh))
    for i,(c,x,y,s_) in enumerate(A_):
        put(c,(x,y,0),-x*2.4,.92,**(dict(mouth='grit') if c is noah else dict(wide=1.2)),aR=(30+50*z,40),aL=(30+50*z,40),lean=6,head=(-6,6*math.sin(t*4+i)),lR=12,lL=-12)
        if s_ is shade: shade.put(1,(x-.2,6.6,0),0,1.7,13,1.2,t,aR=(60,50),aL=(60,50))
        elif s_ is None: G((x+.3,6.8,0),0,1.6,t,1.25,aR=(60,50),aL=(60,50))
        elif z>.03: BS(s_,(x*1.12,7.4,-7.4*(1-z)),-x*2,1.55,aR=(30+60*z,44),aL=(30+60*z,44),side=3*math.sin(t*3+i),head=(-4,0))
    show('fullcrown',(0,6.4,12.6),(10,0,160*t),.8); light((1,.88,.62),(0,2.6,10),1300); light((.5,.3,1),(0,10,5),1000*z,True); cam_((1.6-1.4*k,-10.4+1.0*k,1.4),(0,5,L(4.4,6.8,z)),25,-6+5*k,.04*z)
@shot(sg(131),'chamber','void',[('roar',.3),('fire',.2),('boom',.6)])
def _(u,d,k,t):                                                   # lion x3
    z=back((u-.2)/.6); lion.put((.6,8.4,0),L(-14,6,k),L(1.0,2.5,z),t,ss((u-.5)/.3),0,.1*(1-z),8*math.sin(t*3)); put(kade,(-2.4,2.0,0),14,1,mouth='grin',op=.8,aR=(L(40,166,z),10),aL=(40,40),lean=-6,head=(-14,L(0,-20,z))); B_['gold'].set((t*1.1)%1.1,(.6,7,5),5,-3,(5,1,3),life=1.1); light((1,.4,.06),(-3,1,8),800*z); cam_((1.6-1.6*k,-9.4,L(1.4,4.6,z)),(0,6,L(4,6.4,z)),24,5-6*k,.05*z+hit(u-.55,.15))
@shot(sg(132),'chamber','void',[('riser',0),('choir',.5),('shimmer','entire')])
def _(u,d,k,t):                                                   # hexagon wall of sunlight sweeps out
    show('sunwall',(0,8.4,0),(0,0,0),1.25); [setattr(e,'scale',(max(.001,back(ss((u*2.6-rr*.32)/.5))),)*3) for e,rr in hexs]; put(claire,(0,3.0,0),0,1.04,wide=1.1,mouth='grin',op=.6,aR=(L(30,100,ss(u/.4)),L(-30,64,ss(u/.4))),aL=(L(30,100,ss(u/.4)),L(-30,64,ss(u/.4))),lean=L(16,-8,ss(u/.4)),head=(-10,8*math.sin(t*3)),lR=16,lL=-16); clsh_=BS(clsh,(0,5.4,0),0,1.4,aR=(100,60),aL=(100,60)); light((1,.72,.28),(0,5.6,7),1600*ss(u/.6)); cam_((-1.8+1.6*k,-5.0-2.6*k,1.6+.6*k),(0,6,5.4),26,6-6*k,.03)
@shot(sg(133),'chamber','void',[('choir',.1),('heart',.6),('heart',1.4)])
def _(u,d,k,t):                                                   # Mom's own shadow flickers back
    z=ss((u-.5)/.5)*(1 if int(t*16)%7 else .4); MOM(t,(0,6,0),0,True,wide=1.3,mouth='flat',op=.4,aR=(40,60),aL=(40,60),lean=2,head=(-8,L(0,34,ss((u-1.2)/.5)))); BS(esh,(0,8.4,-6*(1-z)),0,1.6,aR=(30+20*math.sin(t*3),40),aL=(30-20*math.sin(t*3),40),head=(10,6*math.sin(t*3))); B_['silver'].set((t*.9)%1.2,(0,7.6,1),3,-5,(3,1,1),life=1.2); light((.75,.86,1),(0,7,6),1200*z); light((1,.8,.5),(1.6,2.4,6),300,True); cam_((1.6-1.6*k,-3.0+.4*k,2.2),(0,7,5.0),28,-6+5*k)
@shot('just long enough to','chamber','void',[('chain',.2),('smash','snap'),('glass','snap')])
def _(u,d,k,t):                                                   # shadow and mother pull as one: SNAP
    f=t-at('snap the'); z=ss((f+.12)/.12); a=math.sin(t*20)*(f<0); pr=dict(aR=(L(60,8,z)+3*a,L(20,118,z)),aL=(L(60,8,z)-3*a,L(20,118,z)),lean=L(20,-10,z),head=(L(12,-14,z),0),lR=16,lL=-16); MOM(t,(0,6,.0),0,f<0,mouth='grin' if f>.3 else 'flat',op=.8,wide=1.2,**pr); BS(esh,(0,8.4,0),0,1.65*(1-.9*ss((f-1.0)/.5)),**pr); B_['link'].set(f,(0,5,5),7,10,(5,.6,1)); B_['silver'].set(f,(0,6,6),7,4); bW.set(f if f>0 else None,(0,5,4.6),.9,False,False); light((.8,.9,1),(0,3.4,7),600+2600*hit(f,1,3)); cam_((-1.4+1.4*k,-2.6,1.8),(0,6.6,5.2),29,5-5*k,hit(f,.35))
@shot(sg(134),'chamber','void',[('whoosh',.1),('ping',.4)])
def _(u,d,k,t):                                                   # one hand each
    a=ss(u/.35); b=ss((t-sg(135))/.35); put(noah,(-1.5,3,0),4,mouth='grit',aR=(18,20),aL=(L(20,0,a),L(16,158,a)),lean=-2,head=(-10*a,-8),lR=14,lL=-14); put(rina,(1.5,3,0),-4,1,mouth='grin',op=.2,aR=(L(20,0,b),L(16,158,b)),aL=(18,20),lean=-2,head=(-8*b,8),lR=14,lL=-14); show('fullcrown',(0,3.4,8.6),(12,0,200*t),.72+.1*b); shade.put(1,(-2.4,6,0),0,1.6,13,.01,t,aL=(160*a,8),aR=(20,20)); G((2.4,6,0),0,1.5,t,0,aR=(160*b,8),aL=(20,20)); light((1,.88,.62),(0,1.6,10),900); cam_((.9-.9*k,-6.6+.5*k,1.4),(0,3.4,5.8),27,-5+5*k)
@shot(sg(136),'chamber','void',[('boom',.1)])
def _(u,d,k,t):                                                   # Noah speaks, walking at them
    o=talk(t); put(noah,(-.3,3.4-1.2*k,0),L(12,-4,k),mouth='grit' if o>.4 else '',aL=(166,8),aR=(L(60+22*math.sin(t*6),96,ss((u-1.6)/.3)),L(24,-6,ss((u-1.6)/.3))),lean=8+4*o,head=(-6,10*math.sin(t*4)),lR=18*math.sin(t*6),lL=-18*math.sin(t*6)); shade.put(1,(-.6,6.2,0),0,1.8,14,1.2,t,aL=(150,10),aR=(60,40)); put(rina,(2.8,5.0,0),-10,1,aR=(0,158),aL=(20,20),head=(-6,8)); light((1,.88,.62),(.8,1.0,8.6),700); cam_((-1.3+1.2*k,-3.6+.6*k,2.6),(0,3,4.8),30,6-6*k)
@shot('shadows had to obey','chamber','void',[('stamp',.2),('stamp',.7)])
def _(u,d,k,t):                                                   # over his shoulder: the masks look small now
    put(noah,(-2.2,.6,0),196,1.05,aR=(98+4*math.sin(t*7),0),aL=(160,10),lean=8,head=(0,-8)); [HC(i,(x,9,1.4*(1-k)),-x*4,1.05,t*.4,aR=(80,-30),aL=(80,-30),lean=-12,head=(4,10*math.sin(t*5+i))) for i,x in enumerate((.6,-3.0,4.2))]; light((1,.88,.62),(.6,4.6,7),1300); cam_((1.6-1.0*k,-5.4+.5*k,4.4),(.2,7,4.2),28,-4)
@shot(sg(137),'chamber','void',[('heart',.1),('boom',.9),('choir',1)])
def _(u,d,k,t):                                                   # one pulse
    f=t-at('pulsed once'); z=hit(f,1,2.2); show('fullcrown',(0,4.4,8.6),(14,0,L(200,60,ss(k))*t*.0+u*160),.9*(1+.28*z)); [show('wave%d'%i,(0,4.4,9.2),(90,0,0),.5+8*max(0,f-.14*i)) for i in range(4)] if f>0 else None; [put(c,(x,4.4,0),0,1,aR=(0,158 if x>0 else 16),aL=(0,158 if x<0 else 16),head=(-14,0),lean=-4+2*math.sin(t*4)) for c,x in((noah,-1.5),(rina,1.5))]; light((1,.90,.68),(0,2.4,11),700+3000*z); B_['gold'].set(f,(0,4.4,9),4,-1,life=2.2); cam_((-1.0+1.2*k,-5.6+.8*k,3.0),(0,4.4,7.2),29,-4+5*k,.1*z)
@shot(sg(138),'chamber','void',[('stamp',.05),('riser',.4)])
def _(u,d,k,t):                                                   # "No more ranks."
    z=ss((u-.75)/.25); put(noah,(0,2.4,0),0,mouth='grit' if talk(t)>.4 else '',aR=(L(60,176,z),L(-20,6,z)),aL=(L(30,20,z),30),lean=L(12,-6,z),head=(L(4,-12,z),3*math.sin(t*5))); shade.put(1,(0,4.8,0),0,1.6,16,1.25,t); light((1,.88,.62),(1,-.4,7),420); cam_((-.5+.5*k,-1.6+.3*k,3.7),(0,2.4,4.6),34,-5+5*k,.02+.06*z)
@shot(sg(139),'chamber','void',[('boom',.1),('slam',.12),('riser',.2)])
def _(u,d,k,t):                                                   # the blast goes straight up
    f=u-.1; z=ss(f/.18); show('shock',(0,5,0),(0,0,90*t),(1.5*z*(1+.12*math.sin(t*40))+.001,)*2+(1,)); [show('wave%d'%i,(0,5,.3+((u*22+i*7)%34)),(90,0,0),2.2+.6*i) for i in range(5)]; [put(c,(x,3.6,0),-x*4,.96,aR=(0,150),aL=(0,150),head=(-14,0),lean=-4) for c,x in((noah,-1.9),(rina,1.9))]; [HC(i,(x,10,0),-x*3,1.1,t,aR=(130,-20),aL=(130,-20),lean=-20) for i,x in((1,-5),(2,5))]; bO.set(f if f>0 else None,(0,4.4,.4),1.2,True); B_['gold'].set((t*1.2)%.9,(0,5,2),5,-30,(2,2,1),life=.9); light((1,.92,.72),(0,1.6,8),2400); cam_((2.0-1.8*k,-9.4,1.0),(0,5,L(5.4,9.5,k)),23,-6+5*k,.25*math.exp(-u*1.2)+.05)
@shot('straight upward through','street','burn',[('boom',.5),('riser',0)])
def _(u,d,k,t):                                                   # from the street: a pillar of light spears the ring
    f=u-.5; z=ss(f/.12); amb('burn',.7+.6*z); RING(t,(0,56,38),-20,1.6,True,30); show('shock',(0,54,-2),(0,0,60*t),(2.4*z+.001,)*2+(1,)); [put(c,(x,y,0),180,1,aR=(L(20,150,z),-14),aL=(16,20),lean=-10-6*z,head=(-24,6*math.sin(t*4+i))) for i,(c,x,y) in enumerate(((dad,-1.4,2.4),(stu[1],2.2,4),(stu[2],-4.4,6)))]; light((1,.92,.72),(0,30,20),9000*z); bO.set(f if f>0 else None,(0,46,36),4,False,False); cam_((1.6-1.6*k,-8.4,1.1),(0,20,12),21,-6+5*k,.35*hit(f,1,2))
@shot('shattering the High','street','night',[('smash',.1),('glass',.3),('thunder',.2)])
def _(u,d,k,t):                                                   # the ring comes apart
    f=u-.15; show('skyring',(0,56,40),(-20,0,t*10),1.6*max(.001,1-ss(f/.35)*.999)); [hide(e,True) for e in bolts]; B_['obs'].set(f,(0,44,32),16,9,(34,6,10),life=2.6); B_['gold'].set(f*.7,(0,20,16),8,4,(16,6,6),life=2); show('shock',(0,54,-2),(0,0,60*t),(2.4*(1-ss(f/1.2))+.001,)*2+(1,)); bW.set(f if f>0 else None,(0,48,36),5,False); light((1,.92,.75),(0,26,22),8000*math.exp(-max(0,f)*1.6)); put(dad,(0,3,0),180,1.06,aR=(150,30),aL=(150,30),head=(-26,0),lean=-12); cam_((-1.4+1.2*k,-7.4,1.0),(0,20,12.6),22,5-5*k,hit(f,.5))
@shot('into harmless rain','street','night',[('rain',0),('shimmer',.3)])
def _(u,d,k,t):                                                   # sparkling rain: kids hold out their hands
    [B_[n_].set((t*.55+o)%1.8,(0,y,13),1.2,7,(9,7,3),(0,0,-3),1.8) for n_,o,y in(('silver',0,5),('gold',.9,6),('shardb',.5,9))]; [put(c,(x,y,0),r+30*math.sin(t*2+i)*(i%2),1,mouth='grin',op=.5*pulse(t+i,12),aR=(16,104+16*math.sin(t*5+i)),aL=(16,104-16*math.sin(t*5+i)),head=(-14,14*math.sin(t*3+i)),drop=-.35*abs(math.sin(t*6+i))) for i,(c,x,y,r) in enumerate(((dad,-1.7,4.4,10),(stu[1],1.8,3.8,-10),(stu[2],4.4,7,-16),(stu[4],-4.6,8,16)))]; light((.75,.86,1),(0,-1,9),900); cam_((1.4-1.4*k,-5.6+.5*k,1.4),(0,5,5.0),26,-5+4*k)
@shot(sg(140),'chamber','void',[('crack',.3),('smash',1.1),('thud',1.2)])
def _(u,d,k,t):                                                   # masks split, scared faces behind them
    f=u-.95; g=max(0,f)
    for i,x in enumerate((0,-4.0,4.0)):
        h=max(0,g-.12*i); HC(i,(x,6+abs(x)*.25,max(0,1.0-2.4*u)),-x*3,1.2,t,mask=h<=0,halo=h<=0,aR=(L(20,62,ss(h/.2)),L(16,34,ss(h/.2))),aL=(L(20,62,ss(h/.2)),L(16,34,ss(h/.2))),head=(L(6,0,ss(h/.2))+2*math.sin(t*30),6*math.sin(t*6+i)),lean=-6)
        if h>0:
            for s_ in(0,1): show('mh%d%d'%(i,s_),(x+(s_*2-1)*(.34+1.5*h),5.0+abs(x)*.25-1.0*h,max(.18,5.7+1.6*h-9*h*h)),(-90*min(1,h*2),(s_*2-1)*120*min(1,h*1.4),0),1.2)
    B_['crumb'].set(g-.7,(0,4.6,.2),2.4,5,(5,.6,.1)); light((1,.88,.65),(1,1,6.4),620); cam_((-1.0+1.0*k,-3.6,3.2),(0,6,4.6),28,-5+4*k,hit(f,.14))
@shot(sg(141),'chamber','void',[('thud',.3),('thud',.45),('thud',.6)])
def _(u,d,k,t):                                                   # knees hit the floor
    for i,x in enumerate((0,-3.8,3.8)): z=ss((u-.15-.15*i)/.25); HC(i,(x,6+abs(x)*.25,0),-x*3,1.15,t,mask=False,halo=False,drop=.9*z,lR=70*z,lL=-24*z,lean=22*z,head=(18*z,8*math.sin(t*4+i)),aR=(L(100,20,z),L(-20,14,z)),aL=(L(100,20,z),L(-20,14,z)))
    [put(c,(x,1.0,0),180,1,aR=(18,18),aL=(18,18),head=(6,6*math.sin(t*2+i)),lR=8,lL=-8) for i,(c,x) in enumerate(((noah,-2.0),(rina,2.0)))]; B_['crumb'].set(u-.5,(0,5,.2),3,6,(5,1,.1)); light((1,.88,.65),(0,2.8,8),1100); cam_((1.2-1.2*k,-6.4+.6*k,L(3.6,2.4,k)),(0,5,3.6),27,4-4*k,hit(u-.35,.12))
@shot('their shadows finally just','chamber','void',[('shimmer',.1)])
def _(u,d,k,t):                                                   # plain flat shadow; he waves, it waves
    z=pulse(t,7); HC(0,(0,5,0),10,1.1,t,mask=False,halo=False,drop=.9,lR=70,lL=-24,lean=6,aR=(L(60,150,ss(u/.4))+14*math.sin(t*9),20),aL=(20,14),head=(4,34)); HC(1,(-4.2,7.4,0),20,1.05,t,mask=False,halo=False,drop=.9,lR=70,lL=-24,lean=20,head=(20,0)); light((1,.92,.78),(-3.4,1.0,5.6),1000); cam_((1.8-1.4*k,-2.4+.3*k,4.4),(.4,5.4,2.8),31,-5+5*k)
@shot(sg(142),'street','night',[('wind',0),('shimmer',.3)])
def _(u,d,k,t):                                                   # last scraps fade off the sky
    show('stars',(0,0,0)); B_['obs'].set(.6+u,(0,44,34),10,3,(40,6,8),life=3.2); put(noah,(-1.5,1.6,0),184,aR=(16,14),aL=(L(20,60,k),30),head=(-20-6*k,6*math.sin(t*2)),lean=-4-4*k); put(rina,(1.4,1.8,0),176,.98,aR=(30,20),aL=(16,14),head=(-24,-6*math.sin(t*2)),lean=-6); light((.75,.84,1),(0,10,18),1500); cam_((.8-.8*k,-7.4,1.4),(0,18,L(7.6,11,k)),23,-4+4*k)
@shot(sg(143),'street','night',[('choir',0),('shimmer',.6),('ping',1.6)])
def _(u,d,k,t):                                                   # tilt up into a full sky of stars; a shooting star
    show('stars',(0,0,0),(0,0,1.2*u)); q=(u-1.4)/.7
    if 0<q<1: show('slice',(L(26,-16,q),70,L(44,30,q)),(0,-19,0),(.05,.5,.35))
    [put(c,(x,y,0),180+r,1,aR=(L(20,130 if c is toby else 26,ss((u-1.4)/.3)),-6),aL=(20,20),head=(-26,8*math.sin(t*2+i)),lean=-8,side=3*math.sin(t*2+i)) for i,(c,x,y,r) in enumerate(((noah,-.9,2.0,0),(rina,1.3,2.2,0),(elena,-3.0,2.8,8),(toby,3.6,2.8,-8),(kade,-5.2,4.2,8),(maya,5.6,4.2,-8)))]; light((.75,.84,1),(0,8,16),1500); cam_((-1.4+1.6*k,-7.6-.6*k,1.0),(0,16,L(8,14,eo(k))),24,4-4*k)
@shot(sg(144),'shaft','void',[('rumble',0),('shimmer',.4)])
def _(u,d,k,t):                                                   # riding up: tired, happy, Mom in the middle
    shaft(t,-16); show('lift',(0,3,0)); [put(c,(x,y,.02+.05*abs(math.sin(t*7))),r,.88,**(dict() if c is noah else dict(mouth='grin',op=.3*pulse(t+i,9))),aR=(a_+6*math.sin(t*5+i),s_),aL=(b_-6*math.sin(t*5+i),-s_ if i<2 else 12),lean=2*math.sin(t*3+i),head=(-4,h_+7*math.sin(t*2.4+i)),side=2*math.sin(t*3+i)) for i,(c,x,y,r,a_,b_,s_,h_) in enumerate(((elena,0,2.0,0,40,40,20,0),(noah,-1.7,1.7,20,20,60,-20,14),(rina,1.8,1.7,-20,60,20,-20,-14),(claire,-3.1,3.4,12,20,20,12,0),(kade,3.3,3.4,-12,60,60,-40,0),(maya,.9,4.4,0,80,80,-20,0),(toby,-1.0,4.6,0,150,20,-10,0)))]; light((1,.84,.58),(0,-1.4,7),520+90*math.sin(t*14)); cam_((-2.0+2.2*k,-8.0+.7*k,3.4),(0,2.6,3.4),25,4-4*k,.012)
@shot(sg(145),'lamp','night',[('steps',0),('thud',.75),('clang','streetlamp')])
def _(u,d,k,t):                                                   # tackle-hug into the lamp post
    show('stars',(0,0,0)); f=u-.7; z=ss(f/.15); g=t-at('over a streetlamp'); X=L(.2,1.35,ss(f/.5)); s_=6*math.sin(t*8)*z; put(dad,(X,2.6,.0),L(-60,-66,z),1.08,wide=1+.3*(1-ss(f/.8)),mouth='grin',op=.6,aR=(L(100,82,z),L(20,-34,z)),aL=(L(100,82,z),L(20,-34,z)),lean=L(-6,-16+10*ss((f-.8)/.4),z),side=s_*.4,lR=14,lL=-14,head=(6,34*z+6*math.sin(t*5))); put(elena,(L(-7,X-1.25,ss(u/.72)),L(1.2,2.9,ss(u/.72)),.35*z+.12*abs(math.sin(t*7))*z),L(72,66,z),1,**mix(run(t),dict(aR=(88,-34),aL=(88,-34),lean=20,lR=-40,lL=-56+8*math.sin(t*9),head=(-4,-34)),z),mouth='grin',op=.4); [put(c,(x,y,0),r,1,**({} if c is noah else dict(mouth='grin',op=.7)),aR=(150+14*math.sin(t*12+i),10),aL=(150-14*math.sin(t*12+i),10),drop=-.3*abs(math.sin(t*8+i))) for i,(c,x,y,r) in enumerate(((noah,-3.0,6.4,-10),(toby,5.4,6.4,-14)))]; light((1,.75,.42),(1.4,1.0,9),1100); cam_((-1.6+1.4*k,-7.4+.7*k,3.0),(.4,2.8,4.4),27,-5+5*k,hit(f,.14))
@shot(sg(146),'lamp','night',[('whimper',.2)])
def _(u,d,k,t):                                                   # Claire, both sleeves
    q=math.sin(t*10); put(claire,(0,2.2,0),L(-8,6,k),1.02,mouth='grin',op=.35*pulse(t,11),aR=(L(118,40,ss(2.2*math.sin(t*4.2)))+4*q,-34),aL=(L(40,118,ss(2.2*math.sin(t*4.2)))-4*q,-34),lean=4+2*math.sin(t*6),head=(8,6*math.sin(t*5)),side=2*math.sin(t*4)); B_['tear'].set((u*1.5)%.7,(0,1.0,4.3),.9,9,(.8,.1,.1),life=.7); show('stars',(0,0,0)); light((1,.75,.42),(1.6,-1.6,6.4),200); put(maya,(3.2,3.8,0),-40,.98,aR=(80,10),aL=(20,14),mouth='grin',op=.2,head=(0,20),lean=8); cam_((.8-.8*k,-3.4+.4*k,3.8),(.1,2.2,4.4),31,-3)
@shot(sg(147),'depot','innight',[('hush',0),('shimmer','smiling')])
def _(u,d,k,t):                                                   # Rina swings in on the railing and smiles
    z=ss((u-.9)/.4); show('lift',(0,7.0,.2)); put(rina,(-.2,2.6,0),L(-34,-10,ss(u/1.2)),1,mouth='grin' if z>.4 else 'flat',op=.15*z,aR=(L(20,60,ss(u/.8)),64),aL=(L(20,60,ss(u/.8)),64),lean=-12+3*math.sin(t*1.8),lR=L(0,30,ss(u/.8)),lL=4,head=(L(14,-6,z),L(-24,6,z)+5*math.sin(t*2)),side=4*math.sin(t*1.8)); G((1.6,4.8,0),-14,1.35,t,1,aR=(60,60),aL=(20,30),head=(0,16*math.sin(t*1.6)),side=4*math.sin(t*1.8)); light((1,.78,.45),(1.2,-.6,6.4),420); cam_((1.4-1.4*k,-4.6+.7*k,3.6),(.1,2.8,4.2),29,-4+4*k)
@shot("since she’d stepped",'garage','innight',[('rise',0),('boom',.35)])
def _(u,d,k,t):                                                   # flash back: out of the garage wall
    z=ss(u/1.0); amb('innight',.75); put(rina,(0,L(11.0,5.0,z),0),0,1,**walk(t,1.6,32)); [show('wave%d'%i,(0,10.7,4),(0,0,0),.6+((u*1.6+i*.33)%1)*4.2) for i in range(3)]; bO.set(u-.3 if u>.3 else None,(0,10,4),.6,False,False); light((1,.66,.2),(0,9.2,5),2400); put(toby,(-3.4,1.4,0),160,.98,aR=(150,30),aL=(150,30),lean=-14,head=(-6,0)); cam_((1.4-1.2*k,-3.0,1.6),(-.2,6,4.0),26,5-5*k,hit(u-.3,.14))
@shot(sg(148),'home','morn',[('birds',.1),('sizzle',.5)])
def _(u,d,k,t):                                                   # Saturday kitchen, all in motion
    show('plate',(2.4,1.0,3.16)); show('bacon',(2.4,1.0,3.25)); show('pancakes',(4.6,1.2,3.16)); put(toby,(2.4,3.8,0),0,.9,mouth='grin',op=.5*pulse(t,14),aR=(70+20*math.sin(t*9),-20),aL=(66,-20),head=(6,10*math.sin(t*5))); put(rina,(5.2,3.8,0),-10,.9,mouth='grin',op=.2,aR=(66,-20),aL=(66,-20),head=(4,20+8*math.sin(t*3))); put(dad,(-3.6,5.6,0),170,1.04,aR=(80+16*math.sin(t*10),0),aL=(40,20),lean=6,head=(0,14*math.sin(t*3))); put(elena,(L(-7,-1.8,ss(k*1.2)),2.6,0),L(80,20,ss(k*1.4)),1,mouth='grin',op=.4,**walk(t,1.4,24*(1-k))); put(noah,(.2,2.6,0),-30,.94,aR=(20,16),aL=(76,-6),head=(-2,-10),lean=4+3*math.sin(t*4)); light((1,.84,.58),(1,-1,8),520); cam_((-1.6+2.4*k,-8.0+.6*k,3.6),(.6,3,3.8),29,3-4*k)
@shot(sg(149),'home','morn',[('sizzle',0),('whoosh',.5),('fire','set a spatula'),('boing','on fire')])
def _(u,d,k,t):                                                   # flips a pancake... the spatula catches fire
    f=t-at('set a spatula'); z=ss(f/.25); q=max(0,min(1,(u-.5)/.8)); put(dad,(-1.4,2.4,0),L(10,-10,z),1.08,wide=1+.4*z,mouth='grin' if z<.3 else 'flat',op=.3+.6*z,aL=(56+(20*hit(u-.45,1,8)),26),aR=(L(56+16*math.sin(t*8),40+14*math.sin(t*26),z),L(10,84,z)),lean=L(6,-6,z),head=(L(6,-4,z),L(6,14,z)+6*math.sin(t*7)),lR=10*math.sin(t*12)*z); held('pan',dad,left=True,rot=(0,0,0),scale=1.0); p=hand(dad,True,-1.36); 
    if 0<q<1: show('pancakes',(p.x,p.y-1.9,p.z+.3+3.2*math.sin(3.14*q)),(720*q,0,0),.6)
    h=hand(dad); show('spatula',(h.x,h.y-.1,h.z),(L(20,-90,z),0,14*math.sin(t*18)*z),1.25); sp=Vector((h.x,h.y-.1,h.z+2.2))
    if f>.1: flame(sp,t,.34); light((1,.45,.08),(sp.x,sp.y-1,sp.z+.6),260)
    put(claire,(3.4,5.4,0),-24,1,wide=1+.3*z,aR=(150*z+10,-20),aL=(150*z+10,-20),mouth='flat',op=.8*z,lean=-6*z); cam_((.5-1.6*k,-7.4+.4*k,3.6),(-2.0,2.6,4.7),27,-4+5*k,.03*z)
@shot(sg(150),'home','morn',[('laugh',.1)])
def _(u,d,k,t):                                                   # Mom doubled over laughing
    a=math.sin(t*15); put(elena,(0,2.4,0),6,1.02,mouth='grin',op=.7+.3*a,aR=(60+6*a,-44),aL=(L(60,30,ss((u-.8)/.3)),L(-40,30,ss((u-.8)/.3))),lean=16+10*math.sin(t*7),head=(-8+10*math.sin(t*7),8*math.sin(t*4)),drop=.1*abs(a)); B_['tear'].set((u*1.3)%.7,(0,1.1,4.3),1.0,9,(.9,.1,.1),life=.7); put(dad,(-3.4,4.4,0),16,1.06,wide=1.3,aR=(150,20),aL=(40,30),head=(-10,0)); h=hand(dad); show('spatula',tuple(h),(-90,0,0),1.1); flame((h.x,h.y-.1,h.z+1.9),t,.3); light((1,.84,.58),(1.4,-1.6,6.8),130); cam_((.8-.8*k,-3.6+.3*k,3.8),(-.2,2.5,4.4),32,5-5*k)
@shot(sg(151),'home','morn',[('tick',0),('whoosh',.45),('boing',.6)])
def _(u,d,k,t):                                                   # hand darts in: bacon gone
    z=ss((u-.1)/.3); q=ss((u-.5)/.15); e=ss((u-.8)/.3); show('plate',(2.4,.9,3.16)); put(toby,(2.4,3.4,0),L(0,46,e),.92,wide=1+.35*e,mouth='flat',op=.8*e,aR=(L(70,40,e),L(-10,30,e)),aL=(L(66,100,e),L(-10,0,e)),head=(L(16,0,e),L(-30,4,e)),lean=6); put(rina,(5.3,3.2,0),L(-40,-24,q),.94,mouth='grin',op=.2+.5*e*pulse(t,14),aR=(L(L(20,74,z),126,q),L(L(0,-28,z),-16,q)),aL=(20,16),lean=L(18*z,-8,q),head=(L(10,-6,q),6*math.sin(t*6))); 
    if q<.05: show('bacon',(2.4,.9,3.26),(0,0,30),1.0)
    else: held('bacon',rina,rot=(80,0,20),scale=1.0)
    light((1,.84,.58),(4.6,-1.4,6),260); cam_((3.4+.6*k,-4.0+.4*k,4.4),(3.8,2.8,4.0),30,-4+3*k)
@shot('off Toby’s plate','home','morn',[('honk',.1),('steps',.2),('smash',1.7),('whoosh',2.2)])
def _(u,d,k,t):                                                   # chase round the table
    a=u*1.75-2.4; R_=lambda b:(3.6+3.5*math.cos(b),1.5+3.0*math.sin(b),0); H=lambda b:math.degrees(b)+180; put(rina,R_(a),H(a),.94,mouth='grin',op=.7,**run(t,aR=(160,10))); held('bacon',rina,rot=(80,0,0),scale=1.1); put(toby,R_(a-1.0),H(a-1.0),.92,wide=1.3,mouth='flat',op=.9,**run(t+.15,aR=(110,0),aL=(110,0),lean=26)); show('plate',(2.4,.9,3.16)); show('pancakes',(4.6,1.5,3.16+.04*abs(math.sin(t*16)))); put(noah,(-2.4,4.6,0),-34,.98,aR=(80,-30),aL=(40,-10),head=(0,-10+16*math.sin(t*2)),lean=-4); B_['crumb'].set((t*1.5)%.6,(R_(a)[0],R_(a)[1],.2),1.5,5,life=.6); light((1,.84,.58),(2,-3,8),600); cam_((1.2+1.4*k,-10.6+.4*k,L(6.4,5.0,k)),(3.3,1.6,3.1),29,5-7*k,.02)
@shot(sg(152),'class','in',[('slam',.2),('honk',.3)])
def _(u,d,k,t):                                                   # Kade slaps the lunch table
    f=(u-.2)%.85; z=1-ss(f/.1) if f<.4 else ss((f-.4)/.35); show('crate',(0,1.0,.0),(0,0,0),1.35); put(kade,(0,3.4,0),L(10,-10,k),1.04,mouth='flat',op=.8*talk(t),aR=(L(56,140,z),6),aL=(80+20*math.sin(t*7),30),lean=L(20,-4,z),head=(-4,14*math.sin(t*5))); [put(c,(x,2.4,0),-x*13,.92,**({} if c is noah else dict(mouth='grin',op=.6*pulse(t,16))),aR=(66,-20),aL=(66,-20),head=(-4,-x*6+6*math.sin(t*3+i)),lean=-4+4*math.sin(t*6+i)) for i,(c,x) in enumerate(((noah,-3.2),(toby,3.2)))]; B_['chip'].set(f if u>.2 else -1,(0,1.2,3),2.6,9,life=.8); cam_((-1.2+1.2*k,-5.8+.5*k,3.2),(0,2.8,4.0),29,-5+4*k,.08*hit(f,1,9))
@shot(sg(153),'class','in',[('scribble',.1),('rustle',.7),('ping','five')])
def _(u,d,k,t):                                                   # Notebook Number Five
    q=t-at('number five'); z=ss((q+.1)/.2); put(maya,(0,2.4,0),L(10,0,z),1,mouth='grin' if z>.5 else 'flat',op=.4*z,aR=(L(76+7*math.sin(t*34),96,z),L(-34+8*math.sin(t*27),-14,z)),aL=(L(70,96,z),L(-24,-14,z)),lean=L(20,4,z),head=(L(24,0,z),L(8*math.sin(t*9),0,z))); show('book5',(0,.55,L(2.9,3.7,z)),(L(-10,90,z),0,4*math.sin(t*6)*(1-z)),L(1.0,1.35,z)); [show('page',(1.6*math.sin(t*2),1,5),(60*t,0,0),.01)]; B_['sheet'].set((u*1.1)%1.0 if z<.5 else -1,(0,1.6,3.8),1.8,4,life=1); light((1,.9,.7),(1.4,-1,6),160); cam_((-.8+.8*k,-3.8+.4*k,4.0),(0,2,4.2),31,4-4*k)
@shot(sg(154),'yard','day',[('whoosh',.3),('ping',.9)])
def _(u,d,k,t):                                                   # two shadows high-five over two kids
    amb('day',.75); z=ss((u-.3)/.3); h=hit(u-.62,1,5); shade.put(1,(-2.2,5.2,0),50,1.5,9,1,t,aL=(L(20,140,z),0),aR=(20,24),lean=8*z); BS(ksh,(2.2,5.2,0),-50,1.5,aR=(L(20,140,z),0),aL=(20,24),lean=8*z); put(noah,(-1.9,2.2,0),40,aL=(L(20,132,z),0),aR=(16,14),lean=6*z,head=(0,-10)); put(kade,(1.9,2.2,0),-40,1.02,mouth='grin',op=.7,aR=(L(20,132,z),0),aL=(16,14),lean=6*z,head=(0,10)); bO.set(u-.62 if u>.62 else None,(0,1.6,6.0),.35,False,False); [put(stu[i],(x,11,0),-x*3,.95,aR=(150,10),aL=(150,10),drop=-.4*abs(math.sin(t*7+i))) for i,x in((1,-4),(2,0),(3,4))]; cam_((1.2-1.2*k,-7.0+.6*k,1.8),(0,3.4,5.0),26,-4+4*k,.1*h)
@shot('Now when your shadow','yard','day',[('rise',.2),('shimmer',1.0)])
def _(u,d,k,t):                                                   # a birthday kid's shadow stands up
    amb('day',.7); z=eo((u-.3)/.9); put(stu[4],(0,2.4,0),0,1,wide=1.2+.2*z,mouth='grin',op=.6*z,aR=(20+80*z,40),aL=(20+80*z,40),head=(-6,36*math.sin(t*2.4)),lean=-4*z,drop=-.3*abs(math.sin(t*8))*z); BS(tsh,(0,4.8,-6.2*(1-z)),0,1.5,aR=(20+30*z,30),aL=(20+30*z,30),head=(12*math.sin(t*2),0)); show('cake',(2.6,2.0,3.0)); show('crate',(2.6,2.0,0),(0,0,0),1.35); B_['gold'].set((t*.7)%1.4,(0,4.6,2),3,-3,(3,1,1),life=1.4); light((.5,.35,1),(0,6.6,4),700*z); cam_((-1.2+1.4*k,-6.4+.5*k,1.4),(.3,3,L(3.6,5.0,z)),27,-6+6*k)
@shot("it doesn’t ask",'yard','day',[('scratch',.3),('stamp',.5),('pop',.9)])
def _(u,d,k,t):                                                   # rank tags pop and vanish
    amb('day',.85); z=ss((u-.6)/.2); [show('tag'+l_,(x,2.0,6.0+.2*math.sin(t*4+i)),(0,40*math.sin(t*3+i),0),1.0*(1-ss((u-.5-.22*i)/.15))+.001) for i,(l_,x) in enumerate((('F',-2.4),('C',0),('S',2.4)))]; [B_[n_].set(u-.5-.22*i,(x,1.8,6),3,6) for i,(n_,x) in enumerate((('silver',-2.4),('spark',0),('gold',2.4)))]; [put(c,(x,3.6,0),-x*4,.96,mouth='grin',op=.5*pulse(t+i,13),aR=(L(20,150,z),14),aL=(L(20,150,z),14),head=(-8,8*math.sin(t*4+i)),drop=-.4*abs(math.sin(t*8+i))*z) for i,(c,x) in enumerate(((stu[1],-2.4),(stu[4],0),(stu[2],2.4)))]; cam_((1.0-1.0*k,-5.8+.4*k,2.4),(0,3,4.6),28,4-3*k)
@shot(sg(156),'yard','day',[('choir',0)])
def _(u,d,k,t):                                                   # shoulder to shoulder
    amb('day',.8); y=7-2.6*u*.8; W_=walk(t,1.3,24); [put(c,(x,y,0),0,1,**(W_ if c is noah else dict(W_,mouth='grin',op=.3))) for c,x in((noah,-3.0),(rina,1.0))]; shade.put(1,(-1.2,y+.2,0),0,1.0,9,1,t,**W_); G((2.8,y+.2,0),0,1.0,t,1,**W_); light((1,.85,.55),(0,y-5,7),420); cam_((.6-.4*k,y-7.4,1.8),(0,y,3.9),27,-4+3*k)
@shot(sg(157),'yard','day',[('shimmer',.2),('ping',1.0)])
def _(u,d,k,t):                                                   # fist bump with his own shadow
    amb('day',.7); z=ss((u-.6)/.25); put(noah,(-1.6,2.6,0),L(10,62,ss(u/.5)),aL=(L(20,92,z),0),aR=(14,14),head=(0,L(0,-14,z)),lean=6*z,side=2*math.sin(t*4)); shade.put(1,(1.7,2.9,0),L(-10,-62,ss(u/.5)),1.12,10,1,t,aR=(L(20,92,z),0),aL=(14,14),lean=6*z); bW.set(u-.86 if u>.86 else None,(0,2.4,3.9),.3,False,False); B_['mote'].set((t*.7)%1.3,(0,3,3),2,-3,(4,1,1)); light((.8,.85,1),(0,.2,6),380); cam_((.8-1.2*k,-5.2+.8*k,2.8),(0,2.8,3.9),28,-4+5*k,hit(u-.86,.06))
@shot(sg(158),'bed','innight',[('hush',0),('steps',.2),('tick',1.0)])
def _(u,d,k,t):                                                   # sets the shoebox on the desk
    z=ss((u-.5)/.5); show('stars',(0,0,0)); put(noah,(-5.4,2.7,0),L(186,206,z),aR=(L(70,64,z),-14),aL=(L(70,64,z),-14),lean=L(0,16,z),head=(L(4,14,z),8*math.sin(t*2)),side=2*math.sin(t*3)); show('shoebox',(-5.4,L(4.7,5.9,z),L(3.9,3.13,z)),(0,0,0),1.0); show('fullcrown',(-5.4,L(4.7,5.9,z),L(4.4,3.55,z)),(10,0,30*t),.24); light((1,.80,.45),(-5.4,5.0,5.0),260); light((.6,.7,1),(1.5,6.4,9),500,True); cam_((-1.2+.6*k,.6+.4*k,5.4),(-5.2,5.0,4.0),33,-4+4*k)
@shot('silver-and-gold crown sits','bed','innight',[('shimmer',.2),('choir',.4)])
def _(u,d,k,t):                                                   # down into the box: the crown breathing light
    q=ss((u-1.4)/.6); show('stars',(0,0,0)); show('shoebox',(-5.4,5.9,3.13)); show('fullcrown',(-5.4,5.9,3.78+.1*math.sin(t*2)-.25*q),(16,0,50*t),.30); B_['dust'].set((t*.6)%1.5,(-5.4,5.8,4.0),.5,-1.0,(.7,.4,.2),life=1.5); light((1,.82,.48),(-4.6,4.2,6.4),70+30*math.sin(t*3)); show('boxlid',(-5.4+2.9*(1-q*.72),5.9,L(3.4,4.35,q)),(0,L(40,-14,q),0)); cam_((-4.3-.9*k,2.0+1.0*k,6.9-.5*k),(-5.4,5.9,3.75),30,6-7*k)
@shot('just in case','bed','innight',[('drone',0),('heart',.4),('heart',1.4),('boom','dark again'),('ping','dark again')])
def _(u,d,k,t):                                                   # window: the stars blink out one side at a time; crown flares; Noah turns
    f=t-at('dark again'); z=ss((f+.1)/.4); show('stars',(0,0,0)) if f<.15 else None; put(noah,(-1.2,3.0,0),L(180,20,ss((f-.05)/.35)),aR=(16,16),aL=(16,16),head=(-10*(1-z),8*math.sin(t*2)),lean=3*math.sin(t*1.5),mouth='grit' if z>.8 else ''); shade.put(z+.01,(1.6,5.4,0),0,1.35,14*z,1,t) if z>.05 else None; show('shoebox',(-5.4,5.9,3.13)); show('fullcrown',(-5.4,5.9,3.7+.3*z),(14,0,60*t),.26); light((1,.82,.48),(-5.0,4.6,5.4),160+1100*z*(.6+.4*pulse(t,12))); light((.6,.7,1),(1.5,6.4,9),500*(1-z),True); cam_((.6-.8*k,-6.6+1.2*k,3.4),(-1.2,4.4,4.6),28,-3+3*k,.05*hit(f,1,3))

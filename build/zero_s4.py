def RED(): WB.discard('lg'); WB.add('lr')
def COREZ(t,mz='grit',dx=0,y=8.4,lk=None,zk=None,both=True,op=0,wide=.8):   # both hands-on at the crystal, seen from beside it
    put(noah,(-1.25+dx,y,.5),162,mouth=mz,**{**dict(aR=(98,-6),aL=(40,30),lean=14,lR=20,lL=-20,head=(-4,6)),**(zk or {})}); put(lyra,(1.25+dx,y,.5),198,1,wide=wide,mouth='flat',op=op,**{**dict(aL=(94,-6),aR=(30,20),lean=12,lR=16,lL=-14,head=(2,-6)),**(lk or {})})
def FRONT(t,mz='grit',zk=None,lk=None,wide=.8,op=0,y=6.4):               # seen from inside the crystal: faces to camera, palms on the glass
    put(noah,(-1.15,y,.5),14,mouth=mz,**{**dict(aL=(96,-10),aR=(50,30),lean=14,lR=20,lL=-20,head=(-2,-6)),**(zk or {})}); put(lyra,(1.25,y,.5),-14,1,wide=wide,mouth='flat',op=op,**{**dict(aR=(94,-8),aL=(30,20),lean=12,lR=16,lL=-14,head=(4,6)),**(lk or {})})
def GLASS(t,n=70,col=None,y=3.6,pw=1): digits(lambda i,a,b:((-6+12*b+math.sin(t+i)*.3,y-1.2*((i*.37)%1),(t*(1.5+a)+a*11)%11),.42*pw,0),n)
@shot(sg(197),'core','alarm',[('steps',.1),('siren',.3),('steps',.8)])
def _(u,d,k,t):                                                   # her arm over his shoulder, half carrying her
    RED(); show('stars'); CRYSTAL(t*2,n=70); y=-5+3.0*u; W_=walk(t,2.0,30); put(noah,(-.75,y,0),180,mouth='grit',**{**W_,**dict(aR=(60,-24),aL=(30,20),lean=16,side=6)}); put(lyra,(.95,y+.1,0),184,.98,**{**walk(t+.25,2.0,14),**dict(aL=(80,-30),aR=(10,20),lean=18,side=10,drop=.35,head=(18,-10))}); light((1,.06,.04),(0,y+3,9),700*pulse(t,12)); cam_((1.8-1.6*k,y-6.4,2.4),(0,y+5,5.0),25,-6+6*k,.05)
@shot('straight toward the center','core','alarm',[('siren',.2),('steps',.1),('steps',.6)])
def _(u,d,k,t):                                                   # from the front: teeth gritted
    RED(); y=5-1.7*u; W_=walk(t,2.0,28); put(noah,(-.8,y,0),8,mouth='grit',**{**W_,**dict(aL=(60,-26),aR=(30,30),lean=18,side=-6,head=(-8,4*math.sin(t*4)))}); put(lyra,(.95,y+.1,0),-6,.98,wide=.7,mouth='flat',op=.25,**{**walk(t+.25,2.0,12),**dict(aR=(80,-30),aL=(10,20),lean=20,side=-12,drop=.35,head=(16,10))}); [show('wave%d'%i,(0,y+7,8),(0,0,0),1+7*((u*.9+i*.33)%1)) for i in range(3)]; light((1,.10,.06),(1.6,y-3.4,6),240+260*pulse(t,12)); cam_((-1.2+1.2*k,y-5.0,2.8),(0,y,3.8),27,5-6*k,.05)
@shot(sg(198),'core','alarm',[('laser',.1),('smash',.35),('laser',.7),('smash',.95)])
def _(u,d,k,t):                                                   # bolts chew up the marble behind their heels
    RED(); show('stars'); y=1.0+2.6*u; j=int(u/.62); f=u-.62*j-.12; X=(1.6,-2.0,.6,2.4,-1.0,1.2)[j%6]; Y=y-2.6; put(noah,(-.75,y,0),180,mouth='grit',**{**walk(t,2.2,32),**dict(aR=(60,-24),aL=(30,20),lean=20,side=6)}); put(lyra,(.95,y+.1,0),184,.98,**{**walk(t+.25,2.2,14),**dict(aL=(80,-30),aR=(10,20),lean=20,side=10,drop=.35,head=(18,-10))}); put(fath,(0,25.4,8.9),0,1.2,aR=(96,0),aL=(96,0),lean=10); [ARC('g',(0,24.4,13.4),(X,Y,.1),t,1.6) for _ in range(3)] if 0<f<.2 else None; bO.set(f if f>0 else None,(X,Y,.2),.5,True,False); B_['marb'].set(f,(X,Y,.2),5,11,(.6,.6,.1)); light((1,.6,.2),(X,Y-.6,2),1400*hit(f,1,6)+60); cam_((-1.8+1.8*k,y-7.4,2.0),(0,y+6,5.4),24,6-7*k,.04+hit(f,.16))
@shot('slammed into the marble','core','alarm',[('smash',.1),('laser',.5),('smash',.7)])
def _(u,d,k,t):                                                   # father firing from the rail
    show('stars'); q=(u*1.7)%1; put(fath,(0,25.6,8.9),0,1.2,wide=1.3,mouth='flat',op=.8,aR=(94+14*hit(q,1,8),-4),aL=(94+14*hit((q+.5)%1,1,8),-4),lean=12-8*hit(q,1,8),head=(4,6*math.sin(t*5))); a,b=hand(fath),hand(fath,True); [ARC('g',tuple(a if q<.5 else b),(3*math.sin(int(t*2)),6,0),t,1.6) for _ in range(2)]; CRACKLE('g',tuple(a),t,.9,4); CRACKLE('g',tuple(b),t,.9,4); light((1,.66,.22),(0,22.4,13),300+700*hit(q,1,6)); cam_((.8-.8*k,18.8,11.0),(0,25.6,13.4),28,-5+5*k,.05)
@shot(sg(199),'core','alarm',[('thud',.4),('choir',.5)])
def _(u,d,k,t):                                                   # they crash against the glass
    RED(); show('stars'); f=u-.4; CRYSTAL(t*2,n=110); y=L(4.0,8.3,ss(u/.4)); COREZ(t,y=y,zk=dict(aL=(96,-6),lean=22),lk=dict(aR=(94,6),lean=22)); bW.set(f if f>0 else None,(0,9.3,4),.4,False,False); light((.7,.88,1),(0,6,8),500+900*hit(f,1,3)); cam_((2.4-2.2*k,-1.0,2.6),(0,11,6.0),25,-5+6*k,hit(f,.14))
@shot(sg(200),'core','alarm',[('honk',.1),('siren',.4)])
def _(u,d,k,t):                                                   # how do I stop it
    RED(); GLASS(t,50); o=talk(t,26); FRONT(t,'grit' if o>.3 else '',zk=dict(aR=(60+20*o,50),head=(-10,-20+10*math.sin(t*6)))); light((.6,.85,1),(0,3.0,6),260); cam_((.6-.6*k,.6,3.6),(0,6.4,4.6),29,-4+5*k,.03)
@shot(sg(202),'core','alarm',[('boom',.1),('heart',.8)])
def _(u,d,k,t):                                                   # don't destroy it
    RED(); GLASS(t,50); o=talk(t,24); FRONT(t,'',wide=1.2,op=.9*o,lk=dict(aL=(L(30,92,ss(u/.2)),L(20,-24,ss(u/.2))),lean=16+4*o,head=(-4,16+6*math.sin(t*9))),zk=dict(head=(-2,-16))); light((.6,.85,1),(.6,3.0,6),260); cam_((-.5+.7*k,1.2,3.8),(.5,6.4,4.6),30,3-4*k,.02)
@shot('pressing her trembling hand','core','alarm',[('heart',.2),('shimmer',.5)])
def _(u,d,k,t):                                                   # two hands on the glass
    RED(); a=1.6*math.sin(t*44); GLASS(t,60,y=4.0); FRONT(t,'',lk=dict(aR=(L(60,96,ss(u/.5))+a,-16),head=(4,8)),zk=dict(aL=(96,-16))); light((.7,.9,1),(.4,2.0,6.4),130); cam_((-.5+.8*k,1.8,3.6),(0,5.4,4.2),33,-4+5*k,.01)
@shot(sg(204),'void','void',[('smash',.6),('glass',.6),('hush',1.2)])
def _(u,d,k,t):                                                   # what would happen: numbers wink out over a grey crowd
    f=u-.6; show('crystal',(0,9,.2),(0,0,0),.7) if f<0 else None; B_['glz'].set(f,(0,8.6,5),8,8,(2,2,6)); digits(lambda i,a,b:((-7+14*a,7+3*b,1+9*((a*7+b)%1)+1.5*max(0,f)),.7*max(0,1-max(0,f)*1.3+.2*b)+.001,t+i),130); [put(c,(x,4,0),-x*4,1,wide=1.3,mouth='flat',op=.3,aL=(96,-12),aR=(20,20),head=(L(0,18,k),0),lean=6) for c,x in((stu[1],-2.6),(stu[2],2.6),(stu[4],0))]; light((.6,.85,1),(0,2,8),700*(1-ss(f/.6))+60); cam_((-.9+.9*k,-4.6,3.0),(0,5,4.8),26,-3+3*k,hit(f,.12))
@shot(sg(205),'core','alarm',[('zap',.5),('riser',.2)])
def _(u,d,k,t):                                                   # reverse it
    RED(); GLASS(t,50); FRONT(t,'',wide=1.0,op=.7*talk(t),lk=dict(aL=(L(40,80,ss(u/.3)),L(20,-30,ss(u/.3))),head=(-2,14)),zk=dict(aL=(L(96,120,k),-20),head=(8,-14))); ZAP(t,.8+.4*k,6,200); cam_((.6-.8*k,.8,3.6),(.1,6.4,4.5),30,-3+4*k,.02)
@shot('like you did at','edge','storm2',[('zap',.1),('glass',.5)])
def _(u,d,k,t):                                                   # flash: midnight
    f=u-.45; rain(t,(0,8,-2),24,8); put(noah,(0,3,0),0,mouth='grit',aL=(100,-16),aR=(60,50),lean=-6,head=(4,0)); p=WR(); HOLO('00:00:00','c',(0,1.0,5.6),.62+.2*hit(f,1,5)); CRACKLE('c',tuple(p),t,1.0+1.2*ss(f/.2),8); B_['cyb'].set(f,tuple(p),5,7); light((.1,.7,1),(p.x-.6,p.y-2.6,p.z+1),220+1500*hit(f,1,2)); cam_((-.8+.9*k,-3.8+.4*k,3.2),(0,2.8,4.4),29,-5+7*k,.03+hit(f,.12))
@shot(sg(206),'core','alarm',[('riser',0),('boom',.65),('zap',.7),('glass',.7)])
def _(u,d,k,t):                                                   # winds up, slams the black clock on the glass
    RED(); show('stars'); f=u-.65; z=ss((f+.12)/.12); CRYSTAL(t*2,n=100,pw=1+.6*ss(f/.3)); COREZ(t,y=8.3,zk=dict(aL=(L(150,96,z),L(30,-6,z)),aR=(40,50),lean=L(-16,22,z),tw=L(20,-16,z),lR=24,lL=-24),lk=dict(aR=(94,6))); p=WR(); [ARC('c',tuple(p),(1.6*math.cos(i),10.2,2+1.6*i),t,1.2) for i in range(6)] if f>0 else None; bW.set(f if f>0 else None,tuple(p),.8,False,False); light((.3,.8,1),(-.6,6,7),260+2800*hit(f,1,2.4)); cam_((2.0-1.9*k,-.2,2.8),(0,11,6.2),25,-6+8*k,.02+hit(f,.35))
@shot('timer flat against the','core','starry',[('zap',.1),('zap',.5),('buzz',.2)])
def _(u,d,k,t):                                                   # from inside: wrist on glass, light flooding his face
    GLASS(t*2.4,80,y=3.8); FRONT(t,'grit',zk=dict(aL=(98+2*math.sin(t*50),-14),lean=18,head=(-2,-4))); p=WR(); CRACKLE('c',tuple(p),t,1.1,9); [ARC('c',tuple(p),(p.x+3*math.cos(t*5+i),p.y-1,p.z+2.4*math.sin(t*5+i)),t,.9) for i in range(4)]; light((.3,.8,1),(p.x-.8,p.y-3.2,p.z+1.4),190+60*math.sin(t*33)); cam_((-.4+.6*k,.9,3.6),(-.2,6.2,4.6),31,-4+6*k,.05)
@shot(sg(207),'core','starry',[('zap',.05),('boom',.1),('thunder',.6)])
def _(u,d,k,t):                                                   # it hits
    j=math.sin(t*52); GLASS(t*3,80,y=3.8); FRONT(t,'grit',zk=dict(aL=(98,-14),aR=(60+20*j,80),lean=-4+5*j,head=(-22+6*j,8*math.sin(t*23)),lR=30,lL=-10,drop=.15,side=4*j)); c_=(-1.15,5.8,4.2); [ARC('w' if i%3==0 else 'c',c_,(c_[0]+3.4*math.cos(i*.9+t),5.4,4.2+3.2*math.sin(i*.9+t)),t,1.2) for i in range(9)]; light((.6,.9,1),(-1.4,2.2,7),220+200*pulse(t,34)); cam_((.8-.9*k,.6,3.2),(-.4,6.4,4.2),29,7-10*k,.12)
@shot('live power line during','vista','storm2',[('thunder',.1),('thunder',.7),('zap',.3)])
def _(u,d,k,t):                                                   # storm cut: lightning on the Spire
    b=hit(u-.1,1,4)+hit(u-.7,1,4); amb('storm2',1+2.4*b); rain(t*1.6,(0,14,0),30,16,24); [ARC('w',(9+x,110,96),(9+x*3,116,40),t,1,8) for x in(-7,0,6)] if b>.25 else None; light((.7,.85,1),(9,96,60),40000*b+4000); cam_((-1.0+1.2*k,-4,3.0),(8,80,L(34,40,k)),23,-7+9*k,.10)
@shot(sg(208),'core','starry',[('fire',.1),('riser',0),('zap',.5)])
def _(u,d,k,t):                                                   # white fire up the arm
    GLASS(t*3,70,y=3.8); q=ss(u/.9); FRONT(t,'grit',zk=dict(aL=(98,-14),aR=(50,60),lean=4,head=(-14,10*math.sin(t*14)),side=3*math.sin(t*40))); a=hand(noah,True); s_=Vector((.3,6.2,5.6)); n=int(1+5*q); PT=[Vector(a).lerp(s_,i/5) for i in range(6)]; [CRACKLE('w',tuple(PT[i]),t,.8,3,.8) for i in range(n)]; [ARC('w',tuple(PT[i]),tuple(PT[i]+Vector((.4*math.sin(t*20+i),0,1.5))),t,1.0) for i in range(n)]; light((.9,.95,1),(-1.2,2.4,7),160+240*q); cam_((-.7+.8*k,1.2,3.6),(-.5,6.2,4.6),32,-6+7*k,.07)
@shot(sg(209),'core','starry',[('crack',.35),('glass',.4)])
def _(u,d,k,t):                                                   # the shades split
    f=u-.38; GLASS(t*3,40,y=2.4); LC[0]=1 if f>0 else 0; put(noah,(0,5.4,.5),0,mouth='grit',aL=(90,30),aR=(60,60),lean=6-10*hit(f,1,4),head=(-6-10*hit(f,1,4),4*math.sin(t*20))); ARC('w',(-.05,4.6,6.0),(.05,4.6,4.9),0,.5) if 0<f<.35 else None; B_['silver'].set(f,(0,4.5,5.3),1.6,6,(.8,.1,.1),life=.8); light((.6,.9,1),(.8,2.6,6.4),300+900*hit(f,1,4)); cam_((-.3+.3*k,2.0+.4*k,4.9),(0,5.4,5.3),36,-3+4*k,.04+hit(f,.08))
@shot(sg(210),'core','starry',[('thud',.2),('thud',.6),('thud',1.0),('thud',1.4),('whisper',.1)])
def _(u,d,k,t):                                                   # digits punch into his ribs like hail
    LC[0]=1; q=(u*2.4)%1; j=hit(q,1,6); digits(lambda i,a,b:(lambda z:((-.6+(a-.5)*7*(1-z),L(1.4,5.4,z),3.6+(b-.5)*6*(1-z)),.55*(1-.4*z),0))((t*1.7+a*3.3+b)%1),160); put(noah,(-.6,6.2,.5),6,mouth='grit',aL=(96,-10),aR=(74,-40),lean=8+12*j,head=(8-10*j,6*math.sin(t*9)),drop=.1+.12*j,lR=26,lL=-20,side=5*math.sin(t*8)); CRACKLE('c',tuple(WR()),t,1.0,6); light((.5,.85,1),(-.4,3.0,5.6),320+400*j); cam_((1.0-1.2*k,.2,3.2),(-.4,6.2,4.2),29,6-8*k,.04+.10*j)
@shot('screaming to stay locked','core','starry',[('screech',.1),('buzz',.4),('riser',.6)])
def _(u,d,k,t):                                                   # crystal fights back
    LC[0]=1; RED(); show('stars'); CRYSTAL(t*4,n=170,pw=1.4+.3*math.sin(t*20)); COREZ(t,y=8.3,zk=dict(aL=(96,-6),lean=26,lR=40,lL=-30,side=3*math.sin(t*40))); [ARC('g' if i%2 else 'c',(1.6*math.cos(i*1.2),10.4+math.sin(i),2+1.4*i),(5*math.cos(i*1.2+t),9,3+1.6*i),t,1.3) for i in range(8)]; light((.8,.9,1),(0,6,8),900+500*pulse(t,26)); cam_((-2.2+2.4*k,-1.4,2.4),(0,11,6.6),24,-8+10*k,.10)
@shot(sg(211),'core','alarm',[('tick',.2),('tick',.7),('tick',1.2),('heart',.5)])
def _(u,d,k,t):                                                   # her numbers falling behind him
    RED(); GLASS(t*2,40); n=max(30,int(62-32*ss(u/2.0))); FRONT(t,'grit',wide=.55,lk=dict(drop=.3,lean=18,head=(18,6)),zk=dict(aL=(98,-14),lean=18)); HOLO('00:%02d:%02d'%(n//60,n%60),'r',(1.0,4.2,6.4),.46+.04*math.sin(t*14)); light((1,.06,.04),(1.2,3.2,5.6),200+100*pulse(t,14)); cam_((.9-.9*k,.6,3.8),(.4,6.4,4.9),30,3-4*k,.03)
@shot(sg(212),'core','alarm',[('boom',.05),('tick',.4),('tick',.8)])
def _(u,d,k,t):                                                   # 30
    RED(); f=u-.03; GLASS(t*2,40); HOLO('00:00:%02d'%(30-int(max(0,u-.4)/.45)),'r',(0,4.6,6.9),.80+.28*hit(f,1,7)); FRONT(t,'grit',wide=.5,lk=dict(drop=.35,lean=20,head=(22,4)),zk=dict(lean=20)); light((1,.05,.03),(0,2.8,7),240+420*hit(f,1,4)); cam_((-.4+.3*k,.2,3.8),(0,6.4,5.2),28,-4+3*k,.02+hit(f,.12))
@shot(sg(213),'core','alarm',[('thud',.4)])
def _(u,d,k,t):                                                   # his knees go
    LC[0]=1; RED(); show('stars'); CRYSTAL(t*3,n=70,pw=1.2); z=ss((u-.2)/.35); COREZ(t,y=8.2,zk=dict(aL=(L(96,120,z),-6),drop=.55*z,lR=50*z+10,lL=-20,lean=L(20,30,z),head=(20*z,6)),lk=dict(drop=.35)); light((.8,.8,1),(0,6,7),700); cam_((1.8-1.8*k,1.6,1.6),(0,9.4,3.4),27,5-6*k,.05+hit(u-.5,.08))
@shot(sg(214),'core','alarm',[('skid',.3),('skid',.8),('heart',1.2)])
def _(u,d,k,t):                                                   # fingers sliding down the glass
    LC[0]=1; GLASS(t*2.6,60,y=3.6); s_=ss(k*1.1); FRONT(t,'grit',zk=dict(aL=(L(102,72,s_)+1.5*math.sin(t*46),-14),drop=.3+.2*s_,lean=16,head=(L(-4,14,s_),-6))); p=WR(); CRACKLE('c',tuple(p),t,.9*(1-.5*s_),6); light((.4,.8,1),(p.x-.8,p.y-3.2,p.z+1.4),L(200,90,s_)); cam_((-.4+.5*k,1.6,L(4.0,3.4,k)),(-.2,5.6,L(4.2,3.6,k)),34,-3+5*k,.03)
@shot(sg(215),'core','starry',[('shimmer',.5),('heart',.6),('choir',.8)])
def _(u,d,k,t):                                                   # her hand closes over his
    LC[0]=1; RED(); z=ss((u-.3)/.35); GLASS(t*1.4,50,y=3.4); FRONT(t,'grit' if z<.8 else '',wide=.8,zk=dict(aL=(84,-14),drop=.35,lean=14,head=(0,L(-6,-16,z))),lk=dict(aR=(L(60,86,z),L(20,-22,z)),drop=.3,lean=14,head=(2,12))); p=WR(-1.7); CRACKLE('c',tuple(p),t,.7,3); CRACKLE('g',tuple(p),t,.9,int(5*z)); light((1,.75,.4),(p.x+.8,p.y-3.2,p.z+1.4),80+170*z); cam_((-.5+.8*k,1.8,3.6),(.1,5.4,4.1),34,-4+5*k,.015)
@shot('warm hand tightly over','core','starry',[('heart',.2),('heart',.9)])
def _(u,d,k,t):                                                   # they look at each other
    LC[0]=1; RED(); GLASS(t*1.2,40,y=2.8); FRONT(t,'',wide=.9,zk=dict(aL=(84,-14),drop=.3,lean=10,head=(-2,-30)),lk=dict(aR=(86,-22),drop=.28,lean=10,head=(-2,30))); light((1,.80,.5),(.6,2.2,6.6),170); cam_((.5-.5*k,1.9+.3*k,4.2),(.05,6.2,4.6),35,2-2*k)
@shot(sg(216),'core','starry',[('riser',0),('shimmer',.3),('shimmer',1.0)])
def _(u,d,k,t):                                                   # last of her gold runs down her arm
    LC[0]=1; RED(); q=ss(u/1.8); GLASS(t,30,y=2.8); put(noah,(-1.7,6.4,.5),20,aL=(88,-10),aR=(40,30),lean=12,head=(0,-16)); put(lyra,(.6,6.4,.5),-10,1,wide=.8,aR=(88,-16),aL=(20,20),lean=10,head=(-4,8)); a=Vector((.6,5.9,4.4)); b=hand(lyra); digits(lambda i,x,y:(lambda z:(tuple(a.lerp(Vector(b),z)+Vector((math.sin(i+t*4)*.25,-.4,math.cos(i*2+t*4)*.25))),.24,0))((t*.9+x)%1),40); [ARC('g',tuple(a.lerp(Vector(b),z)),tuple(a.lerp(Vector(b),z+.25)),t,.8) for z in(0,.25,.5,.75)]; B_['gob'].set((t*1.5)%.8,tuple(b),2,-1,(1.4,.2,.3),life=.8); light((1,.72,.28),(0,3.4,5.6),260+300*q); cam_((.9-1.0*k,1.6,3.8),(.1,6.2,4.4),32,4-5*k,.01)
@shot('didnt fight my blue','core','starry',[('zap',.2),('shimmer',.3)])
def _(u,d,k,t):                                                   # gold meets blue on the glass: they braid
    LC[0]=1; GLASS(t,40,y=4.2); p=Vector((0,5.0,4.3)); [ARC('c' if s_>0 else 'g',(p.x+s_*math.cos(t*4+i*.7)*(.3+.28*i),p.y-.05*i,p.z+math.sin(t*4+i*.7)*(.3+.28*i)),(p.x+s_*math.cos(t*4+(i+1)*.7)*(.58+.28*i),p.y-.05*i,p.z+math.sin(t*4+(i+1)*.7)*(.58+.28*i)),t,.7) for s_ in(1,-1) for i in range(8)]; FRONT(t,'',zk=dict(aL=(86,-14),lean=12),lk=dict(aR=(86,-22),lean=12)); light((.8,.85,.8),(0,2.8,5),420); cam_((-.4+.5*k,1.4,4.0),(0,5.6,4.3),32,-8+14*k,.015)
@shot(sg(217),'core','starry',[('whoosh',.1),('choir',.2)])
def _(u,d,k,t):                                                   # flows in
    LC[0]=1; RED(); show('stars'); CRYSTAL(t*1.6,n=80,pw=1.3); COREZ(t,mz='',y=8.3,zk=dict(aL=(94,-8)),lk=dict(aR=(94,8))); p=(0,9.4,4.4); CRACKLE('c',p,t,1.0,5); CRACKLE('g',p,t,1.0,5); light((.9,.85,.7),(0,6.6,6),700); cam_((-1.4+1.4*k,1.6,3.0),(0,10,4.8),27,-3+3*k)
@shot(sg(218),'core','starry',[('riser',0),('zap',.4),('zap',.9),('crack',1.4)])
def _(u,d,k,t):                                                   # double helix climbs the core
    LC[0]=1; RED(); show('stars'); q=ss(u/1.8); CRYSTAL(t*2,n=60,pw=1.3+.6*q); COREZ(t,mz='grit',y=8.3,zk=dict(aL=(94,-8)),lk=dict(aR=(94,8))); n=int(14*q)+1; [ARC('c' if s_>0 else 'g',(s_*math.cos(z*.75+t*2)*2.9,12+math.sin(z*.75+t*2)*s_*2.9,2+z*.95),(s_*math.cos((z+1)*.75+t*2)*2.9,12+math.sin((z+1)*.75+t*2)*s_*2.9,2+(z+1)*.95),t,.9) for s_ in(1,-1) for z in range(n)]; light((.9,.88,.75),(0,6,4+8*q),900+900*q); cam_((2.6-2.4*k,-2.6,2.0),(0,12,L(5,10.5,k)),24,-7+8*k,.03)
@shot('cracking straight through the','core','starry',[('crack',.1),('crack',.35),('glass',.7)])
def _(u,d,k,t):                                                   # fractures race over white glass
    show('stars'); CRYSTAL(t*3,n=40,pw=2.0); q=random.Random(5); [ARC('w',(q.uniform(-2.2,2.2),9.6,2+z*1.1),(q.uniform(-2.4,2.4),9.6,2+(z+1)*1.1),int(t*6)*.1,1.0) for z in range(min(12,int(u*14)))]; [ARC('c' if z%2 else 'g',(q.uniform(-2.2,2.2),9.5,2+z*1.1),(q.uniform(-2.6,2.6),9.5,3.2+z*1.1),t,1.0) for z in range(min(10,int(u*12)))]; light((1,.96,.85),(0,6,8),1500+900*k); cam_((-1.2+1.6*k,.6,L(4.0,7.4,k)),(0,12,L(6,9,k)),27,-9+12*k,.04+.06*k)
@shot(sg(219),'core','starry',[('whisper',.1),('hush',0)])
def _(u,d,k,t):                                                   # whisper
    LC[0]=1; GLASS(t*.6,30,y=2.4); FRONT(t,'grit' if talk(t,14)>.55 else '',wide=.7,zk=dict(aL=(88,-14),lean=12,head=(L(6,-4,k),-4)),lk=dict(aR=(88,-22),head=(8,16),lean=14)); light((.85,.9,1),(-.6,2.8,5.8),360+200*k); cam_((-.8+.3*k,1.9+.5*k,4.3),(-.9,6.2,4.8),37,-2+2*k)
@shot(sg(220),'core','starry',[('riser',0),('boom',1.0),('choir',1.0)])
def _(u,d,k,t):                                                   # GIVE IT ALL BACK
    LC[0]=1; RED(); show('stars'); f=t-at('all back'); CRYSTAL(t*4,n=100,pw=2.0); COREZ(t,mz='grit',y=8.3,zk=dict(aL=(96,-8),aR=(96,20),lean=26,head=(-14,0)),lk=dict(aR=(94,8),aL=(94,-20),lean=24,head=(-10,0))); raysat((0,11,8),max(0,f)*1.2+.05,t,.9*ss(f/.1)+.02); light((1,.96,.85),(0,6,8),900+6000*ss(f/.3)); cam_((1.6-1.4*k,-2.2,2.4),(0,11,6.4),25,-6+7*k,.04+hit(f,.35))
@shot(sg(221),'vista','storm2',[('hush',0),('boom',.35),('choir',.4)])
def _(u,d,k,t):                                                   # a silent ring opens round the Spire
    f=u-.3; g=max(0,f); rain(t,(0,14,0),30,16,24,int(150*(1-ss(g/1.5)))); [show('wave%d'%i,(8,88,46),(74,12,0),1+62*eo((g-.12*i)/2.2)) for i in range(5)] if f>0 else None; bW.set(f if f>0 else None,(8,86,46),9,False,False); raysat((8,90,46),g*.7,t,2.0*(1-ss((g-1.4)/1.0))+.01) if f>0 else None; amb('storm2',1+1.5*ss(g/.6)); light((.9,.92,.8),(6,60,46),60000*ss(f/.2)); put(stu[4],(-1.8,1.2,0),180,.95,aR=(L(20,130,ss(f/.4)),-20),aL=(20,20),head=(-18,0),lean=-6*ss(f/.2)); cam_((1.4-1.4*k,-6.4,2.0),(4,60,L(18,24,k)),22,-4+4*k,hit(f,.10))
@shot('not destroying a single','bridge','heaven',[('wind',.1),('shimmer',.4)])
def _(u,d,k,t):                                                   # passes through marble and flags: nothing breaks
    BR(t); q=ss(u/1.3); [show('wave%d'%i,(0,L(50,-4,q)+2.4*i,5),(0,0,0),7+.6*i) for i in range(4)]; B_['gob'].set((t*1.1)%1.1,(0,L(48,0,q),4),4,-1,(12,2,6),(0,-5,0),1.1); B_['cyb'].set((t*1.1+.5)%1.1,(0,L(48,0,q),4),4,-1,(12,2,6),(0,-5,0),1.1); light((.8,.95,.9),(0,L(46,-2,q),7),2400); cam_((-1.6+1.6*k,-7,3.0),(0,18,6.0),24,5-5*k,.02)
@shot('not hurting a single','bridge','heaven',[('wind',.1),('shimmer',.3)])
def _(u,d,k,t):                                                   # guards sit up; shields and golden clocks quietly fade
    BR(t); q=ss((u-.3)/.8); [put(eg[i],((-1)**i*(1.7+1.4*(i//2)),5+1.2*(i//2),-1.55),-((-1)**i)*14,1.04,lR=88,lL=84,aR=(L(20,76,q),L(20,-20,q)),aL=(L(20,90,q),L(20,-14,q)),head=(L(-10,14,q),6*math.sin(t*2+i)),lean=4) for i in range(4)]; SHL(0); BAT(0); show('wave0',(0,L(14,-4,ss(u/.8)),4),(0,0,0),6); light((.8,.95,.9),(0,1.6,7),380); cam_((.9-.9*k,-3.6,3.0),(0,5.4,2.6),27,-3+3*k)
@shot(sg(222),'upper','heaven',[('whoosh',.1),('choir',0),('wind',.3)])
def _(u,d,k,t):                                                   # rolls down over the cloud sea
    show('clouds'); q=ss(k); [show('wave%d'%i,(2,64,L(30,-1,q)),(90,0,0),4+70*max(0,q-.05*i)) for i in range(5)]; raysat((2,60,30),.6+u*.3,t,1.6*(1-q)+.01); digits(lambda i,a,b:(lambda z:((2+math.cos(a*40)*(4+70*z),64+math.sin(a*40)*(4+60*z),L(34,-3,z)),1.5,0))((t*.5+a)%1),170); light((.8,.95,.9),(2,40,20),9000); cam_((4-4*k,-10,L(12,9,k)),(1,50,L(22,10,k)),22,-5+6*k,.02)
@shot('rolling down from the','vista','neon',[('whoosh',0),('choir',.3)])
def _(u,d,k,t):                                                   # falls out of the clouds onto the dark city
    q=ss(k); amb('neon',1+.8*q); digits(lambda i,a,b:(lambda z:((-34+68*b+2*math.sin(z*9+i),24+34*a,L(48,0,z)),1.7,0))((t*.42+a*5.1+b)%1),170); [show('wave%d'%i,(0,34,L(46,2,ss(k*1.2-.1*i))),(90,0,0),18+14*i) for i in range(4)]; light((.5,.9,1),(0,24,L(40,8,q)),14000); put(stu[1],(-2.0,1.2,0),180,1,aR=(16,16),aL=(16,16),head=(-22,0)); cam_((1.8-1.8*k,-6,2.4),(0,36,L(22,9,k)),22,5-5*k,.02)
@shot('washing over every rooftop','over','neon',[('whoosh',.1),('shimmer',.3)])
def _(u,d,k,t):                                                   # lamps pop back on in a line
    q=u*1.6; [show('lmp%d'%i,(x,y,z)) for i,(x,y,z) in enumerate(OL) if q>(48-y)/40]; [show('wave%d'%i,(0,L(60,-4,ss(q/1.4))+2*i,3),(0,0,0),8) for i in range(3)]; digits(lambda i,a,b:((-7+14*a,L(-2,46,b),(13-(t*4+a*31)%13)),.7,0),130); light((.8,.95,.9),(0,L(50,0,ss(q/1.4)),7),2600); cam_((-1.8+1.8*k,-6.4,3.6),(0,14,4.6),24,-5+6*k,.02)
@shot('every street every house','lower','neon',[('shimmer',.1),('ping',.5),('ping',.8),('ping',1.1),('laugh',1.5)])
def _(u,d,k,t):                                                   # clocks jump: 20 becomes 78
    A_=((stu[1],-2.7,3.6,'40','81',.4),(stu[4],0,4.8,'12','74',.7),(stu[2],2.7,3.6,'20','78',1.0)); digits(lambda i,a,b:((-6+12*a,1+10*b,(12-(t*5+a*31)%12)),.55,0),120)
    for i,(c,x,y,s0,s1,h) in enumerate(A_): z=ss((u-h)/.3); put(c,(x,y,0),-x*4,1,wide=1.1+.3*z,mouth='grin',op=.8*z*pulse(t+i,11),aL=(98,-14),aR=(L(20,140,z),20),head=(L(14,-8,z),6*math.sin(t*4+i)),drop=-.35*abs(math.sin(t*8+i))*z); p=hand(c,True); n=int(L(int(s0),int(s1),ss((u-h)/.7))); HOLO('%02d:00:00'%n,'c',(x+(p.x-x)*.5,p.y-.4,p.z+1.1),.40+.08*z)
    light((.7,.95,1),(0,1,8),700); cam_((-1.6+1.8*k,-5.2+.4*k,3.0),(0,4,4.8),26,-4+4*k)
@shot('in the entire city','vista','neon',[('choir',0),('shimmer',.4)])
def _(u,d,k,t):                                                   # whole skyline glowing cyan and gold
    amb('neon',1.6+.5*k); digits(lambda i,a,b:((-36+72*a,22+40*b,2+26*((a*7+b+t*.08)%1)),1.5,0),170); light((.6,.9,1),(-10,20,14),12000); light((1,.7,.3),(12,24,14),12000,True); cam_((-3+5*k,-4,L(4,8,k)),(0,40,L(7,11,k)),22,-4+6*k)
@shot(sg(223),'core','starry',[('glass',.4),('riser',.1),('choir',.6)])
def _(u,d,k,t):                                                   # numbers slip through the glass
    show('stars'); q=ss(u/1.6); CRYSTAL(t,burst=1,pw=1.4*(1-.6*q)); digits(lambda i,a,b:(lambda z,g:((math.cos(g)*(1.6+9*z*q),12+math.sin(g)*(1.6+7*z*q),2+11*((a*5+t*.2)%1)+4*z*q),.62,0))(b,a*44+t*1.4),170); light((.85,.95,.85),(0,6,9),1500); cam_((2.6-2.6*k,-3.0,L(2.4,3.6,k)),(0,12,L(7.4,9.4,k)),24,-5+6*k)
@shot(sg(224),'core','starry',[('whoosh',.1),('shimmer',.3),('shimmer',.8)])
def _(u,d,k,t):                                                   # shooting stars out through the dome
    show('stars'); CRYSTAL(t,burst=1,pw=.6); digits(lambda i,a,b:(lambda z,g:((math.cos(g)*(1.4+16*z),12+math.sin(g)*(1.4+16*z),4+38*z),.6+1.2*z,0))((t*.8+a)%1,b*6.28),170); put(noah,(-1.2,6.6,.5),180,aR=(20,24),aL=(20,24),head=(-26,0),lean=-6); put(lyra,(1.2,6.6,.5),180,1,aR=(20,24),aL=(20,24),head=(-26,0),lean=-6); cam_((1.8-1.8*k,1.2,1.8),(0,13,L(11,16,k)),23,-6+7*k)
@shot('raining straight back down','vista','neon',[('shimmer',0),('whoosh',.3),('laugh',1.0)])
def _(u,d,k,t):                                                   # meteor shower over the Lower Sector
    amb('neon',1.4); digits(lambda i,a,b:(lambda z:((L(8,-36+72*b,z),L(84,20+20*a,z),L(74,-4,z*z)),2.8,0))((t*.6+a*3.3+b)%1),170); [put(c,(x,1.2,0),180,.98,aR=(L(20,150,ss((u-.3)/.4)),20),aL=(L(20,150,ss((u-.5)/.4)),20),head=(-22,0),drop=-.35*abs(math.sin(t*8+x))*(u>.8)) for c,x in((stu[1],-2.6),(stu[4],0),(stu[2],2.6))]; light((.7,.9,1),(0,16,16),9000); cam_((-1.4+1.4*k,-7.0,1.8),(0,40,L(16,13,k)),22,4-4*k)
@shot(sg(225),'core','starry',[('shrink',.1),('drone',0)])
def _(u,d,k,t):                                                   # core winds down to clear glass
    show('stars'); CRYSTAL(t*(1-.8*k),n=0,pw=max(.02,.6*(1-ss(u/.9)))); light((.8,.92,1),(0,6,8),900*(1-ss(u/.9))+120); cam_((1.6-1.4*k,-2.0,4.0),(0,12,7.4),25,3-3*k)
@shot(sg(226),'core','alarm',[('siren',0),('shrink',.6),('hush',.9)])
def _(u,d,k,t):                                                   # red drains out of the room
    z=ss((u-.5)/.7); show('stars'); amb('alarm' if z<.5 else 'starry',1); put(fath,(0,25.9,8.9),0,1.2,wide=1.3,aR=(60,40),aL=(60,40),lean=-6,head=(0,20*math.sin(t*4))); light((1,.05,.03),(0,16,16),2600*pulse(t,12)*(1-z)); cam_((-1.2+1.2*k,16.4,11.0),(0,25,13),26,-3+3*k)
@shot(sg(227),'core','starry',[('swish',.4),('tick',.1)])
def _(u,d,k,t):                                                   # stopwatch slides from his fingers
    f=u-.6; put(fath,(0,25.9,8.9),-10,1.2,wide=1.35,aL=(L(80,30,ss(f/.4)),-6),aR=(20,20),head=(L(-4,14,ss(f/.4)),-6),lean=2); p=hand(fath,True) if f<.02 else Vector((.9,24.0,12.4)); show('stopw',(p.x,p.y-.2,p.z-(0 if f<0 else 7*f*f)),(20,200*max(0,f),0),1.5); light((.7,.8,1),(1,22.6,14),300); cam_((-.4+.6*k,19.8,12.8),(.2,25,L(13.2,12.6,k)),29,-3+3*k)
@shot('clattering quietly to the','core','starry',[('clank',.25),('clank',.6),('clank',.85),('tick',1.2)])
def _(u,d,k,t):                                                   # bounces, spins, stops
    g=max(0,u-.2); h=2.2*abs(math.cos(min(3,g*2.6)*1.57))*math.exp(-g*2.4) if u>.2 else 3.5*(1-u/.2)+2.2; show('stopw',(.6*k,3.0,.22+h),(L(0,-86,ss(g/.6)),30*g,300*math.exp(-g*2)),1.7); swh.rotation_euler.y=1.2; light((.7,.85,1),(1,.8,3),120); cam_((-.6+.6*k,-1.0,1.8),(.2,3.4,.9),30,-5+5*k)
@shot(sg(228),'core','starry',[('hush',0),('wind',.3)])
def _(u,d,k,t):                                                   # his own golden clock unravels: 97, 60, 12
    n=int(L(97,9,ss(u/2.2))); WB.discard('fg') if k>.8 else None; put(fath,(0,25.9,8.9),0,1.2,wide=1.35,mouth='flat',op=.25,aL=(92,-14),aR=(L(20,70,k),L(20,-20,k)),head=(14,-6),lean=L(2,14,k),drop=.12*k); p=hand(fath,True); HOLO('%02d:00:00'%n,'g',(p.x*.5,p.y-.6,p.z+1.5),.46); digits(lambda i,a,b:(lambda z:((p.x+math.sin(i)*z*2,p.y-.4,p.z+z*7),.4*(1-z)+.001,0))((t*.9+a)%1),50); light((1,.7,.35),(1,22.6,14),L(300,90,k)); cam_((.8-.8*k,19.6,12.6),(0,25.6,13.4),29,3-3*k)
@shot('he was just a','core','starry',[('hush',0),('wind',0)])
def _(u,d,k,t):                                                   # pull away: small man, big balcony
    show('stars'); WB.discard('fg'); put(fath,(0,25.9,8.9),0,1.1,wide=1.3,drop=.25,lean=16,aR=(20,10),aL=(60,-40),head=(16,8*math.sin(t*1.4)),side=2*math.sin(t*1.8)); light((.6,.75,1),(0,22,16),700); cam_((L(-1,-4.6,k),L(17,2,ss(k)),L(12,8.4,k)),(0,25.5,L(13,11.6,k)),L(28,23,k),-3+4*k)
@shot(sg(229),'core','starry',[('thud',.35),('heart',.7)])
def _(u,d,k,t):                                                   # drops to his knees
    LC[0]=1; z=ss((u-.1)/.3); q=math.sin(t*8); show('crystal',(0,12,.6)); put(noah,(-.4,4.4,0),6,mouth='grit' if q>0 else '',drop=.9*z,lR=74*z,lL=-24*z,lean=L(6,26,z)+4*q,aR=(L(30,50,z),L(40,20,z)),aL=(L(30,56,z),L(40,20,z)),head=(L(0,14,z),0)); light((.75,.88,1),(-1.6,1.6,6),320); cam_((.9-.9*k,-1.6,2.6),(-.2,4.4,3.0),28,-3+3*k,hit(u-.35,.08))
@shot('and immediately grabbed lyras','core','starry',[('steps',.1),('swish',.3),('heart',.6),('heart',1.1)])
def _(u,d,k,t):                                                   # grabs her wrist
    LC[0]=1; RED(); z=ss((u-.15)/.3); show('crystal',(0,12,.6)); put(lyra,(1.2,3.6,0),-30,1,wide=.6,drop=.85,lR=74,lL=-20,lean=16,aR=(L(20,84,z),0),aL=(20,20),head=(20,6)); put(noah,(-1.2,3.4,0),44,mouth='grit',drop=.85,lR=74,lL=-20,lean=18,aL=(L(40,88,z),0),aR=(L(40,84,z),-14),head=(8,-8)); light((1,.12,.08),(.2,.6,5),260*(.6+.4*math.sin(t*10))); cam_((-.9+1.0*k,-1.4+.3*k,3.0),(0,3.4,3.1),30,-3+4*k,.015)
@shot(sg(230),'core','starry',[('tick',.3),('tick',.9),('tick',1.5),('heart',2.0)])
def _(u,d,k,t):                                                   # 5, 4, 3, 2
    RED(); f=t-at('00:00:02'); n=max(2,5-int(max(0,u-.2)/.55)) if f<.0 else 2; show('crystal',(0,12,.6)); HOLO('00:00:%02d'%n,'r',(0,2.0,5.4),.78+.06*math.sin(t*12)); put(lyra,(1.3,4.6,0),-20,1,wide=.55,drop=.85,lR=74,lean=16,aR=(80,0),head=(18,6)); put(noah,(-1.3,4.4,0),30,mouth='grit',drop=.85,lR=74,lean=18,aL=(86,0),aR=(80,-14),head=(4,-8)); light((1,.06,.04),(0,.8,5.6),220+80*math.sin(t*12)); cam_((.5-.5*k,-2.4+.6*k,3.6),(0,3.4,4.4),30,2-2*k,.01)
@shot(sg(231),'core','starry',[('freeze',.1),('hush',.4)])
def _(u,d,k,t):                                                   # frozen
    RED(); e=sg(231)+.12*(1-math.exp(-u*9)); show('crystal',(0,12,.6)); HOLO('00:00:02','r',(0,2.0,5.4),.80); put(noah,(0,4.4,0),0,mouth='',drop=.85,lR=74,lean=18,aL=(86,-10),aR=(80,-14),head=(-6,1.5*math.sin(e*9))); B_['frost'].set(.35,(0,1.9,5.4),1.4,0,(3,.2,.6)); light((1,.10,.07),(0,.6,5.6),240); cam_((-.2+.15*k,-2.0,3.8),(0,3.4,4.5),31,-1)
@shot(sg(232),'core','starry',[('crack',.3),('crack',.8),('rustle',1.2),('crack',1.5)])
def _(u,d,k,t):                                                   # red flakes away like old paint
    RED() if u<1.6 else WB.discard('lg'); q=ss((u-.4)/1.8); HOLO('00:00:02','r',(0,2.0,5.0),.95*(1-.0*q)) if q<.85 else None; [ARC('w',(-2+.8*i,1.9,5.6),(-1.6+.8*i,1.9,4.4),int(t*4)*.2,.35) for i in range(int(6*q))]; B_['redb'].set((t*.9)%1.2 if u>.3 else -1,(0,1.9,5.0),1.2,5,(4,.1,1),life=1.2); put(lyra,(0,4.8,0),0,1,wide=L(.6,1.0,q),drop=.85,lR=74,lean=12,aR=(84,10),aL=(30,20),head=(L(16,2,q),0)); light((L(1,.3,q),L(.08,.7,q),L(.05,1,q)),(0,-.2,5.8),260); cam_((.7-.8*k,-2.6+.4*k,3.8),(0,3,4.4),31,3-4*k)
@shot(sg(233),'core','starry',[('shimmer',.2),('choir',.5),('ping',1.2)])
def _(u,d,k,t):                                                   # blue blooms
    WB.discard('lg'); WB.add('lb'); z=ss(u/1.2); put(lyra,(0,3.0,0),-6,1,wide=L(1.0,1.25,z),drop=.6*(1-.6*z),lR=50*(1-z),lean=8,aR=(20,20),aL=(94,-14),head=(12,-6)); p=hand(lyra,True,-1.24); [show('wave%d'%i,tuple(p),(90,0,0),.66+2.4*((u*.8+i*.33)%1)*z) for i in range(3)]; B_['dust'].set(-1,(0,0,0)); digits(lambda i,a,b:((p.x+math.cos(a*40+t)*(1.6-.9*z+.6*b),p.y-.2,p.z+math.sin(a*40+t)*(1.6-.9*z+.6*b)),.16,0),50); light((.15,.7,1),(p.x-.5,p.y-2.2,p.z+.9),120+260*z); cam_((-.6+.9*k,-2.4+.3*k,3.6),(.2,2.4,4.0),32,-3+4*k)
@shot(sg(234),'core','starry',[('ping',.1),('choir',.2)])
def _(u,d,k,t):                                                   # 68:14:22:10
    WB.discard('lg'); WB.add('lb'); f=u-.05; show('crystal',(0,12,.6)); HOLO('68:14:22:%02d'%max(8,10-int(u)),'c',(0,2.4,6.4),.86+.2*hit(f,1,6)); [put(c,(x,4.2,0),-x*8,1,**(dict(mouth='') if c is noah else dict(wide=1.4,mouth='flat',op=.4)),drop=.4,lR=36,lean=4,aL=(88,-10),aR=(20,20),head=(-12,0)) for c,x in((noah,-1.4),(lyra,1.4))]; light((.2,.75,1),(0,.6,7),320); cam_((.6-.6*k,-3.6+.4*k,2.8),(0,3.8,4.8),28,-3+3*k)
@shot(sg(235),'core','starry',[('heart',.2),('ping',1.4),('ping',2.4)])
def _(u,d,k,t):                                                   # just hers
    WB.discard('lg'); WB.add('lb'); j=(t>sg(236)-.05)+(t>sg(237)-.05)+(t>sg(238)-.05); f=t-[sg(235),sg(236),sg(237),sg(238)][j]; HOLO(['68 YEARS','0 STOLEN','0 FAILSAFE','JUST HERS'][j],['c','g','r','c'][j],(0,.9,5.9),.52*back(min(1,f/.18+.2))); put(lyra,(0,3.0,0),L(-10,6,k),1,wide=1.2,aL=(L(94,74,ss((t-sg(238))/.3)),L(-14,-46,ss((t-sg(238))/.3))),aR=(L(20,74,ss((t-sg(238))/.3)),L(20,-44,ss((t-sg(238))/.3))),head=(L(10,-2,k),4*math.sin(t*2)),lean=4); light((.25,.75,1),(1,-.8,5.8),260); cam_((-.6+.7*k,-3.4+.5*k,3.7),(0,2.6,4.6),30,-3+3*k)
@shot(sg(239),'core','starry',[('heart',.3),('heart',1.0)])
def _(u,d,k,t):                                                   # can't believe it: blinks, turns the wrist over
    WB.discard('lg'); WB.add('lb'); put(lyra,(0,2.8,0),0,1,wide=1.45,mouth='flat',op=.3,aL=(96,-20+26*math.sin(t*2.2)),aR=(L(20,90,ss((u-.8)/.4)),L(20,-28,ss((u-.8)/.4))),head=(12,-6+4*math.sin(t*2)),lean=6); [setattr(e.scale,'z',.08) for e in lyra.eyes] if int(u*10)%9==4 else None; light((.25,.75,1),(.6,-1.0,5.4),260); cam_((.5-.4*k,-2.4+.2*k,4.0),(0,2.6,4.4),33,2-2*k)
@shot(sg(240),'core','starry',[('laugh',.9),('laugh',1.9)])
def _(u,d,k,t):                                                   # the laugh escapes
    WB.discard('lg'); WB.add('lb'); z=ss((u-.8)/.4); o=pulse(t,16); put(lyra,(0,2.8,0),4*math.sin(t*3),1,wide=1.1,mouth='grin' if z>.3 else 'flat',op=.8*z*o,aL=(L(90,74,z),L(-16,-44,z)),aR=(L(20,130,z),L(20,-30,z)),head=(-6*z+5*o*z,8*math.sin(t*4)),lean=-6*z+5*o*z,side=4*math.sin(t*5)*z); light((1,.85,.6),(1.6,-.8,6),300); cam_((-.6+.6*k,-3.0+.3*k,3.7),(0,2.7,4.3),31,-3+3*k)
@shot('first one id heard','core','starry',[('laugh',.1),('laugh',1.0)])
def _(u,d,k,t):                                                   # it's catching
    WB.discard('lg'); WB.add('lb'); LC[0]=1; o=pulse(t,15); show('crystal',(0,12,.6)); put(lyra,(1.2,3.6,-1.5),-20,1,mouth='grin',op=.7*o,lR=84,lL=80,aR=(60,-30),aL=(-26,40),head=(-8+6*o,10),lean=-6-4*o); put(noah,(-1.2,3.6,-1.5),20,mouth='',lR=84,lL=80,aR=(-26,40),aL=(-26,40),head=(-6+4*o,-14),lean=-8-4*o,side=3*math.sin(t*5)); light((1,.85,.6),(0,.6,5),380); cam_((1.0-1.0*k,-2.6+.3*k,2.6),(0,3.6,2.7),29,3-3*k)
@shot(sg(241),'core','starry',[('heart',1.6),('hush',0)])
def _(u,d,k,t):                                                   # head on his shoulder
    WB.discard('lg'); WB.add('lb'); LC[0]=1; z=ss((t-at('leaning her head'))/.7); show('stars'); show('crystal',(0,12,.6)); put(lyra,(1.05,3.6,-1.5),L(-14,-6,z),1,wide=L(1,.8,z),mouth='grin',op=.35*talk(t)*(1-z),lR=84,lL=80,aR=(L(20,50,z),0),aL=(-20,36),head=(L(-4,6,z),0),lean=-4,side=L(0,-15,z)); put(noah,(-1.05,3.6,-1.5),L(14,4,z),mouth='',lR=84,lL=80,aR=(-26,40),aL=(20,10),head=(-4,L(-14,-4,z)),lean=-6,side=2*z); light((1,.85,.6),(0,.4,5),320); cam_((-.7+.7*k,-3.0+.5*k,2.7),(0,3.6,2.8),30,-3+3*k)
@shot(sg(242),'core','starry',[('zap',.6)])
def _(u,d,k,t):                                                   # looks at his own
    WB.discard('zx'); WB.add('zc'); LC[0]=1; put(noah,(0,3.2,-1.5),4,mouth='',lR=84,lL=80,aL=(L(20,94,ss(u/.5)),-18),aR=(-20,30),head=(12,-6),lean=2); light((.2,.7,1),(.4,-.2,4),200); cam_((.6-.6*k,-2.2,2.6),(0,3,2.8),32,3-3*k)
@shot(sg(243),'void','void',[('shimmer',.2),('shimmer',1.8),('hush',2.6)])
def _(u,d,k,t):                                                   # the cracks have gone; clean cyan glow
    WB.discard('zx'); WB.add('zc'); put(noah,(-1.1,3.0,0),20,mouth='',aL=(96,-6+10*math.sin(t*1.4)),aR=(20,20),head=(14,-8),lean=5); p=WR(); [show('wave%d'%i,tuple(p),(90,0,0),.66+.9*((u*.35+i*.5)%1)) for i in range(2)]; light((.15,.65,1),(p.x-.4,p.y-2.4,p.z+.8),170+40*math.sin(t*3)); cam_((-1.0+1.6*k,-1.8+.3*k,3.8),(.0,1.7,4.0),33,-6+7*k)
@shot(sg(244),'void','void',[('ping',.1),('heart',.8)])
def _(u,d,k,t):                                                   # 00:00:00, calm now
    WB.discard('zx'); WB.add('zc'); HOLO('00:00:00','c',(0,1.6,5.8),.92); put(noah,(0,4.4,0),0,mouth='',aL=(92,-18),aR=(20,20),head=(6,0)); light((.2,.7,1),(0,-.6,6),200); cam_((.4-.4*k,-3.8+.3*k,4.0),(0,3,4.8),29,2-2*k)
@shot(sg(245),'core','starry',[('hush',0),('ping',.9)])
def _(u,d,k,t):                                                   # shrug: still impossible
    WB.discard('zx'); WB.add('zc'); LC[0]=1; z=ss((u-.7)/.2)*(1-ss((u-1.3)/.2)); show('crystal',(0,12,.6)); put(noah,(0,3,0),-6,mouth='',aR=(L(20,56,z),L(20,54,z)),aL=(L(20,56,z),L(20,54,z)),head=(-4*z,10*math.sin(t*3)),lean=-3*z); light((1,.85,.6),(1.6,-.6,6),260); cam_((-.6+.5*k,-3.0,3.7),(0,3,4.3),31,-2)
@shot(sg(247),'void','void',[('shimmer',.8),('ping',2.2),('choir',2.4)])
def _(u,d,k,t):                                                   # a spark of gold underneath
    WB.discard('zx'); WB.add('zc'); z=ss((u-.6)/.8); HOLO('00:00:00','c',(0,1.6,L(5.6,6.6,z)),L(.92,.62,z)); q=.5+.5*math.sin(t*5); [setattr(show('wave0',(0,1.6,4.8),(0,0,0),.10+.35*z*q),'hide_render',False)] if False else None; B_['gob'].set((t*.8)%1.1 if u>.6 else -1,(0,1.6,4.8),.9,-.6,(.6,.1,.3),life=1.1); CRACKLE('g',(0,1.6,4.8),t,.35+.2*q,3,.6) if u>.6 else None; put(noah,(0,4.8,0),0,mouth='',aL=(92,-18),aR=(20,20),head=(L(6,12,z),0),lean=6*z); light((1,.7,.3),(0,-.4,5.2),60+180*z*q); cam_((-.7+.7*k,-3.8+.9*k,4.0),(0,3,5.0),29,-3+3*k)
@shot('was a brandnew message','lower','neon',[('steps',.2),('rain',0),('ping',2.0)])
def _(u,d,k,t):                                                   # nobody else can see it: people walk straight past
    rain(t); WB.discard('zx'); WB.add('zc'); put(noah,(0,2.6,0),0,mouth='',aL=(94,-18),aR=(20,20),head=(12,-4),lean=4); [put(c,(x+2.2*dx*u,y,0),90*dx,1,**walk(t+i*.3,1.5,26)) for i,(c,x,y,dx) in enumerate(((stu[1],-6,6,1),(stu[2],6,7.4,-1),(stu[4],-9,5,1)))]; q=ss(k); light((1,.7,.3),(.4,-.4,5.4),120+160*q); B_['gob'].set((t*.8)%1.1,(.5,.6,5.2),.8,-.6,(.6,.1,.3),life=1.1); cam_((.7-.7*k,-3.8+.6*k,3.6),(.1,2.8,4.4),30,3-3*k)
@shot(sg(248),'void','void',[('choir',.05),('boom',.1),('shimmer',.3)])
def _(u,d,k,t):                                                   # infinity
    WB.discard('zx'); WB.add('zc'); z=back(min(1,u/.4)); show('infin',(0,1.6,5.2),(0,8*math.sin(t*1.5),0),1.35*z+.01); HOLO('00:00:00','c',(0,1.6,7.2),.52); put(noah,(0,5,0),0,mouth='',aL=(92,-18),aR=(20,20),head=(4,0)); B_['gob'].set(u,(0,1.6,5.2),4,1,(2,.1,1),life=1.6); light((1,.7,.28),(0,-.6,6),300+500*hit(u,1,2)); cam_((.5-.5*k,-3.8,4.2),(0,3,5.2),29,-2+2*k,hit(u-.05,.08))
@shot(sg(249),'bridge','dusk2',[('birds',.1),('laugh',.8),('clang',.4)])
def _(u,d,k,t):                                                   # gates wide open, everyone strolling in
    show('clouds',(0,0,-5)); vdoor((0,54,0),1); [put(c,(x,y+1.7*u,0),180,1,**walk(t+i*.3,1.4,24,**(dict(aR=(140+16*math.sin(t*8),14)) if i==1 else {}))) for i,(c,x,y) in enumerate(((stu[1],-2.6,4),(stu[4],-.6,6),(stu[2],2.2,3),(stu[3],4.0,8),(claire,-4.2,9)))]; light((1,.78,.5),(0,2,9),700); cam_((2.6-2.6*k,-6.4,L(5.6,3.2,k)),(0,18,L(6,6.6,k)),24,4-4*k)
@shot(sg(250),'core','starry',[('clang',.4),('clank',.8)])
def _(u,d,k,t):                                                   # Council out: father led off, stopwatch in a glass case
    show('stars'); show('crystal',(0,12,.6)); y=3.0; [put(c,(x-1.0*u,4.2+dy,0),-86,s_,**walk(t+i*.3,1.4,22,**ex)) for i,(c,x,dy,s_,ex) in enumerate(((fath,1.0,0,1.12,dict(aR=(50,-34),aL=(50,-34),head=(18,0),lean=8)),(eg[0],3.6,.4,1.04,{}),(eg[1],-1.8,.5,1.04,{})))]; SHL(0); BAT(0); WB.discard('fg'); light((.8,.88,1),(0,.6,7),420); cam_((-1.2+1.2*k,-3.8,3.2),(0,4.2,4.4),27,-3+3*k)
@shot('and the city finally','lower','dusk2',[('stamp',.4),('birds',.1),('laugh',1.0)])
def _(u,d,k,t):                                                   # one simple rule on every sign
    HOLO('ONE RULE','c',(0,6.5,8.2),1.0*back(min(1,u/.3))+.01); npc([(stu[1],-2.8,4.4,12,'81:02:11'),(stu[2],2.8,4.4,-12,'78:20:43'),(stu[3],0,7,0,'69:31:05')],t); cam_((-2+2.2*k,-6.2,3.0),(0,7,5.6),24,-3+3*k)
@shot('nobody buys time and','bridge','dusk2',[('clang',.4),('clang',.9),('clank',1.2)])
def _(u,d,k,t):                                                   # tokens thrown away
    show('clouds',(0,0,-5)); show('crate',(1.4,3.0,0),(0,0,0),1.2); put(stu[1],(-1.6,3.4,0),50,1,mouth='grin',op=.6,aR=(L(130,66,.5+.5*math.sin(t*7)),0),aL=(60,10),lean=10); put(vale,(3.8,4.8,0),-36,1,mouth='grin',op=.4,aR=(L(120,70,.5+.5*math.sin(t*6)),4),aL=(20,20)); [show('tkn%d'%i,(L(-.8,1.4,q),2.8,L(4.4,1.8,q)+1.6*math.sin(3.14*q)),(300*q,400*q,0),.9) for i in range(8) for q in [(u*1.5+i/8)%1]]; light((1,.78,.5),(0,0,8),420); cam_((.9-.9*k,-4.6+.3*k,3.4),(.4,3.2,3.8),28,3-3*k)
@shot(sg(251),'lower','dusk2',[('steps',.1),('steps',.7),('swish',2.2)])
def _(u,d,k,t):                                                   # same hoodie, same walk; cap still backwards
    WB.discard('zx'); WB.add('zc'); y=7-1.5*u; z=ss((t-sg(252)-.1)/.25)*(1-ss((t-sg(252)-1.1)/.3)); put(noah,(0,y,0),0,mouth='',**walk(t,1.4,24,aR=(L(-20*math.sin(t*8.8),150,z),L(10,-16,z)),aL=(16,16),head=(-3,8*math.sin(t*1.6)))); [put(c,(x,y0+1.2*u,0),180,1,**walk(t+i*.3,1.3,22,**(dict(aL=(140+14*math.sin(t*9),14)) if i==0 else {}))) for i,(c,x,y0) in enumerate(((stu[2],-2.8,2),(stu[1],3.0,4)))]; light((1,.7,.42),(2.4,y-3,7),420); cam_((1.6-1.5*k,y-6.2+.8*k,2.2),(0,y,4.0),26,-3+3*k)
@shot(sg(253),'over','dusk2',[('birds',.1),('steps',.2),('wind',.1)])
def _(u,d,k,t):                                                   # the overpass at sunset
    WB.discard('zx'); WB.add('zc'); y=2+1.7*u; put(noah,(-1.6,y,0),180,**walk(t,1.3,22,head=(-4,14*math.sin(t*1.4)))); light((1,.62,.32),(5,y+12,8),4200); cam_((1.8-1.6*k,y-7.2,L(2.0,3.4,k)),(0,y+16,L(7,6,k)),24,-3+3*k)
@shot(sg(254),'over','dusk2',[('steps',.1),('steps',.6)])
def _(u,d,k,t):                                                   # two shadows on the road
    WB.discard('zx'); WB.update({'zc','lb'}); WB.discard('lg'); y=8-1.5*u; put(noah,(-1.2,y,0),0,mouth='',**walk(t,1.3,22,head=(-2,-10))); put(lyra,(1.3,y+.2,0),0,1,mouth='grin',op=.2,**walk(t+.15,1.3,22,head=(-2,12))); light((1,.66,.36),(3,y-3,6),420); cam_((-.9+.9*k,y-6.0,1.6),(0,y,4.0),26,3-3*k)
@shot(sg(255),'over','dusk2',[('steps',.1),('clank',.9),('steps',.8)])
def _(u,d,k,t):                                                   # up the ramp with two cold sodas
    WB.add('lb'); WB.discard('lg'); y=9-1.6*u; put(lyra,(0,y,0),0,1,mouth='grin',op=.1,**walk(t,1.4,24,aR=(74,14),aL=(74,14),head=(-2,8*math.sin(t*1.8)))); [show('soda%d'%i,tuple(hand(lyra,i==1)+Vector((0,-.25,.45))),(0,0,0),1.05) for i in(0,1)]; light((1,.68,.38),(2.6,y-3.2,6.4),420); cam_((-1.6+1.6*k,y-5.8,2.2),(0,y,4.0),27,-3+3*k)
@shot('still wearing her whiteandgold','over','dusk2',[('swish',.3)])
def _(u,d,k,t):                                                   # little twirl
    WB.add('lb'); WB.discard('lg'); put(lyra,(0,3.4,0),L(-40,370,ss(u/1.4)),1,mouth='grin',op=.2,aR=(50,40),aL=(50,40),head=(-3,0),side=3*math.sin(t*3)); [show('soda%d'%i,tuple(hand(lyra,i==1)+Vector((0,-.1,.4))),(0,0,0),1.0) for i in(0,1)]; light((1,.70,.4),(2.4,.2,6.4),420); cam_((.9-.9*k,-3.4,L(2.4,3.6,k)),(0,3.4,L(3.2,4.2,k)),29,-3+3*k)
@shot('still rolling her eyes','over','dusk2',[('buzz',1.2),('zap',1.3),('buzz',1.9)])
def _(u,d,k,t):                                                   # eye roll; behind her a lamp stutters blue
    WB.discard('zx'); WB.update({'zc','lb'}); WB.discard('lg'); f=t-at('accidentally'); b=f>0 and int(t*14)%3>0; put(lyra,(1.4,3.4,0),-24,1,wide=.95,mouth='flat',op=.1,aR=(70,-46),aL=(70,-46),head=(-8+4*math.sin(t*2.4),16*math.sin(t*2.1)),lean=-4); put(noah,(-1.5,3.4,0),30,mouth='',aL=(L(20,96,ss(f/.2)),-20),aR=(L(20,90,ss(f/.2)),-26),lean=4,head=(6,10*math.sin(t*6)*(f>0))); show('lmp1',OL[1]) if b else None; show('lmp0',OL[0]) if b and int(t*9)%2 else None; ARC('c',tuple(WR()),OL[1],t,1.2) if b else None; light((.3,.75,1),(4,3.4,7),1200*b+5); cam_((-1.0+1.1*k,-4.4+.3*k,3.2),(0,4,4.8),27,-3+4*k,.01*b)
@shot(sg(256),'over','dusk2',[('swish',1.0),('thud',1.6)])
def _(u,d,k,t):                                                   # tosses him one
    f=t-at('tossing me a'); q=max(0,min(1,(f-.1)/.55)); WB.discard('zx'); WB.update({'zc','lb'}); WB.discard('lg'); put(lyra,(1.9,3.6,0),-44,1,mouth='grin',op=.4*talk(t)*(f<0),aR=(L(40,120,ss(f/.2)),10),aL=(74,14),lean=L(0,8,ss(f/.2)),head=(-3,8)); put(noah,(-1.9,3.4,0),46,mouth='',aL=(L(20,108,ss((f-.3)/.25)),0),aR=(L(20,90,ss((f-.3)/.25)),-10),head=(L(0,-10,q),-8),lean=-3); show('soda1',tuple(hand(lyra,True)+Vector((0,-.25,.45)))); 
    if q<=0: show('soda0',tuple(hand(lyra)+Vector((0,-.25,.45))))
    elif q<1: show('soda0',(L(1.0,-1.0,q),2.8,4.4+2.0*math.sin(3.14*q)),(0,560*q,0))
    else: show('soda0',tuple(hand(noah,True)+Vector((0,-.25,.4))))
    light((1,.70,.4),(0,-.4,6.6),320); cam_((.9-1.0*k,-4.6+.3*k,3.2),(0,3.4,4.5),28,3-3*k)
@shot('as the city lights','vista','dusk2',[('ping',.2),('ping',.5),('ping',.8),('shimmer',.3)])
def _(u,d,k,t):                                                   # city lights come on
    WB.discard('zx'); WB.update({'zc','lb'}); WB.discard('lg'); amb('dusk2',1-.45*k); [put(c,(x,1.5,-1.5),180,1,lR=44+8*math.sin(t*3+x),lL=44-8*math.sin(t*3+x),aR=(20,10),aL=(20,10),head=(4,h),lean=-3) for c,x,h in((noah,-1.1,-6),(lyra,1.1,6))]; light((1,.62,.32),(10,30,14),12000*(1-.5*k)); cam_((-1.6+1.6*k,-5.4,L(2.0,3.4,k)),(0,34,L(6,8,k)),23,-3+3*k)
@shot('my wrist stopped bothering','edge','dusk2',[('glug',.3)])
def _(u,d,k,t):                                                   # shows off a calm blue band
    WB.discard('zx'); WB.update({'zc','lb'}); WB.discard('lg'); o=talk(t); put(lyra,(1.25,1.0,-1.55),-22,1,mouth='grin',op=.4*o,lR=50+8*math.sin(t*3),lL=50-8*math.sin(t*3),aL=(L(30,96,ss(u/.4)),-22),aR=(60,10),head=(L(-2,8,ss(u/.4)),8),lean=2); show('soda1',tuple(hand(lyra)+Vector((0,-.25,.4)))); put(noah,(-1.25,1.0,-1.55),22,mouth='',lR=50-8*math.sin(t*2.6),lL=50+8*math.sin(t*2.6),aR=(L(70,118,pulse(t,3)),-24),aL=(-20,30),head=(-6,-14)); show('soda0',tuple(hand(noah)+Vector((.1,-.2,.4)))); light((1,.70,.42),(2.4,-2.6,5),300); cam_((-.8+.9*k,-4.6+.4*k,2.2),(0,1.0,2.7),29,-3+3*k)
@shot(sg(257),'edge','dusk2',[('hush',0),('heart',1.2)])
def _(u,d,k,t):                                                   # sly look
    WB.discard('zx'); WB.update({'zc','lb'}); WB.discard('lg'); put(lyra,(.7,1.0,-1.55),-18,1,wide=1.05,mouth='grin',op=.4*talk(t),lR=50,lL=46,aR=(70,10),aL=(20,20),head=(-2,14+4*math.sin(t*2)),side=-4,lean=5); show('soda1',tuple(hand(lyra)+Vector((0,-.25,.4)))); put(noah,(-1.9,1.0,-1.55),40,lR=50,lL=46,aL=(20,20),aR=(30,20),head=(0,-10)); light((1,.70,.42),(2.4,-2.2,5),260); cam_((.4-.3*k,-2.6+.2*k,2.8),(.3,1.0,3.0),32,2-2*k)
@shot(sg(258),'edge','dusk2',[('hush',.1),('heart',.3)])
def _(u,d,k,t):                                                   # "Never." (stiff as a board)
    WB.discard('zx'); WB.add('zc'); put(noah,(0,1.0,-1.55),4,mouth='grit' if u<.5 and talk(t)>.4 else '',lR=50,lL=50,aR=(L(70,40,ss(u/.3)),20),aL=(30,L(20,-20,ss((u-.5)/.2))),head=(-3,L(-10,14,ss(u/.5))),lean=-2,drop=0); show('soda0',tuple(hand(noah)+Vector((0,-.25,.4)))); light((1,.70,.42),(2.0,-2.2,5),240); CRACKLE('c',tuple(WR()),t,.6,int(4*ss((u-.7)/.4))); cam_((-.4+.3*k,-2.8+.2*k,2.7),(0,1.0,3.0),32,-2)
@shot('three streetlamps behind her','over','dusk2',[('buzz',.05),('zap',.3),('buzz',.8),('zap',1.0),('ping',1.4)])
def _(u,d,k,t):                                                   # three lamps go neon blue
    WB.discard('zx'); WB.update({'zc','lb'}); WB.discard('lg'); [show('lmp%d'%i,OL[i],(0,0,0),1.15) for i in(1,3,5) if u>.12*i and (u>1.6 or int(t*16+i)%3)]; p=None; put(lyra,(1.0,2.4,0),-10,1,wide=1.0,mouth='flat',op=.1,aR=(70,-46),aL=(70,-46),head=(-4,L(0,-22,ss((u-.8)/.4)))); put(noah,(-1.7,2.6,0),24,mouth='grit',aL=(96,-22),aR=(92,-26),lean=6,head=(4,10*math.sin(t*8))); CRACKLE('c',tuple(WR()),t,.8,6); [ARC('c',OL[i],(OL[i][0]+math.sin(t*9+i),OL[i][1],OL[i][2]-1.6),t,1) for i in(1,3,5)]; light((.15,.6,1),(4.4,4,7.4),1500*(.6+.4*pulse(t,30))); cam_((-1.2+1.2*k,-4.6,2.6),(1.0,6,5.4),25,-4+5*k,.015)
@shot(sg(259),'edge','dusk2',[('laugh',.1),('thud',1.0),('laugh',1.2)])
def _(u,d,k,t):                                                   # shoulder bump
    WB.discard('zx'); WB.update({'zc','lb'}); WB.discard('lg'); b=hit(u-1.0,1,5); o=pulse(t,16); q=ss((u-.8)/.2)*(1-ss((u-1.2)/.4)); put(lyra,(1.15-.35*q,1.0,-1.55),-10,1,mouth='grin',op=.8*o,lR=50+8*math.sin(t*4),lL=50-8*math.sin(t*4),aR=(40,20),aL=(-20,30),head=(-8+5*o,8),side=-10*q,lean=-3*o); put(noah,(-1.15-.35*b,1.0,-1.55),10,mouth='',lR=50,lL=46,aL=(30,14),aR=(-20,30),head=(-4,-8),side=-9*b,lean=-2); light((1,.70,.42),(1.6,-2.4,5),300); cam_((.8-.8*k,-4.2+.3*k,2.3),(0,1.0,2.8),30,3-3*k)
@shot(sg(260),'edge','dusk2',[('shimmer',.4),('hush',1.4)])
def _(u,d,k,t):                                                   # pulls his sleeve down over the clock
    WB.discard('zx'); WB.add('zc'); amb('dusk2',1-.35*k); z=ss((u-.8)/.7); put(noah,(0,1.0,-1.55),-4,mouth='',lR=50+6*math.sin(t*2.4),lL=50-6*math.sin(t*2.4),aL=(L(94,40,z),L(-20,10,z)),aR=(L(84,-20,z),L(-26,30,z)),head=(L(12,-12,z),L(-6,4,z)),lean=L(5,-6,z)); light((1,.70,.45),(2.0,-2.4,5),240); light((.2,.6,1),(-2.4,-1.4,3),120,True); cam_((-.8+.8*k,-3.6+.3*k,2.4),(0,1.0,2.8),31,-3+3*k)
@shot(sg(261),'vista','dusk2',[('choir',.1),('shimmer',.5),('shimmer',1.4)])
def _(u,d,k,t):                                                   # stars come out over the city
    WB.discard('zx'); WB.update({'zc','lb'}); WB.discard('lg'); amb('dusk2',1-.62*ss(k*1.2)); show('stars',(0,0,L(-24,-4,ss(k*1.3)))); [put(c,(x,1.5,-1.5),180,1,lR=44+8*math.sin(t*2.4+x),lL=44-8*math.sin(t*2.4+x),aR=(L(20,70,.0),10),aL=(20,10),head=(-10*k,h),lean=-3,side=s_) for c,x,h,s_ in((noah,-1.0,-4,1),(lyra,1.0,4,-5*k))]; light((1,.62,.32),(10,30,14),9000*(1-.7*k)); cam_((-1.2+1.2*k,-5.0-1.4*k,L(1.8,3.0,k)),(0,34,L(7,12,k)),23,-3+3*k)
@shot('a city that finally','vista','neon',[('choir',0),('shimmer',.6),('ping',1.6)])
def _(u,d,k,t):                                                   # last pull back
    WB.discard('zx'); WB.update({'zc','lb'}); WB.discard('lg'); amb('neon',1.25); show('stars',(0,0,-4)); [put(c,(x,1.5,-1.5),180,1,lR=44+8*math.sin(t*2.4+x),lL=44-8*math.sin(t*2.4+x),aR=(20,10),aL=(20,10),head=(-8,h),lean=-3,side=s_) for c,x,h,s_ in((noah,-1.0,-4,1),(lyra,1.0,4,-6))]; digits(lambda i,a,b:((-30+60*a,20+40*b,1+16*((a*7+b*3+t*.03)%1)),.7,0),60); light((.4,.75,1),(-8,14,8),3000); light((1,.72,.4),(8,14,8),3000,True); cam_((1.0-1.0*k,-6.4-3.4*ss(k),L(3.0,4.4,k)),(0,34,L(12,11,k)),23,2-2*k)
INK+=[sg(34)+.04,at('blocking with the cracked')+.62,at('exploded outward in')+.16,at('all back')+.02]

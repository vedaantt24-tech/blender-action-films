def RING(t,loc=(0,62,42),rx=-34,s=1.5,bolt=True,sp=14): show('skyring',loc,(rx,0,t*sp),s); [hide(e,not bolt or i!=int(t*13)%4) for i,e in enumerate(bolts)]
@shot(sg(46),'garage','in',[('whoosh',.6),('riser',.9)])
def _(u,d,k,t):                                                   # they talk over each other... the light turns white
    q=ss((u-1.0)/.3); amb('in',1+.5*q); [put(c,(x,y,0),L(r,r*.2+24,q),1,wide=1+.35*q,mouth='flat',op=(.7*pulse(t+i,17)) if q<.5 else .4,aR=(L(60+30*math.sin(t*8+i*2),120,q),L(20,-10,q)),aL=(L(30,20,q),20),head=(-10*q,L(14*math.sin(t*5+i),-24,q)),lean=L(6,-8,q)) for i,(c,x,y,r) in enumerate(((toby,-2.9,2.2,50),(maya,-.9,4.4,20),(kade,1.5,4.0,-20),(dad,3.4,2.0,-50)))]; light((.92,.96,1),(4.5,-2.5,7),3200*q*q+1); cam_((-1.0+1.6*k,-7.0+.6*k,3.0),(.2,3,4.1),26,3)
@shot('a blinding flash','street','dusk',[('laser',.1),('boom',.7)])
def _(u,d,k,t):                                                   # a white line slices the sky open
    q=ss((u-.1)/.7); amb('dusk',1+.9*hit(u-.15,1,1.6)); show('slice',(L(-210,0,q),60,L(20,30,q)),(0,-9,0)); [put(c,(x,y,0),180+r,1,aR=(L(20,120,ss((u-.3)/.25)),-14),aL=(20,24),lean=-12*ss((u-.3)/.25),head=(-20,8*math.sin(t*5+i)),lR=12*math.sin(t*5+i),lL=-12*math.sin(t*5+i)) for i,(c,x,y,r) in enumerate(((toby,-3.2,2,10),(noah,-.6,.6,0),(rina,2.0,1.6,-8),(kade,4.4,3,-14)))]; light((.9,.95,1),(0,14,16),6000*(q if q<1 else 1)*(1-.5*k)); cam_((.8-1.2*k,-7.8,1.2),(0,20,L(9,11,k)),22,-5+4*k,hit(u-.3,.2))
@shot(sg(47),'street','dusk',[('hush',0),('wind',.1)])
def _(u,d,k,t):                                                   # nothing. only a paper blowing down the road
    amb('dusk',.62); [put(c,(x,y,0),r,1,wide=1.25,head=(-6,L(-40,40,ss((k*1.2-.1*i)))),aR=(14,14),aL=(14,14),lean=-3+2*math.sin(t*3+i),side=2*math.sin(t*2+i)) for i,(c,x,y,r) in enumerate(((toby,-2.6,6,0),(kade,2.8,7,0),(maya,.3,9,0)))]; B_['sheet'].set((u*.9)%1.6+.05,(-6+7*u,1.5,1.2),1.0,.6,(2,1,1),(5,0,.3),1.7); cam_((-2.2+2.6*k,-4.2,1.3),(.2,8,3.8),25,-3)
@shot(sg(49),'street','dusk',[('birds',0),('hush','stops')])
def _(u,d,k,t):                                                   # birds in full flight... stop dead in the air
    f=t-at('every bird stops'); e=min(t,at('every bird stops')); h=max(0,f)
    for i in range(6):
        p=(-9+3.4*(e-sg(49))+i*2.1,9+2*math.sin(i*2),7.2+1.3*math.sin(i*1.7+e*3)); show('bird%d'%i,(p[0],p[1],p[2]-.12*h*math.sin(t*34+i)),(0,0,90),2.0); a=40*math.sin(e*20+i); brd[i][0].rotation_euler.y=R(-a); brd[i][1].rotation_euler.y=R(a)
    amb('dusk',.75-.25*ss(f/.4)); B_['crumb'].off(); put(toby,(-1.6,4,0),180,1,aR=(120,-10),aL=(10,14),head=(-24,10*math.sin(t*3))); put(maya,(2.0,5,0),176,1,head=(-26,-8),aR=(16,20),aL=(110*ss(f/.4),-20)); cam_((1.0-1.6*k,-4.0+.6*k,2.0),(0,9,6.6),24,-4+4*k)
@shot(sg(50),'street','dusk',[('steps',0),('skid',1.1)])
def _(u,d,k,t):                                                   # Claire runs out, skids, stares up
    z=ss((u-1.0)/.3); put(claire,(L(9,1.0,ss(u/1.15)),L(6.0,2.0,ss(u/1.15)),0),L(-62,4,z),1,wide=1+.35*z,mouth='flat',op=.5*z,**mix(run(t),dict(aR=(30,24),aL=(30,24),lean=-10,head=(-24,4*math.sin(t*4)),lR=20,lL=-14),z)); put(noah,(-3.4,4.4,0),190,aR=(20,20),aL=(20,20),head=(-22,0)); put(rina,(-5.4,6.6,0),186,.98,head=(-22,6)); cam_((.4-.6*k,-7.6+.5*k,2.6-1.2*k),(.6,2.6,4.2),27,5-8*k)
@shot(sg(51),'street','dusk',[('heart',.1),('heart',.8),('thud',1.1)])
def _(u,d,k,t):                                                   # white light drains her face
    z=ss(u/.8); amb('dusk',1-.3*z); put(claire,(0,2,0),L(8,-4,k),1.05,wide=1.35,mouth='flat',op=.5*talk(t,16)*(u>1.0),aR=(L(20,100,ss((u-1.2)/.4)),L(20,-34,ss((u-1.2)/.4))),aL=(16,16),head=(L(-18,-8,k),3*math.sin(t*22)*z),lean=-4*z,side=1.4*math.sin(t*26)*z); light((.80,.92,1),(1.2,-2.6,7),900*z); cam_((-.8+.8*k,-3.2+.6*k,3.6),(0,2,4.6),32,-4)
@shot(sg(53),'street','burn',[('drone',0),('boom',.4)])
def _(u,d,k,t):                                                   # the ring
    amb('burn',.8); RING(t,(0,L(74,60,k),L(52,42,k)),-34,1.6); [put(c,(x,y,0),180+r,.98,aR=(L(10,50,k),30),aL=(L(10,50,k),30),lean=-10*k,head=(-28,6*math.sin(t*3+i)),lR=10*math.sin(t*3+i),lL=-10*math.sin(t*3+i)) for i,(c,x,y,r) in enumerate(((noah,-1.7,1.0,0),(rina,1.7,1.4,0),(toby,-5,4,8),(claire,4.8,4,-8)))]; light((1,.72,.3),(0,24,24),4200); cam_((1.4-1.6*k,-8.6+1.0*k,1.0),(0,16,L(8.5,11.6,k)),L(23,20,k),-7+7*k,.02)
@shot('larger than the entire','vault','burn',[('drone',0),('steps',.2)])
def _(u,d,k,t):                                                   # from the clouds: the whole Vault fits under it
    amb('burn',.9); RING(t,(0,16,L(36,29,k)),-10+4*k,2.4,True,20); [put(gd[i],(x,3+i,0),180,1,aR=(130,14),aL=(20,20),lean=-14,head=(-24,0),lR=14*math.sin(t*6+i),lL=-14*math.sin(t*6+i)) for i,x in enumerate((-3.2,.2,3.4))]; light((1,.7,.25),(0,10,24),5200); cam_((-2.4+2.6*k,-15,2.2+1.0*k),(0,14,14),18,5-6*k,.03)
@shot(sg(54),'street','burn',[('zap',.1),('thunder',.3),('thunder',1.4)])
def _(u,d,k,t):                                                   # lightning walks the road
    a=max(hit(u-h,1,5) for h in(.3,1.4,2.2)); amb('burn',.7+.8*a); RING(t,(0,52,36),-34,1.5,True,30); j=sum(u>h for h in(1.4,2.2)); x=(-3.6,3.4,-1.0)[j]; y=(16,11,7)[j]; h=(.3,1.4,2.2)[j]; f=u-h
    if 0<f<.22: show('slice',(x,y,40),(0,90+4*math.sin(t*90),0),(.42,.5,.5))
    bO.set(f if f>0 else None,(x,y,.3),.6,True); [put(c,(X+L(0,2.0*(1 if X>0 else -1),ss((u-.3-.5*i)/.4)),Y-1.4*u,0),r,1,mouth='flat',op=.9,**run(t+i*.2,aR=(150,-20),aL=(150,-20),head=(10,20*math.sin(t*5)))) for i,(c,X,Y,r) in enumerate(((stu[1],-2,9,10),(stu[2],1.6,10,-10),(stu[4],.2,13,0)))]; light((1,.7,.25),(x,y,8),5000*a+600); cam_((1.8-1.6*k,-6.4,1.2),(0,13,6.6),22,-5+6*k,.25*a+.02)
@shot('burning away the','street','burn',[('fire',0),('wind',0)])
def _(u,d,k,t):                                                   # sky burns; embers come down on Noah
    amb('burn',1.1-.3*k); RING(t,(6,56,40),-34,1.5,True,24); B_['spark'].off(); B_['gold'].set((u*.75)%1.5,(0,3,9),1.6,5,(12,6,3),(1,-2,-2),1.5); put(noah,(0,1.6,0),L(150,24,ss(u/.5)),mouth='grit',aR=(L(20,112,ss((u-.3)/.3)),-24),aL=(20,30),lean=-8,head=(-14,6*math.sin(t*5)),lR=10,lL=-10); shade.put(.5+.5*ss((u-.4)/.6),(0,4.4,0),0,1.4,9,1,t); light((1,.55,.15),(3,8,8),1300); cam_((-1.2+1.2*k,-5.6+.6*k,2.0),(.2,3,4.6),26,5-3*k)
@shot(sg(55),'street','burn',[('drone',0),('boom',.3),('boom',.9),('boom',1.5)])
def _(u,d,k,t):                                                   # the voice rolls down the street
    amb('burn',.75); RING(t,(0,58,42),-34,1.5,False); [show('wave%d'%i,(0,L(46,-2,q),L(16,4,q)),(-14*(1-q),0,0),2+7*q) for i in range(4) for q in [((u*.55+i*.25)%1)]]; [put(c,(x,y,0),r,1,wide=1.3,mouth='flat',op=.5,aR=(150,-34),aL=(150,-34),lean=14+3*math.sin(t*24+i),drop=.3,lR=26,lL=-20,head=(16,6*math.sin(t*20+i))) for i,(c,x,y,r) in enumerate(((toby,-2.5,4.4,10),(maya,.1,6.6,0),(kade,2.7,4.2,-10)))]; cam_((1.0-1.2*k,-5.4,1.4),(0,8,5.2),24,-4,.06+.06*pulse(t,30))
@shot(sg(56),'chamber','void',[('boom',0),('boom','cold'),('boom','heavy')])
def _(u,d,k,t):                                                   # calm / cold / heavy: three punches in
    j=(t>at('cold heavy')-.05)+(t>at('heavy two')-.05); h=[sg(56),at('cold heavy')-.05,at('heavy two')-.05][j]; f=t-h; X=(-3.4,3.4,0)[j]; [HC(i,(x,5+.6*(x!=0),2.0+.15*math.sin(t*2+i)),-x*3,1.1,t,aR=(10+20*(j==i),20),aL=(10,20),head=(6+4*math.sin(t*2),6*math.sin(t*1.7+i))) for i,x in enumerate((-3.4,3.4,0))]; light((.8,.9,1),(X+1.2,0,8.4),420); cam_((X+.3-.3*f,L(-1.0,-.2,ss(f/.4)) if j<2 else L(.2,.8,ss(f/.4)),6.0),(X,5,6.5),36,(-5,5,0)[j],hit(f,.16))
@shot(sg(59),'chamber','void',[('choir',0),('shimmer','first crown')])
def _(u,d,k,t):                                                   # they watch two half crowns wake over a model city
    z=ss((u-.4)/.6); [HC(i,(x,y,1.6+.2*math.sin(t*2+i)),-x*5,1.05,t,aR=(L(20,100,z)+5*math.sin(t*4+i),6),aL=(L(20,100,z),6),head=(12,0),lean=8) for i,(x,y) in enumerate(((0,9.4),(-4.6,7),(4.6,7)))]; show('hsilv',(-1.2*(1-.3*z),2.8,4.6+.2*math.sin(t*3)),(20,0,60*t),1.6*z+.01); show('hgold',(1.2*(1-.3*z),2.8,4.6-.2*math.sin(t*3)),(20,0,-60*t),1.6*z+.01); B_['gold'].set((t*.8)%1.3,(1,2.8,4),2,-2); light((1,.8,.45),(1.4,1.2,5),500*z); light((.6,.65,1),(-1.4,1.2,5),500*z,True); cam_((1.6-1.6*k,-6.4+.6*k,3.0),(0,6,5.4),24,-4+4*k)
@shot(sg(60),'chamber','void',[('whoosh',.1),('tick','midnight'),('tick',1.6)])
def _(u,d,k,t):                                                   # "Surrender the carriers before midnight"
    z=ss(u/.25); HC(0,(0,5-1.0*k,1.4+.15*math.sin(t*2)),0,1.15,t,aR=(L(10,96,z)+3*math.sin(t*8),L(20,-6,z)),aL=(L(10,40,z),40),lean=L(0,12,z),head=(8,5*math.sin(t*3))); HC(1,(-4.8,8.4,2.4),14,1,t,aR=(30,20),aL=(30,20)); HC(2,(4.8,8.4,2.4),-14,1,t,aR=(30,20),aL=(30,20)); show('clock',(0,9.6,11.6),(-8,0,0),1.1); hide(ck[0],True); light((.8,.88,1),(1.5,-1.5,8),420); cam_((-1.8+1.4*k,-4.6,2.2),(0,5,6.2),25,6-5*k)
@shot('or we drop the lid','street','burn',[('riser',0),('slam',.75),('thunder',.8)])
def _(u,d,k,t):                                                   # the ring lurches down over the rooftops
    f=u-.75; q=ss((f+.12)/.14); amb('burn',.8-.35*q); RING(t,(0,50,L(44,27,q)),-28,1.7,True,30); [put(c,(x,y,0),180,1,aR=(L(30,150,q),-16),aL=(L(30,150,q),-16),lean=L(-10,16,q),drop=.5*q,lR=40*q,lL=-20*q,head=(L(-26,10,q),0),side=3*math.sin(t*26)*q) for c,x,y in((noah,-2,1.6),(rina,2,2.0),(kade,5,5))]; B_['obs'].set(f,(0,34,24),9,12,(30,6,2),life=1.6); light((1,.65,.25),(0,20,18),5200); cam_((1.2-1.0*k,-8,1.1),(0,18,L(13,9,q)),20,-6,hit(f,.6)+.05)
@shot(sg(61),'street','burn',[('zap',.5),('fire',.9)])
def _(u,d,k,t):                                                   # sparks off his shoulders
    amb('burn',.7); z=ss((u-.5)/.5); put(kade,(0,2.4,0),L(-14,6,k),1.04,mouth='flat',op=.6*talk(t)*(u<1.3),aR=(L(16,54,z),L(14,40,z)),aL=(L(16,54,z),L(14,40,z)),lean=6*z,head=(4,12*math.sin(t*4)),side=3*math.sin(t*5)); B_['spark'].set((t*1.5)%.8 if u>.5 else -1,((-1.4 if int(t*1.5)%2 else 1.4),2.4,4.9),3.6,5,life=.8); aK.set(u>1.0,(0,3.0,0),t,.8*z); put(toby,(-4,4.6,0),24,.98,wide=1.2,aR=(60,-30),aL=(60,-30),lean=-6,head=(0,-14)); light((1,.4,.05),(1.4,.4,6),420*z); cam_((-1.0+1.0*k,-4.6+.6*k,2.8),(0,2.4,4.3),28,-5+5*k)
@shot(sg(62),'street','burn',[('honk',.35)])
def _(u,d,k,t):                                                   # jabs both thumbs at the sky
    amb('burn',.75); z=ss(u/.15); put(kade,(0,2.6,0),0,1.04,mouth='flat',op=.9*talk(t,26),aR=(L(40,150,z)+10*math.sin(t*22),L(40,20,z)),aL=(L(40,60,z),50),lean=-10*z,head=(-14,14*math.sin(t*12))); aK.set(True,(0,3.2,0),t,.8); put(maya,(-3.4,5,0),20,1,aL=(60,40),aR=(60,40),head=(-10,12)); put(toby,(3.4,5,0),-20,.98,aL=(56,50),aR=(56,50),head=(-10,-12),mouth='flat',op=.5); light((1,.4,.05),(1.5,.4,6),420); cam_((.8-.5*k,-4.2,2.4),(0,2.6,4.4),28,5)
@shot(sg(63),'street','burn',[('whisper',.1),('boom',.1)])
def _(u,d,k,t):                                                   # Claire names them
    amb('burn',.55); put(claire,(0,2.0,0),L(-20,6,ss(u/.6)),1.05,wide=1.2,mouth='flat',op=.4*talk(t,15),aR=(L(20,70,ss((u-.4)/.4)),L(20,-46,ss((u-.4)/.4))),aL=(14,14),head=(-4,8*math.sin(t*2.6)),lean=5); RING(t,(10,60,40),-34,1.3,True); light((1,.75,.5),(-1.6,-1.6,5.6),300); cam_((-1.3+.9*k,-3.2+.4*k,3.7),(.1,2,4.5),30,-3)
@shot(sg(64),'vault','storm',[('stamp',.1),('stamp','above the syndicate')])
def _(u,d,k,t):                                                   # Guild below, Syndicate below, Council on top
    q=ss((t-sg(65)+.08)/.2); HC(0,(0,9,5.6+.2*math.sin(t*2)),0,1.35,t,aR=(40,50),aL=(40,50),head=(16,0)); [HC(i,(x,10,4.6),-x*3,1.1,t,aR=(20,20),aL=(20,20),head=(14,0)) for i,x in((1,-4.6),(2,4.6))]; [put(gd[i],(-4.4+1.7*i,3.4+i*.6,0),14,.92,aR=(70+10*math.sin(t*9+i),6),aL=(20,20),lean=8,lR=16*math.sin(t*7+i),lL=-16*math.sin(t*7+i)) for i in range(3) if i<2]; [put(syn[i],(1.7+2.0*i,3.4+i*.6,-5.6*(1-q)),-14,.92,aR=(80+10*math.sin(t*9+i),6),aL=(20,20),lean=8) for i in range(2)]; bW.set(u-.1 if u>.1 else None,(-3.4,3,.2),.3,True,False); light((.8,.88,1),(0,5.4,12),800); cam_((1.4-1.4*k,-9.6+.6*k,1.4),(0,6,L(4.8,6.6,q)),23,-5,hit(t-sg(65),.14))
@shot(sg(66),'vault','storm',[('clang',.5),('clang',1.1),('clang',1.7),('clang',2.3)])
def _(u,d,k,t):                                                   # a hundred years of war, on strings
    a=[pulse(t+i,10) for i in range(3)]; [put(gd[i],(x-.5*a[i],y,0),64,1,aR=(60+60*a[i],4),aL=(50,30),lean=16*a[i],lR=26*math.sin(t*10+i),lL=-26*math.sin(t*10+i)) for i,(x,y) in enumerate(((-2.0,3.4),(-1.0,7.4),(-5.0,6.0)))]; [put(syn[i],(x+.5*a[i],y,0),-64,1,aR=(60+60*(1-a[i]),4),aL=(50,30),lean=16*(1-a[i]),lR=-26*math.sin(t*10+i),lL=26*math.sin(t*10+i)) for i,(x,y) in enumerate(((2.0,3.4),(3.0,7.4),(5.6,5.0)))]; B_['spark'].set((t*1.65)%.6,(0,3.2,4.0),5,8,life=.6)
    HC(0,(0,13,L(7,8.6,k)),0,1.9,t,aR=(96+12*math.sin(t*9),30),aL=(96-12*math.sin(t*9),30),head=(24,0),lean=16); light((1,.8,.5),(0,2.4,4.4),700*pulse(t,10)); light((.7,.8,1),(0,9,16),900,True); cam_((-1.8+2.6*k,-7.6,1.5),(0,6,5.4),23,-5+7*k,.05)
@shot('just to keep the people','chamber','void',[('whoosh',.2),('chain',.5)])
def _(u,d,k,t):                                                   # Council hands pull glowing strings
    HC(0,(0,7,2.4),0,1.4,t,aR=(100+22*math.sin(t*6),26),aL=(100-22*math.sin(t*6),26),head=(20,8*math.sin(t*3)),lean=12); p,q=hand(hc[0]),hand(hc[0],True); [put(c,(x,2.6,.25*abs(math.sin(t*6+i))),-x*6,.62,aR=(110+50*math.sin(t*6+i),20),aL=(110-50*math.sin(t*6+i),20),lR=30*math.sin(t*6+i),lL=-30*math.sin(t*6+i),head=(0,16*math.sin(t*6))) for i,(c,x) in enumerate(((gd[0],-2.2),(syn[0],2.2)))]; chains('chA',tuple(p),tuple(hand(gd[0])),.3); chains('chB',tuple(q),tuple(hand(syn[0],True)),.3); light((.8,.88,1),(0,2.4,11),900); light((1,.7,.3),(0,.4,3),300,True); cam_((.9-1.2*k,-6.4+.4*k,2.0),(0,5,5.4),24,-4)
@shot('while they hunted down','street','night',[('steps',0),('zap',.6),('zap',1.3)])
def _(u,d,k,t):                                                   # a crowned kid runs; porcelain masks glide after
    y=22-9.5*u; put(stu[4],(1.2*math.sin(t*2.4),y,0),0,.96,wide=1.35,mouth='flat',op=.8,**run(t,head=(0,40*math.sin(t*4)))); show('hsilv',(1.2*math.sin(t*2.4),y,6.0),(0,0,200*t),1.1); [HC(i,(x,y+6.5+abs(x)*.4-1.6*k,1.6+.4*math.sin(t*3+i)),-x*2,1.25,t,aR=(110+8*math.sin(t*7+i),4),aL=(110,4),lean=26,head=(-4,0)) for i,x in enumerate((0,-4.2,4.2))]; light((.8,.9,1),(0,y+3,8),1200); cam_((-1.4+1.8*k,y-7.0,1.3),(0,y+2,4.8),24,-6+8*k,.05)
@shot(sg(67),'street','burn',[('freeze',.2),('shimmer','cold')])
def _(u,d,k,t):                                                   # silver flares; frost on his cap
    z=ss((u-.2)/.3); amb('burn',.55); put(noah,(0,2,0),L(-10,4,k),mouth='grit',aR=(L(16,132,ss((u-1.0)/.3)),L(14,-22,ss((u-1.0)/.3))),aL=(20,24),head=(6*z,L(0,14,z)+3*math.sin(t*30)*z),side=5*z,lean=4); shade.put(1,(0,4.4,0),0,1.5,12*z,1+.25*z*pulse(t,16),t); B_['frost'].set((t*1.3)%1 if z>.2 else -1,(.4,1.6,5.2),1.6,1.5,life=1); light((.6,.8,1),(1.4,-.6,6.6),700*z); cam_((.9-.8*k,-3.8+.4*k,3.6),(0,2.2,L(4.6,5.6,z)),28,-5+3*k,hit(u-.2,.08))
@shot(sg(68),'street','burn',[('choir',.1),('ping',.3)])
def _(u,d,k,t):                                                   # and hers answers
    a=pulse(t,9); amb('burn',.5); put(noah,(-1.9,2.2,0),14,mouth='grit',head=(-4,14),aR=(20,20),aL=(50+20*a,30)); shade.put(1,(-2.5,5.2,0),8,1.55,11,1+.2*a,t,head=(0,14)); put(rina,(1.9,2.2,0),-14,1,wide=1.2,head=(-4,-14),aR=(50+20*a,30),aL=(20,20)); G((2.5,5.2,0),-8,1.5,t,1+.25*a,head=(0,-14)); light((1,.72,.3),(2.4,2.4,9),900*a+200); light((.6,.7,1),(-2.4,2.4,9),900*(1-a)+200,True); cam_((.8-.8*k,-7.4+.9*k,2.0),(0,3.4,5.6),24,-4+4*k)
@shot(sg(69),'street','burn',[('heart',.1),('boom',1.2)])
def _(u,d,k,t):                                                   # it lands: he turns to camera
    z=ss((u-1.0)/.25); amb('burn',.6); put(noah,(0,2.2,0),L(120,6,z),mouth='grit' if z>.5 else '',aR=(L(70+12*math.sin(t*8),50,z),L(-10,34,z)),aL=(L(20,50,z),L(20,34,z)),lean=L(6,14,z),head=(L(6,-4,z),4*math.sin(t*20)*z),lR=L(18,8,z),lL=L(-18,-8,z)); shade.put(1,(-.4,4.9,0),L(60,0,z),1.5,9,1,t); put(claire,(4.0,5.4,0),-24,1,aR=(60,-34),head=(8,-8),lean=6); light((.6,.7,1),(-2,-1,5),300); cam_((-1.3+1.3*k,-4.8+1.3*k,3.0),(0,2.4,4.5),28,-6+6*k,hit(u-1.1,.08))
@shot(sg(70),'street','burn',[('thud',.1)])
def _(u,d,k,t):                                                   # "No." hand up
    z=ss(u/.15); amb('burn',.65); put(rina,(.2,2.0,0),L(20,-4,z),1,mouth='flat',op=.8*(u<.4),aR=(L(20,98,z),L(14,-20,z)),aL=(16,18),head=(4,16*math.sin(u*14)*(u<.9)),lean=8*z); G((.6,4.8,0),0,1.5,t,1,aR=(L(20,90,z),0),aL=(20,20)); light((1,.72,.3),(.4,3.6,6),650); cam_((-.8+.4*k,-3.6,3.6),(.1,2,4.4),30,4)
@shot('They kept her down','chamber','void',[('chain',.2),('growl',.8)])
def _(u,d,k,t):                                                   # Elena pulls against the chains
    a=abs(math.sin(t*4.5)); ORB(t); MOM(t,(0,7-.9*a,0),0,True,aR=(50+40*a,56),aL=(50+40*(1-a),56),lean=14+14*a,head=(6,18*math.sin(t*4.5)),mouth='flat',op=.8*a,lR=30*a,lL=-30*a); light((.5,.4,1),(0,9.5,7),900); light((1,.7,.35),(1.8,1,5),300,True); cam_((-1.8+1.6*k,-3.4,1.6),(0,7,4.4),26,-5,.06*a)
@shot('because she broke the','void','void',[('riser',0),('crack',.9),('smash','in half'),('boom','in half')])
def _(u,d,k,t):                                                   # she brings the First Crown down over her knee
    f=t-at('in half before'); g=max(0,f); z=ss((f+.16)/.16); lift_=ss(u/.5); put(elena,(0,3,0),0,1.05,mouth='flat',op=.9*z,wide=1.1,aR=(L(L(70,158,lift_),66,z),L(-4,14,z)),aL=(L(L(70,158,lift_),66,z),L(-4,14,z)),lean=L(-10,26,z),lR=L(0,64,z),lL=-14*z,drop=.25*z,head=(L(-14,14,z),0))
    if f<0: show('fullcrown',(0,2.2-1.4*z,L(L(5,8.4,lift_),3.6,z)),(8*math.sin(t*30)*lift_,0,40*t),.62)
    else: show('hsilv',(-.3-4.2*g,.8,3.8+3*g-3*g*g),(200*g,-300*g,0),1.7); show('hgold',(.3+4.2*g,.8,3.8+3*g-3*g*g),(200*g,300*g,0),1.7)
    bO.set(f if f>0 else None,(0,.8,3.8),.8,False,False); bW.set(f-.05 if f>.05 else None,(0,1,3.8),.5,True); B_['gold'].set(f,(.6,.6,3.8),7,5); B_['silver'].set(f,(-.6,.6,3.8),7,5); light((1,.85,.55),(0,-.6,6.5),700+3000*hit(f,1,4)); cam_((1.4-1.4*k,-6.6+.5*k,1.8),(0,2.6,4.8),26,-5+5*k,hit(f,.4))
@shot('so they could never','chamber','void',[('whoosh',.2),('clang',.9),('growl',1.3)])
def _(u,d,k,t):                                                   # masks grab, halves slip through their fingers
    z=ss((u-.2)/.5); [HC(i,(x*(1-.35*z),7-1.4*z,1.4+.2*math.sin(t*3+i)),-x*9,1.15,t,aR=(L(20,112,z)+10*math.sin(t*16+i),-4),aL=(L(20,112,z)-10*math.sin(t*16+i),-4),lean=22*z,head=(-10,10*math.sin(t*7))) for i,x in enumerate((0,-4.8,4.8))]; q=u*1.0; show('hsilv',(-1.0-1.0*math.sin(q*3),3.4-1.6*k,6.0+1.2*math.sin(q*4)),(120*t,90*t,0),1.5); show('hgold',(1.0+1.0*math.sin(q*3+1),3.4-1.6*k,6.0+1.2*math.sin(q*4+2)),(-120*t,90*t,0),1.5); light((1,.8,.45),(1,1.4,7),500); light((.65,.7,1),(-1,1.4,7),500,True); cam_((-1.4+2.0*k,-6.0,2.4),(0,5,6.0),25,5-7*k,.04)
@shot('and rule the world','street','burn',[('boom',.1)])
def _(u,d,k,t):                                                   # what they wanted: a giant with the crown, a bowing street
    amb('burn',.6); HC(0,(0,26,-2),0,3.6,t,aR=(40+30*k,50),aL=(40+30*k,50),head=(18,0)); show('fullcrown',(0,24.5,16.8),(10,0,60*t),1.5); [put(stu[i],(x,y,0),180,1,drop=.7,lean=30+6*math.sin(t*5+i),lR=60,lL=-10,head=(30,0),aR=(30,10),aL=(30,10)) for i,(x,y) in enumerate(((-3.6,6),(0,4.6),(3.6,6),(-1.9,9),(1.9,9)))]; light((1,.75,.35),(0,18,20),5000); cam_((1.0-.8*k,-6.8,2.0),(0,14,8.0),21,-3)
@shot(sg(72),'street','burn',[('rustle',.2),('rustle',.9),('rustle',1.5)])
def _(u,d,k,t):                                                   # bag, bag, stamp it down
    amb('burn',.85); a=[ss((u-h)/.3) for h in(.15,.9)]; st_=hit((u-1.7)%.35,1,9) if u>1.7 else 0; show('backpack',(0,.8,.9-.12*st_),(0,0,0),1.25); put(toby,(0,2.9,0),0,.98,mouth='grin' if u>1.6 else 'flat',op=.4,aR=(L(110,56,a[0])+20*st_,-12),aL=(L(110,56,a[1])-20*st_,-12),lean=14+12*st_,head=(20,8*math.sin(t*9)),drop=.15); show('chips',(-.35,.9,L(6.0,3.0,a[0])),(0,14*math.sin(t*14),0),.95); show('chips3',(.45,.9,L(6.6,3.1,a[1])),(0,-14*math.sin(t*13),0),.95); show('crate',(0,1.0,-1.0),(0,0,0),1.0); cam_((-1.2+1.6*k,-4.6,4.4-1.0*k),(0,1.6,3.4),29,5-8*k,.05*st_)
@shot(sg(73),'street','burn',[('honk',.1),('whoosh','sneak in'),('boom','blow up'),('boing','wait for')])
def _(u,d,k,t):                                                   # sneak / kaboom / dinner
    j=sum(t>h-.06 for h in(sg(74),sg(75),sg(76))); h=[sg(73),sg(74),sg(75),sg(76)][j]; f=t-h; z=back(f/.2); amb('burn',.9); K_=[dict(aR=(L(20,60,z),50),aL=(L(20,60,z),50),head=(-6,12*math.sin(t*8)),lean=-4),dict(aR=(80+16*math.sin(t*12),-10),aL=(80-16*math.sin(t*12),-10),lean=26,drop=.5,lR=40*math.sin(t*9),lL=-40*math.sin(t*9),head=(-16,26*math.sin(t*6))),dict(aR=(L(60,168,z),L(-20,44,z)),aL=(L(60,168,z),L(-20,44,z)),lean=-10,drop=-.6*abs(math.sin(min(1,f/.4)*3.14)),head=(-16,0)),dict(aR=(86+24*math.sin(t*12),-32),aL=(64,-30),head=(4,14),lean=2,side=6)][j]
    put(toby,(L(0,-1.6,ss(f/.6)) if j==1 else 0,2.4,0),(0,50,0,-10)[j],.98,wide=1.15,mouth='grin' if j==3 else 'flat',op=.9*talk(t),**K_); bO.set(f if j==2 else None,(0,3.6,5),.55,False,True); show('chips',(.7,.9,3.3),(0,8*math.sin(t*8),0),1.0) if j==3 else None; put(noah,(3.4,4.6,0),-24,aR=(20,14),aL=(74,-34),head=(4,-12)); put(maya,(-3.6,4.8,0),24,1,aR=(150,-24),aL=(12,14),head=(18,8)); cam_((.4-.3*(-1)**j,(-5.0,-4.2,-6.0,-3.8)[j]+.3*f,(3.2,1.8,2.2,3.7)[j]),(0,2.6,(4.0,3.4,4.6,4.1)[j]),29,(-3,5,-5,2)[j],hit(f,.12))
@shot(sg(77),'street','burn',[('boom',.2),('drone',0)])
def _(u,d,k,t):                                                   # line up: six of them walk at camera
    y=8-2.6*u; amb('burn',.7); RING(t,(0,70,44),-34,1.5); [put(c,(x,y+abs(x)*.4,0),0,1 if c is not kade else 1.04,**(dict(mouth='grit') if c is noah else {}),**walk(t+i*.13,1.6,30,head=(-4,0))) for i,(c,x) in enumerate(((noah,0),(rina,2.3),(claire,-2.3),(kade,4.6),(maya,-4.6),(toby,6.6)))]; shade.put(1,(0,y+3.4,0),0,1.7,11,1,t); aS.set(True,(0,y+3.4,0),t,1.0); light((1,.6,.25),(0,y+7,8),2200); cam_((.8-.8*k,y-9.6,1.0),(0,y,4.6),24,-3,hit(u-.2,.08))
@shot(sg(78),'depot','innight',[('steps',0),('buzz',.3)])
def _(u,d,k,t):                                                   # Vale waits by the elevator; they file in
    show('lift',(1.6,12,.3)); put(vale,(1.4,6.6,0),L(-10,8,k),1.06,aR=(16,14),aL=(L(20,60,ss((u-2.2)/.4)),-20),head=(-2,-10+10*math.sin(t*1.6)),lean=-2+2*math.sin(t*2)); y=-4.0+2.2*u; [put(c,(x,min(1.8,y-dy),0),184,1,**walk(t+i*.2,1.5,26 if y-dy<1.8 else 0)) for i,(c,x,dy) in enumerate(((noah,-2.2,0),(rina,.2,1.4),(claire,2.6,.8)))]; light((.8,.88,1),(1.5,9.6,7),1300); cam_((-3.4+2.0*k,-7.4+1.2*k,L(6.4,3.4,ss(k*1.3))),(.4,5,4.0),24,5-5*k)
@shot(sg(79),'depot','innight',[('whoosh',.1),('ping','keycard')])
def _(u,d,k,t):                                                   # not an army: two medics, one keycard
    z=ss((t-sg(80))/.3); q=ss((t-at('and a keycard')+.05)/.2); put(vale,(0,3.4,0),0,1.06,mouth='flat',aR=(L(40,64,z)*(1-q)+96*q,L(40,60,z)*(1-q)-8*q),aL=(L(40,64,z),L(40,60,z)),head=(0,L(12*math.sin(t*5),0,q)),lean=4*q); [put(gd[i],(L(x*2.4,x,z),6.0,0),-x*4,.98,aR=(150*z+4*math.sin(t*9+i),-14),aL=(14,14)) or hide(gd[i].spear,True) for i,x in((0,-3.2),(1,3.2))]; 
    if q>.05: held('card',vale,rot=(90,0,0),scale=1.3*q)
    light((.8,.88,1),(0,6,8),900); light((1,.75,.4),(.8,-1.6,5),260*q,True); cam_((1.0-1.0*k,-5.4+.9*k,2.8),(0,3.6,4.3),27,-4+4*k)
@shot(sg(81),'depot','innight',[('heart',.2),('clang',1.5)])
def _(u,d,k,t):                                                   # pulls the Guild badge off her own chest
    z=ss((u-1.2)/.4); q=ss((u-1.8)/.4); put(vale,(0,3,0),L(14,-4,k),1.06,mouth='flat',op=.5*talk(t,17),aR=(L(20,78,z)-30*q,L(14,-46,z)+60*q),aL=(20,16),head=(L(0,20,z)-16*q,8*math.sin(t*2)),lean=5*z,side=3*math.sin(t*2)); B_['gold'].set(u-1.75,(-.4,1.6,3.6),3,8); put(gd[0],(-3.8,6.4,0),16,.98,head=(14,0),aR=(12,8),aL=(12,8)); hide(gd[0].spear,True); put(claire,(3.2,.4,0),150,1,aR=(14,14),aL=(20,20),head=(0,8*math.sin(t*2))); light((.85,.9,1),(-1.5,-1,6.5),330); cam_((-1.2+1.0*k,-4.8+.6*k,3.6),(.3,2.8,4.3),29,3-3*k)
@shot('tossing the keycard','depot','innight',[('whoosh',.15),('spin',.2),('thud',.95)])
def _(u,d,k,t):                                                   # card spins through the air, Claire snaps it up
    f=u-.2; q=max(0,min(1,f/.75)); put(vale,(-3.0,4.4,0),52,1.06,aL=(L(20,96,ss(f/.15)),-4),aR=(12,14),lean=12*ss(f/.15),tw=20*ss(f/.15)); z=ss((f-.55)/.2); put(claire,(2.8,3.0,0),-56,1,wide=1.2,mouth='grin' if q>=1 else 'flat',aR=(L(30,112,z),L(20,-6,z)),aL=(24,24),lean=L(-4,8,z),head=(-6,-6)); 
    if q<1: show('card',(L(-1.6,1.4,q),L(3.4,2.4,q),4.2+2.2*math.sin(3.14*q)),(900*f,300*f,0),1.35)
    else: held('card',claire,rot=(90,0,0),scale=1.3)
    light((1,.8,.45),(0,1.4,6),420); cam_((-.6+1.0*k,-6.4+.6*k,2.6),(.1,3.4,4.6),27,-5+7*k,hit(f-.75,.08))
@shot(sg(82),'depot','innight',[('drone',.2),('boom',1.4)])
def _(u,d,k,t):                                                   # she points down; the floor hums
    z=ss((u-1.1)/.25); show('lift',(0,8.6,.3)); [show('wave%d'%i,(0,4.4,.08),(90,0,0),.6+5*q) for i in range(3) for q in [((u*.7+i*.33)%1)]] if u>1.0 else None; put(vale,(0,4.6,0),L(16,0,z),1.06,mouth='flat',op=.5*talk(t,17),aR=(L(56+16*math.sin(t*5),26,z),L(26,-6,z)),aL=(L(56-16*math.sin(t*5),14,z),26),lean=12*z,head=(L(0,22,z),6*math.sin(t*3))); light((.6,.6,1),(0,1.6,.9),260*z); light((.85,.9,1),(-2,0,7),420,True); cam_((1.6-1.4*k,-5.4+.8*k,L(2.0,5.2,z)),(0,4.4,L(4.2,2.6,z)),26,-4+6*k,.04*z)
@shot(sg(83),'depot','innight',[('steps',0)])
def _(u,d,k,t):                                                   # "Go get your mother" - Noah is already running
    put(noah,(L(.6,-.4,k),L(1.0,9.6,k*k),0),180,**run(t)); put(vale,(-2.8,3.2,0),60,1.06,mouth='flat',op=.7,aL=(96,-10),aR=(16,16),lean=8,head=(0,10)); show('lift',(0,12,.3)); put(rina,(L(3.4,1.6,k),L(-.6,7.4,k),0),180,1,**run(t+.2)); light((1,.8,.45),(0,10,8),1500); cam_((1.4-1.0*k,-6.8+1.6*k,1.8),(0,6,4.0),25,5,.04)
def lift_team(t,z=0,jolt=0,lean=0): show('lift',(0,3,z)); [put(c,(x,y,z+.02),r,.86,**(dict(mouth='grit') if c is noah else dict(wide=1.2,mouth='flat',op=.5*jolt)),aR=(20+90*jolt,30),aL=(20+90*jolt,30),lR=16+10*jolt,lL=-16-10*jolt,lean=lean+3*math.sin(t*11+i),side=3*math.sin(t*13+i),head=(-4-10*jolt,8*math.sin(t*3+i)),drop=.25*jolt) for i,(c,x,y,r) in enumerate(((noah,-.6,1.4,0),(rina,1.6,1.8,-8),(claire,-2.7,2.8,12),(kade,3.1,4.0,-14),(maya,.6,4.6,0),(toby,-1.6,5.2,8)))]
@shot(sg(84),'shaft','void',[('slam',.1),('rumble',.2),('riser',.9)])
def _(u,d,k,t):                                                   # the floor drops
    q=ss(u/.4); shaft(t,14+26*k); lift_team(t,3.4*(1-q)-.1,max(0,1-u*1.2),0); light((.85,.92,1),(0,-1.6,7),500+300*pulse(t,26)); cam_((2.0-1.6*k,-9.0+1.0*k,5.0-2.2*k),(0,3,3.6),23,-6+5*k,hit(u-.05,.3)+.03)
@shot('down deeper than','shaft','void',[('rumble',0),('wind',.2)])
def _(u,d,k,t):                                                   # looking down the shaft, rings racing past
    shaft(t,52); lift_team(t,0,.35+.2*math.sin(t*9),-4); B_['gold'].set((t*1.4)%.9,(0,2,-4),3,-26,(9,6,2),life=.9); light((.85,.92,1),(0,-1,7),420+400*pulse(t,40)); cam_((L(-3.4,3.2,ss(k)),-7.6,L(9.4,1.2,ss(k))),(0,3,3.0),23,L(10,-8,k),.05)
@shot('we hit a cavernous','chamber','void',[('boom',.1),('smash',.15),('glass',.2)])
def _(u,d,k,t):                                                   # lands hard on cracked black glass
    f=u-.1; q=ss((f+.1)/.1); lift_team(t,9*(1-q),hit(f,1,2.2),L(0,10*hit(f,1,3),q)); P['lift'].location=(0,3,9*(1-q)); bW.set(f if f>0 else None,(0,1,.2),.9,True,True); B_['shardb'].set(f,(0,1,.4),8,12,(9,5,.2)); smoke(f-.05,(0,0,.4),1.1); ORB(t); light((.6,.55,1),(0,-1,8),900); cam_((-2.6+2.2*k,-10.2+.8*k,L(1.2,2.6,k)),(0,4.4,4.6),21,6-5*k,hit(f,.5))
@shot(sg(85),'chamber','void',[('drone',0),('hush',1)])
def _(u,d,k,t):                                                   # push in on the sphere
    z=ss(k); ORB(t*1.6,(0,14.5,8.2),1.2+.12*math.sin(t*5)); [put(c,(x,y,0),180+r,.96,aR=(20+20*k,20),aL=(20+20*k,20),head=(-16,6*math.sin(t*2+i)),lean=-4) for i,(c,x,y,r) in enumerate(((noah,-1.6,3.4,-6),(rina,1.7,3.8,6)))]; light((.5,.4,1),(0,10.4,8),1500); B_['mote'].set((t*.6)%1.3,(0,14,8),4.4,0,(8,3,6)); cam_((2.0-2.0*k,L(-6.0,1.0,z),L(1.8,5.6,z)),(0,14,L(6.6,8.0,z)),L(23,28,z),-8+8*k)
@shot(sg(86),'chamber','void',[('zap',.1),('zap','no shadow')])
def _(u,d,k,t):                                                   # Kade's flame dies; Noah's shadow is sucked flat
    q=ss((t-sg(87)+.02)/.35); a=ss((u-.1)/.25); amb('void',1-.6*q); put(kade,(-2.2,3.6,0),20,1.02,wide=1.3,mouth='flat',op=.5,aR=(98,-6),aL=(20,24),head=(14,-6)); p=hand(kade,False,-2.3); flame(p,t,.45*(1-a)+.01) if a<.98 else None; put(noah,(1.9,3.0,0),-14,mouth='grit',aR=(40+40*q,40),aL=(40+40*q,40),lean=-8*q,head=(14*q,L(0,40,q))); shade.put(L(1,.02,q),(2.4,5.6,0),-10,1.5*(1-.4*q),9*(1-q),1-q,t); light((1,.4,.05),(p.x,p.y-.8,p.z+.8),700*(1-a)); light((.45,.35,1),(0,9,8),700,True); cam_((.8-.9*k,-5.6+.5*k,3.0),(0,3.6,4.3),25,-4)
@shot(sg(88),'chamber','void',[('drone',0),('skid',.4),('skid',.9)])
def _(u,d,k,t):                                                   # leaning back against the pull, boots sliding
    ORB(t*2,(0,15,7),1.4); s_=1.7*k; [put(c,(x,2.6+s_+dy,0),r,.98,**(dict(mouth='grit') if c is noah else dict(wide=1.3,mouth='flat',op=.7)),aR=(100+20*math.sin(t*19+i),50),aL=(100-20*math.sin(t*17+i),50),lean=24+3*math.sin(t*21+i),lR=34,lL=6,head=(-10,10*math.sin(t*9))) for i,(c,x,r,dy) in enumerate(((noah,-2.4,6,0),(rina,.1,0,.7),(toby,2.7,-6,.2)))]; B_['shardb'].set((t*1.1)%1.0,(0,1,.3),1.5,-3,(8,5,.2),(0,13,2),1.0); light((.5,.4,1),(0,10,6),1200); light((.8,.8,1),(-2,-2,6),240,True); cam_((-1.4+1.2*k,-6.4+1.2*k,1.4),(0,4,4.2),24,6-3*k,.06)
@shot(sg(89),'chamber','void',[('chain',.1),('heart','my mom')])
def _(u,d,k,t):                                                   # along the chain to her
    z=ss(k*1.1); ORB(t); MOM(t,(0,7,0),0,True,head=(22,4*math.sin(t*2)),lean=14,aR=(24+3*math.sin(t*3),66),aL=(24,66)); light((.5,.4,1),(0,9.6,7),800); light((1,.74,.4),(.6,1.4,5.6),420*ss((t-at('my mom tired')+.3)/.4),True); cam_((L(-5.4,-.8,z),L(3.6,-1.2,z),L(6.8,3.6,z)),(L(-4.0,0,z),7.4,L(6.4,4.2,z)),L(33,28,z),L(12,0,z))
@shot(sg(90),'chamber','void',[('chain',.2),('hush',.6)])
def _(u,d,k,t):                                                   # tired. thin.
    MOM(t,(0,7,0),L(-8,4,k),True,head=(26-8*ss((u-.6)/.4)+2*math.sin(t*5),-8+10*k),lean=12+2*math.sin(t*4),wide=.7,side=2*math.sin(t*2.4)); light((1,.74,.42),(1.6,3.2,6.4),260); light((.5,.4,1),(-2,9.4,7),700,True); cam_((-1.2+1.4*k,2.6+.3*k,4.2),(0,7,4.6),34,-5+6*k)
@shot(sg(92),'chamber','void',[('whoosh',.1)])
def _(u,d,k,t):                                                   # bare light under her boots
    MOM(t,(0,7,0),0,True,head=(24,0),lR=4*math.sin(t*3),lL=-4*math.sin(t*3)); show('wave0',(0,7,.06),(90,0,0),1.3+.3*math.sin(t*4)); light((.9,.92,1),(0,3.4,1.2),150); cam_((2.0-2.6*k,1.6,.7+.5*k),(0,7,1.1+1.4*k),30,-7+9*k)
@shot('because she had given','void','void',[('choir',0),('shimmer',.8)])
def _(u,d,k,t):                                                   # the day he was born: half her shadow pours into the baby
    z=ss((u-.5)/1.2); a=math.sin(t*2.2); put(elena,(0,3,0),0,1.05,mouth='grin',aR=(66,-40+4*a),aL=(66,-40+4*a),head=(20,8*a),lean=8,side=5*a); show('bundle',(.1*a,.95,3.2+.1*a),(-24,8*a,4*a),1.15); BS(esh,(0,5.6,0),0,1.6*(1-.42*z),aR=(60,30),aL=(60,30),head=(16,0)); B_['silver'].set((t*1.2)%.9,(0,3.6,6.4),1.8,2,(2,.5,1),(0,-3.4,-3.6),.9); light((.75,.85,1),(0,-1.0,5.5),420+300*z); cam_((-1.2+1.6*k,-4.8+.9*k,3.8),(0,2.4,4.2),29,4-4*k)
@shot(sg(93),'chamber','void',[('steps',.1),('heart',0)])
def _(u,d,k,t):                                                   # "Mom!" - flat-out sprint
    y=-5+5.0*u; ORB(t); MOM(t,(0,10,0),0,True,head=(20*(1-k),0)); put(noah,(.7,y,0),180,1,**run(t,aR=(120 if u<.4 else 100*math.sin(t*17),10))); light((1,.75,.42),(0,7.4,6),900); light((.6,.6,1),(-1,y-3,6),420,True); cam_((-2.2+.8*k,y-7.0,2.2),(.2,y+5,4.0),25,-6+5*k,.07)
@shot(sg(95),'chamber','void',[('shimmer',.8)])
def _(u,d,k,t):                                                   # she looks up... and smiles
    z=ss((u-.2)/.6); q=ss((u-1.2)/.3); MOM(t,(0,7,0),0,True,head=(L(26,-6,z),L(-10,4,z)),lean=L(14,6,z),mouth='grin' if q>.3 else 'flat',op=.1,wide=L(.75,1.08,z),aR=(L(24,54,q),60),aL=(L(24,54,q),60)); light((1,.76,.45),(1.4,2.4,6.2),200+260*z); light((.5,.4,1),(-2,9.4,7),600,True); cam_((.8-.8*k,2.2+.6*k,4.5),(0,7,4.8),35,3-3*k)
@shot(sg(95)+1.75,'chamber','void',[('steps',0),('heart',.5)])
def _(u,d,k,t):                                                   # fingertips almost touching
    q=ss(u/.8); MOM(t,(0,8,0),0,True,mouth='grin',op=.35*talk(t,16),aR=(L(40,84,q),30),aL=(L(40,60,q),40),lean=20,head=(-4,4*math.sin(t*3)),lR=20,lL=-16); put(noah,(-1.9,L(1.0,4.3,q),0),170,1,**mix(run(t),dict(aR=(96+4*math.sin(t*10),0),aL=(60,24),lean=16,lR=24,lL=-24,head=(-8,0)),q)); light((1,.78,.48),(-1.6,3.4,6.6),700); light((.6,.6,1),(3,-1,6),500,True); cam_((2.8-.8*k,-1.4,3.4),(0,6,4.2),26,-3)

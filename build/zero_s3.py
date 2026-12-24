_SKY=lambda t:show('clouds',(0,0,-5))
def BR(t,door=0): _SKY(t); vdoor((0,54,0),door)
def GOLDL(e=200,x=0,y=0,z=7): light((1,.72,.32),(x,y,z),e)
def SHL(on=1,k=None):                                              # guards' shields and batons on or off
    for i,c in enumerate(eg): 
        if k is None or i in k: hide(c.shl,not on)
def BAT(on=1):
    for c in eg: hide(c.bat,not on)
@shot(sg(141),'bridge','heaven',[('ping',.1),('clank',.4),('rumble',.4)])
def _(u,d,k,t):                                                   # freight doors part onto white marble
    _SKY(t); z=ss((u-.2)/.9); show('gdoors',(0,-1.5,0)); [setattr(e.location,'x',sx*3.7*z) for e,sx in zip(GDL,(-1,1))]; [put(c,(x,-3.4,0),180,1,aR=(20,18),aL=(20,18),head=(-4,8*math.sin(t*2+x))) for c,x in((noah,-1.2),(lyra,1.2))]; GOLDL(300,0,2,7); cam_((1.4-1.4*k,-9.6+.8*k,3.0),(0,12,4.8),25,-3+3*k)
@shot('onto a wide marble','bridge','heaven',[('steps',.1),('choir',.2)])
def _(u,d,k,t):                                                   # they walk out between the pillars
    BR(t); y=1-2.4*u*-1; [put(c,(x,1.0+1.8*u,0),180,1,**walk(t+i*.3,1.3,24,head=(-8,14*math.sin(t*1.6+i)))) for i,(c,x) in enumerate(((noah,-1.3),(lyra,1.3)))]; cam_((2.4-2.2*k,-7.4+1.2*k,L(5.4,3.0,k)),(0,16,L(7,6,k)),23,5-5*k)
@shot(sg(142),'bridge','heaven',[('steps',0),('steps',.7)])
def _(u,d,k,t):                                                   # ten steps, looking round
    BR(t); y=6-1.8*u; [put(c,(x,y,0),0,1,**(dict() if c is noah else dict(wide=1.1)),**walk(t+i*.3,1.4,24,head=(-2,24*math.sin(t*2.2+i*2)))) for i,(c,x) in enumerate(((noah,-1.3),(lyra,1.3)))]; GOLDL(140,2,y-5,7); cam_((1.4-1.2*k,y-6.4,2.2),(0,y,4.2),26,-4+4*k)
@shot('before white laser barriers','bridge','heaven',[('slam',.35),('zap',.4),('riser',0)])
def _(u,d,k,t):                                                   # slam in front
    f=u-.35; BR(t); show('bar0',(0,8,10*max(0,1-u/.35))); [put(c,(x,4.6-.4*ss(f/.2),0),180,1,aR=(L(20,110,ss(f/.15)),L(20,-10,ss(f/.15))),aL=(L(20,60,ss(f/.15)),40),lean=-12*ss(f/.15),lR=14,lL=-14,head=(-6,0)) for c,x in((noah,-1.3),(lyra,1.3))]; B_['marb'].set(f,(0,7.6,.2),4,10,(10,.6,.2)); bW.set(f if f>0 else None,(0,7.6,.3),1.0,True,False); light((.6,.85,1),(0,5,5),200+1800*hit(f,1,3)); cam_((-1.6+1.6*k,-4.4,2.2),(0,8,5.2),25,-5+6*k,hit(f,.35))
@shot('slammed down in front','bridge','heaven',[('slam',.4),('zap',.45)])
def _(u,d,k,t):                                                   # and behind
    f=u-.4; BR(t); show('bar0',(0,8,0)); show('bar1',(0,-.6,10*max(0,1-u/.4))); [put(c,(x,3.6,0),L(180,x*-14,ss((u-.1)/.3)),1,**(dict(mouth='grit') if c is noah else dict(mouth='flat',op=.3)),aR=(60,50),aL=(60,50),lean=6,lR=14,lL=-14,head=(0,30*math.sin(t*4+x))) for c,x in((noah,-1.3),(lyra,1.3))]; light((.6,.85,1),(0,1,5),160+1500*hit(f,1,3)); cam_((1.6-1.8*k,-6.4,2.8),(0,4,4.6),26,4-4*k,hit(f,.35))
@shot(sg(143),'bridge','heaven',[('stamp',.3),('stamp',.8),('stamp',1.3)])
def _(u,d,k,t):                                                   # six guards step out from the pillars, two by two
    BR(t); show('bar0',(0,18,0)); SHL(0)
    for i in range(6): sx=-1 if i%2 else 1; h=.15+.45*(i//2); z=ss((u-h)/.45); put(eg[i],(sx*L(8.4,2.0+1.1*(2-i//2),z),14-3.2*(i//2),0),-sx*L(80,16,z),1.06,**mix(walk(t+i*.2,1.8,28),dict(aR=(30,10),aL=(60,-6),lR=6,lL=-6),z))
    SHL(0); cam_((2.6-2.6*k,-3.6,L(1.6,3.2,k)),(0,11,4.8),25,-6+6*k,.05*max(hit((u-.55)%.45,1,7),0))
@shot('golden energy shields snapping','bridge','heaven',[('clang',.15),('clang',.35),('clang',.55),('shimmer',.6)])
def _(u,d,k,t):                                                   # snap snap snap
    BR(t); [put(eg[i],((i-1)*2.7,6+.4*(i!=1),0),-(i-1)*7,1.06,aL=(L(20,90,ss((u-.1-.2*i)/.12)),-10),aR=(50,24),lean=8,lR=14,lL=-14) for i in range(3)]
    for i in range(3): eg[i].shl.scale=(back(max(0,min(1,(u-.15-.2*i)/.2)))+.001,)*3
    GOLDL(140,0,1,7); cam_((-1.8+3.4*k,-1.6,3.4),(L(-1,1,k),6,4.4),27,-4+7*k,.05*max(hit(u-h,1,8) for h in(.15,.35,.55)))
@shot(sg(144),'bridge','heaven',[('steps',.1),('steps',.8),('tick',1.4)])
def _(u,d,k,t):                                                   # he strolls through his own guards
    BR(t); y=11-1.7*u; [put(eg[i],((-1)**i*(3.0+1.5*(i//2)),12+1.2*(i//2),0),(-1)**(i+1)*14,1.06,aL=(88,-10),aR=(20,10)) for i in range(4)]; put(fath,(0,y,0),0,1.16,**walk(t,1.05,20,aR=(8,10),aL=(20,14),head=(-4,2*math.sin(t*1.4)))); GOLDL(170,1.6,y-4,8); cam_((1.8-1.6*k,y-6.8,1.4),(0,y,5.0),25,-4+4*k)
@shot('spotless platinum coat holding','bridge','heaven',[('tick',.2),('tick',.7),('tick',1.2)])
def _(u,d,k,t):                                                   # coat, then the stopwatch
    BR(t); z=ss((u-.6)/.4); put(fath,(0,4.0,0),L(-14,0,k),1.16,aL=(L(20,92,z),L(14,-20,z)),aR=(-20,24),head=(L(-6,8,z),L(0,-8,z)),lean=2); held('stopw',fath,left=True,rot=(90,0,0),scale=1.5); swh.rotation_euler.y=t*6; GOLDL(150,1.6,-.6,7); cam_((-.9+1.2*k,-2.6+.4*k,L(3.0,4.6,k)),(.1,3.6,L(3.6,4.9,k)),29,-3+3*k)
@shot(sg(145),'bridge','heaven',[('heart',.2)])
def _(u,d,k,t):                                                   # Lyra
    _SKY(t); show('bar1',(0,9,0)); put(lyra,(0,3,0),8,1,wide=1.35,aR=(L(20,70,ss(u/.3)),L(14,-40,ss(u/.3))),aL=(16,16),lean=L(2,-5,ss(u/.3)),head=(-2,0)); GOLDL(170,1.6,-.6,6); cam_((-.4+.3*k,-2.2+.2*k,4.1),(0,3,4.6),33,-2)
@shot(sg(146),'bridge','heaven',[('whisper',.05),('heart',.7)])
def _(u,d,k,t):                                                   # "Father."
    _SKY(t); show('bar1',(0,9,0)); put(lyra,(.9,3,0),-8,1,wide=1.25,mouth='flat',op=.5*(u<.5),aR=(70,-40),aL=(16,16),head=(2,2*math.sin(t*2)),lean=-3); put(noah,(-1.7,3.2,0),34,mouth='',aL=(20,16),aR=(20,16),head=(0,L(0,-24,ss(u/.4)))); cam_((.4-.3*k,-3.2+.2*k,3.9),(0,3,4.4),31,2)
@shot(sg(147),'bridge','heaven',[('tick',.3),('tick',.9),('hush',0)])
def _(u,d,k,t):                                                   # cold; eyes slide from her to him
    BR(t); put(fath,(0,3.4,0),0,1.16,mouth='flat',op=.35*talk(t,17),aR=(-20,24),aL=(60,-14),head=(-4,L(14,-22,ss((u-1.4)/.6))),lean=2); held('stopw',fath,left=True,rot=(90,0,0),scale=1.2); GOLDL(150,-1.6,-.6,7); cam_((.5-.5*k,-2.4+.3*k,4.6),(0,3.4,5.2),32,2-2*k)
@shot(sg(148),'bridge','heaven',[('tick',.6),('steps',.8)])
def _(u,d,k,t):                                                   # circles them
    BR(t); a=R(-150+70*k); put(fath,(3.8*math.cos(a+1.2),5.6+2.6*math.sin(a+1.2),0),math.degrees(a+1.2)-90,1.16,mouth='flat',op=.45*talk(t,17),**walk(t,1.0,16,aR=(L(20,80,.5+.5*math.sin(t*3)),30),aL=(20,14),head=(-4,0))); put(lyra,(1.1,6.0,0),-20,1,aR=(16,16),aL=(16,16),head=(8,-20)); put(noah,(-1.1,6.0,0),20,mouth='',aR=(20,16),aL=(50,-10),head=(0,20)); show('bar0',(0,12,0)); cam_((-1.6+1.8*k,-3.6,3.6),(0,5.6,4.4),26,-3+4*k)
@shot('for a street kid','bridge','heaven',[('swish',.2),('zap',1.0)])
def _(u,d,k,t):                                                   # lazy finger at Zane's wrist
    BR(t); put(fath,(1.9,3.6,0),-44,1.16,mouth='flat',op=.45*talk(t,17),aR=(L(20,88,ss(u/.3))+3*math.sin(t*4),6),aL=(-20,24),lean=-3,head=(-6,8)); put(noah,(-1.7,3.0,0),50,mouth='grit' if u>1.2 else '',aL=(L(20,70,ss((u-.8)/.3)),-16),aR=(20,20),head=(2,-8)); ZAP(t,.6,3,90); cam_((-1.0+1.1*k,-4.0+.3*k,3.7),(.2,3.2,4.6),29,-3+3*k)
@shot(sg(149),'bridge','heaven',[('stamp',.15)])
def _(u,d,k,t):                                                   # Disappointing.
    BR(t); put(fath,(0,3.2,0),4,1.16,wide=.8,mouth='flat',op=.4*talk(t,17),aR=(-20,24),aL=(-20,24),head=(-8,6*math.sin(u*6)),lean=-3); cam_((-.4+.3*k,-1.9+.2*k,5.0),(0,3.2,5.5),35,-3)
@shot(sg(150),'bridge','heaven',[('boom',.1),('steps',.2)])
def _(u,d,k,t):                                                   # she steps up and lets him have it
    _SKY(t); show('bar1',(0,9,0)); o=talk(t,26); put(lyra,(0,3.4-.7*u*.6,0),6,1,wide=1.15,mouth='flat',op=.95*o,aR=(L(20,80,ss(u/.2))+18*math.sin(t*9),30),aL=(L(20,50,ss(u/.2)),46),lean=8+8*o,head=(-8,8*math.sin(t*6)),lR=14*math.sin(t*7),lL=-14*math.sin(t*7)); put(noah,(-2.6,4.8,0),24,aR=(20,20),aL=(40,10),head=(0,-10)); GOLDL(190,1.6,-.6,6); cam_((.8-.8*k,-3.4+.4*k,3.3),(0,3.0,4.3),30,-5+6*k,.03*o)
@shot(sg(151),'bridge','heaven',[('riser',0),('shimmer',.3)])
def _(u,d,k,t):                                                   # both hands up, gold climbing her sleeves
    _SKY(t); show('bar1',(0,10,0)); z=ss(u/.5); put(lyra,(0,3.4,0),0,1,wide=1.1,mouth='flat',op=.8,aR=(L(30,112,z),L(20,30,z)),aL=(L(30,112,z),L(20,30,z)),lean=L(6,-4,z),head=(-8,0),lR=12,lL=-12); a,b=hand(lyra),hand(lyra,True); CRACKLE('g',tuple(a),t,.8,5); CRACKLE('g',tuple(b),t,.8,5); B_['gob'].set((t*1.4)%.9,(0,2.8,4.8),4,-2,(4,.6,2),life=.9); light((1,.70,.25),(0,-.6,6.6),200+500*z); cam_((-.8+.9*k,-4.0+.4*k,2.6),(0,3.2,4.6),28,-4+4*k,.03)
@shot(sg(152),'bridge','heaven',[('whoosh',.2),('zap',.6),('rumble',.5)])
def _(u,d,k,t):                                                   # gold pours at the barrier; it grinds back
    q=ss((u-.6)/1.6); BR(t); j=.06*math.sin(t*50); show('bar0',(j,8+1.2*q,0),(-6*q,0,0)); put(lyra,(0,2.6+.4*q,0),180,1,aR=(98,-4),aL=(98,-4),lean=22,lR=34,lL=-30,head=(-4,0),side=2*math.sin(t*20)); a,b=hand(lyra),hand(lyra,True); [ARC('g',tuple(a if i%2 else b),(-3+1.2*i,7.8+1.2*q,2+1.1*(i%4)),t,1.1) for i in range(6)]; raysat((0,7.4+1.2*q,4),u*.6,t,.16); B_['gob'].set((t*1.5)%.6,(0,7.4,4),5,4,(8,.4,5),(0,-4,0),.6); light((1,.70,.25),(0,5,6),1100); cam_((1.8-1.8*k,-4.2+.4*k,2.6),(0,7,5.0),25,-5+6*k,.05)
@shot('nearest laser barrier backward','bridge','heaven',[('clang',.3),('crack',.8)])
def _(u,d,k,t):                                                   # one inch; her boots slide
    _SKY(t); show('bar1',(0,9,0)); q=k; put(lyra,(0,3.6+.4*q,0),0,1,wide=.95,mouth='flat',op=.6,aR=(96,-6),aL=(96,-6),lean=20,lR=30,lL=-26,head=(-6,5*math.sin(t*14)),side=2*math.sin(t*22)); B_['crumb'].set((t*2)%.5,(0,3,.1),2,8,(2,.4,.1),life=.5); show('bar0',(0,-.4,0)) ; light((1,.72,.3),(0,.8,6),420); cam_((-.6+.7*k,-4.8,3.0),(0,3.4,4.0),27,-3+3*k,.04)
@shot(sg(153),'bridge','heaven',[('laugh',.1),('hush',.7)])
def _(u,d,k,t):                                                   # chuckles
    BR(t); o=pulse(t,17); put(fath,(0,3.6,0),0,1.16,wide=.85,mouth='grin',op=.35*o,aL=(L(20,90,ss((u-.8)/.4)),-18),aR=(-20,24),head=(-8+5*o,6),lean=-6-3*o); held('stopw',fath,left=True,rot=(90,0,0),scale=1.3); GOLDL(130,-1.6,-.4,7); cam_((.7-.6*k,-2.9+.3*k,4.2),(0,3.6,5.0),31,3-3*k)
@shot('tapped his stopwatch','bridge','alarm',[('click',.25),('boom',.3),('zap',.35)])
def _(u,d,k,t):                                                   # click
    f=u-.3; BR(t); b=hit(u-.2,1,9); put(fath,(-1.1,3.6,0),20,1.16,aL=(92,-10),aR=(L(40,92-8*b,ss(u/.2)),L(20,-30,ss(u/.2))),head=(12,-6),lean=5); held('stopw',fath,left=True,rot=(90,0,0),scale=1.25); p=hand(fath,True); swh.rotation_euler.y=t*30; CRACKLE('r',tuple(p),t,1.0,7) if f>0 else None; light((1,.06,.04),(p.x+.3,p.y-2,p.z+.8),30+380*hit(f,1,2)); cam_((-.4+.6*k,-1.0,4.4),(.1,2.0,4.6),34,-5+6*k,hit(f,.10))
@shot(sg(154),'bridge','alarm',[('zap',.05),('whoosh',.1),('boom',.75)])
def _(u,d,k,t):                                                   # crimson crosses the bridge
    q=min(1,u/.8); f=u-.8; BR(t); put(fath,(-2.8,9,0),30,1.16,aL=(94,-6),lean=8); p=hand(fath,True); e=Vector((1.6,3.0,3.6)); h=Vector(p).lerp(e,q); [ARC('r',tuple(p),tuple(h),t,1.4) for _ in range(4)]; CRACKLE('r',tuple(h),t,1.2,6); put(lyra,(1.6,3.2,0),L(-30,-10,ss(f/.1)),1,wide=1.4,mouth='flat',op=.95*ss(f/.1),aR=(L(96,40,ss(f/.1)),L(0,80,ss(f/.1))),aL=(L(96,40,ss(f/.1)),L(0,80,ss(f/.1))),lean=L(8,-22,ss(f/.1)),head=(-18*ss(f/.1),0)); bO.set(None,(0,0,0)); light((1,.06,.04),tuple(h-Vector((0,2,-1))),500+1500*hit(f,1,3)); cam_((1.8-1.6*k,-4.6,2.4),(0,5,4.4),26,-6+7*k,.03+hit(f,.25))
@shot('straight into lyras chest','bridge','alarm',[('zap',.1),('zap',.6),('heart',.9)])
def _(u,d,k,t):                                                   # lit up from inside
    _SKY(t); j=math.sin(t*46); put(lyra,(.05*j,3,0),4*j,1,wide=1.45,mouth='flat',op=.9,aR=(40+10*j,80),aL=(40-10*j,80),lean=-14,head=(-18,8*math.sin(t*24)),drop=.1); [ARC('r',(0,2.4,3.6),(3.4*math.cos(a+t),2.2,3.6+3*math.sin(a+t)),t,.9) for a in(0,1,2,3.1,4.2,5.3)]; light((1,.06,.04),(0,-1.2,6),160+90*pulse(t,30)); cam_((.7-.8*k,-3.2+.3*k,3.2),(0,3,4.1),31,-6+8*k,.07)
@shot(sg(155),'bridge','heaven',[('thud',.35),('whimper',.4)])
def _(u,d,k,t):                                                   # one knee
    f=u-.35; z=ss((u-.1)/.25); _SKY(t); show('bar1',(0,10,0)); put(lyra,(0,3,0),-6,1,wide=1.2,mouth='flat',op=.5*pulse(t,9),drop=.85*z,lR=74*z,lL=-24*z,lean=22*z,aR=(L(40,14,z),L(60,14,z)),aL=(L(40,60,z),L(60,-40,z)),head=(18*z,4*math.sin(t*4))); B_['crumb'].set(f,(0,2.6,.1),2,8); CRACKLE('r',(0,2.4,3.0),t,.8,3); light((1,.10,.06),(1.6,.2,4),170); cam_((-1.0+1.1*k,-3.6+.3*k,2.2),(0,3,3.0),29,-4+4*k,hit(f,.12))
@shot('gasping as the bright','bridge','heaven',[('crack',.4),('crack',.8),('glass',1.2),('smash',1.2)])
def _(u,d,k,t):                                                   # 99 cracks and bursts
    f=t-at('shattered into sparks')-.05; _SKY(t); j=.05*math.sin(t*50); put(lyra,(0,4.2,0),0,1,wide=1.4,mouth='flat',op=.5,drop=.85,lR=74,lL=-24,lean=10,aR=(76,10),aL=(30,20),head=(-10,0)); HOLO('99:00:00' if int(t*13)%3 else spin(t),'g',(j,1.6,4.6),.82) if f<0 else None; WB.discard('lg') if f>0 else None; f>0 and WB.add('lr'); B_['gob'].set(f,(0,1.6,4.6),6,6,(2.6,.2,.8)); bW.set(f if f>0 else None,(0,1.6,4.6),.8,False,False); CRACKLE('r',(0,1.6,4.6),t,1.4,5); light((1,.6,.2) if f<0 else (1,.08,.05),(0,-.8,5.6),180+1200*hit(f,1,3)); cam_((.8-.8*k,-3.8+.4*k,3.4),(0,2.6,4.3),30,4-5*k,.03+hit(f,.2))
@shot('revealing the burning red','bridge','alarm',[('heart',.2),('heart',.9),('fire',.3)])
def _(u,d,k,t):                                                   # what was underneath
    WB.discard('lg'); WB.add('lr'); _SKY(t); z=ss(u/.4); put(lyra,(0,4.2,0),0,1,wide=1.4,drop=.85,lR=74,lL=-24,lean=10,aR=(76,10),aL=(30,20),head=(4,0)); HOLO(spin(t) if u<.7 else '00:41:00','r',(0,1.6,4.6),.82*z+.001); B_['redb'].set((t*1.2)%.9,(0,1.8,4.0),2.4,-3,(3,.4,.4),life=.9); light((1,.05,.03),(0,-1.4,6.4),100+50*math.sin(t*7)); cam_((-.6+.6*k,-3.4+.5*k,3.8),(0,2.6,4.4),31,-3+3*k)
@shot(sg(156),'bridge','alarm',[('boom',.05),('heart',.6)])
def _(u,d,k,t):                                                   # 41 minutes
    WB.discard('lg'); WB.add('lr'); f=u-.03; _SKY(t); HOLO('00:41:00','r',(0,2.0,6.6),.92+.35*hit(f,1,7)); put(lyra,(0,3.4,0),0,1,wide=1.3,drop=.85,lR=74,lL=-24,lean=16,aR=(20,14),aL=(60,-40),head=(-12,0)); light((1,.05,.03),(0,-.6,7.4),110+260*hit(f,1,4)); cam_((.4-.3*k,-4.4,2.4),(0,3,4.5),28,-3,hit(f,.12))
@shot(sg(157),'bridge','heaven',[('boom',.1),('zap',.3)])
def _(u,d,k,t):                                                   # Zane snaps
    _SKY(t); show('bar1',(0,10,0)); o=talk(t,28); put(noah,(0,3-.5*k,0),L(20,-4,k),mouth='grit',aL=(L(30,70,ss(u/.15)),40),aR=(L(30,70,ss(u/.15)),50),lean=16+5*o,head=(-10,6*math.sin(t*10)),lR=18,lL=-18); ZAP(t,1.0,7,320); cam_((-.6+.5*k,-3.2+.6*k,3.0),(0,2.8,4.2),32,-6+6*k,.06)
@shot(sg(159),'bridge','heaven',[('riser',0),('skid',.6)])
def _(u,d,k,t):                                                   # drops into a sprinter's crouch
    BR(t); z=ss(u/.4); [put(eg[i],((-1)**i*(1.4+1.6*(i//2)),13,0),0,1.06,aL=(88,-8),aR=(60,20),lean=6) for i in range(4)]; put(noah,(0,3,0),180,drop=.6*z,lR=L(0,64,z),lL=L(0,-40,z),lean=34*z,aR=(L(20,-40,z),20),aL=(L(20,70,z),10),head=(-26*z,0)); ZAP(t,1.0,6,300); cam_((1.6-1.4*k,-2.4,1.8),(0,9,4.0),26,-5+4*k,.02)
@shot(sg(160),'bridge','heaven',[('whoosh',.05),('steps',.1),('zap',.4),('steps',.9)])
def _(u,d,k,t):                                                   # bolts, lightning trailing
    BR(t); y=12-7.4*u*.8; put(noah,(0,y,0),0,mouth='grit',**run(t*1.15,lean=26,head=(-14,0),aL=(-40+50*math.sin(t*20),30))); p=WR(); [ARC('c',tuple(p),(p.x+1.4*math.sin(t*9+i*2),p.y+3+i,.2+1.2*i),t,1.0) for i in range(4)]; light((.1,.7,1),(p.x,p.y-2,p.z+1),420); cam_((-1.4+1.6*k,y-6.0,1.0),(0,y,3.8),25,-8+10*k,.07)
@shot(sg(161),'bridge','heaven',[('whoosh',.5),('whoosh',.7),('riser',.1)])
def _(u,d,k,t):                                                   # two batons, both sides, at his ribs
    BR(t); z=ss((u-.35)/.3); put(noah,(0,L(9,5.0,ss(u/.5)),0),180,mouth='grit',**mix(run(t),dict(aR=(60,50),aL=(60,60),lean=-6,lR=20,lL=-20),ss((u-.4)/.15))); [put(eg[i],(sx*L(3.4,2.5,z),6.6,0),-sx*44,1.06,aR=(L(170,86,z),L(30,-20,z)),aL=(40,10),lean=L(-10,18,z),tw=L(-24,26,z),lR=20*sx,lL=-20*sx) for i,sx in((0,-1),(1,1))]; SHL(0); GOLDL(200,0,2,7); cam_((2.2-2.2*k,-2.0,3.0),(0,6,4.2),25,-6+7*k,.04)
@shot('energy batons right at','bridge','heaven',[('whoosh',.3),('whoosh',.6)])
def _(u,d,k,t):                                                   # gold arcs filling frame
    BR(t); z=ss((u-.1)/.55); put(eg[0],(-1.0,4.2,0),20,1.1,aR=(L(176,70,z),L(20,-10,z)),aL=(50,20),lean=L(-14,24,z),tw=L(-20,28,z)); p=hand(eg[0],False,-3.6); CRACKLE('g',tuple(p),t,.8,4); SHL(0); light((1,.7,.25),(p.x,p.y-1.4,p.z+1),240); put(eg[1],(3.0,5.6,0),-30,1.06,aR=(L(170,120,z),10),aL=(40,20),lean=6); cam_((.9-.7*k,-2.0,2.8),(-.3,4,4.4),29,7-9*k,.04)
@shot(sg(162),'bridge','heaven',[('heart',.1),('swish',.8)])
def _(u,d,k,t):                                                   # slow: the arm comes up on its own
    s_=sg(162)+u*.35; BR(s_); z=ss((u-.5)/.8); put(noah,(0,3.2,0),6,mouth='grit',aL=(L(30,112,z),L(30,-28,z)),aR=(40,40),lean=L(-6,6,z),head=(L(-4,6,z),-6),lR=16,lL=-16); [put(eg[i],(sx*2.9,4.8,0),-sx*52,1.06,aR=(L(150,96,k),-6),aL=(40,20),lean=10) for i,sx in((0,-1),(1,1))]; SHL(0); ZAP(t,.9,5,280); cam_((-1.0+1.2*k,-3.0+.4*k,3.2),(0,3.2,4.2),30,-5+6*k)
@shot('blocking with the cracked','bridge','heaven',[('clang',.55),('zap',.6),('boom',.6)])
def _(u,d,k,t):                                                   # CLANG
    f=u-.6; q=ss(u/.6); BR(t); put(noah,(0,3.2+.3*hit(f,1,3),0),10,mouth='grit',aL=(112,-26),aR=(50,40),lean=4-10*hit(f,1,3),head=(4,-6),lR=20,lL=-20,drop=.15*ss(f/.1)); p=WR(); [put(eg[i],(sx*2.9,3.6,0),-sx*L(80,64,q),1.06,aR=(L(140,92,q),L(20,-4,q)),aL=(40,30),lean=14) for i,sx in((0,-1),(1,1))]; SHL(0); bW.set(f if f>0 else None,tuple(p),.7,False,False); [ARC('c' if i%2 else 'g',tuple(p),(3.4*math.cos(i*1.1),2.4,4.6+3*math.sin(i*1.1)),t,1.0) for i in range(6)] if f>0 else None; light((.4,.8,1),(p.x,p.y-2,p.z+1),160+2400*hit(f,1,3)); cam_((.8-.9*k,-3.2,3.0),(0,3,4.3),30,6-8*k,hit(f,.3))
@shot(sg(163),'bridge','heaven',[('zap',.1),('zap',.6),('buzz',.2)])
def _(u,d,k,t):                                                   # contact holds; blue runs up the batons
    BR(t); put(noah,(0,3.4,0),8,mouth='grit',aL=(112,-26),aR=(50,40),lean=0,head=(4,-6),lR=20,lL=-20,drop=.15); p=WR(); 
    for i,sx in((0,-1),(1,1)): put(eg[i],(sx*2.8,3.8,0),-sx*64,1.06,aR=(92+2*math.sin(t*40),-4),aL=(40,30),lean=14+math.sin(t*44)); b=hand(eg[i]); [ARC('c',tuple(p),tuple(b),t,.9) for _ in range(2)]; CRACKLE('c',tuple(b),t,.7,3)
    SHL(0); light((.15,.7,1),(0,.4,5.6),420+120*math.sin(t*37)); cam_((-1.2+1.4*k,-3.8+.4*k,3.2),(0,3.4,4.3),29,-5+6*k,.03)
@shot('lightning the guards froze','bridge','heaven',[('freeze',.3),('hush',.5)])
def _(u,d,k,t):                                                   # visor to visor: locked solid
    BR(t); put(eg[0],(0,3.6,0),12+(1-ss(u/.3))*3*math.sin(t*40),1.1,aR=(94,-4),aL=(40,30),lean=8,head=(-4,0)); SHL(0); b=hand(eg[0]); CRACKLE('c',tuple(b),t,.9,5); CRACKLE('c',(0,2.6,5.2),t,.9,3); light((.15,.7,1),(-1.6,-.6,6.4),110); cam_((.5-.4*k,-2.0+.2*k,4.0),(-.1,3.4,4.7),33,-3)
@shot(sg(164),'bridge','heaven',[('drain',.1),('glug',.6),('glug',1.1),('glug',1.6)])
def _(u,d,k,t):                                                   # six shields unravel into his wrist
    BR(t); q=ss(u/2.6); put(noah,(0,3.0,0),0,mouth='grit',aL=(120,-10),aR=(50,50),lean=-4,head=(-6,-6),lR=16,lL=-16); p=WR(); P_=[]
    for i in range(6): sx=-1 if i%2 else 1; put(eg[i],(sx*(2.6+1.0*(i//2)),4.6+2.2*(i//2),0),-sx*(50-8*(i//2)),1.05,aL=(92,-8),aR=(60,30),lean=10+8*q,drop=.3*q); eg[i].shl.scale=(max(.001,1-q),)*3; P_.append(hand(eg[i],True))
    BAT(0); digits(lambda i,a,b:(lambda z,s_:(tuple(s_.lerp(Vector(p),z)+Vector((math.sin(i+z*8),0,math.cos(i*1.3+z*8)))*.7*math.sin(3.14*z)),.42*(1-.5*z),0))(((t*1.1+a)%1),P_[i%6]),150); [ARC('g',tuple(P_[i]),tuple(p),t,.9) for i in range(6)]; ZAP(t,1.0+.6*q,6,300+500*q); cam_((1.8-1.8*k,-5.6+.5*k,2.4),(0,4,4.6),26,-5+6*k,.03)
@shot('like water sucked down','void','void',[('glug',.1),('glug',.5),('drain',0)])
def _(u,d,k,t):                                                   # macro whirlpool of gold into a black clock
    put(noah,(-1.2,3.0,0),20,mouth='grit',aL=(96,-6),aR=(40,40),head=(8,-10)); p=WR(); digits(lambda i,a,b:(lambda z,g:((p.x+math.cos(g)*3.6*(1-z),p.y-.3+.4*b,p.z+math.sin(g)*3.2*(1-z)),.5*(1-z)+.05,0))(((t*1.0+a)%1),a*40+t*3+((t*1.0+a)%1)*5),160); CRACKLE('c',tuple(p),t,.8,5); light((1,.7,.3),(p.x,p.y-2.4,p.z+1),220+60*math.sin(t*20)); cam_((-.6+1.0*k,-2.4+.3*k,3.7),(.0,1.6,3.9),30,L(-14,14,k))
@shot(sg(165),'bridge','heaven',[('riser',0),('zap',.3),('zap',.8)])
def _(u,d,k,t):                                                   # up the arm, down the sleeves
    BR(t); j=.03*math.sin(t*50); put(noah,(j,3.0,0),0,mouth='grit',aL=(60,60),aR=(60,60),lean=-8,head=(-16,6*math.sin(t*20)),drop=.1); a,b=hand(noah,True),hand(noah); c_=Vector((0,2.4,4.0)); q=min(4,int(u*3)); PT=[a,Vector((1.3,2.4,4.2)),c_,Vector((-1.3,2.4,4.2)),b,Vector((0,2.3,2.4))]; [ARC('c',tuple(PT[i]),tuple(PT[i+1]),t,1.0) for i in range(min(5,1+int(u*3.4))) for _ in range(2)]; CRACKLE('c',tuple(a),t,1.0,4); CRACKLE('c',tuple(b),t,.9,4) if u>1 else None; light((.12,.7,1),(0,-.4,5.6),280+420*k); cam_((-.9+1.0*k,-3.8+.4*k,2.8),(0,3,4.1),29,-6+7*k,.04)
@shot('down my hoodie sleeves','bridge','heaven',[('riser',0),('zap',.2),('zap',.6)])
def _(u,d,k,t):                                                   # white flames on the hoodie seem to burn
    BR(t); put(noah,(0,2.8,0),L(-16,10,k),mouth='grit',aL=(L(60,30,k),L(60,96,k)),aR=(L(60,30,k),L(60,96,k)),lean=-6,head=(-12,0)); a,b=hand(noah,True),hand(noah); [ARC('c',(sx*.9,2.0,4.4-.3*i),(sx*(1.4+.5*i),1.9,4.0+.3*math.sin(t*9+i)),t,.8) for sx in(-1,1) for i in range(4)]; CRACKLE('c',tuple(a),t,1,5); CRACKLE('c',tuple(b),t,1,5); light((.12,.7,1),(0,-.8,5),620); cam_((.6-.6*k,-2.8,3.4),(0,2.8,4.2),31,5-6*k,.05)
@shot('and exploded outward in','bridge','heaven',[('boom',.2),('smash',.25),('zap',.2),('whoosh',.4)])
def _(u,d,k,t):                                                   # shockwave: six guards go flying
    f=u-.2; g=max(0,f); BR(t); z=ss((f+.1)/.1); put(noah,(0,3.4,0),0,mouth='grit',aL=(L(60,20,z),L(40,100,z)),aR=(L(60,20,z),L(40,100,z)),lean=L(24,-10,z),head=(L(20,-16,z),0),lR=16,lL=-16,drop=.3*(1-z)); 
    for i in range(6): a=R(20+28*i); r_=3.4+9*eo(g/1.1); put(eg[i],(math.cos(a)*r_*(-1 if i%2 else 1)*.9,4.2+math.sin(a)*r_*.8,2.2*math.sin(3.14*min(1,g/.8))),i*60+260*g,1.05,aR=(130,60),aL=(130,60),lean=-60*ss(g/.2),lR=50,lL=-40)
    SHL(0); BAT(0); [show('wave%d'%i,(0,3.4,.4+.5*i),(90,0,0),.5+13*max(0,g-.08*i)) for i in range(5)] if f>0 else None; bW.set(f if f>0 else None,(0,3.0,3.4),1.6,True); [ARC('c',(0,3,3.6),(8*math.cos(i*.8),4+4*math.sin(i*.8),1+i%4),t,1.6) for i in range(8)] if 0<f<.6 else None; B_['marb'].set(f,(0,3.4,.3),8,11,(3,2,.1)); light((.3,.8,1),(0,0,7),260+3600*hit(f,1,3)); cam_((1.8-1.8*k,-7.0,2.6),(0,5,4.4),25,-6+7*k,hit(f,.5))
@shot('that hurled all six','bridge','heaven',[('skid',.1),('thud',.3),('clang',.5),('thud',.7)])
def _(u,d,k,t):                                                   # sliding, skidding, piling up
    BR(t); g=1-math.exp(-u*2.2); [put(eg[i],(((-1)**i)*(1.4+1.5*(i//2)),L(5,14+1.6*(i%3),g),-.8),i*70+160*g,1.05,aR=(120,70),aL=(100,60),lean=-84,lR=20,lL=-10) for i in range(6)]; SHL(0); BAT(0); B_['marb'].set(u*.8,(0,7,.2),4,9,(8,3,.1)); put(noah,(0,1.0,0),180,aR=(20,60),aL=(20,60),lean=8,lR=16,lL=-16); ZAP(t,1.0,5,260); cam_((-1.6+1.6*k,-4.8+.4*k,2.6),(0,9,2.8),25,5-5*k,.05*(1-k))
@shot(sg(166),'bridge','heaven',[('buzz',.2)])
def _(u,d,k,t):                                                   # looks
    _SKY(t); put(noah,(0,3,0),6,mouth='',aL=(L(30,98,ss(u/.4)),-20),aR=(20,24),head=(14,-6),lean=5+2*math.sin(t*6)); ZAP(t,1.0,6,300); cam_((-.6+.6*k,-3.2,3.8),(0,2.6,4.2),31,-3)
@shot(sg(167),'void','void',[('ping',.6),('ping',1.0)])
def _(u,d,k,t):                                                   # not green... not gold
    f=t-at('green or gold'); put(noah,(-1.2,3.0,0),20,mouth='',aL=(96,-6),aR=(30,30),head=(12,-8)); CRACKLE('c',tuple(WR()),t,.9,5); HOLO('99:00:00','g',(.1,1.4,5.7),.40*back(max(0,min(1,(f-.35)/.2)))*(1-ss((f-.75)/.15))+.001) if f>.3 else None; light((.1,.7,1),(0,-.8,5),220); cam_((-.4+.6*k,-2.2,3.9),(.1,1.8,4.5),33,-3+3*k)
@shot(sg(168),'void','void',[('boom',.7),('drone',0)])
def _(u,d,k,t):                                                   # dead black. 00:00:00
    f=t-at('00:00:00 but')+0 if False else u-1.0; put(noah,(0,4.4,0),0,mouth='',aL=(98,-20),aR=(30,30),head=(10,-4)); HOLO('00:00:00','c',(0,1.4,5.6),.80+.25*hit(f,1,6)) if u>.9 else None; CRACKLE('c',tuple(WR()),t,.8,5); light((.1,.7,1),(0,-.6,6),200+400*hit(f,1,4)); cam_((.8-.8*k,-3.8+.3*k,3.8),(0,3,4.6),29,3-3*k,hit(f,.06))
@shot('but a ring of','void','void',[('riser',0),('zap',.4),('zap',1.0),('zap',1.7)])
def _(u,d,k,t):                                                   # storm ring spins round the rim
    put(noah,(-1.2,3.0,0),20,mouth='grit',aL=(96,-6),aR=(50,40),head=(8,-8)); p=WR(); [ARC('c',(p.x+math.cos(a)*1.5,p.y-.1,p.z+math.sin(a)*1.5),(p.x+math.cos(a+.75)*1.5,p.y-.1,p.z+math.sin(a+.75)*1.5),t,.8) for a in [t*9+q*.698 for q in range(9)]]; [ARC('c',(p.x+math.cos(a)*2.1,p.y,p.z+math.sin(a)*2.1),(p.x+math.cos(a+1.0)*2.1,p.y,p.z+math.sin(a+1.0)*2.1),t,.7) for a in [-t*7+q*1.257 for q in range(5)]]; CRACKLE('c',tuple(p),t,1.0,5); light((.1,.7,1),(p.x,p.y-2.6,p.z+1),320+160*math.sin(t*31)); cam_((-1.0+1.4*k,-3.0+.4*k,3.7),(.0,1.8,3.9),29,-10+13*k,.03)
@shot('brighter and heavier than','bridge','heaven',[('boom',.3),('zap',.5)])
def _(u,d,k,t):                                                   # hero shot, guards groaning behind him
    BR(t); [put(eg[i],((-1)**i*(2.6+1.2*(i//2)),11+i%3,-.8),i*70,1.05,lean=-84,aR=(100,60),aL=(90+20*math.sin(t*3+i),60),lR=20) for i in range(5)]; SHL(0); BAT(0); put(noah,(0,3,0),0,mouth='',aL=(L(98,40,k),L(-20,50,k)),aR=(40,50),lean=-2,head=(L(8,-6,k),0),lR=12,lL=-12); p=WR(); CRACKLE('c',tuple(p),t,1.5,9); [ARC('c',tuple(p),(p.x+2*math.sin(t*7+i),p.y+1,.1),t,1) for i in range(3)]; light((.1,.7,1),(p.x-.5,p.y-2.6,p.z+1),520); cam_((-1.2+1.2*k,-5.0+.5*k,1.4),(0,4,4.2),26,-6+6*k,.02)
@shot(sg(169),'bridge','heaven',[('steps',.2),('steps',.7)])
def _(u,d,k,t):                                                   # he backs away
    BR(t); put(fath,(0,3.6+.9*u*.6,0),0,1.16,wide=1.15,aL=(L(60,96,ss(u/.4)),L(0,-16,ss(u/.4))),aR=(40,40),lean=-10,head=(-4,4*math.sin(t*5)),lR=14*math.sin(t*6),lL=-14*math.sin(t*6)); held('stopw',fath,left=True,rot=(90,0,0),scale=1.2); light((.1,.6,1),(-1.4,-.6,4),220); cam_((.8-.8*k,-3.4,3.4),(0,4,4.8),29,4-4*k)
@shot('his confident smile cracking','bridge','heaven',[('crack',.7)])
def _(u,d,k,t):                                                   # smile, twitch, gone
    f=t-at('cracking for the'); z=ss(f/.25); BR(t); put(fath,(0,3.6,0),6,1.16,wide=L(.85,1.35,z),mouth='grin' if z<.4 else 'flat',op=L(.25,.12,z)*(1+.6*math.sin(t*30)*(0<f<.4)),aL=(20,20),aR=(20,20),head=(L(-8,2,z),4*math.sin(t*20)*(0<f<.5)),lean=L(-4,-8,z)); light((.1,.6,1),(-1.4,-.2,5),200); cam_((-.4+.3*k,-1.8+.2*k,5.1),(0,3.6,5.5),36,-2)
@shot(sg(170),'bridge','heaven',[('hush',0)])
def _(u,d,k,t):                                                   # hisses it
    BR(t); put(fath,(0,3.4,0),-6,1.16,wide=1.3,mouth='flat',op=.4*talk(t,18),aR=(60,30),aL=(60,30),lean=12,head=(-6,6*math.sin(t*4))); cam_((.4-.3*k,-2.2,4.6),(0,3.2,5.1),33,3)
@shot(sg(171),'bridge','heaven',[('swish',.2),('zap',.9)])
def _(u,d,k,t):                                                   # stabbing finger at the wrist
    BR(t); o=talk(t); put(fath,(1.9,4.4,0),-40,1.16,wide=1.25,mouth='flat',op=.9*o,aR=(92+10*math.sin(t*13),4),aL=(50,50),lean=10+4*o,head=(-6,8)); put(noah,(-1.8,2.8,0),46,mouth='',aL=(L(30,96,ss((u-.5)/.3)),-6),aR=(20,24),head=(4,-8),lean=-2); ZAP(t,1.1,6,300); cam_((-1.0+1.1*k,-4.4+.4*k,3.6),(.1,3.4,4.6),28,-4+4*k,.02)
@shot(sg(172),'bridge','heaven',[('steps',.2),('zap',.5),('steps',1.0)])
def _(u,d,k,t):                                                   # steps in front of Lyra
    _SKY(t); show('bar1',(0,11,0)); WB.discard('lg'); WB.add('lr'); q=ss(u/1.0); o=talk(t); put(noah,(L(-4,-.5,q),2.6,0),L(70,6,ss((u-.7)/.3)),mouth='grit' if o>.4 and u<1.7 else '',**mix(walk(t,1.8,28),dict(aL=(40,60),aR=(40,50),lean=4,lR=12,lL=-12,head=(-4,0)),ss((u-.8)/.3))); z=ss((u-1.6)/1.6); put(lyra,(1.6,5.2,0),-10,1,drop=.85*(1-z),lR=74*(1-z),lL=-24*(1-z),lean=L(22,6,z),aR=(20,20),aL=(L(60,30,z),L(-40,10,z)),head=(L(14,-2,z),6)); ZAP(t,1.1,6,280); cam_((1.4-1.4*k,-4.8+.4*k,3.0),(.2,3.4,4.0),28,-4+4*k)
@shot('as she pushed herself','bridge','heaven',[('steps',.5),('heart',.3)])
def _(u,d,k,t):                                                   # she gets up behind him
    _SKY(t); WB.discard('lg'); WB.add('lr'); z=ss(u/1.4); put(lyra,(.4,3.2,0),-4,1,wide=.95,mouth='flat',op=.15,drop=.8*(1-z),lR=70*(1-z),lL=-22*(1-z),lean=L(26,4,z)+2*math.sin(t*8)*(1-z),aR=(L(60,20,z),L(-10,20,z)),aL=(20,20),head=(L(16,-4,z),4*math.sin(t*3))); put(noah,(-2.0,1.8,0),10,aL=(20,40),aR=(20,30)); GOLDL(150,1.8,-.4,6); cam_((.9-.7*k,-3.6+.3*k,L(2.2,3.6,k)),(.2,3,L(2.8,4.3,k)),30,3-3*k)
@shot(sg(173),'bridge','heaven',[('stamp',.6),('zap',.8),('boom',1.0)])
def _(u,d,k,t):                                                   # permission to take yours
    f=u-.95; _SKY(t); o=talk(t); z=ss((u-.7)/.25); put(noah,(0,2.8,0),L(10,-4,k),mouth='grit' if o>.45 else '',aL=(L(40,100,z),L(40,-8,z)),aR=(30,34),lean=6+4*z,head=(-6,-4)); p=WR(); CRACKLE('c',tuple(p),t,1.0+.8*z,6+int(5*z)); light((.1,.7,1),(p.x-.6,p.y-2.6,p.z+1),240+500*hit(f,1,3)); put(lyra,(2.4,4.4,0),-20,1,wide=.9,aR=(40,20),aL=(40,20),head=(-2,6)); cam_((-.7+.7*k,-3.2+.4*k,3.4),(.1,2.8,4.2),31,-3+3*k,hit(f,.05))
@shot(sg(174),'bridge','heaven',[('honk',.1),('siren',.4)])
def _(u,d,k,t):                                                   # roars for guards who can't get up
    BR(t); o=talk(t,26); put(fath,(0,4,0),12*math.sin(t*6),1.16,wide=1.3,mouth='flat',op=.95*o,aR=(L(40,150,ss(u/.15)),20),aL=(60,50),lean=6+6*o,head=(-12,16*math.sin(t*7))); [put(eg[i],((-1)**i*3.4,6+i,-.8),i*70,1.05,lean=-84,aR=(100+20*math.sin(t*5+i),60),aL=(90,60)) for i in range(3)]; SHL(0); BAT(0); cam_((.8-.8*k,-3.4,3.4),(0,4,4.8),29,-5+5*k,.04*o)
@shot('smashing the glass switch','bridge','alarm',[('smash',.35),('glass',.35),('siren',.5)])
def _(u,d,k,t):                                                   # fist through the panel
    f=u-.35; z=ss((f+.12)/.12); BR(t); show('console',(1.8,5.0,0),(0,0,-24)); put(fath,(-.8,4.6,0),58,1.16,mouth='flat',op=.5,aR=(L(170,70,z),6),aL=(40,40),lean=L(-10,28,z),head=(4,-8)); B_['glz'].set(f,(1.6,4.2,3.2),5,9); B_['redb'].set(f,(1.6,4.2,3.2),4,8); light((1,.06,.04),(1.2,2,6),160+1500*pulse(t,12)*ss(f/.1)); cam_((-1.0+1.0*k,-3.4,3.2),(.5,4.6,3.9),29,-4+5*k,hit(f,.25))
@shot(sg(176),'bridge','alarm',[('siren',0),('steps',.1)])
def _(u,d,k,t):                                                   # coat tails, gone
    BR(t,1); y=8+9*u; put(fath,(0,y,0),180,1.16,**run(t,head=(0,20*math.sin(t*4)))); light((1,.06,.04),(0,y-3,8),900*pulse(t,12)); cam_((1.6-1.4*k,2.0,2.0),(0,y+4,5.0),25,-5+6*k,.05)
@shot(sg(177),'bridge','alarm',[('steps',0),('rumble',.3),('clang',.9),('siren',.8)])
def _(u,d,k,t):                                                   # slips between the closing doors
    z=ss((u-.4)/3.2); _SKY(t); vdoor((0,54,0),1-.85*z); y=min(57,40+8.5*u); put(fath,(0,y,0),180,1.16,**run(t)); light((1,.06,.04),(0,44,10),2600*pulse(t,12)); cam_((-2.0+2.0*k,L(28,34,k),2.4),(0,54,5.6),25,5-5*k,.05)
@shot('they began grinding shut','bridge','alarm',[('rumble',0),('clank',.3),('clank',.9)])
def _(u,d,k,t):                                                   # the gap narrows
    _SKY(t); vdoor((0,54,0),L(.5,.24,k)); B_['spark'].set((t*2)%.5,(0,53.4,.4),4,8,(8,.4,.1),life=.5); light((1,.06,.04),(0,48,9),1600*pulse(t,12)); cam_((.8-.8*k,L(42,45,k),2.6),(0,54,5.2),25,-3+3*k,.04)
@shot(sg(178),'bridge','alarm',[('honk',.1),('steps',.4)])
def _(u,d,k,t):                                                   # Lyra: the door!
    _SKY(t); WB.discard('lg'); WB.add('lr'); o=talk(t,26); put(lyra,(1.4,24-2.0*u*0,0),L(-20,150,ss((u-.7)/.3)),1,wide=1.3,mouth='flat',op=.95*o,aR=(L(20,98,ss(u/.2)),20),aL=(40,40),lean=12,head=(-6,0)); put(noah,(-1.6,24.4,0),L(40,170,ss((u-.3)/.3)),mouth='grit',aR=(40,40),aL=(60,30),lean=8); light((1,.06,.04),(0,21,8),500*pulse(t,12)); cam_((-.8+.8*k,17.8,3.2),(0,24,4.2),27,-5+5*k,.04)
@shot(sg(180),'bridge','alarm',[('whoosh',0),('steps',.1),('skid',.9)])
def _(u,d,k,t):                                                   # dead sprint, then drops
    _SKY(t); vdoor((0,54,0),L(.42,.30,k)); y=30+12.5*u; z=ss((u-.9)/.25); put(noah,(-.5,y,-.7*z),180,**mix(run(t*1.1,lean=26),dict(lR=84,lL=60,lean=-46,aR=(-40,40),aL=(150,20),head=(20,0),drop=.6),z)); put(lyra,(1.6,y-3.4,0),180,1,**run(t+.2)); ZAP(t,.9,4,300); light((1,.06,.04),(0,48,9),1300*pulse(t,12)); cam_((-2.2+2.0*k,y-7.4,1.4),(0,y+6,4.0),24,-8+9*k,.07)
@shot('sliding under the closing','bridge','alarm',[('skid',0),('clang',.5),('whoosh',.2)])
def _(u,d,k,t):                                                   # from inside: he slides through the gap at us
    y=L(60,47.5,eo(u/1.1)); _SKY(t); vdoor((0,54,0),L(.42,.22,k)); put(noah,(-.2,y,-.75),0,mouth='grit',lR=84,lL=58,lean=-46,aR=(-40,40),aL=(150,26),head=(26,0),drop=.6); ZAP(t,1.0,5,300); B_['spark'].set((t*2)%.45,(-.2,y,.1),4,8,(1.4,.4,.1),(0,3,0),.45); light((1,.75,.4),(0,58,6),1200); cam_((1.4-1.4*k,42,1.2),(0,54,L(3.0,2.2,k)),25,-9+11*k,.06)
@shot('slab with half a','bridge','alarm',[('tick',.1),('clang',.7),('boom',.75)])
def _(u,d,k,t):                                                   # shut
    f=u-.72; _SKY(t); vdoor((0,54,0),.22*(1-ss((u-.1)/.6))); B_['spark'].set(f,(0,53.3,4),5,9,(.4,.2,8)); light((1,.06,.04),(0,48,9),900*pulse(t,12)+1200*hit(f,1,4)); cam_((.6-.6*k,44.6,3.0),(0,54,5.4),25,3-3*k,hit(f,.35))
@shot(sg(181),'core','starry',[('laser',.15),('boom',.3),('smash',.3)])
def _(u,d,k,t):                                                   # Lyra comes through in a blast of gold
    f=u-.25; g=max(0,f); show('stars'); CRYSTAL(t,n=60); WB.discard('lg'); WB.add('lr'); q=eo(g/1.1); put(lyra,(1.2,L(-6,1.6,q),.9*math.sin(3.14*min(1,g/.7))),180,1,mouth='flat',op=.4,lean=360*q*(q<1)+0,aR=(110,30),aL=(110,30),lR=70*(1-q),lL=50*(1-q),drop=.4) if f>0 else None; raysat((1.2,-6.5,3),max(0,f)*1.2,t,.2) if 0<f<.8 else None; B_['marb'].set(f,(1.2,-5.5,2),7,9,(3,.4,3),(0,6,0)); B_['gob'].set(f,(1.2,-5.5,3),7,6,(2,.4,2),(0,6,0)); put(noah,(-1.8,.6,0),160,aR=(130,-20),aL=(60,30),lean=10,drop=.3); light((1,.7,.28),(1.2,-7,5),2400*hit(f,1,2)+200); cam_((-1.6+1.6*k,-11.4,3.0),(0,6,5.0),23,-6+7*k,hit(f,.3))
@shot('rolling cleanly across the','core','starry',[('whoosh',.1),('thud',.5),('steps',.7)])
def _(u,d,k,t):                                                   # a neat shoulder roll, up on one knee
    CRYSTAL(t,n=50); WB.discard('lg'); WB.add('lr'); q=ss(u/.7); put(lyra,(L(-4,1.0,q),2.0,.8*math.sin(3.14*q)),L(90,40,q),1,wide=.95,lean=L(0,360,q) if q<1 else 14,drop=.6*(1-ss((u-.7)/.4)),lR=60*(1-ss((u-.7)/.4)),lL=-20,aR=(L(120,40,q),20),aL=(L(120,60,q),20),head=(L(30,-6,q),0)); B_['crumb'].set(u-.6,(1,1.6,.1),2,8); GOLDL(160,0,-1.4,6); cam_((-.8+1.0*k,-5.4,1.8),(-.2,2.4,3.0),26,-6+6*k)
@shot('before grabbing the heavy','core','starry',[('clank',.3),('beep',.6),('beep',.8)])
def _(u,d,k,t):                                                   # slaps the console
    CRYSTAL(t,n=60); WB.discard('lg'); WB.add('lr'); z=ss((u-.15)/.2); show('console',(1.4,2.0,0),(0,0,-30)); put(lyra,(-.9,2.2,0),62,1,mouth='flat',op=.3,aR=(L(120,72,z)+6*math.sin(t*16),-2),aL=(L(120,72,z)-6*math.sin(t*16),4),lean=22,head=(4,-8)); light((.1,.6,1),(.6,-.6,5),280); cam_((-.9+.9*k,-4.0+.3*k,3.4),(.2,2,3.7),28,-3+4*k,hit(u-.3,.06))
@shot(sg(182),'core','starry',[('choir',0),('drone',.1)])
def _(u,d,k,t):                                                   # crane up: the room is enormous
    show('stars'); CRYSTAL(t,n=120); [put(c,(x,-1.5,0),180,1,aR=(16,16),aL=(16,16),head=(-20,0),lean=-3) for c,x in((noah,-1.3),(lyra,1.3))]; WB.discard('lg'); WB.add('lr'); cam_((-3.6+3.6*k,-12+2.6*k,L(1.6,7.4,ss(k))),(0,12,L(10,11,k)),L(24,21,k),L(-7,0,k))
@shot('stretching straight into the','core','starry',[('choir',0),('shimmer',.6)])
def _(u,d,k,t):                                                   # straight up the crystal to the stars
    show('stars'); CRYSTAL(t,n=120); a=t*.35; cam_((4.6*math.cos(a),12+4.6*math.sin(a),2.0),(0,12,L(14,24,k)),21,L(-20,16,k))
@shot(sg(183),'core','starry',[('shimmer',.1),('choir',.6),('riser',.2)])
def _(u,d,k,t):                                                   # orbit the crystal
    show('stars'); CRYSTAL(t,n=170); a=R(-150+110*ss(k)); cam_((11*math.cos(a),12+11*math.sin(a),L(4,8,k)),(0,12,L(7,8.6,k)),24,L(8,-6,k)); light((.6,.8,1),(11*math.cos(a)*.6,12+11*math.sin(a)*.6,9),700)
@shot('millions of trapped blue','core','starry',[('shimmer',0),('shimmer',.8),('whisper',.2)])
def _(u,d,k,t):                                                   # nose to the glass: numbers streaming
    CRYSTAL(t*1.5,n=170); cam_((-1.6+3.0*k,L(6.6,7.4,k),L(4.6,8.0,k)),(0,12,L(5.6,8.4,k)),30,L(-10,10,k))
@shot(sg(184),'core','starry',[('heart',.1),('heart',.8),('shimmer',1.3)])
def _(u,d,k,t):                                                   # years. lifetimes. faces in the light
    CRYSTAL(t,n=90); j=(t>sg(185)-.05)+(t>sg(186)-.05); put(lyra,(1.1,6.0,.5),160 if j<2 else 40,1,aR=(16,16),aL=(16,16),head=(-10,0)); put(noah,(-1.1,6.0,.5),200 if j<2 else 330,mouth='',aR=(L(16,80,ss((u-.4)/.5)),10),aL=(16,16),head=(-10,0)); HOLO(['54 YEARS','A LIFETIME','GENERATIONS'][j],'g',(0,9.0,[8.6,9.0,9.4][j]),[.7,.8,.8][j]*back(min(1,(t-[sg(184),sg(185),sg(186)][j]+.05)/.2))+.01); light((.7,.88,1),(0,8,7),700); cam_((1.4-1.8*k,-.4+.6*k,3.2),(0,10,L(6.0,6.6,k)),26,-4+5*k)
@shot(sg(187),'core','starry',[('boom',.3),('steps',.2)])
def _(u,d,k,t):                                                   # up on the balcony, arms wide
    show('stars'); CRYSTAL(t,n=60); put(fath,(0,25.9,8.9),0,1.2,wide=1.1,aR=(20+20*k,40),aL=(20+20*k,40),lean=4,head=(12,6*math.sin(t*2))); light((1,.25,.15),(0,22,15),1800); cam_((3.4-2.6*k,L(15.6,17.6,k),L(8.0,10.6,k)),(0,26,L(12,13.2,k)),L(24,27,k),-5+5*k)
@shot('above it raising a','core','starry',[('swish',.2),('shimmer',.4)])
def _(u,d,k,t):                                                   # golden key
    show('stars'); z=back(min(1,u/.4)); put(fath,(0,25.9,8.9),0,1.2,wide=1.1,mouth='grin',op=.15,aR=(L(30,168,z),L(20,10,z)),aL=(40,40),head=(L(6,-8,z),0)); p=hand(fath); show('gkey',(p.x,p.y-.2,p.z+.7),(0,0,40*math.sin(t*2)),1.4); CRACKLE('g',(p.x,p.y-.2,p.z+1.2),t,.9,4); light((1,.7,.25),(p.x+.4,p.y-2.6,p.z+1),420); cam_((-1.0+1.0*k,19.4+.4*k,12.0),(0,25.9,L(13.8,15.2,k)),27,-4+4*k)
@shot(sg(188),'core','alarm',[('siren',.1),('honk',.2)])
def _(u,d,k,t):                                                   # shouting down over the rail
    show('stars'); o=talk(t); put(fath,(0,25.2,8.9),0,1.2,wide=1.2,mouth='flat',op=.9*o,aR=(L(168,130,k),L(10,30,k)),aL=(L(40,84,ss(u/.4)),L(40,-10,ss(u/.4))),lean=20+4*o,head=(6,10*math.sin(t*3))); p=hand(fath); show('gkey',(p.x,p.y-.2,p.z+.7),(0,0,40*math.sin(t*2)),1.3); light((1,.35,.2),(0,20.6,14),150); cam_((.9-1.0*k,18.8+.4*k,11.2),(0,25,13.4),28,4-5*k,.02*o)
@shot('ill overload the core','core','alarm',[('clang',.4),('riser',.5),('siren',.6)])
def _(u,d,k,t):                                                   # key goes in; crystal turns angry
    f=u-.45; z=ss(u/.4); show('stars'); CRYSTAL(t*2.4,n=60,pw=1+.5*ss(f/.6)); put(fath,(-1.0,26.6,8.9),20,1.2,mouth='flat',op=.8*talk(t),aR=(L(130,70,z),L(20,-20,z)),aL=(50,40),lean=L(0,24,z),head=(10,-8)); show('gkey',(-.4,25.2,11.0+.4*(1-z)),(0,180,90*ss(f/.2)),1.2); [ARC('r',(-.2,25,10.6),(4*math.cos(i*1.3),24,12+3*math.sin(i*1.3)),t,1) for i in range(5)] if f>0 else None; light((1,.12,.08),(0,20.6,14),130+300*pulse(t,10)*ss(f/.1)); cam_((1.6-1.4*k,18.6,12.0),(-.3,25.4,12.0),28,-6+6*k,.03+hit(f,.12))
@shot('and wipe the lower','lower','alarm',[('siren',0),('boom',.4),('smash',.6)])
def _(u,d,k,t):                                                   # the Lower Sector flickers out
    rain(t); z=ss(u/1.4); amb('alarm',1-.5*z*pulse(t,20)); [put(c,(x,y,0),-x*4,1,wide=1.4,mouth='flat',op=.8,aL=(100,-10),aR=(130,-20),lean=-6,head=(-10,8*math.sin(t*6+x)),drop=.2*z) for c,x,y in((stu[1],-2.6,4),(stu[2],2.6,4.4),(stu[4],0,6.4))]; [HOLO(spin(t+i),'r',(x,y-.6,6.6),.42) for i,(x,y) in enumerate(((-2.6,4),(2.6,4.4)))]; light((1,.05,.03),(0,1,7),700*pulse(t,16)); cam_((-1.4+1.6*k,-5.4,2.2),(0,8,5.2),25,-6+6*k,.05)
@shot(sg(189),'core','alarm',[('heart',.1),('zap',.5),('heart',.8)])
def _(u,d,k,t):                                                   # her wrist screams red
    WB.discard('lg'); WB.add('lr'); CRYSTAL(t*2,n=40); put(lyra,(0,2.6,0),-8,1,wide=1.35,mouth='flat',op=.4,aR=(84+3*math.sin(t*30),4),aL=(30,30),head=(12,8),lean=5); p=hand(lyra); CRACKLE('r',tuple(p),t,.9,5); light((1,.05,.03),(p.x+.6,p.y-2.4,p.z+1),120*pulse(t,14)+40); LCK(t,'00:03:%02d'%max(0,8-int(u*5)),'r',.46,1.1); cam_((.8-.8*k,-3.4+.3*k,3.8),(-.1,2.4,4.5),31,4-5*k,.02)
@shot(sg(190),'core','alarm',[('boom',.05),('tick',.6),('tick',1.1)])
def _(u,d,k,t):                                                   # 00:03:00
    WB.discard('lg'); WB.add('lr'); f=u-.03; CRYSTAL(t*2,n=40); HOLO('00:03:00','r',(0,2.4,7.0),1.0+.35*hit(f,1,7)); [put(c,(x,3.6,0),-x*8,1,**(dict(mouth='grit') if c is noah else dict(wide=1.4,mouth='flat',op=.2)),aR=(30,30),aL=(30,30),lean=-4,head=(-16,0)) for c,x in((noah,-1.4),(lyra,1.4))]; light((1,.05,.03),(0,-1,7.6),110+300*hit(f,1,3)); cam_((.6-.4*k,-4.8+.3*k,2.2),(0,3.4,5.0),27,-3+2*k,hit(f,.15))
@shot(sg(192),'core','alarm',[('thud',.35),('whimper',.2)])
def _(u,d,k,t):                                                   # knees go; he catches her
    WB.discard('lg'); WB.add('lr'); z=ss((u-.1)/.4); CRYSTAL(t*2,n=40); put(lyra,(.7,3,0),-14,1,wide=1.0,drop=.6*z,lR=44*z,lL=-10*z,lean=L(4,20,z),side=-10*z,aR=(L(20,70,z),L(20,-6,z)),aL=(20,30),head=(16*z,6)); put(noah,(-1.3,2.9,0),40,mouth='grit',aL=(L(20,70,z),L(20,-20,z)),aR=(L(20,80,z),-10),lean=12*z,head=(6*z,-10)); light((1,.3,.2),(0,-1.4,6.6),130); cam_((-.9+1.0*k,-4.0+.3*k,3.0),(-.2,3,3.8),29,-4+5*k,.02)
@shot('gripped my jacket shoulder','core','alarm',[('heart',.4),('shrink',1.2)])
def _(u,d,k,t):                                                   # fist in his hoodie, light leaving her eyes
    WB.discard('lg'); WB.add('lr'); CRYSTAL(t*2,n=40); put(lyra,(.95,2.8,0),-40,1,wide=L(1.05,.6,k),drop=.4,lR=30,lean=14,aR=(92,L(6,-4,k)),aL=(20,20),head=(L(4,14,k),8)); put(noah,(-1.05,2.6,0),42,mouth='',aL=(60,-20),aR=(74,-10),lean=6,head=(6,-8)); light((1,L(.6,.12,k),.08),(.4,-1,5.6),L(170,80,k)); cam_((.9-1.0*k,-3.2+.4*k,3.6),(0,2.7,4.1),32,3-3*k,.01)
@shot(sg(194),'core','alarm',[('whisper',.1),('heart',.8)])
def _(u,d,k,t):                                                   # "Zane... go."
    WB.discard('lg'); WB.add('lr'); CRYSTAL(t*2,n=40); put(lyra,(.4,2.6,0),-16,1,wide=.7,mouth='flat',op=.35*talk(t,15),drop=.4,lR=30,lean=12,aR=(L(80,96,ss((u-1.2)/.4)),L(-6,30,ss((u-1.2)/.4))),aL=(20,20),head=(8+3*math.sin(t*3),6*math.sin(t*2))); put(noah,(-2.0,2.4,0),60,aL=(70,-10),aR=(60,0),lean=8,head=(4,-10)); light((1,.35,.2),(1.8,-1.6,6),110); cam_((-.5+.5*k,-2.8+.3*k,3.6),(.1,2.6,3.9),32,-2+2*k,.01)
@shot(sg(196),'core','alarm',[('stamp',.3),('heart',.9)])
def _(u,d,k,t):                                                   # not leaving you
    CRYSTAL(t*2,n=40); o=talk(t); put(noah,(0,2.6,0),L(20,8,k),mouth='grit' if o>.35 else '',aL=(74,-16),aR=(60,10),lean=12+3*o,head=(4-8*(u>1.2),L(-10,-2,k)+6*math.sin(t*6))); put(lyra,(2.0,3.0,0),-50,1,wide=.6,drop=.45,lean=16,aR=(80,0),head=(14,8)); ZAP(t,.8,4,200); cam_((-.4+.3*k,-2.6+.3*k,3.7),(.1,2.6,4.2),33,-3+3*k,.01)

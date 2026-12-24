@shot(0,'vault','storm',[('boom',.15),('clang',.9)])
def _(u,d,k,t):                                                   # arms out between two armies; the war stops
    z=ss((u-.1)/.3); q=ss((u-.9)/.4); put(noah,(0,4.4,0),0,1.05,mouth='grit',aR=(L(30,92,z),40),aL=(L(30,92,z),40),head=(-6,14*math.sin(t*3)),lR=12,lL=-12,lean=-4); shade.put(1,(0,7.6,0),0,1.8,10*z,1,t,aR=(30+40*z,46),aL=(30+40*z,46)); aS.set(True,(0,7.8,0),t,1.2)
    put(vale,(-3.4-1.0*q,4.6,0),58,1.05,op=.6,aR=(L(96,14,q),6),aL=(14,14),lean=L(14,-10,q),lR=20,lL=-20); put(mercer,(3.4+1.0*q,4.6,0),-58,1.05,mouth='flat',op=.6,aL=(L(96,14,q),6),aR=(14,14),lean=L(14,-10,q),lR=-20,lL=20); bW.set(u-.15 if u>.15 else None,(0,3.8,.3),.5,True,False); light((.7,.7,1),(0,2,6),500); cam_((2.0-1.6*k,-9.2+1.4*k,1.6),(0,5,5.0),23,-5+4*k,hit(u-.15,.25))
@shot('a girl climbed','bed','innight',[('thud',.3),('steps',.9)])
def _(u,d,k,t):                                                   # a girl climbs in at the window
    z=ss(u/.7); q=ss((u-.8)/.5); put(rina,(L(1.4,1.0,q),L(9.0,4.2,ss((u-.35)/.9)),L(L(-1.2,2.4,z),0,ss((u-.9)/.35))),-6,1,**mix(dict(aR=(140,14),aL=(130,14),lR=80,lL=-10,lean=26,head=(-10,20*math.sin(t*5))),dict(aR=(40,30),aL=(40,30),drop=.45,lR=40,lL=-36,lean=20,head=(-6,-30)),q)); put(noah,(7.0,.6,2.0),0,.92,lean=-80,head=(0,14),aR=(10,10),aL=(10,10)); light((.6,.7,1),(1.5,9.5,9),900); light((1,.7,.35),(-5.5,4.4,5.4),160,True); cam_((-3.4+1.2*k,-6.4,2.6),(1.4,5,3.9),26,-5,hit(u-1.25,.08))
@shot('stole my silver','bed','innight',[('shimmer',.1),('swish','twin')])
def _(u,d,k,t):                                                   # her hand closes on the shard
    f=t-at('twin'); z=ss((u-.1)/.4); q=ss(f/.18); show('shard',(-4.9,5.2,3.35+.12*math.sin(t*4)+1.0*q),(0,0,80*u),1.25) if q<.9 else None; put(rina,(-3.2,3.0,0),L(150,120,z),1,wide=1.2,mouth='grin' if q>.5 else 'flat',aR=(L(20,84,z)-34*q,L(4,-12,z)),aL=(10,16),lean=12*z-14*q,head=(8*z-10*q,-20*q)); p=hand(rina)
    if q>=.9: show('shard',(p.x,p.y+.2,p.z+.4),(0,0,120*t),1.1)
    light((1,.66,.2),(-5.6,3.6,5.4),190+50*math.sin(t*20)); cam_((-9.6+.7*k,2.2+.4*k,4.9),(-3.9,4.3,4.0),27,5-3*k)
@shot('and told me my mom','bed','innight',[('heart',.1),('boom','still alive')])
def _(u,d,k,t):                                                   # he bolts upright
    f=t-at('still alive'); z=ss((f+.1)/.18); put(noah,(5.8,2.6,.9),L(-20,-46,z),1,mouth='grit' if z>.5 else '',aR=(L(30,74,z),L(20,40,z)),aL=(L(30,74,z),L(20,40,z)),lean=L(-22,16,z),lR=84,lL=84,drop=.4,head=(L(6,-8,z),-10+3*math.sin(t*30)*z)); put(rina,(1.4,2.0,0),L(64,58,k),1,op=.7*talk(t),aR=(L(20,66,ss(u/.3))+7*math.sin(t*9),-10),aL=(10,16),lean=8,head=(-2,8*math.sin(t*5))); held('shard',rina,scale=1.0); light((1,.66,.2),(2.2,.6,4),340); cam_((2.6+.8*k,-5.0+.8*k,3.7),(3.7,2.4,4.0),29,-3,hit(f,.14))
@shot(sg(1),'garage','in',[('spin',0),('ping',.35)])
def _(u,d,k,t):                                                   # thumb to chest
    show('bike',(3.2,4,1.2),(0,0,64)); bw1[0].rotation_euler.x=-t*14; z=back(u/.25); put(noah,(-.3,1.4,0),8,aR=(L(20,74,z),L(6,-52,z)),aL=(60,40),head=(-8,-8+8*math.sin(t*8)),lean=-5,tw=-8); cam_((.9-.5*k,-4.8+.4*k,3.3),(-.1,1.4,4.0),30,-4)
@shot('Last week my shadow','yard','day',[('rip',0),('boom',.25),('shimmer','silver')])
def _(u,d,k,t):                                                   # the shadow stood up
    z=eo((u-.12)/.5); amb('day',.55); put(noah,(0,1.2,0),0,aR=(20+40*z,34),aL=(20+40*z,34),lean=10*z,head=(8,30*math.sin(t*4)),lR=-14*z,lL=14*z); shade.put(max(.02,back(z)),(0,3.4,0),0,1.75,8*ss((u-.6)/.3),ss((u-.5)/.4),t,aR=(130*(1-ss((u-.6)/.4))+16,40),aL=(130*(1-ss((u-.6)/.4))+16,40),head=(10*math.sin(t*2),0)); B_['crumb'].set(u-.12,(0,3.4,.3),6,10,(3,3,.2)); aS.set(u>.2,(0,3.8,0),t,1.2); bW.set(u-.12 if u>.12 else None,(0,3.2,.3),.4,True); cam_((2.2-1.8*k,-7.6+.6*k,1.1+.7*k),(0,2.6,L(3.4,6.0,ss(u/1.6))),23,-6+5*k,hit(u-.12,.2))
@shot(sg(3),'vault','sky',[('clang',.4),('clang',.6),('clang',.8)])
def _(u,d,k,t):                                                   # Guild spears hit the floor
    for i,x in enumerate((-3.6,0,3.6)):
        z=ss((u-.25-.2*i)/.3); put(gd[i],(x,7+abs(x)*.2,0),-x*4,1,aR=(L(96,14,z),6),aL=(8,12),drop=.7*z,lR=70*z,lL=-20*z,head=(16*z,0),lean=8*z); hide(gd[i].spear,z>.4); show('wspear%d'%i,(x-.8,4.6,.25+max(0,1-(u-.3-.2*i)*4)*2.6),(90,0,20*i),.6) if z>.4 else None
    put(noah,(-2.9,1.0,0),160,aR=(100,30),aL=(100,30),lean=4,head=(0,10*math.sin(t*6))); cam_((1.6-1.0*k,-6.4,3.4),(.3,5,3.7),24,-4,.08*max(hit(u-h,1,9) for h in(.4,.6,.8)))
@shot('locked up Mercer','vault','storm',[('slam',.45),('growl',.6)])
def _(u,d,k,t):                                                   # the cage drops over Mercer
    f=u-.45; show('cage0',(0,5,max(0,-f)*26)); put(mercer,(0,5+.25*math.sin(t*20)*(f>0),0),0,1.02,mouth='flat',op=.9*(f>0),aR=(L(150,82,ss(f/.15)),8),aL=(L(150,82,ss(f/.15)),8),lean=10*(f>0)+3*math.sin(t*24),head=(-10 if f<0 else 4,12*math.sin(t*9))); bW.set(f if f>0 else None,(0,5,.3),.45,True,False); light((.6,.8,1),(0,2.4,6),500); cam_((-1.6+1.2*k,-5.2,2.0),(0,5,4.3),25,5,hit(f,.24))
@shot('and finally got my dad','vault','sky',[('steps',0),('thud',.7),('shimmer',.8)])
def _(u,d,k,t):                                                   # runs into Dad's arms
    z=ss(u/.65); q=ss((u-.6)/.2); put(dad,(1.0,4.6,.25*abs(math.sin(t*7))*q),L(-34,-52,q),1.1,mouth='grin',op=.5,aR=(L(80,78,q),L(40,-30,q)),aL=(L(80,78,q),L(40,-30,q)),lean=10*q,head=(10*q,8*math.sin(t*5)),side=5*math.sin(t*7)*q); put(noah,(L(-6.5,-1.0,z),L(1.4,3.3,z),.25*abs(math.sin(t*7))*q),L(68,130,z),.98,**mix(run(t),dict(aR=(84,-24),aL=(84,-24),lean=14,head=(6,16),side=-5*math.sin(t*7)),q)); put(claire,(4.2,6.6,0),-20,1,mouth='grin',op=.4,aR=(150+10*math.sin(t*14),10),aL=(150,10),drop=-.2*abs(math.sin(t*9))); cam_((-.2+1.0*k,-5.2+.6*k,3.0),(.4,4.2,4.0),26,-3)
@shot(sg(4),'garage','in',[('whoosh',.1),('shimmer','done')])
def _(u,d,k,t):                                                   # hands behind head... gold light creeps in
    q=ss((u-.75)/.3); put(noah,(0,2,0),0,mouth='',aR=(L(150,60,q),L(-34,20,q)),aL=(L(150,60,q),L(-34,20,q)),lean=-12+10*q+3*math.sin(t*3),head=(L(-12,14,q),10*math.sin(t*2)),lR=16,lL=-10); show('bike2',(4.2,6,0),(0,0,40)); light((1,.62,.12),(0,-1.4,2),420*q); cam_((.7-.4*k,-5.8+.4*k,3.6),(0,2,4.1),29,3)
@shot(sg(5),'garage','in',[('boom',.05)])
def _(u,d,k,t):                                                   # shard turning at his feet
    z=back(u/.25); amb('in',.45); show('shard',(0,-1.5,2.6+.15*math.sin(t*5)),(12,0,160*u),1.9*z); put(noah,(0,2.4,0),0,mouth='grit',aR=(70,44),aL=(70,44),lean=-12-4*k,head=(12,3*math.sin(t*30)),lR=14,lL=-14); light((1,.62,.12),(0,-1.2,3),380); B_['dust'].set((t*.8)%1.3,(0,-1.4,2.4),1.4,-2,life=1.2); cam_((-.6+.5*k,-6.4+1.0*k,2.0),(0,0,3.3),30,-6+3*k,hit(u,.1))
@shot(sg(6),'garage','in',[('shimmer',.4),('steps',.1)])
def _(u,d,k,t):                                                   # holds it up; three heads crowd in
    z=ss((u-.2)/.35); show('bike',(-5,8,0),(0,0,30)); put(noah,(-2.2,2.0,0),32,aR=(L(20,106,z)+4*math.sin(t*5),-6),aL=(14,20),head=(0,14),lean=-3); held('shard',noah,rot=(80,0,30*math.sin(t*2)),scale=1.15); [put(c,(x,y,0),r,1,wide=1.1+.2*z,**mix(W2(t+i),dict(lean=14+4*math.sin(t*4+i),head=(4,10*math.sin(t*3+i)),aR=(30,18),aL=(30,18)),z)) for i,(c,x,y,r) in enumerate(((maya,.6+.8*(1-z),3.6,-26),(toby,2.7+1.4*(1-z),2.4,-46),(kade,3.6+1.8*(1-z),5.4,-34)))]; p=hand(noah); light((1,.66,.2),(p.x+.5,p.y-.9,p.z),200*z); cam_((1.6-1.6*k,-7.4+.8*k,3.0),(.2,2.6,3.9),26,-4+2*k)
@shot('to Maya Toby','garage','in',[('ping',.05),('ping',.5),('ping',.95)])
def _(u,d,k,t):                                                   # whip along three faces
    X=(-3.4,0,3.4); e=[at('Maya Toby'),at('Toby and Kade'),at('Kade behind')]; q=ss((t-e[1]+.12)/.2)+ss((t-e[2]+.12)/.2); [put(c,(x,3,0),-x*2,1,wide=1.25,mouth='flat',op=.6*(t>e[i])*pulse(t,14),lean=8*(t>e[i]),aR=((90,-30),(120,-6),(60,-46))[i] if t>e[i] else (8,8),aL=((90,-30),(30,20),(60,-46))[i] if t>e[i] else (8,8),head=(-4,9*math.sin(t*7+i))) for i,(c,x) in enumerate(zip((maya,toby,kade),X))]; held('chips',toby,left=True,rot=(90,0,0),scale=.8); x=-3.4+3.4*q; light((1,.66,.2),(x+.6,-.6,3.0),130); cam_((x+.7-.3*k,-1.6,3.9),(x,3,4.3),30,4*math.cos(q*3.14))
@shot(sg(7),'garage','in',[('rustle',.2),('crunch',.9),('boing','clip')])
def _(u,d,k,t):                                                   # chip-bag clip
    z=ss((u-.5)/.3); s_=.12*math.sin(t*26)*(u<1.6); put(toby,(0,1.6,0),0,.98,mouth='grin' if u>1.6 else 'flat',op=.3+.3*pulse(t,16),aL=(92,-16),aR=(L(60,96,z),L(20,-20,z)),lean=6,head=(12,-10+10*math.sin(t*6)),side=3*math.sin(t*9)); p=hand(toby,True); show('chips',(.1,p.y-.35,3.0+s_),(0,6*math.sin(t*8),0),1.15); show('shard',(.1+s_,p.y-.6,L(5.0,4.25,z)+s_),(90,0,12*math.sin(t*22)),.85); B_['chip'].set((u*1.4)%.8,(.1,p.y-.4,4.0),2.6,11,life=.55); put(kade,(-3.6,5,0),24,1,aR=(150,-20),aL=(10,10),head=(20,6*math.sin(t*8))); light((1,.66,.2),(.4,-1.8,5.2),70); cam_((-.9+1.0*k,-4.6+.5*k,3.7),(0,1.4,3.7),30,-4)
@shot(sg(8),'garage','in',[('swish',.25),('shove',.42)])
def _(u,d,k,t):                                                   # slap!
    f=u-.42; z=ss((f+.14)/.13); g=max(0,f); put(maya,(-2.0,1.8,0),58,1,mouth='flat',op=.9,aL=(L(150,64,z),L(30,-24,z)),aR=(20,20),tw=L(-24,24,z),lean=10*z,head=(0,-6)); put(toby,(1.5,1.7,0),-40,.98,wide=1.35,mouth='flat',op=.8*(f>0),aR=(L(92,20,ss(f/.12)),L(-10,50,ss(f/.12))),aL=(60,10),lean=-14*ss(f/.15),head=(0,14*math.sin(t*28)*(f>0))); show('shard',(-.1+1.0*g,.2-1.2*g,4.0+6*g-9*g*g),(700*g,200*g,0),.95); bO.set(f if f>=0 else None,(-.1,.3,4),.22,False,False); B_['chip'].set(f,(.4,.2,3.8),4,9); cam_((.4,-6.2+.5*k,3.2),(-.1,1.6,4.0),28,5,hit(f,.18))
@shot(sg(9),'garage','in',[('slam',.05),('rustle',.6),('rustle',1.4)])
def _(u,d,k,t):                                                   # palm out, then pages fly
    z=ss((u-.5)/.25); put(maya,(0,2.2,0),0,1,wide=1.25-.2*z,mouth='flat',op=.9 if u<.45 else .35*talk(t),aR=(L(104,92,z)+(16*math.sin(t*30))*z,L(4,-26,z)),aL=(L(20,72,z),L(24,-26,z)),lean=L(-4,20,z),head=(L(-6,26,z),10*math.sin(t*9)*z)); 
    if z>.3: show('book4',(0,.2,3.0),(-34,0,4*math.sin(t*7)),1.15); [setattr(e,'rotation_euler',(0,R(-168*((t*1.9+i/8)%1)),0)) for i,e in enumerate(pgs)]; B_['sheet'].set((u-.5)%1.3,(0,.2,3.4),1.6,3,life=1.2); light((.15,.95,.8),(0,-1.4,5.4),45)
    cam_((L(.3,-1.3,z)+.4*k,L(-3.4,-4.8,z),L(4.2,4.9,z)),(0,1.8,L(4.4,3.8,z)),L(27,31,z),4-8*z,hit(u,.12))
@shot(sg(11),'garage','in',[('shimmer',0),('whoosh',.8)])
def _(u,d,k,t):                                                   # she turns the shard over
    put(maya,(0,2.6,0),0,1,op=.6*talk(t),aR=(100,-16),aL=(100,-16),head=(6,8*math.sin(t*5)),lean=8); show('shard',(0,-.2,4.0+.1*math.sin(t*6)),(20*math.sin(t*3),30*math.sin(t*2),260*u),1.5); light((1,.66,.2),(.3,-2.2,5.2),150); B_['dust'].set((t*.9)%1.1,(0,-.2,4),1.2,-1,life=1); cam_((.9-1.5*k,-4.2+.7*k,4.2),(0,1,4.1),33,6-9*k)
@shot(sg(12),'void','void',[('ping',.4),('ping',.8),('stamp','match'),('shimmer','match')])
def _(u,d,k,t):                                                   # notches meet cracks
    f=t-at('match the'); z=ss((f+.3)/.4); show('hsilv',(L(-1.5,0,z),0,4.2),(24,0,30+10*math.sin(t*2)),1.9); show('hgold',(L(2.3,0,z)+.15*math.sin(t*3)*(1-z),0,L(5.0,4.2,z)),(L(50*math.sin(t*2),24,z),0,L(100*u,30+10*math.sin(t*2),z)),1.9); bO.set(f-.1 if f>.1 else None,(0,-.2,4.4),.35,False,False); B_['gold'].set(f-.1,(0,0,4.3),4,2); light((1,.8,.4),(1.5,-2.5,6),500); light((.6,.6,1),(-2,-2.5,5),400,True); cam_((1.6-2.4*k,-7.2+1.4*k,5.6),(0,0,4.5),31,-5+7*k,hit(f-.1,.2))
@shot(sg(13),'garage','in',[('whoosh',.2)])
def _(u,d,k,t):                                                   # Kade leans in, squints
    z=ss(u/.5); put(kade,(0,3.4-1.3*z,0),4,1.04,wide=1,mouth='flat',op=.6*talk(t)*(u>.8),lean=L(0,26,z),head=(-10*z,L(0,14,z)+8*math.sin(t*5)),aR=(L(10,60,z),L(8,40,z)),aL=(-20,30)); [setattr(e.scale,'z',.45) for e in kade.eyes]; put(noah,(-3.0,4.4,0),24,aR=(94,-10),head=(0,12)); held('shard',noah,rot=(80,0,0)); put(toby,(3.2,4.8,0),-20,.98,aL=(80,-20),aR=(92,-20),mouth='flat',op=.5*pulse(t,18)); cam_((.8-.8*k,-3.8+.4*k,4.2),(0,2,4.4),31,-4)
@shot('Great One freak','garage','in',[('honk',.1),('whoosh',.6)])
def _(u,d,k,t):                                                   # arms wide, sparks
    o=talk(t); z=ss(u/.2); put(kade,(.9,2.6,0),L(10,-16,k),1.04,mouth='flat',op=.8*o,aR=(L(20,100,z)+16*math.sin(t*7),L(10,46,z)),aL=(L(20,100,z)-16*math.sin(t*7),L(10,46,z)),lean=-8+8*o,head=(-14,14*math.sin(t*5)),lR=12*math.sin(t*4),lL=-12*math.sin(t*4)); B_['spark'].set((t*1.1)%.9,(.9,2.4,5.6),2.4,3,life=.8); put(noah,(-2.8,4.4,0),18,aR=(40,46),aL=(40,46),head=(4,16+8*math.sin(t*4)),lean=-4); put(maya,(4.2,5.2,0),-22,1,aR=(150,-24),aL=(10,14),head=(20,10*math.sin(t*6))); cam_((-.8+.8*k,-5.6,2.6),(.2,3,4.2),27,4)
@shot('was already ruining','garage','in',[('boing',.2)])
def _(u,d,k,t):                                                   # points at Noah; Toby grins; Noah shrugs
    z=ss(u/.2); put(kade,(-2.6,2.4,0),62,1.04,mouth='flat',op=.7*talk(t),aL=(L(20,96+6*math.sin(t*16),z),-4),aR=(-20,30),lean=12); put(noah,(1.2,2.4,0),-30,aR=(L(8,56,z),L(8,50,z)+6*math.sin(t*9)),aL=(L(8,56,z),L(8,50,z)+6*math.sin(t*9)),head=(-6,-20+8*math.sin(t*5)),side=5*math.sin(t*4),lean=-6); put(toby,(4.0,4.4,0),-26,.98,mouth='grin',op=.8*pulse(t,20),aR=(80,-40),aL=(80,-40),lean=8*math.sin(t*12)); cam_((.2-.6*k,-7.0,3.4),(-.5,2.6,4.1),27,-3)
@shot(sg(17),'garage','in',[('hush',0),('rise',.6),('boom','stood')])
def _(u,d,k,t):                                                   # every shadow stands
    f=t-at('stood up without'); z=eo((f+.12)/.55); amb('in',1-.5*z); A_=((noah,-3.9,1.6,shade),(toby,-1.3,2.4,tsh),(maya,1.3,2.4,msh),(kade,3.9,1.6,ksh))
    for i,(c,x,y,s_) in enumerate(A_):
        put(c,(x,y,0),-x*3,.94,**(dict(mouth='flat',op=.7*z,wide=1+.3*z) if c is not noah else dict(mouth='grit' if z>.5 else '')),**mix(idle(t,i),dict(lean=8,aR=(60,40),aL=(60,40),head=(-6,20*math.sin(t*6+i))),z))
        if s_ is shade: shade.put(max(.02,z),(x*1.05,5.0,0),-x*2,1.35,9*z,1,t)
        elif z>.03: BS(s_,(x*1.05,5.4,-5.6*(1-z)),-x*2,1.3,aR=(20+20*z,20),aL=(20+20*z,20),side=3*math.sin(t*3+i))
    light((.4,.2,1),(0,8,4),900*z); cam_((1.4-1.2*k,-9.0+1.0*k,1.7+.8*k),(0,3.4,L(3.4,4.6,z)),24,-5+4*k,hit(f,.22))
@shot(sg(18),'garage','in',[('crunch',.1),('freeze',.5)])
def _(u,d,k,t):                                                   # Toby pokes his frozen shadow
    amb('in',.55); z=ss((u-.4)/.2); fr=min(t,sg(18)+.5); BS(tsh,(1.2,3.6,0),-8,1.25,aR=(104+10*math.sin(fr*20),-26),aL=(80,-10),head=(6,0),lean=4); held('chips2',tsh,left=True,rot=(90,0,0),scale=.9); put(toby,(-1.5,1.4,0),L(20,128,z),.96,wide=1.35,mouth='flat',op=.6,aR=(L(100,20,z),-16),aL=(L(60,92+10*math.sin(t*16),z),L(0,-4,z)),lean=L(0,10,z),head=(-10*z,10*math.sin(t*7))); light((.4,.2,1),(1.5,6,4),600); cam_((-.6+.8*k,-5.6,2.6),(.1,2.4,4.1),28,4)
@shot(sg(19),'garage','in',[('roar',0),('slam','flattened'),('whimper',.9)])
def _(u,d,k,t):                                                   # SPLAT
    f=t-at('flattened'); z=ss((f+.05)/.12); amb('in',.6); lion.put((.7,4.4,0),6,1.15,t,.8*(1-z),0,0,10*math.sin(t*6)); lion.root.scale=(1.15*(1+.35*z),1.15*(1+.35*z),1.15*(1-.955*z)+.02*math.sin(t*30)*z); put(kade,(-3.1,2.6,0),46,1.04,wide=1.35,mouth='flat',op=.8*z,aR=(L(30,150,z),L(10,-24,z)),aL=(L(30,150,z),L(10,-24,z)),lean=8*z,head=(10*z,6*math.sin(t*20)*z)); bO.set(f if f>0 else None,(.7,3.8,.3),.4,True,False); B_['spark'].set(f,(.7,4,.6),4,5); cam_((1.6-1.0*k,-6.6,L(2.4,4.2,ss(u/1.6))),(-.4,3.6,L(3.6,1.8,z)),26,-4,hit(f,.26))
@shot(sg(20),'garage','innight',[('drone',0),('spin',.7)])
def _(u,d,k,t):                                                   # the dark corner, the bike wheels turn by themselves
    amb('innight',.8); show('bike',(-3.4,8.6,1.4),(0,0,86)); show('bike3',(2.6,9.0,1.4),(0,0,94)); bw1[0].rotation_euler.x=bw1[1].rotation_euler.x=t*4+10*k*k; put(noah,(3.9,.8,0),190,aR=(30+30*k,30),aL=(20,20),lean=6,head=(0,14*math.sin(t*3))); z=ss((u-1.0)/1.2); show('wave0',(-.4,10.6,4.2),(0,0,0),.4+2.2*z); show('wave1',(-.4,10.6,4.2),(0,0,0),.2+1.5*z); light((1,.62,.12),(-.4,8.6,4.2),1300*z); cam_((.8-.8*k,-7.6+3.2*k,2.4),(-.6,8,4.1),27,-6+6*k)
@shot('someone stepped straight','garage','innight',[('riser',0),('boom','out of the wall'),('steps','out of the wall')])
def _(u,d,k,t):                                                   # she walks out of the wall
    z=ss(u/1.0); amb('innight',.7); put(rina,(-.2,L(11.6,6.4,z),0),0,1,**walk(t,1.5,30,head=(10*(1-z),0))); [show('wave%d'%i,(-.2,10.7,4),(0,0,0),(.6+((u*1.6+i*.33)%1)*4.2)) for i in range(3)]; bO.set(u-.45 if u>.45 else None,(-.2,10.2,4),.7,False,False); B_['gold'].set(u-.3,(-.2,9.6,4),5,3,(2,.2,4)); light((1,.66,.2),(-.2,9.6,5),2600*ss(u/.3)); show('bike',(-4.6,8.6,0),(0,20*z,86)); cam_((1.4-1.0*k,-1.6,1.4),(-.2,7,4.0),25,5,hit(u-.45,.16))
@shot(sg(21),'garage','in',[('steps',0),('thud','my age')])
def _(u,d,k,t):                                                   # sneakers up to face
    amb('in',.75); z=ss(u/1.0); put(rina,(0,4.4-1.4*u,0),0,1,**walk(t,1.5,28,head=(L(14,-4,z),6*math.sin(t*3)))); light((1,.66,.2),(0,7.4,5),1300); cam_((1.3-.9*k,-2.6,L(.8,4.0,z)),(0,3.2,L(1.0,4.3,z)),29,-7+7*k)
@shot(sg(23),'garage','in',[('whoosh',.15),('rustle','dust'),('rustle',1.6)])
def _(u,d,k,t):                                                   # flicks her hair, beats dust off the hoodie
    f=t-at('dust on her'); z=ss((f+.1)/.2); q=math.sin(t*13); put(rina,(0,2.2,0),6,1,aR=(L(120,74+16*q,z),L(-20,-34,z)),aL=(L(10,70-16*q,z),L(12,-34,z)),head=(L(-6,18,z),L(34*math.sin(t*9),0,z)),lean=6*z,side=4*q*z); B_['crumb'].set(f%.6 if f>0 else -1,(0,1.4,3.4),1.6,4,(1,.4,1),life=.6); light((1,.66,.2),(.5,5.4,5),1000); cam_((-.9+1.2*k,-3.6+.3*k,3.7),(0,2.1,3.9),31,4-6*k)
@shot('and standing right behind','garage','in',[('rise',0),('choir','glowing')])
def _(u,d,k,t):                                                   # the golden shadow unfolds behind her
    z=eo((u-.2)/.9); amb('in',1-.45*z); put(rina,(0,2.0,0),0,1,**idle(t,head=(-2,8*math.sin(t*2)),aR=(14+20*z,16),aL=(14+20*z,16))); G((0,4.6,-7.2*(1-z)),0,1.75,t,0,aR=(20+60*z,40),aL=(20+60*z,40),head=(8,0)); aN.set(False); B_['gold'].set((u*.7)%1.4,(0,4.4,1),3,-4,(4,1,1),life=1.4); light((1,.70,.28),(0,3.2,5),1500*z); cam_((1.8-1.4*k,-7.6+.6*k,1.0+.6*k),(0,3,L(3.2,5.4,z)),24,-4+3*k,.03*z)
@shot('with half a golden','garage','in',[('shimmer',0),('ping',.7)])
def _(u,d,k,t):                                                   # orbit the half crown
    amb('in',.5); G((0,4.6,0),0,1.75,t,1.05,head=(6*math.sin(t*2),14*math.sin(t*1.5)),aR=(20,24),aL=(20,24)); put(rina,(0,2.0,0),0,1,**idle(t)); a=R(-125+70*k); light((1,.75,.35),(1.5,1.5,10.5),700); B_['gold'].set((t*.8)%1.3,(0,4.6,10.4),1.4,-1,life=1.2); cam_((8.2*math.cos(a),4.6+8.2*math.sin(a),10.4),(0,4.6,10.1),32,-6+9*k)
@shot(sg(24),'garage','in',[('whoosh',.15),('ping','pointing')])
def _(u,d,k,t):                                                   # "Give me the shard" points past camera
    z=ss(u/.22); o=talk(t)*(u<1.0); amb('in',.8); put(rina,(-1.0,2.0,0),20,1,mouth='flat',op=.8*o,aR=(L(10,98,z)+4*math.sin(t*12),L(8,-6,z)),aL=(6,16),lean=8*z,head=(0,6),tw=-8*z,lR=14,lL=-14); G((-2.1,5.0,0),10,1.45,t,1,aR=(L(10,92,ss((u-.15)/.3)),0),aL=(14,20)); put(maya,(2.8,1.2,0),-146,1,wide=1.3,aL=(L(94,70,z),-20),aR=(L(20,84,z),-26),lean=-10*z,head=(0,10*math.sin(t*8))); held('shard',maya,left=True,rot=(80,0,0),scale=.9); light((1,.7,.28),(-1,4,5),700); cam_((2.4-.8*k,-6.8+.5*k,3.4),(.2,2.4,4.2),27,-4)
@shot(sg(25),'garage','in',[('whoosh',.1),('boing',2.0)])
def _(u,d,k,t):                                                   # tells them off, stalking forward
    f=t-at('not for your friend'); z=ss(f/.2); o=talk(t); amb('in',.85); put(rina,(-1.0+.3*u,3.2-.5*u,0),L(6,34,z),1,mouth='flat',op=.8*o,aR=(L(70+20*math.sin(t*9),94+10*math.sin(t*18),z),L(26,-8,z)),aL=(L(70-20*math.sin(t*9),40,z),30),lean=6+5*o,head=(-4,10*math.sin(t*6)),lR=16*math.sin(t*6),lL=-16*math.sin(t*6)); G((-2.0,6.2,0),4,1.4,t,1,aR=(60,46),aL=(60,46)); put(toby,(3.2,3.4,0),-52,.98,wide=1.2,mouth='flat',op=.5*pulse(t,20),aR=(L(94+16*math.sin(t*12),20,0),-28),aL=(80,-10),head=(6,-6),lean=-8*z); held('chips',toby,left=True,rot=(90,0,0),scale=.95); light((1,.7,.28),(-1,5,5),600); cam_((.9-.6*k,-5.4+.4*k,2.8),(.6,3,4.1),27,3)
@shot(sg(26),'garage','in',[('honk',.1),('crunch',1.5)])
def _(u,d,k,t):                                                   # hugs the bag, offended
    q=ss((u-1.4)/.2); put(toby,(0,2.0,0),L(-14,10,k),.98,wide=1.2,mouth='flat',op=.8*talk(t),aL=(78,-30),aR=(L(70+26*math.sin(t*14),100,q),L(30,-26,q)),lean=-8+5*math.sin(t*7),head=(-10,12*math.sin(t*9)),side=4*math.sin(t*8)); p=hand(toby,True); show('chips',(.35,p.y-.4,3.1+.08*math.sin(t*20)),(6,8*math.sin(t*9),0),1.3); B_['chip'].set((u*1.3)%.8 if q<.5 else -1,(1.3,.4,3.4),2.0,11,life=.45); cam_((.7-1.0*k,-3.9+.3*k,3.6),(.05,1.9,3.9),31,-5)
@shot(sg(27),'garage','in',[('steps',0),('boom',.6),('drone',.7)])
def _(u,d,k,t):                                                   # Noah's shadow plants itself between
    z=ss(u/.7); amb('in',.65); shade.put(1,(L(-6.5,.2,z),L(6.4,3.2,z),0),L(60,0,z),1.7,11*ss((u-.6)/.2),1.1,t,**mix(walk(t,1.8,34),dict(aR=(50,58),aL=(50,58),lean=10,head=(6,0)),z)); aS.set(True,(L(-6.5,.2,z),L(6.6,3.4,z),0),t,1.2); [put(c,(x,6.8,0),-x*3,.94,**(dict(wide=1.3) if c is not noah else {}),aR=(60*z,30),aL=(60*z,30),lean=-10*z,head=(-4,14*math.sin(t*5+i))) for i,(c,x) in enumerate(((noah,-2.4),(toby,2.4),(maya,4.8)))]; put(rina,(3.5,-1.6,0),160,.96,aR=(30,30),aL=(50,30),lean=-6,head=(-10,0)); light((.6,.65,1),(0,.4,8),700); cam_((2.6-1.0*k,-9.4,2.0),(.4,3,4.8),25,-4,hit(u-.65,.2))
@shot(sg(28),'garage','in',[('heart',.1)])
def _(u,d,k,t):                                                   # "Who are you?" / she looks down
    f=t-sg(29); z=ss((f+.05)/.25); amb('in',.8)
    if f<-.05: put(noah,(0,2.4-.6*u,0),0,mouth='grit',aR=(60,34),aL=(20,24),lean=12,head=(-4,5*math.sin(t*9))); shade.put(1,(.6,4.8,0),0,1.5,9,1,t); cam_((.8,-2.6+.3*k,3.9),(0,2,4.4),31,-4)
    else: q=ss(f/.4); put(rina,(0,2.0,0),L(6,-8,q),1,wide=1-.35*q,aR=(L(20,46,q),L(12,-26,q)),aL=(L(20,46,q),L(12,-26,q)),head=(L(0,26,q),L(0,-12,q)),lean=6*q,side=3*math.sin(t*2)); G((0,4.8,0),0,1.5,t,1,head=(24*q,0)); light((1,.7,.28),(0,3.8,6),600); cam_((-.9+.5*k,-3.0,3.7),(0,2,4.2),31,4)
@shot(sg(30),'garage','in',[('shimmer',.1)])
def _(u,d,k,t):                                                   # looks straight up: Rina
    z=ss(u/.25); amb('in',.85); put(rina,(0,2.0,0),0,1,op=.6*talk(t),aR=(L(40,70,z),L(-20,-52,z)),aL=(12,14),head=(L(26,-3,z),6*math.sin(t*4)),lean=2); G((0,4.6,0),0,1.5,t,1,aR=(20,30),aL=(20,30)); light((1,.7,.28),(0,3.4,6),700); cam_((.7-.5*k,-3.0+.4*k,4.1),(0,2,4.5),32,3)
@shot(sg(31),'void','void',[('chain',0),('rip',.9),('hush',2)])
def _(u,d,k,t):                                                   # ten years ago: Guild light tries to tear her shadow away
    z=ss((u-.6)/.9); put(mum if False else elena,(0,3,0),0,1,wide=1.3,mouth='flat',op=.8,aR=(L(40,24,z),L(40,104,z)),aL=(L(40,24,z),L(40,104,z)),lean=-10*z,head=(-10*z,10*math.sin(t*12)),drop=.2*z); BS(esh,(1.5*z,5.2+1.6*z,.8*z+.2*math.sin(t*20)),0,1.35,aR=(100+20*math.sin(t*9),20),aL=(100-20*math.sin(t*9),20),lean=20,side=6*math.sin(t*14)); [put(gd[i],(x,6.6,0),-x*8,1,aR=(96,-6),aL=(96,-6),lean=-10*z,lR=20,lL=-20) for i,x in((0,-4.6),(1,4.6))]; chains('chA',hand(gd[0]),(-.9,5.6+1.6*z,5),.2); chains('chB',hand(gd[1],True),(.9,5.6+1.6*z,5),.2); light((.75,.88,1),(0,5,8),1400); B_['silver'].set((u*.8)%1.2,(0,5,4),3,-1,(2,1,3),life=1.1); cam_((1.8-1.6*k,-7.4+1.4*k,1.6),(0,4,4.4),25,-6+6*k,.05*z)
@shot(sg(32),'garage','in',[('boom',.1),('heart',.8),('heart',1.4)])
def _(u,d,k,t):                                                   # stomach drop: floor falls, lens pulls
    z=ss(u/1.0); f=t-sg(33); amb('in',1-.45*z); put(noah,(0,2.6,0),0,mouth='grit',aR=(L(20,60,z)+4*math.sin(t*24),L(10,-40,z)),aL=(L(20,60,z),L(10,-40,z)),lean=L(0,12,z)-16*ss(f/.2),drop=.15*z,head=(L(14,-6,ss(f/.2)),3*math.sin(t*28))); shade.put(1,(0,5.2,0),0,1.5,6,1,t,head=(16*z,0)); light((.4,.3,1),(-2,0,3),500*z); ln=L(24,52,ss(k)); cam_((.6-.5*k,2.6-.226*ln,3.6),(0,2.6,4.2),ln,-6*z,.02)
@shot(sg(34),'garage','in',[('hush',0),('whisper',.4)])
def _(u,d,k,t):                                                   # quietly
    amb('in',.7); q=ss((u-1.2)/.5); put(rina,(.7,2.2,0),-12,1,mouth='flat',op=.5*talk(t,16),aR=(50+10*math.sin(t*4),-30),aL=(L(20,70,q),L(14,-34,q)),head=(8,-10+10*math.sin(t*2.2)),lean=6,side=3*math.sin(t*2)); G((-1.5,5.0,0),14,1.5,t,1,lean=12,head=(14,-10),aL=(L(20,72,q),-10)); put(noah,(-3.4,-.8,0),208,aR=(16,14),aL=(20,14),head=(2,8*math.sin(t*2))); light((1,.7,.28),(-.6,3.4,5.4),650); cam_((-1.7+1.0*k,-4.6+.7*k,3.6),(.2,2.6,4.3),30,3-4*k)
@shot(sg(35),'chamber','void',[('rise',0),('choir',.4)])
def _(u,d,k,t):                                                   # six months ago: the shadow wakes on black glass
    z=eo((u-.1)/.8); put(rina,(-1.6,4.4,0),24,.96,wide=1.35,aR=(70*z,40),aL=(70*z,40),lean=-16*z,lR=20*z,lL=-20*z,head=(-14*z,10)); G((1.2,6.4,-6.2*(1-z)),-8,1.6,t,z,aR=(30+90*z,40),aL=(30+90*z,40)); B_['gold'].set(u-.15,(1.2,6,.4),5,5,(2,2,.2)); light((1,.68,.24),(1.2,4.4,4),1500*z); cam_((-.6+1.0*k,-4.6,1.4),(0,5.4,L(2.4,5.0,z)),25,-5)
@shot(sg(36),'chamber','void',[('whoosh',0),('chain','right next')])
def _(u,d,k,t):                                                   # sinks down to the next cell: Mom behind bars
    z=ss(u/1.4); ORB(t,(0,15,8.5)); show('cage0',(2.6,7,0)); show('cage1',(-2.8,7,0)); put(elena,(2.6,7,0),-34,1,aL=(L(20,84,ss((u-1.4)/.3)),0),aR=(84,4),head=(0,-10),lean=8,side=3*math.sin(t*3)); put(rina,(-2.8,7,0),34,.96,aR=(L(20,86,ss((u-1.2)/.3)),0),aL=(84,6),head=(0,14),lean=8); light((.5,.45,1),(0,3,6),700); cam_((.8-.8*k,-3.6+.4*k,L(15,4.2,z)),(0,7,L(12,4.2,z)),25,L(-10,2,z))
@shot(sg(37),'garage','in',[('steps',0),('toast',1.7),('boing',1.75)])
def _(u,d,k,t):                                                   # Dad inches in with the toaster; it pops, he jumps
    f=u-1.7; j=ss(f/.08)-ss((f-.35)/.3); put(dad,(0,L(5.4,2.2,ss(u/1.4)),.55*math.sin(3.14*min(1,max(0,f/.35)))),0,1.06,wide=1+.4*j,mouth='flat',op=.9*j,**mix(walk(t,1.2,14*(u<1.4)),dict(aR=(52+30*j,-22),aL=(52+30*j,-22),lean=6-22*j,head=(L(16,-10,j),8*math.sin(t*3))),1)); p=(hand(dad)+hand(dad,True))/2; show('toaster',(p.x,p.y-.5,p.z-.1),(6*math.sin(t*30)*(u>1.2)*(f<0),0,0),1.15); B_['spark'].set(f,(p.x,p.y-.5,p.z+1),2,6,life=.6); put(toby,(3.6,5.2,0),-30,.94,head=(0,10*math.sin(t*4)),aR=(90,-26),aL=(70,-10)); cam_((.9-1.0*k,-5.0+.5*k,2.9),(0,2.4,4.0),29,-4,hit(f,.1))
@shot(sg(38),'garage','in',[('heart',.3),('smash','dropped'),('clang','dropped')])
def _(u,d,k,t):                                                   # drops it
    f=t-at('dropped it'); g=max(0,f); z=ss(f/.12); q=min(1,g/.32); put(dad,(0,3.2,0),0,1.06,wide=1.35,mouth='flat',op=.6*z,aR=(L(52,50,z),L(-22,24,z)),aL=(L(52,50,z),L(-22,24,z)),lean=-6*z,head=(L(12,-4,z),4*math.sin(t*20)*z)); p=(hand(dad)+hand(dad,True))/2 if f<0 else Vector((0,1.6,2.4)); show('toaster',(p.x,p.y-.5,max(.05,p.z-.1-8.8*g*g*3.0)+.5*abs(math.sin(min(1,max(0,g-.32)/.25)*3.14))*(g>.32)),(-200*q if f>0 else 0,30*q,0),1.15); B_['spark'].set(g-.32,(0,1,.4),4,8); B_['crumb'].set(g-.32,(0,1,.4),3,9); cam_((1.4-1.0*k,-4.6,L(3.6,1.4,z)),(0,2.4,L(4.0,2.2,z)),28,5,hit(g-.32,.2) if g>.32 else 0)
@shot(sg(39),'garage','in',[('hush',0),('heart',.2)])
def _(u,d,k,t):                                                   # "You saw Elena?"
    amb('in',.8); put(dad,(0,2.8-.5*u,0),4,1.06,wide=1.3,mouth='flat',op=.5*talk(t,16),aR=(L(40,84,ss(u/.6)),-12),aL=(40,-30),lean=12,head=(4,6*math.sin(t*3)+1.5*math.sin(t*30))); light((1,.7,.4),(1.5,-.5,5),260); cam_((-.6+.5*k,-3.0+.5*k,4.3),(0,2.4,4.6),34,-3)
@shot(sg(41),'garage','in',[('thud',.1)])
def _(u,d,k,t):                                                   # she nods
    amb('in',.85); put(rina,(0,2.0,0),0,1,wide=1,head=(4+15*abs(math.sin(t*9))*(u<.6),4),aR=(30,20),aL=(30,20),lean=5); G((0,4.7,0),0,1.5,t,1,head=(4+14*abs(math.sin(t*9)),0)); light((1,.7,.28),(0,3.6,6),600); cam_((.5-.3*k,-3.0,4.1),(0,2,4.4),32,3)
@shot(sg(42),'chamber','void',[('chain',.1),('whisper',.3)])
def _(u,d,k,t):                                                   # through the bars, Mom to Rina
    ORB(t,(0,15,8.5)); show('cage0',(2.2,6.4,0)); put(elena,(2.2,6.0,0),-52,1,mouth='flat',op=.5*talk(t),aL=(20,16),aR=(82+8*math.sin(t*6),4),lean=12,head=(0,6+6*math.sin(t*3))); put(rina,(-1.9,5.2,0),52,.96,wide=1.2,aL=(84,-4),aR=(24,16),lean=12,head=(-2,8*math.sin(t*4))); G((-4.2,8.4,0),30,1.3,t,1); light((.6,.6,1),(1,2.6,6),700); cam_((-.4+.8*k,-2.8+.6*k,3.6),(.2,6,4.2),29,-3)
@shot(sg(43),'yard','night',[('boom',.2),('shimmer','silver')])
def _(u,d,k,t):                                                   # the boy with the silver crown: hero push
    put(noah,(0,2,0),0,mouth='',aR=(20+30*k,30),aL=(20+30*k,30),head=(-6,0),lean=-4,lR=10,lL=-10); shade.put(1,(0,4.8,0),0,1.8,11,1.2,t,aR=(40+50*k,50),aL=(40+50*k,50)); aS.set(True,(0,5,0),t,1.6); B_['mote'].set((t*.7)%1.3,(0,4,1),2.4,-6,(6,2,2)); light((.7,.75,1),(0,1,11),900); cam_((.8-.8*k,-9.0+3.2*k,1.0),(0,3.4,5.4),23,-5+5*k,hit(u-.2,.12))
@shot(sg(44),'chamber','void',[('drone',0),('riser',.3),('slam',"It’s a lid"),('boom',"It’s a lid")])
def _(u,d,k,t):                                                   # not a prison... a lid. SLAM
    f=t-at("It’s a lid"); z=ss((f+.25)/.35); ORB(t,(0,6,3.2),1.0,1+3*k); show('vlid',(0,6,L(15.5,8.6,z*z)),(0,0,20*t)); B_['mote'].set((t*.7)%1.3,(0,6,3),4,-3); bW.set(f-.08 if f>.08 else None,(0,2,8.2),.7,False); B_['shardb'].set(f-.08,(0,5,8),5,12,(12,8,1)); light((.5,.4,1),(0,1,4),900); light((1,.65,.2),(0,3,7),900*z,True); cam_((2.4-1.8*k,-9.4,1.6),(0,5,L(6.2,5.2,z)),22,-7+6*k,hit(f-.08,.4)+.03*k)

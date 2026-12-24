@shot(sg(34),'street','flat',[('hush',0),('heart',.6)])
def _(u,d,k,t):                                                   # stares at his palms
    noshadow(); put(kade,(0,2.4,0),L(-14,6,k),1.02,wide=1.1,mouth='flat',op=.45*talk(t,16),aR=(62+4*math.sin(t*3),-14),aL=(62-4*math.sin(t*3),-14),head=(24+3*math.sin(t*4),10*math.sin(t*1.7)),lean=8,side=3*math.sin(t*1.8)); put(toby,(-3.6,5.4,0),24,.96,**GY(toby,t,1)); put(maya,(3.4,6,0),-20,.96,**GY(maya,t,2)); cam_((.9-1.0*k,-3.4+.5*k,3.7),(0,2.4,4.0),29,-3)
@shot(sg(35),'street','flat',[('stamp',.15),('stamp',.5)])
def _(u,d,k,t):                                                   # tries the roar pose. nothing. deflates
    noshadow(); z=back(u/.2); q=ss((u-.75)/.5); put(kade,(0,2.4,0),0,1.02,wide=1.2,mouth='flat',op=.9*(1-q),aR=(L(20,110,z)*(1-q)+10*q,L(10,20,z)),aL=(L(20,110,z)*(1-q)+10*q,L(10,20,z)),lean=L(-10,16,q),head=(L(-12,26,q),6*math.sin(t*4)),drop=.3*q,lR=16,lL=-16); B_['crumb'].set(u-.2,(0,1.0,3.8),.5,8,life=.5); put(noah,(3.0,4.6,0),-30,aR=(20,14),aL=(20,14),head=(8,-6+6*math.sin(t*2))); cam_((-.8+.6*k,-4.6+.5*k,2.6),(.2,2.6,3.9),28,4-4*k)
@shot(sg(37),'front','flat',[('steps',0),('slam','slamming'),('boom','slamming')])
def _(u,d,k,t):                                                   # Maya marches in and slams the notebook on the hood
    noshadow(); f=t-at('slamming her'); z=ss((f+.12)/.12); q=ss(u/1.1); b=hit(f,1,6); truck((1.6,3.4,0),-14,0,0,0,(0,0)); P['truck'].location.z=-.10*b; X=L(-6.5,-2.0,q); put(maya,(X,-.4,0),L(80,66,q),1,wide=1.05,mouth='flat',op=.8*talk(t),**mix(walk(t,2.0,34),dict(aR=(L(168,58,z),-10),aL=(L(168,58,z),-10),lean=L(-10,26,z),head=(L(-6,4,z),-16)),ss((u-1.0)/.3))); p=(hand(maya)+hand(maya,True))/2
    if f<.02: show('book5',tuple(p),(0,0,60),1.0)
    else: show('book5',(.35,-.55,2.98+.0),(0,0,-24),1.05)
    B_['leaf'].set(f,(.4,-.4,3.2),2,5); put(kade,(-4.6,4.6,0),36,.98,wide=1.2+.2*b,aR=(20,30),aL=(20,30),lean=-8*b,head=(4,-10)); put(noah,(-2.4,5.6,0),14,aR=(20,20),aL=(20,20),head=(4,-8)); cam_((-1.0+.8*k,-7.4+.8*k,3.4),(-.4,1.6,3.8),27,-4+3*k,.14*b)
@shot('down on the hood','front','flat',[('slam',.02),('rustle',.6)])
def _(u,d,k,t):                                                   # close on the hood, glare over the top
    noshadow(); b=hit(u,1,6); truck((.4,3.4,0),0); P['truck'].location.z=-.08*b; put(maya,(-3.2,1.2,0),62,1,mouth='flat',op=.7*talk(t),aR=(64,-14),aL=(64,-14),lean=24,head=(-10,-18+8*math.sin(t*4)),side=3*math.sin(t*5)); show('book5',(-.6,-.3,2.98+.16*b),(4*b,0,-70),1.0); put(toby,(3.6,5.4,0),-30,.96,aR=(40,20),aL=(40,20),head=(10,0),lean=10); cam_((1.6-1.2*k,-5.6+.6*k,4.8-.4*k),(-1.2,.6,3.7),29,5-5*k,.10*b)
@shot(sg(38),'front','flat',[('rustle',.1),('rustle',.6),('rip',1.3)])
def _(u,d,k,t):                                                   # pages whirr to the last, torn one
    noshadow(); truck((.4,3.4,0),0); z=ss((u-1.3)/.3); show('book4',(-.2,-1.3,3.35),(L(-14,-30,k),0,4*math.sin(t*6)),1.5); [setattr(e,'rotation_euler',(0,R(-168*min(1,max(0,u*2.2-i*.26))),0)) for i,e in enumerate(pgs)]; B_['dust'].set((u*1.3)%1.0 if u<1.4 else -1,(-.2,-1.0,3.8),1.8,4,life=1); put(maya,(-.2,1.0,0),0,1,mouth='flat',op=.2,aR=(78+14*math.sin(t*16)*(1-z),-24),aL=(74,-20),lean=20,head=(24,8*math.sin(t*3))); cam_((.6-.8*k,-4.6+.5*k,5.4),(-.2,-.2,3.8),30,-6+6*k)
@shot(sg(39),'front','flat',[('shimmer',.1),('drone',.2)])
def _(u,d,k,t):                                                   # the page comes up between their faces
    noshadow(); z=ss(u/.3); show('oldpage',(0,1.0,L(2.4,4.2,z)),(-8+3*math.sin(t*3),0,3*math.sin(t*2)),.52); [put(c,(x,2.4+i*.2,0),-x*9,.98,**(dict() if c is noah else dict(wide=1.15,mouth='flat',op=.5*talk(t) if c is maya else 0)),aR=(84,-26) if c is maya else (20,20),aL=(84,-26) if c is maya else (30,20),lean=12,head=(4,-x*5+5*math.sin(t*3+i))) for i,(c,x) in enumerate(((maya,-2.1),(noah,2.1),(rina,-4.6),(kade,4.6)))]; cam_((.4-.4*k,-5.4+1.2*k,4.4),(0,1,4.3),28,3-3*k)
@shot(sg(40),'void','void',[('growl',.1),('crunch',.9),('crunch',1.4)])
def _(u,d,k,t):                                                   # drawing comes alive: it stuffs shadows into its chest
    FS((0,11,-6),6*math.sin(t*.9),2.7,t,open_=.5+.4*abs(math.sin(t*4)),aR=(70+40*math.sin(t*6),-10),aL=(70-40*math.sin(t*6),-10),head=(16,10*math.sin(t*3))); stream(SWD,t,(-7,0,1),tuple(chest()),.8,.6,3,3,40); light((.5,.2,1),(0,3,6),1300); cam_((-1.6+1.6*k,-5.4+.6*k,2.4),(0,8,5.0),26,-5+5*k)
@shot(sg(41),'void','void',[('crack',.1),('crack',.6),('clank',1.0)])
def _(u,d,k,t):                                                   # it is cracking; it holds itself shut with both arms
    j=math.sin(t*26)*.05; FS((j*3,10,-6.4),0,2.7,t,crack=.6+.7*ss(u/1.2),aR=(74,-22),aL=(74,-22),lean=16,side=4*math.sin(t*12),head=(24,8*math.sin(t*8)),crown=.4); B_['fsarm'].set((u*1.1)%.9,(0,7,4),2.4,9,(3,1,3),life=.9) if False else B_['shardb'].set((u*1.2)%.9,(0,7,4.4),3,9,(4,1,3),life=.9); light((.7,.5,1),(0,3.4,6),900); cam_((1.4-1.4*k,-3.6+.5*k,3.0),(0,8,4.4),28,5-5*k,.03)
@shot(sg(42),'void','void',[('ping',.3),('chain',.5),('shimmer','is divided')])
def _(u,d,k,t):                                                   # a little shadow for everyone, and it shrinks to almost nothing
    z=ss((u-.5)/1.2); FS((0,13,-3-0*z),0,L(2.3,.8,z),t,crown=1-.7*z,drop=0,head=(24*z,0),lean=14*z,aR=(L(60,20,z),30),aL=(L(60,20,z),30)); 
    A_=((stu[1],-3.7,3.6,tsh),(stu[2],-1.3,2.8,msh),(stu[4],1.3,2.8,ksh),(stu[3],3.7,3.6,clsh))
    for i,(c,x,y,s_) in enumerate(A_): q=back(max(0,min(1,(u-.3-.15*i)/.35))); put(c,(x,y,0),-x*4,.92,mouth='grin',op=.4*q,aR=(20+100*q*(i%2),20+30*q),aL=(20+100*q*((i+1)%2),20+30*q),head=(0,10*math.sin(t*3+i)),drop=-.2*abs(math.sin(t*7+i))*q); BS(s_,(x*1.12,y+2.8,-8*(1-q)),-x*2,1.6,aR=(20+100*q*(i%2),20+30*q),aL=(20+100*q*((i+1)%2),20+30*q)) if q>.03 else None
    light((.5,.3,1),(0,6,6),900); cam_((-1.4+1.4*k,-7.4+.6*k,2.4),(0,5,4.2),25,-4+4*k)
@shot(sg(43),'void','void',[('riser',0),('rumble',.2),('growl',1.0)])
def _(u,d,k,t):                                                   # takes them back: swells until it fills the frame
    z=ss(u/1.9); FS((0,15,L(-1.5,-8,z)),0,L(1.0,4.4,z),t,crown=.5+z,open_=.6*z,aR=(50+20*z,50),aL=(50+20*z,50),head=(14,0)); stream(SWD,t,(0,-2,1),(0,12,5),.9,.8,7,2,80); light((.5,.2,1),(0,4,8),900+2200*z); cam_((1.0-.8*k,-7.0,2.0),(0,9,L(4,8.6,z)),24,-6+6*k,.02+.06*z)
@shot('it destroys the world','hill','burn',[('boom',.2),('smash',.5),('smash',1.2),('drone',0)])
def _(u,d,k,t):                                                   # over the skyline: a black wave takes the towers
    z=ss(u/2.4); amb('burn',.7); ocean(t*3,L(-14,7,z),62-20*z,3.0); FS((0,92,-18),0,9.5,t,aR=(60+40*math.sin(t*1.3),60),aL=(60-40*math.sin(t*1.3),60),head=(16,0),crown=1.6); B_['obs'].set((u*.7)%1.7,(0,44,4),10,10,(50,10,4),life=1.7); light((.45,.12,1),(0,60,46),40000); cam_((-1.6+1.6*k,-9,8.0),(0,50,L(13,20,k)),24,-5+5*k,.05)
@shot(sg(44),'front','flat',[('steps',.1)])
def _(u,d,k,t):                                                   # Noah leans both hands on the hood
    noshadow(); z=ss(u/.25); truck((3.4,3.6,0),-30); put(noah,(-.4,1.0,0),L(40,14,z),mouth='grit',aR=(L(30,62,z),0),aL=(L(30,66,z),-6),lean=L(4,24,z),head=(-10,-6+6*math.sin(t*5)),lR=18,lL=-14); put(maya,(-3.4,3.4,0),30,1,aR=(50,-20),aL=(50,-20),head=(4,-8)); cam_((-.6+.5*k,-3.4+.4*k,3.7),(-.1,1.2,4.1),30,-4)
@shot(sg(46),'front','flat',[('door',.05),('steps',.4)])
def _(u,d,k,t):                                                   # Mom steps out on the porch, Dad's hand in hers
    noshadow(); q=ss(u/1.1); y=L(16.0,12.6,q); put(elena,(-8.7,y,.8),L(10,24,q),1,mouth='flat',op=.5*talk(t,17),**mix(walk(t,1.7,26),dict(aR=(20,14),aL=(30,34),head=(-2,8*math.sin(t*2)),lean=5),ss((u-1.0)/.3))); put(dad,(-6.3,y+.5,.8),-6,1.04,aR=(30,36),aL=(16,12),**{k_:v for k_,v in mix(walk(t,1.7,26),dict(lR=0,lL=0,head=(4,-6),lean=2),ss((u-1.0)/.3)).items() if k_ not in('aR','aL')}); cam_((-4.6-1.6*k,5.0+1.0*k,4.0),(-7.6,13,5.0),27,4-4*k)
@shot('gripping dads hand','front','flat',[('heart',.1),('heart',.7)])
def _(u,d,k,t):                                                   # the two hands, tight
    noshadow(); s_=.5*math.sin(t*20); put(elena,(-8.9,13,.8),4,1,wide=1.05,mouth='flat',aR=(20,14),aL=(34+s_,34),lean=6,head=(6,-20)); put(dad,(-6.1,13.1,.8),-6,1.04,mouth='grin',op=.05,aR=(34-s_,34),aL=(16,12),head=(8,18+3*math.sin(t*3)),lean=4); cam_((-7.9+.6*k,9.0-.6*k,3.7),(-7.5,13,L(3.5,4.6,k)),30,-5+5*k)
@shot(sg(47),'pit','pit',[('whoosh',0),('drone',.1)])
def _(u,d,k,t):                                                   # plunge toward the black water
    ocean(t); FS((0,24,-9),0,3.4,t,head=(30,0)); light((.5,.2,1),(0,16,6),3600); cam_((1.6-1.6*k,L(8,13,k),L(34,9,k*k)),(0,24,L(0,3,k)),23,L(-18,8,k),.04)
@shot(sg(48),'shaft','void',[('whoosh',0),('whoosh',.6),('whoosh',1.2)])
def _(u,d,k,t):                                                   # city, vault, deeper: rings shoot past
    shaft(t,58); B_['vio'].set((t*1.4)%.9,(0,0,-4),3,-26,(9,6,2),life=.9); show('vlid',(0,4,L(-10,22,k)),(0,0,40*t),.62) ; light((.5,.25,1),(0,-1,6),900); cam_((.8-.6*k,-7,10),(0,1.2,-3),24,L(-30,30,k),.05)
@shot(sg(49),'front','flat',[('rustle',.3)])
def _(u,d,k,t):                                                   # turns his empty hands over
    noshadow(); z=ss((u-.2)/.3); put(noah,(.2,2.0,0),L(10,-8,k),mouth='grit' if talk(t)>.4 else '',aR=(L(20,66,z)+5*math.sin(t*5),L(14,30,z)),aL=(L(20,66,z)-5*math.sin(t*5),L(14,30,z)),head=(L(-6,14,z),8*math.sin(t*3)),lean=6,side=3*math.sin(t*2)); put(rina,(3.4,4.6,0),-26,.98,**GY(rina,t,2)); put(toby,(-3.4,5,0),24,.96,**GY(toby,t,3)); cam_((-.9+1.0*k,-3.6+.4*k,3.4),(.2,2.2,4.1),29,-4+4*k)
@shot(sg(50),'front','flat',[('thud',.25),('clank',.6)])
def _(u,d,k,t):                                                   # kicks a stone
    noshadow(); f=u-.25; z=ss((f+.1)/.1); put(noah,(-.4,2.2,0),50,mouth='grit',lR=L(-50,64,z)*math.exp(-max(0,f)*1.6),lL=-6,aR=(20,40),aL=(40,30),lean=-10*z,head=(16,6*math.sin(t*4))); show('crate',(1.2+7*max(0,f),2.0,.1+3.4*max(0,f)-5*max(0,f)**2) if f<.7 else (6.1,2.0,.1),(300*max(0,f),90*max(0,f),0),.16); cam_((.4+.4*k,-4.8,1.6),(.3,2.2,3.2),28,5-4*k)
@shot(sg(51),'front','flat',[('steps',0),('clang','rusty wrench'),('spin','bike rack')])
def _(u,d,k,t):                                                   # wrench off the rack, spun round a finger
    noshadow(); f=t-at('picking up'); z=ss((f+.1)/.3); q=ss((f-.7)/.3); show('rack',(1.8,4.6,0)); show('bike',(2.6,4.6,1.2),(0,0,90)); show('bike3',(1.0,4.6,1.2),(0,0,90)); put(dad,(-.8,2.8,0),L(L(-20,52,z),4,q),1.06,mouth='grin',op=.12,aL=(L(L(16,70,z),88,q),L(L(12,0,z),10,q)),aR=(16,20),lean=L(L(0,24,z),-4,q),head=(L(L(0,16,z),-4,q),4*math.sin(t*4))); 
    if f>.1: held('wrench',dad,left=True,rot=(0,0,(u*900 if q>.2 and u<2.4 else 0)),scale=1.05)
    else: show('wrench',(.9,2.6,1.4),(0,0,60),1.05)
    cam_((-1.2+1.2*k,-4.6+.5*k,3.1),(-.1,3,3.8),28,-4+4*k)
@shot(sg(52),'front','flat',[('thud',.3)])
def _(u,d,k,t):                                                   # hand on Noah's shoulder
    noshadow(); z=ss(u/.35); put(dad,(1.5,3.0,0),-48,1.08,mouth='grin',op=.35*talk(t,17),aR=(L(30,92,z),L(10,8,z)),aL=(20,16),lean=10*z,head=(10,8+4*math.sin(t*3))); held('wrench',dad,left=True,rot=(0,0,0)); put(noah,(-1.2,2.6,0),L(10,44,z),aR=(16,14),aL=(16,14),head=(-8,-10+3*math.sin(t*3)),lean=2-4*hit(u-.35,1,5),side=3*math.sin(t*1.8)); cam_((-1.4+1.4*k,-3.8+.4*k,3.8),(.1,2.8,4.3),29,3-3*k)
@shot('with a broken shadow','vault','storm',[('boom',.1),('clang',.3)])
def _(u,d,k,t):                                                   # flash: Noah between two armies
    q=ss((u-.2)/.4); put(noah,(0,4.4,0),0,1.05,mouth='grit',aR=(30,92),aL=(30,92),lean=-4,lR=12,lL=-12,head=(-6,10*math.sin(t*3))); shade.put(1,(0,7.6,0),0,1.8,10,1,t,aR=(70,46),aL=(70,46)); aS.set(True,(0,7.8,0),t,1.2); [put(c,(x*(1+.3*q),4.8,0),-x*17,1,aR=(L(96,20,q),6),aL=(14,14),lean=L(14,-10,q),lR=20,lL=-20) for c,x in((gd[0],-3.6),(syn[0],3.6))]; bW.set(u-.1 if u>.1 else None,(0,3.8,.3),.5,True,False); cam_((-1.8+1.6*k,-8.2+.8*k,1.5),(0,5,5.2),24,5-4*k,hit(u-.1,.2))
@shot(sg(53),'front','flat',[('shove',.9),('smash',.95),('clang','down a door')])
def _(u,d,k,t):                                                   # Dad demonstrates: boots the garage-side crate door
    noshadow(); f=u-.95; z=ss((f+.12)/.12); g=max(0,f); put(dad,(-1.8,2.8,0),L(30,74,ss(u/.5)),1.06,mouth='grin',op=.6,lR=L(-30,96,z)*(1-ss((f-.4)/.3)),lL=-8,aR=(40,50),aL=(60,50),lean=L(6,-22,z)*(1-ss((f-.4)/.3)),head=(-4,-20)); show('doorp',(1.6+5*g,2.8,L(0,.2,ss(g/.3))),(0,L(0,84,ss(g/.45)),90),1); B_['wood'].set(f,(1.4,2.6,3),5,9,(1,1,3),(5,0,1)); put(toby,(4.8,5.6,0),-40,.96,mouth='grin',op=.7,aR=(150,10),aL=(150,10),drop=-.3*abs(math.sin(t*9))*(f>0)); bO.set(f if f>0 else None,(.9,2.6,2.6),.3,False,False); cam_((-.6+.8*k,-6.2+.4*k,2.8),(.3,3,3.6),27,-5+5*k,hit(f,.16))
@shot(sg(54),'front','sunup',[('steps',0),('thud',.8),('thud',1.2),('thud',1.6)])
def _(u,d,k,t):                                                   # everybody piles in
    noshadow(); b=sum(hit(u-h,.1,6) for h in(.7,1.1,1.5)); truck((0,3,0),16,0,0,0); P['truck'].location.z=-b
    m=Euler((0,0,R(16))).to_matrix()
    for i,(c,X,Y,Z,h) in enumerate(((toby,-1.2,3.2,1.6,.7),(maya,1.1,3.4,1.6,1.1),(kade,0,5.0,1.6,1.5),(rina,1.05,.7,.55,1.0),(noah,-1.05,.7,.55,1.3))):
        q=max(0,min(1,(u-h+.55)/.55)); p=Vector((0,3,0))+m@Vector((X,Y,Z)); st_=Vector((-7+i*3.4,-4+i*.6,0)); w_=st_.lerp(p,ss(q)); put(c,(w_.x,w_.y,w_.z+2.4*math.sin(3.14*q)),L(180,16,ss(q*1.3-.3)),L(.95,.74,q),**(dict() if c is noah else dict(mouth='grin',op=.6)),**mix(run(t+i*.2),dict(aR=(150,20),aL=(150,20),lR=50,lL=30,lean=10) if q<1 else dict(aR=(60+40*math.sin(t*7+i),40),aL=(60,40),lR=88 if Y<1.5 else 10,lL=88 if Y<1.5 else -10),ss(q*2)))
    cam_((-2.4+1.8*k,-9.4+.6*k,4.2),(0,3,3.2),25,4-4*k,.04)
@shot('i took dads old','front','sunup',[('rumble',0),('honk',.3),('riser',.4)])
def _(u,d,k,t):                                                   # engine coughs, and off it goes, right at us
    noshadow(); y=5-7.5*max(0,u-.55)**2; j=.09 if u<.55 else .05; truck((0,y,0),0,t,(-16 if u>.55 else 0),j,(-5*ss((u-.5)/.2)*(u<1.2),0)); riders(t,(0,y,0),0,.9,b=j*.6); smoke((u*1.4)%1.4,(1.6,y+6.6,.8),.5); [put(c,(x,12.6,.8),0,1,mouth='grin',op=.4,aR=(130+26*math.sin(t*9+x),16),aL=(16,14)) for c,x in((elena,-9.0),(dad,-6.6))]; light((1,.9,.6),(0,y-6.5,2.4),420); cam_((1.8-.8*k,-9.0,1.3),(0,L(4,0,k),3.0),25,-6+5*k,.03+.05*k)
@shot(sg(55),'tunnel','tun',[('rumble',0),('skid',.3),('whoosh',.6)])
def _(u,d,k,t):                                                   # nose-down into the dark
    q=ss(u/.9); tunnel(t,24); truck((.5*math.sin(t*3),L(16,1.6,q),0),6*math.sin(t*3+1),t,-22,.09); riders(t,(.5*math.sin(t*3),L(16,1.6,q),0),6*math.sin(t*3+1),1,b=.06); light((1,.92,.7),(0,L(10,-5,q),2.6),900); B_['spark'].set((t*1.7)%.55,(2.4,L(16,1.6,q)+2,.3),4,9,life=.55); cam_((-2.6+2.0*k,-8.6,1.3),(0,2,3.0),24,8-10*k,.06)
@shot('maintenance tunnels beneath','tunnel','tun',[('whoosh',0),('honk',.5),('rumble',.1)])
def _(u,d,k,t):                                                   # in the cab: bouncing, hanging on
    tunnel(t,26); truck((0,2,0),3*math.sin(t*4),t,-22,.10); riders(t,(0,2,0),3*math.sin(t*4),1.4,b=.08,up=1); light((1,.85,.6) if int(t*3.2)%2 else (1,.35,.2),(1.4,-1.6,6),260); cam_((1.4-1.8*k,-3.6+.3*k,5.4),(0,2.4,4.1),28,-9+14*k,.07)
@shot('crashing through the broken','vault','night',[('smash','through the broken'),('clang','through the broken'),('glass','through the broken'),('boom','through the broken')])
def _(u,d,k,t):                                                   # through the golden gates
    f=u-.32; g=max(0,f); y=L(22,-4.5,min(1.1,u/1.9)); truck((0,y,.7*math.sin(3.14*min(1,g/.7))),4*math.sin(t*5),t,-20,.06,(-7*math.sin(3.14*min(1,g/.7)),0)); riders(t,(0,y,.7*math.sin(3.14*min(1,g/.7))),4*math.sin(t*5),1.3); G_=8.5; [show(n_,(sx*(.1+6*g),G_-9*g,2.6*math.sin(min(3.14,g*3))),(-70*min(1,g*1.8),sx*40*g,sx*-(100*min(1,g*1.7))),1) for n_,sx in(('gateL',-1),('gateR',1))]; bO.set(f if f>0 else None,(0,7,3),1.0,False,False); B_['gold'].set(f,(0,6,4),9,9,(6,1,4),(0,-6,0)); B_['spark'].set(f,(0,6,3),8,8); light((1,.9,.65),(0,y-6.4,2.6),1300); cam_((-3.4+2.4*k,-9.4,1.2),(0,5,3.6),24,7-9*k,.05+hit(f,.45))
@shot('of the sky vault descending','shaft','void',[('whoosh',0),('rumble',.1),('honk',.6)])
def _(u,d,k,t):                                                   # off the edge and down the elevator shaft, all four wheels in the air
    shaft(t,44); r_=24*math.sin(t*1.6); truck((0,3,2+.7*math.sin(t*2.3)),r_,t,-18,.03,(-24+10*math.sin(t*1.9),12*math.sin(t*1.4))); riders(t,(0,3,2.3+.7*math.sin(t*2.3)),r_,1.7,up=1.5,b=.2); light((1,.9,.65),(-1,-3.2,4),700); B_['gold'].set((t*1.4)%.9,(0,2,-4),3,-26,(9,6,2),life=.9); cam_((-1.6+3.0*k,-6.8,L(6.8,2.6,k)),(0,3,3.8),22,L(14,-14,k),.05)
@shot('deeper than the elevator','shaft','void',[('drone',0),('wind',.2),('rumble',.8)])
def _(u,d,k,t):                                                   # tiny falling lights in a huge dark throat
    shaft(t,30); z=L(9,-15,k); r_=30*math.sin(t*1.3); amb('void',.6); truck((0,1.5,z),r_,t,-14,.02,(-20,10*math.sin(t*1.7))); riders(t,(0,1.5,z+.3),r_,1.4,up=1.4); light((1,.86,.55),(0,-1,z+5),900); cam_((1.6-1.2*k,-5.0,17),(0,1.4,L(5,-14,k)),24,L(-20,24,k),.03)
@shot(sg(56),'pit','pit',[('slam',.2),('skid',.3),('smash',.25)])
def _(u,d,k,t):                                                   # slams down and slides sideways to the edge
    f=u-.2; g=max(0,f); q=eo(g/1.0); y=L(-7.6,-1.8,q); ocean(t); r_=L(180,262,q); h=9*max(0,-f)*4+.6*abs(math.sin(min(3.14,g*8)))*(g<.4); truck((0,y,h),r_,t,-14*(1-q),.10*(1-q)+.01,(0,-9*math.sin(3.14*q))); riders(t,(0,y,h),r_,1.6*(1-q)+.2,up=1); B_['spark'].set(f,(1,y+1,.4),7,9); smoke(f-.02,(0,y-1,.3),.8); bO.set(f if f>0 else None,(0,-7,.3),.7,True,False); light((1,.85,.55),(2,y-4,5),600); light((.5,.2,1),(0,10,4),2400,True); cam_((5.4-1.6*k,-13.4,3.6),(0,-1,2.8),25,-7+6*k,.03+hit(f,.4))
@shot('was a terrifying hollow','pit','pit',[('drone',0),('wind',.1),('choir',.3)])
def _(u,d,k,t):                                                   # over their heads and out over the edge
    ocean(t); [put(c,(x,1.2-abs(x)*.12,0),180,.98,aR=(20+20*k,26),aL=(20+20*k,26),lean=-6,head=(-14+10*k,10*math.sin(t*1.6+i)),lR=6*math.sin(t*2+i),lL=-6*math.sin(t*2+i)) for i,(c,x) in enumerate(((noah,-.8),(rina,1.6),(kade,-3.6),(toby,4.2),(maya,6.6)))]; FS((0,34,-4+.8*math.sin(t)),0,4.4,t,head=(20,0)); stream(SWD,t,(-18,14,-2),(0,28,12),.35,.8,8,9); light((.5,.2,1),(0,22,12),9000); cam_((L(-3.4,.6,k),L(-10,-3.4,ss(k)),L(2.6,8.4,ss(k))),(0,24,L(6,8,k)),L(24,21,k),L(-8,3,k),.02)
@shot(sg(57),'pit','pit',[('drone',0),('heart',.4),('heart',1.3)])
def _(u,d,k,t):                                                   # hanging over the ocean, arms open
    ocean(t); FS((0,24,-1+.9*math.sin(t*1.2)),6*math.sin(t*.6),3.9,t,aR=(44,66),aL=(44,66),open_=.35+.1*math.sin(t*4),head=(-8,0),crown=1.2); [show('wave%d'%i,(0,22,-2.2),(90,0,0),3+14*((u*.5+i*.33)%1)) for i in range(3)]; stream(SWD,t,(16,16,-2),(0,20,12),.4,.8,7,8); light((.5,.2,1),(0,14,8),5200); cam_((-3.4+3.8*k,2.0,L(1.6,6.4,k)),(0,24,L(8,10.6,k)),23,6-8*k,.02)
@shot('absorbing thousands of stolen','pit','pit',[('whoosh',0),('whoosh',.6),('whisper',.3),('whoosh',1.2)])
def _(u,d,k,t):                                                   # riding along with the stream of stolen shadows
    ocean(t); FS((0,24,-1),0,3.9,t,aR=(50,66),aL=(50,66),open_=.7,head=(-8,0),crown=1.3); c_=chest(); stream(SWD,t,(-3,-3,2),tuple(c_),.62,.85,4,3); light((.5,.2,1),(0,14,10),4200); light((.45,.3,1),(0,2,6),500,True); cam_((L(4.4,5.6,k),L(-6,3,k*k),L(3.2,8.0,k)),tuple(c_),L(24,26,k),L(-14,10,k),.04)
@shot('into its massive obsidian','pit','pit',[('heart',.1),('crunch',.5),('growl',.8)])
def _(u,d,k,t):                                                   # they vanish into the chest; the plates bite shut
    ocean(t); o_=.55+.45*math.sin(t*5); FS((0,16,-4),0,3.4,t,aR=(40,60),aL=(40,60),open_=max(0,o_),head=(24,8*math.sin(t*2)),crown=1.2); c_=chest(); stream(SWD,t,(-5,2,4),tuple(c_),1.0,.5,3,2,60); light((.5,.2,1),(2,7,9),1500); cam_((1.6-1.8*k,2.4+1.4*k,6.2),(0,16,7.6),29,6-8*k,.03+.03*max(0,o_))
@shot(sg(58),'pit','pit',[('boom',.1),('growl',.2)])
def _(u,d,k,t):                                                   # the head swings round and finds them
    z=ss(u/.6); ocean(t); FS((0,19,-4),L(40,0,z),3.6,t,aR=(40,40),aL=(L(40,96,z),L(40,10,z)),lean=L(0,18,z),head=(L(0,8,z),L(50,0,z))); [put(c,(x,1.4,0),180,.9,aR=(40,30),aL=(40,30),lean=-8,head=(-18,0)) for c,x in((noah,-1.8),(rina,1.8))]; light((.5,.2,1),(0,9,10),3000); cam_((1.6-1.4*k,-6.4,1.6),(0,14,8.4),24,-5+4*k,.05*pulse(t,30))
@shot(sg(59),'pit','pit',[('ping',.1),('ping',.3),('ping',.5),('ping',.7),('drone',0)])
def _(u,d,k,t):                                                   # eyes, eyes, eyes, all sliding to camera
    ocean(t); FS((0,12,-5.4),L(-26,4,ss(u/1.0)),3.1,t,lean=14,head=(12,L(-30,0,ss(u/.8))),aR=(60,-10),aL=(60,-10)); light((.5,.2,1),(2.4,4,9),800); cam_((-1.8+2.2*k,L(1.6,4.6,k),L(5.6,7.8,k)),(0,12,L(5.6,8.2,k)),30,L(12,-6,k),.03)
@shot(sg(60),'pit','pit',[('boom',.1),('whoosh',.4)])
def _(u,d,k,t):                                                   # spreads its claws, laughs down at them
    z=ss(u/.3); o=abs(math.sin(t*8)); ocean(t); FS((0,17,-4),0,3.6,t,aR=(L(30,66,z),L(20,74,z)+8*math.sin(t*4)),aL=(L(30,66,z),L(20,74,z)-8*math.sin(t*4)),lean=6-12*o,head=(-14+12*o,8*math.sin(t*3)),crown=1.2+.5*o); light((.5,.2,1),(0,8,9),3000); cam_((-1.4+1.4*k,-3.6,2.0),(0,15,9.0),25,5-5*k,.05*o)
@shot(sg(61),'pit','pit',[('steps',0),('boom',.1)])
def _(u,d,k,t):                                                   # Noah walks out of the headlights
    o=talk(t); y=-1.4-2.0*k; truck((3.4,4.2-9+1.0,0),172) if False else None; put(noah,(0,y,0),L(-10,4,k),mouth='grit' if o>.35 else '',**walk(t,1.5,26,head=(-10,6*math.sin(t*3)))); [put(c,(x,2.0,0),0,.94,wide=1.15,**idle(t,i)) for i,(c,x) in enumerate(((kade,-3.4),(rina,3.2)))]; ocean(t,-3,30) if False else None; light((1,.85,.55),(2.6,y-3,5.4),320); light((.5,.2,1),(-3,y+4,6),600,True); cam_((.8-.7*k,y-4.6,2.4),(0,y+.4,4.1),28,-4+4*k)
@shot('stepping to the edge','pit','pit',[('thud',.2),('crumble',.3),('glug',1.0)])
def _(u,d,k,t):                                                   # sneaker to the lip; stones drop into the black
    z=ss(u/.4); ocean(t); put(noah,(0,L(1.4,2.5,z),0),180,lR=L(30,0,z),lL=L(-30,0,z),aR=(20,30),aL=(20,30),lean=10,head=(16,0)); f=u-.25; [show(n_,(x+.2*f,4.2+1.2*f,max(-3.4,.2-9*max(0,f)**2)),(300*f,200*f,0),.22) for n_,x in(('crate',-.6),('box' if 'box' in P else 'lantern',.7))] if f>0 else None; FS((0,34,-6),0,4.0,t); light((.5,.2,1),(0,9,2),1500); cam_((4.2-1.4*k,-3.4+.6*k,L(1.6,3.6,k)),(0,L(4,9,k),L(.6,1.6,k)),25,L(-10,4,k))
@shot(sg(62),'pit','pit',[('stamp',.1),('boom',.4)])
def _(u,d,k,t):                                                   # five of them, no powers, fists up
    z=back(u/.2); [put(c,(x,1.2+abs(x)*.35,0),-x*3,1,**(dict(mouth='grit') if c is noah else dict(mouth='flat',op=.7)),**([dict(aR=(98,L(20,-4,z)),aL=(30,30)),dict(aR=(60,40),aL=(112,-14)),dict(aR=(112,-14),aL=(60,40)),dict(aR=(150,20),aL=(60,30)),dict(aR=(80,-26),aL=(80,-26))][i]),lean=10*z,head=(-6,6*math.sin(t*4+i)),lR=14,lL=-14) for i,(c,x) in enumerate(((noah,0),(rina,2.5),(kade,-2.5),(toby,5.0),(maya,-5.0)))]; light((1,.85,.55),(2,-3,6),500); light((.5,.2,1),(0,6,8),1200,True); cam_((.5-.5*k,-7.4+.8*k,1.4),(0,1.4,4.4),26,-4+3*k,hit(u-.1,.1))
@shot(sg(63),'pit','pit',[('steps',0),('whoosh',.2)])
def _(u,d,k,t):                                                   # Kade is already sprinting
    x=L(-6.5,4,k); put(kade,(x,1.6,0),88,1.02,mouth='flat',op=.9,**run(t,lean=24)); put(noah,(.6,3.6,0),-30,aR=(20,30),aL=(90,10),head=(0,-20),lean=-4); light((1,.7,.4),(x,-2,5),420); cam_((x*.5+.4,-6.0,1.8),(x*.6,1.8,3.4),26,6-6*k,.05)
@shot(sg(64),'pit','pit',[('clank','grabbed a discarded'),('ping','lightspear')])
def _(u,d,k,t):                                                   # scoops the spear out of the rubble mid-slide
    f=t-at('grabbed a discarded'); z=ss((f+.05)/.3); q=ss((f-.45)/.35); X=L(-4,.2,ss(u/1.6)); put(kade,(X,1.8,0),L(78,10,q),1.02,mouth='flat',op=.4,**mix(run(t),dict(aR=(L(40,112,q),L(-6,14,q)),aL=(30,40),lean=L(44,-6,q),drop=L(.8,.1,q),lR=L(70,14,q),lL=L(-30,-14,q),head=(L(20,-6,q),0)),ss((u-.8)/.3))); 
    if f<.15: show('wspear0',(1.2,1.2,.35),(0,84,20),.55)
    else: p=hand(kade); show('wspear0',(p.x-1.4*(1-q),p.y,p.z-2.6),(L(0,8,q),L(70,0,q),0),.6)
    B_['crumb'].set(f-.1,(.6,1.0,.4),3,9); light((.8,.92,1),(X+1,-.8,4),300*z+120); cam_((-1.0+1.6*k,-5.0,L(1.4,2.6,k)),(L(-1.2,.2,k),1.8,L(2.4,4.0,k)),27,-6+7*k,.03)
@shot('lit a flare with','pit','pit',[('click',.1),('click',.3),('fire',.45)])
def _(u,d,k,t):                                                   # click, click, fssshh
    f=u-.45; z=ss(f/.2); put(kade,(0,2.0,0),-4,1.02,mouth='grin' if f>0 else 'flat',op=.4*z,aR=(92,-24),aL=(90+6*math.sin(t*9)*(f<0),-22),lean=8,head=(12-10*z,0)); show('flare',(-.38,.0,4.0),(0,16,0),1.0); show('lighter',(.42,-.05,4.0),(0,-10,0),.9); B_['spark'].set((t*3)%.5 if f>0 else -1,(-.25,0,4.7),2.4,6,life=.5); light((1,.28,.10),(-.2,-1.2,5.2),60+520*z*(.75+.25*math.sin(t*33))); amb('pit',.6); cam_((.6-.6*k,-2.8+.4*k,4.0),(0,1.6,4.3),32,3-4*k)
@shot('and hurled it straight','pit','pit',[('whoosh',.25),('honk',.1)])
def _(u,d,k,t):                                                   # javelin throw
    f=u-.35; z=ss((f+.12)/.13); g=max(0,f); ocean(t); put(kade,(-.8,L(-1.0,1.6,ss(u/.4)),0),190,1.02,aR=(L(178,50,z),L(24,-10,z)),aL=(L(100,20,z),20),lean=L(-24,30,z),lR=L(50,-20,z),lL=L(-40,40,z),tw=L(26,-26,z),head=(-10,0)); FS((2,26,-3),0,3.9,t,head=(14,0),aR=(50,50),aL=(50,50)); p=hand(kade); q=min(1,g/.75); a=Vector((p.x,p.y,p.z)) if f<0 else Vector((-.8,2.4,5.4)).lerp(Vector((2,22,.4)),q)+Vector((0,0,4.0*math.sin(3.14*q))); show('wspear0',tuple(a-Vector((0,0,0))),(L(100,150,q),0,-6),.6); light((1,.35,.15),(a.x,a.y-.5,a.z+1),700); cam_((1.8-1.4*k,-6.4+.8*k,3.0),(L(-.4,1.4,q),L(4,20,q),L(4.6,5.0,q)),25,-6+7*k,.03)
@shot('straight at the monsters','pit','pit',[('whoosh',0),('clang','foot'),('zap','foot')])
def _(u,d,k,t):                                                   # flies with the spear, thunk
    f=t-at('monsters foot')-.45; q=min(1,ss(u/max(.2,(at('monsters foot')+.45-sg(64)) - (at('straight at the monsters')-sg(64))))); ocean(t); FS((0,20,-1),0,3.8,t,head=(26,0),aR=(40,50),aL=(40,50),lean=6+10*ss(f/.2)); a=Vector((-3,2,5)).lerp(Vector((.4,16.2,1.2)),q); show('wspear0',tuple(a),(L(110,140,q),0,-10+300*t*(f<0)*0),.62); bO.set(f if f>0 else None,(.4,15.8,1.2),.5,False,False); B_['spark'].set((t*2)%.6 if f>0 else -1,(.4,15.6,1.4),3,8,life=.6); light((1,.35,.15),(a.x,a.y-1,a.z+.8),900); cam_((a.x*.6-1.6,a.y-6.4,a.z+1.4),(L(-1,.2,q),18,L(4,3.2,q)),26,8-10*q,.04+hit(f,.12))
@shot(sg(65),'pit','pit',[('honk',.1),('honk',.7)])
def _(u,d,k,t):                                                   # cupped hands, then a rude jab
    j=t>sg(66); z=back((t-sg(66))/.2) if j else back(u/.15); put(kade,(0,2.2,0),6*math.sin(t*4),1.03,wide=1.1,mouth='flat',op=.95*talk(t,26),aR=(L(60,120,z),-26) if not j else (98+14*math.sin(t*16),-4),aL=(L(60,120,z),-26) if not j else (30,60),lean=16+6*math.sin(t*12),head=(-14,10*math.sin(t*6))); put(maya,(-3.4,4.4,0),26,.98,wide=1.35,aR=(150,-30),aL=(20,20),head=(0,-10)); light((1,.4,.18),(1.8,-1.4,5.4),360); cam_((-.7+1.0*k,-3.4+.3*k,3.3),(0,2.2,4.3),30,-6+7*k)
@shot(sg(67),'pit','pit',[('clank',.2),('whoosh','flashgrenades')])
def _(u,d,k,t):                                                   # Toby heaves a whole crate; Maya yanks the cord
    f=t-at('flashgrenades')-.1; z=ss((f+.12)/.14); g=max(0,f); lift_=ss(u/.6); put(toby,(.2,1.8,0),L(20,170,ss(u/.5)),.98,aR=(L(L(40,158,lift_),70,z),6),aL=(L(L(40,158,lift_),70,z),6),lean=L(L(30,-18,lift_),30,z),drop=.4*(1-lift_),lR=20,lL=-20,head=(-10,0)); p=(hand(toby)+hand(toby,True))/2; C_=Vector((p.x,p.y+.2,p.z+.5)) if f<0 else Vector((.2,3,6.4))+Vector((0,15*g,6*g-5*g*g)); show('crate',tuple(C_),(-260*g,80*g,0),.72); put(maya,(3.0,2.2,0),150,.98,aL=(110-60*z,L(-20,60,z)),aR=(20,20),lean=10,tw=20*z); B_['spark'].set((t*3)%.5,tuple(C_+Vector((0,0,.9))),2,6,life=.5); ocean(t); FS((0,30,-4),0,4.0,t,head=(14,0),aR=(60,50),aL=(60,50)); light((1,.7,.35),(1.6,-1.6,6),420); light((.5,.2,1),(0,18,10),4000,True); cam_((-2.2+1.8*k,-6.0+.4*k,2.4),(.4,5,L(4.2,6.4,k)),25,6-7*k,.03)
@shot(sg(68),'pit','pit',[('honk',.1),('whoosh',.3)])
def _(u,d,k,t):                                                   # crate sails into its face
    q=min(1,u/1.0); ocean(t); FS((0,17,-5),0,3.4,t,head=(16-20*q,0),aR=(L(30,110,q),L(30,-6,q)),aL=(30,40),lean=10); show('crate',(L(-4,.2,q),L(-1,12.6,q),L(5,11.6,q)+2.6*math.sin(3.14*q)),(500*q,300*q,0),.8); B_['spark'].set((t*3)%.5,(L(-4,.2,q),L(-1,12.6,q),L(5.6,12.2,q)+2.6*math.sin(3.14*q)),2,6,life=.5); put(toby,(-2.6,-.6,0),196,.95,aR=(150,10),aL=(150,10),head=(-16,0),drop=-.4*abs(math.sin(t*9))); light((.5,.2,1),(0,8,11),2200); cam_((1.6-1.4*k,-6.6+.8*k,3.2),(0,13,L(7,9.8,q)),25,-5+5*k,.03)
@shot(sg(69),'pit','pit',[('boom',.05),('smash',.1),('ping',.9),('hush',1.2)])
def _(u,d,k,t):                                                   # white. then shapes come back
    q=math.exp(-max(0,u-.15)*1.7); ocean(t); amb('pit',1+7*q); FS((0,19,-4),0,3.6,t,aR=(L(120,150,k),-12),aL=(L(120,150,k),-12),lean=-18,head=(-20,16*math.sin(t*11)),crown=.5); [bW,bO][0].set(u-.02 if u>.02 else None,(0,13,10),3.4,False); bO.set(u-.12 if u>.12 else None,(2,13,8),2.0,False,False); light((1,1,1),(0,6,11),26000*q+500); light((1,1,.95),(0,-3,8),5000*q,True); [put(c,(x,1.4,0),180,.92,aR=(130,-34),aL=(130,-34),lean=14*q-10,head=(14,0),lR=26,lL=-20) for c,x in((noah,-3.2),(rina,-1.1),(toby,1.1),(kade,3.2))]; cam_((-1.6+1.6*k,-7.4+.6*k,2.0),(0,13,7.4),24,5-4*k,.5*hit(u,1,2.2)+.02)
@shot(sg(70),'pit','pit',[('roar',.1),('crack',1.4),('crack',1.9),('smash','cracking')])
def _(u,d,k,t):                                                   # roars; light splits the armour
    f=t-at('its obsidian armor')-.5; z=ss(f/1.0); j=.12*math.sin(t*34); ocean(t); FS((j,16,-4),6*math.sin(t*5),3.5,t,aR=(60+20*math.sin(t*9),70),aL=(60-20*math.sin(t*9),70),lean=-16+4*math.sin(t*11),head=(-24,16*math.sin(t*8)),crack=1.5*z,crown=1.6); B_['shardb'].set((t*1.3)%.9 if f>0 else -1,(0,12,8),6,10,(4,1,3),life=.9); light((.7,.5,1),(0,8,9),2200+1800*z); cam_((1.6-1.6*k,-4.0+3.4*ss(k),2.6+2*k),(0,15,8.2),26,-7+7*k,.10+.06*z)
@shot(sg(71),'pit','pit',[('crack',.1),('shimmer',.3)])
def _(u,d,k,t):                                                   # push into the crack
    ocean(t); z=ss(k); FS((0,14,-4),0,3.4,t,aR=(70,60),aL=(70,60),open_=.15+.5*z,crack=1.6,head=(-10,8*math.sin(t*6)),lean=-6+3*math.sin(t*14)); c_=chest(); swarm(SWD,lambda i,a,b:((c_.x+(a-.5)*2.6,c_.y+.25-.35*pulse(t*1.6+i,5),c_.z+(b-.5)*2.6+.3),.26,(0,30*math.sin(t*6+i),20*math.sin(t*5+i))) if z>.25 else None,34); light((.8,.8,1),(c_.x,c_.y-4,c_.z+1),260); cam_((1.2-1.2*k,L(2.6,7.6,z),L(5.6,7.4,z)),tuple(c_),L(27,36,z),6-7*k,.04)
@shot('i saw them thousands','void','void',[('whisper',.1),('thud',.5),('thud',.9),('thud',1.3)])
def _(u,d,k,t):                                                   # inside: hands beating on black glass
    swarm(SWD,lambda i,a,b:(((a-.5)*17,5+9*b,.8+((a*7+b*3)%1)*9),1.25,(8*math.sin(t*5+i),8*math.sin(t*4+i*2),24*math.sin(t*2+i)))); BS(msh,(-2.2,2.4,.0),24,1.1,aR=(120+16*math.sin(t*15),-6),aL=(120-16*math.sin(t*15),-6),lean=16,head=(-6,10*math.sin(t*6))); BS(tsh,(2.0,2.0,0),-20,1.1,aR=(120-16*math.sin(t*13),-6),aL=(120+16*math.sin(t*13),-6),lean=16,head=(-6,10*math.sin(t*5))); BS(esh,(0,4.4,.4),0,1.15,aR=(130+14*math.sin(t*11),-6),aL=(130-14*math.sin(t*11),-6),lean=12); shade.put(1,(-.2,8.4,.6),0,1.5,7*pulse(t,5),.6,t,aR=(140,40),aL=(140,40)); light((.6,.65,1),(0,-1.6,6),900); light((.4,.12,1),(0,9,9),1600,True); cam_((-1.8+2.0*k,-5.2+.8*k,3.4),(0,4,4.6),26,-7+9*k,.05*pulse(t,15))
@shot('struggling to break free','void','void',[('growl',.1),('stamp',.3),('stamp',.7)])
def _(u,d,k,t):                                                   # his own shadow heaving at violet chains
    a=abs(math.sin(t*6)); shade.put(1,(0,4.6-.6*a,0),0,1.6,9+4*a,.9,t,aR=(50+50*a,70),aL=(100-50*a,70),lean=16+14*a,head=(4,16*math.sin(t*6)),lR=30*a,lL=-30*a); H,K_=hand(shade),hand(shade,True); chains('chL',(-8,9,10),tuple(H),.05); chains('chR',(8,9,10),tuple(K_),.05); swarm(SWD,lambda i,a_,b:(((a_-.5)*18,9+7*b,.8+((a_*7+b*3)%1)*8),1.2,(10*math.sin(t*6+i),0,24*math.sin(t*3+i))),50); light((.6,.65,1),(1.8,0,6),1900); light((.4,.12,1),(0,9,8),1500,True); cam_((1.2-1.4*k,-3.6+.5*k,2.4),(0,4.4,5.4),27,6-7*k,.05*a)
@shot(sg(72),'pit','pit',[('boom',.1),('stamp',.2),('thud','grabbing')])
def _(u,d,k,t):                                                   # Rina grabs his arm
    f=t-sg(73)-.35; z=ss((f+.1)/.15); put(rina,(1.5,2.4,0),L(150,-50,ss(u/.3)) if u<.3 else L(-24,-54,z),1,wide=1.35,mouth='flat',op=.9*talk(t,24),aR=(L(150,92,z),L(10,2,z)),aL=(30,40),lean=12,head=(-6,L(0,8,z))); put(noah,(-1.3,2.4,0),L(180,46,z) if z<1 else 46,mouth='grit',aL=(L(20,60,z),L(20,14,z)),aR=(30,30),lean=-6*hit(f,1,5)+4,head=(-4,-8)); light((1,.8,.55),(0,-1.6,6),420); light((.6,.3,1),(0,7,7),1300,True); cam_((-1.0+1.0*k,-4.4+.4*k,3.3),(.1,2.6,4.1),29,-5+5*k,.03+.10*hit(f,1,7))
@shot(sg(74),'pit','pit',[('heart',.3),('heart',1.1),('shimmer','connection')])
def _(u,d,k,t):                                                   # she makes him look at her: palm to her chest, then his
    q=ss((t-at('we use our connection'))/.35); put(rina,(1.4,2.4,0),-50,1,wide=1.2,mouth='flat',op=.7*talk(t),aR=(L(90,94,q),L(-20,4,q)),aL=(L(40,76,1-q),L(20,-40,1-q)),lean=10,head=(-4,6+4*math.sin(t*3))); put(noah,(-1.4,2.4,0),50,mouth='',aL=(20,16),aR=(20,16),lean=2,head=(-2+6*q,-8+4*math.sin(t*2))); [show('wave%d'%i,(0,2.3,4.0),(0,0,0),  .1+1.1*((u*.8+i*.33)%1)*q+.001) for i in range(3)] if q>.05 else None; light((1,.82,.55),(.2,-1.4,5.6),340+240*q); light((.6,.3,1),(0,7,7),1100,True); cam_((1.0-1.2*k,-3.8+.4*k,3.6),(0,2.6,4.2),30,4-5*k)

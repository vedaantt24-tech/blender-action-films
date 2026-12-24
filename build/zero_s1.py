@shot(0,'lower','neon',[('rain',0),('steps',.2),('ping',.9)])
def _(u,d,k,t):                                                   # neon street, everyone glancing at a wrist
    rain(t); wet(t); npc([(stu[1],-2.7,4-1.0*u,8,'38:11:0%d'%(9-int(t)%10)),(stu[2],2.5,5.6-1.0*u,-8,'41:20:1%d'%(9-int(t)%10)),(stu[3],-.2,9-1.0*u,0,'27:03:5%d'%(9-int(t)%10))],t); cam_((-2.0+2.2*k,-7.0+1.0*k,L(5.4,2.6,k)),(0,8,L(6.4,4.6,k)),24,7-9*k)
@shot('the second you turn','street','innight',[('shimmer',.2),('clang','locks'),('zap','locks')])
def _(u,d,k,t):                                                   # sixteen candles, then the ring drops onto a wrist
    f=t-at('locks onto'); z=ss((f+.6)/.55); WB.discard('s4'); f>0 and WB.add('s4'); put(stu[4],(0,2.6,0),0,1,wide=1.2,mouth='grin' if f<0 else 'flat',op=.6,aL=(L(40,96,ss(u/.6)),-16),aR=(20,30),head=(14*z,8*math.sin(t*4)),lean=4); p=hand(stu[4],True,-1.24); show('crate',(-2.4,2.0,0),(0,0,0),1.3); show('cake',(-2.4,2.0,2.9)); 
    if f<.02: show('wave0',(p.x,p.y-2.2*(1-z),p.z),(90,0,0),L(3.2,.66,z)); show('wave1',(p.x,p.y-1.4*(1-z),p.z),(90,20*(1-z),0),L(2.4,.66,z))
    bW.set(f if f>0 else None,(p.x,p.y-.2,p.z),.35,False,False); light((.1,.6,1),(p.x,p.y-1.4,p.z+.6),200+900*hit(f,1,3)); cam_((-1.2+1.6*k,-4.6+.6*k,3.6),(-.1,2,4.0),28,-5+5*k,hit(f,.1))
@shot('onto your wrist and','lower','neon',[('zap',.1),('tick',.6),('tick',1.1)])
def _(u,d,k,t):                                                   # it counts
    rain(t,(0,9,0),18,8); s_=int((62*3600-u*3600*0)); put(stu[4],(.2,3.0,0),-6,1,wide=1.15,mouth='flat',op=.3,aL=(100,-20),aR=(L(20,84,ss(u/.6)),-22),head=(14,6*math.sin(t*3)),lean=6); p=hand(stu[4],True); HOLO('62:14:%02d'%(59-int(u*3)%60),'c',(p.x-.4,p.y-.5,p.z+1.25),.62*back(min(1,u/.3))+.01); put(stu[1],(-3.4,5.6,0),26,.96,aL=(90,-14),head=(10,-10)); light((.1,.6,1),(.6,.4,5),260); cam_((1.0-1.2*k,-3.8+.5*k,3.7),(.1,2.4,4.4),29,4-5*k)
@shot(sg(1),'bed','innight',[('riser',0),('tick',.3),('tick',.6),('zap',.9)])
def _(u,d,k,t):                                                   # his own clock, falling through the floor
    n=max(0,72*(1-ss(u/1.6))); put(noah,(.6,2.4,0),6*math.sin(t*5),1,mouth='grit',aL=(96+4*math.sin(t*22),-18),aR=(70,-30),head=(12,-6),lean=6); ZCK('%02d:%02d:%02d'%(int(n),int(n*60)%60,int(n*3600)%60),'c',.52,1.3,-1.4); ZAP(t,.7,3,160); cam_((-.9+1.0*k,-4.0+.7*k,3.6),(.3,2.2,4.4),29,-5+6*k,.05*k)
@shot('every alarm in the','vista','alarm',[('siren',0),('siren',.6),('boom',.2)])
def _(u,d,k,t):                                                   # the skyline goes red
    rain(t,(0,14,0),34,20,24); [BEAM(i,(x+3*math.sin(t*1.7+i),26,-6),(x*1.8+14*math.sin(t*1.3+i*2),60,50),7) for i,x in((0,-12),(1,12))]; DRONE(0,(-5+6*k,12,8),t); DRONE(1,(6-4*k,16,11),t); DRONE(2,(0,22,14),t); light((1,.05,.03),(0,12,12),6000*pulse(t,9)); cam_((-1.6+3*k,-6,4.0),(0,30,8),24,-6+9*k,.03)
@shot('screaming my name and','over','alarm',[('siren',.1),('buzz',.2)])
def _(u,d,k,t):                                                   # his face on every drone
    rain(t); show('zfile',(0,7,7.4+.2*math.sin(t*3)),(0,8*math.sin(t*2),6*math.sin(t*1.4)),1.5); DRONE(0,(-4.4,7,8.4),t,-20); DRONE(1,(4.4,7,8.0),t,20); put(noah,(-2.5,1.2,0),172,mouth='',aR=(100,40),aL=(100,40),lean=-10,head=(-14,0)); light((1,.05,.03),(0,3,8),900*pulse(t,11)); cam_((1.4-1.6*k,-6.6,2.0),(0,6,6.0),25,5-6*k,.03)
@shot('the richest girl alive','bed','innight',[('glass',.25),('smash',.25),('whoosh',.1)])
def _(u,d,k,t):                                                   # Lyra comes in through the window
    f=u-.25; z=ss(f/.7); put(lyra,(1.6,L(9,2.6,z),L(2.6,0,z)+1.2*math.sin(3.14*min(1,z))),-4,1,mouth='flat',op=.5,aR=(L(150,40,z),L(30,40,z)),aL=(L(150,40,z),L(30,40,z)),lR=L(80,30,z),lL=L(-20,-30,z),lean=L(30,14,z),head=(-8,0),drop=.4*z); B_['glz'].set(f,(1.8,7.0,5),7,9,(4,.4,4),(0,-7,0)); put(noah,(-3.0,2.0,0),L(20,70,ss(f/.2)),1,mouth='grit',aR=(110,-20),aL=(110,-20),lean=-14,lR=20,lL=-14); LCK(t,sc=.36) if z>.6 else None; light((1,.66,.2),(1.6,4,6),900*ss(f/.1)); cam_((-1.0+1.2*k,-5.2+.4*k,2.8),(.2,3.6,4.0),27,-6+7*k,hit(f,.2))
@shot('to tell me that','bed','innight',[('heart',.3),('shimmer',.8)])
def _(u,d,k,t):                                                   # finger to his chest: she's the reason
    z=ss(u/.3); put(lyra,(1.35,2.4,0),-46,1,wide=1.05,mouth='flat',op=.7*talk(t),aR=(L(20,88,z)+4*math.sin(t*11),L(10,6,z)),aL=(70,20),lean=12,head=(-4,6)); put(noah,(-1.35,2.4,0),46,mouth='',aL=(80,-20),aR=(20,20),lean=-6,head=(0,-6+4*math.sin(t*3))); ZCK('00:00:00','c',.36,1.0); light((1,.7,.3),(.4,-.6,6),300); cam_((-.9+1.2*k,-3.9+.4*k,3.6),(0,2.6,4.3),30,-3+4*k)
@shot(sg(2),'lower','neon',[('spin',0),('ping',.35)])
def _(u,d,k,t):                                                   # name card
    rain(t,(0,8,0),18,10); WB.discard('zx'); z=back(u/.25); put(noah,(0,2.0,0),8,aR=(L(20,74,z),L(6,-52,z)),aL=(20,40),head=(-6,-8+8*math.sin(t*8)),lean=-5,tw=-8); light((1,.08,.5),(2.4,1,6),420); light((.05,.6,1),(-2.4,1,5),420,True); cam_((.8-.6*k,-4.6+.5*k,2.8),(0,2,4.0),29,-4)
@shot(sg(3),'lower','neon',[('steps',0),('rain',0)])
def _(u,d,k,t):                                                   # head down through the crowd
    rain(t); wet(t); WB.discard('zx'); y=6-1.8*u; put(noah,(0,y,0),0,**walk(t,1.6,28,head=(20,0),aR=(30,-14),aL=(30,-14),lean=8)); [put(c,(x,y0+1.2*u,0),180,.98,**walk(t+i*.3,1.4,24)) for i,(c,x,y0) in enumerate(((stu[1],-2.4,0),(stu[2],2.6,2),(stu[3],-3.6,6)))]; cam_((1.6-1.4*k,y-7.2,1.8),(0,y,4.0),25,-4+4*k,.02)
@shot('wore a black hoodie','void','void',[('whoosh',.1),('fire',.2)])
def _(u,d,k,t):                                                   # turntable: white flames on black
    WB.discard('zx'); put(noah,(0,3,0),-150+190*ss(u/1.3),aR=(30+20*math.sin(t*3),40),aL=(30+20*math.sin(t*3),40),head=(0,0),lean=-2); light((.7,.8,1),(-2,0,6),600); light((1,.1,.5),(2.6,1,4),300,True); cam_((-1.0+1.4*k,-3.2,L(1.8,4.0,k)),(0,3,L(2.4,4.0,k)),29,-7+8*k)
@shot('pulled my cap backwards','lower','neon',[('swish',.2)])
def _(u,d,k,t):                                                   # tug
    rain(t,(0,8,0),18,8); WB.discard('zx'); z=ss((u-.1)/.25); put(noah,(0,2.2,0),L(30,-6,k),aR=(L(40,152,z),L(10,-16,z)+6*math.sin(t*9)),aL=(16,18),head=(L(10,-4,z),6*math.sin(t*3)),lean=-3); light((.05,.6,1),(-2,-.4,6),360); cam_((.8-.9*k,-2.8+.3*k,4.0),(0,2.2,4.7),31,3)
@shot('and stayed out of','lower','neon',[('buzz',.1),('whoosh',.7)])
def _(u,d,k,t):                                                   # drone light sweeps the alley; he flattens to the wall
    rain(t); WB.discard('zx'); x=L(-6,6,k); DRONE(0,(x*.6,7,10),t,0,20); BEAM(2,(x*.6,7,9.6),(x,4,0),1.8); z=ss((u-.2)/.25); put(noah,(L(-1.6,-4.6,z),3.6,0),L(0,70,z),aR=(L(20,10,z),L(20,70,z)),aL=(L(20,10,z),L(20,40,z)),lean=L(6,-8,z),head=(0,-30*z)); light((.85,.92,1),(x,3,3),500); cam_((1.6-1.6*k,-6.6,2.4),(-1.2,4,4.4),25,-5+5*k)
@shot(sg(4),'lower','neon',[('drone',0),('steps',.3)])
def _(u,d,k,t):                                                   # Lower Sector, wide
    rain(t); wet(t); npc([(stu[0],-3.2,6,14,None),(stu[1],2.8,7.6,-10,None),(stu[4],.2,12,0,None)],t); z=ss(k); cam_((-3.4+3.0*k,-6.5+2.0*k,L(1.2,6.4,z)),(0,16,L(12,6,z)),22,L(-12,2,k))
@shot('where most people got','lower','neon',[('ping',.7),('laugh',1.0)])
def _(u,d,k,t):                                                   # forty years: jackpot
    rain(t,(0,9,0),18,8); z=ss((t-at('forty years'))/.15+.6); put(stu[1],(-.8,2.8,0),10,1,mouth='grin',op=.8*z,aL=(100,-18),aR=(L(20,160,z),12),drop=-.4*abs(math.sin(t*9))*z,head=(-6,6*math.sin(t*4))); p=hand(stu[1],True); HOLO('40:00:00','c',(p.x,p.y-.5,p.z+1.2),.55*z+.01); put(stu[2],(2.4,4.0,0),-30,.98,mouth='grin',op=.4,aR=(120,0),aL=(20,20)); light((.1,.6,1),(0,.4,6),260); cam_((-1.2+1.2*k,-4.6+.4*k,3.2),(.1,3,4.3),28,-4+4*k)
@shot(sg(5),'lower','neon',[('ping',.35)])
def _(u,d,k,t):                                                   # twenty
    rain(t,(0,9,0),18,8); put(stu[2],(0,2.6,0),-8,1,mouth='flat',op=.2,aL=(96,-18),aR=(20,20),head=(12,4),lean=6); p=hand(stu[2],True); HOLO('20:00:00','c',(p.x-.3,p.y-.5,p.z+1.2),.55*back(min(1,u/.2))+.01); cam_((.8-.5*k,-3.6,3.6),(.1,2.4,4.4),30,3)
@shot(sg(6),'lower','neon',[('ping',.35),('hush',.6)])
def _(u,d,k,t):                                                   # ten: a kid pulls his sleeve over it
    rain(t,(0,9,0),18,8); put(stu[3],(0,2.6,0),10,.86,wide=1.25,mouth='flat',op=.2,aL=(92,-20),aR=(L(20,86,ss((u-.4)/.3)),L(20,-28,ss((u-.4)/.3))),head=(14,-6),lean=8); p=hand(stu[3],True); HOLO('10:00:00','c',(p.x-.9,p.y-.5,p.z+1.1),.52*back(min(1,u/.2))+.01); cam_((-.8+.5*k,-3.4,3.2),(0,2.4,3.9),30,-3)
@shot(sg(7),'lower','neon',[('steps',.1),('tick',.5),('tick',1.0)])
def _(u,d,k,t):                                                   # whole row, nobody over fifty
    rain(t); L_=((stu[0],-4.2,4.4,24,'31:00:00'),(stu[1],-2.0,3.4,10,'40:00:00'),(stu[4],.2,4.4,0,'12:00:00'),(stu[2],2.2,3.4,-10,'20:00:00')); npc(L_,t); cam_((-3.4+6.2*k,-5.6,3.4),(L(-1.6,1.8,k),4,4.5),27,-3+6*k)
@shot(sg(8),'upper','heaven',[('choir',0),('shimmer',.4)])
def _(u,d,k,t):                                                   # above the clouds
    show('clouds'); skyclock('sky0',(-15,58,28),t); skyclock('sky1',(17,48,22),t,1,-15); cam_((-4+5*k,-10+3*k,L(3.0,8.0,k)),(1,40,L(14,16,k)),22,5-6*k)
@shot(sg(9),'bridge','heaven',[('clang',.3),('ping',.5),('ping',.7)])
def _(u,d,k,t):                                                   # buying hours: tokens poured into a wrist
    show('clouds',(0,0,-5)); ELITE([(claire,-1.7,3.0,30,'7%d:00:00'%min(9,2+int(u*7)))],t); put(vale,(1.8,3.0,0),-34,1,mouth='grin',op=.3,aR=(96,6),aL=(96,6),head=(0,8)); [show('tkn%d'%i,(L(1.2,-.9,q),2.0,4.0+1.6*math.sin(3.14*q)),(0,300*q,0),.8) for i in range(6) for q in [(u*1.3+i/6)%1]]; cam_((1.2-1.4*k,-4.6+.4*k,3.4),(0,2.8,4.3),28,3-4*k)
@shot(sg(10),'bridge','heaven',[('clang',.2),('swish',.5),('clang',.8)])
def _(u,d,k,t):                                                   # flicking years across a table
    show('clouds',(0,0,-5)); show('crate',(0,2.4,0),(0,0,0),1.35); q=(u*1.6)%1; s_=1 if int(u*1.6)%2 else -1; show('tkn0',(L(-1.8,1.8,q)*s_,2.0,3.2+1.0*math.sin(3.14*q)),(0,720*q,0),1.0); [show('tkn%d'%(i+1),(-1.2+.4*(i%3)+1.6*(i>2),2.2,2.95+.12*(i%3)),(90,0,0),.9) for i in range(6)]; put(eg[0] if False else claire,(-2.4,4.0,0),24,1,op=.4,aL=(L(40,90,q),-6),aR=(60,20),lean=10); put(vale,(2.4,4.0,0),-24,1,mouth='grin',op=.5,aR=(L(90,40,q),-6),aL=(60,20),lean=10); cam_((-1.0+1.0*k,-4.8,4.0),(0,2.8,3.9),28,-4+4*k)
@shot(sg(11),'upper','heaven',[('choir',.1),('riser',0)])
def _(u,d,k,t):                                                   # climb the white tower
    show('clouds'); skyclock('sky0',(-15,58,46),t); z=ss(k); cam_((4-3*k,8,L(4,50,z)),(2,60,L(16,58,z)),23,L(-6,6,k))
@shot('families with glowing golden','bridge','heaven',[('shimmer',.1),('laugh',.6),('ping',1.2)])
def _(u,d,k,t):                                                   # the family portrait
    show('clouds',(0,0,-5)); ELITE([(claire,-2.6,3.8,16,'92:00:00'),(vale,2.6,3.8,-16,'95:00:00')],t); put(fath,(0,4.6,0),0,1.12,mouth='flat',op=.1,aL=(94,-14),aR=(20,30),head=(-8,4*math.sin(t*2))); p=hand(fath,True); HOLO('97:00:00','g',(p.x-.3,p.y-.4,p.z+1.3),.46); light((1,.75,.35),(0,0,8),500); cam_((-1.6+1.8*k,-5.8+.6*k,2.4),(0,4,4.8),27,-3+3*k)
@shot(sg(12),'lower','neon',[('steps',.1)])
def _(u,d,k,t):                                                   # shrugs at a neon ad, walks on
    rain(t); WB.discard('zx'); z=ss((u-.3)/.25)*(1-ss((u-1.1)/.3)); put(noah,(L(-1.4,.6,k),3-.6*k,0),L(40,10,k),aR=(L(16,50,z),L(16,52,z)),aL=(L(16,50,z),L(16,52,z)),head=(-6*z,10*math.sin(t*4)),lean=-4*z); HOLO('99:99:99','g',(-2.6,5.4,6.4),1.0); light((1,.6,.2),(-2,3,6),360); cam_((1.2-1.2*k,-5.0+.4*k,3.0),(-.2,3,4.3),28,-3+3*k)
@shot(sg(13),'edge','neon',[('shimmer',.4)])
def _(u,d,k,t):                                                   # holds a make-believe clock over a bare wrist
    rain(t,(0,9,-2),30,8); WB.discard('zx'); put(noah,(0,2.4,0),0,mouth='',aL=(98,-18),aR=(L(30,94,ss(u/.4)),-26),head=(12,-4),lean=6); p=WR(-1.7); HOLO('50:00:00','c',(p.x-1.0,p.y-.5,p.z+1.2+.1*math.sin(t*4)),.5*back(min(1,max(0,(u-.35)/.25)))+.01); cam_((-.7+.8*k,-3.4+.3*k,3.8),(.1,2,4.3),30,-3+3*k)
@shot(sg(14),'class','in',[('tick',.2),('stamp',.6)])
def _(u,d,k,t):                                                   # school: hand shoots up
    WB.clear(); z=back(u/.3); put(noah,(0,2.6,0),0,aR=(L(40,176,z),6),aL=(66,-14),lean=6-10*z,head=(-6*z,0),drop=-.2*z); [put(stu[i],(x,4.8,0),0,.94,aR=(66,-14),aL=(66,-14),head=(14+6*math.sin(t*4+i),6*math.sin(t*2+i)),lean=12) for i,x in((1,-3),(2,3))]; show('crate',(0,1.0,0),(0,0,0),1.35); cam_((.9-.9*k,-4.6+.3*k,3.2),(0,2.6,4.1),28,3-3*k)
@shot('buy my own place','door','day',[('door',.3),('clank',.1)])
def _(u,d,k,t):                                                   # opens his own front door
    WB.clear(); z=ss((u-.2)/.5); show('doorp',(-2.1,3,0),(0,0,-95*z),1); put(noah,(.2,5.4-1.2*z,0),0,aR=(L(80,30,z),L(0,60,z)),aL=(L(20,30,z),L(20,60,z)),lean=-4*z,head=(-6,20*math.sin(t*4))); light((1,.85,.6),(1,2,7),500); cam_((1.4-1.4*k,-5.2+.5*k,3.0),(0,4,4.2),27,4-4*k)
@shot('and maybe watch the','vista','dusk2',[('birds',.1),('choir',.2)])
def _(u,d,k,t):                                                   # sunrise from the top of the bridge
    WB.clear(); show('stars',(0,0,-40)) if False else None; put(noah,(-.6,1.5,-1.5),180,lR=40+10*math.sin(t*3),lL=40-10*math.sin(t*3),aR=(-26,30),aL=(-26,30),lean=-12,head=(-6,6*math.sin(t*1.6))); light((1,.7,.35),(4,20,10),5200); cam_((2.6-2.4*k,-6.0+.5*k,L(1.6,3.6,k)),(0,24,L(6,4.4,k)),24,-3+3*k)
@shot('without getting chased off','over','dusk2',[('steps',0),('buzz',.2),('siren',.4)])
def _(u,d,k,t):                                                   # drones shoo him along
    WB.clear(); y=16-6.5*u; put(noah,(.6*math.sin(t*2),y,0),0,mouth='grit',**run(t,head=(0,40*math.sin(t*3)))); DRONE(0,(-2.4+math.sin(t*2),y+6,7),t,0,24); DRONE(1,(2.6+math.sin(t*2.4),y+8,8.4),t,0,24); BEAM(0,(-2.4+math.sin(t*2),y+6,6.6),(.6*math.sin(t*2),y,0),1.6); cam_((-1.6+2.0*k,y-7.4,1.6),(0,y+2,4.6),25,-6+8*k,.05)
@shot(sg(15),'over','neon',[('tick',.1),('tick',.6),('tick',1.1),('rain',0)])
def _(u,d,k,t):                                                   # 11:55 PM hangs over the empty bridge
    rain(t); wet(t); lamps(); HOLO('11:55 PM','c',(0,9,8.2),1.25*back(min(1,u/.3))+.01); WB.discard('zx'); put(noah,(L(3.4,2.4,k),L(4,6,k),0),200,**walk(t,1.4,24)); cam_((-2.2+2.0*k,-7,L(6,2.4,ss(k))),(0,10,6.0),24,6-7*k)
@shot('i sat on the','edge','neon',[('rain',0),('steps',.1)])
def _(u,d,k,t):                                                   # sits, legs over the drop
    rain(t,(0,1,-4),24,14); WB.discard('zx'); z=ss(u/.5); put(noah,(0,1.0,L(0,-1.55,z)),0,lR=L(0,56,z)+8*math.sin(t*3)*z,lL=L(0,56,z)-8*math.sin(t*3)*z,aR=(L(20,-30,z),30),aL=(L(20,-30,z),30),lean=L(20,-4,z),head=(14*z,8*math.sin(t*1.6))); light((.05,.55,1),(-2.6,-1.6,1.6),300); light((1,.1,.5),(3,-1,4),240,True); cam_((2.2-2.0*k,-6.6+.5*k,.8),(0,1.4,2.4),26,-6+6*k)
@shot('staring at the rainsoaked','vista','neon',[('rain',0),('thunder',.6)])
def _(u,d,k,t):                                                   # what he sees
    rain(t,(0,10,-4),34,20,22); WB.discard('zx'); put(noah,(-.4,1.5,-1.5),180,lR=50+8*math.sin(t*3),lL=50-8*math.sin(t*3),aR=(-26,30),aL=(-26,30),lean=-6,head=(6,6*math.sin(t*1.5))); amb('neon',1+1.4*hit(u-.6,1,5)); cam_((2.4-2.6*k,-5.6+1.2*k,L(3.6,2.6,k)),(0,26,L(3.0,6.4,k)),23,4-5*k)
@shot(sg(16),'edge','neon',[('buzz',.1)])
def _(u,d,k,t):                                                   # buzz: whole arm shakes
    rain(t,(0,7,-2),24,8); WB.discard('zx'); a=5*math.sin(t*60); put(noah,(0,1.0,-1.55),0,lR=56,lL=52,aL=(92+a,-16),aR=(L(-30,84,ss(u/.4)),L(30,-26,ss(u/.4))),head=(16,-4),lean=4); p=WR(); [show('wave%d'%i,tuple(p),(90,0,0),.5+1.4*((u*2+i*.5)%1)) for i in range(2)]; light((.05,.6,1),(p.x,p.y-1,p.z),300*pulse(t,30)); cam_((-.8+.8*k,-3.4+.3*k,2.6),(.1,.8,2.7),30,-4+4*k,.03)
@shot(sg(17),'void','void',[('shimmer',.1),('riser',.3)])
def _(u,d,k,t):                                                   # threads of light coil round the arm
    WB.discard('zx'); z=ss(u/2.2); put(noah,(-1.0,3.0,0),20,aL=(94,-6),aR=(20,20),head=(12,-8+4*math.sin(t*2)),lean=5); m=noah.armL.matrix_world if False else None; p=[hand(noah,True,-2.0+.16*j) for j in range(9)]
    for j in range(8):
        a=t*5+j*1.1; n=min(1,max(0,z*9-j)); r_=1.15-.42*z; o=Vector((math.cos(a)*r_,0,math.sin(a)*r_)); q=Vector((math.cos(a+1.1)*r_,.1,math.sin(a+1.1)*r_)); ARC('c',p[j]+o,p[j+1]+q,t,.35,10) if n>0 else None; ARC('c',p[j]-o,p[j+1]-q,t,.35,10) if n>.5 else None
    light((.08,.65,1),(p[4].x,p[4].y-1.6,p[4].z+.4),420*z+60); cam_((-1.4+2.2*k,-2.6+.3*k,3.6),(-.1,1.6,3.9),31,-7+9*k)
@shot('forming the smooth ring','edge','neon',[('clang',.7),('choir',.6)])
def _(u,d,k,t):                                                   # click: a perfect ring
    f=u-.7; WB.discard('zx'); f>0 and WB.add('z0'); rain(t,(0,7,-2),24,8); put(noah,(0,1.0,-1.55),0,lR=54,lL=50,aL=(98,-18),aR=(-26,30),head=(12,-4),lean=3); p=WR(); q=max(0,-f/.7); [show('wave%d'%i,(p.x,p.y-(1.2*i)*q,p.z),(90,0,0),.67+1.8*q*(1+.3*i)) for i in range(3)] if f<0 else None; bW.set(f if f>0 else None,(p.x,p.y-.2,p.z),.25,False,False); ZCK('--:--:--','c',.38,1.3,-.8) if f>.15 else None; light((.08,.65,1),(p.x-.4,p.y-2.4,p.z+1),130+500*hit(f,1,3)); cam_((.8-.8*k,-4.2+.4*k,2.8),(.1,.8,2.8),31,3-3*k)
@shot(sg(18),'edge','neon',[('whisper',.2),('heart',.6)])
def _(u,d,k,t):                                                   # deep breath
    rain(t,(0,7,-2),24,8); WB.discard('zx'); WB.add('z0'); z=ss(u/.4); put(noah,(0,1.0,-1.55),-4,mouth='',lR=54,lL=50,aL=(L(98,92,z),-24),aR=(L(-26,84,z),L(30,-30,z)),head=(10+3*math.sin(t*3),3*math.sin(t*2)),lean=6+2*math.sin(t*3)); light((.08,.65,1),(-.8,-2.4,4),110); cam_((-.6+.5*k,-2.4+.4*k,2.6),(0,.9,3.0),33,-3+3*k)
@shot(sg(19),'edge','neon',[('heart',.1),('heart',.8),('heart',1.5)])
def _(u,d,k,t):                                                   # bargaining: fingers crossed, knee bouncing
    rain(t,(0,7,-2),24,8); WB.discard('zx'); WB.add('z0'); put(noah,(.2,1.0,-1.55),6,mouth='grit' if talk(t,16)>.5 else '',lR=54+6*math.sin(t*22),lL=50,aL=(94,-18),aR=(L(84,150,ss((u-1.2)/.3)),L(-30,-8,ss((u-1.2)/.3))),head=(6,6*math.sin(t*5)),lean=8+3*math.sin(t*4)); ZCK(['50:00:00','40:00:00','??:??:??'][(t>sg(20))+(t>sg(21))],'c',.38,1.3,-.8); light((.08,.65,1),(-.6,-2.4,4),130); cam_((1.0-1.4*k,-4.4+.4*k,2.6),(.1,.9,2.9),30,4-6*k)
@shot(sg(22),'edge','neon',[('ping',.3),('zap',.3)])
def _(u,d,k,t):                                                   # flash
    f=u-.35; rain(t,(0,7,-2),24,8); WB.discard('zx'); WB.add('z0'); put(noah,(0,1.0,-1.55),0,lR=54,lL=50,aL=(98,-18),aR=(-20,30),head=(L(10,-2,ss(f/.1)),0),lean=L(6,-6,ss(f/.1))); p=WR(); ZCK('88:88:88','c',.40+.10*hit(f,1,4),1.3,-.9); light((.4,.85,1),(p.x-.6,p.y-2.4,p.z+1.4),120+1300*hit(f,1,4)); cam_((-.6+.5*k,-4.2,2.8),(.1,.8,3.0),31,-3,hit(f,.08))
@shot(sg(23),'void','void',[('spin',.1),('riser',.1),('spin',.9)])
def _(u,d,k,t):                                                   # digits blur backwards, he's falling through them
    WB.discard('zx'); WB.add('z0'); HOLO(spin(t),'c',(0,1.4,5.8),1.15); digits(lambda i,a,b:(lambda z:((-7+14*b,2+9*a,12-16*z),.9,t*3+i))(((t*.9+a*3.1+b)%1)),120); put(noah,(0,4.6,0),10*math.sin(t*3),mouth='grit',aR=(60+20*math.sin(t*9),60),aL=(96,-14),lean=-10,head=(-4,6*math.sin(t*8)),lR=20*math.sin(t*6),lL=-20*math.sin(t*6)); light((.1,.65,1),(0,1,6),700); cam_((1.6-1.8*k,-5.0+.6*k,3.0),(0,3,4.8),27,L(-10,12,k),.04)
@shot(sg(24),'edge','neon',[('tick',.05),('tick',1.0),('tick',1.6),('tick',2.2)])
def _(u,d,k,t):                                                   # 72, 50, 20, 3
    j=sum(t>sg(q)-.03 for q in(25,26,27)); f=t-[sg(24),sg(25),sg(26),sg(27)][j]; rain(t,(0,7,-2),24,8); WB.discard('zx'); WB.add('z0'); put(noah,(0,1.4,-1.55),0,mouth='grit',lR=54,lL=50,aL=(100+3*math.sin(t*30),-16),aR=(L(-20,96,ss(u/.3)),L(30,-24,ss(u/.3))),head=(8,4*math.sin(t*9)),lean=4+4*j); HOLO(['72:00:00','50:00:00','20:00:00','03:00:00'][j],'c',(0,.6,5.2),.55+.14*hit(f,1,6)); light((.1,.65,1),(0,-2.6,4.8),90+200*hit(f,1,5)); cam_((.5*(-1)**j,-4.6+.5*k,2.6),(0,1,3.7),[25,27,28,30][j],[-4,3,-5,5][j],.03+hit(f,.05))
@shot(sg(28),'over','neon',[('drone',.1),('heart',.3),('heart',.8)])
def _(u,d,k,t):                                                   # dolly zoom
    rain(t,(0,9,0)); lamps(); WB.discard('zx'); WB.add('z0'); z=ss(u/1.0); ln=L(24,56,z); put(noah,(0,3,0),0,mouth='grit',aL=(92,-18),aR=(L(20,66,z),L(10,-40,z)),head=(L(10,-4,z),3*math.sin(t*26)),lean=L(4,14,z)); cam_((.4-.4*k,3-.235*ln,3.8),(0,3,4.3),ln,-7*z,.02)
for _i,_s,_h in((29,'00:00:10',1),(30,'00:00:05',0),(31,'00:00:03',1),(32,'00:00:02',0),(33,'00:00:01',1)):
    def _mk(i=_i,s=_s,h=_h):
        @shot(sg(i),'edge','neon' if i<33 else 'alarm',[('heart',.05),('tick',.05)])
        def _(u,d,k,t):                                           # the last ten seconds, each one closer
            q=(i-29)/4; rain(t,(0,7,-2),24,8); WB.discard('zx'); WB.add('z0'); f=u; put(noah,(0,1.2,-1.55),(-1)**i*8,mouth='grit',lR=54,lL=50,aL=(100+(2+4*q)*math.sin(t*36),-16),aR=(96,-22),head=(6,5*math.sin(t*(9+10*q))),lean=6+4*q,side=3*math.sin(t*20)*q); HOLO(s,'c' if i<33 else 'r',(0,.6,5.1),.50+.05*q+.12*hit(f,1,7)); light((.1,.65,1) if i<33 else (1,.05,.03),(0,-2.6,4.6),90+260*hit(f,1,6)); cam_(((-1)**i*(.9-.5*k),-4.6+.8*q,2.5),(0,1,3.7+.2*q),26+5*q,(-1)**i*(4+4*q),.02+.05*q+hit(f,.06))
    _mk()
@shot(sg(34),'over','storm2',[('boom',.05),('smash',.05),('hush',.7)])
def _(u,d,k,t):                                                   # ZERO, filling the sky
    rain(t); lamps(); f=u-.04; HOLO('00:00:00','c',(0,8,10.2),1.9+.6*hit(f,1,6)); put(noah,(0,2.4,0),180,mouth='',aL=(90,-10),aR=(40,40),lean=-12,head=(-16,0),lR=12,lL=-12); bW.set(f if f>0 else None,(0,7,7),1.4,False,False); light((.2,.75,1),(0,4,8),1200+4000*hit(f,1,3)); cam_((.8-.8*k,-6.6-.8*k,1.6),(0,7,7.2),24,-4,hit(f,.4))
@shot(sg(35),'edge','storm2',[('heart',.3),('heart',1.1),('heart',1.9)])
def _(u,d,k,t):                                                   # curls up, waiting to die
    rain(t,(0,6,-2),24,12); WB.discard('zx'); WB.add('z0'); z=ss(u/.3); put(noah,(0,3.0,-.9*z),0,mouth='grit',drop=.3*z,lR=60*z,lL=50*z,aR=(L(40,140,z),L(20,-34,z)),aL=(L(40,140,z),L(20,-34,z)),lean=30*z,head=(26*z,3*math.sin(t*30)*z)); amb('storm2',1-.55*k); cam_((-1.4+1.4*k,-4.4+1.0*k,3.4),(0,3,L(3.6,2.8,z)),28,-4+4*k,.02*hit((u-.3)%.8,1,8))
@shot(sg(36),'edge','storm2',[('hush',0),('tick',.7),('boing',1.0)])
def _(u,d,k,t):                                                   # peeks out from behind one arm
    rain(t,(0,6,-2),24,12); WB.discard('zx'); WB.add('z0'); z=ss((u-.6)/.25); put(noah,(0,3.0,-.9),0,mouth='',lR=60,lL=50,drop=.3,aR=(L(140,60,z),-34),aL=(140,-34),lean=L(30,14,z),head=(L(26,-2,z),L(0,18,z)*math.cos(t*3))); cam_((.8-.5*k,-3.0+.3*k,2.8),(0,3,2.9),31,3)
@shot(sg(37),'void','void',[('crack',.4),('glass',.9),('smash',.9)])
def _(u,d,k,t):                                                   # glass goes off inside his head
    f=u-.9; put(noah,(0,3,0),4*math.sin(t*20)*(f>0),mouth='grit',aR=(L(40,150,ss(u/.3)),-20),aL=(L(40,150,ss(u/.3)),-20),lean=10-16*ss(f/.1),head=(L(10,-20,ss(f/.1)),8*math.sin(t*22)*(f>0)),lR=10,lL=-10); B_['glz'].set(f,(0,2.6,5),7,5,(1.4,.4,1.4)); [ARC('c',(0,2.2,5),(5*math.cos(a+t),1.6,5+4*math.sin(a+t)),t,.8) for a in (0,1,2.1,3.3,4.2,5.2)] if f>0 else None; bW.set(f if f>0 else None,(0,2.2,5),.8,False,False); light((.3,.8,1),(0,-.6,6),200+3000*hit(f,1,3)); cam_((-1.0+1.1*k,-3.6+.5*k,3.8),(0,2.8,4.5),29,-5+7*k,.02+hit(f,.3))
@shot(sg(38),'edge','storm2',[('shimmer',.3)])
def _(u,d,k,t):                                                   # looks down: still solid, still here
    rain(t,(0,8,-2),24,8); WB.discard('zx'); WB.add('z0'); z=ss((u-.2)/.4); put(noah,(0,2.6,0),L(10,-6,k),aL=(98,-20+30*math.sin(t*2)*z),aR=(L(20,92,z),-22),head=(16,-6+6*math.sin(t*4)),lean=8); p=WR(); light((.08,.65,1),(p.x-.6,p.y-2.4,p.z+1),150); cam_((-.6+.8*k,-3.2+.4*k,4.4),(.1,2,4.0),31,-4+4*k)
@shot(sg(39),'void','void',[('crack',.3),('crack',.6),('glass',1.0)])
def _(u,d,k,t):                                                   # the blue ring cracks
    f=t-at('wide open'); WB.discard('zx'); WB.add('zx' if f>0 else 'z0'); put(noah,(-1.2,3,0),24,mouth='grit',aL=(96+3*math.sin(t*34),-4),aR=(80,-20),head=(12,-10),lean=6); p=WR(); CRACKLE('c',p,t,.7+1.4*ss(f/.3),3+int(7*ss(f/.3))); B_['cyb'].set(f,tuple(p),4,6); light((.1,.7,1),(p.x-.6,p.y-2.6,p.z+1),160+900*hit(f,1,2)); cam_((-1.0+1.4*k,-2.0+.3*k,3.7),(.1,1.6,3.9),33,-6+7*k,.03+hit(f,.12))
@shot('pouring out sparks of','edge','storm2',[('zap',.1),('zap',.5),('zap',.9),('fire',.1)])
def _(u,d,k,t):                                                   # lightning spills off the wrist onto the wet road
    rain(t,(0,8,-2),24,8); put(noah,(0,3,0),-6,mouth='grit',aL=(70+10*math.sin(t*12),40),aR=(40,60),head=(8,-20),lean=-8+4*math.sin(t*11),lR=16,lL=-16); p=WR(); q=random.Random(int(t*18)); [ARC('c',p,(p.x+q.uniform(-3,3),p.y+q.uniform(-2,2),.05),t,.9) for _ in range(6)]; CRACKLE('c',p,t,1.2,6); B_['cyb'].set((t*1.7)%.7,tuple(p),4,9,life=.7); light((.1,.7,1),(p.x-.8,p.y-3,p.z+1),420); cam_((1.4-1.6*k,-5.0+.4*k,2.4),(.3,3,3.6),27,5-6*k,.05)
@shot(sg(40),'void','void',[('drone',0),('clang',.8)])
def _(u,d,k,t):                                                   # black swallows the blue
    put(noah,(-1.0,3,0),18,aL=(98,-8),aR=(20,24),head=(14,-8+3*math.sin(t*3)),lean=6); p=WR(); CRACKLE('c',p,t,.7,3,.6); light((.1,.6,1),(p.x+1,p.y-1.6,p.z+1),L(420,150,k)); cam_((-1.2+1.8*k,-1.4+.2*k,3.6),(.1,1.6,3.9),36,-8+9*k,.01)
@shot('with glowing cyan numbers','edge','storm2',[('zap',.2),('boom','zeros' if False else 1.3)])
def _(u,d,k,t):                                                   # 00:00:00 burns above it
    f=u-1.2; rain(t,(0,8,-2),24,8); put(noah,(0,2.8,0),0,mouth='',aL=(100,-20),aR=(30,30),head=(8,0),lean=2); HOLO('00:00:00','c',(0,.6,5.0+.05*math.sin(t*5)),L(.5,1.0,ss(u/1.3))+.3*hit(f,1,6)); ZAP(t,1.0,5,300); cam_((.9-1.0*k,-3.8+.4*k,2.6),(0,2,4.4),29,4-4*k,hit(f,.08))
@shot(sg(41),'over','neon',[('smash',.15),('glass',.2),('glass',.35),('bang',.45)])
def _(u,d,k,t):                                                   # lamps burst down the whole bridge
    rain(t); f=u-.15; lamps(1,f if f>0 else None); [B_[n].set(f-.03*i,OL[i],5,9,life=1.6) for i,n in((0,'glz'),(1,'spark'),(2,'cyb'),(3,'gob'))]; bW.set(f if f>0 else None,OL[0],.7,False,False); bO.set(f-.06 if f>.06 else None,OL[1],.7,False,False); put(noah,(0,2.6,0),180,aR=(130,-30),aL=(130,-30),lean=16,drop=.3,lR=30,lL=-20,head=(14,0)); [ARC('c',(0,2,4.6),OL[i],t,.9) for i in range(6)] if 0<f<.5 else None; light((.5,.85,1),(0,8,8),4000*hit(f,1,3)); cam_((-1.8+1.6*k,-7,2.0),(0,9,5.6),24,-6+6*k,hit(f,.35))
@shot('overpass exploded at once','over','storm2',[('bang',.1),('hush',.6)])
def _(u,d,k,t):                                                   # dark. smoke and drips
    rain(t); [B_[n].set(u+.1,OL[i],4,9,life=1.4) for i,n in((4,'glz'),(5,'spark'))]; amb('storm2',1-.4*k); put(noah,(0,3,0),L(180,30,ss((u-.3)/.4)),mouth='grit',aL=(80,10),aR=(60,30),lean=4,head=(0,24*math.sin(t*5))); ZAP(t,1.1,5,420); cam_((1.6-1.6*k,-5.4,2.4),(0,5,4.6),26,4-4*k,.03)
@shot(sg(42),'vista','alarm',[('siren',.1),('siren',1.1),('siren',1.9)])
def _(u,d,k,t):                                                   # the skyline screams
    rain(t,(0,14,0),34,20,24); [BEAM(i,(x,40,-6),(x+26*math.sin(t*1.5+i*2),70,60),8) for i,x in((0,-16),(1,14))]; light((1,.05,.03),(0,16,16),9000*pulse(t,8)); [show('wave%d'%i,(-6+12*(i%2),44,14),(0,0,0),2+20*((u*.7+i*.25)%1)) for i in range(4)]; cam_((2-4*k,-5,L(3,6,k)),(0,40,L(8,12,k)),22,7-9*k,.03)
@shot(sg(43),'over','alarm',[('boom',.35),('buzz',.4)])
def _(u,d,k,t):                                                   # red spotlight: SLAM
    f=u-.35; rain(t); put(noah,(0,3.4,0),0,mouth='grit',aR=(L(30,136,ss(f/.15)),L(30,-26,ss(f/.15))),aL=(60,40),lean=L(0,-14,ss(f/.15)),head=(0,L(30,0,ss(f/.1)))); BEAM(0,(1,9,18),(0,3.4,0),2.6) if f>0 else BEAM(0,(1,9,18),(8*(1-u/.35),10,0),2.6); BEAM(1,(1,9,18),(0,3.4,0),3.4) if f>0 else None; DRONE(0,(1,9,18),t,0,30); light((1,.05,.03),(0,2.4,9),300+1400*ss(f/.1)); ZAP(t,.8,3,60); light((1,.05,.03),(0,1.4,8),1100*ss(f/.1)); cam_((-1.8+1.6*k,-6.4,1.4),(0,4,5.2),25,-6+6*k,hit(f,.2))
@shot('blinding me through my','over','alarm',[('buzz',0)])
def _(u,d,k,t):                                                   # glare on the shades
    rain(t,(0,8,0)); put(noah,(0,2.6,0),L(-14,8,k),mouth='grit',aR=(L(136,104,ss(u/.6)),-34),aL=(40,30),lean=-8,head=(-8,6*math.sin(t*3))); light((1,.06,.03),(.6,-.6,6.4),900*(.8+.2*math.sin(t*30))); cam_((.9-.9*k,-2.6+.4*k,4.0),(0,2.5,4.6),33,4-5*k,.015)
@shot(sg(44),'over','alarm',[('boom',.1),('buzz',.3)])
def _(u,d,k,t):                                                   # four drones drop into formation
    rain(t); [DRONE(i,(x,12+abs(x)*.3,L(18,h,eo((u-.1*i)/.7))),t,-x*3,14) for i,(x,h) in enumerate(((-6,8),(-2.2,10),(2.2,10),(6,8)))]; put(noah,(0,2,0),180,aR=(40,50),aL=(60,30),lean=-8,head=(-16,8*math.sin(t*4)),lR=14,lL=-14); ZAP(t,.7,3,100); light((1,.05,.03),(0,6,10),1200); cam_((1.8-1.6*k,-6.6,1.4),(0,8,L(5,7.2,k)),24,6-6*k,.02)
@shot('booming voice echoed from','over','alarm',[('drone',0),('buzz',.2)])
def _(u,d,k,t):                                                   # speaker rings out of the lead drone
    rain(t); DRONE(0,(0,6,6.4),t,6*math.sin(t*2),8,0,1.5); DRONE(1,(-5,11,9),t); DRONE(2,(5,11,9),t); RINGG(t,(0,5,6.4),.5,5,4,1.3,(0,0,0)); light((1,.05,.03),(0,2.6,7),700*pulse(t,16)); cam_((-1.4+1.6*k,-2.6,4.6),(0,6,6.3),27,-6+7*k,.05*pulse(t,16))
@shot(sg(45),'over','alarm',[('beep',.1),('beep',.4)])
def _(u,d,k,t):                                                   # scanning grid over Zane
    rain(t,(0,9,0)); z=(u*1.3)%1; put(noah,(0,3,0),6*math.sin(t*3),mouth='grit',aR=(60,60),aL=(70,40),lean=-6,head=(0,10*math.sin(t*5))); [box_ for box_ in()]; show('wave0',(0,3,.4+5.6*z),(0,0,0),1.7); show('wave1',(0,3,.4+5.6*((z+.5)%1)),(0,0,0),1.7); BEAM(0,(3,-1,10),(0,3,0),2.0); ZAP(t,.7,4,160); cam_((-.8+.9*k,-4.0,3.4),(0,3,4.0),28,-3+3*k)
@shot(sg(46),'over','alarm',[('beep',.1),('zap',.5)])
def _(u,d,k,t):                                                   # drone eye, zero reflected
    rain(t,(0,10,0)); DRONE(0,(0,4,4.6),t,0,4,0,1.9); HOLO('00:00:00','r',(0,1.4,6.8),.8+.05*math.sin(t*30)); light((1,.05,.03),(0,.6,5),500*pulse(t,20)); cam_((1.0-1.2*k,-3.0+.5*k,4.2),(0,4,5.0),29,5-6*k,.02)
@shot(sg(47),'over','alarm',[('clang',.2),('clang',.4),('riser',.5)])
def _(u,d,k,t):                                                   # claws... guns fold out: lasers on his chest
    rain(t); [DRONE(i,(x,L(12,8,k),6.6),t,-x*4,10) for i,x in((0,-4.4),(1,0),(2,4.4))]; put(noah,(0,2.2,0),180,aR=(50,60),aL=(60,50),lean=-14,lR=20,lL=-20,head=(-8,14*math.sin(t*7))); [ARC('r',(x,L(12,8,k)-1.6,6.4),(0,2.4,3.6),0,.10) for x in(-4.4,0,4.4)] if u>.5 else None; light((1,.05,.03),(0,4.6,5),900); cam_((-1.6+1.4*k,-6.0,2.4),(0,6,5.0),25,-5+5*k,.03)
@shot(sg(48),'over','alarm',[('skid',.1),('steps',.3)])
def _(u,d,k,t):                                                   # spins, bolts
    rain(t); wet(t); y=3+4.6*max(0,u-.3); put(noah,(.4,y,0),L(0,180,ss(u/.3)),mouth='grit',**mix(HERO(t),run(t),ss((u-.2)/.2))); DRONE(0,(-3,y-4,7),t,180,-14); light((1,.05,.03),(0,y-2,7),700); ZAP(t,.8,4,120); cam_((1.8-1.2*k,y-6.4,1.4),(0,y+3,4.0),25,-7+8*k,.06)
@shot('to runand' if False else 'run and stopped dead','over','neon',[('skid',.35),('hush',.6)])
def _(u,d,k,t):                                                   # skids to a halt
    f=u-.35; z=ss(f/.25); rain(t); wet(t); put(noah,(0,L(9,4.6,ss(u/.5)),0),0,mouth='grit',**mix(run(t),dict(aR=(30,64),aL=(30,64),lean=-20,lR=40,lL=10,head=(6,0)),z)); B_['puds'].set(f,(0,3.4,.1),5,9,(2,1,.1),(0,-4,1)); cam_((-.9+.7*k,-2.6,1.6),(0,5,3.6),27,5-4*k,hit(f,.08))
@shot(sg(49),'over','neon',[('rain',0),('choir',.3)])
def _(u,d,k,t):                                                   # someone at the far end
    rain(t); wet(t); put(noah,(-2.2,1.6,0),180,aR=(12,8),aL=(12,8),lean=-4+2*math.sin(t*2),head=(-2,-6)); put(lyra,(1.0,24,0),0,1.05,aR=(4,10),aL=(4,10),head=(0,3*math.sin(t*1.4))); light((1,.70,.28),(.8,23,8),3000); cam_((.6-.8*k,-4.6+3.0*k,2.4),(.5,22,4.4),L(24,30,k),-2)
@shot('completely calm while rain','over','neon',[('rain',0),('steps',.4),('steps',1.7)])
def _(u,d,k,t):                                                   # she doesn't even hurry
    rain(t); wet(t,(0,6,0)); y=12-1.5*u; put(lyra,(0,y,0),0,1,wide=1,**walk(t,1.05,20,head=(-2,3*math.sin(t*1.3)),aR=(6,10),aL=(6,10))); light((1,.68,.26),(0,y+3,7),1700); light((.1,.5,1),(-3,y-3,4),260,True); cam_((1.8-1.6*k,y-8.0,1.2),(0,y,4.0),24,-5+5*k)
@shot('was a girl','over','neon',[('shimmer',.1)])
def _(u,d,k,t):                                                   # chin up, gold eyes
    rain(t,(0,9,0)); put(lyra,(0,2.6,0),L(16,-2,k),1,wide=1,aR=(10,12),aL=(10,12),head=(L(16,-2,ss(u/.4)),L(-14,0,k)),side=2*math.sin(t*2)); light((1,.70,.3),(1.4,-.6,6.2),320); cam_((-.8+.6*k,-2.6+.2*k,4.0),(0,2.6,4.6),33,-3+3*k)
@shot(sg(50),'over','neon',[('whoosh',.1),('shimmer',.8)])
def _(u,d,k,t):                                                   # jacket: boots to collar
    rain(t,(0,9,0)); z=ss(k); put(lyra,(0,3,0),L(-34,20,k),1,aR=(L(10,60,ss((u-1.6)/.5)),L(12,40,ss((u-1.6)/.5))),aL=(12,30),head=(0,-8+8*k),lean=-2,side=2*math.sin(t*2)); light((1,.70,.3),(2,0,L(2,6,z)),520); light((.1,.5,1),(-2.4,1,4),240,True); cam_((-1.6+2.4*k,-2.8,L(1.0,4.2,z)),(0,3,L(1.2,4.2,z)),29,-9+10*k)
@shot(sg(51),'over','neon',[('wind',.1)])
def _(u,d,k,t):                                                   # hair whips as she turns
    rain(t,(0,9,0)); put(lyra,(0,2.8,0),40*math.cos(t*1.7),1,aR=(12,20),aL=(L(12,130,ss((u-1.2)/.4)),L(20,-24,ss((u-1.2)/.4))),head=(4*math.sin(t*2),-26*math.cos(t*1.7+.6)),side=3*math.sin(t*2.3)); light((1,.72,.34),(1.8,.4,6.4),520); cam_((1.2-1.8*k,-2.8+.3*k,4.2),(0,2.8,4.5),32,5-7*k)
@shot(sg(52),'over','neon',[('riser',.1),('choir',.6)])
def _(u,d,k,t):                                                   # raises her palm; light gathers
    rain(t,(0,9,0)); z=ss(u/.8); put(lyra,(-.4,3,0),10,1,aR=(L(10,62,z),L(12,34,z)),aL=(10,20),head=(-2,8),lean=-2); p=hand(lyra); B_['gob'].set((t*1.1)%1,(p.x,p.y-.3,p.z+.8),1.6,-1.5,life=1); LCK(t,spin(t) if u<2.4 else '99:00:00',sc=.6*ss((u-.6)/.6)+.01,dz=1.3); light((1,.68,.24),(p.x,p.y-1.2,p.z+1),700*z); cam_((-1.6+1.6*k,-3.8+.3*k,3.4),(-.5,2.6,4.4),29,-5+5*k)
@shot('uncracked golden hologram' if False else 'a bright uncracked golden','over','neon',[('shimmer',.3),('ping',.9)])
def _(u,d,k,t):                                                   # orbit the gold clock
    rain(t,(0,11,0)); put(lyra,(0,4.6,0),0,1,aR=(62,20),aL=(10,20),head=(4,0)); HOLO('99:00:00','g',(0,1.6,5.2),.74+.03*math.sin(t*6)); [show('wave%d'%i,(0,1.8,5.0),(70+20*math.sin(t*2+i),30*math.cos(t+i),0),2.6+.3*i) for i in range(0)]; light((1,.66,.22),(0,-.4,6.2),420); cam_((1.8-3.2*k,-3.0,4.2),(0,2,4.8),30,8-14*k)
@shot(sg(53),'over','neon',[('boom',.1),('choir',.1)])
def _(u,d,k,t):                                                   # 99
    rain(t); f=u-.08; put(lyra,(0,7,0),0,1.05,aR=(70,34),aL=(10,20),head=(-4,0)); HOLO('99:00:00','g',(0,5.6,8.6),1.8+.9*hit(f,1,6)); light((1,.68,.24),(0,3,8),1500); put(noah,(-2.8,1.2,0),170,aR=(40,40),aL=(60,30),lean=-10,head=(-12,0)); cam_((1.4-1.2*k,-6.2,1.6),(0,6,5.8),25,-4,hit(f,.15))
@shot(sg(54),'over','neon',[('steps',.1)])
def _(u,d,k,t):                                                   # over his shoulder, she's almost here
    rain(t); put(noah,(-1.9,1.6,0),184,1,aR=(24,24),aL=(60,20),head=(-2,-6)); y=7.4-1.0*u; put(lyra,(.9,y,0),-8,1,**walk(t,1.1,18,aR=(66,30),head=(-4,-6))); LCK(t,sc=.44); ZAP(t,.6,3,90); light((1,.7,.28),(1,y-2,7),700); cam_((.5-.4*k,-3.4,4.2),(.3,6,4.4),28,2)
@shot(sg(55),'over','neon',[('heart',.3),('heart',1.1)])
def _(u,d,k,t):                                                   # he stares, lowers his arm
    rain(t,(0,9,0)); put(noah,(0,2.6,0),L(6,-4,k),mouth='',aL=(L(90,30,k),L(-10,20,k)),aR=(20,24),lean=L(-10,2,k),head=(L(-10,-4,k),6*math.sin(t*2))); light((1,.68,.24),(1.4,-.8,6),500*(.8+.2*math.sin(t*3))); cam_((-.8+.7*k,-3.0+.5*k,3.7),(0,2.6,4.5),31,-3+3*k)
@shot(sg(56),'over','alarm',[('stamp',.05),('steps',.6)])
def _(u,d,k,t):                                                   # "Move."
    rain(t); y=4.4-1.2*u; put(lyra,(0,y,0),4,1,mouth='flat',op=.8*(u<.4),**walk(t,1.7,26,aR=(L(20,90,ss(u/.2)),L(20,40,ss(u/.2))),head=(-2,6))); light((1,.7,.3),(1.4,y-3.4,6),320); cam_((-.9+.7*k,y-4.4,3.2),(0,y,4.3),29,-4+4*k,.02)
@shot('as drone lasers locked','over','alarm',[('beep',.1),('beep',.35),('beep',.6),('riser',.4)])
def _(u,d,k,t):                                                   # red dots find his heart
    rain(t,(0,9,0)); put(noah,(0,3,0),0,mouth='grit',aR=(60,70),aL=(60,70),lean=-8,head=(L(-2,16,ss((u-.5)/.3)),0)); [ARC('r',(x,-7,z_),(.25*math.sin(t*3+i),2.4,3.5+.2*math.cos(t*4+i)),0,.10) for i,(x,z_) in enumerate(((-5,9),(0,11),(5,9))) if u>.15*i]; light((1,.05,.03),(0,1.4,3.8),160); cam_((1.4-1.6*k,-3.6+.3*k,3.0),(0,3,3.9),30,5-6*k)
@shot(sg(57),'over','neon',[('wind',0),('honk',.1)])
def _(u,d,k,t):                                                   # yelling over the wind
    rain(t); rr=talk(t); put(noah,(-1.8,3,0),44,mouth='grit' if rr>.3 else '',aR=(L(30,110,ss(u/.2)),L(30,-14,ss(u/.2))),aL=(50,40),lean=10+4*rr,head=(-6,-8+8*math.sin(t*5))); put(lyra,(2.2,4.6,0),-34,1,aR=(66,30),aL=(10,14),head=(-4,8)); LCK(t,sc=.38); light((1,.68,.24),(2,2.6,7),420); cam_((.9-1.0*k,-4.6+.3*k,2.8),(0,3.4,4.3),28,-5+6*k,.03)
@shot(sg(59),'over','neon',[('clang',.6)])
def _(u,d,k,t):                                                   # wrists together, half joking
    rain(t); z=ss((u-.3)/.25); put(noah,(-1.6,3,0),40,mouth='',aR=(L(40,84,z),L(30,-28,z)),aL=(L(40,84,z),L(30,-28,z)),lean=4,head=(0,-6+8*math.sin(t*4))); ZAP(t,.7,3,120); put(lyra,(1.9,3.6,0),-40,1,aR=(20,20),aL=(20,20),head=(6,10)); cam_((-.5+.6*k,-4.0,3.2),(0,3.2,4.2),29,3)
@shot(sg(60),'over','neon',[('hush',0),('shimmer',1.8)])
def _(u,d,k,t):                                                   # eye roll
    rain(t,(0,9,0)); put(lyra,(0,2.6,0),L(-12,4,k),1,wide=.95,mouth='flat',op=.7*talk(t),aR=(L(60,40,k),L(30,56,ss((u-.6)/.3))),aL=(20,L(20,56,ss((u-.6)/.3))),head=(-4+4*math.sin(t*3),12*math.sin(t*2.4)),lean=-3); light((1,.7,.3),(1.6,-.8,6),320); cam_((.8-.8*k,-3.2+.3*k,3.7),(0,2.6,4.4),31,3-3*k)
@shot(sg(61),'over','neon',[('swish',.4),('riser',.1)])
def _(u,d,k,t):                                                   # flick of the wrist
    rain(t,(0,9,0)); z=ss((u-.35)/.12); put(lyra,(0,3,0),L(-30,20,z),1,mouth='flat',op=.3,aR=(L(120,92,z),L(-30,40,z)),aL=(20,30),tw=L(20,-24,z),lean=L(-4,10,z),head=(0,8)); p=hand(lyra); light((1,.7,.24),(p.x+.6,p.y-2.4,p.z+1),200+700*ss((u-.4)/.2)); B_['gob'].set(u-.42,tuple(p),6,4,(.4,.4,.4),(3,-3,1)); cam_((-1.0+1.0*k,-3.6,3.0),(.1,2.6,4.2),29,-6+8*k,.03)
@shot(sg(62),'over','neon',[('whoosh',.1),('laser',.1),('boom',.6)])
def _(u,d,k,t):                                                   # a crescent of gold rolls down the bridge
    rain(t); y=2+22*u; put(lyra,(0,1.2,0),180,1,aR=(94,30),aL=(30,40),lean=10,lR=20,lL=-20,head=(-4,0)); [show('wave%d'%i,(0,y-1.0*i,3.4),(0,0,0),3.2+3.4*k-.3*i) for i in range(3)]; raysat((0,y,2.6),u*.7,t,.20); DRONE(0,(-2.4,24,8),t,0,10); DRONE(1,(3,28,10),t,0,10); light((1,.68,.22),(0,y,5),3600); cam_((1.8-1.6*k,-5.6,2.4),(0,12,4.8),24,-6+6*k,.04+hit(u-.1,.15))
@shot('slicing the nearest drone','over','neon',[('laser',.35),('smash',.4),('bang',.5)])
def _(u,d,k,t):                                                   # straight in half
    f=u-.38; g=max(0,f); rain(t,(0,9,0)); DRONE(0,(0,5,6.6-1.2*g*g),t,8,8,g*1.0,1.5); ARC('g',(0,3.2,L(12,1,min(1,u/.38))),(0,3.2,L(13,4,min(1,u/.38))),0,.3); bO.set(f if f>0 else None,(0,4.6,6.6),.9,False,False); B_['spark'].set(f,(0,4.6,6.6),7,8); B_['gob'].set(f,(0,4.6,6.6),5,8); light((1,.65,.2),(0,2,7),300+3200*hit(f,1,3)); cam_((-1.6+1.8*k,-2.6,4.4),(0,5,L(6.6,5.4,k)),27,-7+9*k,hit(f,.3))
@shot(sg(63),'vista','neon',[('fire',.1),('clank',.9),('clank',1.2)])
def _(u,d,k,t):                                                   # burning halves tumble into the city
    rain(t,(0,10,-6),30,18,24); DRONE(0,(0,8,7-11*k*k),t,60*u,40*u,.5+k*.9,1.3); B_['spark'].set((t*1.5)%.8,(0,8,7-11*k*k),3,9,(4,1,1),life=.8); B_['gob'].set((t*1.1)%1,(0,8,8-9*k*k),3,10,(5,1,1),life=1); light((1,.6,.2),(0,6,8-10*k),1500); cam_((-1.4+1.6*k,-2.4,L(5.4,3.0,k)),(0,16,L(6,-3,k)),25,6-8*k,.02)
@shot(sg(64),'over','neon',[('stamp',.1),('zap',.9)])
def _(u,d,k,t):                                                   # arm out
    rain(t); z=back(u/.2); j=t>sg(65)-.05; put(lyra,(.7,2.8,0),-16,1,wide=1.1,mouth='flat',op=.95*talk(t,26),aR=(L(20,94,z)+(8*math.sin(t*20) if j else 0),L(20,6,z)),aL=(20,30),lean=8+6*j,head=(-4,-4)); put(noah,(-2.8,1.2,0),150,aR=(20,20),aL=(60,20),head=(0,20)); light((1,.7,.3),(1.4,-.8,6),360); cam_((-.8+.8*k,-3.8+.4*k-.3*j,3.4),(.3,2.6,4.2),29+3*j,-4+8*j,.02+.02*j)
@shot(sg(66),'over','neon',[('hush',0),('hush',.9)])
def _(u,d,k,t):                                                   # narrow look, shakes his head
    rain(t,(0,9,0)); put(noah,(0,2.6,0),24,mouth='',aR=(76,-46),aL=(76,-46),lean=-5,head=(L(0,4,k),-16+12*math.sin(t*(3+6*(u>.8))))); light((1,.7,.3),(2.6,0,6),300); cam_((.7-.7*k,-3.0+.3*k,3.6),(0,2.6,4.4),31,-3+3*k)
@shot(sg(68),'over','alarm',[('zap',.5),('whoosh',.7)])
def _(u,d,k,t):                                                   # blue net spat at his back
    f=u-.55; q=min(1,max(0,f)/.9); rain(t); DRONE(1,(2.2,12,7),t,0,14+20*hit(f,1,6),0,1.2); show('net',(L(2.2,.3,q),L(11,3.4,q),L(6.6,3.6,q)),(0,200*q,0),L(.2,1.5,q)) if f>0 else None; [ARC('c',(L(2.2,.3,q),L(11,3.4,q),L(6.6,3.6,q)),(2.2,11,6.6),t,.5) for _ in range(2)] if f>0 else None; put(noah,(0,1.6,0),L(10,60,ss((f-.3)/.2)),mouth='grit',aR=(30,40),aL=(40,40),head=(0,L(0,40,ss((f-.2)/.2))),lean=6); light((.1,.65,1),(L(2.2,.3,q),L(9,1.6,q),6),900*(f>0)); cam_((-1.8+1.6*k,-4.8,2.6),(.5,5,4.8),26,-6+6*k,.03)
@shot('so i grabbed her','over','alarm',[('swish',.2),('thud',.35)])
def _(u,d,k,t):                                                   # grabs the gold sleeve
    z=ss((u-.1)/.25); rain(t); put(noah,(L(-2.4,-1.0,z),2.6,0),L(70,56,z),mouth='grit',aL=(L(20,92,z),0),aR=(40,40),lean=14,lR=-20,lL=30,head=(-4,-6)); put(lyra,(1.4,2.8,0),-40,1,mouth='flat',op=.4,aR=(92,0),aL=(20,40),lean=6,head=(0,8)); CRACKLE('c',(0,2.2,3.9),t,.7,4); CRACKLE('g',(.3,2.2,3.9),t,.7,3); light((1,.8,.5),(.2,-1.6,5.4),220*z); cam_((.8-.8*k,-3.4,3.2),(.1,2.6,4.0),30,4-6*k,.04)
@shot('golden sleeve and jumped','vista','alarm',[('whoosh',.4),('glass',.5),('wind',.6)])
def _(u,d,k,t):                                                   # over the rail, into the rain
    q=max(0,u-.35); rain(t,(0,8,-6),30,18,24); y=L(-3,1.6,ss(u/.35))+5*q; z=3.2*q*2-9*q*q*1.1; [put(c,(x,y,z),180,1,**{**(dict(mouth='grit') if c is noah else dict(mouth='flat',op=.8)),**(run(t+i*.2) if q<=0 else dict(aR=(150,30),aL=(150,30),lR=40+14*math.sin(t*9),lL=-30,lean=20,head=(-8,0)))}) for i,(c,x) in enumerate(((noah,-1.0),(lyra,1.1)))]; show('net',(0,2.4,4+.5*q),(0,60*u,0),1.5) if q>.05 else None; light((1,.7,.3),(1,y-2,z+5),500); cam_((1.8-1.6*k,-6.6,2.6),(0,10,L(4,-1,ss(q*1.4))),25,-6+8*k,.05)

# Part 1 choreography. Each shot: cue words, location, light, sounds; then what everyone does.
@shot(0,'street','dusk',[('boom',0),('steps',.1)])
def _(u,d,k,t):                                                   # Noah walks at us, kids around, shadows long
    put(noah,(0,9-3.4*u,0),0,**walk(t,1.5,30)); shade.put(0,(0,9-3.4*u,0),0,1.0,0,0)
    for i,(x,y) in enumerate(((-4.6,14),(4.4,12),(-5.2,6),(5.0,19))): put(stu[i],(x,y-(2.4 if i%2 else 3)*u,0),0,**walk(t+i*.3,1.4,26))
    cam_((1.3,-4.4+.5*u,1.2),(0,8-3*u,3.9),27,3)
@shot('your shadow stands up','street','dusk',[('rise',0),('boom','stands up')])
def _(u,d,k,t):                                                   # a shadow peels off the road
    f=t-at('stands up')+.25; z=eo(f/.5); put(stu[1],(0,2,0),0,**mix(idle(t),dict(head=(14,30*math.sin(t*4)),aR=(40,40),aL=(40,40),lean=-10,lR=16,lL=-14),z)); shade.put(max(.02,back(z)),(0,2.8,0),0,1.5,9*z,0,t,aR=(20+30*z,20+30*z),aL=(20+30*z,20+30*z))
    aS.set(z>.1,(0,3.4,0),t,1.2*z+.05); B_['crumb'].set(f,(0,4,.2),4.5); cam_((2.4-1*k,-6.2,1.0),(0,2.4,L(2.6,4.9,z)),25,-4,hit(f,.16))
@shot('chooses your rank','street','dusk',[('ping',.05),('ping',.45),('stamp',.9)])
def _(u,d,k,t):                                                   # ranks slam in: F, C, S
    for i,(l,x,h) in enumerate((('F',-3.3,.05),('C',0,.45),('S',3.3,.9))):
        f=u-h; q=ss(f/.2); p=[dict(head=(28,0),lean=14,aR=(10,4),aL=(10,4)),dict(head=(-6,10),aR=(60,30),aL=(60,30)),dict(aR=(165+8*math.sin(t*20),18),aL=(165,18),head=(-16,0),lean=-6,drop=-.5*abs(math.sin(t*9)))][i]
        put(stu[i],(x,3,0),0,**mix(idle(t,i),p,q)); tag(l,(x,2.2,7.0),f)
    bO.set(u-.9,(3.3,2.2,7),.45,False,False); cam_((.1+.5*k,-10.6+1.2*k,3.0),(.1+.3*k,3,4.9),25,-3,hit(u-.9,.12))
@shot('By midnight on','home','innight',[('tick',0),('boom',.9)])
def _(u,d,k,t):                                                   # midnight: Noah turns, the shadow is already there
    z=ss((u-.5)/.3); put(noah,(1.2,1,0),L(0,150,z),**mix(idle(t),dict(aR=(50,34),aL=(50,34),lean=-14,lR=24,lL=-18,drop=.1),z)); shade.put(1,(-1.2,5.4,0),16,1.45,8*ss((u-.4)/.2),1,t,head=(14,0),aR=(8,14),aL=(8,14)); aS.set(True,(-1.2,5.4,0),t,.8)
    show('clock',(5.8,9.2,10.6)); hide(ck[0],True); light((.45,.25,1),(-1,3,6),700); cam_((2.6-1.2*k,-7.6+.9*k,2.2),(-.1,3,4.2),25,5)
@shot('my shadow killed every light','street','night',[('zap',.25),('zap',.6),('zap',.95),('zap',1.3),('boom',1.5)])
def _(u,d,k,t):                                                   # windows and lamps die toward camera
    for i,m in enumerate(wm): n=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); h=.25+i*.2; n.inputs['Emission Strength'].default_value=0 if u>h else (3.2 if u<h-.12 else 6*(math.sin(t*90)>0))
    LAMPN.default_value=0 if u>1.3 else (12 if u<1.15 else 14*(math.sin(t*70)>0)); amb('night',1-.45*ss((u-.3)/1.1)); shade.put(eo((u-.2)/.8),(0,30,0),0,3.6,11*ss((u-.9)/.3),1.0,t,aR=(30+60*k,30+40*k),aL=(30+60*k,30+40*k)); aS.set(u>.5,(0,30,0),t,1.6)
    put(noah,(0,8-1.4*u,0),180,**mix(idle(t),dict(aR=(70,40),aL=(70,40),lean=-12),ss((u-.5)/.3))); cam_((1.8,-5+1.3*k,1.3),(0,16,6.4),25,-3,hit(u-1.3,.1))
@shot('the Royal Guild','door','innight',[('bang',.35),('bang','kicking'),('smash','kicking')])
def _(u,d,k,t):                                                   # the Guild boots the door in
    f=t-at('kicking')-.10; k1=ss((u-.2)/.15)-ss((u-.4)/.2); kk=ss((f+.22)/.14) if f<0 else 1; amb('innight'); light((.8,.92,1),(0,9,5),2600+3000*hit(f,1,3)); light((.8,.92,1),(0,-1,5),900*(f>0),True)
    put(gd[0],(0,L(5.6,3.2,ss((f-.1)/.4)),0),0,1.08,lR=95*kk-70*ss((f-.12)/.3),lL=-14*kk,lean=-22*kk+20*ss((f-.12)/.3),aR=(40,20),aL=(-30,34)); put(gd[1],(-3.2,9-1.5*k,0),8,1.05,**walk(t,2,20)); put(gd[2],(3.2,9-1.5*k,0),-8,1.05,**walk(t+.3,2,20))
    if f<0: show('doorp',(-2.1,2.9+.25*k1,0),(3*k1,0,0))
    else: show('doorp',(-2.1+1.2*f,2.9-11*f,.3+5*f-6*f*f),(-150*f,60*f,40*f)); B_['wood'].set(f,(0,2.6,4),7,9,(4,.4,6),(0,-9,1))
    bW.set(f if f>=0 else None,(0,3,4),.5,False,False); cam_((1.5,-8.2+.8*k,1.4),(0,3,4.2),25,-5,hit(f,.4)+.08*k1)
@shot('and my big sister','home','innight',[('shimmer',.1),('whoosh','hiding')])
def _(u,d,k,t):                                                   # Claire hides a golden light behind her back
    z=ss((u-.55*d)/.28); g=1-.75*z; put(claire,(0,2,0),L(-62,-10,z),1.08,wide=1+.25*z,aR=(L(70,-48,z),L(10,-18,z)),aL=(L(70,-46,z),L(10,-16,z)),head=(4,L(0,14,z)+10*math.sin(t*5)*z),lean=-5*z); p=(hand(claire,False,-1.9)+hand(claire,True,-1.9))/2; show('glowball',(p.x,p.y+.5*z,p.z+.3),scale=(.75+.1*math.sin(t*20))*g); light((1,.62,.12),(p.x,p.y-.4,p.z+.4),800*g+260); B_['mote'].off()
    put(noah,(-5.2+1.2*k,7.4,0),-30,.8,**idle(t,head=(0,-20))); cam_((1.7-.7*k,-5.4+1.1*k,3.5),(0,2,4.2),30,3)
@shot('a secret from me','home','innight',[('thud',.05)])
def _(u,d,k,t):                                                   # tight on her: finger to lips
    z=ss(u/.25); put(claire,(0,2,0),-6,1.08,mouth='flat',aR=(99*z,-31*z),aL=(-14,12),head=(4-6*z,-10+16*math.sin(t*2.6)),lean=4); light((1,.72,.35),(1.6,-2.2,5.4),520); cam_((1.3-.5*k,-3.9+.5*k,4.9),(0,2,4.75),36,-3)
@shot('My name is Noah','garage','in',[('whoosh',.05),('clank',.55)])
def _(u,d,k,t):                                                   # title intro: wrench toss
    z=ss(u/.3); f=max(0,u-.5); show('bike',(3.4,4,0),(0,0,64)); show('bike2',(-5,6,0),(0,0,-40)); put(noah,(L(-5,-.3,z),1.5,0),L(60,0,z),**mix(walk(t,2.4,44),dict(aR=(95+30*math.sin(min(1,f/.6)*3.14),6),aL=(-14,26),head=(-8+10*math.sin(t*4),-8),tw=-8,lR=8,lL=-8),z)); p=hand(noah,d=-1.95)
    if f<.7: show('wrench',(p.x,p.y-.1,p.z+.3+9*f*(.7-f)*1.4),(720*f/.7,0,20))
    else: held('wrench',noah,rot=(20,0,0))
    cam_((1.0-.9*k,-6.0+.8*k,2.2),(-.2,1.5,3.9),28,-4)
@shot('Until that day','garage','in',[('spin',0),('clank',.5),('clank',1.0)])
def _(u,d,k,t):                                                   # crank, crank, wheel spins
    show('bike',(0,2.4,1.2),(0,0,90)); bw1[0].rotation_euler.x=-t*13; bw1[1].rotation_euler.x=-t*3; a=abs(math.sin(t*6.5)); put(noah,(-1.2,4.6,0),12,aR=(58+34*a,-14),aL=(74,4),lean=20+6*a,head=(12,10*math.sin(t*3)),lR=10,lL=-12,drop=.25); held('wrench',noah,rot=(-30,0,0)); B_['spark'].set((u*2)%1,(-.6,2.2,2.4),3.4,8,life=.5); light((1,.6,.2),(-.6,1.8,2.6),500*a); cam_((2.6-1.6*k,-4.6,2.4),(-.3,3,3.0),27,4)
@shot('fixed broken bicycles','garage','in',[('spin',0),('honk',.6)])
def _(u,d,k,t):                                                   # through the spinning wheel, thumbs up
    show('bike',(-1.25,-.6,1.4),(0,0,90)); bw1[0].rotation_euler.x=bw1[1].rotation_euler.x=-t*15; z=ss((u-.45)/.2); put(noah,(.2,3.6,0),0,**mix(dict(aR=(60+20*math.sin(t*14),0),aL=(50,10),lean=16,head=(10,0)),dict(aR=(128,14),aL=(-10,30),lean=-4,head=(-6,-10+8*math.sin(t*6))),z)); cam_((.5+.5*k,-5.4+.5*k,2.5),(.1,2,3.5),29,-5)
@shot('want an Srank shadow','garage','in',[('stamp',.05),('whoosh',.55)])
def _(u,d,k,t):                                                   # swats the S rank away
    f=u-.6; z=ss((f+.12)/.14)-.8*ss((f-.22)/.25); put(noah,(0,2,0),0,**mix(dict(aR=(60,40),aL=(60,40),head=(-10,14*math.sin(t*12)),lean=-8),dict(aR=(92,-44),aL=(-20,30),tw=30,head=(4,-24),lean=8),z)); x=1.0+max(0,f)*16
    show('tagS',(x,.4,5.4+4*max(0,f)),(0,900*max(0,f),0),L(2.4,1,eo(u/.15))) if x<14 else None; cam_((-.5+.4*k,-5.4,3.7),(.3,2,4.3),29,3,hit(f,.1))
@shot('like a wolf','void','void',[('growl',0),('steps',.1)])
def _(u,d,k,t):                                                   # wolf sprints past
    y=8-15*u; g=math.sin(t*17)*40; show('wolf',(-.4+.8*k,y,.5*abs(math.sin(t*8.5))),(0,0,-8),1.35); wolf.children[0].rotation_euler.x=R(8*math.sin(t*17)); [setattr(e.rotation_euler,'x',R(g if i<2 else -g)) for i,e in enumerate(WL_)]; B_['frost'].set(u,(0,y+2,.4),3,5); light((.2,.6,1),(0,y-2,3),900); cam_((2.6,-6.5,1.2),(0,y*.4+1,2.0),25,-6,.04)
@shot('or a shield','void','void',[('slam',.2)])
def _(u,d,k,t):                                                   # shield slams down, Noah braces behind
    f=u-.2; put(noah,(0,2.4,0),0,aR=(80,-10),aL=(80,-10),lean=14,drop=.3,lR=30,lL=-24,head=(4,14*math.sin(t*5))); show('shield',(0,-.2,2.0+max(0,-f)*26),(0,0,6*math.sin(t*3)),1.15); bW.set(f if f>=0 else None,(0,-.2,.3),.5,True,False); light((.2,.6,1),(0,-2,3),800); cam_((-2.4+.6*k,-6.6,2.0),(0,1.5,3.0),27,4,hit(f,.22))
@shot('or even a really','void','void',[('screech',.15),('whoosh',.6)])
def _(u,d,k,t):                                                   # hawk dives over his head, he ducks and looks up
    q=u/d; y=16-26*q; z=5+7*(1-q)**2-1.0*math.sin(3.14*q); f=math.sin(t*15)*(34 if q<.35 else 8); show('hawk',(1.4*math.sin(q*5),y,z+1),(-14+20*q,14*math.sin(q*6),0),1.2); KW[0].rotation_euler.y=R(f); KW[1].rotation_euler.y=R(-f); dk=ss((q-.38)/.14)-ss((q-.75)/.15)
    put(noah,(0,1,0),0,**mix(idle(t,head=(-24,0)),dict(aR=(150,-20),aL=(150,-20),lean=34,drop=.75,lR=60,lL=-30,head=(20,0)),dk)); light((.2,.6,1),(0,y,z),900); B_['frost'].set(u-.5,(0,0,6),3,4); cam_((.8,-6.4,1.7),(0,1.5,4.6),24,5,.03)
@shot('My sister Claire','home','in',[('whoosh',.1),('thud',.55)])
def _(u,d,k,t):                                                   # Claire strides in and rubs his cap
    z=ss(u/.45); q=ss((u-.45)/.2); put(claire,(L(5.5,1.35,z),2.2,0),L(-78,-14,z),1.12,mouth='grin' if q>.5 else 'flat',**mix(walk(t,2.2,36),dict(aR=(112+8*math.sin(t*16),-38),aL=(-6,38),lean=5,head=(6,16)),q)); put(noah,(-1.5,2,0),8,.74,aR=(40*q,30),aL=(30*q,30),head=(14*q,10*math.sin(t*16)*q),side=7*math.sin(t*16)*q,drop=.12*q,lean=4*q); cam_((.2,-6.2+.7*k,2.8),(0,2,3.6),28,-2)
@shot('after our parents vanished','void','void',[('riser',0),('shimmer','vanished')])
def _(u,d,k,t):                                                   # mum and dad dissolve as little Noah runs to them
    f=t-at('vanished')+.05; s_=max(0,min(1,1-f/.5))
    if s_>.02:
        for c,x,r in((mum,-1.7,14),(dad,1.7,-14)): put(c,(x,5+.6*f,max(0,f)*2.4),r,1.1,aR=(95,14),aL=(95,14),lean=8,head=(10,0)); c.root.scale=(1.1*s_,1.1*s_,1.1*(2-s_))
    B_['mote'].set(f,(0,5,3),2.4,-7,(5,1,5)); put(noah,(0,-3.4+4.4*min(u,1.1),0),180,.62,**mix(run(t),dict(aR=(128,14),aL=(128,14),lean=16,lR=20,lL=-20),ss((f+.1)/.2))); light((.7,.6,1),(0,5,4),900*s_+1500*hit(f,1,5)); cam_((1.6-1.0*k,-9.4+1.2*k,1.7),(0,3,3.2),27,-3)
@shot('She had three rules','home','in',[('slam',.35),('slam',.75),('slam',1.15)])
def _(u,d,k,t):                                                   # slap, slap, slap on the fridge
    j=min(2,max(0,int((u-.15)/.4))); ph=((u-.15)%.4)/.4; a=1-ss(ph/.45); put(claire,(-5.3,3.6,0),L(196,206,k),1.1,aL=(104+14*(1-j)-50*a if u<1.35 else 30,-4-24*a),aR=(16,24),lean=10-10*a,tw=-20*a,head=(-4,10*math.sin(t*8)))
    for i in range(3):
        if u>.35+i*.4-.02: s_=1+.25*hit(u-.35-i*.4,1,14); show('rule%d'%i,(-8.1,6.40,7.1-i*1.6),(0,(4,-3,2)[i],0),s_)
    cam_((-9.4+.4*k,-3.4+1.6*k,5.2),(-7.5,6,5.3),29,4,.10*max(hit(u-h,1,9) for h in(.35,.75,1.15)))
@shot('Rule one','lamp','night',[('buzz',.1),('steps',.2)])
def _(u,d,k,t):                                                   # he steps into the light...
    put(noah,(0,8.6-3.2*min(u,1.5),0),0,**walk(t,1.4,26,head=(-14,10*math.sin(t*3)))); show('cone'); light((1,.72,.35),(0,3,9.8),1900+500*(math.sin(t*47)>.7)); shade.put(.02,(0,8.6-3.2*min(u,1.5),0),0,1.0,0,0); cam_((2.2-1.0*k,-5.6,1.0),(0,4.6,4.6),25,-4)
@shot('streetlamps at night','lamp','night',[('rise',0),('whoosh',.75)])
def _(u,d,k,t):                                                   # ...his shadow lunges, Claire yanks him out
    g=ss((u-.7)/.25); z=eo(u/.45); show('cone'); shade.put(max(.05,z),(0,6.6,0),0,1.9,12*z,0,t,aR=(110*z+10*math.sin(t*18),10),aL=(110*z+10*math.sin(t*15),10),lean=18*z,head=(16,0)); aS.set(z>.3,(0,6.6,0),t,1.1); put(noah,(-5.5*g,2.6-1.5*g,.5*math.sin(3.14*g)),30*g,aR=(40+90*g,50),aL=(40+60*g,40),lean=-10-22*g,lR=30*g,lL=-26*g,head=(-8,24)); put(claire,(-3.0-4.6*g,1.4-1.6*g,0),L(60,-60,g),1.1,wide=1.25,aR=(92,20),aL=(92,-14),lean=10-26*g,lR=-30,lL=30); light((1,.72,.35),(0,3,9.8),1900); cam_((1.6,-7.6,1.6),(-.6,4,4.4),24,6,hit(u-.35,.14))
@shot('Rule two','class','in',[('beep',.2),('beep',.5),('beep',.8)])
def _(u,d,k,t):                                                   # scanner works down the row
    put(stu[5],(L(-4.6,-2.3,ss(u/1.1)),-6.8,0),66,1.1,aR=(92+5*math.sin(t*9),-8),aL=(20,14),lean=8,**{}); P['scan'].parent=None; held('scan',stu[5],rot=(-90,0,0)); sb.rotation_euler.x=R(26*math.sin(t*9)); [put(stu[i],(x,-6.6 if i else -6.9,0),L(60,20,k) if i==0 else -8,.96,**idle(t,i,head=(10,20*math.sin(t*3+i)))) for i,x in((0,-5.6),(2,4.2))]; put(noah,(1.9,-6.4,0),-26,**idle(t,head=(4,-14),aR=(30,-20),aL=(40,-30),lean=-6-6*k)); light((.1,1,.4),(0,-8.2,4),420); cam_((1.0-1.0*k,-11.6,3.6),(-.7,-6.6,4.0),21,-3)
@shot('measure your shadow','class','in',[('beep',.05),('smash',.55),('zap',.6)])
def _(u,d,k,t):                                                   # he swats it before it reads him
    f=u-.55; z=ss((f+.13)/.13); put(stu[5],(-2.6-.8*ss(f/.3),-6.6,0),72,1.1,aR=(92-60*ss(f/.2),-8),aL=(20+70*ss(f/.2),30),lean=8-24*ss(f/.25),head=(-14*ss(f/.2),0)); put(noah,(1.7,-6.4,0),-48,aL=(20,20),aR=(L(40,100,z),L(50,-4,z)),tw=L(-30,24,z),lean=8*z,lR=-16*z,lL=22*z,head=(0,-10)); p=(-.4+2*max(0,f),-6.9-3*max(0,f),4.2+7*max(0,f)-10*max(0,f)**2); show('scan',p,(-90+700*max(0,f),300*max(0,f),70)); B_['spark'].set(f,(-.4,-6.9,4.2),5); bO.set(f if f>=0 else None,(-.4,-7,4.2),.3,False,False); cam_((-.5+.4*k,-11.6,3.2),(-.5,-6.6,4.1),21,5,hit(f,.16))
@shot('Rule three','lamp','night',[('freeze',.15)])
def _(u,d,k,t):                                                   # ice grows off his shadow
    z=eo((u-.1)/.7); put(noah,(0,1,0),0,**mix(idle(t),dict(aR=(56+4*math.sin(t*40),26),aL=(56,26),head=(26,10*math.sin(t*5)),lean=8,side=2*math.sin(t*38),drop=.1),z)); show('ice',(0,1,0),(0,0,20),(.3+.8*z,.3+.8*z,max(.02,z))); shade.put(.02,(0,1,0),0,1.1,0,0); B_['frost'].set(u-.1,(0,1,.4),2.2,-1.5,(5,5,.5)); light((.3,.8,1),(0,-1.2,.8),900*z); cam_((1.5-1.2*k,-6.2+.8*k,.9),(0,1,3.0),25,-6)
@shot('run home immediately','street','night',[('steps',0),('whoosh',.1)])
def _(u,d,k,t):                                                   # sprint
    y=20-13*u; put(noah,(.6*math.sin(t*2),y,0),0,**run(t,head=(-6,0))); shade.put(1,(-.2,y+4.2,0),0,1.5,9,1,t,lean=20,aR=(100+8*math.sin(t*12),10),aL=(100,10)); aS.set(True,(-.2,y+4.2,0),t,1); cam_((-1.8,y-7.4,1.1),(0,y,3.7),25,6*math.sin(t*3),.07)
@shot('Don’t look back','street','night',[('heart',0),('heart',.4)])
def _(u,d,k,t):                                                   # head starts to turn... snaps front
    y=10-13*u; q=ss((u-.1)/.35)-ss((u-.62)/.1); put(noah,(0,y,0),0,**run(t,head=(-4,64*q),tw=20*q)); shade.put(1,(.9,y+3.0,0),0,1.45,10,1,t,lean=14); light((.45,.25,1),(1.4,y+1,5),600); cam_((-.5,y-3.5,4.0),(0,y,4.4),32,-5,.06)
@shot('I thought she was','home','in',[('tick',0),('whoosh',.8)])
def _(u,d,k,t):                                                   # Claire guards the window with a frying pan
    z=ss((u-.75)/.18); put(claire,(1.7,7.0,0),L(172,20,z),1.1,wide=1.3,mouth='flat',op=.5*z,aR=(L(70,140,z)+4*math.sin(t*30)*z,L(14,24,z)),aL=(L(96,60,z),20),lean=L(14,-6,z),drop=.35*(1-z),head=(0,L(24*math.sin(t*6),0,z)),lR=20*z,lL=-20*z); held('pan',claire,rot=(0,0,0)); put(noah,(-1.9,4.4,0),L(170,24,ss((u-1.1)/.25)),**idle(t,head=(0,18*math.sin(t*3)))); cam_((.6-.4*k,-3.0+.5*k,3.2),(.1,6,4.0),27,3)
@shot('All older guardians','home','in',[('whoosh',.25),('clang',.62)])
def _(u,d,k,t):                                                   # she swings at a moth, he shrugs
    f=u-.6; z=ss((f+.16)/.18); q=ss((u-.85)/.25); put(claire,(2.3,3.6,0),L(-34,-8,z),1.1,mouth='flat',op=.8*(1-q),wide=1.3,aR=(L(150,60,z),L(40,-50,z)),aL=(-20,40),tw=L(-44,46,z),lean=12*z,lR=26,lL=-26); held('pan',claire); put(noah,(-1.7,1.2,0),6,aR=(48*q,46*q+6),aL=(48*q,46*q+6),head=(6-4*q,L(-20,0,q)+14*math.sin(t*7)*q),drop=.55*(ss((f+.15)/.1)-ss((f-.12)/.14)),side=5*q); bW.set(f if f>=0 else None,(.6,1.8,5.6),.22,False,False); cam_((.2,-6.4+.6*k,3.2),(.2,2,4.1),28,-4,hit(f,.1))
@shot('I had one best friend','hall','in',[('skid',.1),('honk',.6)])
def _(u,d,k,t):                                                   # Toby slides in
    z=eo(u/.5); q=ss((u-.5)/.15); put(toby,(L(9,0,z),1,.0),L(-70,0,q),.84,mouth='grin',op=.6*q,**mix(dict(lean=-24,lR=40,lL=10,aR=(30,60),aL=(30,60)),dict(aR=(158+10*math.sin(t*18),30),aL=(158,30),lR=-14,lL=14,drop=-.8*abs(math.sin(min(1,(u-.5)/.6)*3.14)),head=(-8,10*math.sin(t*9))),q)); put(noah,(-2.7,4,0),L(-40,-14,z),**idle(t,1,aR=(8,10),aL=(110*q,14))); B_['crumb'].set(u-.05,(3,1,.2),1.6,8,(5,.5,.2)); cam_((1.0-.8*k,-6.0,1.6),(-.5,2,3.3),26,4)
@shot('Toby was loud','hall','in',[('honk',0),('boing','short')])
def _(u,d,k,t):                                                   # LOUD. short.
    h=at('short')-.08; f=t-h; n=f<0; o=talk(t,30); put(toby,(.9,.6,0),-8 if n else 0,.84,mouth='flat',op=1.0*o if n else .1,wide=1.25,aR=(120 if n else 10,50),aL=(120 if n else 10,50),lean=-10 if n else 0,head=(-16 if n else -24,20*math.sin(t*14) if n else 24)); put(noah,(-2.3,1.8,0),16 if n else 12,aL=(150,10) if n else (92,-6),aR=(150,-24) if n else (10,8),lean=-10 if n else 6,side=-8 if n else 0,head=(4,12) if n else (18,-24)); 
    if n: cam_((.9,-4.0+.4*u,3.2),(-.1,1,3.6),29,-6,.05*o)
    else: cam_((-.2,-7.4,2.6),(-.4,1,3.4),30,0,hit(f,.08))
@shot('and always carried','hall','in',[('rustle',.1),('crunch',.9),('crunch',1.3)])
def _(u,d,k,t):                                                   # chips out of the pocket, into the mouth
    z=back(u/.3); m=ss((u-.6)/.2)*(.5+.5*math.sin(t*11)); put(toby,(0,.6,0),4,.84,mouth='grin' if m<.5 else 'flat',op=.9*m,aL=(L(0,82,z),L(20,-6,z)),aR=(L(10,56+46*m,ss((u-.45)/.15)),-26*ss((u-.45)/.15)+4),head=(6-10*m,8*math.sin(t*6)),lean=4); p=hand(toby,True,-2.0); show('chips',(p.x,p.y-.1,p.z+.35),(-8,6*math.sin(t*9),-6),.95); B_['chip'].set((u-.1)%.7,tuple(hand(toby,True,-2.0)+Vector((0,-.2,.9))),1.2,7,life=.55); cam_((-.6+.7*k,-6.0+.5*k,2.9),(.25,.6,3.0),30,-4)
@shot('He once tried to eat','pool','day',[('splash',0),('splash',.6),('crunch',1.0)])
def _(u,d,k,t):                                                   # one-armed crawl, chip in the other
    a=t*6; y=9-5*u; put(toby,(0,y,-2.4+.25*math.sin(t*5)),0,.84,mouth='grin',op=.7*abs(math.sin(t*9)),aR=(100+80*math.sin(a),20+20*math.cos(a)),aL=(128+8*math.sin(t*9),-30),lean=26,head=(-30,8*math.sin(t*4)),lR=40*math.sin(t*13),lL=-40*math.sin(t*13)); p=hand(toby,True,-2.1); show('onechip',tuple(p),(40,0,20*math.sin(t*9)),1.5); B_['water'].set((t*2.2)%1,(-1.4,y-1,.2),3.0,9,(1.5,1.5,.1),life=.8); WATER.inputs['Location'].default_value=(t*.25,t*.5,0); cam_((1.6-1.0*k,y-6.0,1.5),(0,y,2.0),27,5*math.sin(t*2),.05)
@shot('and nearly lost both','pool','day',[('splash',.05),('glug',.4),('glug',.8),('pop',1.7)])
def _(u,d,k,t):                                                   # glug... only the chip bag stays dry
    s_=ss(u/.7); up=ss((u-1.6)/.18); put(toby,(0,3,L(-1.6,-5.4,s_)+3.4*up),0,.84,mouth='flat',op=1,wide=1.35,aR=(172+8*math.sin(t*20),14+10*math.sin(t*15)),aL=(172+5*math.sin(t*9),8),head=(-20,10*math.sin(t*20)),side=9*math.sin(t*12)); p=hand(toby,True,-2.2); show('chips',(p.x,p.y-.2,max(p.z+.5,.9)),(0,10*math.sin(t*10),0),1.05); B_['water'].set(u-.1 if u<1.5 else u-1.62,(0,3,.2),5.5,11,(1.5,1.5,.2)); WATER.inputs['Location'].default_value=(t*.2,t*.4,0); cam_((1.4-.6*k,-4.6+.5*k,2.4),(0,3,1.7),29,-4,.05)
@shot('Then there was Maya','class','in',[('swish',.15),('ping',.5)])
def _(u,d,k,t):                                                   # Maya looks up from the front row
    z=ss((u-.4)/.18); put(maya,(0,-.9+4.6,0),180,.94,wide=1+.2*z,aR=(66+8*math.sin(t*22)*(1-z)+60*z,-20),aL=(64,-8),lean=L(24,2,z),head=(L(30,-6,z),L(0,-14,z)),drop=.9,lR=80,lL=80); [put(stu[i],(x,y,0),180,.94,**dict(idle(t,i*2),drop=.9,lR=80,lL=80,head=(16*math.sin(t+i),20*math.sin(t*1.5+i)))) for i,x,y in((0,-6.5,-1.9),(1,6.5,-1.9),(3,-6.5,3.6),(4,0,-7.4))]; show('book0',(0,5.4,2.95),(0,0,180)); held('pencil',maya,rot=(20,0,0),scale=.7); cam_((1.9-1.4*k,11.2-1.2*k,3.8),(0,3.7,3.6),29,-3)
@shot('Maya sat in the','class','in',[('slam',.5),('slam',.95),('slam',1.4)])
def _(u,d,k,t):                                                   # three notebooks slam down, sheets fly
    j=sum(u>h for h in(.5,.95,1.4)); a=max(hit(u-h,1,8) for h in(.5,.95,1.4)); put(maya,(0,3.7,0),180,.94,wide=1.2,mouth='grin' if j==3 else 'flat',aR=(L(70,130,1-a if j<3 else 0),-10),aL=(L(70,130,1-a if j<3 else 0),-10),lean=14*a,head=(6-8*(j==3),12*math.sin(t*5)),drop=.35)
    for i,h in enumerate((.5,.95,1.4)):
        if u>h-.14: show('book%d'%i,(0,5.5,2.95+i*.3+max(0,h-u)*20),(0,0,180+(8,-10,5)[i]),1.1)
    B_['sheet'].set(u-.95,(0,5.5,3.6),3.4,5,bias=(0,-3.5,1),life=1.6); cam_((-2.0+1.0*k,10.4,4.6),(0,4,3.9),30,4,.10*a)
@shot('sketches of ancient','', 'in',[('swish',0),('rise',.3)])
def _(u,d,k,t):                                                   # the drawings move
    show('page',(0,0,0),(0,2*math.sin(t),0)); [setattr(e,'rotation_euler',Euler((0,R(8*math.sin(t*7+i*2)),0))) for i,e in enumerate(pf)]; [setattr(e.location,'z',-.4+(i==1)*.5+.22*abs(math.sin(t*5+i))) for i,e in enumerate(pf)]; pf[1].scale=(1+.45*ss((u-.4)/1.2),)*3; show('pencil',(2.4+.5*math.sin(t*16),-.4,-1.6+.7*math.sin(t*11)),(30,38,0),1.6); cam_((.8-1.0*k,-9.6+3.6*k,-.4),(0,0,.4),32,5-6*k)
@shot('And then there was Kade','hall','in',[('steps',0),('boom',.15)])
def _(u,d,k,t):                                                   # the hallway splits for him
    y=13-5.2*u; put(kade,(0,y,0),0,1.04,mouth='grin',**walk(t,1.6,28,head=(-8,10*math.sin(t*2.2)),side=5*math.sin(t*10))); [put(stu[i],(L(1.6,5.0,ss((u-.05-.08*i)/.25))*(1 if i%2 else -1),9-3.0*(i//2)-1,0),(-70 if i%2 else 70),.96,wide=1.3,aR=(60,34),aL=(60,34),lean=-14,head=(0,(-1 if i%2 else 1)*20)) for i in range(4)]; aK.set(True,(0,y,0),t,.7); cam_((1.0-.8*k,-1.8,1.1),(0,y-1,4.0),25,-4)
@shot('Kade had already turned','hall','in',[('whoosh',.1),('fire',.8),('zap',.85)])
def _(u,d,k,t):                                                   # snap: flame in his palm
    z=ss(u/.3); f=u-.8; put(kade,(0,3,0),10,1.04,mouth='grin',op=.35*talk(t),aR=(L(10,104,z),-8),aL=(10,30),tw=-10*z,head=(-8,-16+14*math.sin(t*3)),lean=-6); p=hand(kade,False,-2.3); 
    if f>0: aK.set(True,(p.x,p.y,p.z),t,.6); aK.root.scale=(.42,.42,.5*eo(f/.2)); [setattr(q[0],'hide_render',True) for q in aK.st.o]
    hide(aK.ring,True); B_['spark'].set(f,tuple(p),4,3); light((1,.4,.05),(p.x,p.y-.6,p.z+1),1100*ss(f/.1)); cam_((-1.5+.6*k,-3.0,3.4),(-.2,3,4.5),29,5)
@shot('His shadow was a giant','hall','in',[('fire',0),('roar',.45)])
def _(u,d,k,t):                                                   # the lion
    z=eo(u/.5); q=ss((u-.4)/.2); put(kade,(-1.9,1.2,0),4,1.04,mouth='grin',aR=(40,50),aL=(96*q,46),lean=-8,head=(-12,8)); lion.put((.9,6.4,0),0,L(.2,1.62,z),t,q*(.75+.25*math.sin(t*30)),0,0,8*math.sin(t*2)); aK.set(True,(.9,6.6,0),t,1.3); bO.set(u-.42 if u>.42 else None,(.9,4,.4),.7,True); cam_((1.8-.8*k,-6.6,1.1),(.1,4.2,4.9),24,-5,.05+hit(u-.42,.2))
@shot('Srank Which meant','hall','in',[('stamp',.08),('roar',.2)])
def _(u,d,k,t):                                                   # S
    put(kade,(-2.2,3.2,0),14,1.04,mouth='grin',aR=(20,46),aL=(20,46),head=(-14,0),lean=-6); lion.put((2.2,5.4,0),-10,1.2,t,.55); tag('S',(0,-.4,5.6),u-.06); P['tagS'].scale=tuple(1.45*q for q in P['tagS'].scale); bO.set(u-.08 if u>.08 else None,(0,0,5.6),.4,False,False); cam_((.2,-7.0+.5*k,3.6),(0,1,4.6),27,3,hit(u-.08,.2))
@shot('he basically owned','hall','in',[('bang',.25),('growl',.5)])
def _(u,d,k,t):                                                   # locker slam, everyone shrinks
    f=u-.25; z=ss((f+.12)/.12); put(kade,(2.4,2.4,0),58,1.04,mouth='flat',op=.7*talk(t),aL=(L(130,92,z),4),aR=(10,20),lean=12*z,tw=-20*z,head=(4,-30)); put(stu[3],(4.9,1.0,0),-60,.92,wide=1.35,aR=(120,-20),aL=(120,-20),drop=.5,lR=40,lL=30,side=4*math.sin(t*30)); [put(stu[i],(-5.0,y,0),80,.94,wide=1.3,aR=(50,30),aL=(50,30),lean=-12,side=2*math.sin(t*26+i)) for i,y in((0,1.6),(1,5),(5,8.4))]; lion.put((-1.2,9-3.4*u,0),14,1.15,t,.15,.6,0,20*math.sin(t*2)); bO.set(f if f>=0 else None,(5.9,2.0,4.4),.2,False,False); cam_((-1.0+.5*k,-6.6,2.4),(1.0,3,4.0),25,-5,hit(f,.18))
@shot('On the morning of my','street','day',[('steps',0),('freeze',.9)])
def _(u,d,k,t):                                                   # sneakers, frost in each footprint
    y=4-1.9*u; put(noah,(5.2,y,.3),0,**walk(t,1.25,30)); z=eo((u-.7)/1.0); show('ice',(5.2,y+.2,.32),(0,0,40),(.15+.75*z,.15+.75*z,max(.01,.25*z))); B_['frost'].set((t*1.4)%1,(5.2,y,.4),1.6,-1,(3,3,.2),life=.9); cam_((3.2+.6*k,y-4.6,.9),(5.2,y,1.15),27,-5)
@shot('sneakers started freezing','street','day',[('freeze',0),('crack',.5),('crack',.8)])
def _(u,d,k,t):                                                   # CRACK - ice erupts round his feet
    z=back((u-.25)/.3); put(noah,(5.2,1,.3),0,aR=(60,46),aL=(60,46),lR=4,lL=-4,lean=-10+3*math.sin(t*30),head=(30,0),drop=.12); show('ice',(5.2,1,.32),(0,0,70),(1.05,1.05,max(.05,z))); bW.set(u-.3 if u>.3 else None,(5.2,1,.6),.35,True,False); B_['frost'].set(u-.3,(5.2,1,.6),5,5); light((.3,.85,1),(5.2,-1,1),700); cam_((6.8,-4.2,3.8-2.4*k),(5.2,1,1.9),26,6,hit(u-.3,.14))
@shot('Not normal cold','street','day',[('freeze',0)])
def _(u,d,k,t):                                                   # shivering, breath
    put(noah,(5.2,1,.3),L(-14,10,k),mouth='grit',aR=(84,-44),aL=(80,-44),side=3*math.sin(t*46),head=(10+3*math.sin(t*41),12*math.sin(t*5)),lean=8,drop=.1); show('ice',(5.2,1,.32),(0,0,70)); B_['frost'].set((t*1.5)%1,(5.2,.1,4.3),.45,-.4,bias=(.3,-1.3,.1),life=.7); cam_((4.2+.8*k,-3.6+.4*k,4.2),(5.2,1,4.4),32,-3)
@shot('like I was standing','street','day',[('skid',.1),('whoosh',.4),('thud',1.2)])
def _(u,d,k,t):                                                   # legs go, arms windmill
    s_=ss(u/.2)*(1-ss((u-1.1)/.15)); q=ss((u-1.02)/.18); put(noah,(5.2+.5*math.sin(t*6),1,.3-1.5*q),6,lR=50*math.sin(t*19)*s_+84*q,lL=-50*math.sin(t*19)*s_+76*q,aR=(100+90*math.sin(t*15)*s_,40),aL=(100-90*math.sin(t*15)*s_,40),lean=22*math.sin(t*9)*s_-16*q,side=12*math.sin(t*7)*s_,head=(0,20*math.sin(t*8))); show('ice',(5.2,1,.32),(0,0,10),(1.7,1.7,.12)); B_['frost'].set(u-1.15,(5.2,1,.5),4,7); cam_((6.4-1.4*k,-6.0,1.8),(5.2,1,3.0),26,8*math.sin(t*3),hit(u-1.15,.14))
@shot('At lunch Kade shoved','yard','day',[('steps',0),('shove','shoved'),('skid','shoved')])
def _(u,d,k,t):                                                   # the shove
    f=t-at('shoved')-.08; z=ss((f+.12)/.12); put(kade,(-2.0+1.2*z,6.6-1.2*z,0),L(-20,0,z),1.04,mouth='flat',op=.5,**mix(walk(t,2.2,34),dict(aR=(92,0),aL=(92,0),lean=26,lR=-30,lL=30),z)); g=max(0,f); y=3.6-7*min(g,.45)+0*g; put(noah,(0,y,.25*abs(math.sin(min(1,g/.45)*3.14))),6*math.sin(g*9),mouth='grit' if f>0 else '',**mix(walk(t,1.6,24),dict(aR=(70+60*math.sin(t*17),44),aL=(80-60*math.sin(t*17),44),lean=34-20*g,lR=44*math.sin(t*15),lL=-44*math.sin(t*15),head=(-12,0)),ss(f/.1))); B_['crumb'].set(f-.1,(0,y,.2),2,8); [put(stu[i],(x,y_,0),r,.96,**idle(t,i)) for i,x,y_,r in((0,-6,8,20),(1,6.2,7,-25),(2,5,11,-10))]; cam_((2.2-.8*k,-7.2,1.3),(0,3,3.6),25,-4,hit(f,.2))
@shot('Let’s see what','yard','day',[('whoosh',.1),('laugh',1.2)])
def _(u,d,k,t):                                                   # "Let's see what the bike boy gets!"
    h=at('he laughed'); lf=t>h; o=talk(t); z=ss(u/.18); put(kade,(0,5,0),4,1.04,mouth='grin' if lf else 'flat',op=(.6+.4*math.sin(t*26)) if lf else o,aR=(L(20,88,z)+6*math.sin(t*9) if not lf else 60,L(20,-10,z) if not lf else -30),aL=(20 if not lf else 54,34 if not lf else -30),lean=(10*o) if not lf else -14+8*abs(math.sin(t*13)),head=(4 if not lf else -20+9*math.sin(t*26),12*math.sin(t*4)),lR=-12,lL=14); [put(stu[i],(x,8,0),0,.96,mouth='grin',op=.5*lf*abs(math.sin(t*12+i)),**idle(t,i)) for i,x in((1,-4),(4,4.2))]; cam_((-.9+.7*k,-1.2+.5*k,3.6),(0,5,4.5),30,-5,.015)
@shot('His flaming lion shadow','yard','day',[('fire',0),('roar',.3)])
def _(u,d,k,t):                                                   # lion over the crowd, over Noah
    z=eo(u/.4); q=ss((u-.25)/.2); put(kade,(-3.3,5,0),0,1.04,mouth='grin',aR=(60,60),aL=(60,60),lean=-10,head=(-10,0)); lion.put((-.4,10.5,0),0,L(.4,2.1,z),t,q*(.8+.2*math.sin(t*31))); aK.set(True,(-.4,10,0),t,1.7); put(noah,(2.3,.6,0),176,aR=(70+4*math.sin(t*30),38),aL=(60,38),lean=-14*q,lR=24*q,lL=-20*q,head=(-10,0)); bO.set(u-.3 if u>.3 else None,(.8,7,1),.6,True); cam_((-1.6+.6*k,-6.6,1.2),(0,7,5.6),23,5,.06+hit(u-.3,.16))
@shot('while everybody pulled out','yard','day',[('click',.25),('click',.45),('click',.7),('click',.95)])
def _(u,d,k,t):                                                   # phones up
    for i in range(6): z=back((u-.1-.12*i)/.22); x=(i-2.5)*1.9; put(stu[i],(x,4.8+abs(i-2.5)*-.35,0),-x*3,.96,mouth='grin' if i%2 else 'flat',op=.4*abs(math.sin(t*11+i)),aR=(L(4,112,z)+3*math.sin(t*7+i),-10*z),aL=(8+90*z*(i%3==0),10),head=(0,8*math.sin(t*3+i)),drop=-.12*abs(math.sin(t*8+i))); phoneon(i)
    put(noah,(1.7,-.2,0),180,aR=(30,40),aL=(30,40),head=(0,44*math.sin(t*4)),lean=-4,side=4*math.sin(t*4)); cam_((-1.6+1.0*k,-7.2,3.9),(0,3.6,3.7),25,3)
@shot('I didn’t want to fight','yard','day',[('heart',.1),('heart',.6)])
def _(u,d,k,t):                                                   # hands up, no
    put(noah,(0,-.2-.5*u,0),180,mouth='grit',aR=(96+4*math.sin(t*13),26),aL=(96+4*math.sin(t*12),26),head=(4,22*math.sin(t*9)),lean=-6,lR=14*math.sin(t*8),lL=-14*math.sin(t*8)); [put(stu[i],(x,3.6,0),180+x*3,.96,aR=(112,-8)) for i,x in((0,-3.4),(3,3.6))]; [phoneon(i) for i in(0,3)]; cam_((1.2-.9*k,6.6-.4*k,3.9),(0,-.4,4.1),29,-3)
@shot('I stepped back into','yard','day',[('steps',0),('hush','shade')])
def _(u,d,k,t):                                                   # over the line, sunlight slides off him
    q=u/d; y=.8-4.4*ss(q*1.1); a=math.sin(t*10)*22; z=ss((-1.2-y)/1.6); amb('day',1-.45*z); put(noah,(0,y,0),180,aR=(30,24),aL=(30,24),lR=a,lL=-a,lean=-6,head=(10,12*math.sin(t*4)),drop=.06*abs(math.sin(t*10))); shade.put(.02,(0,y,0),180,1.1,0,0); cam_((2.7-1.0*k,5.2,1.0),(0,y,3.0),27,-5) if False else cam_((3.0-.6*k,6.2-2.2*k,1.0),(0,y,2.7),25,4)
@shot('And that’s when my','yard','day',[('riser',0),('rip','tore'),('boom','tore')])
def _(u,d,k,t):                                                   # it rips itself off the concrete
    f=t-at('tore')+.05; z=eo(f/.55); w_=.03*(1+math.sin(t*40))*(f<0)*k; amb('day',.62-.2*z); put(noah,(0,-3.2,0),180,mouth='grit',aR=(50+50*z,46),aL=(50+50*z,46),lean=16*z+4,lR=-20*z,lL=16*z,drop=.25*z,head=(16,L(30,0,z))); shade.put(max(.02+w_,back(z) if f>0 else 0),(0,-4.2,0),180,1.75,0,ss((f-.4)/.2),t,aR=(20+120*z*(1-ss((f-.4)/.3)),40),aL=(20+120*z*(1-ss((f-.4)/.3)),40)); B_['crumb'].set(f,(0,-5.5,.3),7,10,(3,5,.2)); bW.set(f if f>=0 else None,(0,-5.2,.3),.45,True); aS.set(f>.1,(0,-5.4,0),t,1.2); cam_((1.6-.8*k,5.0,1.1),(0,-4,L(2.2,5.0,z)),24,5,.03*k*(f<0)+hit(f,.26))
@shot('It didn’t rise like','yard','day',[('whoosh',0),('hush',.7)])
def _(u,d,k,t):                                                   # Noah turns; it only tilts its head
    amb('day',.5); put(noah,(1.3,-1.8,0),L(170,20,ss(u/.5)),aR=(40,36),aL=(40,36),lean=-8,head=(-14,0),lR=16*math.sin(t*6)*(1-k),lL=-16*math.sin(t*6)*(1-k)); shade.put(1,(-.7,-6.4,0),180,1.7,0,1,t,head=(6,0),side=8*ss((u-.7)/.5),aR=(6,9),aL=(6,9)); aS.set(True,(-.6,-6.4,0),t,1.0); cam_((3.0-2.0*k,3.6-.6*k,1.6),(-.2,-5,5.0),24,-4)
@shot('It just stood behind','yard','day',[('boom',.1)])
def _(u,d,k,t):                                                   # tall. pitch black.
    amb('day',.45); put(noah,(0,-2.2,0),180,aR=(16+3*math.sin(t*22),12),aL=(16,12),head=(6,18*math.sin(t*2.6)),lean=2); shade.put(1,(0,-6.0,0),180,L(1.7,2.15,k),0,1,t,aR=(8+22*k,10+16*k),aL=(8+22*k,10+16*k),head=(12,0)); aS.set(True,(0,-6,0),t,1.4); B_['mote'].set((t*.7)%1.4,(0,-6,1),1.2,-3,(6,2,4)); cam_((.9-.9*k,5.6-1.4*k,.9),(0,-4.4,5.6),22,3)
@shot('with a cracked silver','yard','day',[('shimmer',0),('crack',.5)])
def _(u,d,k,t):                                                   # orbit the crown
    amb('day',.45); shade.put(1,(0,-6,0),180,2.0,0,1.25,t,head=(10*math.sin(t*2),12*math.sin(t*1.6))); a=R(80-70*k); light((.7,.75,1),(2,-3,13),900); B_['mote'].set((t*.8)%1.4,(0,-6,11),1.0,-1.5,(3,3,2)); cam_((5.6*math.cos(a),-6+5.6*math.sin(a),11.6),(0,-6,11.9),34,-6+8*k)
@shot('For one second the','yard','day',[('drone',0),('hush',.4)])
def _(u,d,k,t):                                                   # daylight drains off the yard
    z=ss((u-.2)/1.3); amb('day',1-.80*z); shade.put(1,(0,-6,0),180,2.2,0,1,t,aR=(10+60*z,20+50*z),aL=(10+60*z,20+50*z)); aS.set(True,(0,-6,0),t,1.0+1.0*z); put(noah,(0,-2.2,0),180,aR=(20+20*z,20),aL=(20+20*z,20),head=(-16*z,20*math.sin(t*2))); put(kade,(-3.2,3.4,0),160,1.04,aR=(20+60*z,34),aL=(30,34),lean=-10*z,lR=20*z,lL=-16*z); lion.put((3.8,5.4,0),176,1.25*(1-.12*z),t,.3*(1-z),0,.25*z); [put(stu[i],(x,6.4,0),180-x*4,.96,aR=(112,-8),aL=(30,20),head=(-24*z,20*math.sin(t*3+i)),lean=-10*z) for i,x in((0,-6.4),(1,-1.0),(2,1.6),(5,6.8))]; [phoneon(i) for i in(0,1,2,5)]; cam_((1.0-1.4*k,13.4-1.4*k,6.6-1.2*k),(0,-2,4.4),24,-3)
@shot('it just stopped reaching','yard','day',[('boom',.1)])
def _(u,d,k,t):                                                   # looking up, black ring closing
    amb('day',.2); put(noah,(0,-2.2,0),L(200,160,k),aR=(70,44),aL=(70,44),head=(-26,20*math.sin(t*3)),lean=-10); shade.put(1,(0,-5.4,0),180,2.0,0,1,t,aR=(90+6*math.sin(t*3),60),aL=(90+6*math.sin(t*3),60),lean=12); aS.set(True,(0,-3.6,0),t,2.0); light((.4,.25,1),(0,0,1.5),700); B_['mote'].set((t*.9)%1.4,(0,-2,.5),1.6,-6,(8,6,1)); cam_((-1.4+1.0*k,3.2,.8),(0,-3,4.9),24,7-5*k,.03)
@shot('Every phone screen went','yard','day',[('zap',.18),('zap',.34),('zap',.5)])
def _(u,d,k,t):                                                   # blink, blink, dead
    amb('day',.26)
    for i in range(6): h=.18+.07*((i*5)%6); x=(i-2.5)*1.9; z=ss((u-h-.15)/.2); on=u<h and (u<h-.15 or math.sin(t*90)>0); put(stu[i],(x,4.4,0),180+x*4,.96,wide=1.3,mouth='flat',op=.6*z,aR=(112-24*z+18*math.sin(t*26+i)*z,-8),aL=(10+90*z,-12*z+8),head=(16*z,10*math.sin(t*18+i)*z),lean=8*z); phoneon(i,on)
    light((.5,.8,1),(0,6.4,4.4),1300*max(0,1-u/1.0)); cam_((.3+1.2*k,12.2-1.2*k,4.3),(0,4,3.8),25,-3,.02)
@shot('screen went black','yard','day',[('clank',.16),('zap',.46),('zap',.55),('slam','black')])
def _(u,d,k,t):                                                   # the reference phone: drops, bounces, glitches, dies
    f=t-at('black',at('screen went'))-.13; amb('day',.24); q=min(1,(u+.12)/.28); hop=.4*abs(math.sin(math.pi*min(1,max(0,u-.16)/.18)))*(u<.34); z=L(4.6,.17,q*q)+hop; on=f<0 and not(.47<u<.50 or .555<u<.585)
    hero_phone('yard',(.15,1.5,z),(L(40,-90,q)+22*hop,L(-50,0,q),L(60,-8,q)),on,t); put(stu[2],(.5,4.6+.5*ss((u-.3)/.3),0),0,.96,wide=1.3,mouth='flat',op=.7,lean=-6*ss((u-.3)/.3),aR=(30,40),aL=(30,40),lR=14*math.sin(t*9),lL=-14*math.sin(t*9))
    light((.05,.8,1),(.15,1.5,1.9),(230+90*math.sin(t*40)*(u>.3))*on+4); cam_((.9-.5*k,-2.4+.5*k,6.4-.5*k),(.15,2.2,.6),38,-7+4*k,.10*hit(u-.16,1,7)+.05*hit(f,1,6))
@shot('Kade’s flaming lion','yard','day',[('whimper',.25),('shrink',.9)])
def _(u,d,k,t):                                                   # giant to...
    z=ss((t-at('shrank')+.25)/.55); amb('day',.34); lion.put((.8,5.0,0),L(170,196,k),L(1.7,.26,z),t,0,0,1-.4*z,16*math.sin(t*16)*(1-z)); put(kade,(-2.6,5.6,0),150,1.04,wide=1.35,mouth='flat',op=.4,aR=(70,46),aL=(60,46),lean=-12,head=(L(-24,24,z),-40),lR=16,lL=-12); B_['spark'].set(t-at('shrank'),(.8,5,2.4),5,-2); cam_((1.0-.8*k,19.5-7.5*k,L(2.4,2.2,k)),(-.5,5,L(4.6,2.3,z)),26,4,.03)
@shot('to the size of','yard','day',[('meow',.35)])
def _(u,d,k,t):                                                   # ...housecat, hiding behind his leg
    amb('day',.4); z=ss(u/.4); put(kade,(-.8,5.0,0),168,1.04,wide=1.3,aR=(16,16),aL=(24,24),head=(34,-14),lean=10,lR=6*math.sin(t*20)*0,lL=8); lion.put((L(1.8,.75,z),L(6.8,5.2,z),0),L(120,190,z),.27,t,.3*(u>.4)*abs(math.sin(t*9)),1-z,.45,20*math.sin(t*14)); cam_((1.6-.5*k,9.4-.5*k,1.1),(.1,5,1.6),30,-5)
@shot('Kade dropped his grin','yard','day',[('thud',.35)])
def _(u,d,k,t):                                                   # the grin dies
    amb('day',.42); z=ss((u-.3)/.12); put(kade,(0,5,0),180,1.04,mouth='grin' if z<.5 else 'flat',wide=1+.35*z,head=(4+6*z,-8+2*math.sin(t*30)*z),lean=-10*z,aR=(L(50,14,z),L(-30,14,z)),aL=(L(50,14,z),L(-30,14,z)),side=1.6*math.sin(t*34)*z); light((.4,.25,1),(1,8,5),130); cam_((.6-.5*k,8.8-.9*k,4.4),(0,5,4.75),34,3-3*k)
@shot('Bro what is','yard','day',[('steps',.3)])
def _(u,d,k,t):                                                   # points, backing away
    amb('day',.42); o=talk(t,18); put(kade,(0,4.6-1.5*u,0),180,1.04,wide=1.35,mouth='flat',op=.35+.6*o,aR=(96+5*math.sin(t*28),-6),aL=(40,44),lean=-12,lR=20*math.sin(t*12),lL=-20*math.sin(t*12),head=(-10,6*math.sin(t*9))); lion.put((1.3,3.4-1.5*u,0),180,.27,t,0,1,.3); cam_((-1.3+.4*k,8.0-1.4*u,3.4),(0,4.4-1.5*u,4.2),29,-5,.02) if False else cam_((-1.3+.5*k,10.6-1.5*u,3.0),(.1,4.4-1.5*u,3.9),30,-4,.02)
@shot('I didn’t wait for','yard','day',[('whoosh',.25),('steps',.35)])
def _(u,d,k,t):                                                   # spin and bolt
    amb('day',.55); z=ss((u-.1)/.25); g=max(0,u-.3); put(noah,(5.4*g+4*g*g,-2.4-1.6*g,0),L(180,86,z),mouth='grit',**mix(dict(aR=(30,20),aL=(30,20),lean=10,drop=.35,lR=30,lL=-30),run(t),ss(g/.15))); shade.put(1,(5.0*max(0,g-.2)+4*max(0,g-.2)**2,-5.4-1.0*g,0),L(180,90,z),1.6,0,1,t,lean=16*z,aR=(60*z,10),aL=(60*z,10)); B_['crumb'].set(u-.3,(0,-2.4,.2),2.6,8); cam_((.8,5.0,1.6),(1.6*k,-3,3.8),24,5,.02)
@shot('Rule three I ran','street','dusk',[('steps',0),('whoosh',.2)])
def _(u,d,k,t):                                                   # home, shadow gliding overhead
    y=26-13.5*u; put(noah,(0,y,0),0,mouth='grit',**run(t,head=(-4,10*math.sin(t*3)))); shade.put(1,(.4+.5*math.sin(t*2),y+5.0,1.4+.3*math.sin(t*4)),0,1.7,0,1,t,lean=26,aR=(-20,34),aL=(-20,34),lR=-20,lL=-24); aS.set(True,(.4,y+5,0),t,1.3); cam_((2.2-3.6*k,y-7.2,1.1+.6*k),(0,y+.6,4.2),24,-7+12*k,.07)
@shot('Claire wasn’t in','home','innight',[('bang',.05),('steps',.15)])
def _(u,d,k,t):                                                   # skids in, looks left, right
    z=ss(u/.4); TB.location=(4.4,5.2,0); put(noah,(L(-9,-.8,z),1.6,0),L(80,0,ss((u-.3)/.2)),mouth='grit',**mix(run(t),dict(aR=(30,34),aL=(30,34),lean=8+2.5*math.sin(t*14),head=(0,58*math.sin((u-.4)*6)),tw=16*math.sin((u-.4)*6)),z)); shade.put(.02,(L(-9,-.8,z),1.6,0),0,1,0,0); show('cake',(4.4,5.2,3.15)); light((1,.75,.5),(4.4,4,7),500); cam_((.7,-6.6+.6*k,2.8),(-.4,1.8,4.0),27,-4)
@shot('On the table sat','home','innight',[('shimmer',.2),('steps',.1)])
def _(u,d,k,t):                                                   # crane down over the cake as he comes to it
    TB.location=(3.6,1.5,0); z=ss(u/1.0); put(noah,(L(-.6,3.4,z),L(4.6,4.7,z),0),L(90,0,ss((u-.7)/.4)),**mix(walk(t,1.5,26),dict(aR=(60*ss((u-1.1)/.4),-10),aL=(56*ss((u-1.1)/.4),-10),lean=20,head=(20,8*math.sin(t*3))),z)); show('cake',(3.6,1.4,3.15),(0,0,12*u),1.15); light((1,.72,.45),(3.0,-.4,6.4),620); cam_((1.6+1.0*k,-3.9+.9*k,6.6-1.6*k),(3.5,2.4,4.3),29,5-5*k)
@shot('unlit candles and a','home','innight',[('rustle',.3)])
def _(u,d,k,t):                                                   # finds the note
    TB.location=(3.6,1.5,0); z=ss((u-.25)/.35); put(noah,(3.4,4.5,0),0,aR=(L(50,104,z),-22),aL=(L(40,100,z),-22),lean=16-10*z,head=(24-10*z,10*math.sin(t*4))); show('cake',(4.6,1.0,3.15),(0,0,20)); show('note',(3.4,L(2.0,2.1,z),L(3.3,4.0,z)),(L(80,16,z),4*math.sin(t*6),0),.72); light((1,.72,.45),(2.6,-.4,6.2),620); cam_((2.6+.4*k,-3.0+.6*k,4.8),(3.5,3,4.3),31,-3)
@shot('Midnight Stay in','','innight',[('heart',.1),('heart',.8)])
def _(u,d,k,t):                                                   # the note, in his shaking hands
    put(noah,(0,2.8,-4.1),0,aR=(94,-14),aL=(94,-14),head=(16,0),lean=4); show('note',(0,-.35+.2*math.sin(t*2),.1),(6+2*math.sin(t*23),3*math.sin(t*2.6)+.9*math.sin(t*31),0),1.12); light((1,.78,.5),(-1.6,-3.0,2.4),210); B_['mote'].off(); cam_((.5-.8*k,-5.4+1.5*k,.7),(0,0,.25),32,4-6*k)
@shot('dark I love you','home','innight',[('hush',0)])
def _(u,d,k,t):                                                   # holds it to his chest, the lamp goes out
    TB.location=(3.6,1.5,0); z=ss(u/.35); q=1-ss((u-.55)/.12); put(noah,(3.4,4.2,0),0,aR=(L(104,84,z),L(-22,-46,z)),aL=(L(100,80,z),L(-22,-46,z)),head=(24*z,6*math.sin(t*2)),lean=8*z,side=3*math.sin(t*2)); show('note',(3.4,L(2.0,2.9,z),L(4.0,3.3,z)),(10,0,0),.6); light((1,.72,.45),(2.6,1.0,6.4),620*q); amb('innight',.5+.5*q); cam_((2.9+.4*k,-1.6-.7*k,4.6),(3.4,4,4.2),32,2)
@shot('At 1158 my shadow','home','innight',[('buzz',.0),('tick',.25),('ping',.62),('stamp',.62)])
def _(u,d,k,t):                                                   # reference phone lights up on the floor beside his sneakers: 11:57 flips to 11:58
    f=u-.62; j=1 if f>0 else 0; b=1 if u<.45 else 0; z=ss((f-.05)/.3); hero_phone('night',(.25+.03*math.sin(t*95)*b,-2.9,.17),(-90,0,-9+1.5*math.sin(t*80)*b),u>.07,t,j,hit(f,1,9))
    put(noah,(.1,.2+.9*z,0),0,aR=(L(10,50,z),30*z+6),aL=(L(10,50,z),30*z+6),lR=26*math.sin(math.pi*min(1,max(0,f/.35))),lean=-8*z,head=(26-14*z,0)); aS.set(f>.1,(0,1.6,0),t,.7*z)
    light((.05,.8,1),(.25,-2.9,1.8),(210+260*hit(f,1,7))*(u>.07)); cam_((1.1-.6*k,-6.9+.8*k,6.7-.8*k),(.2,-2.1,.55),39,-8+5*k,.05*hit(f,1,7))
@shot('my shadow moved on','home','innight',[('rise',.1),('crack',.5)])
def _(u,d,k,t):                                                   # he stays still, it does not
    z=eo((u-.15)/.8); put(noah,(0,1.4,0),0,**idle(t,head=(4,L(0,34,ss((u-.7)/.3))),aR=(10,12),aL=(10,12))); shade.put(max(.02,z),(0,2.4,0),0,1.45,0,ss((u-.7)/.3),t,side=14*math.sin(t*3)*z,aR=(20+80*z,30*(1-z)+10),aL=(16,20)); aS.set(z>.2,(0,3,0),t,.8*z); light((.45,.25,1),(-3,0,5),520*z+60); cam_((1.8-1.2*k,-6.0+.6*k,1.5),(0,2,4.1),26,-5)
@shot('It reached up and','home','innight',[('shimmer',.3),('freeze','cheek')])
def _(u,d,k,t):                                                   # ice-cold hand on his cheek
    f=t-at('touched'); z=ss((f+.35)/.45); s_=1.4; put(noah,(0,1.4,0),0,mouth='grit' if z>.8 else '',head=(-4*z,-12*z+2.2*math.sin(t*36)*z),lean=-4*z,aR=(20*z+2*math.sin(t*33)*z,16),aL=(20*z,16)); shade.put(1,(-.15,3.5,0),0,s_,0,1,t,aL=(L(20,96,z),L(20,-29,z)),aR=(8,12),lean=8,head=(18,0)); B_['frost'].set(f-.05,(.8,.5,4.6),1.4,1.5,life=1.2); light((.35,.75,1),(1.8,-1.4,4.8),380*z); light((.45,.25,1),(-3,1,6),400,True); cam_((-1.2+.9*k,-4.4+.5*k,4.3),(.1,1.6,5.0),29,4)
@shot('and whispered in a','home','innight',[('whisper',.1),('crack',.5),('crack',1.0),('crack',1.4)])
def _(u,d,k,t):                                                   # it leans in; its eyes open
    z=ss(u/.6); e=ss((u-.5)/.25); put(noah,(-.7,1.4,0),6,mouth='grit',head=(2,22*z+2*math.sin(t*34)),lean=2,aR=(24,18),aL=(24,18),side=1.5*math.sin(t*36)); shade.put(1,(1.6,3.0,0),-14,1.32,13*e*(1 if math.sin(t*50)>-.8 else .3),1,t,lean=L(4,20,z),side=-9*z,head=(6,-16*z),aR=(-12,8),aL=(-6,12)); light((.6,.8,1),(1.0,-.4,5.8),420*e); aS.set(True,(1.5,3.6,0),t,.7); cam_((.1+.3*k,-4.8+.8*k,4.6),(.35,1.8,5.1),33,-4+3*k,.05*max(hit(u-h,1,10) for h in(.5,1.0,1.4)))
@shot('They’re here','home','innight',[('riser',0),('boom',.1)])
def _(u,d,k,t):                                                   # both snap to the window, white light builds
    z=ss(u/.18); g=ss(u/.8); window(-1); show('spots',(0,0,0)); P['spots'].scale=(1,1,1); put(noah,(.2,1.0,0),L(6,184,z),aR=(60*z,40),aL=(60*z,40),lean=-10*z,lR=18*z,lL=-14*z,head=(-6,0)); shade.put(1,(-2.6,2.2,0),L(0,180,z),1.45,0,1,t,aR=(30+40*z,30),aL=(30+40*z,30)); light((.85,.94,1),(2,7.6,6.5),150+2400*g); cam_((1.9-.7*k,-6.6+.8*k,2.0),(1.0,6,5.0),25,5,.10*g)
@shot('The front window shattered','home','innight',[('glass','shattered'),('smash','shattered'),('boom','shattered'),('drone','inward')])
def _(u,d,k,t):                                                   # glass, light, the Guild
    f=t-at('shattered')-.04; window(f); show('spots',(0,0,0)) if f<.12 else None; g=ss(f/.1); q=ss((f-.1)/.4); [put(gd[i],(x,L(16,L(12.8,7.4,ss((f-.2)/.7)),q),L(4.2,1.6+(i==0)*.9,q)+.25*math.sin(t*3+i)),r,1.12,aR=(L(20,84,ss((f-.3)/.3)),6),aL=(24,30),lean=16,lR=-10,lL=-24) for i,x,r in((0,2.9,0),(1,-.6,-6),(2,6.0,6))]
    put(noah,(-1.0,.6-1.0*eo(f/.4)*(f>0),0),184,mouth='grit',**mix(dict(aR=(60,40),aL=(60,40),lean=-10,lR=18,lL=-14),dict(aR=(140,-30),aL=(140,-30),lean=-24,head=(24,0),lR=30,lL=-26,drop=.2),ss((f+.02)/.12))); shade.put(1,(-4.6,L(2.2,3.4,q),0),180,L(1.45,1.8,q),0,1,t,aR=(L(70,96,q),50),aL=(L(70,96,q),50),lean=10*q); aS.set(f>.2,(-4.6,3.2,0),t,1.3*q); light((.85,.94,1),(2,7.6,6.5),1500+2600*hit(f,1,3)); light((.85,.94,1),(2,3,9),1000*g,True); bW.set(f if f>=0 else None,(2,9,6),.6,False,False); cam_((2.6-1.0*k,-6.4-1.2*eo(f/.5)*(f>0),1.8),(1.0,6,5.0),24,-4,hit(f,.42)+.02)
INK+=[at('tore')-.02,at('shattered')+.05]

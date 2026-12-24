# NAME: choreography. One function per shot. Read guide/04_CODE_REFERENCE.md first.
exec(open('film_head.py',encoding='utf8').read())
# ----------------------------------------------------------------------------------------------------------------------
# @shot(CUE, 'SET', 'LIGHT MODE', [('sound', seconds after the cut | 'spoken phrase'), ...])
#   CUE   = sg(i) (start of sentence i)  or a spoken phrase ('ran faster than').  The cut lands 0.05 s before it.
# def _(u, d, k, t):   u = seconds since the cut, d = length of the shot, k = u/d (0..1), t = time in the film
# Facing: rot 0 looks at the camera, + turns to the viewer's right (+x), - to the left, 180 = back to us. Camera sits at negative y.
# Rules: a cut every 1.2-3.5 s; at least one real ACTION per shot (wind-up, fast hit, follow-through); sin(t*..) life in every pose; the camera always drifts.
# ----------------------------------------------------------------------------------------------------------------------
@shot(0,'street','night',[('steps',0),('ping',.5)])
def _(u,d,k,t):                                                   # he walks at us, thumb to his chest on "Zane"
    y=5-1.5*u; z=back((u-.5)/.25); put(noah,(0,y,0),6,**mix(walk(t,1.6,28),dict(aR=(74,-52),aL=(30,30),lean=-5,head=(-6,-8+8*math.sin(t*8))),ss((u-.4)/.2)))
    light((.3,.6,1),(-2,y-3,6),320); cam_((1.4-1.2*k,y-6.2,2.0),(0,y,4.2),26,-5+5*k)
@shot('Every night a','street','night',[('riser',0),('choir',.6)])
def _(u,d,k,t):                                                   # the door grows out of the road
    z=back(max(0,min(1,(u-.2)/.6))); show('bdoor',(0,16,-7*(1-z)),(0,4*math.sin(t*2),0),1.2); [show('wave%d'%i,(0,14,.08),(90,0,0),.5+7*((u*.8+i*.33)%1)) for i in range(3)]; put(noah,(-1.8,2,0),180,aR=(L(16,120,ss((u-.5)/.3)),-20),aL=(20,20),lean=-8*z,head=(-6,0))
    light((.1,.5,1),(0,12,6),2600*z); cam_((1.6-1.4*k,-6.4,1.4),(0,12,L(3.4,5.4,z)),24,-6+6*k,.03*z)
@shot('Tonight it opened','street','night',[('door',.3),('boom',.4),('zap',.5)])
def _(u,d,k,t):                                                   # it swings open; light floods his face
    z=ss((u-.25)/.5); show('bdoor',(0,9,0),(0,0,0),1.2); BD.rotation_euler.z=R(-110*z); bW.set(u-.4 if u>.4 else None,(0,8,4),.8,False,False); put(noah,(0,2.4,0),180,mouth='grit',aR=(L(20,130,z),-30),aL=(40,40),lean=-14*z,lR=16,lL=-16); B_['mote'].set((t*.9)%1.2,(0,7.6,3),4,-1,(2,.4,4),(0,-4,0),1.2)
    light((.3,.7,1),(0,6,5),300+2400*z); cam_((-1.6+1.6*k,-5.4,1.6),(0,8,5.0),25,5-5*k,hit(u-.4,.2))
@shot('I ran','street','night',[('steps',0),('whoosh',.1)])
def _(u,d,k,t):                                                   # sprint, looking back
    y=12-6*u; put(noah,(.5*math.sin(t*2),y,0),0,mouth='grit',**run(t,head=(0,40*math.sin(t*3)))); show('bdoor',(0,y+12,0),(0,0,0),1.2); BD.rotation_euler.z=R(-110); light((.1,.5,1),(0,y+8,6),2000); cam_((-1.4+1.6*k,y-6.4,1.3),(0,y+2,4.2),25,-7+9*k,.05)
@shot('The door ran','street','night',[('boom',.2),('boom',.6),('boom',1.0),('skid',.9)])
def _(u,d,k,t):                                                   # the door hops after him and lands in front
    q=min(1,u/1.0); hop=abs(math.sin(q*3*math.pi)); f=u-1.0; y=L(18,3.6,q); show('bdoor',(L(3,0,q),y,2.2*hop),(0,14*math.sin(u*9)*(q<1),0),1.2); BD.rotation_euler.z=R(-110+20*math.sin(t*9)); put(noah,(0,L(6,.2,ss(u/.9)),0),L(0,180,ss((u-.9)/.2)),mouth='grit',**mix(run(t),dict(aR=(110,40),aL=(110,40),lean=-20,lR=30,lL=-10),ss((u-.9)/.15)))
    bO.set(f if f>0 else None,(0,3.2,.3),.7,True); light((.1,.5,1),(0,y-3,6),1800); cam_((1.8-1.8*k,-6.6,2.0),(0,4,4.6),25,-5+7*k,.03+max(hit(u-h,.16) for h in(.33,.66,1.0)))
@shot('Then it said','street','night',[('whisper',.1),('boom','said my name'),('heart',1.0)])
def _(u,d,k,t):                                                   # push into his face, blue in the shades
    f=t-at('said my name')-.2;                       # a phrase that is spoken twice always finds the FIRST one, so use a longer, unique phrase
    z=ss((f+.05)/.2); put(noah,(0,2.4,0),L(-14,4,k),mouth='grit' if z>.5 else '',aR=(L(20,50,z),30),aL=(L(20,50,z),30),lean=L(2,-8,z),head=(L(2,-6,z),3*math.sin(t*20)*z)); [show('wave%d'%i,(0,6-9*q,4.4),(0,0,0),1+4*q) for i in range(3) for q in [((u*.9+i/3)%1)]]
    light((.1,.55,1),(1.4,-1,5.6),200+700*z); cam_((-.8+.8*k,-3.6+1.0*k,3.7),(0,2.4,4.5),31,-5+5*k,hit(f,.12)); NLENS[0]=2.5*z
INK+=[at('said my name')+.22]                                          # black-and-white impact frames (3 frames) on the biggest hit only
exec(open('film_tail.py',encoding='utf8').read())

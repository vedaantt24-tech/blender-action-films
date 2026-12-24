MODE['pit']=((.10,.05,.22),(.02,.01,.06),.9,(.6,.6,1),.75,330,900,(.45,.25,1)); MODE['flat']=((.62,.64,.70),(.42,.46,.55),1.0,(1,1,1),.0,260,260,(.8,.85,1)); MODE['sunup']=((1,.66,.38),(.22,.40,.78),.75,(1,.78,.50),2.4,330,560,(1,.75,.5)); MODE['tun']=((.12,.08,.09),(.05,.04,.06),.8,(1,.7,.4),.2,220,420,(1,.45,.2))
_pre0=PRE
def PRE():
    _pre0(); TB.location.z=0; key.data.use_shadow=True; sun.use_shadow=True
    for S_ in(SWD,SWL,SWG):
        for o in S_: hide(o,True)
    for o in bubs: hide(o,True)
    for o,_a,_b in puv: hide(o,True)
def noshadow(): key.data.use_shadow=False; sun.use_shadow=False          # the day nobody has a shadow
FAM=((toby,3.6,3.6,-6),(maya,5.6,3.3,-24),(kade,1.6,3.5,14),(rina,-.5,2.8,22),(noah,-2.2,2.0,26),(elena,-4.4,4.8,30),(dad,-6.0,5.6,34))
def table(t,j=0): show('pancakes',(4.7,1.6,3.16+j*abs(math.sin(t*23)))); show('plate',(2.3,1.0,3.16+j*abs(math.sin(t*27)))); show('juice',(3.3,.7,3.16+j*abs(math.sin(t*31))),(3*j*math.sin(t*29)*8,0,0))
def sunk(c,x,y,z,rot,s,t,i=0,**k): BS(c,(x,y,z),rot,s,**{**dict(aR=(150+22*math.sin(t*9+i),18),aL=(150-22*math.sin(t*8+i),18),head=(-20,16*math.sin(t*6+i)),side=9*math.sin(t*7+i)),**k})
PULL=lambda t,i:.5+.5*math.sin(t*9+i*1.7)
def drain(S_,t,c,R0,sp=.35,s=.6,n=None):                               # spiral of little shadows going down the plughole
    swarm(S_,lambda i,a,b:(lambda q:((c[0]+math.cos(a*6.28+q*7)*R0*(1-q)*(.6+.6*b),c[1]+math.sin(a*6.28+q*7)*R0*(1-q)*(.6+.6*b),c[2]+.9-2.6*q*q),s*(1-.5*q),(40*q+20*math.sin(t*8+i),0,math.degrees(a*6.28+q*7)+180)))((t*sp+a*3.7+b)%1),n)
def stream(S_,t,a_,b_,sp=.5,s=.7,spread=6,up=6,n=None):                # flight of little shadows from a_ to b_
    A_,B2=Vector(a_),Vector(b_)
    def f(i,a,b): q=(t*sp+a)%1; w=spread*(1-q)**.8*.9+.25; p=A_.lerp(B2,q)+Vector(((a*13%1-.5)*2*w,(b*17%1-.5)*w,(b*7%1-.3)*w+up*math.sin(3.14*q))); return p,s*(.35+.65*math.sin(3.14*min(1,q*1.1+.08))),(60*math.sin(t*5+i),40*math.cos(t*4+i),360*b+t*90)
    swarm(S_,f,n)
def GY(c,t,i,**k): return dict(dict(aR=(14,14),aL=(14,14),head=(24+4*math.sin(t*1.6+i),18*math.sin(t*1.1+i)),lean=6+2*math.sin(t*1.3+i),side=2*math.sin(t+i)),**k)
def RING(t,loc=(0,62,42),rx=-34,s=1.5,bolt=True,sp=14): show('skyring',loc,(rx,0,t*sp),s); [hide(e,not bolt or i!=int(t*13)%4) for i,e in enumerate(bolts)]
fxl.specular_factor=.12; fx2.specular_factor=.12

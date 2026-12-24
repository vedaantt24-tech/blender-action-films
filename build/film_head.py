"""Shared helpers for every new film. exec this at the top of NAME_shots.py (see TEMPLATE_shots.py).
sg(i) = start time of sentence i;  at('phrase') = time of a spoken phrase;  w(i,'phrase') = same, searching from sentence i on."""
SEG=json.load(open(FILM+'/seg.json',encoding='utf8')); sg=lambda i:SEG[i][1]; w=lambda i,ph:at(ph,SEG[i][1]-.15)
MODE['sky']=((.80,.90,1),(.13,.36,.88),.62,(1,.93,.80),1.7,210,420,(.8,.9,1)); MODE['storm']=((.30,.20,.48),(.05,.04,.16),.7,(.6,.6,1),.9,280,800,(.55,.35,1)); MODE['burn']=((1,.42,.10),(.30,.06,.10),.8,(1,.55,.25),1.2,360,900,(1,.55,.2)); MODE['morn']=((.95,.80,.62),(.50,.62,.85),.7,(1,.82,.55),2.2,330,420,(1,.85,.6))
CUF=[False]
def PRE():
    CUF[0]=False
    for o,_a,_b in puf: o.hide_render=True
pulse=lambda t,f=8:.5+.5*math.sin(t*f)
def G(loc,rot=0,scale=1.3,t=0,cr=1,**k):                          # Rina's golden shadow
    put(rsh,loc,rot,scale,**k); hide(rsh.mouth,True); hide(rcr,cr<=0); rcr.scale=(max(.01,cr),)*3; rcr.location.z=1.95+.07*math.sin(t*2.4); rcr.rotation_euler=(R(6*math.sin(t*1.7)),R(7*math.sin(t*1.3)),t*.8)
def BS(c,loc,rot=0,scale=1.2,**k): put(c,loc,rot,scale,**k); hide(c.mouth,True)
def HC(i,loc,rot=0,scale=1.05,t=0,mask=True,halo=True,**k): put(hc[i],loc,rot,scale,**k); hide(hc[i].mouth,True); hc[i].halo.rotation_euler.y=t*.6+i; hide(hc[i].mask,not mask); hide(hc[i].halo,not halo)
def ORB(t,loc=(0,14.5,8.2),s=1.2,k=1): show('orb',loc,(0,0,0),s); [setattr(e,'rotation_euler',(R(20+31*i)+t*k*(.7+.2*i),R(17*i)+t*k*.5,t*k)) for i,e in enumerate(ors)]
def MOM(t,loc=(0,7,0),rot=0,ch=True,**k):
    o=dict(aR=(28+3*math.sin(t*3),64),aL=(28-3*math.sin(t*3.4),64),lean=8); o.update(k); put(elena,loc,rot,1,**o)
    CUF[0]=ch
    if ch: chains('chL',(-4.2,8.2,6.4),hand(elena,d=-1.36)); chains('chR',(4.2,8.2,6.4),hand(elena,True,-1.36))
def flame(p,t,s=.42,h=1): aK.set(True,tuple(p),t,.6); aK.root.scale=(s,s,s*1.2*h); [setattr(q[0],'hide_render',True) for q in aK.st.o]; hide(aK.ring,True)
def shk_(c,loc,rot,t,**k): put(c,loc,rot,1,**k)
W2=lambda t,**k:walk(t,1.6,28,**k)
def RING(t,loc=(0,62,42),rx=-34,s=1.5,bolt=True,sp=14): show('skyring',loc,(rx,0,t*sp),s); [hide(e,not bolt or i!=int(t*13)%4) for i,e in enumerate(bolts)]
MODE['pit']=((.10,.05,.22),(.02,.01,.06),.9,(.6,.6,1),.75,330,900,(.45,.25,1)); MODE['flat']=((.62,.64,.70),(.42,.46,.55),1.0,(1,1,1),.0,260,260,(.8,.85,1)); MODE['sunup']=((1,.66,.38),(.22,.40,.78),.75,(1,.78,.50),2.4,330,560,(1,.75,.5)); MODE['tun']=((.12,.08,.09),(.05,.04,.06),.8,(1,.7,.4),.2,220,420,(1,.45,.2))
MODE['neon']=((.20,.07,.34),(.010,.012,.05),.85,(.5,.6,1),.35,300,900,(.55,.25,1)); MODE['storm2']=((.07,.08,.20),(.008,.010,.035),.8,(.5,.6,1),.3,280,850,(.25,.50,1)); MODE['heaven']=((1,.60,.34),(.05,.07,.30),.68,(1,.78,.52),1.15,230,480,(1,.70,.35)); MODE['starry']=((.10,.12,.34),(.012,.014,.07),.85,(.7,.75,1),.5,330,800,(1,.72,.40)); MODE['alarm']=((.40,.03,.05),(.06,.005,.02),.8,(1,.5,.4),.5,260,480,(1,.15,.10)); MODE['dusk2']=((1,.42,.24),(.10,.08,.34),.8,(1,.62,.40),1.7,340,800,(1,.5,.45))
def noshadow(): key.data.use_shadow=False; sun.use_shadow=False
if 'pit_cast.py' in packs: exec(open('pit_pre.py',encoding='utf8').read())
if 'zero_cast.py' in packs: exec(open('zero_pre.py',encoding='utf8').read())

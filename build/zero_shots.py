# Death Timer choreography (shared helpers first, then the shots)
# The Golden Crown Woke Up: choreography. sg(i) = start of sentence i.
SEG=json.load(open('zero/seg.json',encoding='utf8')); sg=lambda i:SEG[i][1]; w=lambda i,ph:at(ph,SEG[i][1]-.15)
MODE['sky']=((.80,.90,1),(.13,.36,.88),.62,(1,.93,.80),1.7,210,420,(.8,.9,1)); MODE['storm']=((.30,.20,.48),(.05,.04,.16),.7,(.6,.6,1),.9,280,800,(.55,.35,1)); MODE['burn']=((1,.42,.10),(.30,.06,.10),.8,(1,.55,.25),1.2,360,900,(1,.55,.2)); MODE['morn']=((.95,.80,.62),(.50,.62,.85),.7,(1,.82,.55),2.2,330,420,(1,.85,.6))
CUF=[False]
def PRE():
    CUF[0]=False
    for o,_a,_b in puf: hrset(o,True)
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
exec(open('zero_pre.py',encoding='utf8').read())
for i_ in[q for q in(1,2,3,4) if os.path.exists('zero_s%d.py'%q)]: exec(open('zero_s%d.py'%i_,encoding='utf8').read(),globals())
if FILM=='zero' and not os.environ.get('KEEPALL'):                       # leave out places, people and props of the older films
    used={q[2] for q in SH}; gone=[]
    for k in [k for k in SETS if k not in used]: e=SETS.pop(k); gone+=[e,*e.children_recursive]
    cast_={noah,lyra,fath,*eg,*stu,claire,vale}; out_=[c for c in PEOPLE if c not in cast_]; PEOPLE[:]=[c for c in PEOPLE if c in cast_]
    for c in out_: gone+=[c.root,*c.root.children_recursive]
    TB=empty('tbx'); elena.cuf=[]; src_=''.join(open(f,encoding='utf8').read() for f in('zero_s1.py','zero_s2.py','zero_s3.py','zero_s4.py','zero_pre.py','zero_cast.py'))
    for k in list(P):
        if "'"+k+"'" not in src_ and "'"+re.sub(r'\d+$','',k)+"%d'" not in src_: e=P.pop(k); gone+=[e,*e.children_recursive]
    print('PR leaving out',len(set(gone)),'objects; props kept',len(P),flush=True); D.batch_remove(list(set(gone)))
if FILM=='zero':
    VIS={}
    import kit,cast,hero
    def hide(o,h,_v=VIS):
        _v[o]=h
        for c in KIDS.get(o,()): hide(c,h)
    KIDS={o:list(o.children) for o in S.objects if o.children}; kit.hide=cast.hide=hero.hide=hide
    def flush():
        for k,v in BANDS.items():
            if k not in WB: [VIS.__setitem__(o,True) for o in v]
        holo_face()
        if not LC[0]: [VIS.__setitem__(o,True) for o in LCR]
        if not CUF[0]: [VIS.__setitem__(o,True) for o in elena.cuf]
        for o,h in VIS.items():
            if o.hide_render!=h: o.hide_render=h
        VIS.clear()

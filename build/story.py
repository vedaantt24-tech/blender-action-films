"""I Was Born With a Broken Shadow - Part 1.  blender -b --factory-startup -P story.py -- strip a,b | frames K N [a b] | cuts | save"""
import sys,os,re; sys.path.insert(0,os.getcwd())
from sets import *
from mathutils import Quaternion
import time
A=sys.argv[sys.argv.index('--')+1:]
FILM=os.environ.get('FILM','story'); FRD=os.environ.get('FRDIR','frames2' if FILM=='story' else FILM+'/frames'); W=json.load(open(FILM+'/words.json',encoding='utf8')); NW=[re.sub(r'[^a-z0-9]','',x[0].lower()) for x in W]; END=json.load(open(FILM+'/dur.json'))+.55
def at(ph,after=0):
    q=[re.sub(r'[^a-z0-9]','',x) for x in ph.lower().split()]
    for i in range(len(NW)-len(q)+1):
        if NW[i:i+len(q)]==q and W[i][1]>=after: return W[i][1]
    raise KeyError(ph)
# ---------- cast ----------
noah=Hero('noah'); shade=Shadow('shade'); lion=Lion(); wolf,WL_,shield,hawk,KW=icons()
claire=Kid('claire',(.62,.52,.36),(1,.62,.12),(.86,.58,.42),(.26,.07,.025),'long',5,inner=(.10,.09,.12)); toby=Kid('toby',(.85,.25,.02),(1,.85,.2),(.80,.50,.34),(.13,.055,.02),'curly',6,inner=(.10,.18,.38)); maya=Kid('maya',(.20,.06,.42),(.15,.95,.8),(.42,.23,.14),(.02,.015,.03),'bob',7,inner=(.07,.05,.12)); kade=Kid('kade',(.48,.02,.03),(1,.90,.75),(.90,.64,.47),(.85,.56,.14),'spiky',8,angry=True,badge='S',bcol=(1,.45,.05),inner=(.05,.05,.06))
SK=[(.86,.58,.42),(.45,.26,.16),(.68,.42,.28),(.92,.68,.52)]; HR=[(.10,.05,.03),(.55,.33,.1),(.02,.02,.025),(.35,.1,.04)]; CO=[(.05,.25,.42),(.10,.36,.20),(.45,.36,.08),(.35,.10,.30),(.12,.13,.30),(.42,.18,.08)]
stu=[Kid('st%d'%i,CO[i],[(.3,.9,1),(1,.9,.4),(1,.4,.3),(.6,1,.5),(1,.6,.9),(.9,.9,1)][i],SK[i%4],HR[(i*3+1)%4],['bob','spiky','curly','long','spiky','curly'][i],30+i,simple=True,inner=(.06,.06,.09)) for i in range(6)]
mum=Kid('mum',(.55,.58,.66),(.8,.95,1),(.86,.58,.42),(.26,.07,.025),'long',41,simple=True); dad=Kid('dad',(.03,.03,.06),(.45,.2,1),(.80,.5,.34),(.015,.015,.02),'spiky',42,simple=True)
gd=[guild('gd%d'%i) for i in range(3)]
for m_ in list(claire.armL.children)[:1]: box((1.08,1.10,.16),(0,0,-1.40),mat('watch',(.85,.88,.95),.5,rough=.2,metal=.8),claire.armL,.02); box((.1,.42,.42),(.56,0,-1.40),mat('watchf',(.4,.8,1),3),claire.armL,.02)
for x in(-1,1): tube([(x*.255+.25*math.cos(a),-.64,.66+.25*math.sin(a)) for a in [i*.3142 for i in range(20)]],.028,mat('specs',(.95,.75,.2),.3,metal=.7,rough=.3),maya.head,6,True)
tube([(-.02,-.65,.68),(.02,-.65,.68)],.03,mat('specs',(.95,.75,.2)),maya.head)
PEOPLE=[noah,claire,toby,maya,kade,*stu,mum,dad,*gd]
# ---------- props ----------
P={}
def prop(n,o): P[n]=o; return o
prop('wolf',wolf); prop('shield',shield); prop('hawk',hawk)
bk1,bw1=bike((.95,.12,.05),'bk1'); prop('bike',bk1); bk2,_=bike((.05,.45,.95),'bk2'); prop('bike2',bk2); bk3,_=bike((.1,.7,.25),'bk3'); prop('bike3',bk3)
wr=prop('wrench',empty('wrench')); box((.2,1.5,.12),(0,-.5,0),mat('chrome',(.6,.62,.68)),wr,.04); box((.5,.4,.14),(0,-1.3,0),mat('chrome',(.6,.62,.68)),wr,.06)
bag=prop('chips',chips(None,(0,0,0))); one=prop('onechip',empty('onechip')); box((.42,.1,.36),(0,0,0),mat('chip',(1,.42,.05),.4),one,.05,taper=.1)
phs=[]
for i,c in enumerate(stu): g,e=phone(c.armR); phs.append((g,e))
kph=phone(kade.armL); phs.append(kph)
prop('cake',cake()); nt_=prop('note',empty('note')); box((2.6,.04,1.9),(0,0,0),mat('paper2',(.95,.90,.74),.25),nt_,0); IK=mat('ink',(.03,.03,.10)); [text(s_,z_,(0,-.04,y_),IK,nt_,ext=.003) for s_,z_,y_ in(('MIDNIGHT.',.42,.5),('Stay in the dark.',.30,0),('I love you.',.30,-.5))]
rules=[]
for i,(a_,b_,c_) in enumerate((('RULE 1','NO STREETLAMPS','AT NIGHT'),('RULE 2','NEVER MEASURE','YOUR SHADOW'),('RULE 3','IF IT TURNS COLD','RUN HOME'))):
    g=prop('rule%d'%i,empty('rule%d'%i)); box((2.7,.05,1.35),(0,0,0),mat('nt%d'%i,[(1,.85,.3),(.45,.85,1),(1,.45,.42)][i],.3),g,0); text(a_,.42,(0,-.05,.34),IK,g,font=IMPACT); text(b_,.26,(0,-.05,-.08),IK,g); text(c_,.26,(0,-.05,-.42),IK,g); box((.7,.04,.24),(0,-.04,.68),mat('tapem',(.85,.85,.78),.2),g,0); rules.append(g)
clk=prop('clock',empty('clock')); box((3.6,.5,1.7),(0,.1,0),mat('clkb',(.02,.02,.03),rough=.3),clk,.1); CR=mat('clkr',(1,.06,.04),6); ck=[]
for s_ in('11:57','11:58'): e=empty('ck'+s_,(0,-.2,0),clk); text(s_,1.25,(0,0,0),CR,e); ck.append(e)
pan=prop('pan',empty('pan')); box((.18,1.3,.14),(0,-.5,0),DK,pan,.03); o=disc(.85,(0,-1.9,0),mat('panm',(.05,.05,.06),rough=.35),pan,rot=(0,R(90),0)); o.modifiers.new('s','SOLIDIFY').thickness=.16
scan=prop('scan',empty('scan')); box((.5,1.1,.5),(0,-.3,0),WH,scan,.08); box((.2,.6,.7),(0,.1,-.4),DK,scan,.05); box((.34,.05,.34),(0,-.87,0),mat('scg',(.1,1,.4),8),scan,0); sb=empty('sbeam',(0,-.9,0),scan); box((2.2,.05,.06),(0,-2.5,0),mat('scg',(.1,1,.4),8),sb,0)
books=[prop('book%d'%i,notebook('nb%d'%i,c)) for i,c in enumerate(((.55,.05,.08),(.08,.28,.5),(.35,.22,.08)))]
page=prop('page',empty('page')); box((7,.05,8.6),(0,.05,0),mat('paper',(.9,.86,.74)),page,0); [box((6.4,.02,.03),(0,0,-3.8+i*.55),mat('rulel',(.45,.6,.8)),page,0) for i in range(15)]; SKT=mat('sketch',(.035,.03,.07)); pf=[]
for i in range(3):
    e=empty('pf%d'%i,((i-1)*2.2,-.03,-.4+(i==1)*.5),page); k=1.25 if i==1 else .85
    for sz,lc in(((1.1,.02,1.5),(0,0,0)),((.62,.02,.62),(0,0,1.15)),((.34,.02,1.5),(-.78,0,0)),((.34,.02,1.5),(.78,0,0)),((.45,.02,1.4),(-.28,0,-1.45)),((.45,.02,1.4),(.28,0,-1.45))): box(tuple(q*k for q in sz),tuple(q*k for q in lc),SKT,e,0)
    if i==1: [box((.2,.02,.6),((x)*.3*k,0,2.05*k),SKT,e,0,(0,R(x*14),0),taper=.1) for x in(-1,0,1)]
    elif i==0: [box((.24,.02,.9),(x*.35*k,0,1.7*k),SKT,e,0,(0,R(x*30),0),taper=.1) for x in(-1,1)]
    else: [box((1.7,.02,.7),(x*1.2*k,0,.5*k),SKT,e,0,(0,R(-x*32),0),taper=.6) for x in(-1,1)]
    pf.append(e)
pen=prop('pencil',empty('pencil')); box((.12,.12,1.6),(0,0,.8),mat('pn',(1,.65,.05),.2),pen,.02); box((.12,.12,.24),(0,0,-.1),WD2,pen,0,(R(180),0,0),taper=.1)
ice=prop('ice',empty('ice')); IM=mat('icem',(.10,.48,.85),.28,rough=.08); r_=random.Random(2); disc(3.4,(0,0,.03),mat('frost',(.30,.62,.80),.12,rough=.12),ice,seg=17,rot=(0,0,0)); isp=empty('isp',(0,0,0),ice)
for i in range(46): a=i*2.39996; q=1.5+2.1*math.sqrt(i/46)*r_.uniform(.8,1.1); h=r_.uniform(.4,1.9); box((.42,.42,h),(math.cos(a)*q,math.sin(a)*q,h*.42),IM,isp,0,(R(-20*math.sin(a)),R(20*math.cos(a)),a),taper=.04)
for i in range(9): a=i*.7+.2; tube([(math.cos(a)*(.5+j*.6)+r_.uniform(-.2,.2),math.sin(a)*(.5+j*.6)+r_.uniform(-.2,.2),.05) for j in range(6)],.028,mat('icec',(1,1,1),2),ice,4)
door=prop('doorp',empty('doorp')); box((4.2,.35,7.7),(2.1,0,3.85),mat('hdoor',(.45,.07,.06)),door,.05); [box((2.8,.1,2.6),(2.1,-.2,z),mat('hdoor2',(.32,.04,.04)),door,.05) for z in(2,5.6)]; box((.3,.3,.3),(3.8,-.3,3.8),STL,door,.1)
tags={}
for l_,c_ in(('F',(.45,.5,.6)),('C',(.1,.9,.45)),('S',(1,.45,.03))):
    g=prop('tag'+l_,empty('tag'+l_)); M_=mat('tg'+l_,c_,5); disc(1.0,(0,0,0),M_,g,r0=.86,seg=6,rot=(R(90),R(30),0)); disc(.84,(0,.03,0),mat('tgb'+l_,tuple(q*.08 for q in c_),.8),g,seg=6,rot=(R(90),R(30),0)); text(l_,1.15,(0,-.03,0),mat('tgw'+l_,tuple(.4+.6*q for q in c_),3.5),g,font=IMPACT); tags[l_]=g
glow=prop('glowball',empty('glowball')); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=.7); mesh(bm,mat('gold',(1,.62,.08),9),'gb',glow,smooth=True)
cone=prop('cone',empty('cone')); bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=40,radius1=3.4,radius2=.7,depth=10.6,cap_ends=False); cm=D.materials.new('conem'); cm.use_nodes=True; cm.surface_render_method='BLENDED'; q=cm.node_tree; q.nodes.clear(); a_=q.nodes.new('ShaderNodeEmission'); a_.inputs[0].default_value=(1,.72,.35,1); b_=q.nodes.new('ShaderNodeBsdfTransparent'); c_=q.nodes.new('ShaderNodeMixShader'); c_.inputs[0].default_value=.055; d_=q.nodes.new('ShaderNodeOutputMaterial'); q.links.new(b_.outputs[0],c_.inputs[1]); q.links.new(a_.outputs[0],c_.inputs[2]); q.links.new(c_.outputs[0],d_.inputs[0]); mesh(bm,cm,'cn',cone,(0,3,5.3))
HP={}
HP['yard']=heroPhone('hpA',['12:41'],[('Toby','ARE YOU SEEING THIS',.30,.52),('Maya','NOAH LOOK BEHIND YOU',-.30,.42)])
HP['night']=heroPhone('hpB',['11:57','11:58'],[('Claire','MIDNIGHT',.30,.52),('Claire','STAY IN THE DARK',-.30,.42)])
[prop('hp_'+q,HP[q][0]) for q in HP]
def hero_phone(n,loc,rot,on,t,j=0,pop=0):
    g,lit,T_,bits=HP[n]; show('hp_'+n,loc,rot); hide(lit,not on)
    if on:
        for i,e in enumerate(T_): hide(e,i!=j); e.scale=(1+.35*pop,)*3
        for i,b in enumerate(bits): a=i*.7+t*(.5+.13*i); b.location=(1.05*math.cos(a)*(1 if i%2 else .8),-.12-.5*((t*.9+i*.37)%1),1.5*math.sin(a*1.3)); b.scale=(max(.01,1-((t*.9+i*.37)%1)),)*3
spots=prop('spots',empty('spots')); [disc(1.5,(x,17,z),mat('spw',(.85,.95,1),16),spots,seg=32) for x,z in((-2.6,8.6),(2,10),(6.6,8.6))]
# breakable window: front window of the house
r_=random.Random(9); GL=mat('glass',(.10,.16,.34),.30,rough=.05); GLe=mat('glasse',(.75,.95,1),3); gls=[]
for i in range(9):
    for j in range(7): x=-1.75+i*.94; z=2.75+j*.93; o=box((.93,.05,.92),(x,9.7,z),GL if (i*3+j*5)%7 else GLe,None,0); gls.append((o,Vector((x,9.7,z)),Vector(((x-2)*r_.uniform(.8,2.4),-r_.uniform(10,30),r_.uniform(-3,7))),Vector([r_.gauss(0,9) for _ in range(3)])))
def window(u):
    for o,p_,v,ww in gls:
        hrset(o,u is None)
        if u is None: continue
        k=max(0,u); q=p_+v*k; q.z=max(.1,q.z-9*k*k); o.location=q; o.rotation_euler=ww*k; o.scale=(1,1,1) if k<=0 else (.8,1,.8)
class Bits:                                             # small flying things: chips, water, sheets, sparks, motes
    def __init__(s,n,m,size,seed): 
        r=random.Random(seed); s.o=[(box(tuple(q*r.uniform(.6,1.4) for q in size),(0,0,0),m,None,0),Vector((r.gauss(0,1),r.gauss(0,1),r.uniform(.2,1.5))),Vector([r.gauss(0,8) for _ in range(3)]),r.random()) for _ in range(n)]
    def off(s): 
        for q in s.o: hrset(q[0],True)
    def set(s,u,loc,vel=5,grav=9,box_=(0,0,0),bias=(0,0,0),life=1.4):
        for o,d,ww,f in s.o:
            on=0<=u<life; hrset(o,not on)
            if on: p=Vector(loc)+Vector(((f-.5)*box_[0],((f*7)%1-.5)*box_[1],((f*13)%1-.5)*box_[2]))+(d*vel+Vector(bias))*u; p.z=max(.08,p.z-.5*grav*u*u); o.location=p; o.rotation_euler=ww*u; c=min(1,(life-u)*4); o.scale=(c,)*3
B_={'chip':Bits(26,mat('chip',(1,.42,.05)),(.3,.07,.26),1),'water':Bits(60,mat('drop',(.55,.92,1),1.2),(.22,.22,.22),2),'sheet':Bits(26,mat('paper',(.9,.86,.74)),(1.0,.02,1.3),3),'spark':Bits(34,mat('spk',(1,.6,.15),9),(.05,.05,.4),4),'mote':Bits(70,mat('mote',(.55,.35,1),4),(.12,.12,.12),5),'crumb':Bits(40,mat('conc',(.40,.37,.34),rough=.9),(.36,.3,.28),6),'frost':Bits(50,mat('fr',(.75,.95,1),3),(.09,.09,.09),7),'wood':Bits(24,WD2,(.2,.2,1.1),8)}
bO=Burst('bO',(1,.5,.12),50,3); bW=Burst('bW',(.75,.9,1),50,4); aK=Aura('aK',(1,.17,.01),(1,.55,.08),1.1); aS=Aura('aS',(.10,.03,.55),(.35,.16,1),1.1); aN=Aura('aN',(.015,.16,1),(.25,.75,1),1.2)
fxl=D.lights.new('fxl','POINT'); fxl.shadow_soft_size=.8; fxo=link(D.objects.new('fxl',fxl)); fx2=D.lights.new('fx2','POINT'); fx2.shadow_soft_size=.8; fx2o=link(D.objects.new('fx2',fx2))
skip=set()
for X_ in(aK,aS,aN): skip|={o.name for o in [*X_.root.children_recursive,*(q[0] for q in X_.st.o)]}
for X_ in(bO,bW): skip|={o.name for o in [X_.core,X_.ring,X_.ring2,*(q[0] for q in X_.sp),*(q[0] for q in X_.db)]}
for X_ in B_.values(): skip|={q[0].name for q in X_.o}
skip|={q[0].name for q in gls}|{c.mouth.name for c in [*PEOPLE,shade]}
PACKS={'golden':['golden_cast.py','rest_cast.py','golden_props.py'],'pit':['golden_cast.py','rest_cast.py','golden_props.py','pit_cast.py'],'zero':['golden_cast.py','golden_props.py','zero_cast.py']}
packs=PACKS.get('golden' if A[0]=='golden' else FILM) or ([] if FILM=='story' else json.load(open(FILM+'/packs.json')))      # a new film lists the cast/set files it needs in NAME/packs.json
for f_ in packs: exec(open(f_,encoding='utf8').read())
if packs: skip|={c.mouth.name for c in PEOPLE}
if packs: from mathutils import Matrix; exec(open('fastmerge.py',encoding='utf8').read()); print('T build',round(time.process_time(),1),flush=True); fmerge(skip); print('T merge',round(time.process_time(),1),flush=True)
else: merge(skip=skip)
# ---------- lights / camera ----------
def area(n,col,size): l=D.lights.new(n,'AREA'); l.color=col; l.size=size; return link(D.objects.new(n,l))
key=area('key',(1,.9,.8),5); rim=area('rim',(.6,.6,1),6); sun=D.lights.new('sun','SUN'); sun.angle=.03; so=link(D.objects.new('sun',sun)); so.rotation_euler=(R(42),R(16),R(24))
for l_ in D.lights:
    if l_.name not in('key','sun'): l_.use_shadow=False
S.eevee.shadow_pool_size='512'
wd=D.worlds.new('w'); S.world=wd; wd.use_nodes=True; nt=wd.node_tree; nt.nodes.clear(); N=nt.nodes.new; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); rp=N('ShaderNodeValToRGB'); bg=N('ShaderNodeBackground'); wo=N('ShaderNodeOutputWorld')
for a_,b_ in((tc.outputs['Generated'],sp.inputs[0]),(sp.outputs[2],rp.inputs[0]),(rp.outputs[0],bg.inputs[0]),(bg.outputs[0],wo.inputs[0])): nt.links.new(a_,b_)
rp.color_ramp.elements[1].position=.6
MODE={ # horizon, zenith, world, sun colour, sun, key, rim, rim colour
 'day':((.62,.85,1),(.08,.30,.85),.75,(1,.90,.74),2.6,330,500,(.7,.85,1)),'dusk':((1,.36,.20),(.10,.05,.30),.7,(1,.5,.35),1.3,420,900,(1,.45,.5)),'night':((.12,.05,.30),(.01,.012,.07),.8,(.45,.5,1),.55,300,950,(.40,.45,1)),
 'in':((.55,.50,.50),(.45,.42,.48),.62,(1,.86,.68),1.5,360,420,(1,.8,.6)),'innight':((.05,.05,.16),(.03,.03,.10),.7,(.4,.5,1),.42,150,700,(.35,.45,1)),'void':((.03,.02,.10),(.005,.005,.03),.8,(.5,.5,1),.4,330,900,(.2,.45,1))}
def amb(m,dim=1):
    a,b,c,d,e,f,g,h=MODE[m]; rp.color_ramp.elements[0].color=(*a,1); rp.color_ramp.elements[1].color=(*b,1); bg.inputs[1].default_value=c*dim; sun.color=d; sun.energy=e*dim; lit.k,lit.r=f*(.35+.65*dim),g; rim.data.color=h
ss=lambda x:(lambda x:x*x*(3-2*x))(max(0,min(1,x))); eo=lambda x:1-(1-max(0,min(1,x)))**3; L=lambda a,b,k:a+(b-a)*k
def back(x): x=max(0,min(1,x)); return 1+2.7*(x-1)**3+1.7*(x-1)**2           # overshoot
def cam_(p,q,lens,roll=0,shake=0,hand=.03):
    n=lambda s_:math.sin(NOW*1.9+s_)*.6+math.sin(NOW*3.7+s_*2.1)*.4; j=random.Random(int(NOW*30+.5)); h=lambda s_:n(s_)*hand+j.uniform(-1,1)*shake
    p=Vector(p)+Vector((h(1),h(2),h(3))); q=Vector(q)+Vector((h(4),h(5),h(6)))*.7; cam.location=p; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=(q-p).to_track_quat('-Z','Y')@Quaternion((0,0,1),R(roll+j.uniform(-1,1)*shake*4)); cam.data.lens=lens; lit(q,p)
cam=D.objects.new('cam',D.cameras.new('cam')); link(cam); S.camera=cam; cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=36; cam.data.clip_end=400
def lit(sub,frm,side=1):
    s_=Vector(sub); d=Vector(frm)-s_; d.z=0; d.normalize(); r=Vector((-d.y,d.x,0))*side
    key.location=s_+d*6+r*4.5+Vector((0,0,3.8)); key.rotation_euler=(s_-key.location).to_track_quat('-Z','Y').to_euler(); key.data.energy=lit.k
    rim.location=s_-d*5-r*4+Vector((0,0,4)); rim.rotation_euler=(s_-rim.location).to_track_quat('-Z','Y').to_euler(); rim.data.energy=lit.r
def light(col,loc,e,second=False): l,o=(fx2,fx2o) if second else (fxl,fxo); l.color=col; l.energy=e; o.location=loc
hit=lambda u,s=.3,k=7: s*math.exp(-u*k) if u>=0 else 0
# ---------- acting ----------
def walk(t,f=1.7,amp=30,arms=.8,**k): a=math.sin(t*f*6.2832)*amp; o=dict(lR=a,lL=-a,aR=(-a*arms,8),aL=(a*arms,8),tw=a*.22,side=a*.06,drop=.10*abs(a)/30*abs(math.sin(t*f*6.2832))); o.update(k); return o
def run(t,**k): o=walk(t,2.7,50,1.25,lean=17); o['drop']=.14+.16*math.sin(t*2.7*12.566); o.update(k); return o
def idle(t,ph=0,**k): a=math.sin(t*2.6+ph); o=dict(aR=(5+3*a,8),aL=(5-3*a,8),head=(2*a,8*math.sin(t*1.3+ph)),lean=1.5*a,side=1.5*math.sin(t*1.7+ph)); o.update(k); return o
def mix(a,b,z):
    o={}
    for q in set(a)|set(b):
        x,y=a.get(q,0),b.get(q,0)
        if isinstance(x,tuple) or isinstance(y,tuple): x=x or (0,0); y=y or (0,0); o[q]=tuple(m+(n-m)*z for m,n in zip(x,y))
        else: o[q]=x+(y-x)*z
    return o
def put(c,loc,rot=0,scale=1,mouth='flat',op=0,wide=1,**k):
    yw=[0,0]
    for n_,q in enumerate(('aR','aL')):                 # negative side angle on a raised arm = reach inward across the body
        f_,s_=k.get(q,(0,4))
        if s_<0 and 30<f_<140: yw[n_]=-1.3*s_; k[q]=(f_,0)
    c.show(True); c.pose(loc,rot,scale=scale,sword=False,**k); c.armR.rotation_euler.z=R(yw[0]); c.armL.rotation_euler.z=-R(yw[1])
    if c is noah: c.face(mouth=='grit',NLENS[0])
    elif hasattr(c,'face'): c.face(mouth,op,wide)
    hide(c.mouth,c is noah and mouth=='grit')
    for i,(g,e) in enumerate(phs): 
        if (i<6 and stu[i] is c) or (i==6 and kade is c): hide(g,True)
def phoneon(i,screen=True): g,e=phs[i]; hide(g,False); hide(e,not screen)
def show(n,loc=(0,0,0),rot=(0,0,0),scale=1): o=P[n]; hide(o,False); o.location=loc; o.rotation_euler=[R(q) for q in rot]; o.scale=(scale,)*3 if not isinstance(scale,tuple) else scale; return o
def hand(c,left=False,d=-1.75,fwd=0): bpy.context.view_layer.update(); return (c.armL if left else c.armR).matrix_world@Vector((0,fwd,d))
def held(n,c,left=False,rot=(0,0,0),scale=1,d=-1.75,fwd=-.1): p=hand(c,left,d,fwd); q=(c.armL if left else c.armR).matrix_world.to_euler(); show(n,p,(0,0,0),scale); P[n].rotation_euler=(q.to_matrix()@Euler([R(x) for x in rot]).to_matrix()).to_euler()
def tag(l,loc,u,rot=0): 
    if u>0: show('tag'+l,(loc[0],loc[1],loc[2]+.06*math.sin(NOW*4)),(0,6*math.sin(NOW*3),rot),L(2.6,1,eo(u/.16)))
talk=lambda t,f=22: max(0,math.sin(t*f))*.8+.15*abs(math.sin(t*9))
PRE=lambda:None; NLENS=[0]; NOW=0; SH=[]; INK=[]
def shot(cue,setn,mode,sfx=()):
    def d(f): SH.append((cue if isinstance(cue,(int,float)) else at(cue),f,setn,mode,sfx)); return f
    return d
exec(open('shots.py' if FILM=='story' else FILM+'_shots.py',encoding='utf8').read())
SH.sort(key=lambda s:s[0]); CUTS=[max(0,s[0]-.05) for s in SH]
def state(t):
    global NOW; NOW=t; i=max(k for k,c in enumerate(CUTS) if t>=c-1e-6); u=t-CUTS[i]; d=(CUTS+[END])[i+1]-CUTS[i]
    for q in SETS.values(): hide(q,True)
    for c in PEOPLE: c.show(False)
    shade.show(False); lion.off(); window(None); PRE(); [hide(o,True) for o in P.values()]; [b.off() for b in B_.values()]; bO.set(None,(0,0,0)); bW.set(None,(0,0,0)); [a.set(False) for a in(aK,aS,aN)]; fxl.energy=fx2.energy=0; NLENS[0]=0
    for m in wm: next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=3.2 if SH[i][3] in('night','dusk') else .15
    LAMPN.default_value=12 if SH[i][3]!='day' else 0
    TB.location=(7.6,5.2,0)
    if SH[i][2]: hide(SETS[SH[i][2]],False)
    amb(SH[i][3]); SH[i][1](u,d,u/d,t); flush() if FILM!='story' else None; return i
LAMPN=next(n for n in LAMP.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength']
def out(p): S.render.filepath=os.path.abspath(p); bpy.ops.render.render(write_still=True)
if A[0]=='strip':
    S.render.resolution_percentage=40; S.eevee.taa_render_samples=6; C2=CUTS+[END]; T0=time.time(); n=0
    for i in range(int(A[1]),min(int(A[2]),len(SH))):
        for j in range(4): state(C2[i]+(C2[i+1]-C2[i])*(j+.5)/4); out(('strip2' if FILM=='story' else FILM+'/strip')+'/%03d_%d.jpg'%(i,j)); n+=1
    print('STRIP',n,round((time.time()-T0)/n,2),flush=True)
elif A[0]=='frames':
    K,N_=int(A[1]),int(A[2]); a,b=(int(A[3]),int(A[4])) if len(A)>4 else (0,int(END*30))
    for f in [q for q in range(a+K,b,N_) if FILM=='story' or not (os.path.exists(FRD+'/%05d.jpg'%q) and os.path.getsize(FRD+'/%05d.jpg'%q)>20000)]: state(f/30+1e-4); out(FRD+'/%05d.jpg'%f)
elif A[0]=='save': state(1.0); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(('broken_shadow_world' if FILM=='story' else FILM+'_world')+'.blend'),compress=True)
if A[0]=='cuts': json.dump(dict(cuts=CUTS,end=END,ink=INK,sfx=[[(n,(c+x if isinstance(x,(int,float)) else at(x,c-.1))) for n,x in s[4]] for s,c in zip(SH,CUTS)]),open(FILM+'/cuts.json','w')); L_=[b-a for a,b in zip(CUTS,CUTS[1:]+[END])]; print('SHOTS',len(SH),'min',round(min(L_),2),'max',round(max(L_),2),[(i,round(x,1)) for i,x in enumerate(L_) if x>3 or x<.7])
if A[0]=='stills':
    S.render.resolution_percentage=60
    for q in A[1].split(','): i,f=q.split(':'); i=int(i); C2=CUTS+[END]; state(C2[i]+(C2[i+1]-C2[i])*float(f)); out(('stills' if FILM=='story' else FILM+'/stills')+'/s%03d_%s.jpg'%(i,f))


if A[0]=='prof':
    S.render.resolution_percentage=int(A[1]) ; C2=CUTS+[END]; a=b=0; n=0
    for i in range(0,len(SH),4):
        for j in(.3,.31): T1=time.time(); state(C2[i]+(C2[i+1]-C2[i])*j); T2=time.time(); out(FILM+'/prof.jpg'); a+=T2-T1; b+=time.time()-T2; n+=1
    print('PROF pose %.3f render %.3f objects %d'%(a/n,b/n,len(S.objects)),flush=True)

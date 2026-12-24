"""Part 3 cast, places and props: The First Shadow, the Eclipse Pit, the junk truck, the driveway and the hill."""
OBM=mat('obsm',(.016,.013,.026),rough=.15); OBM2=mat('obsm2',(.050,.040,.080),rough=.28); VF=mat('vfire',(.13,.008,1),1.25); VF2=mat('vfire2',(.30,.05,1),1.7); FEYE=mat('feye',(1,1,1),3.6); VGL=mat('vglow',(.42,.12,1),6); rq=random.Random(77)
# ---------------------------------------------------------------- the First Shadow
fs=Kid('fs',(.02,.02,.03),(.3,.1,1),(.02,.02,.03),(.02,.02,.03),'curly',90,simple=True); fs.masked=True
for o in fs.root.children_recursive:
    if o.type in('MESH','FONT'):
        if o.type=='MESH': o.data=D.meshes.new('none'); o.modifiers.clear()
        else: o.data.body=''
def spike(par,loc,d,l,w,m=None,wy=None): v=Vector(d).normalized(); o=box((w,wy or w*.6,l),tuple(Vector(loc)+v*l*.45),m or(OBM if rq.random()<.7 else OBM2),par,.02,taper=.06); o.rotation_euler=v.to_track_quat('Z','Y').to_euler(); return o
def eyes(par,n,x0,x1,z0,z1,y,s0=.05,s1=.13):
    for i in range(n): r=rq.uniform(s0,s1)*(1 if rq.random()<.8 else 1.5); disc(r,(rq.uniform(x0,x1),y-.012*rq.random(),rq.uniform(z0,z1)),FEYE,par,seg=4 if rq.random()<.6 else 8,sz=rq.uniform(.35,.7)).rotation_euler=(R(90),R(rq.uniform(-25,25)),0)
b_=fs.body; box((2.5,1.5,1.5),(0,0,1.35),OBM,b_,.10); box((1.6,1.2,1.4),(0,.05,.3),OBM2,b_,.08,taper=1.35)
fs.pl=[]
for sx in(-1,1):                                                   # two chest plates on hinges
    e=empty('fspl',(sx*1.28,-.72,1.35),b_); fs.pl.append(e); box((1.26,.26,1.5),(-sx*.63,-.06,0),OBM2,e,.05,taper=.86); [spike(e,(-sx*rq.uniform(.3,1.0),-.16,rq.uniform(-.5,.5)),(sx*rq.uniform(.1,.5),-.6,rq.uniform(-.3,1)),rq.uniform(.35,.7),.3) for _ in range(5)]; eyes(e,20,min(-sx*.1,-sx*1.15),max(-sx*.1,-sx*1.15),-.6,.6,-.24)
fs.core=empty('fscore',(0,-.79,1.35),b_); disc(.62,(0,0,0),mat('fscorem',(.50,.32,1),.85),fs.core,seg=9,sz=1.1); disc(1.0,(0,.012,0),mat('fscoreh',(.20,.03,1),.8),fs.core,seg=11,sz=.75)
fs.crk=empty('fscrk',(0,-1.02,1.35),b_)
for i in range(9):
    a=i*.698+.2; p=[(0,0,0)]; [p.append((p[-1][0]+math.cos(a+rq.uniform(-.6,.6))*.32,-.03,p[-1][2]+math.sin(a+rq.uniform(-.6,.6))*.26)) for _ in range(4)]; tube(p,.035,mat('crkw',(.70,.52,1),2.2),fs.crk,4)
for sx in(-1,1):
    for i in range(9): spike(b_,(sx*rq.uniform(1.0,1.6),rq.uniform(-.4,.5),rq.uniform(1.9,2.2)),(sx*rq.uniform(.3,1.1),rq.uniform(-.2,.4),1),rq.uniform(.8,1.9),.42)
[spike(b_,(rq.uniform(-1.1,1.1),.6,rq.uniform(.4,2)),(rq.uniform(-.5,.5),1,rq.uniform(.2,1.2)),rq.uniform(.9,1.8),.4) for _ in range(12)]
fs.tail=[]
for i in range(26):                                                # ragged darkness instead of legs
    a=i*2.399; q=.35+.75*math.sqrt(i/26); e=empty('fst',(math.cos(a)*q*1.1,math.sin(a)*q*.7,.1),b_); l=rq.uniform(2.6,4.6); box((.62,.42,l),(0,0,-l/2),OBM if i%3 else OBM2,e,.04).rotation_euler=(R(180),0,0); D.objects[-1:]; fs.tail.append((e,a))
    if i%5==0: tube([(0,-.24,-.4),(.06,-.2,-l*.45),(0,-.1,-l*.8)],.03,VGL,e,4)
eyes(b_,26,-.7,.7,-.2,.75,-.66,.05,.12)
for e,sx in((fs.armR,-1),(fs.armL,1)):
    box((1.15,1.15,1.3),(0,0,-.45),OBM,e,.08,taper=1.12); box((1.0,1.0,1.4),(0,0,-1.75),OBM2,e,.08,taper=1.2); [spike(e,(sx*.4,rq.uniform(-.3,.3),rq.uniform(-1.9,.2)),(sx,rq.uniform(-.4,.4),rq.uniform(.4,1.4)),rq.uniform(.7,1.5),.36) for _ in range(8)]
    eyes(e,16,-.45,.45,-2.2,0,-.60,.04,.11)
    for k in range(4): spike(e,((k-1.5)*.27,-.1,-2.4),((k-1.5)*.16,-.25,-1),1.15,.24,OBM)
h_=fs.head; box((1.3,1.25,1.15),(0,0,.55),OBM,h_,.10,taper=.82); box((1.0,.5,.55),(0,-.52,.12),OBM2,h_,.06,taper=1.3); [spike(h_,(sx*.6,.1,rq.uniform(.2,1)),(sx,.3,rq.uniform(.2,.9)),rq.uniform(.6,1.1),.3) for sx in(-1,1) for _ in range(4)]
for sx in(-1,1): disc(.27,(sx*.30,-.665,.62),FEYE,h_,seg=4,sz=.42).rotation_euler=(R(90),R(sx*18),0)
eyes(h_,12,-.5,.5,.25,1.0,-.655,.04,.08); fs.cr=empty('fscr',(0,0,1.05),h_)
for i in range(11): a=i*.571; spike(fs.cr,(math.cos(a)*.6,math.sin(a)*.55,0),(math.cos(a)*.45,math.sin(a)*.45,1),.75+.5*(i%2),.26,OBM)
fs.fl=[empty('fsfl%d'%i,(0,0,.05),fs.cr) for i in range(3)]
for i,e in enumerate(fs.fl):
    bm=bmesh.new(); r_=random.Random(i+5)
    for k in range(20): a=k*.314+i*.1; p=Vector((math.cos(a)*(.62-.12*i),math.sin(a)*(.58-.12*i),0)); l=r_.uniform(.7,1.5)*(1.15-.2*i); lock(bm,p,p+Vector((math.cos(a)*.18,math.sin(a)*.18,l*.55)),p+Vector((r_.uniform(-.2,.2),r_.uniform(-.2,.2),l)),.20)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); mesh(bm,(VF,VF2,VF)[i],'vfl',e,smooth=True)
PEOPLE.append(fs)
def FS(loc,rot=0,scale=3,t=0,open_=0,crack=0,crown=1,**k):
    o=dict(aR=(20+5*math.sin(t*1.1),24),aL=(20-5*math.sin(t*1.2),24),head=(10,7*math.sin(t*.8)),side=2*math.sin(t*.9)); o.update(k); put(fs,loc,rot,scale,**o); hide(fs.mouth,True)
    for e,sx in zip(fs.pl,(-1,1)): e.rotation_euler=(0,0,R(sx*-105*open_))
    hide(fs.crk,crack<=0); fs.crk.scale=(max(.01,crack),)*3; hide(fs.core,open_<=.02); fs.core.scale=(1+.08*math.sin(t*17),)*3; hide(fs.cr,crown<=0)
    for i,(e,a) in enumerate(fs.tail): e.rotation_euler=(R(9*math.sin(t*1.7+i)),R(9*math.cos(t*1.4+i*1.3)),0)
    for i,e in enumerate(fs.fl): e.scale=(1+.06*math.sin(t*11+i),)*2+(crown*(1+.22*math.sin(t*(13+3*i)+i*2)),); e.rotation_euler.z=t*(.8-.7*i)
def chest(x=0,y=-1.1,z=1.35): bpy.context.view_layer.update(); return fs.body.matrix_world@Vector((x,y,z))
# ---------------------------------------------------------------- crowds of little shadows
def figure(name,m):
    bm=bmesh.new()
    for sz,lc in(((.95,.5,1.0),(0,0,1.5)),((.6,.6,.58),(0,0,2.3)),((.42,.44,1.0),(-.25,0,.5)),((.42,.44,1.0),(.25,0,.5)),((.4,.45,1.0),(-.70,0,1.5)),((.4,.45,1.0),(.70,0,1.5))):
        r=bmesh.ops.create_cube(bm,size=1); [setattr(v,'co',Vector((v.co.x*sz[0]+lc[0],v.co.y*sz[1]+lc[1],v.co.z*sz[2]+lc[2]-1.4))) for v in r['verts']]
    me=D.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); return me
def rimmat(name,base,edge,e):
    m=mat(name,base,1,rough=.8); nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Emission Color'].default_value=(*edge,1); f=nt.nodes.new('ShaderNodeLayerWeight'); f.inputs[0].default_value=.25; q=nt.nodes.new('ShaderNodeMapRange'); q.inputs['To Min'].default_value=.02; q.inputs['To Max'].default_value=e; nt.links.new(f.outputs['Facing'],q.inputs['Value']); nt.links.new(q.outputs[0],b.inputs['Emission Strength']); return m
def crowd(n,me,nm):
    out=[]
    for i in range(n): o=D.objects.new(nm+str(i),me); link(o); skip.add(o.name); out.append(o)
    return out
SHM=rimmat('swsh',(.004,.003,.010),(.22,.05,1),.42); SWD=crowd(110,figure('swd',SHM),'swd'); SWL=crowd(90,figure('swl',mat('swlm',(.45,.66,1),.95)),'swl'); SWG=crowd(60,figure('swg',mat('swgm',(1,.55,.12),1.0)),'swg')
def swarm(S_,fn,n=None):                                           # fn(i, random 0-1, random 0-1) -> location, scale, rotation or None
    for i,o in enumerate(S_[:n]):
        q=fn(i,(i*.61803)%1,(i*.41421)%1); VISQ(o,q is None)
        if q: o.location=q[0]; o.scale=(q[1],)*3; o.rotation_euler=[R(x) for x in q[2]]
VISQ=lambda o,h: hide(o,h)
# ---------------------------------------------------------------- liquid darkness
LQ=rimmat('liquid',(.002,.001,.006),(.16,.03,.9),.30); next(n for n in LQ.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Roughness'].default_value=.06
def waves(name,w,h,step,amp,m):
    bm=bmesh.new(); X=int(w/step); Y=int(h/step); K=2*math.pi/6; g_=[[bm.verts.new(((i-X/2)*step,(j-Y/2)*step,amp*(math.sin((i-X/2)*step*K)*.5+math.sin((j-Y/2)*step*K+1)*.6+.45*math.sin(((i-X/2)+(j-Y/2))*step*K*2)))) for i in range(X+1)] for j in range(Y+1)]
    [bm.faces.new((g_[j][i],g_[j][i+1],g_[j+1][i+1],g_[j+1][i])) for j in range(Y) for i in range(X)]; return mesh(bm,m,name,None,smooth=True)
oc=prop('ocean',waves('oceanm',96,96,.6,.42,LQ)); stf=prop('stonefloor',waves('stonem',96,96,1.5,.16,mat('pstone',(.17,.16,.21),rough=.9)))
def ocean(t,z=-3,y=30,k=1): show('ocean',((t*.9)%6,y+(t*1.3)%6,z),(0,0,0),(1,1,k))
gp=prop('goo',empty('goo')); disc(1,(0,0,.05),LQ,gp,seg=30,rot=(0,0,0)); 
for i in range(18): a=i*.349; q=rq.uniform(.86,1.16); disc(rq.uniform(.10,.24),(math.cos(a)*q,math.sin(a)*q,.045),LQ,gp,seg=14,rot=(0,0,0))
tube([(math.cos(a)*.985,math.sin(a)*.985,.06) for a in [k*.157 for k in range(40)]],.012,VGL,gp,4,True)
bubs=[ico('bub%d'%i,LQ,None,1,3) for i in range(22)]; skip|={o.name for o in bubs}
def bubbles(t,loc,rad,size=.5,on=True):
    for i,o in enumerate(bubs): f=(t*(.7+.5*((i*.37)%1))+i*.618)%1; a=i*2.4; q=rad*math.sqrt((i+.5)/22); hide(o,not on); o.location=(loc[0]+math.cos(a)*q,loc[1]+math.sin(a)*q,loc[2]-.1+.25*f*size); z=size*(.35+.65*((i*.77)%1))*math.sin(3.14*min(1,f*1.08))**.6+.001 if f<.92 else .001; o.scale=(z,z,z*.8)
# dark smoke for when it falls apart
puv=[]; [puv.append((ico('puv%d'%i,mat('dsm%d'%(i%3),[(.14,.08,.26),(.22,.14,.36),(.08,.05,.15)][i%3],.10,rough=1),None),Vector((rq.gauss(0,1),rq.gauss(0,.6),rq.gauss(.2,1))),rq.uniform(.6,1.4))) for i in range(34)]; skip|={o.name for o,_a,_b in puv}
def dsmoke(u,loc,s=1,life=3.5):
    for o,v,q in puv:
        hide(o,not 0<=u<life)
        if u>=0: o.location=Vector(loc)+v*s*3.4*(1-math.exp(-u*1.6))+Vector((0,0,-1.6*u*u*.4*s)); z=s*q*1.7*(1-math.exp(-u*7))*max(0,1-u/life)+.001; o.scale=(z,)*3
# ---------------------------------------------------------------- Eclipse Pit
pt=newset('pit'); PR=mat('prock',(.055,.045,.085),rough=.8); PR2=mat('prock2',(.09,.075,.13),rough=.75)
box((24,17,3),(0,-5.2,-1.5),brickmat('pledge',(.085,.075,.115),(.10,.088,.135),(.045,.035,.075),4,4,.06,off=0,rough=.85),pt,.1)
for i in range(26): x=-12+i*.96; box((rq.uniform(.9,1.7),rq.uniform(1,2.6),rq.uniform(2.2,4)),(x,3.3+rq.uniform(-.4,.5),-1.9+rq.uniform(-.3,.35)),PR2 if i%3 else PR,pt,.08,(R(rq.uniform(-8,8)),R(rq.uniform(-8,8)),R(rq.uniform(-20,20))),taper=rq.uniform(.6,.95))
for i in range(46):                                                # chasm walls: a horseshoe of broken columns
    a=R(-28+i*236/45); q=rq.uniform(33,40); H=rq.uniform(28,58); box((rq.uniform(4,7),rq.uniform(4,6),H),(math.cos(a)*q,24+math.sin(a)*q,H/2-9),PR if i%2 else PR2,pt,.2,(R(rq.uniform(-3,3)),R(rq.uniform(-3,3)),a),taper=rq.uniform(.6,1.1))
    if i%4==0: tube([(math.cos(a)*(q-3.6)+rq.uniform(-.7,.7),24+math.sin(a)*(q-3.6),z) for z in range(-4,26,3)],.10,VGL,pt,4)
for i in range(30): a=rq.uniform(0,6.28); q=rq.uniform(8,34); l=rq.uniform(6,18); box((rq.uniform(1.5,3.4),)*2+(l,),(math.cos(a)*q,24+math.sin(a)*q,46-l/2),PR,pt,.1,(R(180),0,rq.random()*3),taper=.08)
disc(7,(0,24,46),mat('skyhole',(.40,.46,.95),.8),pt,seg=30,rot=(0,0,0))
for i in range(12): x=rq.choice((-1,1))*rq.uniform(5,11); box((rq.uniform(.6,1.8),)*3,(x,rq.uniform(-6,2.5),.3),PR2,pt,.08,(rq.random()*3,rq.random()*3,0))
# ---------------------------------------------------------------- tunnels
tnn=newset('tunnel'); tseg=[]; TW=brickmat('tbrk',(.20,.17,.18),(.24,.20,.20),(.10,.08,.09),1.5,.6,.05); TC=mat('tconc',(.17,.17,.20),rough=.9)
for i in range(10):
    e=empty('tseg%d'%i,(0,0,0),tnn); box((12,8.02,.6),(0,0,-.3),TC,e,0); [box((.6,8.02,8),(x,0,4),TW,e,0) for x in(-6.2,6.2)]; box((12.6,8.02,.6),(0,0,8.2),TC,e,0); [box((1.0,.7,9),(x,-3.6,4),TC,e,.06) for x in(-5.8,5.8)]; box((12,.7,.9),(0,-3.6,7.8),TC,e,.06)
    [box((.16,8.02,.14),(x,0,.06),STL,e,0) for x in(-1.6,1.6)]; [tube([(x,-4,z),(x,4,z)],.14,mat('pipe',(.40,.20,.10)),e,6) for x,z in((-5.6,6.6),(-5.6,6.1),(5.6,6.4))]; box((.3,2.2,.4),(5.75,0,5.2),mat('tlampw' if i%2 else 'tlampr',(1,.78,.42) if i%2 else (1,.18,.08),8),e,0); tseg.append(e)
def tunnel(t,sp): [setattr(e.location,'y',(i*8+t*sp)%80-24) for i,e in enumerate(tseg)]
# ---------------------------------------------------------------- Dad's junk truck, nose toward -y
tr=prop('truck',empty('truck')); TRB=mat('trk',(.16,.34,.36),rough=.6); TRR=mat('trust',(.40,.17,.06),rough=.95); TRW=mat('trkw',(.62,.58,.48),rough=.7); BKK=mat('black',(.004,.004,.006))
box((4.6,11,.5),(0,.6,1.25),BKK,tr,.05); box((4.7,3.6,1.35),(0,-3.0,2.15),TRB,tr,.18,taper=.94); box((3.9,2.6,.08),(-.1,-3.0,2.86),TRR,tr,.02); box((4.8,.5,.55),(0,-4.95,1.35),STL,tr,.08,(0,R(4),0)); box((3.2,.16,.75),(0,-4.82,2.1),BKK,tr,.02); [box((.12,.2,.7),(-1.3+.52*i,-4.9,2.1),STL,tr,0) for i in range(6)]
for sx in(-1,1):
    disc(.42,(sx*1.85,-4.88,2.15),mat('headl',(1,.90,.62),4.5),tr,seg=18); disc(.52,(sx*1.85,-4.86,2.15),STL,tr,r0=.42,seg=18); box((.25,2.9,1.5),(sx*2.25,.1,2.2),TRW if sx>0 else TRB,tr,.06); box((.28,.2,.12),(sx*2.4,-.6,2.6),STL,tr,.02); box((.18,.18,2.0),(sx*2.15,-1.15,3.8),TRB,tr,.02,(R(-14),0,0)); box((.18,.18,2.0),(sx*2.15,1.45,3.8),TRB,tr,.02)
    box((.3,4.4,1.3),(sx*2.2,4.0,2.2),TRR if sx<0 else TRB,tr,.05); [box((1.0,2.0,.25),(sx*2.35,y,2.05),TRB,tr,.08) for y in(-3.2,4.2)]; box((.5,.12,.4),(sx*2.75,-1.0,3.3),BKK,tr,.03)
box((4.5,2.9,.22),(0,.35,4.85),TRR,tr,.08); box((4.4,.3,1.5),(0,1.55,2.4),TRB,tr,.04); box((4.4,.3,1.3),(0,6.1,2.2),TRW,tr,.05); box((3.8,1.0,.9),(0,.9,1.9),mat('seat',(.30,.12,.08),rough=.9),tr,.1); box((3.9,.4,.7),(0,-1.1,2.75),BKK,tr,.06); tube([(math.cos(a)*.5-1.0,-.75-.12*math.sin(a),3.1+math.sin(a)*.5) for a in [k*.4488 for k in range(14)]],.06,BKK,tr,6,True)
tube([(1.6,5,1.1),(1.7,6.6,1.0)],.14,TRR,tr); twh=[]
for sx in(-1,1):
    for y in(-3.2,4.2):
        e=empty('twh',(sx*2.35,y,1.05),tr); disc(1.05,(sx*.32,0,0),BKK,e,seg=22,rot=(0,R(90),0)); disc(1.05,(-sx*.32,0,0),BKK,e,seg=22,rot=(0,R(90),0)); disc(.55,(sx*.335,0,0),STL if y>0 else TRR,e,seg=7,rot=(0,R(90),0)); bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=22,radius1=1.05,radius2=1.05,depth=.64,cap_ends=False); mesh(bm,mat('tyre',(.03,.03,.035),rough=.9),'ty',e).rotation_euler=(0,R(90),0); [box((.66,.2,.12),(0,math.cos(a)*1.05,math.sin(a)*1.05),mat('tyre',(.03,.03,.035)),e,0,(a+R(90),0,0)) for a in [k*.571 for k in range(11)]]; twh.append(e)
def truck(loc,rot=0,t=0,sp=0,bounce=0,tilt=(0,0)):
    b=bounce*(abs(math.sin(t*13))*.7+.3*math.sin(t*31)); show('truck',(loc[0],loc[1],loc[2]+b),(tilt[0]+bounce*6*math.sin(t*15),tilt[1]+bounce*5*math.sin(t*11),rot)); [setattr(e.rotation_euler,'x',t*sp) for e in twh]
def riders(t,loc,rot=0,jolt=0,who=((0,-1.05,.55,1.55),(2,1.05,.6,1.55),(4,-1.2,3.2,1.6),(1,1.2,3.0,1.6),(3,.1,4.7,1.6)),scale=.72,b=0,up=.4):
    C_=(noah,toby,rina,kade,maya); m=Euler((0,0,R(rot))).to_matrix()
    for i,(c,x,y,z) in enumerate(who):
        p=Vector(loc)+m@Vector((x,y,z)); c=C_[c]; inside=y<1.5; o=dict(aR=(70+10*math.sin(t*11),-16) if inside else (60+40*up*math.sin(t*7+i),50),aL=(70-10*math.sin(t*11),-16) if inside else (60-40*up*math.sin(t*8+i),50),lR=88 if inside else 20,lL=88 if inside else -20,lean=4+5*jolt*math.sin(t*17+i),side=7*jolt*math.sin(t*13+i*2),head=(-4+8*jolt*math.sin(t*19+i),10*math.sin(t*2+i)))
        put(c,(p.x,p.y,p.z-(1.05 if inside else 0)+b+.25*jolt*abs(math.sin(t*14+i))),rot,scale,**(dict(mouth='grit') if c is noah else dict(mouth='flat',op=.8*jolt,wide=1+.35*jolt)),**o)
# ---------------------------------------------------------------- front of the house: porch, driveway, garage
fr=newset('front'); GR=mat('fgrass',(.10,.34,.10),rough=.95); box((90,70,1),(0,14,-.56),GR,fr,0); box((11,46,1),(1.5,-4,-.5),brickmat('drv',(.44,.43,.46),(.47,.46,.49),(.30,.30,.33),5.5,5.5,.05,off=0,rough=.85),fr,.02); box((90,9,1),(0,-24,-.49),brickmat('road3',(.13,.13,.16),(.14,.14,.175),(.1,.1,.13),6,6,.02,off=0),fr,0)
SD=brickmat('siding',(.50,.62,.70),(.53,.65,.73),(.34,.43,.50),14,.7,.05,off=0,rough=.8); box((13,1,9.5),(-11.5,17,4.7),SD,fr,0); box((13.6,1,9.5),(4.2,17,4.7),SD,fr,0); RF=brickmat('roof',(.34,.13,.12),(.40,.16,.14),(.2,.07,.07),1.6,.8,.06); box((31,9,.7),(-3,18.5,11.0),RF,fr,.05,(R(24),0,0)); box((31,.4,.6),(-3,14.4,9.3),WH,fr,.03)
box((9.4,.4,7),(4.2,16.4,3.5),WH,fr,.03); [box((9.0,.1,1.5),(4.2,16.15,.95+1.68*i),mat('gdoor',(.78,.76,.70),rough=.7),fr,.05) for i in range(4)]
box((9,5,.8),(-9.6,14,.4),WD2,fr,.05); [box((3.4,1.2,.4),(-8.6,11-.0-1.1*i,.2-.0),WD,fr,.03) for i in range(1)]; [box((.4,.4,8.2),(x,11.8,4.9),WH,fr,.04) for x in(-13.8,-5.4)]; box((9.4,.4,.5),(-9.6,11.8,8.8),WH,fr,.03); box((2.9,.2,6.6),(-8.6,16.42,4.1),mat('fdoor',(.55,.10,.08),rough=.5),fr,.05); disc(.14,(-7.5,16.25,4.0),GOLD,fr,seg=12)
FW=[]
for x in(-13.0,):
    box((3.6,.2,3.4),(x,16.45,5.2),mat('fwin',(.45,.62,.80),.5,rough=.1),fr,0); [box((3.9,.3,.25),(x,16.35,z),WH,fr,.02) for z in(3.45,6.95)]; [box((.25,.3,3.6),(x+q,16.35,5.2),WH,fr,.02) for q in(-1.9,0,1.9)]
[tree(x,y,fr,h) for x,y,h in((-22,22,7),(16,22,8),(24,14,7),(-27,10,8))]; [box((.35,.35,3.0),(x,-18.5,1.5),WH,fr,.03) for x in range(-40,-5,4)]; [box((36,.2,.35),(-22,-18.5,z),WH,fr,.02) for z in(1.2,2.4)]; box((.4,.4,3),(8.6,-15.5,1.5),WD,fr,.03); box((1.1,1.8,1.1),(8.6,-15.5,3.4),mat('mbox',(.15,.25,.55),rough=.4),fr,.2)
rk=prop('rack',empty('rack')); [tube([(x,-.6,0),(x,-.6,1.3),(x,.6,1.3),(x,.6,0)],.08,STL,rk,6) for x in(-1.6,-.8,0,.8,1.6)]; tube([(-2,-.6,.1),(2,-.6,.1)],.08,STL,rk,6); tube([(-2,.6,.1),(2,.6,.1)],.08,STL,rk,6)
# ---------------------------------------------------------------- the hill over the city
hl=newset('hill'); box((60,30,1),(0,-7,-.5),GR,hl,0); box((60,1.0,.8),(0,8,.1),PR2,hl,.1); [box((.35,.35,2.4),(x,7.6,1.2),WD,hl,.03) for x in range(-28,30,4)]; [box((58,.18,.3),(0,7.6,z),WD2,hl,.02) for z in(1.2,2.1)]; rh=random.Random(4); WN=mat('hwin',(1,.86,.55),2.0)
for i in range(110):
    x=rh.uniform(-75,75); y=rh.uniform(30,105); w,d_=rh.uniform(3.5,8),rh.uniform(3.5,8); H=rh.uniform(6,20)*(1+.9*math.exp(-(x/22)**2)); box((w,d_,H),(x,y,H/2-13),mat('hb%d'%(i%5),[(.36,.30,.42),(.48,.36,.40),(.28,.30,.44),(.55,.42,.40),(.32,.26,.36)][i%5],rough=.9),hl,.05)
    if i%2==0: [box((w*.13,.1,.5),(x+w*(q-.5)*.8,y-d_/2-.04,H-13-1.4-1.6*j),WN,hl,0) for q in(.1,.5,.9) for j in range(4) if rh.random()<.6]
box((400,160,1),(0,80,-13.4),mat('hgr',(.20,.24,.24),rough=1),hl,0); disc(9,(18,190,16),mat('sunb',(1,.80,.45),9),hl,seg=40)
# ---------------------------------------------------------------- props
to=prop('toast1',empty('toast1')); box((.8,.8,.14),(0,0,0),mat('toast',(.55,.27,.08)),to,.05); box((.62,.62,.02),(0,0,.08),mat('jam',(.60,.03,.05),.1,rough=.2),to,.05)
ju=prop('juice',empty('juice')); box((.62,.62,.07),(0,0,.035),WH,ju,.02)
bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=20,radius1=.30,radius2=.36,depth=1.05,cap_ends=False); mesh(bm,blend('glassb',(.75,.9,1),.28),'jg',ju,(0,0,.55)); bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=20,radius1=.27,radius2=.32,depth=.72,cap_ends=True); mesh(bm,mat('ojuice',(1,.42,.02),.5),'jl',ju,(0,0,.44))
pgn=prop('oldpage',empty('oldpage')); box((3.4,.05,4.4),(0,0,0),mat('oldp',(.72,.60,.40),.12,rough=.95),pgn,.02); INKM=mat('inkm',(.05,.02,.09)); box((.95,.02,1.2),(0,-.04,-.2),INKM,pgn,0,taper=1.3); box((.5,.02,.5),(0,-.04,.72),INKM,pgn,0); [box((.13,.02,.5),((i-2)*.13,-.04,1.15),INKM,pgn,0,(0,R((i-2)*9),0),taper=.1) for i in range(5)]; [disc(.05,(x,-.055,z),mat('oldp',(.72,.60,.40)),pgn,seg=8) for x,z in((-.1,.78),(.1,.78),(0,.1),(-.25,-.2),(.22,-.3),(.05,-.55))]
for i in range(9): a=R(-70+i*40-90); x,z=math.cos(a)*1.25,math.sin(a)*1.5-.25; tube([(x*.55,-.04,z*.55),(x,-.04,z)],.018,INKM,pgn,4); box((.12,.02,.26),(x*1.08,-.04,z*1.08),INKM,pgn,0); disc(.07,(x*1.08,-.04,z*1.08+.2),INKM,pgn,seg=8)
flr=prop('flare',empty('flare')); box((.16,.16,1.0),(0,0,0),mat('flst',(.80,.06,.04)),flr,.03); box((.2,.2,.2),(0,0,.55),mat('flgl',(1,.30,.12),16),flr,.05); lgt=prop('lighter',empty('lighter')); box((.3,.2,.5),(0,0,0),STL,lgt,.04); box((.12,.05,.3),(0,0,.42),mat('lflame2',(1,.24,.015)),lgt,0,taper=.1)
for q_,sx in(('gateL',-1),('gateR',1)):
    g=prop(q_,empty(q_)); [box((.35,.35,9),(sx*(.4+i*1.1),0,4.5),GOLD if i%2 else PLAT,g,.04) for i in range(6)]; [box((6.4,.4,.5),(sx*3.1,0,z),GOLD,g,.05) for z in(.8,4.6,8.6)]; disc(1.1,(sx*3.1,-.3,6.5),GLOWG,g,r0=.9,seg=6)
pic=prop('picnic',empty('picnic')); box((6,2.6,.25),(0,0,3.0),WD2,pic,.05); [box((6,1.0,.22),(0,y,1.7),WD2,pic,.05) for y in(-2.3,2.3)]; [box((.3,5,.3),(x,0,1.55),WD,pic,.03) for x in(-2.3,2.3)]; [box((.3,.3,3.1),(x,y,1.5),WD,pic,.03,(R(y*14),0,0)) for x in(-2.3,2.3) for y in(-1,1)]
bf=prop('bfly',empty('bfly')); box((.07,.4,.07),(0,0,0),BKK,bf,.01); bfw=[]
for sx in(-1,1): e=empty('bfw',(0,0,0),bf); bfw.append(e); [disc(r_,(sx*x,y,0),m_,e,seg=12,rot=(0,0,0),sz=.8) for r_,x,y,m_ in((.30,.30,-.10,mat('bfa',(.15,.55,1),1.5)),(.20,.24,.20,mat('bfb',(.75,.35,1),1.5)))]
def butterfly(loc,t,s=1.3): show('bfly',loc,(20,0,40*math.sin(t*1.3)),s); [setattr(e.rotation_euler,'y',R(sx*-55*math.sin(t*22))) for e,sx in zip(bfw,(-1,1))]
rays=prop('rays',empty('rays')); ray_=[]
for i in range(26): e=empty('ray%d'%i,(0,0,0),rays); l=rq.uniform(16,34); w=rq.uniform(.3,1.1); box((w,.12,l),(0,rq.uniform(-.6,.6),l/2+.6),[mat('rayS',(.80,.90,1),7),mat('rayG',(1,.68,.20),7),mat('rayV',(.45,.12,1),7)][i%3],e,0,taper=3.2); e.rotation_euler=(0,R(i*13.85),0); ray_.append(e)
def raysat(loc,u,t,s=1): show('rays',loc,(0,0,0),(1,1,1)); [(setattr(e,'scale',(s*(.55+.45*math.sin(t*19+i*3)),1,max(.001,s*ss(u*3-(i%5)*.12)*(.85+.15*math.sin(t*23+i))))),setattr(e.rotation_euler,'y',R(i*13.85+t*22))) for i,e in enumerate(ray_)]
spk={}
for n_,c_ in(('sspark',(.75,.88,1)),('gspark',(1,.66,.18))): g=prop(n_,empty(n_)); ico(n_+'i',mat(n_+'m',tuple(.3+.7*q for q in c_),6),g,.3); [box((.10,.10,2.4),(0,0,0),mat(n_+'r',c_,4),g,0,(0,R(a),0)) for a in(0,45,90,135)]
tt_=text('THE END',2.2,(0,0,0),mat('endm',(1,.50,.06),1.5),prop('theend',empty('theend')),font=IMPACT,ext=.12)
B_['glass']=Bits(80,mat('glassbit',(.70,.88,1),.5,rough=.05),(.5,.04,.6),41); B_['juice']=Bits(26,mat('ojuice',(1,.42,.02),.5),(.10,.10,.12),42); B_['goo']=Bits(60,LQ,(.34,.34,.34),43); B_['vio']=Bits(90,mat('viob',(.45,.12,1),5),(.09,.09,.12),44); B_['fsarm']=Bits(80,OBM2,(1.3,.9,1.5),45); B_['leaf']=Bits(30,mat('leafb',(.80,.45,.10)),(.22,.03,.18),46)
skip|={q[0].name for n_ in('glass','juice','goo','vio','fsarm','leaf') for q in B_[n_].o}
skip|={oc.name,stf.name}

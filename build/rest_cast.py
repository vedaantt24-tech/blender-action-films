"""Cast and places for the rest of 'I Was Born With a Broken Shadow'. Runs in story.py after golden_cast.py, before merging."""
VIO=mat('vblade',(.27,.05,1),1.6); VIO2=mat('vtrim',(.30,.07,1),1.4); GLD=mat('sunw',(1,.52,.07),2.2); MARB=mat('marb',(.74,.75,.80),.04,rough=.16); MARB2=mat('marb2',(.56,.58,.66),.03,rough=.2); LBAR=mat('lbar',(.40,.66,1),1.3)
# ----- Mercer: torn black coat, two violet blades circling his shoulders
mercer=Kid('mercer',(.022,.018,.035),(.27,.05,1),(.70,.50,.40),(.05,.045,.06),'spiky',81,inner=(.05,.03,.09),angry=True); MC=mat('mercercoat',(.022,.018,.035)); rm_=random.Random(4)
box((1.9,.5,.95),(0,.42,2.2),MC,mercer.body,.12); [box((.5,.16,1.1),(x*.72,-.46,2.0),MC,mercer.body,.05,(0,R(x*16),0)) for x in(-1,1)]
for e,x in((mercer.legR,-1),(mercer.legL,1)):                          # ragged strips of coat
    for k in range(4): h=rm_.uniform(1.0,1.75); box((.26,.09,h),(-.36+.24*k,.60,-h/2-.1),MC,e,0,(R(180+rm_.uniform(4,14)),R(rm_.uniform(-6,6)),0),taper=.25)
    for k in range(3): h=rm_.uniform(.9,1.5); box((.09,.3,h),(x*.56,-.30+.33*k,-h/2-.1),MC,e,0,(R(180),R(x*6),0),taper=.25)
box((.05,.05,.52),(.30,-.62,.62),mat('scar',(.45,.18,.14)),mercer.head,0,(0,R(14),0))
mbl=[]
for i in range(2):
    g=prop('mblade%d'%i,empty('mblade%d'%i)); bm=bmesh.new(); P_=[(0,0,-.22),(0,0,.22),(0,-2.7,.40),(0,-3.6,.95),(0,-2.7,-.10)]; a_=[bm.verts.new((-.05,p[1],p[2])) for p in P_]; b_=[bm.verts.new((.05,p[1],p[2])) for p in P_]; bm.faces.new(a_); bm.faces.new(b_[::-1]); [bm.faces.new((a_[k],a_[(k+1)%5],b_[(k+1)%5],b_[k])) for k in range(5)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); mesh(bm,VIO,'mb',g); box((.18,.8,.18),(0,.4,0),mat('black',(.004,.004,.006)),g,.03); box((.3,.14,.7),(0,.02,0),VIO2,g,.02); mbl.append(g)
def blades_at(loc,t,r=2.3,sp=2.2):
    for i in range(2): a=t*sp+math.pi*i; show('mblade%d'%i,(loc[0]+math.cos(a)*r,loc[1]+math.sin(a)*r*.55,loc[2]+.25*math.sin(t*2+i)),(R(0),0,math.degrees(a)+90+14*math.sin(t*3)))
# ----- Syndicate fighters: hooded, violet slit
def fighter(i):
    n='syn%d'%i; c=Kid(n,(.05,.035,.09),(.27,.05,1),(.03,.02,.05),(.02,.02,.03),'curly',90+i,inner=(.03,.025,.05),simple=True); H=mat('synhood',(.045,.03,.08),rough=.85)
    for o in list(c.head.children_recursive):
        if o.type=='MESH': o.data=D.meshes.new('none'); o.modifiers.clear()
    box((1.42,1.36,1.5),(0,.12,.68),H,c.head,.22); box((1.0,.1,.9),(0,-.60,.60),mat('black',(.004,.004,.006)),c.head,.06); box((.72,.05,.10),(0,-.67,.72),VIO,c.head,0); box((.5,.5,.5),(0,.5,1.4),H,c.head,.1,(R(40),0,0),taper=.3)
    g=empty(n+'dag',(0,-.1,-1.62),c.armR); box((.12,1.9,.34),(0,-1.0,0),VIO,g,0,taper=.4); return c
syn=[fighter(i) for i in range(3)]; PEOPLE+=[mercer,*syn]
# ----- Claire's Sun Wall
sw=prop('sunwall',empty('sunwall')); hexs=[]; sm=D.materials.new('sunsheet'); sm.use_nodes=True; sm.surface_render_method='BLENDED'; q_=sm.node_tree; q_.nodes.clear(); e_=q_.nodes.new('ShaderNodeEmission'); e_.inputs[0].default_value=(1,.55,.10,1); t_=q_.nodes.new('ShaderNodeBsdfTransparent'); x_=q_.nodes.new('ShaderNodeMixShader'); x_.inputs[0].default_value=.16; u_=q_.nodes.new('ShaderNodeOutputMaterial'); q_.links.new(t_.outputs[0],x_.inputs[1]); q_.links.new(e_.outputs[0],x_.inputs[2]); q_.links.new(x_.outputs[0],u_.inputs[0])
for i in range(-4,5):
    for j in range(7):
        x=i*1.62; z=.9+j*1.87+(.935 if i%2 else 0); rr=math.hypot(x/6.6,(z-4.5)/6.6)
        if rr>1.02: continue
        e=empty('hx%d_%d'%(i,j),(x,.055*x*x,z),sw); e.rotation_euler=(0,0,R(6.3*x)); disc(1.03,(0,0,0),GLD,e,r0=.93,seg=6,rot=(R(90),0,0)); disc(.93,(0,.01,0),sm,e,seg=6,rot=(R(90),0,0)); hexs.append((e,rr))
# ----- abandoned train depot
dp=newset('depot'); CO_=brickmat('dfl',(.16,.16,.19),(.19,.185,.21),(.09,.09,.11),5,5,.04,off=0,rough=.55); MT=brickmat('dwall',(.15,.19,.23),(.12,.155,.19),(.055,.07,.09),.55,9,.06,off=0,rough=.5); RST=mat('rust',(.33,.12,.045),rough=.85)
box((34,40,1),(0,4,-.5),CO_,dp,0); box((34,.6,15),(0,18,7.5),MT,dp,0); [box((.6,40,15),(x,4,7.5),MT,dp,0) for x in(-14,14)]
for y in range(-8,19,5): box((29,.35,.5),(0,y,14.6),DK,dp,0); [box((.3,.3,3.4),(x,y,13.3),DK,dp,0,(0,R(x*4.5),0)) for x in(-8,8)]
SKY_=mat('skyl',(.10,.16,.50),1.1); [box((5.6,3.6,.1),(0,y+2.5,14.9),SKY_,dp,0) for y in range(-8,17,5)]
for x in(-1.2,1.2): box((.18,34,.2),(x+6.5,4,.12),STL,dp,0)
for y in range(-12,20,2): box((3.6,.5,.12),(6.5,y,.05),WD2,dp,0)
box((4.6,13,5.4),(7.6,10.5,3.9),mat('train',(.24,.055,.05),rough=.6),dp,.2); box((4.7,13.1,.5),(7.6,10.5,4.0),mat('trainb',(.60,.48,.30),rough=.7),dp,.02); [box((.1,1.7,1.5),(5.26,y,5.4),mat('twin',(.9,.55,.2),.9),dp,0) for y in(6,8.6,11.2,13.8)]; box((3.2,.1,1.7),(7.6,3.96,5.3),mat('twin',(.9,.55,.2)),dp,0); [box((.3,.2,.3),(7.6+x,3.9,2.4),mat('lampw',(1,.85,.55),5),dp,.05) for x in(-1.6,1.6)]
CRT=mat('crate',(.33,.20,.09),rough=.8)
for x,y,z,s_,r in((-6.8,10,1.2,2.4,8),(-9.4,9.5,1.2,2.4,-6),(-8,10,3.5,2.1,22),(-9.8,3.5,1.1,2.2,15)): box((s_,s_,s_),(x,y,z),CRT,dp,.05,(0,0,R(r))); box((s_*1.04,s_*1.04,.2),(x,y,z+s_*.4),WD2,dp,0,(0,0,R(r))); box((s_*1.04,s_*1.04,.2),(x,y,z-s_*.4),WD2,dp,0,(0,0,R(r)))
crt=prop('crate',empty('crate')); box((3.4,2.4,1.9),(0,0,.95),CRT,crt,.05); [box((3.5,2.5,.22),(0,0,z),WD2,crt,0) for z in(.2,1.7)]
lan=prop('lantern',empty('lantern')); box((.5,.5,.12),(0,0,.06),DK,lan,.02); box((.36,.36,.6),(0,0,.42),mat('lang',(1,.55,.14),5),lan,.05); box((.5,.5,.12),(0,0,.78),DK,lan,.02)
bkp=prop('bigbook',empty('bigbook')); box((6.2,.08,4.2),(0,.06,0),mat('nbcov',(.10,.05,.03)),bkp,0); [box((3.0,.06,4.0),(x*1.52,0,0),mat('paper',(.9,.86,.74)),bkp,0,(0,0,R(x*3))) for x in(-1,1)]
disc(.72,(-2.2,-.10,.7),mat('psun',(1,.50,.06),1.0),bkp,rot=(R(90),0,0)); [box((.08,.02,.42),(-2.2+1.05*math.cos(a),-.10,.7+1.05*math.sin(a)),mat('psun',(1,.5,.06)),bkp,0,(0,R(90)-a,0)) for a in [i*.785 for i in range(8)]]; disc(.74,(2.2,-.10,.7),SKT,bkp,rot=(R(90),0,0)); disc(.86,(2.2,-.09,.7),mat('ecl',(.27,.05,1),1.4),bkp,r0=.75,rot=(R(90),0,0))
for sz,lc in(((.8,.02,1.1),(0,-.12,-.35)),((.46,.02,.46),(0,-.12,.48)),((.24,.02,1.0),(-.55,-.12,-.4)),((.24,.02,1.0),(.55,-.12,-.4)),((.33,.02,.9),(-.2,-.12,-1.3)),((.33,.02,.9),(.2,-.12,-1.3))): box(sz,lc,SKT,bkp,0)
[box((.16,.02,.42),(x*.2,-.13,.98),mat('psil',(.55,.58,.68),.5),bkp,0,(0,R(x*12),0),taper=.08) for x in(-1,0,1)]
# ----- the Sky Vault, above the clouds
sv=newset('vault'); disc(19,(0,6,0),mat('marbf',(.66,.68,.75),.03,rough=.13),sv,seg=48,rot=(0,0,0)); [disc(q,(0,6,.015),GOLD,sv,r0=q-.16,seg=64,rot=(0,0,0)) for q in(4.2,9,14)]; [box((.10,4.6,.02),(math.cos(a)*q,6+math.sin(a)*q,.012),mat('seam',(.44,.46,.55)),sv,0,(0,0,a+R(90))) for k in range(24) for a in [k*.2618] for q in((6.6,11.5,16.4) if k%2==0 else (11.5,16.4))]; tube([(math.cos(a)*19,6+math.sin(a)*19,0) for a in [k*.1309 for k in range(48)]],.28,GOLD,sv,8,True)
CLD=mat('cloud',(.88,.90,1),.10,rough=1); rc_=random.Random(12); bm=bmesh.new()
for i in range(120):
    a=i*2.39996; q=rc_.uniform(21,62); s_=rc_.uniform(3,7.5); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=s_,matrix=__import__('mathutils').Matrix.Translation((math.cos(a)*q,6+math.sin(a)*q,-4.5-rc_.uniform(0,4)+q*.03)))
[setattr(f,'smooth',True) for f in bm.faces]; mesh(bm,CLD,'clouds',sv,smooth=True)
for i in range(12):
    a=R(i*30+15)
    if math.sin(a)<-.4: continue
    x,y=math.cos(a)*15.5,6+math.sin(a)*15.5; box((1.7,1.7,15),(x,y,7.5),MARB,sv,.3,(0,0,a)); [box((2.2,2.2,.6),(x,y,z),GOLD,sv,.08,(0,0,a)) for z in(.3,14.7)]; box((.16,1.72,9),(x-math.cos(a)*.86,y-math.sin(a)*.86,7.5),LBAR,sv,0,(0,0,a)) if i%2 else None
for k in range(3): tube([(math.cos(a)*(8-1.7*k),24,12+math.sin(a)*(8-1.7*k)) for a in [j*.1309 for j in range(48)]],.34-.08*k,(GOLD,MARB,LBAR)[k],sv,8,True)
cg=[]
for i in range(2):
    g=prop('cage%d'%i,empty('cage%d'%i)); [box((.12,.12,7.4),(math.cos(a)*2.35,math.sin(a)*2.35,3.7),LBAR,g,0) for a in [k*2*math.pi/12+.2618 for k in range(12)]]; [disc(2.6,(0,0,z),GOLD,g,r0=2.1,seg=36,rot=(0,0,0)) for z in(.06,7.4)]; [tube([(math.cos(a)*2.36,math.sin(a)*2.36,z) for a in [k*.2618 for k in range(24)]],.10,GOLD,g,6,True) for z in(.12,3.7,7.4)]; cg.append(g)
spr=prop('dspear',empty('dspear')); box((.16,4.6,.16),(0,1.4,0),VIO,spr,0); box((.55,1.8,.16),(0,-1.6,0),VIO,spr,0,(R(0),0,0)); box((.9,.3,.2),(0,-.6,0),VIO2,spr,0)
piz=prop('pizza',empty('pizza')); disc(1.25,(0,0,.06),mat('crust',(.62,.32,.10),rough=.8),piz,seg=32,rot=(0,0,0)); disc(1.08,(0,0,.09),mat('cheese',(1,.62,.16),.2),piz,seg=32,rot=(0,0,0)); [disc(.17,(math.cos(a)*q,math.sin(a)*q,.12),mat('pep',(.62,.06,.03)),piz,seg=14,rot=(0,0,0)) for a,q in((.3,.7),(1.4,.75),(2.5,.68),(3.7,.72),(4.9,.7),(5.7,.3),(2.0,.25))]

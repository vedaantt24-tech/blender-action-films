"""New cast and places for 'The Golden Crown Woke Up'. Runs inside story.py, before the meshes are merged."""
GOLD=mat('gcrown',(1,.62,.14),.75,rough=.2,metal=.75); GLOWG=mat('gglow',(1,.66,.16),7); PLAT=mat('plat',(.88,.92,1),1.5,rough=.15,metal=.6); PORC=mat('porc',(.90,.89,.86),.10,rough=.12); ROBE=mat('robe',(.80,.81,.86),.05,rough=.6)
def half_crown(name,parent,z,rng,M,crack):
    g=empty(name,(0,.05,z),parent)
    for i in rng:
        a=2*math.pi*i/20; box((.225,.08,.26),(math.cos(a)*.66,math.sin(a)*.66,0),M,g,.015,(0,0,a+R(90)))
        if i%4==2: box((.26,.08,.62),(math.cos(a)*.66,math.sin(a)*.66,.40),M,g,.01,(0,0,a+R(90)),taper=.05)
    for i in (min(rng)-.5,max(rng)+.5): a=2*math.pi*i/20; box((.07,.10,.36),(math.cos(a)*.66,math.sin(a)*.66,.02),crack,g,0,(0,R(20),a+R(90)))
    return g
SILV=mat('silver',(.78,.82,.92)); CG=mat('crackglow',(.55,.35,1))
def ghost(c,col,edge,k=.55,e=2.2,base=(.10,.05,.01)):
    """Turn a whole character into a glowing shadow: soft body, bright rim, white eyes."""
    m=mat(c.root.name+'gh',col,k,rough=1); nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Specular IOR Level'].default_value=0
    f=nt.nodes.new('ShaderNodeLayerWeight'); f.inputs[0].default_value=.35; q=nt.nodes.new('ShaderNodeMapRange'); q.inputs['To Min'].default_value=k; q.inputs['To Max'].default_value=e; nt.links.new(f.outputs['Facing'],q.inputs['Value']); nt.links.new(q.outputs[0],b.inputs['Emission Strength'])
    x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*col,1); x.inputs[7].default_value=(*edge,1); nt.links.new(f.outputs['Facing'],x.inputs['Factor']); nt.links.new(x.outputs[2],b.inputs['Emission Color'])
    eyes={o for e_ in c.eyes for o in e_.children_recursive}; b.inputs['Base Color'].default_value=(*base,1); W_=mat('gheye',(1,1,1),4)
    for o in c.root.children_recursive:
        if o.type in('MESH','FONT') and o.data.materials:
            for i in range(len(o.data.materials)): o.data.materials[i]=W_ if o in eyes else m
def hood(c,M): box((1.5,.62,.62),(0,.62,2.02),M,c.body,.2); [box((.07,.07,.62),(x*.2,-.56,1.62),mat('cord',(.95,.93,.88)),c.body,.02) for x in(-1,1)]
def cuffs(c): return [tube([(math.cos(a)*.62,math.sin(a)*.62,-1.36) for a in [i*.3142 for i in range(20)]],.09,GOLD,e,8,True) for e in(c.armR,c.armL)]
# ----- people
rina=Kid('rina',(.74,.72,.66),(1,.66,.16),(.84,.60,.44),(.035,.018,.012),'long',61,inner=(.09,.09,.12)); hood(rina,mat('rinacoat',(.74,.72,.66)))
rsh=Kid('rsh',(1,.8,.4),(1,.9,.6),(1,.8,.4),(1,.8,.4),'long',61); hood(rsh,mat('rshcoat',(1,.8,.4))); ghost(rsh,(1,.56,.13),(1,.90,.62),.72,2.3); rcr=half_crown('rcr',rsh.head,1.95,range(0,10),GOLD,GLOWG)
elena=Kid('elena',(.30,.32,.37),(.55,.62,.75),(.80,.56,.42),(.24,.075,.03),'long',41,inner=(.13,.13,.16)); elena.cuf=[q for l in cuffs(elena) for q in (l if isinstance(l,list) else [l])]
vale=Kid('vale',(.80,.82,.88),(1,.78,.28),(.62,.40,.28),(.86,.86,.90),'bob',63,inner=(.14,.17,.27),angry=True)
for e,x in((vale.armR,-1),(vale.armL,1)): box((1.2,1.24,.5),(x*.06,0,.08),mat('valearm',(.80,.84,.94),.12,rough=.22,metal=.7),e,.14); box((1.24,1.28,.09),(x*.06,0,-.16),GOLD,e,.02)
box((.9,.07,.9),(0,-.55,1.35),mat('valearm',(.80,.84,.94)),vale.body,.05,(0,R(45),0)); box((.45,.08,.45),(0,-.58,1.35),GLOWG,vale.body,.02,(0,R(45),0))
def council(i):
    n='hc%d'%i; c=Kid(n,(.80,.81,.86),(.88,.92,1),(.9,.89,.86),(.9,.9,.92),'curly',70+i,inner=(.60,.61,.67),simple=True)
    for o in [*c.head.children_recursive,*c.legR.children_recursive,*c.legL.children_recursive]:      # no face, hair or legs: empty meshes stay hidden whatever show() does
        if o.type=='MESH': o.data=D.meshes.new('none'); o.modifiers.clear()
    c.masked=True; box((1.34,1.3,1.56),(0,.16,.70),ROBE,c.head,.24); box((1.0,.1,1.1),(0,-.52,.62),mat('voidf',(.012,.010,.018),rough=.9),c.head,.05); c.mask=empty(n+'mask',(0,0,0),c.head); box((1.06,.22,1.24),(0,-.62,.62),PORC,c.mask,.11); [disc(q_,(x*.25,y_,.70),m_,c.head) for x in(-1,1) for q_,y_,m_ in((.17,-.585,mat('eyewhite',(.95,.95,.98))),(.05,-.60,mat('black',(.004,.004,.006))))]
    for x in(-1,1): box((.30,.05,.075),(x*.25,-.74,.72),mat('slit',(.004,.004,.006)),c.mask,.01,(0,R(-x*10),0))
    box((.05,.04,.42),(0,-.745,.30+(i==0)*.02),mat('platl',(1,.9,.6),1.6),c.mask,0); [box((.05,.04,.30),(x*.25,-.735,.48),mat('platl',(1,.9,.6),1.6),c.mask,0) for x in(-1,1)]
    h=empty(n+'halo',(0,.72,.95),c.head); tube([(math.cos(a)*1.15,0,math.sin(a)*1.15) for a in [k*.157 for k in range(40)]],.055,mat('halo',(.85,.92,1),7),h,8,True)
    for k in range(12): a=k*.5236; box((.07,.05,.40 if k%3 else .72),(math.cos(a)*1.42,0,math.sin(a)*1.42),PLAT,h,.01,(0,-a+R(90),0),taper=.2)
    box((2.5,1.7,3.6),(0,.12,-1.62),ROBE,c.body,.1,taper=.76); [box((.95,.12,3.9-.5*abs(k)),(k*.82,-.62,-1.75),mat('robe2',(.62,.64,.72),.03,rough=.6),c.body,.05,(R(-4),R(-k*5),0),taper=.7) for k in(-1,0,1)]; [tube([(x*.42,-.56,1.9),(x*.40,-.66,.1),(x*.52,-.80,-3.3)],.035,mat('platl',(1,.9,.6),1.6),c.body,4) for x in(-1,1)]; box((2.0,1.12,.26),(0,0,.14),PLAT,c.body,.04); c.halo=h; return c
hc=[council(i) for i in range(3)]
for c,m_ in((rina,'rinahair'),(elena,'elenahair'),(vale,'valehair'),(claire,'clairehair'),(maya,'mayahair'),(rsh,'rshgh')): box((1.2,1.2,.25),(0,0,1.0),mat(m_,(.1,.1,.1)),c.head,.09)      # fringe base, so no forehead shows between the locks
PEOPLE+=[rina,rsh,elena,vale,*hc]
# ----- props
tst=prop('toaster',empty('toaster')); box((1.1,.7,.8),(0,0,.4),mat('chrome',(.6,.62,.68)),tst,.16); [box((.8,.1,.06),(0,y,.8),mat('slot',(.02,.01,.01)),tst,0) for y in(-.15,.15)]; [box((.62,.08,.4),(0,y,.92),mat('toast',(.55,.27,.08)),tst,.06) for y in(-.15,.15)]; box((.12,.2,.1),(.6,0,.5),mat('black',(.004,.004,.006)),tst,.02)
fc=prop('fullcrown',empty('fullcrown')); fcs=empty('fcs',(0,0,0),fc)
for i in range(28):
    a=2*math.pi*i/28; sil=math.cos(a)<0; M=SILV if sil else GOLD; box((.52,.18,.62),(math.cos(a)*2.1,math.sin(a)*2.1,0),M,fcs,.03,(0,0,a+R(90)))
    if i%4==2: box((.56,.18,1.5),(math.cos(a)*2.1,math.sin(a)*2.1,.98),M,fcs,.02,(0,0,a+R(90)),taper=.05)
for z,m_ in((-.36,mat('halo',(.85,.92,1),7)),(.36,GLOWG)): tube([(math.cos(a)*2.14,math.sin(a)*2.14,z) for a in [k*.157 for k in range(40)]],.05,m_,fcs,8,True)
shd=prop('shard',empty('shard')); [box((.225,.08,.26),(math.cos(a)*.66-.6,math.sin(a)*.66,0),GOLD,shd,.015,(0,0,a+R(90))) for a in(-.3,0,.3)]; box((.26,.08,.62),(.06,0,.4),GOLD,shd,.01,(0,0,R(90)),taper=.05)
CH={}
def chain(n,k):
    g=prop(n,empty(n)); CH[n]=[]
    for i in range(k):
        e=empty(n+'k%d'%i,(0,0,0),g); e.rotation_mode='QUATERNION'; CH[n].append(e); tube([(math.cos(t_)*.34,math.sin(t_)*.17,0) for t_ in [j*.5236 for j in range(12)]],.055,GLOWG if i%5==2 else GOLD,e,6,True)
def chains(n,a,b,sag=.3,off=0):
    """Run the links of chain n from a to b, hanging by sag; unused links hide."""
    show(n); a,b=Vector(a),Vector(b); f=lambda x:a+(b-a)*x+Vector((0,0,-4*sag*x*(1-x))); k=min(len(CH[n]),max(1,round((b-a).length/.46)))
    for i,e in enumerate(CH[n]):
        hide(e,i>=k)
        if i<k: x=(i+.5)/k; e.location=f(x); e.rotation_quaternion=(f(x+.02)-f(x-.02)).to_track_quat('X','Z')@Quaternion((1,0,0),R(90*(i%2)+off)); e.scale=((b-a).length/k/.46,1,1)
for n_ in('chL','chR','chA','chB','chC'): chain(n_,30)
# ----- the black-glass chamber under the Vault
ch=newset('chamber'); BG_=mat('bglass',(.012,.012,.022),rough=.07); BG2=mat('bglass2',(.03,.03,.05),rough=.18); CRK=mat('ccrack',(.30,.14,1),1.7); CRG=mat('ccrackg',(1,.45,.06),1.6); rr_=random.Random(9)
disc(26,(0,6,0),BG_,ch,seg=40,rot=(0,0,0))
for i in range(22):
    a=i*2.39996; q0=rr_.uniform(1.5,8); p=[(math.cos(a)*q0,6+math.sin(a)*q0,.03)]
    for j in range(7): a+=rr_.uniform(-.35,.35); x,y,_z=p[-1]; p.append((x+math.cos(a)*rr_.uniform(1,2.4),y+math.sin(a)*rr_.uniform(1,2.4),.03))
    tube(p,.024,CRG if i%4==0 else CRK,ch,4)
def vein(x,y,a,M):
    z=rr_.uniform(.5,3); w=0; p=[]
    for j in range(9): p.append((x-math.sin(a)*w,y+math.cos(a)*w,z)); w=max(-.9,min(.9,w+rr_.uniform(-.6,.6))); z+=rr_.uniform(.6,1.7)
    tube(p,.035,M,ch,4)
for i in range(14):
    a=R(i*360/14+12)
    if math.sin(a)<-.5: continue                                   # open side for the camera
    x,y=math.cos(a)*13,6+math.sin(a)*13; box((2.3,2.3,20),(x,y,10),BG2,ch,.25,(0,0,a)); vein(x-math.cos(a)*1.18,y-math.sin(a)*1.18,a,CRK if i%3 else CRG)
for i in range(70): a=rr_.uniform(0,6.283); q=rr_.uniform(4,20); h=rr_.uniform(2,7); box((rr_.uniform(.4,1.3),rr_.uniform(.4,1.3),h),(math.cos(a)*q,8+math.sin(a)*q,21-h/2),BG2,ch,0,(R(180),0,rr_.uniform(0,3)),taper=.05)
for x in(-4.6,4.6): box((1.3,1.3,8.5),(x,8.2,4.25),BG2,ch,.1); box((1.5,1.5,.35),(x,8.2,6.4),GOLD,ch,.05)
orb=prop('orb',empty('orb')); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=2.2); om=mat('orbm',(0,0,0),1,rough=1); nt_o=om.node_tree; bo=next(n for n in nt_o.nodes if n.type=='BSDF_PRINCIPLED'); lw=nt_o.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.18; pw=nt_o.nodes.new('ShaderNodeMath'); pw.operation='MULTIPLY'; pw.inputs[1].default_value=6; nt_o.links.new(lw.outputs['Facing'],pw.inputs[0]); nt_o.links.new(pw.outputs[0],bo.inputs['Emission Strength']); bo.inputs['Emission Color'].default_value=(.42,.30,1,1); bo.inputs['Specular IOR Level'].default_value=0; mesh(bm,om,'orb',orb,smooth=True); ors=[]
for i in range(5): e=empty('or%d'%i,(0,0,0),orb); tube([(math.cos(a)*(2.6+.28*i),math.sin(a)*(2.6+.28*i),.12*math.sin(a*3)) for a in [k*.157 for k in range(28 if i%2 else 34)]],.03+.012*(i%2),CRK if i%2 else GLOWG,e,6); e.rotation_euler=(R(20+31*i),R(17*i),0); ors.append(e)
# ----- the obsidian ring in the sky
sr=prop('skyring',empty('skyring')); OB=mat('obsid',(.010,.009,.016),.0,rough=.22); RR=17
for i in range(48): a=2*math.pi*i/48; box((2.6,2.6+.5*(i%2),2.0+.5*(i%3)),(math.cos(a)*RR,math.sin(a)*RR,0),OB,sr,.15,(0,0,a+R(90)))
for z in(-1.3,1.3): tube([(math.cos(a)*(RR-1.4),math.sin(a)*(RR-1.4),z) for a in [k*.0785 for k in range(80)]],.10,GLOWG,sr,6,True)
bolts=[]
for s_ in range(4):
    e=empty('bolt%d'%s_,(0,0,0),sr)
    for j in range(9): a=j*.698+s_*.2; tube([(math.cos(a+k*.035)*(RR+rr_.uniform(-2.6,2.4)),math.sin(a+k*.035)*(RR+rr_.uniform(-2.6,2.4)),rr_.uniform(-2.0,2.0)) for k in range(8)],.07,GLOWG,e,4)
    bolts.append(e)

"""Extra places and props for the Golden Crown film (after golden_cast.py and rest_cast.py, before merging)."""
def Mx(v): return __import__('mathutils').Matrix.Translation(v)
def ico(name,m,parent,r=1,sub=2,loc=(0,0,0)): bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r); return mesh(bm,m,name,parent,loc,smooth=True)
def blend(name,col,a):
    m=D.materials.new(name); m.use_nodes=True; m.surface_render_method='BLENDED'; q=m.node_tree; q.nodes.clear(); e=q.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); t=q.nodes.new('ShaderNodeBsdfTransparent'); x=q.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=a; u=q.nodes.new('ShaderNodeOutputMaterial'); q.links.new(t.outputs[0],x.inputs[1]); q.links.new(e.outputs[0],x.inputs[2]); q.links.new(x.outputs[0],u.inputs[0]); return m
# everyone's shadow, black with a violet edge
BLKS=dict(k=0,e=1.0,base=(.001,.001,.002))
tsh=Kid('tsh',(0,0,0),(0,0,0),(0,0,0),(0,0,0),'curly',6,simple=True); msh=Kid('msh',(0,0,0),(0,0,0),(0,0,0),(0,0,0),'bob',7,simple=True); ksh=Kid('ksh',(0,0,0),(0,0,0),(0,0,0),(0,0,0),'spiky',8,simple=True); clsh=Kid('clsh',(0,0,0),(0,0,0),(0,0,0),(0,0,0),'long',5,simple=True)
[ghost(c,(.05,.02,.2),(.27,.10,1),**BLKS) for c in(tsh,msh,ksh,clsh)]; esh=Kid('esh',(0,0,0),(0,0,0),(0,0,0),(0,0,0),'long',41,simple=True); ghost(esh,(.10,.22,.6),(.55,.80,1),.35,1.5,(.02,.03,.06)); PEOPLE+=[tsh,msh,ksh,clsh,esh]
# bedroom: open window, desk, bed
bd=newset('bed'); BW=mat('bwall',(.20,.24,.40),rough=.9); box((22,20,1),(0,0,-.5),brickmat('bfl',(.36,.22,.14),(.41,.25,.16),(.22,.13,.08),6,1.1,.04),bd,0)
for sz,lc in(((9.6,.6,13),(-6.0,8,6.5)),((6.2,.6,13),(8.1,8,6.5)),((6.4,.6,2.2),(1.9,8,1.1)),((6.4,.6,4.4),(1.9,8,10.8))): box(sz,lc,BW,bd,0)
[box((.6,20,13),(x,0,6.5),BW,bd,0) for x in(-10.5,10.5)]; [box((.35,.9,6.6),(x,7.8,5.4),WH,bd,.03) for x in(-1.25,5.05)]; [box((6.6,1.0,.35),(1.9,7.8,z),WH,bd,.03) for z in(2.2,8.6)]
box((.5,.2,7.2),(-1.9,7.4,5.2),mat('curt',(.55,.10,.14),rough=.9),bd,.05); box((.5,.2,7.2),(5.7,7.4,5.2),mat('curt',(.55,.10,.14)),bd,.05); disc(3.2,(9,30,17),mat('moon',(.85,.9,1),1.6),bd,seg=36)
box((5.4,2.6,.25),(-5.6,6.2,3.0),WD2,bd,.05); [box((.3,.3,3),(x,y,1.5),WD,bd,.02) for x in(-8,-3.2) for y in(5.2,7.2)]; box((.6,.6,.12),(-7.4,6.6,3.2),DK,bd,.03); tube([(-7.4,6.6,3.2),(-7.6,6.6,4.4),(-7.0,6.4,5.0)],.06,DK,bd); box((.7,.7,.35),(-6.8,6.3,4.95),mat('lampg',(1,.62,.22),4),bd,.08,taper=.6)
box((4.4,8,1.2),(7.0,2.6,1.0),mat('bedb',(.13,.20,.42),rough=.9),bd,.2); box((4.5,5.4,.5),(7.0,1.4,1.75),mat('blank',(.60,.12,.10),rough=.95),bd,.18); box((3.2,1.5,.6),(7.0,5.6,1.9),mat('pill',(.85,.86,.92),rough=.9),bd,.22); box((4.6,.3,3.6),(7.0,6.8,1.8),WD2,bd,.06); box((2.2,.06,2.9),(-5.6,7.66,7.4),mat('post1',(.2,.5,.9)),bd,.02); text('Z',1.6,(-5.6,7.6,7.4),mat('gglow',(1,.66,.16)),bd,font=IMPACT)
shb=prop('shoebox',empty('shoebox')); SB=mat('sbox',(.62,.34,.14),rough=.85)
for sz,lc in(((2.2,1.5,.08),(0,0,.04)),((2.2,.08,1.0),(0,-.71,.5)),((2.2,.08,1.0),(0,.71,.5)),((.08,1.5,1.0),(-1.06,0,.5)),((.08,1.5,1.0),(1.06,0,.5))): box(sz,lc,SB,shb,.01)
box((1.0,.02,.5),(0,-.76,.5),mat('paper',(.9,.86,.74)),shb,0); lid=prop('boxlid',empty('boxlid')); box((2.32,1.62,.3),(0,0,.1),mat('sboxl',(.50,.08,.07),rough=.8),lid,.02)
# elevator platform and shaft
lf=prop('lift',empty('lift')); disc(4.4,(0,0,0),mat('liftf',(.10,.10,.14),rough=.35),lf,seg=48,rot=(0,0,0)); disc(4.4,(0,0,.02),GOLD,lf,r0=4.05,seg=48,rot=(0,0,0)); disc(3.0,(0,0,.02),mat('halo',(.85,.92,1),7),lf,r0=2.94,seg=48,rot=(0,0,0)); box((7.6,7.6,.8),(0,0,-.45),mat('black',(.004,.004,.006)),lf,.3)
arc=[(math.cos(a)*4.2,math.sin(a)*4.2) for a in [R(-20+i*220/22) for i in range(23)]]
for z in(1.5,2.9): tube([(x,y,z) for x,y in arc],.09,GOLD,lf,6)
[box((.16,.16,2.9),(x,y,1.45),STL,lf,0) for x,y in arc[::3]]; [tube([(x,y,0),(x*.9,y*.9,40)],.07,STL,lf,5) for x,y in((-3.4,2.6),(3.4,2.6))]
sh_=newset('shaft'); srs=[]
for i in range(9):
    e=empty('sr%d'%i,(0,0,0),sh_); [box((3.0,1.2,4.6),(math.cos(a)*8.6,math.sin(a)*8.6,0),BG2,e,.1,(0,0,a+R(90))) for a in [k*R(24) for k in range(15)] if not -.99<math.sin(a)<-.72]; disc(8.0,(0,0,2.6),(mat('halo',(.85,.92,1),7) if i%3 else GLOWG),e,r0=7.86,seg=48,rot=(0,0,0)); srs.append(e)
def shaft(t,sp): [setattr(e.location,'z',(i*5.4+t*sp)%48.6-20) for i,e in enumerate(srs)]
# sky things
st=prop('stars',empty('stars')); rs_=random.Random(21); SM=mat('star',(.85,.92,1),6)
for i in range(230): a=rs_.uniform(0,3.1416); e_=rs_.uniform(.08,1.45); q=rs_.uniform(.10,.34); p=Vector((math.cos(a)*math.cos(e_),math.sin(a)*math.cos(e_),math.sin(e_)))*95; box((q,q,q),tuple(p),SM,st,0,(R(45),R(45),0))
bmk=prop('slice',empty('slice')); box((190,1.0,1.0),(0,0,0),mat('beamw',(1,1,1),14),bmk,0); box((190,.4,5),(0,.6,0),blend('beamh',(.8,.9,1),.35),bmk,0)
brd=[]
for i in range(6):
    g=prop('bird%d'%i,empty('bird%d'%i)); BM_=mat('birdm',(.06,.07,.12)); box((.35,.8,.35),(0,0,0),BM_,g,.08); box((.12,.3,.1),(0,-.5,.05),mat('beak',(1,.6,.1)),g,.01); w_=[]
    for x in(-1,1): e=empty('bw',(x*.15,0,.1),g); box((.95,.45,.06),(x*.5,0,0),BM_,e,.02); w_.append(e)
    brd.append(w_)
wav=[]
for i in range(5): g=prop('wave%d'%i,empty('wave%d'%i)); disc(1,(0,0,0),mat('wavem',(.55,.75,1),2.2),g,r0=.965,seg=64); wav.append(g)
# chamber fight
spw=[]
for i in range(7): g=prop('wspear%d'%i,empty('wspear%d'%i)); box((.26,.26,8),(0,0,5.4),mat('armor',(.72,.76,.86)),g,.02); box((.62,.2,2.6),(0,0,1.0),mat('visor',(.8,.95,1),10),g,0,(R(180),0,0),taper=.1); spw.append(g)
fw=prop('firewave',empty('firewave')); FM=mat('lflame',(1,.07,.004),1.05); FM2=mat('lflame2',(1,.24,.015),1.25)
for i in range(7): flames(fw,((i-3)*1.35,0,.3),16,.6,2.4-.22*abs(i-3),FM if i%2 else FM2,40+i,.5,1.4)
puf=[]; rp_=random.Random(5)
for i in range(16): o=ico('puff%d'%i,mat('smoke%d'%(i%3),[(.42,.40,.50),(.55,.52,.62),(.32,.30,.42)][i%3],.06,rough=1),None); puf.append((o,Vector((rp_.gauss(0,1),rp_.gauss(0,.7),rp_.uniform(.1,1.5))),rp_.uniform(.6,1.3)))
def smoke(u,loc,s=1):
    for o,v,q in puf:
        hrset(o,not 0<=u<3)
        if u>=0: o.location=Vector(loc)+v*s*2.6*(1-math.exp(-u*3)); z=s*q*(1.5*(1-math.exp(-u*6)))*max(0,1-u/3)+.001; o.scale=(z,z,z*.85)
mh=[]
for i in range(3):
    for x in(-1,1):
        g=prop('mh%d%d'%(i,x>0),empty('mh%d%d'%(i,x>0))); box((.52,.22,1.24),(x*.27,0,0),PORC,g,.05); box((.30,.05,.075),(x*.25,-.12,.10),mat('slit',(.004,.004,.006)),g,.01,(0,R(-x*10),0)); box((.05,.04,.30),(x*.25,-.12,-.14),mat('platl',(1,.9,.6),1.6),g,0)
shk=prop('shock',empty('shock'))
for r_1,m_ in((1,blend('shk1',(1,.80,.38),.55)),(1.5,blend('shk2',(.70,.82,1),.25)),(.55,mat('beamw',(1,1,1),14))): bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=40,radius1=r_1,radius2=r_1,depth=60,cap_ends=False); mesh(bm,m_,'shk',shk,(0,0,30))
# hand props
crd=prop('card',empty('card')); box((1.0,.07,.64),(0,0,0),mat('cardw',(.86,.88,.94),.15,rough=.25),crd,.04); box((1.02,.08,.12),(0,0,.14),GLOWG,crd,0); box((.2,.08,.18),(-.3,0,-.12),GOLD,crd,0)
bpk=prop('backpack',empty('backpack')); BPM=mat('bpk',(.10,.42,.36),rough=.8); box((1.7,1.0,2.0),(0,0,1.0),BPM,bpk,.22); box((1.3,.35,.9),(0,-.6,.6),mat('bpk2',(.07,.30,.26),rough=.8),bpk,.12); box((1.72,.5,.14),(0,-.3,1.95),mat('buckle',(.5,.5,.55)),bpk,.02)
bag2=prop('chips2',chips(None,(0,0,0))); bag3=prop('chips3',chips(None,(0,0,0)))
bac=prop('bacon',empty('bacon')); [box((.34,.5,.07),(0,-.75+i*.5,.05*(-1)**i),mat('bac%d'%(i%2),[(.55,.10,.05),(.85,.45,.30)][i%2],.05),bac,.02,(R(16*(-1)**i),0,0)) for i in range(4)]
spt=prop('spatula',empty('spatula')); box((.12,1.7,.12),(0,-.5,0),DK,spt,.02); box((.75,.9,.06),(0,-1.75,0),STL,spt,.02)
pcs=prop('pancakes',empty('pancakes')); disc(1.05,(0,0,.03),WH,pcs,seg=30,rot=(0,0,0)); [box((1.35,1.35,.17),(.04*(-1)**i,.03*i,.14+.18*i),mat('pcake',(.72,.42,.15),.03,rough=.7),pcs,.4) for i in range(4)]; box((.32,.32,.12),(.03,0,.88),mat('butter',(1,.85,.35),.2),pcs,.03)
plt=prop('plate',empty('plate')); disc(.95,(0,0,.03),WH,plt,seg=30,rot=(0,0,0)); disc(.68,(0,0,.05),mat('plate2',(.70,.74,.82)),plt,seg=30,rot=(0,0,0))
nb4=prop('book4',notebook('nb4',(.05,.42,.38))); nb5=prop('book5',notebook('nb5',(.55,.16,.55))); text('5',1.1,(0,0,.15),mat('gglow',(1,.66,.16)),nb5,rot=(0,0,0),font=IMPACT); pgs=[]
for i in range(8): e=empty('pg%d'%i,(-.62,0,.12),nb4); box((1.2,1.6,.012),(.6,0,0),mat('paper',(.9,.86,.74)),e,0); pgs.append(e)
bnd=prop('bundle',empty('bundle')); ico('bn',mat('blnk',(.72,.80,.95),.08,rough=.95),bnd,.72,3); ico('bf',mat('noahskin',(.42,.25,.16)),bnd,.36,3,(0,-.5,.22)); [box((.05,.03,.09),(x*.13,-.86,.26),mat('black',(.004,.004,.006)),bnd,.01) for x in(-1,1)]; box((.5,.3,.2),(0,-.45,.55),mat('noahhr',(.01,.01,.012)),bnd,.08)
hgold=prop('hgold',empty('hgold')); half_crown('hg',hgold,0,range(0,10),GOLD,GLOWG); hsilv=prop('hsilv',empty('hsilv')); half_crown('hs',hsilv,0,range(10,20),SILV,CG)
vlid=prop('vlid',empty('vlid')); disc(9,(0,0,0),BG2,vlid,seg=48,rot=(0,0,0)); [disc(q,(0,0,-.03),m_,vlid,r0=q-.25,seg=48,rot=(0,0,0)) for q,m_ in((8.9,GLOWG),(6,GOLD),(3,GLOWG))]; box((18,18,1.2),(0,0,.7),mat('obsid',(.010,.009,.016)),vlid,4)
B_['gold']=Bits(90,mat('goldb',(1,.60,.12),4),(.10,.10,.10),31); B_['dust']=Bits(46,mat('goldb',(1,.60,.12),4),(.05,.05,.05),36); B_['tear']=Bits(12,mat('tearm',(.30,.62,1),.7,rough=.1),(.09,.09,.15),37); B_['silver']=Bits(70,mat('silvb',(.70,.85,1),4),(.10,.10,.10),32); B_['shardb']=Bits(60,mat('gshard',(.10,.09,.20),.12,rough=.08),(.5,.08,.6),33); B_['link']=Bits(46,GOLD,(.30,.12,.22),34); B_['obs']=Bits(60,OB,(1.8,1.5,1.4),35)
skip|={q[0].name for n_ in('gold','silver','dust','tear','shardb','link','obs') for q in B_[n_].o}|{o.name for o,_a,_b in puf}|{o.name for o in elena.cuf}

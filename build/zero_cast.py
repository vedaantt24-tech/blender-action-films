"""Death Timer: cast, clocks, lightning, rain and the two halves of the city. Runs after golden_cast.py + golden_props.py, before merging."""
rz=random.Random(16); CY=(.02,.62,1); GO=(1,.55,.08); RD=(1,.03,.02); WHM=mat('marbw',(.86,.86,.90),rough=.18); WHM2=mat('marbw2',(.70,.71,.78),rough=.22); GOM=mat('goldz',(1,.58,.12),.35,rough=.18,metal=.8); BKK=mat('black',(.004,.004,.006)); NEO={k:mat('neo'+k,c,3.2) for k,c in dict(c=CY,g=GO,r=RD,m=(1,.05,.55),v=(.35,.08,1),w=(.85,.92,1)).items()}
def rimmat(name,base,edge,e,lo=.02):
    m=mat(name,base,1,rough=.8); nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Emission Color'].default_value=(*edge,1); f=nt.nodes.new('ShaderNodeLayerWeight'); f.inputs[0].default_value=.3; q=nt.nodes.new('ShaderNodeMapRange'); q.inputs['To Min'].default_value=lo; q.inputs['To Max'].default_value=e; nt.links.new(f.outputs['Facing'],q.inputs['Value']); nt.links.new(q.outputs[0],b.inputs['Emission Strength']); return m
# ------------------------------------------------------------ people
lyra=Kid('lyra',(.84,.84,.88),(1,.62,.14),(.90,.66,.50),(.030,.020,.022),'long',88,inner=(.045,.045,.07),iris=(1,.60,.08))
box((1.2,1.2,.25),(0,0,1.0),mat('lyrahair',(.03,.02,.022)),lyra.head,.09)
bm=bmesh.new()
for i,(x,y) in enumerate(((-.62,-.18),(.62,-.10),(-.60,.30),(.60,.36),(-.30,.62),(.34,.62))): p=Vector((x*.92,y*.92,1.12)); lock(bm,p,p+Vector((x*.34,y*.3,-.62)),p+Vector((x*.36,y*.34+.06,-1.35 if y>-.3 else -.62)),.085)
bmesh.ops.recalc_face_normals(bm,faces=bm.faces); mesh(bm,mat('streak',(1,.60,.16),.25,rough=.35),'streaks',lyra.head,smooth=True)
for sx in(-1,1): box((.8,1.14,.16),(sx*1.42,0,1.98),GOM,lyra.body,.05); box((.09,.05,1.7),(sx*.72,-.505,1.05),GOM,lyra.body,.01)
box((1.1,.3,.42),(0,-.34,2.18),mat('lyracoat',(.84,.84,.88)),lyra.body,.08)
fath=Kid('fath',(.66,.69,.78),(.95,.97,1),(.82,.60,.46),(.62,.64,.70),'bob',92,inner=(.10,.10,.14),angry=True)
box((1.2,1.2,.25),(0,0,1.0),mat('fathhair',(.62,.64,.70)),fath.head,.09); box((.5,.12,.34),(0,-.60,.12),mat('fathhair',(.62,.64,.70)),fath.head,.05,taper=1.4); [box((.86,.14,2.4),(sx*.5,.40 if sx else 0,-1.05),mat('fathcoat',(.66,.69,.78)),fath.body,.03,(R(5),0,0)) for sx in(-1,1)]; [box((.10,.05,4.2),(sx*.62,-.51,-.1),GOM,fath.body,.01) for sx in(-1,1)]; [box((1.24,1.2,.18),(sx*1.44,0,1.96),GOM,fath.body,.05) for sx in(-1,1)]
eg=[]
for i in range(6):
    c=Kid('eg%d'%i,(.80,.81,.86),(1,.62,.14),(.8,.8,.85),(.8,.8,.85),'bob',100+i,inner=(.30,.31,.38),simple=True,angry=True)
    for o in c.head.children_recursive:
        if o.type=='MESH': o.data=D.meshes.new('none'); o.modifiers.clear()
    c.masked=True; box((1.34,1.34,1.36),(0,0,.62),WHM,c.head,.22); box((1.10,.12,.34),(0,-.66,.70),mat('visg',(1,.60,.10),2.6),c.head,.05); box((.16,1.44,.34),(0,.02,1.30),GOM,c.head,.04); [box((1.3,1.28,.34),(sx*1.46,0,1.98),GOM,c.body,.08) for sx in(-1,1)]; box((1.2,.16,.8),(0,-.50,1.25),WHM2,c.body,.06)
    c.shl=empty('egs%d'%i,(0,-.72,-1.0),c.armL); disc(1.25,(0,0,0),blend('shgl',(1,.62,.14),.30),c.shl,seg=6,sz=1.25); disc(1.25,(0,-.02,0),NEO['g'],c.shl,r0=1.16,seg=6,sz=1.25); disc(.5,(0,-.02,0),NEO['g'],c.shl,r0=.43,seg=6)
    c.bat=empty('egb%d'%i,(0,-.1,-1.7),c.armR); box((.17,2.5,.17),(0,-1.1,0),NEO['g'],c.bat,.04); box((.22,.7,.22),(0,.2,0),BKK,c.bat,.03); eg.append(c)
PEOPLE+=[lyra,fath,*eg]
# ------------------------------------------------------------ wrist bands (one state each is shown, chosen in WB)
def band(e,m,r=.64,z=-1.24,w=.07): return tube([(math.cos(a)*r,math.sin(a)*r,z) for a in [i*.3142 for i in range(20)]],w,m,e,8,True)
def crackband(e):
    o=[box((1.24,1.26,.44),(0,0,-1.22),mat('zband',(.006,.007,.010),rough=.25),e,.10)]; q=random.Random(3)
    for k in range(9): a=k*.7; p=[(math.cos(a)*.66,math.sin(a)*.66,-1.42)]; [p.append((math.cos(a+q.uniform(-.25,.25))*.67,math.sin(a+q.uniform(-.25,.25))*.67,-1.42+.11*(j+1))) for j in range(4)]; o.append(tube(p,.022,NEO['c'],e,4))
    return o+[band(e,NEO['c'],.68,-1.02,.035),band(e,NEO['c'],.68,-1.44,.035)]
fl_=lambda L:[q for l in L for q in (l if isinstance(l,list) else [l])]
BANDS={'z0':[band(noah.armL,NEO['c'])],'zx':fl_(crackband(noah.armL)),'zc':[band(noah.armL,NEO['c'],.66,-1.24,.05),box((1.22,1.24,.30),(0,0,-1.22),mat('zsleek',(.02,.05,.08),rough=.15),noah.armL,.08)],
 'lg':[band(lyra.armL,NEO['g']),band(lyra.armL,NEO['g'],.66,-1.05,.035)],'lr':[band(lyra.armL,NEO['r'])],'lb':[band(lyra.armL,NEO['c'])],'fg':[band(fath.armL,NEO['g'])]}
for i,c in enumerate(stu): BANDS['s%d'%i]=[band(c.armL,NEO['c'])]
WB=set(); skip|={o.name for v in BANDS.values() for o in v}
# ------------------------------------------------------------ holographic clocks with live digits
HF=D.fonts.load(FONT,check_existing=True); HO=[]
for i,(k,c_) in enumerate((('c',CY),('c',CY),('c',CY),('c',CY),('g',GO),('g',GO),('g',GO),('g',GO),('r',RD),('r',RD),('c',CY),('g',GO))):
    g=prop('holo%d'%i,empty('holo%d'%i)); T_=text('00:00:00',1.32,(0,0,0),mat('hol'+k,c_,2.6),g,font=IMPACT,ext=.02); skip.add(T_.name); fr=empty('hfr%d'%i,(0,0,0),g)
    M=mat('holf'+k,c_,1.8); [box((4.5,.03,.05),(0,.03,z),M,fr,0) for z in(-.72,.72)]; [box((.05,.03,.34),(x,.03,z),M,fr,0) for x in(-2.25,2.25) for z in(-.56,.56)]; box((4.5,.02,1.44),(0,.06,0),blend('holbk',(.004,.010,.03),.62),fr,0); HO.append((T_,fr,k))
FREE={}
def HOLO(s,col,loc,sc=.5,face=True,frame=True,rot=(0,0,0)):          # first free clock of that colour this frame
    i=next(i for i,(T_,f,k) in enumerate(HO) if k==col and i not in FREE); FREE[i]=1; T_,fr,_k=HO[i]; T_.data.body=s; HQ.append((i,Vector(loc),sc,face,rot)); show('holo%d'%i,tuple(loc),rot,sc); hide(fr,not frame); fr.scale=(max(.4,len(s)/8),1,1)
HQ=[]
def holo_face():                                                    # after the camera is set: turn the clocks to it
    for i,p,sc,face,rot in HQ:
        if face: o=P['holo%d'%i]; d=cam.location-p; o.rotation_euler=(-math.atan2(d.z,math.hypot(d.x,d.y))*.7+R(rot[0]),R(rot[1]),math.atan2(d.x,-d.y)+R(rot[2]))
    HQ.clear(); FREE.clear()
inf=prop('infin',empty('infin')); tube([(1.1*math.cos(a)/(1+math.sin(a)**2),0,1.1*math.sin(a)*math.cos(a)/(1+math.sin(a)**2)) for a in [k*.1047 for k in range(60)]],.085,mat('infm',(1,.62,.14),3.2),inf,8,True)
# ------------------------------------------------------------ lightning
def bolt_me(name,m,seed,n=9,amp=.09,w=.016):
    q=random.Random(seed); p=[(0,0,0)]+[(q.uniform(-amp,amp),q.uniform(-amp,amp),(j+1)/n) for j in range(n-1)]+[(0,0,1)]; o=tube(p,w,m,None,4); L_=[o]
    if seed%2: k=q.randint(2,n-3); b=p[k]; L_.append(tube([b,(b[0]+q.uniform(-.2,.2),b[1]+q.uniform(-.2,.2),b[2]+.10),(b[0]+q.uniform(-.3,.3),b[1]+q.uniform(-.3,.3),b[2]+.22)],w*.6,m,None,4))
    dg=bpy.context.evaluated_depsgraph_get(); bm=bmesh.new()
    for x in L_: me=D.meshes.new_from_object(x.evaluated_get(dg)); bm.from_mesh(me)
    me=D.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); [D.objects.remove(x) for x in L_]; return me
ARM={k:[bolt_me('arc%s%d'%(k,i),mat('arcm'+k,tuple(.25+.75*q for q in c),9),i*7+j) for i in range(8)] for j,(k,c) in enumerate(dict(c=CY,g=GO,r=RD,w=(1,1,1)).items())}; ARO=[]
for i in range(34): o=D.objects.new('arcob%d'%i,ARM['c'][0]); link(o); o.rotation_mode='QUATERNION'; skip.add(o.name); ARO.append(o)
ACN=[0]
def ARC(col,a,b,t,w=1,hz=24):                                       # one jagged bolt from a to b, redrawn 24 times a second
    if ACN[0]>=len(ARO): return
    o=ARO[ACN[0]]; ACN[0]+=1; a,b=Vector(a),Vector(b); d=b-a; l=max(.01,d.length); o.data=ARM[col][int(t*hz+ACN[0]*3)%8]; o.location=a; o.rotation_quaternion=d.to_track_quat('Z','Y')@Quaternion((0,0,1),(int(t*hz)*2.4+ACN[0])%6.28); o.scale=(min(l,3)*w,min(l,3)*w,l); hide(o,False)
def CRACKLE(col,p,t,r=1.0,n=5,w=.9):                                # restless static round a point
    q=random.Random(int(t*20)*31+n); p=Vector(p)
    for i in range(n): a=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1))).normalized(); b=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1))).normalized(); ARC(col,p+a*r*.45,p+b*r*q.uniform(.7,1.3),t,w)
# ------------------------------------------------------------ rain, digits
RM=blend('rainm',(.62,.78,1),.30); RN=[]
for i in range(150): o=box((.022,.022,1.5),(0,0,0),RM,None,0); skip.add(o.name); RN.append(o)
def rain(t,c=(0,2,0),w=22,d=16,h=16,n=150,keep=None):
    for i,o in enumerate(RN[:n]):
        a,b,e=(i*.61803)%1,(i*.41421)%1,(i*.7321)%1; z=h*(1-((t*(1.9+.5*e)+e)%1)); x,y=c[0]+(a-.5)*w-.06*z,c[1]+(b-.5)*d; o.location=(x,y,c[2]+z); o.rotation_euler=(0,R(4),0); hide(o,bool(keep and not keep(x,y)))
def digit_me(ch,m): x=text(ch,.8,(0,0,0),m,None,font=IMPACT,ext=.02); me=D.meshes.new_from_object(x.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(x); me.transform(__import__('mathutils').Matrix.Rotation(R(90),4,'X')); return me
DGC=[digit_me(q,mat('dgc',CY,1.7)) for q in '0123456789:']; DGG=[digit_me(q,mat('dgg',GO,1.9)) for q in '0123456789:']; DN=[]
for i in range(170): o=D.objects.new('dn%d'%i,(DGC if i%2 else DGG)[(i*7)%11]); link(o); skip.add(o.name); DN.append(o)
def digits(fn,n=170,spin=True):                                     # fn(i,a,b) -> (location, scale) or None
    for i,o in enumerate(DN[:n]):
        q=fn(i,(i*.61803)%1,(i*.41421)%1); hide(o,q is None)
        if q: o.location=q[0]; o.scale=(max(.001,q[1]),)*3; o.rotation_euler=(0,0,q[2] if len(q)>2 else 0)
# ------------------------------------------------------------ drones
DRO=[]
def drone(n):
    g=prop('dron%d'%n,empty('dron%d'%n)); H=[]
    for sx in(-1,1):
        e=empty('drh',(0,0,0),g); H.append(e); box((1.25,1.7,.62),(sx*.63,0,0),mat('drb',(.10,.11,.15),rough=.3),e,.14); box((.5,1.1,.2),(sx*.9,0,.38),mat('drb2',(.22,.24,.30),rough=.3),e,.05); box((1.3,.16,.12),(sx*1.7,0,.12),BKK,e,.02); disc(.86,(sx*2.35,0,.24),mat('drg',(.22,.24,.30)),e,r0=.76,seg=24,rot=(0,0,0)); box((.05,1.74,.08),(sx*1.24,0,-.05),NEO['r'],e,0)
        r=empty('drr',(sx*2.35,0,.24),e); box((1.5,.12,.03),(0,0,0),BKK,r,0); box((.12,1.5,.03),(0,0,0),BKK,r,0); H.append(r); disc(.20,(sx*.34,-.87,-.04),NEO['r'],e,seg=14); box((.02,1.72,.60),(sx*.01,0,0),mat('drcut',(1,.45,.08),4),e,0)
    return g,H
for i in range(4): DRO.append(drone(i))
def DRONE(i,loc,t,rot=0,tilt=0,cut=0,s=1): show('dron%d'%i,(loc[0],loc[1],loc[2]+.18*math.sin(t*3+i*2)*(cut==0)),(tilt+4*math.sin(t*2.3+i),5*math.sin(t*1.9+i),rot),s); a,ra,b,rb=DRO[i][1]; ra.rotation_euler.z=t*41; rb.rotation_euler.z=-t*43; a.location=(-2.2*cut,0,-3.2*cut*cut); b.location=(2.2*cut,0,-3.6*cut*cut); a.rotation_euler=(R(60*cut),R(-150*cut),0); b.rotation_euler=(R(-80*cut),R(140*cut),0)
sb=[]
for i,(c_,a_) in enumerate((((1,.05,.03),.075),((1,.05,.03),.055),((.85,.92,1),.06),((.85,.92,1),.06))):
    g=prop('beam%d'%i,empty('beam%d'%i)); bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=30,radius1=1,radius2=.08,depth=1,cap_ends=False); mesh(bm,blend('bmm%d'%i,c_,a_),'bmc',g,(0,0,.5)); disc(1,(0,0,.01),blend('bmd%d'%i,c_,a_*1.6),g,seg=30,rot=(0,0,0)); sb.append(g)
def BEAM(i,src,dst,r=2.4): a,b=Vector(src),Vector(dst); d=a-b; o=show('beam%d'%i,tuple(b)); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.scale=(r,r,d.length)
# ------------------------------------------------------------ the lower city
def tower(par,x,y,w,d_,H,z0,cols,seed,lit=.5,gold=False):
    q=random.Random(seed); box((w,d_,H),(x,y,z0+H/2),WHM if gold else mat('nb%d'%(seed%5),[(.030,.034,.070),(.045,.030,.075),(.025,.045,.075),(.055,.035,.050),(.035,.035,.055)][seed%5],rough=.5),par,0); ms=[mat('nw'+k,NC[k],1.5) for k in cols]
    n=max(2,int(w/1.25)); V=[]; F_=[]; MI=[]                         # all windows of a tower in one mesh
    for j in range(int(H/1.7)):
        if q.random()<lit:
            k=q.randint(1,n); x0=q.randint(0,n-k); cx=x-w/2+(x0+k/2)*w/n; hw=k*w/n*.41; zc=z0+H-1.2-1.7*j; yy=y-d_/2-.08; a=len(V)
            V+=[(cx-hw,yy,zc-.275),(cx+hw,yy,zc-.275),(cx+hw,yy,zc+.275),(cx-hw,yy,zc+.275)]; F_.append((a,a+1,a+2,a+3)); MI.append(q.randint(0,len(ms)-1))
    if V:
        me=D.meshes.new('win'); me.from_pydata(V,[],F_); [me.materials.append(m) for m in ms]; [setattr(p,'material_index',m) for p,m in zip(me.polygons,MI)]; link(D.objects.new('win',me),par)
NC=dict(c=(.05,.55,1),m=(1,.10,.50),y=(1,.62,.22),v=(.40,.16,1),g=(1,.66,.22),w=(.9,.93,1))
def skyline(par,y0,y1,xs,z0,n,seed,h=(8,26)):
    q=random.Random(seed)
    for i in range(n): x=q.uniform(-xs,xs); y=q.uniform(y0,y1); tower(par,x,y,q.uniform(4,8),q.uniform(4,7),q.uniform(*h)*(1+.5*math.exp(-(x/20)**2)),z0,'cmyv' if i%3 else 'yw',seed*100+i,.55)
def spire(par,x,y,z0,H,s=1):                                        # the golden tower that pierces the clouds
    for k,(w,h0,h1) in enumerate(((9,0,.45),(6.4,.42,.68),(4.2,.66,.84),(2.2,.82,1.0))): box((w*s,w*s,(h1-h0)*H),(x,y,z0+(h0+h1)/2*H),WHM if k%2==0 else WHM2,par,.2,taper=.8); box((w*s*1.06,w*s*1.06,.5*s),(x,y,z0+h1*H),GOM,par,.05); [box((.35*s,.1,(h1-h0)*H*.86),(x+dx*w*s*.26,y-w*s*.47,z0+(h0+h1)/2*H),mat('spw',(1,.50,.10),.55),par,0,(R(-1.2),0,0)) for dx in(-1,0,1)]
    box((.7*s,.7*s,.22*H),(x,y,z0+1.1*H),GOM,par,0,taper=.05); disc(1.3*s,(x,y-1.2*s,z0+.93*H),NEO['g'],par,r0=1.05*s,seg=30)
CONC=brickmat('conc',(.105,.110,.145),(.12,.125,.165),(.06,.06,.085),6,6,.03,off=0,rough=.32); CON2=mat('conc2',(.13,.135,.175),rough=.5)
def lamppost(par,x,y,s=1): box((.3,.3,9),(x,y,4.5),BKK,par,.04); box((2.2*s if abs(s)==1 else 2.2,.26,.24),(x+s*1.0,y,9),BKK,par,.03)
ov=newset('over'); box((15,130,1.4),(0,30,-.7),CONC,ov,0)
for sx in(-1,1): box((.7,130,1.0),(sx*7.3,30,.5),CON2,ov,.05); box((.16,130,.16),(sx*7.3,30,1.7),STL,ov,0); [box((.14,.14,.8),(sx*7.3,y,1.3),STL,ov,0) for y in range(-30,92,4)]; box((.10,130,.10),(sx*7.0,30,.98),NEO['c' if sx<0 else 'm'],ov,0)
[box((.28,3,.02),(0,y,.012),mat('dashz',(.75,.70,.40),.25),ov,0) for y in range(-30,92,7)]; OL=[(sx*5.6,y,8.8) for y in(6,16,28,42) for sx in(-1,1)]; [lamppost(ov,sx*7.0,y,-sx) for y in(6,16,28,42) for sx in(-1,1)]; [box((2,1.2,11),(sx*9.6,y,-6),CON2,ov,.1) for y in range(-10,80,24) for sx in(-1,1)]
skyline(ov,48,120,70,-30,46,1,(22,58)); [tower(ov,sx*q_,y,7,7,h_,-30,'cmyv',900+int(y)+sx,.6) for sx in(-1,1) for q_,y,h_ in((17,14,34),(20,24,46),(18,36,40),(24,8,30))]; spire(ov,6,130,-10,100,1.9)
lmps=[prop('lmp%d'%i,empty('lmp%d'%i,(0,0,0))) for i in range(8)]; [(box((1.5,.5,.22),(0,0,0),mat('lampz',(.65,.85,1),3),g,.05),box((1.7,.6,.14),(0,0,.17),BKK,g,.03)) for g in lmps]
def lamps(on=1,blow=None,t=0,col=None):                             # street lamps on the overpass; blow = seconds since they burst
    for i,(x,y,z) in enumerate(OL):
        if on and not(blow is not None and blow>=.03*i): show('lmp%d'%i,(x,y,z))
vs=newset('vista'); box((60,12,1.4),(0,-3.6,-.7),CONC,vs,0); box((60,.6,.5),(0,2.2,.25),CON2,vs,.05); box((60,.10,.10),(0,2.52,.40),NEO['c'],vs,0); skyline(vs,26,110,80,-34,64,2,(16,50)); spire(vs,9,120,-20,92,1.7); [tower(vs,sx*17,20,8,8,30,-34,'cmy',950+sx,.6) for sx in(-1,1)]
ed=newset('edge'); box((60,16,1.4),(0,8,-.7),CONC,ed,0); box((60,.5,1.4),(0,.0,-.7),CON2,ed,.05); box((60,.10,.10),(0,-.28,-.25),NEO['c'],ed,0); lamppost(ed,-4.2,7,1); lamppost(ed,8,12,-1); box((60,.5,1.0),(0,15.6,.5),CON2,ed,.05); skyline(ed,40,100,70,-26,40,3,(20,52)); spire(ed,-9,120,-10,90,1.6)
lg=newset('ledge'); box((26,6.4,1),(0,2.2,-.5),CONC,lg,.05); box((26,.16,.16),(0,-1.1,1.6),STL,lg,0) if False else None; box((60,30,1.6),(0,10,10.8),CON2,lg,.1); [box((60,.5,.9),(0,y,9.7),mat('beamst',(.16,.09,.08),rough=.6),lg,.04) for y in(-2,3,8)]
for x in(-9.5,9.5,-3.2,14): box((1.7,1.7,30),(x,6.4,-4),mat('pill',(.15,.16,.21),rough=.35),lg,.1); [box((2.1,2.1,.5),(x,6.4,z),mat('beamst',(.16,.09,.08)),lg,.04) for z in(1.2,5.2,9.2)]
[tube([(-26,5.4,z),(26,5.4,z)],.16,mat('pipez',(.22,.13,.10)),lg,6) for z in(7.4,8.0)]; box((3,.12,.5),(5.8,5.3,6.2),NEO['m'],lg,.02); skyline(lg,30,90,70,-34,34,4,(18,56)); lamppost(lg,5.0,4.2,-1)
lw=newset('lower'); box((14,90,1),(0,24,-.5),CONC,lw,0); ql=random.Random(8)
for sx in(-1,1):
    for i in range(9):
        y=-4+i*8; H=ql.uniform(11,22); tower(lw,sx*10.4,y,7,7.4,H,0,'cmyv',700+i*2+(sx>0),.35); box((3.4,.4,1.3),(sx*8.0,y-3.5,ql.uniform(4,7)),NEO[ql.choice('cmgv')],lw,.05); box((2.6,2.4,.22),(sx*6.4,y,3.6),mat('awn%d'%(i%3),[(.35,.05,.10),(.05,.16,.30),(.30,.20,.05)][i%3],rough=.9),lw,.03,(0,R(-sx*12),0)); box((1.6,1.5,1.5),(sx*6.2,y+2.8,.75),mat('crz',(.20,.13,.08),rough=.9),lw,.05)
    [tube([(sx*6.9,y,9+z),(-sx*6.9,y+3,9.6+z)],.05,BKK,lw,4) for y,z in((4,0),(12,1.2),(22,-.6),(30,.8))]
skyline(lw,80,120,50,-6,16,5,(20,40)); spire(lw,3,140,0,95,1.8)
# ------------------------------------------------------------ the Upper Spire
CLD=mat('cloudz',(.92,.88,.94),.10,rough=1); clp=prop('clouds',empty('clouds')); qc=random.Random(12)
for i in range(150): x=qc.uniform(-70,70); y=qc.uniform(-12,105); s_=qc.uniform(2.2,6.5); ico('cl',CLD,clp,s_,2,(x,y,-s_*.35+qc.uniform(-.8,.8)))
box((260,200,.5),(0,60,-3.2),CLD,clp,0)
def clockface(n,r=4,m='g'):
    g=prop(n,empty(n)); M=mat('skc'+m,GO if m=='g' else CY,1.5); disc(r,(0,0,0),M,g,r0=r*.95,seg=60); disc(r*.88,(0,.02,0),blend('skb'+m,GO if m=='g' else CY,.10),g,seg=60); [box((.10*r/4*(2 if k%3==0 else 1),.04,.42*r/4*(1.6 if k%3==0 else 1)),(math.sin(k*.5236)*r*.80,-.02,math.cos(k*.5236)*r*.80),M,g,0,(0,k*.5236,0)) for k in range(12)]
    h=[]
    for l,w in((.46,.16),(.70,.09)): e=empty(n+'h',(0,-.05,0),g); box((w*r/4,.04,l*r),(0,0,l*r*.46),M,e,0); h.append(e)
    disc(.22*r/4,(0,-.08,0),M,g,seg=16); return h
SKC={n:clockface(n,r,m) for n,r,m in(('sky0',9,'g'),('sky1',6,'g'),('sky2',5,'c'))}
def skyclock(n,loc,t,s=1,rot=0): show(n,loc,(0,0,rot),s); a,b=SKC[n]; a.rotation_euler.y=-t*.35; b.rotation_euler.y=-t*2.1     # they run backwards
up=newset('upper')
for i,(x,y,H,s) in enumerate(((-26,44,44,1.0),(24,52,58,1.15),(-13,78,66,1.2),(36,80,48,1.0),(-40,74,52,1.1),(12,100,60,1.2),(-30,24,26,.7),(31,26,30,.7))): spire(up,x,y,-6,H,s)
spire(up,2,64,-6,92,1.7); [ (disc(3.4*s,(x,y,z),WHM,up,seg=30,rot=(0,0,0)),disc(3.5*s,(x,y,z+.02),GOM,up,r0=3.2*s,seg=30,rot=(0,0,0)),box((3.6*s,3.6*s,2.6*s),(x,y,z-1.4*s),WHM2,up,.4,(R(180),0,0),taper=.15),box((1.2*s,1.2*s,2.0*s),(x,y,z+1*s),WHM2,up,.1,taper=.7)) for x,y,z,s in((-11,30,8,1),(12,34,14,1.2),(-20,56,22,1.3),(20,44,4,.9),(4,40,24,.8)) ]
pf=prop('plat',empty('plat')); box((8,7,.6),(0,0,-.3),mat('pltm',(.16,.17,.22),rough=.4),pf,.1); [box((8.1,.16,.18),(0,y,.04),mat('hazz',(1,.55,.05),1.2),pf,0) for y in(-3.4,3.4)]; [box((.16,.16,2.4),(x,y,1.2),STL,pf,0) for x in(-3.8,3.8) for y in(-3.2,0,3.2)]; [tube([(x,-3.2,2.3),(x,3.2,2.3)],.08,STL,pf,6) for x in(-3.8,3.8)]; tube([(-3.8,3.2,2.3),(3.8,3.2,2.3)],.08,STL,pf,6); [box((.3,.3,60),(x,3.7,0),mat('rail',(.10,.11,.14)),pf,0) for x in(-3,3)]
pd=prop('gdoors',empty('gdoors')); GDL=[]; box((9.6,.8,1.4),(0,0,8.7),mat('rust2',(.22,.12,.08)),pd,.05); [box((.9,.9,9),(sx*4.4,0,4.5),mat('rust2',(.22,.12,.08)),pd,.05) for sx in(-1,1)]
for sx in(-1,1): e=empty('gdl',(0,0,0),pd); GDL.append(e); box((4,.3,8),(sx*2,0,4),mat('rust3',(.28,.24,.22),rough=.5),e,.03); [box((3.7,.1,.2),(sx*2,-.2,z),mat('rust2',(.22,.12,.08)),e,0) for z in(1.5,3.5,5.5,7.2)]
box((1.3,.5,1.3),(0,-.35,3.6),STL,GDL[0],.12); disc(.4,(0,-.63,3.6),NEO['r'],GDL[0],seg=20)
br=newset('bridge'); MRB=brickmat('mrb',(.80,.80,.85),(.86,.86,.90),(.55,.50,.42),4,4,.03,off=0,rough=.12); box((14,76,1),(0,24,-.5),MRB,br,0); [box((.7,76,1.1),(sx*7.1,24,.55),WHM,br,.1) for sx in(-1,1)]; [box((.16,76,.10),(sx*q_,24,.02),NEO['g'],br,0) for sx in(-1,1) for q_ in(3.4,6.6)]
for y in range(-8,52,10):
    for sx in(-1,1): box((1.6,1.6,11),(sx*8.0,y,5.5),WHM,br,.16,taper=.86); [box((1.9,1.9,.5),(sx*8.0,y,z),GOM,br,.05) for z in(.4,10.8)]; disc(.9,(sx*8.0,y,12.2),GOM,br,seg=16)
box((30,3,26),(0,56,13),WHM,br,.2); box((11.6,.6,12.4),(0,54.4,6.2),GOM,br,.1); box((9.6,.4,11),(0,54.2,5.5),BKK,br,0); disc(4,(0,54.2,17.6),NEO['g'],br,r0=3.7,seg=50); [spire(br,sx*24,70,-8,60,1.2) for sx in(-1,1)]; spire(br,0,86,-8,90,1.8)
vdr=prop('vdoor',empty('vdoor')); VDL=[]
for sx in(-1,1): e=empty('vdl',(0,0,0),vdr); VDL.append(e); box((4.9,1.1,11),(sx*2.45,0,5.5),mat('vst',(.42,.44,.52),rough=.25,metal=.7),e,.08); [box((4.4,.16,.3),(sx*2.4,-.6,z),GOM,e,.02) for z in(1.4,4.0,6.8,9.6)]; disc(1.9,(sx*.02,-.62,5.5),GOM,e,r0=1.5,seg=40,arc=lambda i,s_=sx:(i<10 or i>=30) if s_>0 else 10<=i<30)
def vdoor(loc,op,rot=0): show('vdoor',loc,(0,0,rot)); VDL[0].location.x=-4.8*op; VDL[1].location.x=4.8*op
for n in('bar0','bar1'): g=prop(n,empty(n)); [box((.10,.10,9),(-6.3+i*1.4,0,4.5),mat('barw',(.55,.78,1),1.5),g,0) for i in range(10)]; [box((13.4,.10,.10),(0,0,z),mat('barw',(.55,.78,1)),g,0) for z in(.5,2.6,4.7,6.8,8.8)]; box((13.4,.02,9),(0,.05,4.5),blend('barb',(.55,.78,1),.07),g,0)
# ------------------------------------------------------------ the Core
co_=newset('core'); disc(27,(0,8,0),MRB,co_,seg=60,rot=(0,0,0)); [disc(r_,(0,12,.03),NEO[k],co_,r0=r_-.14,seg=80,rot=(0,0,0)) for r_,k in((5.4,'c'),(8.6,'g'),(14,'g'))]
for i in range(20):
    a=R(i*18+9); x,y=math.cos(a)*24,8+math.sin(a)*24
    if y<-9: continue
    box((2.6,1.6,20),(x,y,10),WHM,co_,.15,(0,0,a+R(90)),taper=.85); box((2.9,1.9,.6),(x,y,.6),GOM,co_,.05,(0,0,a+R(90))); box((.28,.2,17),(x*.955,8+(y-8)*.955,9),NEO['g' if i%2 else 'c'],co_,0,(0,0,a+R(90))); tube([(x,y,20),(x*.8,8+(y-8)*.8,27),(x*.45,8+(y-8)*.45,32)],.30,GOM,co_,6)
disc(11,(0,8,32),GOM,co_,r0=10.2,seg=60,rot=(0,0,0)); disc(5.2,(0,12,.5),WHM,co_,seg=48,rot=(0,0,0)); bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=48,radius1=5.6,radius2=5.2,depth=.55,cap_ends=False); mesh(bm,GOM,'ring',co_,(0,12,.25))
box((16,5,.6),(0,27,8.6),WHM,co_,.1); box((16.2,.3,.5),(0,24.5,8.8),GOM,co_,.04); [box((.18,.18,1.6),(x,24.5,9.8),GOM,co_,0) for x in range(-8,9,2)]; box((16.2,.2,.2),(0,24.5,10.6),GOM,co_,0); [box((1.2,1.2,8.4),(sx*7,28,4.2),WHM,co_,.1) for sx in(-1,1)]; box((3,1.0,1.5),(0,25.3,9.6),mat('deskz',(.10,.11,.16),rough=.3),co_,.1); box((2.6,.8,.08),(0,25.2,10.4),NEO['r'],co_,0,(R(12),0,0))
cry=prop('crystal',empty('crystal')); CRG=blend('crgl',(.45,.75,1),.12); CRG2=blend('crgl2',(1,.93,.80),.26); cr1=empty('cr1',(0,0,0),cry); cr2=empty('cr2',(0,0,0),cry)
for e,r_,H,m_ in((cr1,2.7,15,CRG),(cr2,1.05,12.5,CRG2)):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=6,radius1=r_,radius2=r_,depth=H*.6,cap_ends=False); mesh(bm,m_,'crb',e,(0,0,H*.5)); bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=6,radius1=r_,radius2=.05,depth=H*.32,cap_ends=False); mesh(bm,m_,'crt',e,(0,0,H*.96)); bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=6,radius1=r_*.5,radius2=r_,depth=H*.18,cap_ends=False); mesh(bm,m_,'crd',e,(0,0,H*.11)); [tube([(math.cos(a)*r_,math.sin(a)*r_,H*.2),(math.cos(a)*r_,math.sin(a)*r_,H*.8),(0,0,H*1.12)],.045,NEO['w'],e,4) for a in [k*1.0472 for k in range(6)]]
def CRYSTAL(t,loc=(0,12,.6),pw=1,n=120,burst=None):                 # trapped digits climb and spiral behind the glass
    show('crystal',loc); cr1.rotation_euler.z=t*.25; cr2.rotation_euler.z=-t*.9; cr2.scale=(max(.02,pw)*(1+.05*math.sin(t*13)),)*2+(max(.02,pw),)
    if burst is None: digits(lambda i,a,b:(lambda z,g:((loc[0]+math.cos(g)*(1.35+.85*b),loc[1]+math.sin(g)*(1.35+.85*b),loc[2]+1.6+z*11),.62*pw+.001))(((t*.16*(1 if i%2 else -1)+a)%1),a*44+t*(1.6 if i%2 else -1.6)),n)
cns=prop('console',empty('console')); box((3.2,1.2,2.4),(0,0,1.2),mat('deskz',(.10,.11,.16)),cns,.12); box((3.0,.1,1.3),(0,-.35,3.0),mat('scrz',(.02,.14,.24),1.0),cns,.03,(R(-18),0,0)); [box((2.2-.4*k,.04,.10),(-.2*k,-.46-.11*k*0,3.3-.28*k),NEO['cg'[k%2]],cns,0,(R(-18),0,0)) for k in range(4)]
# ------------------------------------------------------------ hand props
sw_=prop('stopw',empty('stopw')); disc(.42,(0,0,0),mat('silvz',(.75,.78,.85),.1,rough=.15,metal=.9),sw_,seg=30); disc(.36,(0,-.05,0),WH,sw_,seg=30); box((.80,.16,.80),(0,.09,0),mat('silvz',(.75,.78,.85)),sw_,.3); box((.14,.14,.18),(0,.05,.50),mat('silvz',(.75,.78,.85)),sw_,.03); swh=empty('swh',(0,-.08,0),sw_); box((.05,.03,.32),(0,0,.13),NEO['r'],swh,0)
ky=prop('gkey',empty('gkey')); disc(.36,(0,0,.75),NEO['g'],ky,r0=.22,seg=20); box((.13,.13,1.3),(0,0,0),NEO['g'],ky,.02); [box((.34,.12,.14),(.18,0,z),NEO['g'],ky,.02) for z in(-.56,-.30)]
soda=[]
for i,c_ in enumerate(((.03,.35,.75),(.75,.08,.20))): g=prop('soda%d'%i,empty('soda%d'%i)); bm=bmesh.new(); bmesh.ops.create_cone(bm,segments=22,radius1=.27,radius2=.27,depth=.92,cap_ends=True); mesh(bm,mat('soda%d'%i,c_,.05,rough=.25,metal=.3),'sd',g,(0,0,0)); disc(.25,(0,0,.47),STL,g,seg=22,rot=(0,0,0)); box((.10,.56,.30),(0,0,0),WH,g,.02)
fil=prop('zfile',empty('zfile')); box((3.0,.05,3.8),(0,0,0),blend('filb',(.05,.45,.9),.55),fil,.02); [box((3.0,.06,.05),(0,-.02,z),NEO['c'],fil,0) for z in(-1.9,1.9)]; box((1.5,.03,1.6),(-.5,-.05,.75),mat('filf',(.02,.10,.18),.6),fil,.02); box((.62,.03,.66),(-.5,-.08,.66),mat('noahskin',(.42,.25,.16)),fil,.04); box((.78,.04,.32),(-.5,-.10,1.08),BKK,fil,.06); box((.60,.04,.16),(-.5,-.12,.74),BKK,fil,.02); box((1.2,.03,.36),(-.5,-.08,.16),mat('hoodz',(.015,.015,.02)),fil,.04); text('ZANE',.52,(.0,-.06,-.45),mat('holc',CY,2.6),fil,font=IMPACT); [box((2.3-.5*(k%2),.03,.10),(-.15*(k%2)-.1,-.05,-.95-.26*k),NEO['c'],fil,0) for k in range(4)]
bt=prop('battery',empty('battery')); box((1.6,1.2,2.8),(0,0,1.4),mat('batb',(.07,.08,.11),rough=.3),bt,.15); box((.7,.6,.3),(0,0,2.95),STL,bt,.05); btl=[box((1.3,.06,.44),(0,-.62,.5+.58*k),NEO['c'],bt,.02) for k in range(4)]; skip|={o.name for o in btl}
coin=[]
for i in range(8): g=prop('tkn%d'%i,empty('tkn%d'%i)); disc(.42,(0,0,0),GOM,g,seg=22); disc(.42,(0,-.04,0),NEO['g'],g,r0=.34,seg=22); box((.05,.03,.24),(0,-.05,.09),NEO['g'],g,0); box((.18,.03,.05),(.07,-.05,0),NEO['g'],g,0)
net=prop('net',empty('net')); [tube([(math.cos(a)*1.6,0,math.sin(a)*1.6),(0,0,0),(-math.cos(a)*1.6,0,-math.sin(a)*1.6)],.04,NEO['c'],net,4) for a in(0,.785,1.571,2.356)]; [tube([(math.cos(a)*r_,0,math.sin(a)*r_) for a in [k*.785 for k in range(8)]],.04,NEO['c'],net,4,True) for r_ in(.55,1.1,1.6)]
raysz=prop('raysz',empty('raysz')); rz_=[]
for i in range(24): e=empty('rz%d'%i,(0,0,0),raysz); l=rz.uniform(16,34); w=rz.uniform(.3,1.0); box((w,.12,l),(0,rz.uniform(-.6,.6),l/2+.6),NEO['cg'[i%2]],e,0,taper=3.2); rz_.append(e)
def raysat(loc,u,t,s=1): show('raysz',loc); [(setattr(e,'scale',(s*(.55+.45*math.sin(t*19+i*3)),1,max(.001,s*ss(u*3-(i%5)*.12)*(.85+.15*math.sin(t*23+i))))),setattr(e.rotation_euler,'y',R(i*15+t*22))) for i,e in enumerate(rz_)]
B_['cyb']=Bits(90,mat('cybm',(.10,.70,1),5),(.05,.05,.30),61); B_['gob']=Bits(90,mat('gobm',(1,.60,.12),4),(.07,.07,.07),62); B_['redb']=Bits(60,mat('redbm',(1,.05,.03),5),(.05,.05,.26),63); B_['glz']=Bits(70,mat('glzm',(.72,.88,1),.5,rough=.05),(.34,.04,.42),64); B_['marb']=Bits(40,WHM,(.34,.30,.28),65); B_['puds']=Bits(44,mat('pud',(.45,.62,.95),.4,rough=.05),(.07,.07,.16),66)
skip|={q[0].name for n_ in('cyb','gob','redb','glz','marb','puds') for q in B_[n_].o}
crt=prop('crate',empty('crate')); box((2.2,1.9,2.1),(0,0,1.05),mat('crz',(.20,.13,.08),rough=.9),crt,.04); [box((2.3,2.0,.22),(0,0,z),mat('crz2',(.32,.21,.12),rough=.9),crt,.03) for z in(.12,2.0)]; [box((.22,2.0,2.0),(x,0,1.05),mat('crz2',(.32,.21,.12)),crt,.03) for x in(-1.08,1.08)]
LCM=mat('lcrk',(.75,.92,1),2.2); LCR=[]                                  # cracks across the sunglasses
for c_,q_ in((.26,3),(-.26,8)):
    r_=random.Random(q_)
    for k in range(5): a=k*1.2566+.4*q_; p=[(c_,-.668,.63)]; [p.append((p[-1][0]+math.cos(a+r_.uniform(-.5,.5))*.07,-.668+.05*(abs(p[-1][0])/.56)**2,p[-1][2]+math.sin(a+r_.uniform(-.5,.5))*.032)) for _ in range(3)]; LCR.append(tube(p,.007,LCM,noah.head,4))
LCR.append(tube([(.0,-.672,.76),(.02,-.672,.70),(-.02,-.672,.63),(.01,-.672,.55)],.009,LCM,noah.head,4)); skip|={o.name for o in LCR}

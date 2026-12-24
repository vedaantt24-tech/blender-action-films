"""Blocky-character / VFX kit for Blender 5.x (EEVEE)."""
import bpy,bmesh,math,random
from mathutils import Vector,Euler
R=math.radians
D=bpy.data
FONT="C:/Windows/Fonts/bahnschrift.ttf"; IMPACT="C:/Windows/Fonts/impact.ttf"
def link(o,parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent=parent
    return o
_m={}
def mat(name,col,emis=0,rough=.55,metal=0,ecol=None):
    if name in _m: return _m[name]
    m=D.materials.new(name); m.use_nodes=True
    b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emis:
        b.inputs['Emission Color'].default_value=(*(ecol or col),1); b.inputs['Emission Strength'].default_value=emis
    _m[name]=m; return m
def empty(name,loc=(0,0,0),parent=None):
    o=D.objects.new(name,None); o.location=loc; return link(o,parent)
def box(size,loc,m,parent=None,bevel=.05,rot=(0,0,0),taper=1,name='box'):
    """Box with world-unit UVs; taper scales the top."""
    x,y,z=[s/2 for s in size]; t=taper
    v=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x*t,-y*t,z),(x*t,-y*t,z),(x*t,y*t,z),(-x*t,y*t,z)]
    f=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)]
    me=D.meshes.new(name); me.from_pydata(v,[],f); uv=me.uv_layers.new(name='UVMap')
    dims=[(size[0],size[2]),(size[1],size[2]),(size[0],size[2]),(size[1],size[2]),(size[0],size[1]),(size[0],size[1])]
    for p in me.polygons:
        a,b=dims[p.index]
        for k,li in enumerate(p.loop_indices): uv.data[li].uv=[(0,0),(a,0),(a,b),(0,b)][k]
    me.materials.append(m); o=D.objects.new(name,me); o.location=loc; o.rotation_euler=rot
    if bevel:
        mo=o.modifiers.new('b','BEVEL'); mo.width=bevel; mo.segments=2
    return link(o,parent)
def mesh(bm,m,name,parent=None,loc=(0,0,0),smooth=False):
    me=D.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth=True
    o=D.objects.new(name,me); o.location=loc; return link(o,parent)
def text(s,size,loc,m,parent=None,rot=(R(90),0,0),font=FONT,ext=.01):
    c=D.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext
    c.font=D.fonts.load(font,check_existing=True); c.materials.append(m)
    o=D.objects.new('t',c); o.location=loc; o.rotation_euler=rot; return link(o,parent)
def disc(r,loc,m,parent,r0=0,seg=28,rot=(R(90),0,0),sz=1,arc=None):
    bm=bmesh.new(); n=seg
    A=[2*math.pi*i/n for i in range(n)]
    o_=[bm.verts.new((r*math.cos(a),r*sz*math.sin(a),0)) for a in A]
    if r0:
        i_=[bm.verts.new((r0*math.cos(a),r0*sz*math.sin(a),0)) for a in A]
        for i in range(n):
            if arc and not arc(i): continue
            j=(i+1)%n; bm.faces.new((o_[i],o_[j],i_[j],i_[i]))
    else: bm.faces.new(o_)
    o=mesh(bm,m,'disc',parent,loc); o.rotation_euler=rot; return o
def hair(m,parent,seed=1,n=46,L=.62,sweep=(.25,-.15,.25)):
    rnd=random.Random(seed); bm=bmesh.new()
    bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector((v.co.x*(1.2 if v.co.z<0 else .95),v.co.y*(1.16 if v.co.z<0 else .9)+.06,v.co.z*.3+1.17))
    for k in range(n):
        a=2*math.pi*k*.618; h=rnd.random()
        d=Vector((math.cos(a)*(1.1-h*.7),math.sin(a)*(1.1-h*.7),h*1.1-.15)).normalized()
        front=d.y<-.35
        base=Vector((d.x*.52,d.y*.5+.04,1.06+max(d.z,0)*.18))
        dr=(d+Vector(sweep)+Vector((0,0,-.55 if front else (-.35 if d.z<.25 else .1)))).normalized()
        l=L*rnd.uniform(.75,1.25)*(.6 if front else 1); w=rnd.uniform(.13,.21)
        s=dr.cross(Vector((0,0,1))); s=(s if s.length>.1 else Vector((1,0,0))).normalized(); u=s.cross(dr)
        mid=base+dr*l*.5+u*.07; tip=base+dr*l+Vector((0,0,-.12))
        rings=[]
        for c,ww in((base,w),(mid,w*.8)): rings.append([bm.verts.new(c+s*ww*math.cos(q)+u*ww*.55*math.sin(q)) for q in(0,1.57,3.14,4.71)])
        t=bm.verts.new(tip)
        for i in range(4):
            j=(i+1)%4; bm.faces.new((rings[0][i],rings[0][j],rings[1][j],rings[1][i])); bm.faces.new((rings[1][i],rings[1][j],t))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return mesh(bm,m,'hair',parent)
SKINM=lambda k,c: mat('skin'+k,c,rough=.5)
class Char:
    def __init__(s,name,coat,trim,skin,hairc,badge,num,seed=1,elite=False,trim2=None,inner=None,simple=False,pads=False,bcol=None):
        C=mat(name+'coat',coat,rough=.5); T=mat(name+'trim',trim,1.9 if elite else 1.2); T2=mat(name+'trim2',trim2 or trim,1.9 if elite else 1.0)
        K=mat(name+'skin',skin,rough=.45); I=mat(name+'in',inner or tuple(c*.45 for c in coat),rough=.6); BK=mat('black',(.004,.004,.006),rough=.4)
        Wm=mat('eyewhite',(.95,.95,.98),.25); s.B=mat(name+'badge',bcol or trim,2.4 if elite else 1.6)
        s.eyeglow=mat(name+'eye',(.95,.95,1),.35)
        s.root=empty(name); s.body=empty(name+'body',(0,0,2),s.root)
        box((1.86,.96,2.0),(0,0,1),C,s.body); box((.5,.06,1.9),(0,-.49,1.02),I,s.body,.01)
        for x in(-.29,.29): box((.045,.05,2.0),(x,-.5,1.0),T,s.body,0)
        box((1.92,1.02,.2),(0,0,.12),BK,s.body,.03); box((.3,.08,.26),(0,-.53,.12),mat('buckle',(.5,.5,.55),metal=.8,rough=.3),s.body,.02)
        for sx in(-1,1):       # collar + back tail
            box((.62,.32,.42),(sx*.52,-.36,2.12),C,s.body,.03,(0,R(sx*8),0)); box((.62,.03,.035),(sx*.52,-.53,2.33),T2,s.body,0,(0,R(sx*8),0))
        box((1.5,.22,.5),(0,.4,2.14),C,s.body,.03)
        # badge
        g=empty('bd',(.58,-.52,1.35),s.body); disc(.34,(0,0,0),s.B,g,r0=.275,seg=6,rot=(R(90),R(30),0)); s.num=text(num,.34 if len(num)<3 else .22,(0,-.015,0),s.B,g,font=IMPACT)
        # head
        s.head=empty('head',(0,0,2.02),s.body)
        h=box((1.16,1.16,1.12),(0,0,.6),K,s.head,.2); h.modifiers['b'].segments=5
        s.eyes=[]; s.brow=[]
        for sx in(-1,1):
            e=empty('eye',(sx*.255,-.6,.66),s.head); s.eyes.append(e)
            disc(.225,(0,0,0),BK,e); disc(.195,(0,-.008,0),s.eyeglow,e); disc(.055,(-.03*sx,-.016,0),BK,e)
            if elite: box((.44,.05,.15),(0,-.004,.19),K,e,.01,(0,R(-sx*11),0)); box((.44,.06,.035),(0,-.008,.115),BK,e,0,(0,R(-sx*11),0))
            s.brow.append(box((.34,.05,.07),(sx*.26,-.62,.99),mat(name+'hair',hairc,rough=.45),s.head,.01,(0,R(-sx*(14 if elite else -4)),0)))
        s.mouth=box((.24,.03,.045),(0,-.59,.27),BK,s.head,.01)
        hair(mat(name+'hair',hairc,rough=.42),s.head,seed,n=110 if elite else 48,L=.66 if elite else .46)
        # limbs
        def limb(nm,x,z,arm):
            e=empty(nm,(x,0,z),s.body if arm else s.root)
            if arm:
                box((.98,1.0,1.55),(0,0,-.62),C,e,.05,taper=.94); box((1.02,1.04,.07),(0,0,-1.12),T,e,0); box((1.04,1.06,.2),(0,0,-1.3),I,e,.03)
                box((.8,.82,.36),(0,0,-1.62),K,e,.08)
                if not simple:
                    for q in range(4): box((.02,.42-.07*q,.055),(math.copysign(.5,x),0,-.25-.14*q),T2,e,0)
            else:
                box((.92,.94,1.98),(0,0,-1),I,e,.04); box((.94,.98,.3),(0,-.03,-1.86),BK,e,.04); box((.05,.05,1.6),(math.copysign(.42,x),-.48,-.85),T,e,0)
            return e
        s.armR=limb('aR',-1.44,1.88,1); s.armL=limb('aL',1.44,1.88,1); s.legR=limb('lR',-.47,2,0); s.legL=limb('lL',.47,2,0)
        for sx,l in((-1,s.legR),(1,s.legL)):       # split coat tails follow the legs
            box((.9,.1,1.15),(0,.52,-.5),C,l,.03,(R(7),0,0)); box((.1,1.0,1.1),(sx*.5,.02,-.48),C,l,.03,(0,R(-sx*6),0)); box((.9,.11,.05),(0,.6,-1.07),T,l,0)
        if pads:
            G=mat(name+'gold',(.9,.48,.05),.25,rough=.28,metal=.6)
            for e,sx in((s.armR,-1),(s.armL,1)):
                for q in range(3): box((1.24-.1*q,1.22,.16),(sx*(.06+.1*q),0,.26-.2*q),G,e,.04,(0,R(sx*(14+8*q)),0))
            box((.34,.06,.34),(0,.52,1.3),G,s.body,.02,(0,R(45),0))
        s.sword=None
    def give_sword(s,core,edge,name):
        e=empty('sw',(0,-.15,-1.62),s.armR); BK=mat('black',(0,0,0)); s.sword=e
        box((.16,.9,.16),(0,.1,0),BK,e,.03); box((.5,.12,.3),(0,-.4,0),mat(name+'guard',edge,2),e,.03)
        bm=bmesh.new(); L=4.3; w=.2
        P=[(0,-.45,-w),(0,-.45,w),(0,-.45-L*.85,w*.95),(0,-.45-L,w*1.9),(0,-.45-L*.8,-w*.8)]
        a=[bm.verts.new((-.045,p[1],p[2])) for p in P]; b=[bm.verts.new((.045,p[1],p[2])) for p in P]
        bm.faces.new(a); bm.faces.new(b[::-1])
        for i in range(5): j=(i+1)%5; bm.faces.new((a[i],a[j],b[j],b[i]))
        mesh(bm,core,'blade',e); box((.12,L*.86,.05),(0,-.45-L*.43,-w*.95),mat(name+'edge',edge,14),e,0)
    def pose(s,loc=(0,0,0),rot=0,lean=0,side=0,aR=(0,4),aL=(0,4),lR=0,lL=0,head=(0,0),drop=0,sword=True,scale=1,blink=False,tw=0):
        s.root.location=loc; s.root.rotation_euler=(0,0,R(rot)); s.root.scale=(scale,)*3
        s.body.location=(0,0,2-drop); s.body.rotation_euler=(R(lean),R(side),R(tw))
        s.armR.rotation_euler=(R(-aR[0]),R(aR[1]),0); s.armL.rotation_euler=(R(-aL[0]),R(-aL[1]),0)
        s.legR.location.z=s.legL.location.z=2-drop
        s.legR.rotation_euler.x=R(-lR); s.legL.rotation_euler.x=R(-lL); s.head.rotation_euler=(R(head[0]),0,R(head[1]))
        for e in s.eyes: e.scale.z=.08 if blink else 1
        if s.sword: hide(s.sword,not sword)
    def show(s,v): hide(s.root,not v)
def hrset(o,h):                                                    # write only real changes: each write makes Blender re-check the scene
    h=bool(h)
    if o.hide_render!=h: o.hide_render=h
def hide(o,h):
    if o.hide_render!=h or not o.children:
        o.hide_render=h
    for c in o.children: hide(c,h)
def flame_mat(name,col,hot,strength):
    m=D.materials.new(name); m.use_nodes=True; m.surface_render_method='DITHERED'; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
    tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.name='flow'; mp.inputs['Scale'].default_value=(1.5,1.5,.5)
    ns=N('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.5; ns.inputs['Detail'].default_value=3; ns.inputs['Distortion'].default_value=.9
    sp=N('ShaderNodeSeparateXYZ'); gr=N('ShaderNodeMath'); gr.operation='MULTIPLY_ADD'; gr.inputs[1].default_value=-.46; gr.inputs[2].default_value=.115
    ad=N('ShaderNodeMath'); ad.operation='ADD'; ad.name='amount'; st=N('ShaderNodeMapRange'); st.inputs[1].default_value=.44; st.inputs[2].default_value=.465
    hotr=N('ShaderNodeMapRange'); hotr.inputs[1].default_value=.60; hotr.inputs[2].default_value=.80
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*col,1); mx.inputs[7].default_value=(*hot,1)
    em=N('ShaderNodeEmission'); em.inputs[1].default_value=strength; tr=N('ShaderNodeBsdfTransparent'); ms=N('ShaderNodeMixShader'); out=N('ShaderNodeOutputMaterial')
    L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],ns.inputs['Vector']); L(tc.outputs['Generated'],sp.inputs[0]); L(sp.outputs[2],gr.inputs[0])
    L(ns.outputs[0],ad.inputs[0]); L(gr.outputs[0],ad.inputs[1]); L(ad.outputs[0],st.inputs[0]); L(ad.outputs[0],hotr.inputs[0]); L(hotr.outputs[0],mx.inputs[0])
    L(mx.outputs[2],em.inputs[0]); L(st.outputs[0],ms.inputs[0]); L(tr.outputs[0],ms.inputs[1]); L(em.outputs[0],ms.inputs[2]); L(ms.outputs[0],out.inputs[0])
    return m
class Aura:
    def __init__(s,name,col,hot,strength=2.2):
        s.m=flame_mat(name+'fl',col,hot,strength); s.root=empty(name)
        for r0,r1,h in((1.95,1.55,4.0),):
            bm=bmesh.new(); n=40; k=10; rows=[]
            for j in range(k+1):
                z=h*j/k; r=r0+(r1-r0)*(j/k)+.35*math.sin(j/k*3.14); rows.append([bm.verts.new((r*math.cos(2*math.pi*i/n),r*.85*math.sin(2*math.pi*i/n),z)) for i in range(n)])
            for j in range(k):
                for i in range(n): bm.faces.new((rows[j][i],rows[j][(i+1)%n],rows[j+1][(i+1)%n],rows[j+1][i]))
            mesh(bm,s.m,'fl',s.root,smooth=True)
        E=mat(name+'ring',col,2.6); 
        s.ring=empty('rg',(0,0,.04),s.root); disc(2.75,(0,0,0),E,s.ring,r0=2.66,seg=64,rot=(0,0,0)); disc(2.5,(0,0,0),E,s.ring,r0=2.3,seg=72,rot=(0,0,0),arc=lambda i:i%4<2); disc(2.05,(0,0,0),E,s.ring,r0=2.0,seg=60,rot=(0,0,0),arc=lambda i:i%15<9)
        l=D.lights.new(name+'L','POINT'); l.color=col; l.shadow_soft_size=1.5; s.l=D.objects.new(name+'L',l); s.l.location=(0,-1.8,1.0); link(s.l,s.root)
        s.st=Streaks(name,col,30)
    def set(s,on,loc=(0,0,0),t=0,power=1):
        hide(s.root,not on); s.root.location=loc; s.root.scale=(1,1,.75+.35*power); s.ring.rotation_euler.z=t*.9
        s.m.node_tree.nodes['flow'].inputs['Location'].default_value=(0,t*.35,-t*1.5); s.l.data.energy=380*power if on else 0
        s.st.set(on,loc,t,2.6,6.5*power,3.2)
class Streaks:
    def __init__(s,name,col,n=30):
        M=mat(name+'st',col,5,ecol=tuple(.12+.88*c for c in col)); rnd=random.Random(name); s.o=[]
        for i in range(n):
            o=box((.045,.045,rnd.uniform(.35,1.1)),(0,0,0),M,None,0); s.o.append((o,rnd.random()*6.28,rnd.random()**.5,rnd.random(),rnd.uniform(.6,1.4)))
    def set(s,on,loc,t,rad,H,sp):
        H=max(H,.2)
        for o,a,r,ph,v in s.o:
            hrset(o,not on)
            u=(ph+t*sp*v/H)%1; o.location=(loc[0]+math.cos(a+t*.3)*rad*(.45+.55*r),loc[1]+math.sin(a+t*.3)*rad*(.45+.55*r),loc[2]+u*H); k=min(1,(1-u)*2.5); o.scale=(k,k,k)
class Burst:
    """Impact: white-hot core, radial sparks, shock ring, debris."""
    def __init__(s,name,col,n=70,seed=3):
        rnd=random.Random(seed); M=mat(name+'bs',(1,1,1),18,ecol=tuple(.35+.65*c for c in col)); s.sp=[]; s.db=[]
        for i in range(n):
            d=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(.25,1))).normalized(); o=box((.05,.05,1),(0,0,0),M,None,0); o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); s.sp.append((o,d,rnd.uniform(.5,1.5)))
        X=mat('rock',(.10,.09,.13),rough=.9)
        for i in range(26):
            d=Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.uniform(.3,1.6))).normalized(); q=rnd.uniform(.12,.5); o=box((q,q*.8,q*.7),(0,0,0),X,None,.02); s.db.append((o,d,rnd.uniform(5,14),Vector((rnd.random(),rnd.random(),rnd.random()))*12))
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1); s.core=mesh(bm,mat(name+'core',(1,1,1),30,ecol=tuple(.7+.3*c for c in col)),'core',smooth=True)
        E=mat(name+'rg',(1,1,1),9,ecol=tuple(.5+.5*c for c in col)); s.ring=disc(1,(0,0,0),E,None,r0=.93,seg=80,rot=(0,0,0)); s.ring2=disc(1,(0,0,0),E,None,r0=.95,seg=80,rot=(R(80),0,R(25)))
        l=D.lights.new(name+'BL','POINT'); l.color=tuple(.5+.5*c for c in col); l.shadow_soft_size=1; s.l=link(D.objects.new(name+'BL',l))
    def set(s,u,loc,size=1,ground=True,debris=True):
        """u = seconds since impact (None/negative = hidden)"""
        on=u is not None and 0<=u<1.1; loc=Vector(loc)
        for o,d,v in s.sp:
            hrset(o,not on or u>.7)
            if on: r=size*v*7*(1-math.exp(-u*6)); k=max(0,1-u/.7); o.location=loc+d*r+Vector((0,0,-3*u*u)); o.scale=(k,k,size*v*3.4*k*(.35+min(1,u*8)))
        for o,d,v,w in s.db:
            hrset(o,not(on and debris))
            if on: p=loc+d*v*u*size; p.z=max(.15,p.z-9*u*u); o.location=p; o.rotation_euler=w*u
        hrset(s.core,not on or u>.22)
        if on: s.core.location=loc; q=size*(1.25*(1-u/.22) if u<.22 else 0)+.001; s.core.scale=(q,q,q)
        for r,z in((s.ring,1),(s.ring2,0)):
            hrset(r,not on or u>.5 or (z and not ground))
            if on: r.location=(loc.x,loc.y,.12) if z else loc; q=size*(1+9*(1-math.exp(-u*7)))*(1 if z else .55); r.scale=(q,q,q)
        s.l.location=loc+Vector((0,0,.5)); s.l.data.energy=9000*size*math.exp(-u*9) if on else 0
class Panel:
    """Floating system window with glitch-open."""
    def __init__(s,name,title,lines,col=(.05,.75,1),w=5.6,h=3.2,body=(.02,.12,.55)):
        s.root=empty(name); s.w=w; m=D.materials.new(name+'g'); m.use_nodes=True; m.surface_render_method='BLENDED'; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new
        e=N('ShaderNodeEmission'); e.inputs[0].default_value=(*body,1); e.inputs[1].default_value=1.1; t=N('ShaderNodeBsdfTransparent'); x=N('ShaderNodeMixShader'); x.inputs[0].default_value=.8; o=N('ShaderNodeOutputMaterial')
        nt.links.new(t.outputs[0],x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs[0])
        E=mat(name+'fr',col,5); H=mat(name+'hd',tuple(c*.55 for c in col),.9); Wt=mat('ptxt',(1,1,1),2.2)
        s.bg=box((w,.02,h),(0,.05,0),m,s.root,0)
        box((w-.24,.03,.55),(0,.02,h/2-.42),H,s.root,0)
        for z in(-h/2,h/2): box((w+.12,.06,.07),(0,0,z),E,s.root,0)
        for x_ in(-w/2,w/2): box((.07,.06,h),(x_,0,0),E,s.root,0)
        for x_ in(-w/2,w/2):
            for z in(-h/2,h/2): box((.34,.08,.14),(x_,-.01,z),E,s.root,0)
        text(title,.36,(0,-.02,h/2-.42),Wt,s.root); s.t=[text(l,sz,(0,-.03,z),mat('pt'+str(c),c,2.6),s.root) for l,sz,z,c in lines]
        rnd=random.Random(5); s.gl=[(box((rnd.uniform(.5,2),.03,rnd.uniform(.05,.12)),(0,0,0),E,s.root,0),rnd.uniform(-h/2,h/2),rnd.choice((-1,1)),rnd.uniform(0,.9)) for _ in range(12)]
        l=D.lights.new(name+'l','AREA'); l.color=col; l.size=w; s.l=link(D.objects.new(name+'l',l),s.root); s.l.location=(0,-.3,0); s.l.rotation_euler=(R(90),0,0)
    def set(s,u,loc=(0,0,0),rot=0,scale=1,t=0,glitch=0):
        on=u is not None and u>=0; hide(s.root,not on)
        if not on: s.l.data.energy=0; return
        a=min(1,u/.2); s.root.location=(loc[0],loc[1],loc[2]+.08*math.sin(t*2)); s.root.rotation_euler=(0,0,R(rot)); s.root.scale=(scale*min(1,.25+u*9),scale,scale*max(.02,(a-.35)/.65)); s.l.data.energy=260*a*scale
        g=max(glitch,1-u/.55); rnd=random.Random(int(t*30))
        for o in s.t: o.location.x=rnd.uniform(-.22,.22)*max(0,g)
        for o,z,sd,th in s.gl: o.hide_render=not g>th*.9; o.location=(sd*(s.w/2+rnd.uniform(-.2,.7)),-.02,z)

def merge(parent=None,skip=()):
    """Join meshes that share a parent (bevels baked) so the scene stays light."""
    import collections
    G=collections.defaultdict(list)
    for o in list(bpy.context.scene.objects):
        if o.type in('MESH','FONT') and o.name not in skip and not o.children: G[o.parent].append(o)
    for p,L in G.items():
        if len(L)<2: continue
        for o in bpy.context.selected_objects: o.select_set(False)
        for o in L: o.select_set(True)
        a=next((o for o in L if o.type=='MESH'),L[0]); bpy.context.view_layer.objects.active=a
        bpy.ops.object.convert(target='MESH'); bpy.ops.object.join()

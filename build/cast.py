"""Cast, creatures and props for 'I Was Born With a Broken Shadow'."""
from hero import *
def hair2(m,parent,seed,n,style):
    """Lock hair in different cuts: spiky, bob, long, curly."""
    r=random.Random(seed); bm=bmesh.new(); V=Vector
    for k in range(n):
        a=k*2.39996; h=r.random(); c,s=math.cos(a),math.sin(a); rad=math.sqrt(1-h*h*.9); p0=V((c*.52*rad,s*.52*rad+.05,.98+h*.36)); front=s<-.45
        if style=='spiky': d=V((c*.55+.12,s*.45-.1,.55+h*.5)).normalized()*r.uniform(.5,.8); p1=p0+d*.5+V((c,s,0))*.12; p2=p0+d
        elif style=='curly': d=V((c,s,.35+h)).normalized()*r.uniform(.22,.36); p1=p0+d+V((s,-c,.1))*.16; p2=p0+d*.9+V((s,-c,-.6))*.26
        else:
            L=(.95 if style=='bob' else 1.75)*r.uniform(.85,1.05); L=r.uniform(.36,.46)+h*.2 if front else L; q=.72 if front else .74
            p1=p0+V((c*.30,s*.30,-.05)); p2=V((c*q+(.12 if front else 0)*(1 if c>0 else -1),s*q+.05,p0.z-L*(1-.15*h)))
        lock(bm,p0,p1,p2,r.uniform(.10,.16) if style!='curly' else .13)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); mesh(bm,m,'hair',parent,smooth=True); box((1.2,1.12,.5),(0,.06,1.02),m,parent,.17)
class Kid(Char):
    def __init__(s,name,coat,trim,skin,hairc,style,seed=1,badge='',iris=None,simple=False,angry=False,**k):
        super().__init__(name,coat,trim,skin,hairc,name,badge or ' ',seed,True,simple=simple,**k)
        for o in [o for o in s.head.children if o.name.startswith('hair')]: D.objects.remove(o)
        hair2(mat(name+'hair',hairc,rough=.5),s.head,seed,70 if simple else 130,style)
        if not angry:                                       # friendly eyes: no slanted lids, soft raised brows
            for e in s.eyes:
                for o in list(e.children):
                    if o.name.startswith('box'): D.objects.remove(o)
            for b_,x in zip(s.brow,(-1,1)): b_.rotation_euler=(0,R(x*5),0); b_.location.z=1.02
        if not badge:
            for o in [o for o in s.body.children if o.name.startswith('bd')]:
                for q in list(o.children): D.objects.remove(q)
                D.objects.remove(o)
            s.num=None
    def face(s,mouth='flat',open_=0,wide=1):
        """Mouth: open_ 0..1 talks/shouts; wide opens the eyes."""
        s.mouth.scale=(1+.35*open_,1,1+5*open_) if mouth!='grin' else (1.9,1,1.5+4*open_)
        for e in s.eyes:
            if e.scale.z>.5: e.scale=(wide,1,wide)
def crown(parent,z=2.0):
    g=empty('crown',(0,.05,z),parent); M=mat('silver',(.78,.82,.92),.55,rough=.22,metal=.75); G=mat('crackglow',(.55,.35,1),5)
    for i in range(20):
        if i in(4,13): continue
        a=2*math.pi*i/20; box((.225,.08,.26),(math.cos(a)*.66,math.sin(a)*.66,0),M,g,.015,(0,0,a+R(90)))
        if i%4==2: box((.26,.08,.62 if i!=10 else .3),(math.cos(a)*.66,math.sin(a)*.66,.40 if i!=10 else .26),M,g,.01,(0,0,a+R(90)),taper=.05)
    for i in(4,13): a=2*math.pi*i/20; box((.05,.06,.34),(math.cos(a)*.66,math.sin(a)*.66,.02),G,g,0,(0,R(24),a+R(90)))
    return g
class Shadow(Hero):
    """Pitch-black copy of Noah with a thin violet edge, on a tilt so it can peel off the ground."""
    def __init__(s,name):
        super().__init__(name,shadow=True); s.tilt=empty(name+'tilt'); s.root.parent=s.tilt; s.crown=crown(s.head,1.95)
        for m in D.materials:
            if m.name.startswith(name) and 'lens' not in m.name:
                nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value=1; b.inputs['Base Color'].default_value=(.001,.001,.002,1)
                try: b.inputs['Specular IOR Level'].default_value=0
                except KeyError: pass
                f=nt.nodes.new('ShaderNodeLayerWeight'); f.inputs[0].default_value=.22; q=nt.nodes.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=1.1; q.name='rim'; nt.links.new(f.outputs['Facing'],q.inputs[0]); p=nt.nodes.new('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=2.4; nt.links.new(q.outputs[0],p.inputs[0]); nt.links.new(p.outputs[0],b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value=(.20,.07,.75,1)
    def put(s,up=1,loc=(0,0,0),rot=0,scale=1.25,eyes=0,cr=1,t=0,**k):
        """up 0 = flat on the floor behind him, 1 = standing."""
        s.show(True); s.pose((0,0,0),0,scale=scale,sword=False,**k); s.tilt.location=(loc[0],loc[1],loc[2]+.03); s.tilt.rotation_euler=(R(-90*(1-up)),0,R(rot)); s.tilt.rotation_mode='XYZ'; s.tilt.scale=(1,max(.02,min(1,up*3)),1) if up<.33 else (1,1,1)
        hide(s.mouth,True); hide(s.grit,True); n=next(n for n in s.lens.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); n.inputs['Emission Strength'].default_value=eyes
        hide(s.crown,cr<=0); s.crown.scale=(max(.01,cr),)*3; s.crown.location.z=1.95+.07*math.sin(t*2.4); s.crown.rotation_euler=(R(6*math.sin(t*1.7)),R(7*math.sin(t*1.3)),t*.8)
def flames(parent,loc,n,rad,L,m,seed,out=.5,up=.8):
    r=random.Random(seed); bm=bmesh.new(); c=Vector(loc)
    for k in range(n): a=k*2.39996; d=Vector((math.cos(a)*out,r.uniform(-.15,.55),math.sin(a)*out+up)).normalized(); p=c+Vector((math.cos(a)*rad,r.uniform(-.2,.5),math.sin(a)*rad)); l=L*r.uniform(.6,1.25); lock(bm,p,p+d*l*.5+Vector((math.cos(a),0,math.sin(a)))*.25*l,p+d*l+Vector((0,.25*l,.2*l)),L*.17)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return mesh(bm,m,'flames',parent,smooth=True)
class Lion:
    def __init__(s):
        A=mat('lfur',(.85,.13,.010),.30,rough=.7); B=mat('lfur2',(.95,.30,.03),.40); F=mat('lflame',(1,.07,.004),1.05); F2=mat('lflame2',(1,.24,.015),1.25); E=mat('leye',(1,.95,.6),12); K=mat('lblk',(.05,.008,.004)); T=mat('ltooth',(1,.95,.85),1.2)
        s.root=empty('lion'); s.b=empty('lb',(0,0,2.3),s.root); box((1.9,3.9,1.7),(0,.6,.3),A,s.b,.18); box((2.1,1.5,2.0),(0,-.9,.45),A,s.b,.2)
        flames(s.b,(0,.9,1.0),26,.6,1.0,F,3,.4,1.1)
        s.h=empty('lh',(0,-1.9,1.35),s.b); box((1.6,1.4,1.4),(0,-.1,.1),B,s.h,.16); box((.95,.7,.55),(0,-.95,-.05),B,s.h,.1); box((.42,.12,.22),(0,-1.31,.16),K,s.h,.04)
        for x in(-1,1): box((.42,.06,.17),(x*.43,-.82,.42),E,s.h,.01,(0,R(x*20),0)); box((.62,.1,.12),(x*.43,-.84,.58),F,s.h,.02,(0,R(x*22),0)); box((.42,.2,.45),(x*.6,.05,.95),B,s.h,.06); box((.10,.10,.30),(x*.32,-1.22,-.38),T,s.h,.01,taper=2.2)
        s.m=empty('mane',(0,.25,.1),s.h); flames(s.m,(0,0,0),60,.75,1.25,F,1,1,.25); flames(s.m,(0,-.25,0),44,.68,.8,F2,2,1,.2)
        s.j=empty('jaw',(0,-.45,-.32),s.h); box((.85,.75,.22),(0,-.42,-.06),B,s.j,.06); box((.6,.6,.04),(0,-.42,.06),K,s.j,0)
        s.l=[]
        for x,y in((-.62,-1.1),(.62,-1.1),(-.62,1.9),(.62,1.9)): e=empty('ll',(x,y,0),s.b); box((.62,.68,2.2),(0,0,-1.1),A,e,.1); box((.74,.95,.4),(0,-.14,-2.1),B,e,.1); s.l.append(e)
        s.t=empty('lt',(0,2.5,.7),s.b); tube([(0,0,0),(0,.8,.3),(0,1.4,1.1)],.13,A,s.t); flames(s.t,(0,1.45,1.15),16,.12,.8,F,5,.4,1)
        l=D.lights.new('lionL','POINT'); l.color=(1,.35,.05); l.shadow_soft_size=2; l.use_shadow=False; s.L=link(D.objects.new('lionL',l),s.root); s.L.location=(0,-3,4)
    def put(s,loc,rot=0,scale=1,t=0,roar=0,gait=0,crouch=0,look=0):
        hide(s.root,False); g=math.sin(t*9)*28*gait; s.root.location=loc; s.root.rotation_euler=(0,0,R(rot)); s.root.scale=(scale,)*3
        s.b.location.z=2.3-crouch*1.1+.06*math.sin(t*5); s.b.rotation_euler.x=R(-16*roar); s.h.rotation_euler=(R(-14*roar+22*crouch),R(4*math.sin(t*23)*roar),R(look)); s.j.rotation_euler.x=R(38*roar)
        for i,e in enumerate(s.l): e.rotation_euler.x=R((g if i in(0,3) else -g)+(16*roar if i<2 else 0)); e.scale.z=1-.5*crouch
        k=1+.09*math.sin(t*17)+.25*roar; s.m.scale=(k,1,k*(1+.05*math.sin(t*29))); s.m.rotation_euler.y=R(6*math.sin(t*11)); s.t.rotation_euler=(R(12*math.sin(t*4)),0,R(28*math.sin(t*3))); s.L.data.energy=230*scale*scale
    def off(s): hide(s.root,True); s.L.data.energy=0
def icons():
    """What Noah wished for: wolf, shield, hawk, in blue shadow-light."""
    B=mat('ico',(.03,.12,.5),1.0); C=mat('icoe',(.2,.65,1),4); w=empty('wolf'); b=empty('wb',(0,0,1.5),w); box((1,2.6,1),(0,.2,.1),B,b,.12); h=empty('wh',(0,-1.2,.7),b); box((.9,.9,.85),(0,-.1,.1),B,h,.1); box((.45,.7,.4),(0,-.75,-.05),B,h,.08)
    for x in(-1,1): box((.28,.14,.5),(x*.3,.1,.7),B,h,.02,taper=.1); box((.2,.04,.1),(x*.24,-.57,.22),C,h,0,(0,R(x*18),0))
    tube([(0,1.4,.3),(0,2.1,.5),(0,2.8,1.1)],[.12,.25,.03],B,b); wl=[]
    for x,y in((-.33,-.8),(.33,-.8),(-.33,1.2),(.33,1.2)): e=empty('wl',(x,y,-.2),b); box((.3,.36,1.35),(0,0,-.6),B,e,.06); wl.append(e)
    for z in(-.1,.4): box((1.02,2.4,.04),(0,.2,z),C,b,0)
    s=empty('shield'); bm=bmesh.new(); P=[(-1.3,1.5),(0,1.8),(1.3,1.5),(1.2,-.2),(0,-1.9),(-1.2,-.2)]
    f=[bm.verts.new((x,-.15,z)) for x,z in P]; g=[bm.verts.new((x,.15,z)) for x,z in P]; bm.faces.new(f); bm.faces.new(g[::-1]); [bm.faces.new((f[i],g[i],g[(i+1)%6],f[(i+1)%6])) for i in range(6)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); mesh(bm,B,'sb',s)
    tube([(x,-.17,z) for x,z in P],.08,C,s,8,True); box((.16,.08,2.6),(0,-.2,0),C,s,.02); box((1.7,.08,.16),(0,-.2,.5),C,s,.02)
    k=empty('hawk'); box((.8,2.0,.7),(0,0,0),B,k,.16); box((.6,.6,.6),(0,-1.2,.25),B,k,.12); box((.2,.4,.2),(0,-1.6,.15),C,k,.04); box((.9,.9,.1),(0,1.3,0),B,k,.03,taper=1); kw=[]
    for x in(-1,1): e=empty('kw',(x*.35,0,.2),k); box((2.6,1.1,.12),(x*1.3,.1,0),B,e,.04); box((1.2,.7,.1),(x*2.9,.3,0),B,e,.03,(0,0,R(-x*18))); box((2.6,.07,.14),(x*1.3,-.46,0),C,e,0); kw.append(e)
    return w,wl,s,k,kw
def bike(col,name):
    g=empty(name); M=mat(name+'f',col,.1,rough=.3,metal=.3); BK=mat('tyre',(.02,.02,.022),rough=.8); ME=mat('chrome',(.6,.62,.68),rough=.25,metal=.9); ws=[]
    for y in(-1.25,1.25):
        e=empty(name+'w',(0,y,.95),g); C=[(0,math.cos(a)*.86,math.sin(a)*.86) for a in [i*6.2832/28 for i in range(28)]]; tube(C,.10,BK,e,8,True); tube([Vector(p)*.88 for p in C],.035,ME,e,6,True)
        for i in range(8): box((.02,.02,1.55),(0,0,0),ME,e,0,(R(22.5*i),0,0))
        box((.05,.12,.2),(0,0,.6),mat('refl',(1,.3,.05),3),e,.01); ws.append(e)
    for a,b in(((0,1.25,.95),(0,.15,.75)),((0,.15,.75),(0,.55,1.9)),((0,1.25,.95),(0,.5,1.75)),((0,.5,1.75),(0,-.85,1.85)),((0,.15,.75),(0,-.85,1.7)),((0,-1.25,.95),(0,-.8,2.25))): tube([a,b],.065,M,g)
    tube([(-.55,-.6,2.35),(-.4,-.85,2.3),(.4,-.85,2.3),(.55,-.6,2.35)],.05,ME,g); box((.36,.7,.14),(0,.62,1.98),BK,g,.06); return g,ws
def chips(parent,loc=(0,-.35,-1.85)):
    g=empty('chips',loc,parent); R_=mat('bag',(.95,.10,.02),.35,rough=.3); Y=mat('bagy',(1,.75,.05),.8); box((.78,.3,1.05),(0,0,0),R_,g,.12); box((.82,.06,.12),(0,0,-.52),Y,g,.01); box((.5,.05,.34),(0,-.16,.05),Y,g,.02); text('HOT',.24,(0,-.2,.05),mat('bagt',(.6,.02,0),.3),g,font=IMPACT); return g
def phone(parent):
    """Crowd phone, reference style: dark slab, thin frame, blank white-hot screen."""
    g=empty('ph',(0,-.86,-1.72),parent); g.rotation_euler=(R(90),0,0); box((.74,.1,1.22),(0,0,0),mat('phb',(.01,.012,.02),rough=.3),g,.05); s=empty('pse',(0,0,0),g); W_=mat('phs',(.86,.97,1),5)
    for y in(.056,-.056): box((.62,.012,1.06),(0,y,0),W_,s,0)
    return g,s
def heroPhone(name,times,cards):
    """Reference lock screen: navy glass, glowing cyan frame, big clock, white message cards. Faces -Y."""
    g=empty(name); box((2.0,.16,3.0),(0,.08,0),mat('hpb',(.01,.015,.03),rough=.3),g,.08); lit=empty(name+'L',(0,0,0),g); C_=mat('hpc',(.10,.85,1),7); N_=mat('hpn',(.012,.07,.15),.55,rough=.4); Wc=mat('hpw',(.93,.96,1),1.0); K_=mat('hpk',(.02,.03,.08)); PK=mat('hpp',(1,.25,.5),.9); WT=mat('hpt',(1,1,1),2.6)
    box((1.86,.02,2.86),(0,-.012,0),N_,lit,0)
    for s_,l in(((.09,.06,3.0),(-.96,-.03,0)),((.09,.06,3.0),(.96,-.03,0)),((2.0,.06,.09),(0,-.03,1.46)),((2.0,.06,.09),(0,-.03,-1.46))): box(s_,l,C_,lit,0)
    T_=[]
    for q in times: e=empty(name+q,(0,-.04,1.02),lit); text(q,.46,(0,0,0),WT,e,font=IMPACT); T_.append(e)
    for i,(who,msg,z,h) in enumerate(cards):
        box((1.62,.03,h),(0,-.03,z),Wc,lit,.05); x=.2 if i==0 else 0
        if i==0: disc(.21,(-.56,-.05,z),PK,lit); text(who[0],.24,(-.56,-.08,z),mat('hpi',(1,1,1),1.5),lit,font=IMPACT)
        text(who,.25 if i==0 else .19,(x,-.06,z+h*.2),K_,lit); text(msg,min(.15,(1.16 if i==0 else 1.5)/(len(msg)*.66)),(x,-.06,z-h*.24),PK if i==0 else K_,lit)
    for m_ in(N_,Wc,PK,K_,WT):                                    # screen is self-lit only, so its own glow never washes the words out
        b_=next(n for n in m_.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs; b_['Base Color'].default_value=(0,0,0,1); b_['Roughness'].default_value=1; b_['Specular IOR Level'].default_value=0
    bits=[empty(name+'b%d'%i,(0,0,0),lit) for i in range(9)]; [box((.06,.06,.06),(0,0,0),C_,b,0) for b in bits]
    return g,lit,T_,bits
def cake():
    g=empty('cake'); P=mat('icing',(1,.55,.68),.25); W_=mat('cream',(1,.93,.85),.25); box((2.1,2.1,.7),(0,0,.35),W_,g,.2); box((2.16,2.16,.25),(0,0,.72),P,g,.1)
    for i in range(16): a=i*.3927; box((.2,.2,.3),(math.cos(a)*1.0,math.sin(a)*1.0,.55-.08*(i%2)),P,g,.08)
    for i in range(14): a=i*6.2832/14; r_=.72 if i%2 else .42; box((.09,.09,.55),(math.cos(a)*r_,math.sin(a)*r_,1.1),mat('cn%d'%(i%3),[(.2,.6,1),(1,.8,.2),(.6,.3,1)][i%3],.3),g,.01); box((.025,.025,.1),(math.cos(a)*r_,math.sin(a)*r_,1.42),mat('wick',(.03,.03,.03)),g,0)
    return g
def notebook(name,col):
    g=empty(name); box((1.3,1.7,.26),(0,0,0),mat(name+'c',col,.15,rough=.5),g,.03); box((1.24,1.72,.2),(.05,-.01,0),mat('paper',(.9,.86,.74),.1),g,0); return g
def guild(name):
    """Royal Guild soldier: silver armour, visor, white spear."""
    c=Char(name,(.50,.54,.62),(.75,.9,1),(.6,.62,.68),(.5,.52,.6),'g','G',3,True,inner=(.16,.18,.25),simple=True)
    A=mat('armor',(.72,.76,.86),.12,rough=.25,metal=.7); V=mat('visor',(.8,.95,1),10); box((1.34,1.34,1.3),(0,0,.66),A,c.head,.2); box((1.0,.06,.16),(0,-.69,.68),V,c.head,.02); box((.12,1.3,.4),(0,.05,1.4),V,c.head,.02)
    for e,x in((c.armR,-1),(c.armL,1)): box((1.2,1.25,.55),(x*.06,0,.1),A,e,.14)
    s=empty('spear',(0,-.1,-1.62),c.armR); box((.13,5.2,.13),(0,-.4,0),A,s,.02); box((.34,1.4,.12),(0,-3.6,0),V,s,.02,(R(0),0,0)); c.spear=s; return c

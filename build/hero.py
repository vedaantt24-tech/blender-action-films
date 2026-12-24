"""The user's character sheet, rebuilt on the kit skeleton: backwards cap, shaggy hair, shades, flame hoodie, chain, cargos, sneakers."""
from kit import *
from mathutils import noise
def tube(pts,r,m,parent,seg=8,closed=False,name='tube'):
    P=[Vector(p) for p in pts]; n=len(P); rr=r if isinstance(r,(list,tuple)) else [r]*n; bm=bmesh.new(); R_=[]; up=Vector((.13,.21,.97))
    for i,p in enumerate(P):
        a=P[(i-1)%n] if closed or i else p; b=P[(i+1)%n] if closed or i<n-1 else p; d=(b-a).normalized(); s=d.cross(up)
        if s.length<.05: s=d.cross(Vector((1,0,0)))
        s.normalize(); u=s.cross(d); R_.append([bm.verts.new(p+(s*math.cos(q*6.2832/seg)+u*math.sin(q*6.2832/seg))*rr[i]) for q in range(seg)])
    for i in range(n if closed else n-1):
        for q in range(seg): bm.faces.new((R_[i][q],R_[i][(q+1)%seg],R_[(i+1)%n][(q+1)%seg],R_[(i+1)%n][q]))
    if not closed: bm.faces.new(R_[0][::-1]); bm.faces.new(R_[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return mesh(bm,m,name,parent,smooth=True)
def arcp(p0,c,p1,n=12): p0,c,p1=map(Vector,(p0,c,p1)); return [p0*(1-t)**2+c*2*t*(1-t)+p1*t*t for t in [i/(n-1) for i in range(n)]]
def blades(L,put,m,parent):
    """Tribal decal: each blade = (start, bend, end, width) in 2D, tapered to points; put() maps 2D to the surface."""
    bm=bmesh.new()
    for a,c,b,w in L:
        n=12; P=[(1-t)**2*Vector(a)+2*t*(1-t)*Vector(c)+t*t*Vector(b) for t in [i/n for i in range(n+1)]]; l=[];r=[]
        for i,p in enumerate(P):
            d=(P[min(n,i+1)]-P[max(0,i-1)]).normalized(); s=Vector((-d.y,d.x)); t=i/n; h=w*(math.sin(math.pi*t**.6)**.9)*.5+.002; l.append(bm.verts.new(put(*(p+s*h)))); r.append(bm.verts.new(put(*(p-s*h))))
        for i in range(n): bm.faces.new((l[i],l[i+1],r[i+1],r[i]))
    return mesh(bm,m,'decal',parent)
FL=[((.0,-.62),(-.20,.05),(.05,.66),.17),((.02,-.60),(-.42,-.25),(-.24,.34),.13),((.0,-.60),(.42,-.28),(.26,.24),.14),((.0,-.66),(-.34,-.52),(-.42,-.12),.10),((.0,-.66),(.34,-.52),(.43,-.18),.10),((.05,-.25),(.22,.05),(.13,.40),.09)]
CL=[((.0,-.42),(.16,.0),(-.05,.44),.11),((.04,-.22),(.24,.02),(.17,.34),.08),((.02,-.36),(.24,-.22),(.26,.08),.07)]
EM=[((0,0),(.05,.2),(.10,.40),.12),((0,0),(-.12,.14),(-.33,.20),.11),((0,0),(-.16,-.08),(-.36,-.22),.10),((0,0),(-.04,-.2),(-.10,-.42),.12),((0,0),(.12,-.12),(.20,-.30),.10),((0,0),(.18,.0),(.36,.10),.09),((-.14,.14),(.26,.22),(.12,-.16),.09),((.24,-.12),(.32,-.08),(.40,-.02),.07)]
def outline(pts,c,k,put,m,parent):
    """Traced tribal print: '*' points stay razor sharp, the rest are rounded."""
    P=[(Vector(((x-c[0])/k,(c[1]-y)/k)),t) for x,y,t in pts]
    for _ in range(3):
        Q=[]; n=len(P)
        for i,(p,t) in enumerate(P):
            if t: Q.append((p,t)); continue
            Q+=[(p.lerp(P[i-1][0],.25),0),(p.lerp(P[(i+1)%n][0],.25),0)]
        P=Q
    from mathutils.geometry import tessellate_polygon
    bm=bmesh.new(); v=[bm.verts.new(put(p.x,p.y)) for p,_ in P]
    for t in tessellate_polygon([[Vector((p.x,p.y,0)) for p,_ in P]]):
        try: bm.faces.new([v[i] for i in t])
        except ValueError: pass
    return mesh(bm,m,'print',parent)
FLAME=[(495,328,1),(487,309,0),(476,302,0),(469,288,1),(478,294,0),(485,299,0),(482,286,0),(473,278,0),(471,260,1),(479,273,0),(487,281,0),(489,264,0),(485,251,0),(496,234,1),(494,250,0),(501,264,0),(502,283,0),(508,272,0),(508,256,1),(515,272,0),(509,288,0),(502,297,0),(512,291,0),(518,280,1),(515,300,0),(503,309,0)]
EMB=[(138,1143,1),(140,1161,0),(160,1147,1),(148,1166,0),(164,1166,1),(151,1177,0),(153,1184,0),(142,1187,0),(148,1203,1),(136,1190,0),(129,1217,1),(130,1190,0),(115,1199,1),(125,1181,0),(117,1167,1),(131,1170,0)]
def lock(bm,p0,p1,p2,w,th=.45):
    p0,p1,p2=map(Vector,(p0,p1,p2)); out=Vector((p0.x,p0.y,0)).normalized() if abs(p0.x)+abs(p0.y)>.01 else Vector((0,-1,0)); R_=[]
    for t in(0,.17,.34,.51,.68,.85):
        p=p0*(1-t)**2+p1*2*t*(1-t)+p2*t*t; d=((p1-p0)*(1-t)+(p2-p1)*t).normalized(); s=d.cross(out); s=(s if s.length>.05 else Vector((1,0,0))).normalized(); u=s.cross(d); k=w*(.8+.7*t-1.25*t*t)
        R_.append([bm.verts.new(p+s*k*math.cos(q)+u*k*th*math.sin(q)) for q in(0,1.0472,2.0944,3.1416,4.1888,5.236)])
    e=bm.verts.new(p2)
    for a,b in zip(R_,R_[1:]):
        for i in range(6): bm.faces.new((a[i],a[(i+1)%6],b[(i+1)%6],b[i]))
    for i in range(6): bm.faces.new((R_[-1][i],R_[-1][(i+1)%6],e))
class Hero(Char):
    def __init__(s,name,shadow=False):
        q=(.004,.003,.014); mk=lambda n,c,*a,**k: mat(name+n,q if shadow else c,*a,**k)
        C=mk('cloth',(.016,.016,.019),rough=.62); C2=mk('cloth2',(.030,.030,.035),rough=.6); TE=mk('tee',(.009,.009,.011),rough=.75); P=mk('pant',(.020,.020,.023),rough=.7); K=mk('skin',(.80,.47,.29),rough=.5); H=mk('hair',(.012,.012,.015),rough=.5)
        W=mk('white',(.86,.87,.90),0 if shadow else .22,rough=.6); ME=mk('metal',(.62,.63,.68),rough=.25,metal=.9); BK=mk('blk',(.006,.006,.008),rough=.5)
        s.lens=mat(name+'lens',(.6,.85,1) if shadow else (.004,.004,.006),16 if shadow else .001,rough=.06,ecol=(.6,.85,1) if shadow else (.03,.28,1))
        s.root=empty(name); b=s.body=empty(name+'body',(0,0,2),s.root); s.eyes=[]; s.sword=None
        # torso: tee, open hoodie, hem, zip teeth
        box((1.8,.92,1.98),(0,.03,1.0),TE,b,.06); box((1.88,.72,1.96),(0,.16,1.0),C,b,.07)
        for x in(-1,1):
            bm=bmesh.new(); pr=[(.94,.04),(.94,1.98),(.36,1.98),(.27,1.45),(.34,.8),(.47,.04)]
            f=[bm.verts.new((x*a,-.52,z)) for a,z in pr]; g=[bm.verts.new((x*a,-.2,z)) for a,z in pr]; bm.faces.new(f); bm.faces.new(g[::-1])
            for i in range(6): j=(i+1)%6; bm.faces.new((f[i],g[i],g[j],f[j]))
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=mesh(bm,C,'panel',b); mo=o.modifiers.new('b','BEVEL'); mo.width=.05; mo.segments=3
            for i in range(26): z=.08+1.3*i/26; e=.47-.13*(z/.8) if z<.8 else .34-.07*(z-.8)/.65; box((.028,.03,.028),(x*(e-.01),-.535,z),W,b,0)
            blades(CL,lambda u,v,x=x:(x*(.60+u*.9),-.528,1.36+v*.8),W,b)
            tube([(x*.33,-.55,1.86),(x*.36,-.575,1.5),(x*.35,-.57,1.02)],.026,W,b); box((.06,.05,.1),(x*.35,-.57,.98),W,b,.01)
        box((1.94,1.08,.16),(0,.0,.06),C2,b,.05)
        outline(EMB,(138,1180),70,lambda u,v:(u*.74,-.447,1.0+v*.92),W,b); blades([((-.16,.02),(.10,.34),(.12,-.04),.05),((-.14,-.02),(.02,-.10),(.13,-.02),.045),((-.02,.22),(-.05,.05),(-.09,-.26),.045)],lambda u,v:(u*.74,-.452,1.0+v*.92),TE,b)
        # chain + pendant
        N_=arcp((-.34,-.50,2.02),(0,-.52,.98),(.34,-.50,2.02),25)
        for i,p in enumerate(N_):
            d=(N_[min(24,i+1)]-N_[max(0,i-1)]).normalized(); n=Vector((0,-1,0)); sd=d.cross(n); tw=.9 if i%2 else .35
            tube([p+d*.042*math.cos(a)+(sd*tw+n*(.35 if i%2 else .9))*.024*math.sin(a) for a in [k*.7854 for k in range(8)]],.0095,ME,b,5,True)
        tube([(x,-.53,z) for x,z in((-.055,1.46),(.055,1.46),(.055,1.29),(-.055,1.29))],.016,ME,b,6,True)
        # hood: thick collar roll + draped bag on the back
        tube([(-.36,-.50,1.66),(-.50,-.46,1.90),(-.66,-.22,2.08),(-.66,.16,2.14),(-.42,.46,2.14),(0,.56,2.13),(.42,.46,2.14),(.66,.16,2.14),(.66,-.22,2.08),(.50,-.46,1.90),(.36,-.50,1.66)],[.05,.12,.16,.18,.2,.21,.2,.18,.16,.12,.05],C,b,12)
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=28,v_segments=16,radius=1)
        for v in bm.verts: k=min(1,max(0,(v.co.z+1)/2)); v.co=Vector((v.co.x*(.30+.52*k**.6),v.co.y*.30+.56,v.co.z*.66+1.56))
        mesh(bm,C2,'hood',b,smooth=True); tube([(-.62,.60,2.02),(-.44,.86,1.50),(0,.90,1.08),(.44,.86,1.50),(.62,.60,2.02)],.02,C,b)
        # head, shades, smirk
        h=s.head=empty('head',(0,0,2.02),b); o=box((1.16,1.14,1.12),(0,0,.6),K,h,.17); o.modifiers['b'].segments=6; box((.62,.6,.3),(0,0,.0),K,h,.05); tube([(.44*math.cos(a),.44*math.sin(a),.0) for a in [i*.349 for i in range(18)]],.09,TE,h,8,True)
        for x in(-1,1):
            pr=[(.025,.735),(.56,.765),(.545,.60),(.44,.505),(.16,.515),(.05,.62)]; bm=bmesh.new(); f=[bm.verts.new((x*a,-.66+.07*(a/.56)**2,z)) for a,z in pr]; g=[bm.verts.new((x*a,-.56,z)) for a,z in pr]; bm.faces.new(f); bm.faces.new(g[::-1])
            for i in range(6): j=(i+1)%6; bm.faces.new((f[i],f[j],g[j],g[i]))
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=mesh(bm,s.lens,'lens',h); mo=o.modifiers.new('b','BEVEL'); mo.width=.014; mo.segments=2
            box((.05,.62,.09),(x*.595,-.29,.71),BK,h,.015); box((.035,.02,.05),(x*.52,-.605,.725),ME,h,.005)
        box((.12,.06,.06),(0,-.63,.72),BK,h,.015); 
        s.mouth=tube([(x,-.578,.255+.09*(abs(x)/.18)**2+.05*x) for x in [-.18+.03*i for i in range(13)]],[.008,.013,.016,.018,.018,.018,.018,.018,.018,.018,.016,.013,.008],BK,h,8)
        s.grit=empty('grit',(0,-.578,.27),h); box((.30,.03,.10),(0,0,0),BK,s.grit,.02); box((.25,.03,.055),(0,-.006,0),W,s.grit,.005)
        # cap, worn backwards
        cp=empty('cap',(0,.07,.94),h); cp.rotation_euler=(R(-9),R(5),0); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=36,v_segments=20,radius=1); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-.08],context='VERTS')
        X,Y,Z=.70,.74,.66
        for v in bm.verts: v.co=Vector((v.co.x*X,v.co.y*Y,math.copysign(abs(v.co.z)**.85,v.co.z)*Z))
        mesh(bm,C2,'dome',cp,smooth=True); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=.065); mesh(bm,C,'btn',cp,(0,0,.66),True)
        for a in range(6): a=R(60*a+30); tube([(math.cos(a)*math.cos(e)*X*1.004,math.sin(a)*math.cos(e)*Y*1.004,math.sin(e)**.85*Z*1.004) for e in [i*1.5/9+.02 for i in range(10)]],.009,C,cp,5)
        tube([(X*1.01*math.cos(a),Y*1.01*math.sin(a),-.03) for a in [i*6.2832/40 for i in range(40)]],.035,C,cp,8,True)
        bm=bmesh.new(); G=[]                                    # brim over the neck
        for i in range(17):
            u=i/8-1; a=R(90+64*u); G.append([bm.verts.new((X*math.cos(a)*(1+.10*v),Y*math.sin(a)+v*.62*(1-.45*u*u),-.03-.20*v-.13*u*u*v-.10*u*u)) for v in [k/6 for k in range(7)]])
        for a,b_ in zip(G,G[1:]):
            for k in range(6): bm.faces.new((a[k],b_[k],b_[k+1],a[k+1]))
        o=mesh(bm,C2,'brim',cp,smooth=True); mo=o.modifiers.new('s','SOLIDIFY'); mo.thickness=.05
        tube([(X*1.04*math.cos(R(a)),Y*1.06*math.sin(R(a)),.15) for a in range(-100,-16,7)],.05,C,cp,8); o=box((.13,.05,.15),(.47,-.60,.15),ME,cp,.012,(0,0,R(38))); box((.07,.055,.03),(.48,-.615,.15),BK,cp,.004,(0,0,R(38)))
        # hair: skirt of locks under the cap, long fringe, tuft breaking out over the strap
        r=random.Random(11); bm=bmesh.new(); V=Vector
        for k in range(170):
            a=k*2.39996; c,si=math.cos(a),math.sin(a); 
            if si<-.62: continue
            l=r.uniform(.40,.72)*(1 if si<.3 else .85); z=r.uniform(.74,.93); o_=r.uniform(.05,.26); p0=V((c*.60,si*.60+.03,z)); p2=V((c*(.66+o_),si*(.66+o_)+.03,z-l+.02)); p1=(p0+p2)/2+V((c,si,0))*r.uniform(.05,.16)
            lock(bm,p0,p1,p2+V((r.uniform(-.09,.09),r.uniform(-.09,.09),r.uniform(0,.1))),r.uniform(.065,.105))
        for k in range(69):                                     # fringe
            x=-.62+1.24*(k%23)/22+r.uniform(-.03,.03); z=(r.uniform(1.10,1.34) if x<.12 else r.uniform(.94,1.02)) if k%46<23 else r.uniform(.96,1.12 if x<.2 else 1.0); sw=-.16+.30*x+r.uniform(-.10,.08); e=.72+.02*r.random()-.24*max(0,abs(x)-.36)/.26-r.uniform(-.06,.07)
            lock(bm,(x*.72,-.50,z),(x*.95+sw*.2,-.80,z-.05),(x+sw,-.70-.03*r.random(),e),r.uniform(.06,.10))
        for k in range(52):                                     # tuft
            x=r.uniform(-.56,.12); z=r.uniform(1.16,1.50)-.22*abs(x); up_=r.uniform(-.25,.24); p0=V((x*.8,-.36,z)); lock(bm,p0,p0+V((-.10,-.30,.16+up_*.4)),p0+V((r.uniform(-.58,-.12),-.32-r.uniform(0,.16),up_-.10)),r.uniform(.055,.095))
        for k in range(12): lock(bm,(.57,-.50+.03*k,r.uniform(.98,1.08)),(.70,-.62+.03*k,.94),(.66+r.uniform(-.05,.1),-.62+.035*k,r.uniform(.60,.76)),r.uniform(.06,.09))
        for k in range(16): a=R(195+r.uniform(-28,28)); p0=V((math.cos(a)*.60,math.sin(a)*.60,r.uniform(1.0,1.4))); lock(bm,p0,p0+V((-.22,-.04,.12)),p0+V((-r.uniform(.24,.42),-r.uniform(0,.2),r.uniform(-.28,.08))),r.uniform(.07,.11))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); mesh(bm,H,'hair',h,smooth=True); box((1.21,1.02,.52),(0,.10,.92),mk('hairin',(.008,.008,.010),rough=.8),h,.16); box((1.19,1.175,.40),(0,-.005,1.0),mk('hairin',(.008,.008,.010),rough=.8),h,.15)
        # arms
        def arm(nm,sx):
            e=empty(nm,(sx*1.44,0,1.88),b); box((.98,.98,1.50),(0,0,-.55),C,e,.07); box((1.02,1.02,.2),(0,0,-1.25),W,e,.045); box((.86,.86,.42),(0,0,-1.52),K,e,.07)
            outline(FLAME,(494,281),94,lambda u,v:(sx*.498,-u*1.45,-.55+v*1.12),W,e); blades([((.0,-.3),(.2,-.1),(.30,.30),.10),((.05,-.2),(-.04,.05),(.10,.34),.08),((0,-.3),(.32,-.24),(.40,.05),.07)],lambda u,v:(sx*(.06+u),-.497,-.30+v),W,e); blades([((.0,-.3),(.2,-.1),(.30,.30),.10),((.05,-.2),(-.04,.05),(.10,.34),.08)],lambda u,v:(sx*(.06+u),.497,-.30+v),W,e); return e
        s.armR=arm('aR',-1); s.armL=arm('aL',1)
        # cargos + sneakers
        def leg(nm,sx):
            e=empty(nm,(sx*.47,0,2),s.root); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=9,use_grid_fill=True)
            for v in bm.verts:
                k=.5-v.co.z; w=.92+.16*k; p=V((v.co.x*w,v.co.y*(.96+.14*k),-1.66*k)); n=noise.noise(V((p.x*2+sx*5,p.y*2,p.z*3.2)))*.05+math.sin(p.z*17+p.x*3+sx)*.018*max(0,k-.45)*2; p.x+=n*(1 if v.co.x>0 else -1)*(abs(v.co.x)>.45); p.y+=n*(1 if v.co.y>0 else -1)*(abs(v.co.y)>.45); v.co=p
            o=mesh(bm,P,'pant',e,smooth=True); mo=o.modifiers.new('b','BEVEL'); mo.width=.07; mo.segments=3
            for z,h_ in((-.58,.46),(-1.22,.42)):
                box((.13,.60,h_),(sx*.54,-.02,z),P,e,.04); box((.16,.64,.13),(sx*.55,-.02,z+h_/2-.05),C2,e,.03); box((.05,.09,h_+.06),(sx*.625,-.12,z),C,e,.01); tube([(sx*.655,-.12+a,z+c) for a,c in((-.06,-.05),(.06,-.05),(.06,.07),(-.06,.07))],.013,ME,e,5,True)
                box((.18,.12,h_*.8),(sx*.43,-.51,z),P,e,.03); tube([(sx*.43+a,-.585,z+c) for a,c in((-.05,-.04),(.05,-.04),(.05,.06),(-.05,.06))],.012,ME,e,5,True)
            if sx>0: tube([(-.1,-.53,-.02),(-.06,-.60,-.5),(.02,-.60,-.98)],.035,C2,e,6); box((.13,.04,.08),(-.05,-.61,-.45),ME,e,.01); tube([(.16,-.54,-.02),(.10,-.60,-.35),(-.03,-.59,-.55)],.025,C2,e,6)
            else: blades([((.04,-.12),(.02,-.4),(-.02,-.72),.045)],lambda u,v:(u+.08,-.555,v),W,e)
            box((1.0,1.56,.18),(0,-.25,-1.91),W,e,.075); box((.93,1.44,.36),(0,-.22,-1.68),BK,e,.13); box((.60,.42,.09),(0,-.62,-1.51),C2,e,.05,(R(14),0,0)); box((.80,.12,.12),(0,-.88,-1.60),W,e,.05,(R(38),0,0))
            for i in range(3): box((.46,.05,.03),(0,-.78+.10*i,-1.47+.012*i),W,e,.012,(0,0,R(9*(-1)**i)))
            box((.955,.11,.30),(0,-.42,-1.72),W,e,.03,(R(-34),0,0)); return e
        s.legR=leg('lR',-1); s.legL=leg('lL',1)
        box((1.84,1.0,.14),(0,0,-.03),BK,b,.03); tube([(a,-.52,z) for a,z in((-.12,-.08),(.12,-.08),(.12,.03),(-.12,.03))],.018,ME,b,6,True)
    def face(s,grit,power=0):
        hide(s.mouth,grit); hide(s.grit,not grit)
        n=next(n for n in s.lens.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); n.inputs['Emission Strength'].default_value=power
    def pose(s,*a,**k):
        super().pose(*a,**k)                                    # shoulders slide in as an arm lifts sideways, so no gap opens
        for e,x in((s.armR,-1),(s.armL,1)): e.location.x=x*(1.44-.46*abs(math.sin(e.rotation_euler.y)))

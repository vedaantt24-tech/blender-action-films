"""Nine locations. Each is one hidden/shown empty at the origin."""
from base import *
SETS={}
def newset(n): SETS[n]=empty('set_'+n); return SETS[n]
rnd=random.Random(4)
wm=[mat('hw%d'%i,(1,.72,.34),3.2) for i in range(6)]; LAMP=mat('lampg',(1,.8,.45),12); DK=mat('dark',(.02,.02,.03)); WD=mat('wood',(.30,.14,.06),rough=.6); WD2=mat('wood2',(.45,.24,.11),rough=.6); WH=mat('wht',(.78,.78,.80),rough=.6); STL=mat('steel',(.45,.47,.52),rough=.3,metal=.7)
def tree(x,y,p,h=5):
    box((.7,.7,h),(x,y,h/2),WD,p,.05); 
    for dx,dy,dz,q in((0,0,.6,3.4),(1,.5,-.5,2.2),(-1.1,-.3,-.2,2.3),(.2,-.6,2.0,2.2)): box((q,q,q*.8),(x+dx,y+dy,h+dz),mat('leaf%d'%(int(q*10)%2),(.05,.28,.10) if q>2.25 else (.08,.38,.14),rough=.8),p,.25)
# --- street
g=newset('street'); box((13,160,1),(0,20,-.5),brickmat('road',(.10,.10,.14),(.115,.115,.155),(.09,.09,.13),6,6,.03,off=0,rough=.5),g,0)
for y in range(-50,95,6): box((.3,2.6,.02),(0,y,.01),mat('dash',(.8,.75,.5),.2),g,0)
for sx in(-1,1):
    box((8,160,.6),(sx*10.4,20,0),brickmat('pave',(.30,.29,.36),(.34,.33,.40),(.2,.2,.26),2.5,2.5,.05,off=0),g,.05); box((30,160,.5),(sx*29,20,.02),mat('grass',(.07,.26,.09),rough=.9),g,0)
    for i,y in enumerate(range(-30,90,19)):
        c=[(.55,.24,.17),(.22,.34,.52),(.62,.50,.30),(.34,.24,.46)][(i+(sx>0))%4]; X=sx*21
        box((12,13,10),(X,y,5),mat('hs%d'%((i+(sx>0))%4),c,rough=.8),g,.06); box((14,15,5),(X,y,12.4),mat('roof',(.13,.08,.12),rough=.8),g,.05,taper=.25); box((2.4,2,4),(X+sx*2,y+3,14),mat('chim',(.35,.13,.10)),g,.05)
        for q,(dy,z) in enumerate(((-3.8,3.4),(3.8,3.4),(-3.8,7.6),(3.8,7.6),(0,7.6))): m=wm[(i*2+q+(sx>0))%6]; box((.12,2.2,2.0),(X-sx*6.02,y+dy,z),m,g,0); box((.2,2.5,.2),(X-sx*6.05,y+dy,z-1.1),WH,g,.02); box((.16,.12,2.0),(X-sx*6.08,y+dy,z),WH,g,0); box((.16,2.2,.12),(X-sx*6.08,y+dy,z),WH,g,0)
        box((.3,2.4,4.4),(X-sx*6.0,y,2.4),mat('hdoor',(.45,.07,.06)),g,.04); box((2.2,3.4,.4),(X-sx*7,y,.4),WH,g,.05); tree(sx*17.3+sx*.2,y+9.4,g)
    for y in range(-22,90,22): box((.28,.28,8.5),(sx*7.3,y,4.2),DK,g,0); box((2.0,.35,.2),(sx*6.5,y,8.4),DK,g,0); box((1.2,.3,.12),(sx*6,y,8.25),LAMP,g,0)
# --- single big lamp for rule one
g=newset('lamp'); box((60,60,1),(0,0,-.5),brickmat('road2',(.07,.07,.11),(.08,.08,.12),(.045,.045,.07),4,4,.05,off=0,rough=.45),g,0); box((.4,.4,11),(2.6,3,5.5),DK,g,.05); box((3,.4,.3),(1.4,3,11),DK,g,.03); box((1.8,.7,.3),(0,3,10.8),LAMP,g,.03); disc(3.6,(0,3,.02),mat('pool',(1,.75,.38),.55),g,seg=48,rot=(0,0,0)); box((60,1,7),(0,16,3),brickmat('bw',(.13,.07,.12),(.16,.08,.13),(.06,.04,.08),2,.9,.06),g,0)
# --- garage
g=newset('garage'); box((22,24,1),(0,0,-.5),mat('gfl',(.30,.28,.30),rough=.6),g,0); PEG=brickmat('peg',(.42,.28,.17),(.45,.30,.18),(.30,.19,.11),1.2,1.2,.05,off=0)
box((22,.6,14),(0,10,7),PEG,g,0); [box((.6,24,14),(x,0,7),mat('gw',(.40,.42,.50),rough=.8),g,0) for x in(-11,11)]
box((13,2.2,.4),(2,8.6,3.4),WD2,g,.05); [box((.5,2,3.2),(x,8.6,1.6),WD,g,.03) for x in(-4,8)]; box((2.2,1.4,1.4),(6,8.6,4.3),mat('tbox',(.75,.06,.04),rough=.4),g,.08)
for i,x in enumerate((-2,-.8,.5,1.8,3.2,4.6)): box((.22,.12,1.6+.3*(i%3)),(x,9.6,7.2),STL,g,.03,(0,R(8*(-1)**i),0)); box((.6,.14,.4),(x,9.55,8.1+.15*(i%3)),STL if i%2 else mat('redh',(.7,.08,.04)),g,.05)
for x in(-7,7): box((3.6,.1,.3),(x*.6,9.6,11.2),mat('tubel',(1,.93,.8),7),g,0)
box((5,3,.3),(-7.6,8,6),WD2,g,.03); [box((1.4,1.4,1.3),(-9+i*1.6,8,6.9),mat('bx%d'%i,c),g,.05) for i,c in enumerate(((.6,.4,.2),(.2,.35,.6),(.65,.5,.15)))]
# --- home (kitchen + front room, big front window in the back wall)
g=newset('home'); box((22,24,1),(0,0,-.5),brickmat('hfl',(.42,.25,.15),(.48,.29,.17),(.25,.14,.08),6,1.1,.04),g,0); WL=mat('hwall',(.46,.40,.50),rough=.85)
box((9,.6,13),(-6.5,10,6.5),WL,g,0); box((5,.6,13),(8.5,10,6.5),WL,g,0); box((8,.6,2.4),(2,10,1.2),WL,g,0); box((8,.6,4),(2,10,11),WL,g,0); [box((.6,24,13),(x,0,6.5),WL,g,0) for x in(-11,11)]
for x in(-2,6): box((.4,.9,7),(x,9.8,5.7),WH,g,.03)
for z in(2.3,9.1): box((8.5,1.0,.35),(2,9.8,z),WH,g,.03)
box((3.6,3,8),(-8,8,4),mat('fridge',(.55,.66,.72),.02,rough=.3),g,.2); box((3.7,.1,.12),(-8,6.47,5.4),DK,g,0); [box((.18,.25,1.5),(-6.7,6.4,z),STL,g,.05) for z in(4.2,6.6)]
box((4,2.4,3.3),(-4,8.6,1.65),mat('cab',(.20,.30,.42)),g,.06); box((4.2,2.6,.25),(-4,8.6,3.4),WH,g,.04); box((3.8,1.4,2.6),(-4,9,10),mat('cab',(.2,.3,.42)),g,.05)
TB=empty('table',(3.6,1.5,0)); box((5,3.4,.3),(0,0,3),WD2,TB,.08); [box((.35,.35,2.9),(x,y,1.45),WD,TB,.03) for x in(-2.1,2.1) for y in(-1.3,1.3)]; TB.parent=g
box((3,.1,1.8),(-3.8,9.62,7.2),mat('frame',(.12,.07,.05)),g,.04)
# --- door (Guild kicks it in)
g=newset('door'); box((22,16,1),(0,-5,-.5),mat('hfl2',(.30,.17,.10)),g,0); [box((8,.6,13),(x,3,6.5),WL,g,0) for x in(-6.2,6.2)]; box((4.6,.6,5),(0,3,10.4),WL,g,0); [box((.35,.9,8),(x,3,4),WH,g,.03) for x in(-2.3,2.3)]; box((4.9,.9,.35),(0,3,7.95),WH,g,.03); box((60,60,.4),(0,34,-.3),mat('grass',(.07,.26,.09)),g,0); box((3,2,.1),(0,-1.5,.05),mat('rug',(.5,.08,.10)),g,0)
# --- classroom
g=newset('class'); box((26,30,1),(0,0,-.5),brickmat('cfl',(.50,.42,.32),(.55,.46,.35),(.35,.28,.2),3,3,.04,off=0),g,0); CW=mat('cwall',(.36,.50,.56),rough=.85); box((26,.6,14),(0,-12,7),CW,g,0); box((26,.6,14),(0,14,7),CW,g,0); [box((.6,30,14),(x,0,7),CW,g,0) for x in(-13,13)]; box((13,.2,5.5),(0,13.6,7),mat('board',(.03,.13,.09),rough=.8),g,.03); box((13.5,.15,6),(0,13.68,7),WD2,g,.03)
for x in(-12.6,12.6):
    for y in(-7,0,7): box((.1,4.5,5.5),(x,y,8),mat('cwin',(.75,.9,1),2.2),g,0); box((.2,.2,5.5),(x,y,8),WH,g,0)
for i in range(4): box((2.6,.1,1.9),(-8+i*5.2,-11.6,8),mat('post%d'%i,[(.9,.35,.2),(.2,.5,.9),(.9,.75,.2),(.5,.3,.8)][i],.1),g,.02)
for x in(-6.5,0,6.5):
    for y in(4.5,-1,-6.5):
        box((3.6,2,.22),(x,y+2.0,2.7),WD2,g,.05); [box((.18,.18,2.6),(x+dx,y+2+dy,1.3),STL,g,0) for dx in(-1.6,1.6) for dy in(-.8,.8)]
# --- hallway
g=newset('hall'); box((15,90,1),(0,20,-.5),brickmat('hafl',(.30,.34,.42),(.62,.64,.68),(.25,.28,.35),2.5,2.5,.02,off=0,rough=.22,bias=0),g,0); LK=[mat('lk0',(.07,.22,.50),rough=.4),mat('lk1',(.09,.27,.58),rough=.4)]
for sx in(-1,1):
    box((.6,90,14),(sx*7.8,20,7),mat('haw',(.62,.58,.50),rough=.85),g,0)
    for i in range(36): y=-16+i*2.05; box((1.2,1.95,8),(sx*7,y,4.1),LK[i%2],g,.05); [box((.06,1.1,.1),(sx*6.38,y,z),DK,g,0) for z in(6.9,7.2,7.5)]; box((.14,.18,.5),(sx*6.36,y-.6,4.3),STL,g,.02)
box((15,90,.4),(0,20,14),mat('haw',(.62,.58,.50)),g,0); [box((3.4,3.2,.1),(0,y,13.7),mat('hal',(.95,.98,1),5),g,0) for y in range(-12,60,9)]; box((15,.5,14),(0,62,7),mat('haend',(.7,.85,1),1.6),g,0)
# --- pool
g=newset('pool'); m=D.materials.new('water'); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value=.12; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.name='flow'; v=nt.nodes.new('ShaderNodeTexVoronoi'); v.feature='SMOOTH_F1'; v.inputs['Scale'].default_value=.55; cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(.0,.22,.62,1); cr.color_ramp.elements[0].position=.35; cr.color_ramp.elements[1].color=(.35,.95,1,1); cr.color_ramp.elements[1].position=.95
nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],v.inputs['Vector']); nt.links.new(v.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],b.inputs['Base Color']); nt.links.new(cr.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.35; WATER=mp
box((26,44,.1),(0,8,0),m,g,0); PT=brickmat('ptile',(.75,.80,.84),(.82,.86,.9),(.5,.6,.68),1.5,1.5,.05,off=0); [box((8,60,1),(x,8,.1),PT,g,0) for x in(-17,17)]; box((42,10,1),(0,34,.1),PT,g,0); box((42,.6,14),(0,38,7),mat('pwall',(.16,.42,.62)),g,0)
for x in(-6.5,6.5): [box((.5,.8,.5),(x,-12+i*1.0,.15),mat('fl%d'%(i//3%2),(.95,.12,.05) if i//3%2 else (.95,.95,.95),.15),g,.1) for i in range(42)]
[box((4,.1,4),(-14+i*7,37.6,8),mat('cwin',(.75,.9,1),2.2),g,0) for i in range(5)]
# --- courtyard: sun in front, building shade behind
g=newset('yard'); box((70,70,1),(0,10,-.5),brickmat('yfl',(.62,.56,.48),(.68,.61,.52),(.45,.40,.35),4,4,.04,off=0,rough=.8),g,0); box((70,22,.02),(0,-12.2,.012),mat('shade',(.075,.075,.14),rough=.9),g,0)
YB=brickmat('ybrick',(.42,.15,.11),(.48,.18,.13),(.28,.14,.12),2,.9,.06); box((60,6,16),(0,-17,8),YB,g,0); [box((3.4,.2,4),(x,-13.9,z),mat('ywin',(.12,.18,.30),.3,rough=.2),g,0) for x in range(-20,24,7) for z in(4.5,11)]; box((60,3,.7),(0,-12.8,15.6),WH,g,.05)
box((60,6,18),(0,34,9),YB,g,0); [box((3.6,.2,4.4),(x,30.9,z),mat('ywin2',(.45,.75,1),1.1,rough=.2),g,0) for x in range(-21,24,7) for z in(4.5,12)]; [tree(x,24,g,6) for x in(-14,-5,6,15)]; [box((5,1.6,.3),(x,17,1.6),WD2,g,.05) for x in(-9,9)]; [box((.4,1.4,1.6),(x+dx,17,.8),STL,g,0) for x in(-9,9) for dx in(-2,2)]
box((.4,.4,10),(-13,12,5),STL,g,0); box((4,.2,2.8),(-13,11.6,10.4),WH,g,.03); tube([(-13+.8*math.cos(a),10.6+.8*math.sin(a),9.4) for a in [i*.3927 for i in range(16)]],.08,mat('rimo',(1,.3,.05)),g,6,True)
# --- void stage
g=newset('void'); box((80,80,1),(0,0,-.5),mat('vfl',(.03,.03,.08),rough=.25),g,0); [disc(r_,(0,0,.02),mat('vr',(.15,.35,1),1.6),g,r0=r_-.06,seg=90,rot=(0,0,0)) for r_ in(5,9,14)]

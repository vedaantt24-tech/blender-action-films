"""NAME: new people, places and props. Runs before the meshes are merged. Everything in golden_cast.py / golden_props.py is available."""
# --- a new person:  Kid(id, coat, trim, skin, hair colour, 'spiky'|'bob'|'long'|'curly', seed, inner=shirt, iris=eye colour, angry=False)
# lyra2=Kid('lyra2',(.8,.8,.85),(1,.6,.14),(.9,.66,.5),(.03,.02,.02),'long',88,inner=(.05,.05,.07)); PEOPLE.append(lyra2)
# --- a new prop: build it round (0,0,0), register it with prop(name, empty(name)); a shot shows it with show(name, position, rotation, scale)
bd_=prop('bdoor',empty('bdoor')); DF=mat('bdf',(.03,.10,.30),rough=.4); GLB=mat('bdglow',(.03,.45,1),4)
for sz,lc in(((.5,.5,8),(-2.1,0,4)),((.5,.5,8),(2.1,0,4)),((4.7,.5,.5),(0,0,8.1))): box(sz,lc,DF,bd_,.05)
box((3.7,.05,7.7),(0,.12,4),mat('bdlight',(.10,.60,1),1.6),bd_,0); BD=empty('bdleaf',(-1.85,-.1,0),bd_); box((3.7,.22,7.7),(1.85,0,3.9),DF,BD,.06); disc(.22,(3.3,-.16,3.9),GLB,BD,seg=16)
for z in(1.9,5.6): box((2.5,.08,.10),(1.85,-.14,z),GLB,BD,0)
tube([(-2.4,-.3,0),(-2.4,-.3,8.4),(2.4,-.3,8.4),(2.4,-.3,0)],.06,GLB,bd_)
# --- a new place: g=newset('name'); then build boxes with parent g. Floor at z=0, open towards the camera (negative y).

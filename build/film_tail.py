"""Goes at the END of every NAME_shots.py: drops places and people the film never uses, and makes show/hide cheap. Do not leave it out: it is what keeps rendering fast."""
import glob as _g,kit,cast,hero
src_=''.join(open(f,encoding='utf8').read() for f in _g.glob(FILM+'_*.py')+['film_head.py']+[q for q in('zero_pre.py','pit_pre.py') if q.replace('_pre','_cast') in packs])
used={q[2] for q in SH}; gone=[]
for k in [k for k in SETS if k not in used]: e=SETS.pop(k); gone+=[e,*e.children_recursive]
if 'home' not in used: TB=empty('tbx')
mine=''.join(open(f,encoding='utf8').read() for f in _g.glob(FILM+'_*.py'))
def _named(c): return any(re.search(r'\b'+k+r'\b',mine) for k,v in list(globals().items()) if v is c or (isinstance(v,list) and any(q is c for q in v)))
cut_=[c for c in PEOPLE if not _named(c)]; PEOPLE[:]=[c for c in PEOPLE if c not in cut_]
for c in cut_: gone+=[c.root,*c.root.children_recursive]
if 'elena' in globals() and elena in cut_: elena.cuf=[]
for k in list(P):
    if "'"+k+"'" not in src_ and "'"+re.sub(r'\d+$','',k)+"%d'" not in src_: e=P.pop(k); gone+=[e,*e.children_recursive]
n_=len(set(gone)); D.batch_remove(list(set(gone))); print('left out',n_,'unused objects; kept',len(S.objects),flush=True)
VIS={}
def hide(o,h,_v=VIS):                                              # collect all show/hide calls of a frame ...
    _v[o]=h
    for c in KIDS.get(o,()): hide(c,h)
KIDS={o:list(o.children) for o in S.objects if o.children}; kit.hide=cast.hide=hero.hide=hide
def flush():                                                       # ... then write only the ones that really changed
    if 'elena' in globals() and not CUF[0]: [VIS.__setitem__(o,True) for o in elena.cuf]
    if 'BANDS' in globals():
        for k,v in BANDS.items():
            if k not in WB: [VIS.__setitem__(o,True) for o in v]
        holo_face()
        if not LC[0]: [VIS.__setitem__(o,True) for o in LCR]
    for o,h in VIS.items():
        if o.hide_render!=h: o.hide_render=h
    VIS.clear()

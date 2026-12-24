"""Checks every cue without opening Blender: phrases exist, shots are in story order, sounds are inside their shot.  FILM=name python film_cues.py"""
# every cue must exist, cue order must match the story, sfx words must be found soon after their cue
import json,re,math,ast,glob,os; FILM=os.environ['FILM']
W=json.load(open(FILM+'/words.json',encoding='utf8')); NW=[re.sub(r'[^a-z0-9]','',w[0].lower()) for w in W]; SEG=json.load(open(FILM+'/seg.json',encoding='utf8'))
def at(ph,after=0):
    q=[re.sub(r'[^a-z0-9]','',x) for x in ph.lower().split()]
    for i in range(len(NW)-len(q)+1):
        if NW[i:i+len(q)]==q and W[i][1]>=after: return W[i][1]
    raise KeyError(ph)
sg=lambda i:SEG[i][1]; bad=0; last=-1; n=0; L=[]
for f in sorted(glob.glob(FILM+'_shots.py')+glob.glob(FILM+'_s[0-9].py')):
    T=ast.parse(open(f,encoding='utf8').read())
    for d in T.body:
        if not isinstance(d,ast.FunctionDef) or not d.decorator_list: continue
        a=d.decorator_list[0].args; ev=lambda x:eval(compile(ast.Expression(x),'x','eval'),dict(at=at,sg=sg))
        try: c=ev(a[0]); c=at(c) if isinstance(c,str) else c
        except KeyError as e: print(f,d.lineno,'CUE',e); bad+=1; continue
        L.append((c,f,d.lineno,ev(a[3]) if len(a)>3 else []))
        for x in ast.walk(d):
            if isinstance(x,ast.Call) and getattr(x.func,'id','')=='at':
                try: q=at(ast.literal_eval(x.args[0])); 
                except KeyError as e: print(f,d.lineno,'AT',e); bad+=1; continue
                if not -.2<=q-c<=8: print(f,d.lineno,'AT far from cue',ast.literal_eval(x.args[0]),round(q-c,1)); bad+=1
for i,(c,f,l,sx) in enumerate(L):
    e=L[i+1][0] if i+1<len(L) else c+6
    if e-c<.4: print(f,l,'next shot starts after',round(e-c,2)); bad+=1
    if e-c>5: print(f,l,'long',round(e-c,1))
    for s,o in sx:
        if isinstance(o,str):
            try: q=at(o,c-.05)
            except KeyError as x: print(f,l,'SFX',x); bad+=1; continue
            if q>e+.1: print(f,l,'SFX late',s,o,round(q-e,1)); bad+=1
        elif o>e-c+.1: print(f,l,'SFX after cut',s,o,round(e-c,2))
print(len(L),'shots, bad',bad,'mean','')

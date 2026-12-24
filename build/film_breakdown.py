"""Shot-by-shot breakdown written from the code itself.  python film_breakdown.py NAME "Title" outdir [frames_dir]
Makes NAME.md (readable), NAME.csv (for programs) and picture sheets (3 frames of every shot)."""
import ast,json,re,sys,math,os,csv
F,TITLE,OUT=sys.argv[1:4]; FR=sys.argv[4] if len(sys.argv)>4 else None
W=json.load(open(F+'/words.json',encoding='utf8')); NW=[re.sub(r'[^a-z0-9]','',w[0].lower()) for w in W]; C=json.load(open(F+'/cuts.json')); SEG=json.load(open(F+'/seg.json',encoding='utf8')) if os.path.exists(F+'/seg.json') else []
def at(ph,after=0):
    q=[re.sub(r'[^a-z0-9]','',x) for x in ph.lower().split()]
    for i in range(len(NW)-len(q)+1):
        if NW[i:i+len(q)]==q and W[i][1]>=after: return W[i][1]
    raise KeyError(ph)
sg=lambda i:SEG[i][1]; ss=lambda x:(lambda x:x*x*(3-2*x))(max(0,min(1,x))); eo=lambda x:1-(1-max(0,min(1,x)))**3; L=lambda a,b,k:a+(b-a)*k
files=['shots.py'] if F=='story' else sorted(f for f in os.listdir('.') if re.fullmatch(F+r'_(shots|s\d)\.py',f)); R=[]
FX=[(r'\bshade\.put','living shadow (black, violet edge)'),(r'\bG\(','golden shadow'),(r'\bBS\(','friends\' shadows'),(r'\blion\.put','flame lion'),(r'\bFS\(','First Shadow giant'),(r'\bHC\(','masked Council'),(r'\bbO\.set','orange-white burst'),(r'\bbW\.set','blue-white burst'),(r'\baK\.set|\bflame\(','fire aura'),(r'\baS\.set','violet aura'),(r'\baN\.set','blue aura'),(r'\bARC\(','lightning bolts'),(r'\bCRACKLE\(|\bZAP\(','static crackle'),(r'\bHOLO\(|\bLCK\(|\bZCK\(','floating digital clock'),(r'\bdigits\(','flying numbers'),(r'(?<!\w)_?RAIN\(|\brain\(','rain'),(r'\bBEAM\(','searchlight'),(r'\bDRONE\(','patrol drone'),(r'\bsmoke\(','smoke puffs'),(r'\bdsmoke\(','dark smoke'),(r'\braysat\(','light rays'),(r"show\('wave|RINGG\(",'expanding light rings'),(r"show\('shock'",'light pillar'),(r'\bswarm\(|\bstream\(|\bdrain\(','crowd of small shadows'),(r'\bchains\(','glowing chains'),(r'\bocean\(','liquid darkness'),(r"show\('goo'|bubbles\(",'melting floor'),(r'\bRING\(','sky ring'),(r'\bCRYSTAL\(|COREZ\(|GLASS\(','crystal core'),(r'\bskyclock\(','sky clocks'),(r"show\('firewave'",'fire wave'),(r"show\('stars'",'stars'),(r'\btag\(|show\(.tag','rank signs'),(r'\bphoneon|hero_phone','glowing phone')]
BN=dict(chip='chips',water='water',sheet='paper',spark='sparks',mote='light motes',crumb='dust and crumbs',frost='frost',wood='splinters',gold='gold sparks',silver='silver sparks',dust='gold dust',tear='tears',shardb='glass shards',link='chain links',obs='falling rock',glass='window glass',juice='juice',goo='black drops',vio='violet sparks',fsarm='armour pieces',leaf='leaves',cyb='blue sparks',gob='gold sparks',redb='red sparks',glz='glass',marb='marble chips',puds='rain splashes')
NM=dict(noah='Zane' if F=='zero' else 'Noah',shade="Noah's shadow",fath="Lyra's father",elena='Mom',mum='Mom (then)',dad='Dad',stu='city people',gd='Guild guards',eg='elite guards',syn='Syndicate',vale='Vale',mercer='Mercer')
def camera(call,src):
    o=[]
    for k in(0,1):
        env=dict(k=k,u=k*2,d=2,t=1,L=L,ss=ss,eo=eo,math=math,hit=lambda *a:0,pulse=lambda *a:0,max=max,min=min,R=math.radians)
        try: a=[eval(compile(ast.Expression(x),'c','eval'),env) for x in call.args[:4]]
        except Exception: return None
        o.append(a)
    f=lambda p:'(%s)'%', '.join('%.1f'%v for v in p[:3]); s=f(o[0][0])+(' to '+f(o[1][0]) if any(abs(x-y)>.05 for x,y in zip(o[0][0],o[1][0])) else ' (still, slight hand shake)')+', looking at '+f(o[1][1])+', lens %.0f'%o[1][2]
    if len(o[0])>3 and (abs(o[0][3])>.2 or abs(o[1][3])>.2): s+=', tilt %.0f to %.0f degrees'%(o[0][3],o[1][3])
    return s
def add(node,lines,env,f):
    a=node.decorator_list[0].args; ev=lambda x:eval(compile(ast.Expression(x),'x','eval'),dict(env,at=at,sg=sg)); c=ev(a[0]); c=at(c) if isinstance(c,str) else c
    b='\n'.join(lines[node.lineno-1:node.end_lineno]); m=re.search(r':\s+# (.+)',b); cam=next((x for x in ast.walk(node) if isinstance(x,ast.Call) and getattr(x.func,'id','')=='cam_'),None)
    ppl=[]; [ppl.append(NM.get(p,p.capitalize())) for p in re.findall(r'\b([a-z]+)\b(?:\[[^\]]*\])?,\(',b) if p in('noah','claire','toby','maya','kade','stu','mum','dad','gd','rina','elena','vale','lyra','fath','eg','mercer','syn') and NM.get(p,p.capitalize()) not in ppl]
    if re.search(r'\bHANDS\(|\bFRONT\(|\bCOREZ\(|\bTWO\(',b): ppl+=[q for q in((['Zane','Lyra'] if F=='zero' else ['Noah','Rina'])) if q not in ppl]
    fx=[n for r,n in FX if re.search(r,b)]+[BN.get(n,n) for n in dict.fromkeys(re.findall(r"B_\['(\w+)'\]\.set",b))]
    R.append(dict(cue=c,file=f,line=node.lineno,place=ev(a[1]) or '-',light=ev(a[2]),action=(m[1].strip() if m else ''),people=ppl,fx=list(dict.fromkeys(fx)),cam=camera(cam,b) if cam else None))
for f in files:
    s=open(f,encoding='utf8').read(); lines=s.split('\n'); T=ast.parse(s)
    for n in T.body:
        if isinstance(n,ast.FunctionDef) and n.decorator_list: add(n,lines,{},f)
        if isinstance(n,ast.For) and any(isinstance(q,ast.FunctionDef) for q in n.body):           # shots made in a loop
            vals=eval(compile(ast.Expression(n.iter),'x','eval')); inner=[q for q in ast.walk(n) if isinstance(q,ast.FunctionDef) and q.decorator_list][0]
            for v in vals: add(inner,lines,dict(zip('ish',v)),f)
R.sort(key=lambda r:r['cue']); cuts=C['cuts']+[C['end']]; assert len(R)==len(C['cuts']),(len(R),len(C['cuts'])); assert all(abs(max(0,r['cue']-.05)-c)<.011 for r,c in zip(R,cuts)),'cut list is older than the shots: run -- cuts again'
rows=[]
for i,r in enumerate(R):
    a,b=cuts[i],cuts[i+1]; fa,fb=math.ceil(a*30-1e-6),math.ceil(b*30-1e-6)-1; said=' '.join(w[0] for w in W if a-.02<=w[1]<b-.02); snd=', '.join('%s %.2f s'%(n,t-a) for n,t in sorted(C['sfx'][i],key=lambda q:q[1]) if n not in('hush','laugh' if F=='story' else ''))
    ink=[x for x in C['ink'] if a<=x<b]; rows.append(dict(shot=i,start=round(a,2),end=round(b,2),seconds=round(b-a,2),first_frame=fa,last_frame=fb,words=said,place=r['place'],light=r['light'],people=', '.join(r['people']),action=r['action'],effects=', '.join(r['fx']+(['ink impact frames at frame %d'%math.ceil(ink[0]*30)] if ink else [])),camera=r['cam'] or 'travels with the character',sounds=snd,code='%s line %d'%(r['file'],r['line'])))
os.makedirs(OUT,exist_ok=True)
with open(OUT+f'/{F}.csv','w',newline='',encoding='utf-8-sig') as h: w=csv.DictWriter(h,rows[0].keys()); w.writeheader(); w.writerows(rows)
M=[f'# {TITLE}: every shot','',f"{len(rows)} shots, {C['end']:.1f} seconds, {int(C['end']*30)} frames at 30 frames a second. Average shot {C['end']/len(rows):.1f} s. Written by `film_breakdown.py` from the shot code, so it matches the video exactly.",'',"Each entry gives the time, the frame numbers, what is said, what happens, and how it is made. \"Camera\" gives the start and end position (right, depth, height), the point it looks at and the lens in mm. Sound times count from the cut. \"Code\" is the exact place in the `build` folder.",'']
per=20
for i,r in enumerate(rows):
    if i%per==0:
        M+=['',f"## Shots {i} to {min(i+per,len(rows))-1}",'']
        if FR: M+=[f'![Shots {i} to {min(i+per,len(rows))-1}](../pictures/{F}_{i//per:02d}.jpg)','']
    M+=[f"**{r['shot']}. {r['action'][:1].upper()+r['action'][1:]}**  ",f"{r['start']:.2f}-{r['end']:.2f} s, frames {r['first_frame']}-{r['last_frame']} ({r['seconds']:.2f} s) | said: \"{r['words'] or '(no words)'}\"  ",f"Place: {r['place']}, light: {r['light']}"+(f" | Who: {r['people']}" if r['people'] else '')+(f" | Effects: {r['effects']}" if r['effects'] else '')+'  ',f"Camera: {r['camera']}"+(f" | Sounds: {r['sounds']}" if r['sounds'] else '')+f" | Code: {r['code']}",'']
open(OUT+f'/{F}.md','w',encoding='utf8').write('\n'.join(M))
if FR:
    from PIL import Image,ImageDraw,ImageFont
    w,h=150,267; fn=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',20)
    for p in range(0,len(rows),per):
        S=Image.new('RGB',(5*(3*w+10),4*(h+8)),'white'); d=ImageDraw.Draw(S)
        for q,r in enumerate(rows[p:p+per]):
            x,y=q%5*(3*w+10),q//5*(h+8)
            for j,z in enumerate((.12,.5,.88)):
                f=FR+'/%05d.jpg'%int(r['first_frame']+(r['last_frame']-r['first_frame'])*z)
                if os.path.exists(f): S.paste(Image.open(f).resize((w,h)),(x+j*w,y))
            d.rectangle((x,y,x+42,y+26),fill='black'); d.text((x+5,y),str(r['shot']),fill='yellow',font=fn)
        S.save(OUT+f'/../pictures/{F}_{p//per:02d}.jpg',quality=86)
print(F,len(rows),'shots written; camera worked out for',sum(r['camera'][0]=='(' for r in rows),'| no action text:',sum(not r['action'] for r in rows))

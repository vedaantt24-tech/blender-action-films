"""Start a new film:  python newfilm.py NAME [world]     world: basic (default) | crown (pit, truck, monsters) | neon (Death Timer city, clocks, lightning)"""
import sys,os,json,shutil
n=sys.argv[1]; w=sys.argv[2] if len(sys.argv)>2 else 'basic'; assert n.isidentifier() and n not in('story','golden','pit','zero'),'pick another short name (letters and digits)'
os.makedirs(n,exist_ok=True); B=['golden_cast.py','golden_props.py']; P={'basic':B,'crown':['golden_cast.py','rest_cast.py','golden_props.py','pit_cast.py'],'neon':B+['zero_cast.py']}[w]
for a,b in(('TEMPLATE_shots.py',n+'_shots.py'),('TEMPLATE_cast.py',n+'_cast.py'),('TEMPLATE_score.py',n+'_score.py')):
    if not os.path.exists(b): shutil.copy(a,b)
json.dump(P+[n+'_cast.py'],open(n+'/packs.json','w'))
if not os.path.exists(n+'/story.txt'): open(n+'/story.txt','w',encoding='utf8').write('My name is Zane.\nEvery night, a blue door opens on my street.\nTonight, it opened for me.\nI ran.\nThe door ran faster.\nThen it said my name.\n')
if not os.path.exists(n+'/voice.json'): json.dump(dict(voice='af_bella',speed=1.2,moods=[['I ran.','The door ran',1.27],['Then it said','Then it said',1.08]],pauses=[['opened for me',.25],['Then it said my name',.5]],speak={}),open(n+'/voice.json','w'),indent=1)
print('made',n,'with packs',P)

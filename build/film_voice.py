"""Narration with the free Kokoro voice.   FILM=name python film_voice.py part K N | join | list
Reads NAME/story.txt (one paragraph per line) and NAME/voice.json:
{"voice":"af_bella","speed":1.2,
 "moods":[["first words of a line","first words of a later line",1.27]],      lines from A to B read at this speed
 "pauses":[["words in a line",0.35]],                                         extra silence after that line
 "speak":{"00:00:00":"zero, zero, zero"}}                                     shown in captions as the key, spoken as the value"""
import sys,re,json,os,numpy as np
F=os.environ['FILM']; C=json.load(open(F+'/voice.json',encoding='utf8')); SPEAK=C.get('speak',{}); os.makedirs(F+'/voices',exist_ok=True)
PAT=re.compile('|'.join(sorted((re.escape(k) if not k.isalpha() else r'\b'+k+r'\b' for k in SPEAK),key=len,reverse=True))) if SPEAK else None
speak=lambda s:PAT.sub(lambda m:SPEAK[m[0]],s) if PAT else s
P=[p.strip() for p in open(F+'/story.txt',encoding='utf8').read().split('\n') if p.strip()]
def ix(s):
    q=[i for i,p in enumerate(P) if s in p]
    if not q: raise SystemExit('voice.json: no line contains '+repr(s))
    return q[0]
SP=[C.get('speed',1.2)]*len(P); PAUSE={ix(s):v for s,v in C.get('pauses',[])}
for a,b,v in C.get('moods',[]):
    for i in range(ix(a),ix(b)+1): SP[i]=v
J=[(i,q) for i,p in enumerate(P) for q in re.findall(r'[^.!?]+(?:[.!?]+["”]?|$)\s*',p) if re.search(r'\w',speak(q))]
if sys.argv[1]=='part':
    from tts import K,clean,trim
    k,n=int(sys.argv[2]),int(sys.argv[3])
    for j in range(k,len(J),n):
        f=F+'/voices/s%03d.npy'%j
        if os.path.exists(f): continue
        i,q=J[j]; a,sr=K.create(clean(speak(q)).strip(),voice=C.get('voice','af_bella'),speed=SP[i],lang='en-us'); np.save(f,trim(a))
elif sys.argv[1]=='list': [print(j,round(SP[i],2),speak(q).strip()) for j,(i,q) in enumerate(J)]
else:
    import soundfile as sf
    out=[]; t=0; seg=[]; sr=24000
    def gap(s): out.append(np.zeros(int(sr*s),'f4')); return int(sr*s)/sr
    for j,(i,q) in enumerate(J):
        a=np.load(F+'/voices/s%03d.npy'%j); out.append(a); seg.append((q.strip(),t,t+len(a)/sr,speak(q).strip())); t+=len(a)/sr; last=j+1==len(J) or J[j+1][0]!=i; t+=gap(.08 if not last else .20+PAUSE.get(i,0))
    sf.write(F+'/voice24.wav',np.concatenate(out),sr); json.dump(seg,open(F+'/seg.json','w',encoding='utf8'),ensure_ascii=False); print(len(J),'sentences',round(t,1),'s',round(sum(len(p.split()) for p in P)/t*60),'words a minute')

"""Exact time of every spoken word (Whisper tiny + matching against the script).  FILM=name python film_align.py part K N | join N"""
import sys,re,json,difflib,numpy as np
import os; F_=os.environ['FILM']; SPK=json.load(open(F_+'/voice.json',encoding='utf8')).get('speak',{});
seg=json.load(open(F_+'/seg.json',encoding='utf8'));  n=lambda t:re.sub(r'[^a-z0-9]','',t.lower())
if sys.argv[1]=='part':
    import librosa; from faster_whisper import WhisperModel
    k,N=int(sys.argv[2]),int(sys.argv[3]); a,b=len(seg)*k//N,len(seg)*(k+1)//N; y,_=librosa.load(F_+'/voice.wav',sr=16000); m=WhisperModel('tiny',device='cpu',compute_type='int8',cpu_threads=3,local_files_only=False); out=[]; j=a
    while j<b:                                                   # groups of sentences up to ~20 s
        e=j+1
        while e<b and seg[e][2]-seg[j][1]<20: e+=1
        o=max(0,seg[j][1]-.05); s_,_=m.transcribe(y[int(o*16000):int((seg[e-1][2]+.05)*16000)],word_timestamps=True,language='en',beam_size=5,condition_on_previous_text=False); out+=[(w.word.strip(),o+w.start,o+w.end) for s in s_ for w in s.words]; j=e
    json.dump(out,open(F_+f'/al{k}.json','w'))
else:
    H=[h for k in range(int(sys.argv[2])) for h in json.load(open(F_+f'/al{k}.json')) if n(h[0])]; W=[]
    shown=[]
    for s,a,b,_sp in seg:
        for w in re.sub('([—…])',r'\1 ',s).split():
            k=next((k for k in SPK if (k in w if not k.isalpha() else re.sub(r'\W','',w)==k)),None)
            if k or n(w):
                for q in (SPK[k].replace('-',' ').split() if k else [w]): W.append([q,None,None,a,b]); shown.append((w,len(shown) if not k else None))
                if k: m=len(SPK[k].replace('-',' ').split()); shown[-m:]=[(w,('g',len(shown)-m))]*m
    A=[n(w[0]) for w in W]; B=[n(h[0]) for h in H]; ok=0; bad=[]
    for t,i,j,k,l in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if t=='equal':
            for q in range(j-i):
                w=W[i+q]
                if w[3]-.25<=H[k+q][1]<=w[4]+.25: w[1],w[2]=H[k+q][1:]; ok+=1
        else: bad.append((' '.join(A[i:j]),' '.join(B[k:l])))
    i=0
    while i<len(W):                                              # fill gaps inside the sentence by word length
        if W[i][1] is None:
            j=i
            while j<len(W) and W[j][1] is None and W[j][3]==W[i][3]: j+=1
            lo=W[i-1][2] if i and W[i-1][3]==W[i][3] else W[i][3]; hi=W[j][1] if j<len(W) and W[j][3]==W[i][3] else W[i][4]; hi=max(hi,lo+.05*(j-i)); L=np.cumsum([0]+[len(A[q])+2 for q in range(i,j)]); L=lo+(hi-lo)*L/L[-1]
            for q in range(i,j): W[q][1],W[q][2]=float(L[q-i]),float(L[q-i+1])
            i=j
        else: i+=1
    for q in range(len(W)):
        first=q==0 or W[q-1][3]!=W[q][3]
        if first: W[q][1]=W[q][3]
        if q and W[q][1]<W[q-1][1]+.04: W[q][1]=W[q-1][1]+.04
        W[q][2]=max(W[q][2],W[q][1]+.05)
    G=[]; last=None
    for (w,i),q in zip(shown,W):                                # spoken words of one clock reading become one caption
        if isinstance(i,tuple) and i==last: G[-1][2]=round(q[2],3)
        else: G.append([w,round(q[1],3),round(q[2],3)])
        last=i
    json.dump(G,open(F_+'/words.json','w',encoding='utf8'),ensure_ascii=False); json.dump(seg[-1][2]+1.6,open(F_+'/dur.json','w')); print(len(W),'words, heard exactly',ok); print([x for x in bad])

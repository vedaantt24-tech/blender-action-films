"""Free narrator: python tts.py voice speed in.txt out.wav  (Kokoro, runs on this computer)"""
import sys,re,time,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
K=Kokoro('tts_model/kokoro-v1.0.onnx','tts_model/voices-v1.0.bin')
def clean(s): return s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('—',', ').replace('…','... ').replace('jalapeño','jalapeno')
def trim(a,th=.006):
    i=np.flatnonzero(np.abs(a)>th); return a[max(0,i[0]-360):i[-1]+1200] if len(i) else a
def say(text,voice,speed):
    out=[]; sr=24000
    for p in [p for p in text.split('\n') if p.strip()]:
        for q in re.findall(r'[^.!?…]+(?:[.!?…]+["”]?|$)\s*',clean(p)) or [p]:
            if not re.search(r'\w',q): continue
            a,sr=K.create(q.strip(),voice=voice,speed=speed,lang='en-gb' if voice[0]=='b' else 'en-us'); out+=[trim(a),np.zeros(int(sr*.10),'f4')]
        out.append(np.zeros(int(sr*.14),'f4'))
    return np.concatenate(out),sr
if __name__=='__main__':
    t=open(sys.argv[3],encoding='utf8').read()
    for v in sys.argv[1].split(','):
        T=time.time(); a,sr=say(t,v,float(sys.argv[2])); o=sys.argv[4].replace('%',v); sf.write(o,a,sr); print(v,round(len(a)/sr,1),'s audio in',round(time.time()-T,1),'s |',round(len(t.split())/(len(a)/sr)*60),'wpm',flush=True)

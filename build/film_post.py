"""Colour grade, vignette, ink impact frames and word captions.  FILM=name FRDIR=in OUTDIR=out python film_post.py K N [firstframe lastframe]"""
import json,sys,os,numpy as np
FILM=os.environ['FILM']; FRMS=os.environ.get('FRDIR',FILM+'/frames'); OUTD=os.environ.get('OUTDIR',FILM+'/out')
from PIL import Image,ImageDraw,ImageFont,ImageFilter
K,N=int(sys.argv[1]),int(sys.argv[2]); LO=int(sys.argv[3]) if len(sys.argv)>3 else 0; HI=int(sys.argv[4]) if len(sys.argv)>4 else 10**9; W=json.load(open(FILM+'/words.json',encoding='utf8')); w=lambda i:W[i][1]; END=json.load(open(FILM+'/dur.json'))+.55; os.makedirs(OUTD,exist_ok=True)
FW,FH=1080,1920; F=ImageFont.truetype('C:/Windows/Fonts/seguibl.ttf',92)
# --- captions: 1-2 words at a time, lower case, like the references
C=[]; i=0; short={'a','the','my','it','to','i','he','is','was','has','and','in','me','so','of'}
stop=lambda s:s.rstrip('"”')[-1] in '.,?!…:—'
while i<len(W):
    g=[i]
    if not stop(W[i][0]) and i+1<len(W):
        x=(W[i][0]+' '+W[i+1][0]).strip('.,')
        if len(x)<=10 and (W[i][0].lower() in short or W[i+1][0].lower() in short) : g.append(i+1)
    tx=' '.join(W[j][0] for j in g).lower(); tx=' '.join(q.strip('.,:…"“”—–') for q in tx.split()); C.append([tx,W[g[0]][1]]); i=g[-1]+1
for a,b in zip(C,C[1:]+[[None,END]]): a.append(min(b[1],a[1]+1.1))
def cap(tx,age):
    F=ImageFont.truetype('C:/Windows/Fonts/seguibl.ttf',92 if len(tx)<17 else 74)
    L=Image.new('RGBA',(FW,320),(0,0,0,0)); d=ImageDraw.Draw(L); p=(FW//2,160)
    sh=Image.new('RGBA',L.size,(0,0,0,0)); ImageDraw.Draw(sh).text((p[0],p[1]+7),tx,font=F,anchor='mm',fill=(0,0,0,210),stroke_width=12,stroke_fill=(0,0,0,210)); L=sh.filter(ImageFilter.GaussianBlur(7))
    ImageDraw.Draw(L).text(p,tx,font=F,anchor='mm',fill='white',stroke_width=8,stroke_fill='black')
    dy={0:30,1:9,2:-5,3:-2}.get(age,0)
    if age<2:                                  # vertical smear on entry (2 frames, as measured)
        a=np.asarray(L).astype(np.float32); n=22 if age==0 else 9; a[...,:3]*=a[...,3:]/255
        a=sum(np.roll(a,s,0) for s in range(-n,n+1,2))/len(range(-n,n+1,2)); al=np.maximum(a[...,3:],1); a[...,:3]=a[...,:3]*255/al; L=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    return L,dy
yy,xx=np.mgrid[0:FH,0:FW]; VG=(1-.34*np.clip(((xx/FW-.5)**2*1.5+(yy/FH-.5)**2*1.7)*2-.25,0,1))[...,None].astype(np.float32)
INK={}
for h in json.load(open(FILM+'/cuts.json'))['ink']: f=int(np.ceil(h*30)); INK.update({f:0,f+1:0,f+2:1})
def ink(a,inv):
    g=a.mean(2); b=np.asarray(Image.fromarray(g.astype(np.uint8)).filter(ImageFilter.GaussianBlur(26))).astype(np.float32); e=np.asarray(Image.fromarray(g.astype(np.uint8)).filter(ImageFilter.FIND_EDGES)).astype(np.float32)
    m=(g>np.clip(b*.75+34,60,175)); m=m^(e>95); m=~m if inv else m; r=np.where(m[...,None],np.float32([246,243,232]),np.float32([8,6,14])); return r
for f in range(K,int(END*30),N):
    if not (LO<=f<HI) or not os.path.exists(FRMS+f'/{f:05d}.jpg'): continue
    t=f/30; a=np.asarray(Image.open(FRMS+f'/{f:05d}.jpg').convert('RGB')).astype(np.float32)
    if f in INK: a=ink(a,INK[f])
    else:
        x=a/255; x=np.clip(x+.10*(x-.5)*(1-np.abs(2*x-1)),0,1); m=x.mean(2,keepdims=True); a=np.clip(m+(x-m)*1.06,0,1)*255*VG
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    for tx,s,e in C:
        if s<=t+1e-6<e: L,dy=cap(tx,int((t-s)*30)); im.paste(L,(0,int(FH*.725)-160+dy),L); break
    im.save(OUTD+f'/{f:05d}.jpg',quality=95,subsampling=0)
if K==0: print(len(C),[c[0] for c in C])

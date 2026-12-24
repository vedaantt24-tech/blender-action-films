"""Frame-by-frame strip:  python film_frames.py frames_dir first last step out.jpg [crop_top crop_bottom]"""
import sys,os,math
from PIL import Image,ImageDraw,ImageFont
D,a,b,st,o=sys.argv[1],*map(int,sys.argv[2:5]),sys.argv[5]; c=[float(x) for x in sys.argv[6:8]] or [0,1]; F=list(range(a,b+1,st)); im=Image.open(f'{D}/{F[0]:05d}.jpg'); W,H=im.size; cw=230; ch=int(cw*(H*(c[1]-c[0]))/W); C=8; fn=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',19)
S=Image.new('RGB',(C*(cw+4),math.ceil(len(F)/C)*(ch+30)),'white'); d=ImageDraw.Draw(S)
for i,f in enumerate(F): x,y=i%C*(cw+4),i//C*(ch+30); S.paste(Image.open(f'{D}/{f:05d}.jpg').crop((0,int(H*c[0]),W,int(H*c[1]))).resize((cw,ch)),(x,y+26)); d.text((x+4,y),f'frame {f}  (+{f-a})',fill='black',font=fn)
S.save(o,quality=88); print(o,len(F),'frames')

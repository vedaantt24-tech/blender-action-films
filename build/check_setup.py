"""Is everything installed?   python check_setup.py      (run it inside build/, with the normal Python)"""
import os,re,shutil,subprocess,sys,importlib.util
bad=0
def say(ok,name,fix):
    global bad; bad+=not ok; print(('ok       ' if ok else 'MISSING  ')+name+('' if ok else '\n           -> '+fix))
def win(p): return re.sub(r'^/([a-zA-Z])/',lambda m:m[1].upper()+':/',p)
def bash():
    for p in ('C:/Program Files/Git/bin/bash.exe',os.path.expandvars('%LOCALAPPDATA%/Programs/Git/bin/bash.exe')):
        if os.path.exists(p): return p
    g=shutil.which('git'); p=os.path.join(os.path.dirname(os.path.dirname(g)),'bin','bash.exe') if g else ''
    return p if os.path.exists(p) else None
say(sys.version_info>=(3,10),'Python '+sys.version.split()[0],'use Python 3.10 or newer (3.12 was used)')
for m,p in (('numpy','numpy'),('scipy','scipy'),('PIL','pillow')): say(importlib.util.find_spec(m) is not None,'package '+p,'python -m pip install numpy scipy pillow')
b=win(os.environ.get('BLENDER','C:/Program Files/Blender Foundation/Blender 5.3/blender.exe'))
say(os.path.exists(b) or shutil.which(b) is not None,'Blender: '+b,'install Blender 5.3 from blender.org, or set BLENDER to the full path of blender')
for x in ('ffmpeg','ffprobe'): say(shutil.which(x) is not None,x,'install ffmpeg and put it on the PATH')
if os.name=='nt':
    g=bash(); say(g is not None,'Git Bash'+(': '+g if g else ''),'install Git for Windows; the .sh files need its bash')
    for f in ('seguibl.ttf','segoeuib.ttf','impact.ttf','bahnschrift.ttf'): say(os.path.exists('C:/Windows/Fonts/'+f),'font '+f,'this Windows font is used by the captions or signs')
else: print('note     not Windows: change the font paths in kit.py, film_post.py, film_breakdown.py and film_frames.py, and set BLENDER')
v=win(os.environ.get('VPY','venv/Scripts/python.exe' if os.name=='nt' else 'venv/bin/python'))
if not os.path.exists(v): say(False,'voice environment: '+v,'python -m venv venv   then install requirements-voice.txt in it')
else:
    r=subprocess.run([v,'-c','import kokoro_onnx,soundfile,faster_whisper,librosa'],capture_output=True,text=True); say(r.returncode==0,'voice packages in '+v,v+' -m pip install -r requirements-voice.txt   ('+(r.stderr.strip().splitlines() or [''])[-1]+')')
for f,n in (('kokoro-v1.0.onnx',325532387),('voices-v1.0.bin',28214398)):
    p='tts_model/'+f; say(os.path.exists(p) and os.path.getsize(p)==n,'voice model '+f,'download it (see guide/03_MAKE_A_VIDEO.md); expected size '+str(n)+' bytes')
print('\nEverything is ready.' if not bad else f'\n{bad} thing(s) to fix before making a film.'); sys.exit(bool(bad))

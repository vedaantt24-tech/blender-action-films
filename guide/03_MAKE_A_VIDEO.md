# Making a video, step by step

Read [00_WANT_AND_DONT.md](00_WANT_AND_DONT.md) before you start, and go through its checklist at the end.

Work inside `build/`. Commands are for **bash**. On Windows use Git Bash: they do not work in PowerShell or cmd.

## 0. What must be installed

| Tool | Version used | For |
|---|---|---|
| Blender | 5.3.1, at `C:/Program Files/Blender Foundation/Blender 5.3/blender.exe` (set `BLENDER=` for another place) | pictures |
| Python | 3.12 with `numpy`, `scipy`, `pillow` | captions, sound, checks |
| ffmpeg | 9.1 | joining and checking video |
| A separate Python environment | see `build/requirements-voice.txt` | voice and word timing |

```
python -m pip install numpy scipy pillow
python -m venv venv
venv/Scripts/python.exe -m pip install -r requirements-voice.txt
```

Then get the free voice model (Kokoro 1.0, Apache-2.0 licence, 354 MB together). It is too big for GitHub, so download the two files into `build/tts_model/`:

```
mkdir -p tts_model
curl -L -o tts_model/kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -L -o tts_model/voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

Then check that nothing is missing:

```
python check_setup.py
```

The first word-timing run also downloads the small Whisper "tiny" model.

The code was written and used on Windows with Git Bash. It uses the Windows fonts Segoe UI Black, Segoe UI Bold, Impact and Bahnschrift. On another system, change the font paths in `kit.py`, `film_post.py`, `film_breakdown.py` and `film_frames.py`.

Machine used: laptop with an RTX 4050 (6 GB) and 12 processor threads.

## 1. Start the film

```
python newfilm.py NAME [basic|crown|neon]
```

- `basic`: street, lamp, garage, home, door, classroom, hallway, pool, yard, chamber, bedroom, elevator shaft.
- `crown`: all of that plus the Sky Vault, train depot, Eclipse Pit, tunnel, house front, hill, truck, First Shadow, Mercer and the Syndicate.
- `neon`: `basic` plus the Death Timer city, Spire, bridge, Core, Lyra, guards, drones, wrist clocks, lightning.

It makes `NAME/` and `NAME_shots.py`, `NAME_cast.py`, `NAME_score.py`.

## 2. Story text

Put the story in `NAME/story.txt`, **one paragraph per line**, exactly as it was written. Leave the title out.

## 3. Voice settings

`NAME/voice.json`:

```json
{"voice": "af_bella", "speed": 1.2,
 "moods":  [["first words of a line", "first words of a later line", 1.27]],
 "pauses": [["words in a line", 0.35]],
 "speak":  {"00:00:00": "zero, zero, zero"}}
```

Speeds used: 1.05 to 1.12 quiet or grave, 1.2 normal, 1.24 to 1.28 fights and chases. `speak` is for anything that should be *shown* one way and *said* another.

```
FILM=NAME venv/Scripts/python.exe film_voice.py list      # what will be said, line by line
FILM=NAME VPY=venv/Scripts/python.exe bash film_voice.sh
```

This writes `voice.wav`, `seg.json` (time of each sentence), `words.json` (time of each word) and `dur.json` (length). Read the printed list of misheard words: spelling differences are fine, a missing word is not. Takes about 30 s for each minute of voice.

Print the sentence times and keep them beside you while writing shots:

```
python -c "import json;[print(i,round(s[1],1),s[0]) for i,s in enumerate(json.load(open('NAME/seg.json',encoding='utf8')))]"
```

## 4. New people, places and props

Add them to `NAME_cast.py`. Look for an existing one first ([04_CODE_REFERENCE.md](04_CODE_REFERENCE.md)). Make a test picture of each before using it.

## 5. Write the shots

This is most of the work. Go through the sentence list and write one function per shot. Pattern:

```python
@shot(sg(12),'street','night',[('steps',0),('boom',.4)])
def _(u,d,k,t):                                                   # what happens, in plain words
    f=u-.4; z=ss((f+.1)/.12)                                      # f = time since the hit, z = 0..1 during the hit
    put(noah,(0,2.4,0),L(20,-5,k),mouth='grit',aR=(L(150,70,z),10),lean=L(-10,24,z),head=(-4,6*math.sin(t*5)))
    bO.set(f if f>0 else None,(0,1.4,4),.5,False,False)
    light((1,.6,.2),(1,-1,6),200+600*hit(f,1,4))
    cam_((-1.0+1.2*k,-4.2+.4*k,3.2),(0,2.4,4.2),29,-4+5*k,hit(f,.15))
```

Work in sections of 40 to 90 shots, then check. Always write the comment: the breakdown is made from it.

## 6. Check without Blender (1 second)

```
FILM=NAME python film_cues.py
```

It reports phrases that do not exist, cues out of order, phrases that match an earlier place, shots under 0.4 s or over 5 s, and sounds outside their shot. Fix until it says `bad 0`.

## 7. Look at the shots

```
FILM=NAME bash film_preview.sh strips 0 45        # 4 small pictures of each shot
FILM=NAME bash film_preview.sh big 7 12 31        # 3 larger pictures of chosen shots
```

Open `NAME/preview.jpg` and *look at it*. For every shot ask:

- Is the action visible, and different in the four pictures?
- Are faces visible, or covered by an arm, prop or particle?
- Do people who talk to each other face each other?
- Is anything burned to white, too dark, cut at the edge or blocking the camera?
- Is the important thing in the middle or upper middle, clear of the captions at 72% height?

Fix and look again. Expect two or three rounds. **Never render the film without having seen every shot.**

## 8. Render

```
FILM=NAME FRDIR=C:/frames/NAME bash film_render.sh
```

- Three Blenders run side by side. Do not run more on a 6 GB graphics card, and do not run previews or sound at the same time.
- 2 to 4 frames a second here, so a 6-minute film takes 50 to 90 minutes.
- If it stops, run it again: finished frames are skipped.
- If you change shots, delete only their frames (frame numbers are in the breakdown) and run it again.
- `FRDIR` must be outside a synced folder. One minute of film is about 0.5 GB of frames.

## 9. Sound

Edit `NAME_score.py` (music plan), then:

```
FILM=NAME python film_sound.py          # needs NAME/cuts.json, which film_render.sh writes
```

## 10. Captions, joining, checks

```
FILM=NAME FRDIR=C:/frames/NAME OUTDIR=C:/frames/NAME_out bash film_finish.sh
```

Makes `NAME/NAME_full.mp4` and a smaller copy under 30 MB, then prints the size, number of frames, loudness and any black or frozen parts. Correct result: loudness about -14, peak below -1, no black or freeze lines.

Then look at a sheet of the finished file, and check that the voice is still understood through the music.

## 11. Breakdown

```
python film_breakdown.py NAME "Title" ../guide/breakdown C:/frames/NAME
```

# Narrated action films with Blender and Python

A complete, open method for making vertical, blocky-character, narrated action videos entirely from code: the study behind the style, the engine, ready-made characters, places and effects, and a breakdown of every shot of four finished stories.

![Every second frame of a big impact](guide/pictures/frames_01_crown_break_ink.jpg)

- **Voice first.** The story is spoken by a free, local voice, and the exact time of every word is measured.
- **No keyframes.** Each shot is a small Python function that calculates where everybody is at a given time, tied to the spoken words.
- **Everything is code.** Characters, places, effects, sound effects, music and captions. No paid services and no asset packs.
- **One rule above all:** every shot shows a character *doing* something.

```
story.txt -> voice -> time of every word -> shots tied to words -> frames -> captions + grade -> join with music and effects -> checks
```

## The study

| Page | What it covers |
|---|---|
| **[00 Want and do not want](guide/00_WANT_AND_DONT.md)** | **What the film must be and must not be, with a final checklist. Read this first** |
| [01 Lessons](guide/01_LESSONS.md) | How the method developed, mistakes and fixes |
| [02 The style](guide/02_THE_STYLE.md) | Pace, action, camera, colour, captions, with numbers |
| [03 Make a video](guide/03_MAKE_A_VIDEO.md) | Every step and command, from story to finished file |
| [04 Code reference](guide/04_CODE_REFERENCE.md) | Characters, places, props and helper functions |
| [05 Visual effects](guide/05_VISUAL_EFFECTS.md) | How each effect is built and when to use it |
| [06 Frame by frame](guide/06_FRAME_BY_FRAME.md) | Key moments, two frames at a time |
| [07 Voice and sound](guide/07_VOICE_AND_SOUND.md) | Narration, word timing, effects, music, levels |
| [08 Reference study](guide/08_REFERENCE_STUDY.md) | What was measured in the style being studied |
| Every shot | [Broken Shadow](guide/breakdown/story.md) · [Golden Crown](guide/breakdown/golden.md) · [Crown of All Shadows](guide/breakdown/pit.md) · [Death Timer](guide/breakdown/zero.md) |

## Quick start

You need Blender 5.3, Python 3.12, ffmpeg and a bash shell (Git Bash on Windows). Install the packages and the voice model as described in [03 Make a video](guide/03_MAKE_A_VIDEO.md), then:

```
cd build
python check_setup.py                # tells you what is missing
python newfilm.py mystory            # or: python newfilm.py mystory neon / crown
FILM=mystory VPY=venv/Scripts/python.exe bash film_voice.sh
FILM=mystory python film_cues.py
FILM=mystory bash film_preview.sh strips 0 6
FILM=mystory FRDIR=C:/frames/mystory bash film_render.sh
FILM=mystory python film_sound.py
FILM=mystory FRDIR=C:/frames/mystory OUTDIR=C:/frames/mystory_out bash film_finish.sh
```

`newfilm.py` starts you with a six-shot demo story. Run it once, then write your own story and shots.

## With an AI coding agent

Works with any coding agent that can run commands and look at pictures. Open this folder in it and paste:

> Read AGENTS.md, guide/00_WANT_AND_DONT.md and the other guide pages it names. Run check_setup.py and help me fix what is missing. Then make a full video from the story below, word for word. Write a separate action shot for every sentence, look at the preview of every shot and fix problems before rendering. Go through the checklist in 00_WANT_AND_DONT.md, then give me the finished mp4.
>
> (your story)

The engine, characters, places, effects, voice and sound are ready to use. The agent still has to **write the shots for your story**, about 25 to 33 for each minute, so the result depends on how carefully it works. Start with a one-minute story.

## What is in `build`

- `film_*`, `newfilm.py`, `TEMPLATE_*`: the tools for a new film.
- `story.py`, `kit.py`, `hero.py`, `cast.py`, `base.py`, `sets.py`: the engine, characters and places.
- `golden_*`, `pit_*`, `zero_*`, `shots.py`: the shot code of the finished films. Search them for a pose or an effect you need. Their word times are included, so the pictures can be rendered. The voice recordings are not included.

## Status

- All four films are finished.
- The tools for new films were tested from a fresh download of this repository: the six-shot demo story went through every step, from text to a finished 1080x1920 video with voice, captions, music and effects.
- That test ran on the computer the code was written on, with the programs already installed. A completely new computer, and other coding agents, have not been tried yet. Please open an issue if something fails.
- Used only on Windows 11 so far.

## Licence

Code and guide: [MIT](LICENSE). Use them, change them and sell what you make with them.

The stories quoted in `guide/breakdown`, and the pictures of the films, are included as study examples. They are not under the MIT licence: please write your own story.

Kokoro (voice), Whisper (word timing), Blender and ffmpeg have their own licences and are not included.

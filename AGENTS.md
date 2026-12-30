# For coding agents (Antigravity, Claude Code, Cursor, Codex and others)

This repository makes vertical, narrated action films with Blender and Python. The user gives you a story; you deliver a finished video.

## Rules

**Read [guide/00_WANT_AND_DONT.md](guide/00_WANT_AND_DONT.md) first.** It lists what the film must be and must not be, and ends with a checklist that you must go through before you deliver. The rules below are the short version.

1. **Every shot shows a character doing something.** No posed pictures with a moving camera. This matters more than anything else.
2. Use the story text word for word.
3. **You must write the shots yourself.** There is no automatic story-to-shots step. Expect 25 to 33 shots for each minute, each one a small Python function made for its sentence. Do not reuse one generic shot, and do not shorten the story to save work.
4. Look at the preview pictures of **every** shot before rendering, fix what is wrong and look again. If you cannot open images, tell the user, because the result will be poor.
5. At most three Blenders at once on a 6 GB graphics card, and no other heavy job while they render.
6. Keep frames outside cloud-synced folders (`FRDIR`, `OUTDIR`).
7. Ask the user before downloading anything or spending money on voices.

## Running commands

- Work inside `build/`.
- The commands in the guide are for **bash**. On Windows use **Git Bash**, not PowerShell, cmd or WSL. `NAME=value command` does not work in PowerShell. From PowerShell, call it like this:

```
& "C:\Program Files\Git\bin\bash.exe" -lc 'cd /c/path/to/build && FILM=mystory bash film_preview.sh strips 0 20'
```

- Rendering takes a long time (roughly 10 to 15 minutes for each minute of film on an RTX 4050). Run it in the background. If it stops, run it again: finished frames are skipped.

## Order of work

1. Read `guide/00_WANT_AND_DONT.md`, `guide/02_THE_STYLE.md`, `guide/03_MAKE_A_VIDEO.md` and `guide/04_CODE_REFERENCE.md`. Use `05` to `07` when you need an effect or a sound.
2. `python check_setup.py`, and fix what it lists.
3. `python newfilm.py NAME` (add `crown` or `neon` for more characters and places). Make the six-shot demo film first if this computer has never made one.
4. Put the story in `NAME/story.txt`, make the voice, and print the sentence times.
5. List the people, places and props the story needs. Reuse what exists and build the rest in `NAME_cast.py`.
6. Write the shots in parts of 40 to 90. Read a few shots in `golden_s1.py`, `pit_s2.py` or `zero_s1.py` first: they show the expected quality. After each part run `film_cues.py` and `film_preview.sh`, and look.
7. Render, make the sound, join, and check, as in guide 03.
8. Go through the checklist in `guide/00_WANT_AND_DONT.md` and fix every "no".
9. Give the user `NAME/NAME_full.mp4`.

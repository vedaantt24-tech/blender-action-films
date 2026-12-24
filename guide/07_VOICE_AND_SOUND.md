# Voice and sound

## Voice

- **Kokoro `af_bella`**, run on the computer, free, licence Apache-2.0. Any other Kokoro voice name works too.
- Each sentence is spoken separately with its own speed, trimmed, then joined with exact gaps. That is why the sentence times are known without measuring.
- The voice is brought to -16 LUFS before mixing.
- Long dashes are read as commas and "..." as a pause (`clean()` in `tts.py`).
- Check names and odd words with a short sample first. Names that worked: Noah, Maya, Kade, Rina, Elena, Zane, Lyra.
- Part 1 used ElevenLabs "Bella - Professional, Bright, Warm" (1 credit a letter, so a story of 7,600 letters costs about 7,600 credits). Never repeat a paid recording as a retry, and agree the cost before spending.

## Time of every word

`film_align.py` listens to the finished voice with Whisper "tiny", compares what it heard with the script, and takes the times of the matching words. Words it misheard are placed between their neighbours by length. The script's spelling is always kept. In the films, captions were within about 0.01 s of the voice (middle value) and 98% within 0.2 s.

## Sound effects

All effects are calculated with numpy in `sound.py`, `sound2.py` and `film_sound.py`. There are no samples, so nothing needs a licence. They are placed by the list in each `@shot`: `('boom',.4)` is 0.4 s after the cut, `('boom','said my name')` is on a spoken phrase.

| Group | Names |
|---|---|
| Hits | `boom bang slam smash stamp thud shove clang clank crack crumble click` |
| Movement | `whoosh swish steps skid spin rustle shrink` |
| Power | `zap riser rise shimmer choir drone buzz fire freeze laser drain` |
| Breaking | `glass smash rip crunch chain` |
| Feelings | `heart whisper whimper hush tick laugh` |
| Voices and creatures | `growl roar meow honk screech birds` |
| Objects | `ping beep pop boing glug splash toast sizzle scribble scratch door siren` |
| Weather | `rain wind thunder rumble` |

Rules: something for every visible action; `riser` 0.5 to 1 s before a big hit; `boom` on the frame of the hit; nothing (`hush`) before a very big one. About 2 to 3 sounds for each shot.

New effect: add to `F` in `film_sound.py`: `'name':(function returning samples, volume)`.

## Music

Also calculated: soft pad chords, a kick, hi-hat, clap and a plucked melody. `NAME_score.py` lists sections by story mood:

| Column | Meaning |
|---|---|
| start | `sg(i)` |
| beats a minute | 60 to 84 sad or tense, 88 to 112 normal, 120 to 140 chases and fights |
| chords | `Dm` tense, `Fj` light, `Hp` warm |
| drums | 0 none, 1 driving, 2 slow and heavy, 3 heartbeat only |
| melody level | 0 to 0.13 |
| pad level | 0.1 to 0.46 |

Change the section whenever the mood changes, usually every 10 to 25 s. Drop to `(…,60,Dm,0,0,.10)` just before the biggest moments.

## Mixing

- Voice at full level. Effects 0.56, lowered while the voice speaks. Music 0.40, lowered more.
- Finished at -14 LUFS, peak -1.5 dBFS.
- Whispered lines need +8 to 9 dB and less music under them.

## Checks

Run Whisper on the finished film and compare with the script: 94 to 96% of words were recognised in every film, nearly the same as for the bare voice. A lower result means music or effects are too loud. If an AI agent does the work, it cannot hear, so a person should judge the sound.

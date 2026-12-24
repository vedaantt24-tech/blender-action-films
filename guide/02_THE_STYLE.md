# The style, with numbers

These rules come from measuring the reference videos frame by frame, then from what worked in five films.

## Story shape

1. **First line states the rule of the world** ("In this world, the second you turn sixteen, a glowing clock locks onto your wrist").
2. The hero is at the bottom of that world and is quiet about it.
3. A public humiliation or a disaster.
4. A hidden truth is revealed, usually by a new ally.
5. A short, overwhelming reversal.
6. A bigger enemy or a bigger truth.
7. A warm ending with a small joke or a small mystery.

First person, past tense, short sentences, dialogue with "I said / she whispered". If someone else wrote the story, **use every word exactly as written.**

## Pace

| | Value |
|---|---|
| Voice | 190 to 220 words a minute |
| Gap between sentences | 0.08 s inside a paragraph, 0.20 s between paragraphs |
| Extra silence | 0.25 to 0.6 s only before or after a big moment |
| Shot length | average 1.8 to 2.4 s; shortest about 0.5 s; avoid more than 4 s |
| Shots needed | about 25 to 33 for each minute |

If a sentence is long, cut it into two or three shots at natural phrases.

## Action (most important)

Every shot needs all four:

1. **A real action** that shows the sentence: grab, slam, throw, run, turn, point, fall, hug, tap, kick.
2. **Three parts:** wind-up (0.1 to 0.3 s), a very fast hit (2 to 4 frames), follow-through that settles.
3. **Life everywhere else:** heads turn, bodies sway, people behind react. Use `sin(t*...)` with different speeds so nothing moves in step.
4. **A moving camera:** a slow push, slide or rise plus a small tilt change.

Show the *idea*, not only the words. "They steal our time" becomes numbers streaming off people's wrists up to a golden tower. "I shrugged it off" is not needed as a caption on a still face; make him shrug.

## Camera

- Vertical 9:16. Low and wide: camera height 1 to 3.5 units, people are about 5.2 units tall.
- Lens 22 to 26 mm for full bodies and places, 28 to 33 mm for waist-up, 34 to 37 mm for faces.
- Move 0.5 to 2 units during the shot. Tilt from about -6 to +6 degrees, changing direction from shot to shot.
- Shake only on hits: `hit(time_since_hit, strength)`, strength 0.05 for a tap, 0.15 for a landing, 0.4 for an explosion.
- For shock: dolly zoom (the camera moves back while the lens gets longer).

## Look

- Blocky bodies, big round white eyes with a black ring, chunky hair locks, thin glowing trim on clothes.
- The hero never shows his eyes. He acts with head tilts, body lean, arms and a smirk or gritted teeth.
- Dark, low-contrast background so glow stands out. Strong light from behind to cut out black clothes.
- Colour tells the story:

| Colour | Meaning |
|---|---|
| Cyan / electric blue | the hero's power, systems, clocks |
| Gold | the ally's power, wealth |
| Violet and black | living shadows, the abyss |
| Orange and red | fire, danger, alarms |
| White | impact, truth, the Council |
| Flat grey, no shadows | power has gone |

## Captions

- One or two words at a time, all lower case, no full stops or quotes.
- Font Segoe UI Black, 92 px on 1080x1920 (74 px when 17 letters or longer), white, 8 px black outline, soft black shadow.
- Centre at 72.5% of the height.
- Entry: starts 30 px low and smeared vertically, next frame 9 px low with less smear, then 5 px above, 2 px above, then still.
- A caption stays until the next word, at most 1.1 s.

## Impacts

See [06_FRAME_BY_FRAME.md](06_FRAME_BY_FRAME.md). White-hot flash, then for the biggest moments only: two black-and-white "ink" frames, one inverted, then colour with sparks, ring, debris and shake. Use ink 2 to 5 times in a whole film.

## Finish

- Slight contrast curve, 6% more colour, darkened corners.
- 1080x1920, 30 fps, H.264 CRF 18, AAC 256k, -14 LUFS, peak below -1 dBFS.

# How the method developed, and what went wrong

The method was built over five films, made with an AI coding agent (Claude Code) writing the Blender and Python code.

| Film | Length | Shots | What was new |
|---|---|---|---|
| ZERO (style test) | 0:27 | 21 | first engine, auras, bursts, ink frames, captions |
| I Was Born With a Broken Shadow, part 1 | 2:13 | 75 | the word-timed engine, a cast, nine places, living shadow, lion |
| The Golden Crown Woke Up | 6:38 | 170 | free local voice, eight new characters, halls, crowns, sky ring |
| The Crown of All Shadows | 6:03 | 172 | a giant, liquid darkness, crowds, a truck chase, melting floor |
| Everyone Has a Death Timer | 13:16 | 354 | neon city, digital clocks, lightning, rain, drones, crystal core |

## Decisions that paid off

- **Voice first, pictures second.** Every action is tied to a spoken word. When the voice was changed, the whole film re-timed itself.
- **No keyframes.** Each frame is calculated from its time, so frames can be made in any order, by several programs at once, and a stopped render continues where it was.
- **Action in every shot.** The first draft had posed characters and a moving camera. It looked like somebody explaining photos, and everything was re-choreographed.
- **Look at every shot before rendering.** Four small pictures of each shot catch almost every mistake in minutes instead of hours.
- **Check the finished file with programs:** number of frames, black or frozen parts, loudness, and whether speech recognition still understands the words.

## Mistakes and fixes

| Problem | Cause | Fix |
|---|---|---|
| Shots looked like posed photos | Only the camera moved | Every shot needs an action with wind-up, hit and follow-through |
| Glows burned out to white | Emission too strong, or a bright light close to a pale object | Keep emission about 1 to 3; keep `light()` 2.5 or more units from hands and faces and under about 300 |
| Characters facing away from each other | Sign of the turn | `rot` **plus** turns to the viewer's right (+x). A person on the left (x<0) needs plus, on the right minus |
| Arms hid faces | Raised arms point at a low camera | Raise arms sideways: `aR=(0,150)` instead of `(170,10)` |
| Pulled chips, crumbs, smoke covered everything | Particles too large or too near the camera | Use small bits, place them behind the action, check strips |
| Text and clocks cut at the frame edge | Placed at the hand | Pull them toward the middle of the character |
| Camera inside a pillar, crystal or crowd | Not visible in the code | Always look at preview strips before rendering |
| A cue fired at the wrong time | The phrase is spoken twice; `at()` finds the first one | Use a longer unique phrase or `sg(i)` |
| A shot used a prop that did not exist | Prop defined in another film's file | List the needed files in `NAME/packs.json` or build the prop in `NAME_cast.py` |
| `exec` inside a list lost its functions | Python scope | Load files in a plain loop with `globals()` |
| Whispered line could not be heard | Voice too quiet against music | Lift that line and lower the music under it |
| Rendering slowed to a crawl | Previews, captions and sound ran at the same time as the render. Six Blenders overfilled the 6 GB graphics card and each frame took 30 s | At most 3 Blenders on a 6 GB card (about 1.5 GB each). Run heavy jobs one after another |
| Sync folder filled with frames | The working folder was in a cloud-synced folder | Keep frames outside it (`FRDIR`, `OUTDIR`) |
| Audio could not be opened by Whisper | Version mismatch in the audio reader | Load sound with librosa or scipy and pass the samples |

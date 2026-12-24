# Visual effects: how each one is made and used

Everything is real 3D geometry with simple materials. Nothing is a video overlay except the grade, the ink frames and the captions, which Python adds afterwards.

## Base look

- **Renderer:** EEVEE, 16 samples, 1080x1920 (720x1280 at 150%), "Standard" view, no ray tracing. JPEG quality 95.
- **Glow:** a bloom node in the compositor. Threshold 0.95, strength 0.55, size 0.55. Only glowing materials reach it.
- **Lights:** one main light, one rim light behind, a sun, and up to two extra lamps for each shot. Only the main light and the sun cast shadows.
- **Bevels** of 0.02 to 0.2 on every box catch the light and stop the look from being flat.
- **Grade** (`film_post.py`): soft contrast curve, colour +6%, darker corners.

## Impacts

| Effect | Call | How it works | Use |
|---|---|---|---|
| Burst | `bO.set(f,place,size,ground,debris)` orange; `bW.set(...)` blue-white | From the moment of the hit: white ball for 0.22 s, 70 stretched sparks flying out and shrinking over 0.7 s, two rings growing for 0.5 s, 26 rocks that fall, and a short very bright lamp. `f` is seconds since the hit, `None` before it | size 0.2 to 0.4 for a slap or tap, 0.5 to 0.9 for a landing, 1 to 3 for explosions |
| Small pieces | `B_['spark'].set(f,place,speed,gravity,(spread),(push),life)` | A set of small boxes with fixed random directions, moved by throw and gravity | chips, glass, dust, frost, chain links, tears. Kinds: `chip water sheet spark mote crumb frost wood gold silver dust tear shardb link obs`, crown: `glass juice goo vio fsarm leaf`, neon: `cyb gob redb glz marb puds` |
| Stream of pieces | same, with `(t*1.2)%.9` as time | repeats for ever | sparks from a wheel, embers, rising motes (gravity below 0) |
| Shake | last input of `cam_` with `hit(f,.2)` | random camera offset that fades | every impact |
| Ink frames | `INK+=[time]` at the end of the shots | 2 black-and-white frames and 1 inverted. Bright areas and edges are kept | only the 2 to 5 biggest hits |
| Ring waves | `show('wave0',place,(90,0,0),radius)` with radius growing over time | thin glowing ring; (90,0,0) lies on the ground, (0,0,0) stands facing us | shockwaves, voices, pulses, heartbeats |
| Light rays | `raysat(place,seconds,t,size)` | 24 to 26 long tapered boxes round a point, flickering | power released |
| Pillar of light | `show('shock',place,(0,0,90*t),(w,w,1))` | three see-through cylinders | blast into the sky |

## Powers

| Effect | How it is made |
|---|---|
| **Aura** `aS` violet, `aK` fire, `aN` blue: `.set(on,place,t,power)` | An open tube of flame round the person. A noise texture moves upward and is cut hard into torn flame shapes, brighter inside. Plus a dashed ring on the ground, 30 rising light streaks and a lamp |
| **Living shadow** | A copy of the hero with pure black, non-shiny material and a violet edge that appears only where the surface turns away. White-hot glasses. It hangs on a hinge so it can peel up from the ground (`up` 0 to 1). A cracked crown floats above |
| **Golden shadow** | The same idea with gold inside and pale gold edges |
| **Flame lion** | Boxes for body and head, about 100 curved flame locks as a mane that breathe with `sin`, separate jaw and legs |
| **First Shadow** | Jagged black plates, more than 100 small glowing eyes, 26 swinging strips instead of legs, a crown of three flame rings. The chest plates are on hinges; behind them a glowing disc and crack lines |
| **Crowds of shadows** | 110 copies of one tiny body mesh. `stream` flies them from A to B, `drain` pulls them down a spiral, `swarm` places them with your own function |
| **Lightning** (neon) | 8 ready-made jagged bolts for each colour, one unit long. `ARC` picks a new one 24 times a second and stretches it from A to B. `CRACKLE` puts several short ones round a point |
| **Fusing crowns** | Two half crowns circle in and shrink the distance to 0; on the hit they are swapped for a full crown with `back()` and a burst |

## Glowing things with text

- **Floating clocks:** a text object whose letters are changed every frame, a thin frame, and a dark see-through panel behind it so digits stay readable. They always turn to the camera.
- **Rank signs:** hexagon ring, letter, dark plate. They arrive at 2.6 times their size and slam down to normal in 0.16 s.
- **Phone:** the screen only glows and never reflects light, otherwise its own glow washes out the text.
- **System window** (`Panel` in `kit.py`, used in ZERO): opens as a dot, a line, then a box within 0.2 s, with jumping text for half a second.

## Weather and air

- **Rain:** 150 thin see-through sticks falling in a box round the camera, looping. Splashes with `wet(t)`. Wet ground is simply a smooth, dark floor.
- **Storm light:** raise `amb` for a moment: `amb('storm2',1+2*hit(u-.4,1,4))`.
- **Smoke:** 16 soft balls that grow, drift and shrink. Keep them behind the action.
- **Clouds:** 150 big pale balls and a flat sheet under them.
- **Liquid darkness:** a wavy sheet with a nearly black, glossy material and a violet edge. It slides by one wave length and jumps back, which cannot be seen.
- **Melting floor:** `show('goo',place,(0,0,0),radius)` growing, with `bubbles(...)`; people and furniture sink through the floor.
- **Searchlights:** see-through cones with very low opacity (about 0.06).

## Destruction

- **Window:** 63 glass tiles that fly outward when told (`window(seconds)`).
- **Drone cut in half:** two halves on separate hinges, a glowing face between them.
- **Masks:** each has two halves that slide apart and fall.
- **Doors and gates:** hinged or sliding leaves. Move the leaf object, for example `GDL[0].location.x`.
- **Explosion of lamps:** hide the lamp, set two or three kinds of pieces at its place, one burst, fade the lamp.

## Camera effects

- **Dolly zoom:** `ln=L(24,56,z); cam_((0,3-.235*ln,3.8),(0,3,4.3),ln)`.
- **Whip pan:** move the look-at point with a fast `ss((t-word)/.2)`.
- **Falling:** the camera looks down a shaft while rings race past (`shaft(t,52)`).
- **Orbit:** `a=R(-140+110*ss(k)); cam_((8*math.cos(a),4+8*math.sin(a),8),(0,4,8),29)`.

## Good combinations

| Moment | Recipe |
|---|---|
| Slap or tap | small `bO` 0.22, chips or dust, shake 0.18, `clang` or `shove` sound |
| Heavy landing | person drops 0.7 and springs back, `bW` 0.8 with ground ring, dust, shake 0.35, `boom` |
| Huge reveal | light and music fade for half a second, then burst, ink, shockwaves, `boom` with `choir` |
| Sadness | slow push, one small lamp, long lens, almost no movement except breathing, `hush` |
| Joke | freeze for a beat, then a pop with `back()`, `boing` |

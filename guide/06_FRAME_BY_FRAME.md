# Frame by frame

Real frames from the finished videos. The number is the frame in the film; the number in brackets counts from the first picture. 30 frames are one second.

## 1. The biggest kind of hit, with ink frames (Part 2, shot 75)

"because she broke the First Crown in half before you were born". Code: `golden_s2.py`, search `'because she broke the'`.

![Crown break](pictures/frames_01_crown_break_ink.jpg)

| Frames | What happens | Made by |
|---|---|---|
| 5196-5200 | crown held high, trembling; arms start to swing | `lift_`, arms from 158 degrees |
| 5202 | arms whip down in about 5 frames | `z=ss((f+.16)/.16)` |
| 5204 | contact: white-hot ball hides everything | `bO` core, 0.22 s |
| 5205-5207 | ink: two black-and-white frames, then one inverted | `INK+=[at('in half before')+.02]` |
| 5208-5212 | colour returns: sparks at full length, rings growing, lamp still bright | `bO` size 0.8, `bW` 0.05 s later |
| 5214-5220 | the two crown halves fly apart, gold and silver bits rise, rocks tumble | `hsilv`, `hgold`, `B_['gold']`, `B_['silver']` |
| 5222-5226 | light drops, pieces fall, the pose settles | lamp fades with `hit(f,1,4)` |

## 2. A quick comic hit (Part 2, shot 14)

"Maya slapped his hand away." Code: `golden_s1.py`, `@shot(sg(8),'garage'...`.

![Slap](pictures/frames_02_slap.jpg)

| Frames | What happens |
|---|---|
| 868-872 | wind-up: arm raised behind, body twisted back |
| 874 | the arm crosses in about 4 frames (0.13 s); the word "slapped" appears on the same frame |
| 876 | flash at the contact point, both people lit |
| 878-884 | small burst, chips jump out of the bag |
| 886-890 | ring passes, the shard spins away |
| 892-898 | chips fall, Toby leans back with huge eyes |

## 3. A power bursts out (Part 3, shot 128)

"The cracks on the First Shadow's chest burst wide open." Code: `pit_s3.py`, `@shot(sg(90)...`.

![Chest burst](pictures/frames_03_chest_burst.jpg)

Before the word, light only leaks and flickers. On "burst" come the ink frames, normal and then inverted. Armour pieces and the ring fly for 8 frames, then the light rays take over and stay, so the energy does not drop after the hit.

## 4. How a caption appears (every frame)

![Caption entry](pictures/frames_04_caption_entry.jpg)

Frame 29: the new words are 30 pixels low and smeared up and down. Frame 30: 9 pixels low, less smear. Frames 31 and 32: slightly above the final place. From 33: still. The old words disappear in the same frame.

## 5. Two giants collide (Part 2, shots 122 to 123)

![Shadow clash](pictures/frames_05_shadow_clash.jpg)

The cut to the giants comes 4 frames before contact, so the viewer sees them for a moment, then the flash. The ink frame lands on the word "collided", about 7 frames after the first flash: two accents instead of one.

## 6. Shadows stand up (Part 2, shot 21)

![Shadows rise](pictures/frames_06_shadows_rise.jpg)

The shot waits almost three seconds with small movements only, then on "stood up" four shadows shoot out of the floor in about half a second (`eo`, fast start and soft stop) while the room darkens by half and a violet lamp comes on. Waiting makes the move feel bigger.

## 7. A wave of fire (Part 2, shot 109)

![Fire wave](pictures/frames_07_fire_wave.jpg)

Kade's arms are already back while he roars. The wave starts low on "sending", rolls away from us and grows to full height on "tidal wave". Its light moves with it and turns the masks from blue to orange before the flames hide them.

## 8. The floor melts (Part 3, shot 16)

![Floor melts](pictures/frames_08_floor_melts.jpg)

Black liquid opens from one point to the whole floor in about a second. The table sinks and tilts, plates slide in, and everybody jumps back with arms up at slightly different times. Then the cut goes low over the bubbles.

## 9. The clock reaches zero (Death Timer, shots 45 to 46)

![Clock hits zero](pictures/frames_09_clock_hits_zero.jpg)

The red close-up holds on "one". The cut at 2573 changes everything at once: red to blue, close to far, front to back. The burst starts on the second frame of the new shot, ink follows at 2576 to 2578 (normal, then inverted), then rays and a ring. By 2590 only rain and the clock are left, and that quiet is the point.

## 10. Blocking the batons (Death Timer, shot 217)

![Block](pictures/frames_10_block.jpg)

Zane holds the pose for ten frames before contact. White flash at 14366, ink at 14368, colour back by 14370. After that the lightning keeps moving for the rest of the shot, gold from the batons and blue from his timer, so the hold still feels alive.

## Make your own strip

```
python film_frames.py C:/frames/NAME_out 1200 1230 2 strip.jpg            # every 2nd frame
python film_frames.py C:/frames/NAME_out 1200 1215 1 strip.jpg .62 .82    # only a band of the picture
```

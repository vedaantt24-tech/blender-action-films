# Code reference

All of this is available inside a shot function.

## Units and directions

- 1 unit is about a hand's width; a person is about 5.2 units tall: feet 0, belt 2, shoulders 3.9, eyes 4.7.
- x = right, y = away from the camera, z = up. The camera stands at negative y and looks toward positive y.
- `rot` 0 looks at the camera, **plus turns to the viewer's right**, minus to the left, 180 is back to us. Two people facing each other: left one about +45, right one about -45.
- All angles are degrees. Times are seconds.

## Time

| Name | Meaning |
|---|---|
| `t` | time in the film |
| `u`, `d`, `k` | seconds since the cut, length of the shot, `u/d` from 0 to 1 |
| `at('some phrase')` | when that phrase is spoken (first place it occurs) |
| `sg(i)` | start of sentence i |
| `f=t-at('hit it')` | seconds since a word: the usual way to time a hit |

## Curves

| Function | Use |
|---|---|
| `ss(x)` | smooth 0 to 1. `ss((u-.4)/.2)` goes from 0 to 1 between 0.4 and 0.6 s |
| `eo(x)` | fast start, soft stop |
| `back(x)` | 0 to 1 with a small overshoot: pops, stamps, appearing things |
| `L(a,b,z)` | from a to b as z goes 0 to 1 |
| `hit(f,strength,speed=7)` | jumps to strength at f=0 and fades: shake, flashes, recoil |
| `pulse(t,speed)` | 0 to 1 to 0 forever |
| `talk(t)` | mouth flapping: `mouth='flat', op=.7*talk(t)` |

## People: `put(person,(x,y,z),rot,scale, ...)`

| Input | Meaning |
|---|---|
| `aR=(forward,side)`, `aL=` | arms. (0,0) hangs, (90,0) straight ahead, (180,0) up, (0,90) out sideways, (0,150) raised to the side. Side **minus** with a raised arm reaches across the body |
| `lR=`, `lL=` | leg forward (plus) or back (minus). Sitting: 84 to 88 |
| `lean=` | body forward (plus) or back |
| `side=` | body tilt to the side; `tw=` twist |
| `head=(down,turn)` | plus is chin down; plus turns to the viewer's right |
| `drop=` | lowers the body: kneeling about 0.85 with one leg 74 and the other -24 |
| `mouth=` | the hero: `''` smirk, `'grit'` clenched teeth. Others: `'flat'` or `'grin'` with `op=` 0 to 1 for how far open |
| `wide=` | eye size: 0.6 tired, 1 normal, 1.4 shocked |

Ready movements to pass with `**`: `walk(t,speed,swing)`, `run(t)`, `idle(t)`, and `mix(a,b,z)` to blend from one to another (also `mix(run(t),dict(...),z)` to stop running into a pose). Move the person yourself: `y=9-3*u`.

Sitting on the ground: height -1.55 with both legs about 86. Sitting on an edge: height -1.5, legs 45 to 56.

### Who exists

| Pack | Names |
|---|---|
| always | `noah` (the hero), `claire`, `toby`, `maya`, `kade`, `mum`, `dad`, `stu[0..5]` (townspeople), `gd[0..2]` (guards with `.spear`) |
| `basic` | `rina`, `elena`, `vale`, `hc[0..2]` (masked Council), `rsh` (golden shadow), `tsh msh ksh clsh esh` (friends' shadows) |
| `crown` | `mercer`, `syn[0..2]`, `fs` (First Shadow) |
| `neon` | `lyra`, `fath`, `eg[0..5]` (elite guards with `.shl` shield and `.bat` baton) |

New person, in `NAME_cast.py`:

```python
sam=Kid('sam',coat,trim,skin,hair,'spiky'|'bob'|'long'|'curly',seed,inner=shirt,iris=eyecolour,angry=False); PEOPLE.append(sam)
```

Colours are linear RGB from 0 to 1 and look brighter than expected: dark clothes are about 0.02 to 0.1. Then add boxes to `sam.body`, `sam.head`, `sam.armR` for extras (see Lyra in `zero_cast.py`).

### Special characters

| Call | Notes |
|---|---|
| `shade.put(up,loc,rot,scale,eyes,crown,t,...pose)` | the hero's living shadow. `up` 0 flat on the ground to 1 standing; `eyes` 8 to 14 glow; `crown` 0 to 1.3 |
| `G(loc,rot,scale,t,crown,...pose)` | Rina's golden shadow |
| `BS(person,loc,rot,scale,...pose)` | any friend's shadow |
| `lion.put(loc,rot,scale,t,roar,gait,crouch,look)` | flame lion, each 0 to 1 |
| `HC(i,loc,rot,scale,t,mask=True,halo=True,...)` | Council member |
| `FS(loc,rot,scale,t,open_,crack,crown,...)` | First Shadow; scale 3 to 6; `open_` opens the chest |
| `chest()` | point in front of its chest |

## Camera and light

| Call | Notes |
|---|---|
| `cam_((x,y,z),(look x,y,z),lens,tilt,shake)` | call once at the end of every shot |
| `light((r,g,b),(x,y,z),energy)` | one extra lamp; add `True` as the last input for a second one. 150 to 400 near people, 600 to 3000 for places. Keep 2.5 units from faces and hands |
| `amb('mode',strength)` | change the sky and main light during a shot (fade: `amb('night',1-.5*k)`) |
| `noshadow()` | switches real shadows off |

Light modes (third input of `@shot`): `day dusk night in innight void sky storm burn morn pit flat sunup tun neon storm2 heaven starry alarm dusk2`. A main light (front left) and a rim light (behind) follow the camera automatically.

## Places (second input of `@shot`)

| Pack | Places |
|---|---|
| always | `street lamp garage home door class hall pool yard void` |
| `basic` | `chamber` (black glass, pillars), `bed` (bedroom with open window), `shaft` (call `shaft(t,speed)`) |
| `crown` | `vault depot pit tunnel front hill`; call `ocean(t)` in the pit, `tunnel(t,speed)` in the tunnel |
| `neon` | `over` (overpass), `vista` (edge with city beyond), `edge` (same edge seen from the front), `ledge` (under the highway), `lower` (neon street), `upper` (above the clouds), `bridge` (marble), `core` (crystal room) |

`''` gives no place at all, `void` a dark floor with rings: good for ideas and close-ups.

New place: `g=newset('attic')` then build boxes with parent `g`. Floor at height 0, open toward negative y, walls 10 to 14 high, something bright at the back.

## Props

`show('name',(x,y,z),(rx,ry,rz),scale)` shows a prop for this frame. `held('name',person,left=False,rot=(0,0,0),scale=1)` puts it in a hand. `hand(person,left)` returns the hand's position.

- always: `bike bike2 bike3 wrench chips onechip cake note rule0..2 clock pan book0..2 page pencil ice doorp glowball cone wolf shield hawk`, rank signs with `tag('S',place,seconds)`
- `basic`: `shard fullcrown hsilv hgold toaster orb skyring card backpack chips2 chips3 bacon spatula pancakes plate book4 book5 bundle shoebox boxlid lift stars slice bird0..5 wave0..4 wspear0..6 firewave shock vlid`
- `crown`: `crate cage0 cage1 sunwall lantern pizza truck rack toast1 juice oldpage flare lighter picnic bfly goo ocean stonefloor rays theend gateL gateR sspark gspark`
- `neon`: `crate zfile battery stopw gkey soda0 soda1 net infin console clouds plat gdoors bar0 bar1 crystal lmp0..7 tkn0..7`

New prop: `x=prop('key',empty('key'))`, then build round (0,0,0) with parent `x`.

Building blocks: `box((w,d,h),(x,y,z),material,parent,bevel,(rx,ry,rz),taper=1)`, `disc(radius,place,material,parent,r0=inner radius)`, `tube([points],thickness,material,parent)`, `text('ABC',size,place,material,parent,font=IMPACT)`, `ico(name,material,parent,radius)`, `mat('name',(r,g,b),glow,rough=.5,metal=0)`, `blend('name',(r,g,b),opacity)` for glass and light, `brickmat(...)` for tiles and bricks. A material name is created once: use a new name for a new colour.

## Neon-pack helpers

| Call | Notes |
|---|---|
| `HOLO('00:12:00','c'\|'g'\|'r',place,size)` | floating digital clock with any text, turns to the camera |
| `ZCK(text)`, `LCK(text)` | the same, above Zane's or Lyra's wrist |
| `WB.add('zx')`, `WB.discard('zx')` | wrist bands: `z0` blue ring, `zx` cracked black, `zc` clean cyan, `lg lr lb` Lyra gold, red, blue |
| `ARC('c','from','to',t)`, `CRACKLE('c',place,t,size,count)`, `ZAP(t)` | lightning; colours `c g r w` |
| `digits(function,count)` | up to 170 flying numbers; the function returns `(place,size)` or `None` for each |
| `rain(t,(x,y,z),w,d,h)`, `wet(t)` | rain and splashes |
| `DRONE(i,place,t,turn,tilt,cut)`, `BEAM(i,from,to,radius)` | patrol drones and searchlights; `cut` above 0 slices the drone in half |
| `CRYSTAL(t)`, `skyclock('sky0',place,t)`, `vdoor(place,open)` | core, clocks in the sky, vault doors |

## Files and what they hold

| File | Holds |
|---|---|
| `kit.py` | boxes, materials, the body skeleton `Char`, `Aura`, `Streaks`, `Burst`, `Panel`, `hide`, `hrset` |
| `hero.py` | the hero, built from a front/side/back character sheet |
| `cast.py` | `Kid`, `Shadow`, `Lion`, phone, bike and small props |
| `base.py` | render settings, bloom, brick material |
| `sets.py` | first ten places |
| `story.py` | the engine: `at`, `shot`, `state`, `put`, camera, lights, render modes |
| `fastmerge.py` | joins small meshes at start-up |
| `film_head.py`, `film_tail.py` | loaded at the start and end of every `NAME_shots.py` |

Render modes of `story.py` (used by the scripts): `cuts`, `strip A B`, `stills 3:.5,7:.2`, `frames K N`, `save` (writes a `.blend` file), `prof 100` (speed).

## Speed rules

- Never set `hide_render` directly on many objects each frame. Use `hide(...)` or `hrset(...)`, which write only real changes.
- Keep `film_tail.py` at the end of the shots file. It removes unused places and people.
- Build many small things (windows, stones) as **one** mesh. See `tower()` in `zero_cast.py`.
- Many copies of one thing: share one mesh between objects. See `crowd()` in `pit_cast.py` and `digits` in `zero_cast.py`. Add their names to `skip` so they are not merged.

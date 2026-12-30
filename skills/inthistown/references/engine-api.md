# Engine, on one page

```python
from engine.kit import *
F = FILM = Film('ep02-slug', frames=408)            # 24 fps; 17 frames = one beat
F.say('L1', .10, [['In','this','town,'],['*the','*rule.*']], y=.80)   # voice line at .10 s; *word* = big gold
F.effect('ink', 255, 3)                                 # effect, first frame, length in frames

@F.shot('S1', 0, 68)                                    # first frame, one past the last
def s1(S):
    """What we see. This text is the shot description."""
    S.w.sky('dusk'); S.w.cobbles(-5, 5, -12, 40); S.w.street(60)
    a = cast.tobi().track(S.T); a.cat.track(S.T); S.portrait((0, 0, 2))
    def pose(t, tg):                                    # t = seconds in this shot, tg = seconds in the film
        a.stand(t); a.pockets(); a.face.set(lid=.46, mouth=F.lips('L1', tg)); a.cat.pose(tg)
        S.cam.look((0, -4, 1.4), (0, 0, 1.8), 40)
    return pose

@F.sound
def mix(M): M.add(sound.boom(), F.at(255), 1.2, send=.3)
```

**Every frame is a function of time.** No randomness inside `pose` (make a list of random numbers outside), nothing remembered from the last frame.
**Anything that moves must be tracked**: `S.T.add(obj)`; numbers with `S.T.val(holder, 'path')`; hide/show with `S.T.vis(obj)`.
Units: Tobi is about 2.2 tall. +Z up. Everyone faces -Y. The street runs along Y. To face the giant: `a.at(0,0,0, math.pi)`.

## Time helpers
`clamp lerp span(t,a,b) smooth ease_in ease_out ease_io back` (0..1 in, 0..1 out) · `spring(t)` settles at 1 with overshoot · `ring(t, freq, damp)` a hit that rings out · `blink(t, [times])`

## People: `cast.tobi() nella() baron() neighbour(seed) collector_mesh()`
| | |
|---|---|
| `a.at(x,y,z,turn)` | place and turn |
| `a.stand(t)` / `a.walk(t, speed, stride)` | breathing / a full walk; speed .7059 = one step per beat |
| `a.pockets()` · `a.arm('L', fwd, out, twist, bend)` · `a.leg('R', fwd, bend, out, foot)` | radians, after stand or walk |
| `a.hips a.chest a.neck a.head a.move a.root` | joints; set `.rotation_euler`, negative x leans back |
| `a.face.set(lid, look=(x,z), brow, angry, mouth, lids=(l,r), brows=(l,r))` | mouths: rest flat smile grim small mid open wide shout o uhoh |
| `F.lips(line, tg, rest='rest', loud=False)` | the right mouth for this moment |
| `a.cat.pose(t, awake=0, mew=0, twitch=0)` | the cat |

## Places: `S.w.`
`sky(dusk|night|dawn|storm|space, clouds, seed)` · `sun(rot, color, power)` · `lamp(at, aim, color, power, size)` · `cobbles(x0,x1,y0,y1)` · `street(length, half, y0)` · `house(seed=)` · `barrel()` · `bowler()` · `moon(r)` · `rubble(n)` + `fly(o, t, from, velocity)` · `dust(n)` · `cracks(n, size)` · `letter_z(mat)` · `CLOUD['cover']` animates the clouds away

## Shapes and materials
`puff(name, (x,y,z), mat, parent, loc, rot, sq, sqz, taper)` the soft toy block · `box(…, bevel)` · `ball` · `lathe(profile)` · `tube(points, radii, flat)` · `torus` · `plate(outline)` · `empty(name, parent, loc)`
`mat(name, '#hex', rough, metal, coat, sheen, tex='knit'|'rib'|'rough', tex_scale, tex_depth)` · `glow(name, '#hex', strength)` · `copy_ob(o)` is free, use it for crowds · `join([...], name)`

## Camera and light
`S.cam.look(from, at, lens_mm, focus=point, roll, shake, t=tg)` · `S.cam.d.dof.aperture_fstop = 1.8` · `S.portrait(face_point, side, key, rim, front=-1, k=size)`

## Effects (`F.effect(kind, frame, length, ...)`)
`ink(invert, thick, fade)` · `flash(amp, color)` · `zoom(amp, c)` · `shake(amp)` · `lines(amp, c, color)` · `chroma(amp)` · `dark(amp)`

## Sound: `sound.` and `M.add(sound, seconds, gain, pan, bus='sfx', send=echo)`
Music: `pluck celesta sub brass choir bell kick taiko clap hat tick drone` · Effects: `step stomp clank whoosh riser boom debris wind ting purr heart poof plop mew`
`M.gate(a, b, level=0)` cuts the music (the silence!), `lp=620` muffles it. Put music on `bus='music'`. **Music is one fixed track**, `assets/background.mp3`: the engine plays it in every film from 0:00 and ignores synth music. `M.gate()` still cuts it for the silence. Effects stay synthesised.

## Speed
A preview frame takes 4 to 6 s on a laptop CPU, a final frame 15 to 40 s, a second or two on a good graphics card (found automatically). Renders resume.
Slow things: big glass, many lamps (stay under 8), skin close-ups. Free things: copies, more frames of the same set.

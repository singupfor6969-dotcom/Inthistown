"""EP 01: NEVER WAKE THE CAT. 17 seconds, 10 shots, 24 fps, 17 frames to the beat (84.7 bpm)."""
from engine.kit import *

F = FILM = Film('ep01-never-wake-the-cat', frames=408)
S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, END = 0, 68, 110, 153, 187, 212, 238, 255, 306, 340, 408      # every cut, in frames
SIDE = 3.1            # how much bigger the Baron is than his rig
CRASH, THUD = 314, 374

# ------------------------------------------------------------------ voices and captions (they come first: the picture follows)
F.say('L1', .10, [['In', 'this', 'town,'], ['you', 'never', 'wake'], ['*the', '*cat.*']], y=.80, until=F.at(S2))
F.say('L2', F.at(S2) + .06, [['You!'], ['pay', 'your'], ['*taxes!*']], 'shout', y=.80, until=F.at(S3), gain=1.25)
F.say('L3', F.at(S3) + .02, [['Shh.'], ["She's", 'sleeping.']], 'whisper', y=.80, size=1.12, until=F.at(S4))
F.say('L4', F.at(S4) + .08, [['I', "don't"], ['*care!*']], 'shout', y=.82, until=F.at(S5), gain=1.35)
F.say('L5', F.at(S6) + .10, [['Oh,', 'no.']], 'whisper', y=.84, size=1.2, until=F.at(S7))
F.say('L6', F.at(CRASH) + .42, [['Sorry!']], 'whisper', y=.80, size=1.1, gain=.62, send=.9, until=F.at(S10))
F.say('L7', F.at(END) - 1.13, [['And', "that's", 'why...']], y=.80, until=F.dur)
MEW = F.at(S7) + 3 / 24
from engine.post import Caption
F.caps.append(Caption(['mew.'], [MEW], MEW, F.at(S8), [['mew.']], 'whisper', .82, .95))

# ------------------------------------------------------------------ picture effects
F.effect('ink', S8, 3, invert=True, thick=1.6); F.effect('ink', S8 + 3, 2, invert=False, thick=1.6); F.effect('ink', S8 + 5, 7, invert=True, fade=1.0, thick=1.3)
F.effect('zoom', S8 + 5, 18, amp=.20, c=(.5, .62)); F.effect('chroma', S8, 26, amp=.012); F.effect('shake', S8, 34, amp=.030); F.effect('lines', S8 + 5, 16, amp=.55, c=(.5, .60), color=(1, .96, .85))
F.effect('lines', S4 + 2, 24, amp=.30, c=(.5, .42), color=(1, .75, .45)); F.effect('shake', S4 + 2, 22, amp=.012)
F.effect('dark', S5, S7 - S5 + 14, amp=.10); F.effect('flash', S5 + 12, 5, amp=.22, color=(.75, 1, .85))
F.effect('ink', CRASH, 2, invert=False); F.effect('flash', CRASH + 2, 7, amp=.9); F.effect('shake', CRASH, 16, amp=.022)
F.effect('shake', THUD, 22, amp=.026); F.effect('chroma', THUD, 8, amp=.006)

# ------------------------------------------------------------------ the set, shared by most shots
def zzz(S, seat, n=3):
    m = glow('zz', '#fff6da', 1.5); zs = [world.letter_z(m) for _ in range(n)]
    for z in zs: z.parent = seat; S.T.add(z)
    def pose(t, on=1.0):
        for i, z in enumerate(zs):
            k = (t / 1.9 + i / n) % 1; z.location = (.30 + .16 * k + .05 * math.sin(k * 7), -.12, .40 + .62 * k); z.rotation_euler = (0, .25 * math.sin(k * 6 + i), 0); z.scale = (.30 * (.35 + k * .75) * smooth(k * 5) * smooth((1 - k) * 4) * on + 1e-4,) * 3
    return pose

def army(S, rows=8, y0=5.2, dy=1.75, seed=3):
    """The tax men, in two blocks with a lane down the middle."""
    r = random.Random(seed); m = cast.collector_mesh(); m.location = (0, 0, -60); out = []
    for j in range(rows):
        for sx in (-1, 1):
            for i in range(3):
                o = copy_ob(m, scale=1.0); o['h'] = (sx * (1.75 + i * .98) + r.uniform(-.06, .06), y0 + j * dy + r.uniform(-.1, .1), 0); o['p'] = r.random(); out.append(o); S.T.add(o)
    return out
def army_stand(A, t):
    for o in A: o.location = (o['h'][0], o['h'][1], .05 * abs(math.sin(t * 4.45 + o['p'] * .7))); o.rotation_euler = (0, .03 * math.sin(t * 4.45 + o['p']), 0)

def giant(S, y=12.5, k=1.0):
    b = cast.baron().track(S.T); b.root.scale = (SIDE,) * 3; b.at(0, y)
    S.w.lamp((-9, y + 7, 13), (0, y, 8), '#ff7ac0', 9000, 5); S.w.lamp((7, y - 13, 9), (0, y, 7), '#ffe9d0', 5200 * k, 6); S.w.lamp((9, y + 5, 10), (0, y, 8), '#6f9cff', 5200, 4)
    return b
def looming(b, t):
    """How the Baron stands at the first frame and the last: both shots call this, so the loop is seamless."""
    b.stand(t * .8, 2.0); s = math.sin(t * 2.2)
    b.hips.rotation_euler = (.10, .03 * s, 0); b.chest.rotation_euler = (.10 + .015 * s, 0, .02 * s); b.neck.rotation_euler = (.22, .02 * s, 0); b.arm('R', .25, .50, .25, .75); b.arm('L', .25, .50, .25, .75)
    b.face.set(lid=.32, look=(0, -.7), angry=1, mouth='grim'); b.cog.rotation_euler = (0, t * 2.2, 0)

def crowd(S):
    """Neighbours along the walls who know the rule: finger on the lips."""
    P = []
    for i, (x, y) in enumerate([(-3.5, 1.5), (3.45, 2.3), (-3.6, 3.9), (3.7, .2)]):
        n = cast.neighbour(i + 1).track(S.T); n.at(x, y, 0, .85 if x > 0 else -.85); n.stand(0); sd = 'L' if x > 0 else 'R'; n.arm(sd, 1.25, .05, 1.0, 1.85); n.arm('R' if sd == 'L' else 'L', .1, .16, 0, .2); P.append(n)
    def pose(t):
        for i, n in enumerate(P): n.stand(t, seed=i); n.neck.rotation_euler = (.06, 0, 0); n.face.set(lid=max(.05, blink(t, [.9 + i * .37])), look=(.5 if n.root.location.x < 0 else -.5, .1), mouth='o', brow=.7)
    return pose

def street(S, sky='dusk', y0=-30, length=74, sun=True):
    S.w.sky(sky); S.w.cobbles(-5.4, 5.4, max(y0, -16), y0 + length); H = S.w.street(length, y0=y0, seed=5)
    if sun: S.w.sun((math.radians(64), 0, math.radians(152)), '#ffb37a', 3.2)
    return H

def tobi_walk(a, t, tc):
    """Hands in pockets, half asleep, one step per beat."""
    a.walk(t, speed=.7059, stride=.50); a.pockets(); a.face.set(lid=max(.46, blink(tc, [1.3])), look=(0, .06), mouth='rest'); a.cat.pose(tc)

# ------------------------------------------------------------------ shots
def walking(S, first):
    H = street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); b = giant(S); A = army(S); folk = crowd(S); z = zzz(S, a.mount)
    li = [S.w.lamp((0, 0, 0), (0, 0, -1), c, p, s) for c, p, s in (('#fff3e6', 210, 2.4), ('#ff8ad8', 380, 1.6), ('#7aa8ff', 240, 1.4))]; S.T.add(*li); V = 1.05; D = 68 / 24
    puffs = S.w.dust(18) if not first else []; S.T.add(*puffs) if puffs else None
    def pose(t, tg):
        u = t if first else t - D                         # u = 0 is the same moment in both shots: first frame = one past the last
        y = -V * u; a.at(0, y); tobi_walk(a, u, u); folk(u); z(u + 5)
        looming(b, u); army_stand(A, u)
        if not first:
            f = t - (THUD - S10) / 24                     # seconds since the Baron lands
            if f < 0: b.root.location = (0, 12.5, 30 * (-f / .55) ** 1.0 if f > -.55 else 60); b.arm('R', .4, 2.3, 0, .3); b.arm('L', .4, 2.3, 0, .3); [b.leg(s, .5, .7) for s in 'RL']; b.face.set(lid=0, mouth='shout', brow=.8)
            else:
                b.root.location = (0, 12.5, 0); q = math.exp(-f * 4.2) * (math.cos(f * 7)); w = 1 - smooth(f / 1.05)
                if w > 0:
                    b.move.location = (0, 0, -.55 * q * w); [b.leg(s, 1.05 * max(q, 0) * w, 2.0 * max(q, 0) * w, .06 + .12 * w) for s in 'RL']; b.hips.rotation_euler = (.10 + .35 * max(q, 0) * w, 0, 0); b.arm('R', .25, .50 + .8 * max(q, 0) * w, .25, .75); b.arm('L', .25, .50 + .8 * max(q, 0) * w, .25, .75)
            for o in A:
                g = t - (THUD - S10) / 24 - .10 - .62 * o['p']; h = o['h']
                if g < 0: o.location = (h[0], h[1], 26 * (-g / .5) if g > -.5 else -40)
                else: k = math.exp(-g * 9) * math.sin(g * 26) if g < .55 else 0; o.location = (h[0], h[1], abs(k) * .5 + (.05 * abs(math.sin(u * 4.45 + o['p'] * .7))) * smooth((g - .3) * 4)); o.scale = (1 + .25 * math.exp(-g * 12), 1 + .25 * math.exp(-g * 12), 1 - .35 * math.exp(-g * 12)) if g < .6 else (1, 1, 1)
            for i, p in enumerate(puffs): an = TAU * i / len(puffs) + .3 * (i % 3); r = 2.0 + 5.0 * ease_out(f / .9); s = (1.6 + .7 * (i % 3)) * ease_out(f / .22) * (1 - smooth((f - .25) / .95)) if f > 0 else 0; p.location = (r * math.cos(an), 11 + r * .8 * math.sin(an), .5 + .5 * f); p.scale = (max(s, 1e-4),) * 3
        d = lerp(4.75, 4.15, smooth(t / D)) if first else lerp(6.0, 4.75, smooth(t / D)); hz = lerp(.80, .92, t / D) if first else lerp(1.05, .80, smooth(t / D))
        S.cam.look((.10, y - d, hz), (0, y + 3, 2.70 if first else lerp(2.45, 2.70, smooth(t / D))), 25, focus=(0, y, 1.8)); S.cam.d.dof.aperture_fstop = 2.2
        for l, p in zip(li, ((1.9, -3.6, 2.9), (-1.8, 2.0, 3.6), (2.0, 1.7, 2.7))):
            l.location = (p[0], y + p[1], p[2]); l.rotation_euler = (Vector((0, y, 1.7)) - l.location).to_track_quat('-Z', 'Y').to_euler()
    return pose

@F.shot('S1', S1, S2)
def s1(S):
    """HOOK. Low wide, camera backing away while he strolls towards us. A clockwork giant fills the street behind him."""
    return walking(S, True)

@F.shot('S2', S2, S3)
def s2(S):
    """Over Tobi's shoulder, worm's eye: the Baron stamps, leans down and roars."""
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); b = giant(S, 8.8); A = army(S, 6, 6.6); a.at(.62, 0, 0, math.pi - .12); S.portrait((.62, 0, 2.0), 1, 90, 330, front=-1)
    fire = [ball('fl', .5, glow('flame%d' % (i % 2), ['#ff7a1c', '#ffc23c'][i % 2], 4), n=10) for i in range(7)]; S.T.add(*fire); hit = F.word('L2', 3) - F.at(S2)
    def pose(t, tg):
        a.stand(t); a.pockets(); a.neck.rotation_euler = (-.20, 0, 0); a.face.set(lid=.46); a.cat.pose(tg); army_stand(A, tg); looming(b, tg); L = smooth(t / .32); K = ease_out((t - hit) / .16) if t > hit else -.35 * smooth((t - hit + .34) / .30)
        b.hips.rotation_euler = (.12 + .20 * L + .08 * K, 0, 0); b.chest.rotation_euler = (.10 + .12 * L, 0, 0); b.neck.rotation_euler = (.42 * L + .1, .05 * math.sin(tg * 24) * F.loud('L2', tg), 0)
        b.arm('R', 1.15 * L + .35 * K, .35, .2, .55 - .30 * K); b.arm('L', .3, .75, .3, 1.2); b.leg('L', .55 * max(0, -K * 2.4), 1.0 * max(0, -K * 2.4), .06)
        b.face.set(lid=.12, look=(.1, -.8), angry=1, mouth=F.lips('L2', tg, 'grim', True))
        for i, f in enumerate(fire): e = F.loud('L2', tg - i * .03); q = (tg * 2.3 + i / 7) % 1; f.parent = b.hat; f.location = (.22 * math.sin(i * 2.4 + tg * 9), .22 * math.cos(i * 3.1), 1.0 + q * 1.1); f.scale = (max(.02, .55 * e * (1 - q)),) * 3
        S.cam.look((-.32, -3.35, lerp(1.30, 1.12, smooth(t / 1.7))), (.12, 5, lerp(5.6, 6.25, smooth(t / .5))), lerp(23, 25, t / 1.75), focus=(0, 7.5, 8), shake=.05 * F.loud('L2', tg), t=tg)
    return pose

@F.shot('S3', S3, S4)
def s3(S):
    """Close-up. Tobi does not even take his hands out. One look up at the cat, one whisper."""
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); z = zzz(S, a.mount); a.at(0, 0, 0, .10); S.portrait((0, 0, 2.0), 1, 150, 330)
    def pose(t, tg):
        a.stand(t); a.pockets(); up = smooth((t - .62) / .22) * (1 - smooth((t - 1.35) / .2)); a.neck.rotation_euler = (-.05 - .05 * up, .05 * math.sin(t * 1.2), .06); a.face.set(lid=max(lerp(.46, .30, up), blink(t, [.50])), look=(.0, .75 * up), brow=.35 * up, mouth=F.lips('L3', tg, 'rest') if t > .9 else ('small' if F.loud('L3', tg) > .08 else 'rest'))
        a.cat.pose(tg, twitch=ring(t - .75, 6, 9)); z(tg); d = lerp(3.55, 3.05, smooth(t / 1.8)); S.cam.look((.18, -d, 2.02), (0, 0, 2.22), 44, focus=(0, -.28, 2.0)); S.cam.d.dof.aperture_fstop = 1.6
    return pose

@F.shot('S4', S4, S5)
def s4(S):
    """Extreme close-up crash zoom on the Baron: all eyes, brass moustache and rage."""
    S.w.sky('dusk', seed=3.0); b = giant(S, 8.8, .34)
    fire = [ball('fl', .5, glow('flame%d' % (i % 2), ['#ff7a1c', '#ffc23c'][i % 2], 4), n=10) for i in range(9)]; S.T.add(*fire); S.w.lamp((-4, 5, 6.5), (0, 8, 10), '#ff6a2a', 420, 2)
    def pose(t, tg):
        looming(b, tg); e = F.loud('L4', tg); b.hips.rotation_euler = (0, 0, 0); b.chest.rotation_euler = (.04 - .05 * e, 0, 0); b.neck.rotation_euler = (.06 - .10 * e, .035 * math.sin(tg * 60) * e, 0)
        b.face.set(lid=.02, look=(0, -.15), angry=1.0, mouth=F.lips('L4', tg, 'grim', True)); [setattr(m, 'rotation_euler', (0, sx * .16 * e, 0)) for m, sx in zip(b.stache, (-1, 1))]
        for i, f in enumerate(fire): q = (tg * 2.6 + i / 9) % 1; f.parent = b.hat; f.location = (.25 * math.sin(i * 2.4 + tg * 9), .25 * math.cos(i * 3.1), 1.0 + q * 1.2); f.scale = (max(.02, .75 * e * (1 - q)),) * 3
        k = ease_out(t / .28, 4); S.cam.look((.35, lerp(-3.5, .1, k) + .5 * t, 9.7), (0, 8, lerp(10.4, 10.15, k)), 36, focus=(0, 7.2, 10), roll=.10 * k, shake=.10 * e, t=tg); S.cam.d.dof.aperture_fstop = 1.4
    return pose

@F.shot('S5', S5, S6)
def s5(S):
    """Macro on the cat. Silence. An ear twitches. One eye opens."""
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(0, 0, 0, .0); S.portrait((0, -.2, 2.55), 1, 210, 260, k=.8); g = S.w.lamp((.06, -1.1, 2.75), (.06, -.2, 2.6), '#8dffc0', 0, .3); S.T.val(g.data, 'energy')
    def pose(t, tg):
        o = back((t - .50) / .10, 1.2) if t > .50 else 0; a.stand(t, .4); a.pockets(); a.face.set(lid=.46); c = a.cat; c.pose(t * .6, awake=0, twitch=ring(t - .22, 9, 8))
        e = c.eyes[1]; e.sleep.hide_render = o > .05; e.g.scale = (.056, .036, .060) if o > .05 else (.001,) * 3; e.set(lid=1 - .80 * o, look=(-.25, -.1)); e.pupil.scale = (lerp(2.3, 1, smooth((t - .56) / .12)), 1, 1); g.data.energy = 1.3 * o
        S.cam.look((.05, lerp(-1.62, -1.38, smooth(t / 1.05)), 2.56), (.03, 0, 2.60), 52, focus=(.08, -.36, 2.6)); S.cam.d.dof.aperture_fstop = 1.8
    return pose

@F.shot('S6', S6, S7)
def s6(S):
    """Nella sees it. Two words, then she is gone behind a barrel."""
    street(S); n = cast.nella().track(S.T); n.at(0, .35, 0, -.05); S.portrait((0, .3, 1.6), -1, 150, 330); wb = S.w.barrel(); wb.location = (0, -.42, 0); wb.scale = (1.06,) * 3; b2 = copy_ob(wb, loc=(1.35, .3, 0), scale=1.0); b3 = copy_ob(wb, loc=(-1.5, .9, 0), scale=1.1)
    lid = lathe('lid', [(0, .06), (.44, .06), (.46, .03), (.44, 0), (0, 0)], mat('barrel', '#8a5230'), n=28); S.T.add(lid); P = S.w.dust(6, '#e9d4dc'); S.T.add(*P); go = F.at(S7 - S6) - .30
    def pose(t, tg):
        n.stand(t * 2, 1.5); q = ease_in((t - go) / .15, 2); jit = .012 * math.sin(t * 70) * (t < go); n.root.location = (jit, .35, -2.0 * q); n.arm('R', 1.35, .25, .75, 1.75); n.arm('L', 1.35, .25, .75, 1.75); n.neck.rotation_euler = (-.10 + .1 * smooth(t / .2), 0, .02 * math.sin(t * 40))
        n.face.set(lid=0, look=(-.15, .45), brow=1.0, mouth=F.lips('L5', tg, 'uhoh')); r = clamp((t - go - .03) / .2); lid.location = (.05, -.42, 1.08 + .5 * math.sin(math.pi * r)); lid.rotation_euler = (.5 * math.sin(math.pi * r), .3 * r * (1 - r) * 4, 0); lid.scale = (1.15,) * 3 if t > go else (1e-3,) * 3
        for i, p in enumerate(P): s = .62 * math.sin(math.pi * clamp((t - go - .06) / .30)); p.location = ((i - 2.5) * .26 * (1 + 2 * clamp(t - go)), -.1, 1.25 + .5 * clamp(t - go) + .08 * (i % 2)); p.scale = (max(s, 1e-4),) * 3
        S.cam.look((.12, -3.15 + .25 * smooth(t), 1.72), (0, .3, 1.66), 42, focus=(0, .1, 1.75)); S.cam.d.dof.aperture_fstop = 2
    return pose

@F.shot('S7', S7, S8)
def s7(S):
    """The smallest sound in the film. Locked camera, total silence, one mew."""
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(0, 0, 0, 0); S.portrait((0, -.2, 2.55), 1, 230, 300, k=.8)
    def pose(t, tg):
        m = math.sin(math.pi * clamp((tg - MEW) / .36)) ** .6; a.stand(0, 0); a.pockets(); a.face.set(lid=.46, look=(0, .5)); a.cat.pose(0, awake=.92 + .08 * m, mew=m, look=(0, 0)); S.cam.look((0, -2.05 + .05 * t, 2.46), (0, 0, 2.50), 50, focus=(0, -.36, 2.6)); S.cam.d.dof.aperture_fstop = 2
    return pose

@F.shot('S8', S8, S9)
def s8(S):
    """THE DROP. Same place, behind Tobi, very wide. The mew arrives. Baron, army, clouds and cobbles all leave; Tobi does not move."""
    H = street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(0, 0, 0, math.pi); b = giant(S, 8.8); A = army(S, 7, 5.4); R = S.w.rubble(90, 4, (.10, .62)); S.T.add(*R, *H); P = S.w.dust(40, '#e0c4d8'); S.T.add(*P); S.portrait((0, 0, 2), 1, 120, 420, front=-1)
    V = [torus('wave', 1, w, glow('wave%d' % i, k, e), None, rot=(math.pi / 2, 0, 0), n=96) for i, (w, k, e) in enumerate(((.050, '#fff0c0', 5), (.026, '#9fd0ff', 4), (.034, '#ff9ad8', 4)))]; S.T.add(*V); fl = S.w.lamp((0, 1.6, 3.2), (0, 9, 5), '#ffe9b8', 0, 2); S.T.val(fl.data, 'energy')
    cr = S.w.cracks(13, 4.2, w=.055, seed=9); S.T.add(cr); hat = S.w.bowler(); S.T.add(hat)
    c, e = S.w.CLOUD['cover'], S.w.CLOUD['edge']; S.T.val(c, 'default_value'); S.T.val(e, 'default_value'); c0, e0 = c.default_value, e.default_value; star = [puff('star', s_, glow('starg', '#fff6d0', 12), n=12, sq=1) for s_ in ((.10, .10, 1), (1, .10, .10), (.34, .34, .34))]; S.T.add(*star); rn = random.Random(8); vel = [(rn.uniform(-1, 1), rn.uniform(.5, 1), rn.uniform(.3, 1)) for _ in range(200)]
    path = lambda f: Vector((1.8 * f, 8.8 + 30 * f + 22 * f * f, 45 * f - 2 * f * f))
    def pose(t, tg):
        a.stand(t, .3); a.pockets(); a.face.set(lid=.46); a.cat.pose(0, awake=1, mew=clamp(1 - t * 1.6)); f = max(0, t - 3 / 24)
        looming(b, 0); k = ease_out(f / .4); b.root.location = path(f); b.root.rotation_euler = (-.9 * k - 2.2 * f, .5 * f, 1.2 * f)
        if f > 0: b.arm('R', .9 + .6 * math.sin(f * 21), 1.5 * k, 0, .4); b.arm('L', .9 + .6 * math.cos(f * 19), 1.5 * k, 0, .4); b.leg('R', .9 * k + .4 * math.sin(f * 20), .5); b.leg('L', .4 * k + .5 * math.sin(f * 22), .7); b.neck.rotation_euler = (-.3 * k, 0, 0)
        b.face.set(lid=0, mouth='shout', brow=1.0); q = 1.30; b.root.scale = (SIDE * (1 if f < q else 1e-3),) * 3; z = max(1e-4, 9 * math.sin(math.pi * clamp((f - q) / .34)))
        for o in star: o.location = path(q); o.scale = (z,) * 3
        for i, o in enumerate(A):
            h = o['h']; w = max(0, f - (h[1] - 5) * .009); u = vel[i]
            if w <= 0: o.location = h
            else: o.location = (h[0] + (u[0] * 7 + h[0] * 1.7) * w, h[1] + (13 + 17 * u[1]) * w, (15 + 17 * u[2]) * w - 7 * w * w); o.rotation_euler = (-9 * w * u[1], 7 * w * u[0], 5 * w)
        for i, o in enumerate(R): u = vel[i + 60]; an = u[0] * 1.45; r0 = 1.6 + 6 * vel[i + 30][1]; fly(o, f - r0 * .012, (r0 * math.sin(an), r0 * math.cos(an), 0), (13 * math.sin(an) * u[1], 15 * math.cos(an) * u[1], 5 + 12 * u[2]), 8, 13)
        for i, p in enumerate(P): an = lerp(-1.75, 1.75, (i % 20) / 19) + .1 * (i // 20); r = 1.4 + (15 + 7 * (i % 3)) * ease_out(f / 1.3, 2); s = (1.2 + .5 * (i % 4)) * (1 + r * .10) * ease_out(f / .10) * (1 - smooth((f - .35) / 1.1)); p.location = (clamp(r * math.sin(an), -4.4, 4.4), r * math.cos(an), .3 + 1.1 * f); p.scale = (max(1e-4, s),) * 3
        for i, o in enumerate(V): g = f - .11 * i; k = clamp(g / .85); r = (.2 + 25 * k) if g > 0 else 1e-3; o.location = (0, .6 + 34 * k, 2.6 + 3 * k); o.scale = (r, r, r) if k < 1 else (1e-3,) * 3
        x = ease_out(f / .22) if f > 0 else 0; cr.location = (0, .1, .022); cr.scale = (max(x, 1e-3), max(x, 1e-3), 1)
        g = t - 1.02; hz = 2.6 * (1 - g / .82) if g < .82 else .06 + .35 * abs(math.sin((g - .82) * 13)) * math.exp(-(g - .82) * 9); hat.location = (.98 + .22 * math.sin(g * 5) * (g < .82), 1.0, hz + (30 if g < 0 else 0)); hat.rotation_euler = (.35 * math.sin(g * 6) * (g < .82), .3 * math.cos(g * 5) * (g < .82), g * 2.5 if g < .82 else 2.05)
        for i, h in enumerate(H):
            if h.type == 'MESH' and abs(h.location.x) > 5: dl = max(0, f - abs(h.location.y) * .012); h.rotation_mode = 'XYZ'; h.rotation_euler = (-.16 * ring(dl, 2.2, 3.2) if h.location.y > -2 else 0, 0, h.rotation_euler.z)
        z = ease_out(f / .55); c.default_value = lerp(c0, .95, z); e.default_value = lerp(e0, 1.1, z); fl.data.energy = 7000 * math.exp(-f * 6) * (t > 0)
        k = ease_out(t / .5); S.cam.look((.25, lerp(-3.3, -4.7, k) - .22 * t, lerp(1.0, 1.30, k)), (0, 6, lerp(4.0, 4.3, k) - .5 * smooth((t - .8) / 1.2)), lerp(20, 23, k), focus=(0, 1, 2), shake=.16 * math.exp(-t * 3.2), t=tg)
    return pose

@F.shot('S9', S9, S10)
def s9(S):
    """The moon. A quiet second, a small bang, two brass boots kicking. A very distant apology."""
    S.w.sky('space', clouds=0); m = S.w.moon(6, 5); S.w.sun((math.radians(52), 0, math.radians(40)), '#fff0dc', 3.6); b = cast.baron().track(S.T); b.root.scale = (.95,) * 3; k_ = cast.collector_mesh(); k_.location = (0, 0, -90); K = [copy_ob(k_, scale=.85) for _ in range(9)]; S.T.add(*K)
    N = Vector((.02, -.22, .975)).normalized(); hit = N * 5.8; q0 = (-N).to_track_quat('Z', 'Y'); Q = (q0 @ Euler((0, 0, .5)).to_quaternion()).to_euler(); cr = S.w.cracks(12, 3.0, w=.07); S.T.add(cr); cr.rotation_euler = N.to_track_quat('Z', 'Y').to_euler(); D = S.w.dust(16, '#d8ccdc'); S.T.add(*D); C = (CRASH - S9) / 24
    S.w.lamp(hit + Vector((-4.5, 2.5, 4)), hit + N * 1.5, '#ff8ad8', 520, 2); S.w.lamp(hit + Vector((4.5, 2.5, 3)), hit + N * 1.5, '#7aa8ff', 520, 2); S.w.lamp(hit + Vector((1.5, -6, 3)), hit + N * 1.5, '#fff3e6', 260, 2); at = [(-3.1, -.6), (3.0, -.9), (-2.1, 2.2), (2.3, 2.0), (-3.9, -3.2), (3.8, -3.6), (-1.5, -4.4), (1.9, -5.0), (0.2, -6.2)]
    def pose(t, tg):
        f = t - C; b.stand(0); src = Vector((8, -13, 17)); p = hit + N * 2.35; b.root.location = src.lerp(p, clamp(t / C)) if f < 0 else p + N * (.14 * ring(f, 6, 8)); wob = ring(f, 5, 5) * .10; b.root.rotation_euler = (Q.x + wob, Q.y, Q.z)
        for sd, o in (('R', 0), ('L', math.pi)): b.leg(sd, .50 * math.sin(tg * 19 + o) * smooth(f * 4) + .1, .30 + .28 * math.cos(tg * 19 + o) * smooth(f * 4), .20, foot=.35 * math.sin(tg * 19 + o))
        b.face.set(); b.arm('R', 0, .3); b.arm('L', 0, .3); s = ease_out(f / .12) if f > 0 else 1e-3; cr.scale = (max(s, 1e-3),) * 3; cr.location = N * 6.03
        for i, o in enumerate(K):
            g = f - .10 - .05 * i; q = (N * 6 + Vector((at[i][0], 0, 0)) + Vector((0, .975, .22)) * at[i][1] * .8).normalized(); e = q * 6.62; E = (-q).to_track_quat('Z', 'Y').to_euler(); o.rotation_euler = (E.x + .30 * ring(g, 6, 5), E.y, E.z + i); o.location = (src + Vector((i - 4, 0, 0))).lerp(e, clamp(1 + g / .3)) if g < 0 else e
        T1, T2 = Vector((1, 0, 0)), Vector((0, .975, .22))
        for i, d in enumerate(D): an = TAU * i / 16; r = .9 + 2.2 * ease_out(f / .7); d.location = N * (6.15 + .5 * max(f, 0)) + (T1 * math.cos(an) + T2 * math.sin(an)) * r; z = (.95 + .4 * (i % 3)) * ease_out(f / .08) * (1 - smooth((f - .18) / .7)) if f > 0 else 0; d.scale = (max(z, 1e-4),) * 3
        k = ease_out(f / .30, 4) if f > 0 else 0; S.cam.look(Vector((.5, -29, 5)).lerp(Vector((.35, -12.4, 6.6)), k) + Vector((0, .5 * t, 0)), Vector((0, 0, 3.4)).lerp(hit + Vector((0, 0, .75)), k), lerp(46, 40, k), focus=hit + N, shake=.10 * math.exp(-f * 6) if f > 0 else 0, t=tg); S.cam.d.dof.aperture_fstop = 4
    return pose

@F.shot('S10', S10, END)
def s10(S):
    """LOOP. The first shot again, empty and calm. Then the ground jumps: he is back, and the last frame is the first frame."""
    return walking(S, False)

# ------------------------------------------------------------------ sound: sneaky pizzicato, silence, one mew, everything
@F.sound
def mix(M):
    Z = sound; b = 17 / 24; at = lambda f: f / 24; mu = lambda y, t, g=1, p=0, s=0: M.add(y, t, g, p, 'music', s)
    def tiptoe(t0, beats, full=True):                     # D minor, one bar = four beats
        bars = [['D3', 'A3', 'F3', 'A3', 'D3', 'A3', 'G#3', 'A3'], ['A#2', 'F3', 'D3', 'F3', 'A2', 'E3', 'C#3', 'E3']]; top = [(0, 'D5'), (1.5, 'F5'), (2, 'E5'), (3, 'C#5')], [(0, 'D5'), (.5, 'A4'), (2, 'A#4'), (3, 'A4'), (3.5, 'G#4')]
        for i in range(int(beats * 2)):
            k = i // 8 % 2; mu(Z.pluck(bars[k][i % 8], .55, .45, i % 5), t0 + i * b / 2 + (.012 if i % 2 else 0), .75 if i % 2 else 1.0, -.25, .10)
            if i % 2: mu(Z.tick(), t0 + i * b / 2, .5, .4)
        for q in range(int(beats)):
            for o, n in top[q // 4 % 2]:
                if int(o) == q % 4: mu(Z.celesta(n), t0 + (q + o % 1) * b, .50, .3, .35)
            if full: mu(Z.sub(['D1', 'A#0'][q // 4 % 2], .5, .3), t0 + q * b, .42) if q % 2 == 0 else mu(Z.clap(.2), t0 + q * b, .16)
    tiptoe(0, 11); mu(Z.drone('D2', 7.2), .2, .5); mu(Z.brass('D3', .5), at(S2) + .02, .8, 0, .2); mu(Z.brass('G#2', .7), F.word('L2', 3), .8, 0, .2); [mu(Z.brass(n, .9, 1.2), at(S4) + .05, .5, 0, .3) for n in ('D2', 'A2', 'C#3')]
    M.gate(at(S5) - .02, at(S8), 0, fade=.02)              # the music stops dead when the ear twitches
    d = at(S8); L = [('D3', 0), ('D3', .75), ('F3', 1.5), ('D3', 2), ('G#3', 2.5), ('A3', 3), ('F3', 3.5)]
    for q in range(5):                                    # the drop
        mu(Z.kick(), d + q * b, 1.1); mu(Z.sub(['D1', 'D1', 'A#0', 'A0', 'D1'][q], .66, .8, 2.6), d + q * b, .95); q % 2 and mu(Z.clap(), d + q * b, .75, 0, .2); mu(Z.taiko(), d + (q + .5) * b, .5, -.3, .2)
        for h in range(4): mu(Z.hat(), d + (q + h / 4) * b, .55 if h % 2 else .9, .35)
    for n, o in L + [(n, o + 4) for n, o in L[:2]]: mu(Z.bell(Z.hz(n) and n.replace('3', '4'), .4), d + o * b, .62, .15, .25)
    for q, ch in ((0, ('D3', 'F3', 'A3', 'D4')), (2, ('A#2', 'D3', 'F3', 'A#3'))): [mu(Z.choir(n, b * 2.1, i), d + q * b, .55, (i - 1.5) * .4, .5) for i, n in enumerate(ch)]; [mu(Z.brass(n, .8, 1.3, i), d + q * b, .55, (i - 1) * .4, .3) for i, n in enumerate(ch[:3])]
    M.gate(at(S9), at(S10), .55, fade=.02, lp=620)         # in space, everything is muffled
    tiptoe(at(S10), 2, False); tiptoe(at(THUD), 2); mu(Z.drone('D2', 2.6), at(S10), .4)
    # effects
    A = M.add
    for i in range(4): A(Z.step(i), (i + .02) * b, .35, .1 if i % 2 else -.1)
    for i in range(4): A(Z.step(i + 3), at(S10) + (i + .02) * b, .5, .1 if i % 2 else -.1)
    A(Z.stomp(.8), .05, .55, 0, send=.3); A(Z.clank(230, .7), .10, .4, .1); A(Z.stomp(.6, 3), 2 * b, .4, 0, send=.3); A(Z.clank(310, .5), 2 * b + .05, .3, -.2)
    A(Z.stomp(1.0, 5), F.word('L2', 3), 1.0, 0, send=.4); A(Z.whoosh(.4), at(S2) - .10, .5); A(Z.whoosh(.5, True, 200, 1500), at(S2) + .1, .5); A(Z.purr(1.7), at(S3) + .05, .5); A(Z.whoosh(.34, True, 400, 5000), at(S4) - .08, .8); A(Z.poof(.9), at(S4) + .2, .9)
    A(Z.wind(1.3), at(S5), .07); A(Z.heart(), at(S5) + .06, .45); A(Z.tick(), at(S5) + .22, 1.2); A(Z.tick(), at(S5) + .28, 1.0); A(Z.ting(2350, .8), at(S5) + .50, .75, .1, send=.25); A(Z.heart(), at(S5) + .76, .5)
    A(Z.heart(), at(S6) + .60, .3); A(Z.whoosh(.2, False), at(S7) - .30, .6); A(Z.stomp(.18, 7), at(S7) - .13, .55); A(Z.poof(), at(S7) - .16, .7); A(Z.clank(180, .3), at(S7) - .06, .25)
    A(Z.mew(), MEW, .95, 0, send=.25)
    A(Z.boom(), at(S8), 1.25, 0, send=.35); A(Z.debris(2.2, 60), at(S8) + .06, .8, -.2, send=.2); A(Z.whoosh(1.5, False, 200, 5200), at(S8) + .03, 1.0); A(Z.plop(190), at(S8) + 1.84, .4, .4); A(Z.ting(3100, 1.2), at(S8) + 1.46, .55, .1, send=.8)
    A(Z.whoosh(.4, True, 200, 1200), at(CRASH) - .36, .5); A(Z.stomp(.7, 9), at(CRASH), .95, 0, send=.5); A(Z.debris(.8, 16, 4), at(CRASH) + .04, .5); [A(Z.plop(250 + 35 * i), at(CRASH) + .10 + .055 * i, .45, (i - 3) * .2) for i in range(7)]; [A(Z.clank(700 + 90 * (i % 2), .1), at(CRASH) + .30 + i * .165, .16, .2) for i in range(5)]
    A(Z.purr(2.2), at(S10) + .1, .55); A(Z.whoosh(.55, True, 1200, 260), at(THUD) - .52, .7); A(Z.stomp(1.1, 11), at(THUD), 1.3, 0, send=.5); A(Z.clank(200, .9), at(THUD) + .03, .7); A(Z.debris(.9, 18, 6), at(THUD) + .05, .45); [A(Z.plop(210 + 13 * (i * 7 % 12)), at(THUD) + .12 + .6 * (i * .618 % 1), .20, (i % 5 - 2) * .3) for i in range(20)]

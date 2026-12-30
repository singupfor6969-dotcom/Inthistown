"""EP 03: THE MOON'S BEDTIME. 54 seconds, 24 fps, 17 frames to the beat."""
from engine.kit import *
from engine.post import Caption

F = FILM = Film('ep03-moons-bedtime', frames=1292)
S1, S2, S3, S4, S5, S6, S7 = 0, 51, 102, 153, 221, 289, 340
P1, P2, P3, P4, P5, P6, P7 = 391, 442, 493, 544, 595, 646, 697        # the yawn goes round the world
DR, AF, AW, PI, HG, UP, LOOP, END = 748, 867, 918, 986, 1054, 1139, 1207, 1292
HIT = DR + 26                    # the sky blanket lands
GS = 2.4                         # how much bigger the General is than his rig
YAWN = F.at(S7) + .12

# ------------------------------------------------------------------ voices and captions
F.caps.append(Caption(['In', 'this', 'town,'], [0, 0, 0], 0, F.at(S2), [['In', 'this', 'town,']], 'say', .13, 1.0))
F.say('L1', .05, [['*ONE', '*LAST'], ['*WISH!']], 'shout', y=.80, until=F.at(S2) + .05, gain=1.3)
F.say('L2', F.at(S3) + .35, [['A', '*nap.']], y=.80, until=F.at(S4))
F.say('L3', F.at(S5) + .12, [['In', 'this', 'town,'], ['the', '*moon'], ['sleeps', 'too.']], y=.82, until=F.at(S6))
F.say('L4', F.at(AW) + 1.3, [['Hello?']], 'whisper', y=.82, size=1.2, until=F.at(PI), gain=.8, send=.7)
F.say('L5', F.at(UP) + .7, [['Who', 'set'], ['*him?!']], 'shout', y=.82, until=F.at(LOOP), gain=1.7)
F.say('L6', F.at(END) - (F.V['L6']['dur'] + .12), [['Sir,', 'please,'], ['no', 'more'], ['*wishes.']], y=.80, until=F.dur)

# ------------------------------------------------------------------ picture effects
F.effect('shake', 0, 30, amp=.012); F.effect('lines', 2, 22, amp=.28, c=(.5, .36), color=(1, .8, .5))
F.effect('dark', S6, S7 - S6, amp=.10)
F.effect('ink', HIT, 3, invert=True, thick=1.6); F.effect('ink', HIT + 3, 2, invert=False, thick=1.6); F.effect('ink', HIT + 5, 3, invert=True, fade=1.0, thick=1.3)
F.effect('shake', HIT, 30, amp=.026); F.effect('zoom', HIT + 8, 16, amp=.14, c=(.5, .5)); F.effect('chroma', HIT, 20, amp=.008)
F.effect('shake', HG + 44, UP - HG - 44, amp=.016); F.effect('shake', UP, 30, amp=.022); F.effect('flash', UP, 6, amp=.45, color=(1, .9, .6)); F.effect('lines', UP + 2, 26, amp=.35, c=(.5, .5), color=(1, .95, .8))

# ------------------------------------------------------------------ small props
def army(S, rows=4, y0=7.0, dy=1.7, seed=3, per=4):
    r = random.Random(seed); m = cast.collector_mesh(); m.location = (0, 0, -60); out = []
    for j in range(rows):
        for sx in (-1, 1):
            for i in range(per):
                o = copy_ob(m, scale=1.0); o['h'] = (sx * (1.6 + i * .95) + r.uniform(-.08, .08), y0 + j * dy + r.uniform(-.1, .1), 0); o['p'] = r.random(); o.location = o['h']; out.append(o); S.T.add(o)
    return out

def closed_eyes(S, parent, y=-.235, z=1.165):
    """Lids for a collector: they are baked with their eyes open."""
    skin = mat('k_skin', '#eab48c', rough=.5); line = mat('lash#3a2430', '#3a2430', rough=.6); out = []
    for x in (-1, 1):
        out.append(puff('lid', (.165, .11, .165), skin, parent, (x * .105, y, z), sq=1, n=14))
        out.append(tube('shut', [(x * .105 - .062, y - .058, z + .005), (x * .105, y - .072, z - .028), (x * .105 + .062, y - .058, z + .005)], [.008, .013, .008], line, parent, m=8, up=(0, 1, 0)))
    return out

def nightcap(S, parent, loc, k=1.0, color='#4a63b8'):
    g = empty('cap', parent, loc, scale=k); a = mat('cap' + color, color, rough=.9, sheen=.4, tex='knit', tex_scale=3); w = mat('capw', '#fff3dc', rough=.9, sheen=.6, tex='rough', tex_scale=6)
    torus('brim', .25, .065, w, g); tube('cone', [(0, 0, 0), (0, 0, .24), (.14, 0, .42), (.36, 0, .42), (.50, 0, .24)], [.27, .20, .12, .07, .03], a, g, m=16); ball('pom', .09, w, g, (.51, 0, .20))
    S.T.add(g); return g

def zs(S, anchor, n=3, k=.5, color='#fff6da'):
    m = glow('zz' + color, color, 1.6); L = [world.letter_z(m) for _ in range(n)]
    for z in L: z.location = (0, 0, -90); S.T.add(z)
    def pose(t, on=1.0):
        for i, z in enumerate(L):
            q = (t / 1.6 + i / n) % 1; z.location = (anchor[0] + .5 * k * q + .1 * k * math.sin(q * 7), anchor[1], anchor[2] + 1.6 * k * q); z.rotation_euler = (0, .25 * math.sin(q * 6 + i), 0); z.scale = (k * (.35 + q * .8) * smooth(q * 5) * smooth((1 - q) * 4) * on + 1e-4,) * 3
    return pose

def moonface(S, loc, r):
    """The moon, with the face it goes to bed with."""
    g = empty('moonroot', None, loc); m = world.moon(r, 5); m.parent = g; S.T.add(g)
    h = empty('moonhead', g, scale=r); sk = mat('moonskin', '#c9c0d6', rough=.9, emit=.10, emit_color='#b8b0ff')
    fc = Face(h, 1.075, sk, eye_z=.20, gap=.34, eye=(.17, .10, .18), iris='#5a6ac0', brow='#4a4270', brow_w=.17, brow_t=.035, brow_h=.27, mouth_z=-.28, mouth=2.6, lipline='#4a3a68'); fc.track(S.T)
    return g, fc

def yawn_moon(fc, k):
    """k 0..1: how deep in the yawn."""
    fc.set(lid=lerp(.45, .97, smooth(k * 1.6)), brow=.6 * k, mouth='shout' if k > .65 else ('o' if k > .25 else 'small'))

def stool(x=0, y=0):
    wd = mat('stoolwood', '#a8683c', rough=.55, tex='rough', tex_scale=2.2, tex_depth=.6)
    o = [lathe('seat', [(0, .50), (.42, .50), (.46, .55), (.42, .61), (0, .61)], wd, None, n=28)] + [tube('leg', [(sx * .24, sy * .24, .52), (sx * .36, sy * .33, 0)], [.055, .05], wd, None) for sx in (-1, 1) for sy in (-1, 1)]
    j = join(o, 'stool'); j.location = (x, y, 0); return j

def sit(a):
    for sd in 'RL': a.leg(sd, fwd=1.38, bend=1.42, out=.14)

def quilt_mat(i=0): c = ['#3a3f8c', '#5a3f8a', '#2f5a86', '#7a3f74'][i % 4]; return mat('quilt%d' % i, c, rough=.9, sheen=.6, tex='knit', tex_scale=1.0, tex_depth=.8)

def mounds(S, seed=4, n=70, x=9, y0=1.5, y1=22):
    """Everything asleep under the night: soft quilted lumps."""
    r = random.Random(seed); pr = [puff('mound', (2.4, 2.0, 1.1), quilt_mat(i), None, (0, 0, -80), sq=.75, sqz=.8, n=20) for i in range(4)]; out = []
    for i in range(n):
        o = copy_ob(pr[i % 4], scale=r.uniform(.55, 1.15)); px = r.uniform(-x, x); py = r.uniform(y0, y1)
        if abs(px) < 1.6 and py < 9: px += 2.6 if px >= 0 else -2.6
        o['h'] = (px, py, .12); o['p'] = r.random(); o.location = o['h']; o.rotation_euler = (0, 0, r.uniform(-.5, .5)); out.append(o); S.T.add(o)
    return out

def starry_sheet(S, w=52, h=34, nx=90, ny=40, seed=2):
    """The night sky as a blanket: origin on its top edge, scale z pulls it down."""
    P = [((i / nx - .5) * w, math.sin(i * .55) * .55 + math.sin(i * .21 + j * .3) * .35, -j / ny * h + (math.sin(i * .33) * .55 if j == ny else 0)) for j in range(ny + 1) for i in range(nx + 1)]
    Fc = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    g = empty('sheetroot'); mesh_ob('sheet', P, Fc, mat('nightcloth', '#232a70', rough=.85, sheen=.8, emit=.30, emit_color='#3440b0'), g)
    r = random.Random(seed); sm = glow('sheetstar', '#ffe9a8', 3.5); hem = mat('sheethem', '#c9b4ff', rough=.6, emit=.5, emit_color='#b49cff')
    proto = puff('st', (.34, .12, .34), sm, None, (0, 0, -80), sq=1.7, sqz=1.7, n=12)
    for i in range(130):
        k = r.uniform(.04, .96); x = r.uniform(-.48, .48) * w; o = copy_ob(proto, g, scale=r.uniform(.35, 1.1)); o.location = (x, -1.05, -k * h)
    tube('hem', [((i / 30 - .5) * w, math.sin(i * 1.65) * .55, -h + math.sin(i * .99) * .55) for i in range(31)], [.55] * 31, hem, g, m=10)
    S.T.add(g); return g

# ------------------------------------------------------------------ the set
def street(S, sky='dusk', sun=True, seed=0.0):
    S.w.sky(sky, seed=seed); S.w.cobbles(-5.4, 5.4, -10, 44); H = S.w.street(66, y0=-20, seed=5)
    if sun: S.w.sun((math.radians(62), 0, math.radians(150)), '#ffb37a' if sky == 'dusk' else '#8fa4ff', 3.0 if sky == 'dusk' else 1.4)
    return H

def general_stands(g, t, lean=0.0):
    g.stand(t, 1.5); g.arm('R', .2, .55, .2, .6); g.arm('L', .2, .55, .2, .6); g.chest.rotation_euler = (lean * .3, 0, 0); g.neck.rotation_euler = (lean, 0, 0)

def place_general(S, x=0, y=9.5, k=GS, turn=0.0):
    g = cast.general().track(S.T); g.root.scale = (k,) * 3; g.at(x, y, 0, turn); return g

def ringing(g, t, amp=1.0):
    g.hammer.rotation_euler = (0, .75 * math.sin(t * 62) * amp, 0)
    for i, (b, sx) in enumerate(zip(g.bells, (-1, 1))): b.rotation_euler = (.12 * math.sin(t * 55 + i) * amp, sx * .55 + .14 * math.sin(t * 58 + 2 * i) * amp, 0)

def opening(S, first):
    """Shot 1 and the last shot: the same picture, so the film is a circle."""
    D = (END - LOOP) / 24
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(.50, 0, -.20); st = stool(.50, .12); g = place_general(S, -.75, 8.8, 3.3); A = army(S, 4, 10.4); mg, mf = moonface(S, (8.0, 30, 38.0), 3.4)
    c = copy_ob(cast.collector_mesh(), scale=1.05); S.T.add(c)
    S.portrait((0, 0, 1.6), 1, 110, 300); S.w.lamp((-8, 2, 9), (0, 9, 6), '#ff9ad0', 3800, 5); S.w.lamp((8, 1, 8), (0, 9, 5), '#ffe4c4', 3400, 5)
    def pose(t, tg):
        u = t if first else t - D
        e = F.loud('L1', u) if 0 <= u < 1.6 else 0.0
        a.stand(u, .7); a.pockets(); sit(a); a.neck.rotation_euler = (-.08, 0, .03); a.face.set(lid=.50, look=(0, .25), mouth='rest'); a.cat.pose(u)
        general_stands(g, u, .34 + .05 * math.sin(u * 2.3) + .06 * e); g.arm('R', .95 + .10 * e, .55, 0, .06); g.arm('L', .3, .75, .2, 1.1); g.leg('L', .06, 0, .1); ringing(g, u, .35 + e)
        g.face.set(lid=.05, look=(0, -.8), angry=1, mouth=('shout' if int(u * 11) % 2 else 'wide') if e > .25 else 'grim')
        for o in A: o.location = (o['h'][0], o['h'][1], .08 * abs(math.sin(u * 4.45 + o['p'] * .8)))
        yawn_moon(mf, .5 - .5 * math.cos(TAU * ((u + .9) % 3.0) / 3.0))
        lp = F.loud('L6', tg) if not first else 0.0
        c.location = (-1.28, -.55, .10 * lp); c.rotation_euler = (0, .12 * lp * math.sin(tg * 22), .55)
        d = smooth(t / 2.1) if first else smooth(t / D); k = d if first else 1 - d
        S.cam.look((.12, lerp(-4.2, -4.65, k), lerp(.30, .42, k)), (0, 4.0, lerp(4.2, 4.35, k)), 22, focus=(0, .4, 1.6), shake=.03 * e, t=u); S.cam.d.dof.aperture_fstop = 3.5
    return pose

@F.shot('S1', S1, S2)
def s1(S):
    """HOOK. Floor-level: a boy on a stool, an alarm-clock general towering over him and pointing, army behind, the moon yawning."""
    return opening(S, True)

@F.shot('S2', S2, S3)
def s2(S):
    """Extreme close-up on the General: bells hammering, moustache hands twitching."""
    street(S, seed=2.0); g = place_general(S, 0, 8.6); S.portrait((0, 7.6, 4.8), 1, 130, 260, k=2.4)
    def pose(t, tg):
        general_stands(g, tg, .14); ringing(g, t, 1.0); k = ease_out(t / .3, 4); g.face.set(lid=.02, look=(0, -.4), angry=1, mouth='shout' if int(t * 10) % 2 else 'wide')
        for m, sx in zip(g.stache, (-1, 1)): m.rotation_euler = (0, sx * .35 * math.sin(t * 34), 0)
        S.cam.look((.5 - .3 * t, lerp(-1.0, .7, k) + .3 * t, 4.3), (0, 8.4, 5.1), 45, focus=(0, 7.6, 5.0), roll=lerp(.12, -.04, k), shake=.07 * (1 - t / 2.2), t=tg); S.cam.d.dof.aperture_fstop = 2
    return pose

@F.shot('S3', S3, S4)
def s3(S):
    """Close-up on Tobi on his stool. Two words, eyes barely open."""
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(0, 0, -.20); stool(0, .12); S.portrait((0, 0, 1.85), 1, 150, 320)
    def pose(t, tg):
        a.stand(t, .7); a.pockets(); sit(a); a.neck.rotation_euler = (-.02, .06 * smooth(t - .3), .05); a.face.set(lid=max(.55, blink(t, [1.3])), look=(0, .2), brow=.2, mouth=F.lips('L2', tg, 'rest')); a.cat.pose(tg)
        d = lerp(3.3, 2.8, smooth(t / 2.1)); S.cam.look((.35, -d, 1.95), (0, 0, 2.02), 46, focus=(0, -.3, 1.85)); S.cam.d.dof.aperture_fstop = 1.6
    return pose

@F.shot('S4', S4, S5)
def s4(S):
    """Wide from the side of the army: they laugh, hopping and tipping over."""
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(0, 0, -.20); stool(0, .12); g = place_general(S, .4, 8.6); A = army(S, 4, 2.6, 1.5, 7, 3)
    S.portrait((0, 0, 1.7), -1, 90, 260); S.w.lamp((-8, 2, 9), (0, 8, 4), '#ff9ad0', 3000, 5); S.w.lamp((8, 0, 8), (0, 8, 4), '#ffe4c4', 3400, 5)
    def pose(t, tg):
        a.stand(t, .6); a.pockets(); sit(a); a.face.set(lid=.55); a.cat.pose(tg)
        lau = smooth(t / .2); general_stands(g, t, -.28 * lau + .05 * math.sin(t * 19)); g.arm('R', .2, .9, 0, 1.6); g.arm('L', .2, .9, 0, 1.6); ringing(g, t, .8); g.face.set(lid=.9, brow=.5, mouth='shout')
        for o in A:
            q = t * 3.4 + o['p']; h = abs(math.sin(q * math.pi)); side = 1 if o['h'][0] > 0 else -1
            o.location = (o['h'][0], o['h'][1], .45 * h * lau); o.rotation_euler = (-.35 * lau * (.4 + .6 * h), .22 * math.sin(q * 3) * lau, side * -.3)
        S.cam.look((lerp(-.9, .2, smooth(t / 2.8)), -5.6, 3.0), (0, 3.4, 2.3), 27, focus=(0, 2.6, 1.0), shake=.025, t=tg); S.cam.d.dof.aperture_fstop = 4
    return pose

@F.shot('S5', S5, S6)
def s5(S):
    """Nella peeks over a barrel and says the rule; the yawning moon hangs behind her."""
    street(S); n = cast.nella().track(S.T); n.at(0, .25, -.22); wb = S.w.barrel(); wb.location = (.05, -.45, 0); wb.scale = (.95,) * 3; copy_ob(wb, loc=(-1.5, .7, 0), scale=1.1); copy_ob(wb, loc=(1.6, .9, 0), scale=1.0)
    mg, mf = moonface(S, (3.6, 24, 11.5), 2.4); S.portrait((0, .25, 1.45), -1, 140, 340)
    def pose(t, tg):
        n.stand(t * 1.6, 1.4); n.arm('R', 1.3, .3, .7, 1.7); n.arm('L', 1.3, .3, .7, 1.7); up = back(t / .3, 1.4); n.root.location = (.006 * math.sin(t * 50) * (t < .3), .25, lerp(-.8, -.10, up))
        sk = smooth((t - 1.5) / .3); n.neck.rotation_euler = (-.05 - .12 * sk, 0, -.25 * sk); n.face.set(lid=0, look=(-.1 + .8 * sk, .3 + .5 * sk), brow=.9, mouth=F.lips('L3', tg, 'uhoh'))
        yawn_moon(mf, smooth((t - .9) / 1.4))
        S.cam.look((-.25, -3.5 + .3 * smooth(t / 2.8), 1.45), (.1, .25, lerp(1.55, 1.75, smooth((t - 1.4) / 1.2))), 36, focus=(0, -.1, 1.5)); S.cam.d.dof.aperture_fstop = 2.8
    return pose

@F.shot('S6', S6, S7)
def s6(S):
    """Silence. Macro on Tobi: a long breath in."""
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(0, 0, -.20); stool(0, .12); S.portrait((0, -.2, 1.85), 1, 200, 280, k=.8)
    def pose(t, tg):
        k = smooth((t - .3) / 1.6); a.stand(0, 0); a.pockets(); sit(a); a.chest.scale = (1 + .04 * k, 1 + .08 * k, 1 + .03 * k); a.neck.rotation_euler = (-.26 * k, 0, .05)
        a.face.set(lid=lerp(.50, .92, k), brow=.7 * k, mouth='small' if t < .9 else 'o'); a.cat.pose(t * .5)
        S.cam.look((.08, lerp(-2.0, -1.65, smooth(t / 2.1)), 1.78), (.02, 0, 1.92), 58, focus=(.0, -.33, 1.8)); S.cam.d.dof.aperture_fstop = 1.6
    return pose

@F.shot('S7', S7, P1)
def s7(S):
    """One tiny yawn. A collector beside him catches it."""
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(.45, 0, -.20); stool(.45, .12); S.portrait((0, -.1, 1.6), 1, 160, 300)
    m = cast.collector_mesh(); m.location = (-.62, .45, .18); S.T.add(m); lids = closed_eyes(S, m); S.T.vis(*lids)
    def pose(t, tg):
        y = math.sin(math.pi * clamp((t - .1) / 1.1)) ** .6; a.stand(0, 0); a.pockets(); sit(a); a.neck.rotation_euler = (-.26 * y, 0, .05); a.face.set(lid=lerp(.55, .97, y), brow=.6 * y, mouth='shout' if y > .75 else ('o' if y > .2 else 'small')); a.cat.pose(tg, twitch=ring(t - .5, 6, 8))
        got = t > 1.3
        for l in lids: l.hide_render = not got
        q = smooth((t - 1.3) / .6); m.location = (-.62, .45, .18 - .12 * q); m.rotation_euler = (.12 * q, -.30 * q, .35)
        S.cam.look((-.05, -3.9 + .25 * smooth(t / 2.1), 1.75), (0, .1, 1.55), 45, focus=(0, -.1, 1.6)); S.cam.d.dof.aperture_fstop = 2.4
    return pose

# ------------------------------------------------------------------ the yawn goes round the world, one place per shot
@F.shot('P1', P1, P2)
def p1(S):
    """A sentry asleep standing on his own spear."""
    street(S); m = cast.collector_mesh(); S.T.add(m); closed_eyes(S, m); nightcap(S, m, (0, 0, 1.47), 1.0); wd = mat('stoolwood', '#a8683c', rough=.55); steel = mat('steel', '#c8d4e4', rough=.25, metal=1)
    tube('pole', [(.55, -.1, 0), (.55, -.1, 2.25)], [.035, .035], wd, None); lathe('tip', [(.09, 0), (.11, .05), (0, .42)], steel, None, (.55, -.1, 2.25), n=12)
    b = ball('bubble', .14, mat('bubble', '#bfe8ff', rough=.05, coat=1, alpha=.45), None, (-.12, -.30, 1.0)); S.T.add(b); z = zs(S, (.1, -.2, 1.55), 3, .34); S.portrait((0, -.2, 1.2), -1, 130, 300)
    def pose(t, tg):
        q = .5 - .5 * math.cos(t * 3.1); sl = smooth(t / 2.1); m.location = (.10 + .12 * sl, 0, -.10 * sl); m.rotation_euler = (.04, .22 + .14 * sl, .25); b.scale = (.25 + 1.1 * q,) * 3; b.location = (.02 + .12 * sl, -.34, .98 - .10 * sl); z(tg)
        S.cam.look((-.2, -3.6 + .2 * t, 1.25), (.15, 0, 1.2), 46, focus=(0, -.3, 1.15)); S.cam.d.dof.aperture_fstop = 2
    return pose

def tank():
    g1 = mat('tankg', '#5f8a5a', rough=.5, metal=.3, tex='rough', tex_scale=2, tex_depth=.3); g2 = mat('tankd', '#2f3440', rough=.6, metal=.4); br = mat('n_brass', '#e0b050', rough=.25, metal=1)
    o = [box('hull', (1.5, 1.9, .5), g1, None, (0, 0, .58), bevel=.16), puff('turret', (1.05, 1.1, .55), g1, None, (0, .1, 1.05), sq=.7, sqz=.6), tube('gun', [(0, -.4, 1.08), (0, -1.15, .92), (0, -1.55, .55)], [.13, .12, .11], g1, None), torus('muzzle', .11, .04, br, None, (0, -1.55, .55), (.6, 0, 0))]
    for x in (-.78, .78):
        o.append(box('track', (.34, 2.05, .50), g2, None, (x, 0, .28), bevel=.2))
        for i in range(4): o.append(lathe('wheel', [(0, .02), (.19, .02), (.19, -.02), (0, -.02)], br, None, (x * 1.24, -.70 + .47 * i, .28), (0, math.pi / 2, 0), n=18))
    return join(o, 'tank')

@F.shot('P2', P2, P3)
def p2(S):
    """Three war tanks in nightcaps, barrels drooping, snoring."""
    street(S); T0 = tank(); T0.location = (0, 0, -60); P = [((-.85, 0, 0), .28, '#4a63b8'), ((1.45, 2.0, 0), -.25, '#c65a7a'), ((-1.9, 3.8, 0), .2, '#e0a030')]; L = []; Z = []
    for i, (p, rz, c) in enumerate(P):
        o = copy_ob(T0, loc=p, rot=(0, 0, rz), scale=1.0); S.T.add(o); nightcap(S, o, (0, .15, 1.30), 2.1, c); L.append((o, p, rz)); Z.append(zs(S, (p[0] + .3, p[1] - .3, 1.9), 2, .42))
    S.portrait((-.8, -.6, 1.2), 1, 180, 380, k=1.4)
    def pose(t, tg):
        for i, (o, p, rz) in enumerate(L): q = math.sin(t * 3.0 + i * 2); o.location = p; o.scale = (1 - .015 * q, 1 - .015 * q, 1 + .045 * q); Z[i](tg + i * .5)
        S.cam.look((.9 - .5 * t, -5.6, 2.3), (-.2, 1.0, 1.25), 36, focus=(-.8, -.6, 1.2)); S.cam.d.dof.aperture_fstop = 3
    return pose

@F.shot('P3', P3, P4)
def p3(S):
    """The whole street goes to bed: houses in nightcaps shut their eyes and pull one patchwork quilt up to their windows."""
    S.w.sky('night', seed=1.0); S.w.cobbles(-11, 11, -14, 14); S.w.sun((math.radians(60), 0, math.radians(20)), '#a8b8ff', 1.8)
    lash = mat('mline', '#1c1738', rough=.7); L = []; Z = []
    for i, (x, y, sd) in enumerate([(-4.7, 1.6, 1), (.0, 0.0, 2), (4.7, 1.6, 3)]):
        h = S.w.house(w=3.8, d=3.6, h=4.3, seed=sd, lit=1.0); h.rotation_mode = 'XYZ'; S.T.add(h); h.location = (x, y, 0)
        yu = -1.8 - .03 - .28; zz = (4.3 + 4.3 * .62) / 2; lid = mat('houselid%d' % i, ['#c9a0a8', '#a8b0c8', '#dcb68a'][i], rough=.9); lids = []
        for sx in (-1, 1):
            e = empty('eye', h, (sx * .99, yu - .16, zz)); S.T.add(e); puff('lid', (1.05, .10, 1.15), lid, e, (0, 0, 0), sq=.7, sqz=.7); tube('lash', [(-.42, -.09, -.12), (0, -.11, -.40), (.42, -.09, -.12)], [.05, .10, .05], lash, e, m=8, up=(0, 1, 0)); lids.append(e)
        nightcap(S, h, (0, -1.6, 6.4), 3.6, ['#c65a7a', '#4a63b8', '#e0a030'][i]); L.append((h, x, y, lids, i)); Z.append(zs(S, (x + .6, -2.6, 5.0), 2, .7))
    q = empty('quiltroot'); S.T.add(q); cs = ['#3a3f8c', '#e8577a', '#4fb3a9', '#7a5ac8', '#f2b04a']
    for i in range(11):
        for j in range(5): puff('patch', (1.55, .55, 1.15), mat('patch%d' % ((i + 2 * j) % 5), cs[(i + 2 * j) % 5], rough=.9, sheen=.6, tex='knit', tex_scale=1.0, tex_depth=.8), q, ((i - 5) * 1.45, .10 * math.sin(i * 1.7 + j), -j * 1.02), sq=.55, sqz=.55, n=16)
    tube('fold', [((i / 16 - .5) * 16, -.35, .62 + .12 * math.sin(i * 1.4)) for i in range(17)], [.34] * 17, mat('pillow', '#fdf6e6', rough=.9, sheen=.6), q, m=10)
    S.w.lamp((-5, -9, 8), (0, 0, 3), '#ffe4c4', 2200, 4); S.w.lamp((8, -4, 9), (0, 0, 3), '#ff9ad0', 1800, 4)
    def pose(t, tg):
        k = back((t - .25) / .9, 1.0) if t > .25 else 0.0; q.location = (0, -3.0, lerp(-1.2, 2.25, k))
        shut = smooth((t - .75) / .35)
        for h, x, y, lids, i in L:
            br = math.sin(t * 3.4 + i * 1.6); h.location = (x, y, -.3 * smooth(t / 1.6)); h.rotation_euler = (-.04 * shut, (i - 1) * -.11 * shut, 0); h.scale = (1 + .012 * br * shut, 1, 1 - .014 * br * shut)
            for e in lids: e.scale = (1, 1, .15 + .85 * shut)
        for z in Z: z(tg, shut)
        S.cam.look((.3 - .2 * t, -17.5 + .7 * t, 4.6), (0, 0, 3.6), 27, focus=(0, -3, 3.5)); S.cam.d.dof.aperture_fstop = 5.6
    return pose

def boat(sail):
    hull = mat('boathull', '#9a5232', rough=.55, tex='rough', tex_scale=2); sm = mat('sail' + sail, sail, rough=.85, sheen=.4)
    o = [puff('hull', (1.7, .8, .6), hull, None, (0, 0, .22), sq=.7, sqz=.6, taper=.6), tube('mast', [(0, 0, .3), (0, 0, 1.9)], [.04, .03], hull, None), mesh_ob('sail', [(.05, 0, .65), (.95, 0, .75), (.05, 0, 1.85)], [(0, 1, 2)], sm, smooth_=False)]
    return join(o, 'boat')

@F.shot('P4', P4, P5)
def p4(S):
    """The sea tucks its boats in: each one gets a blanket of water pulled up and a small pillow."""
    S.w.sky('night', seed=4.0); S.w.sun((math.radians(56), 0, math.radians(30)), '#9fb4ff', 2.0)
    nx, ny = 110, 110; P = [((i / nx - .5) * 60, j / ny * 50 - 8, .16 * math.sin(i * .5 + j * .15) + .12 * math.sin(j * .7)) for j in range(ny + 1) for i in range(nx + 1)]
    mesh_ob('sea', P, [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)], mat('sea', '#1f5f9a', rough=.18, coat=.6))
    water = mat('seaquilt', '#2f86c0', rough=.35, sheen=.5, tex='knit', tex_scale=1.0, tex_depth=.6); foam = mat('foam', '#e8f6ff', rough=.8, sheen=.6); white = mat('pillow', '#fdf6e6', rough=.9, sheen=.6)
    spots = [((-1.0, 1.0), '#f2e3c0'), ((1.7, 4.2), '#e8737a'), ((-2.8, 7.5), '#f2c14e'), ((1.0, 11.5), '#8fd0c0'), ((-1.0, 16), '#f2e3c0')]; L = []
    for i, ((x, y), c) in enumerate(spots):
        b = boat(c); S.T.add(b); puff('pil', (.55, .40, .24), white, b, (-.70, 0, .62), sq=.7, sqz=.8)
        g = empty('tuck', None, (x, y, .3)); puff('wq', (2.2, 1.6, .46), mat('tuck%d' % i, ['#e8577a', '#f2b04a', '#7a5ac8', '#4fb3a9', '#e8577a'][i], rough=.9, sheen=.6, tex='knit', tex_scale=1.0, tex_depth=.8), g, (.22, 0, .30), sq=.55, sqz=.8); tube('foam', [(-.82, -.74, .40), (-.88, 0, .56), (-.82, .74, .40)], [.13, .16, .13], foam, g); S.T.add(g); L.append((b, g, x, y, i))
    z = zs(S, (-.9, .8, 1.4), 3, .42); S.portrait((-1.0, 1.0, .8), 1, 120, 300, k=1.3); mg, mf = moonface(S, (4.6, 34, 7.6), 2.5)
    def pose(t, tg):
        yawn_moon(mf, smooth(t / 1.6))
        for b, g, x, y, i in L:
            r = .07 * math.sin(t * 2.2 + i * 1.9); k = ease_out((t - .35 - .12 * i) / .6); b.location = (x, y, .05 + .5 * r); b.rotation_euler = (0, r, -.15 + .1 * i); g.location = (x + lerp(2.6, 0, k), y - .05, lerp(-.7, .12 + .5 * r, k)); g.rotation_euler = (0, r, -.15 + .1 * i)
        z(tg); S.cam.look((.2, -5.4 + .3 * t, 3.0), (0, 4, 1.0), 34, focus=(-1.0, 1.0, .8)); S.cam.d.dof.aperture_fstop = 3
    return pose

def penguin():
    k = mat('pg_black', '#20243a', rough=.45, coat=.3); w = mat('pg_white', '#f7f3ea', rough=.7, sheen=.4); o_ = mat('pg_orange', '#f2943a', rough=.5)
    o = [puff('b', (.62, .50, .92), k, None, (0, 0, .52), sq=.85, sqz=.8, taper=1.18, n=16), puff('belly', (.46, .20, .66), w, None, (0, -.20, .44), sq=.9, n=14), puff('beak', (.13, .20, .08), o_, None, (0, -.30, .74), sq=1, n=10)]
    for x in (-1, 1):
        o += [puff('eyep', (.15, .08, .15), w, None, (x * .11, -.21, .82), sq=1, n=10), tube('shut', [(x * .11 - .055, -.262, .825), (x * .11, -.272, .80), (x * .11 + .055, -.262, .825)], [.008, .012, .008], k, None, m=6, up=(0, 1, 0)),
              puff('wing', (.11, .22, .50), k, None, (x * .34, 0, .48), rot=(0, -x * .22, 0), sq=.9, n=10), puff('foot', (.20, .30, .09), o_, None, (x * .14, -.14, .05), sq=.7, n=10)]
    return join(o, 'penguin')

@F.shot('P5', P5, P6)
def p5(S):
    """Ten thousand penguins, all snoring, leaning on each other. The front one has a nightcap."""
    S.w.sky('night', seed=6.0); S.w.sun((math.radians(50), 0, math.radians(-30)), '#c8d8ff', 2.6)
    puff('snow', (120, 200, 2), mat('snow', '#dfe8fa', rough=.85, sheen=.5, tex='rough', tex_scale=.4, tex_depth=.4), None, (0, 60, -1), sq=.2, sqz=.2, n=12)
    pg = penguin(); pg.location = (0, 0, -60); r = random.Random(12); L = []
    for j in range(42):
        y = j * 1.05 + j * j * .012; n = 9 + j // 2
        for i in range(n):
            o = copy_ob(pg, scale=r.uniform(.85, 1.1)); h = ((i - (n - 1) / 2) * .86 + r.uniform(-.2, .2) + (j % 2) * .4, y + r.uniform(-.25, .25), 0); o['p'] = r.random(); o.location = h; o.rotation_euler = (0, 0, r.uniform(-.4, .4))
            if j < 9: S.T.add(o); L.append((o, h, o.rotation_euler.z))
    hero = copy_ob(pg, scale=1.35); hero.location = (.1, -1.2, 0); S.T.add(hero); nightcap(S, hero, (0, 0, .96), .9, '#c65a7a'); z = zs(S, (.3, -1.4, 1.3), 3, .34); S.portrait((0, -1.2, 1.0), 1, 90, 260)
    def pose(t, tg):
        for o, h, rz in L: q = math.sin(t * 2.6 + o['p'] * 2.0 + h[0] * .35); o.location = h; o.rotation_euler = (0, .16 * q, rz)
        hero.location = (.1, -1.2, 0); hero.rotation_euler = (.05 * math.sin(t * 3), .20 * math.sin(t * 2.4), 0); z(tg)
        k = ease_io(t / 2.1); S.cam.look((0, lerp(-4.6, -6.2, k), lerp(1.6, 4.6, k)), (0, lerp(1, 9, k), lerp(.8, .2, k)), 32, focus=(0, lerp(-1.2, 2, k), .8)); S.cam.d.dof.aperture_fstop = 3.5
    return pose

@F.shot('P6', P6, P7)
def p6(S):
    """The mountains close their eyes."""
    S.w.sky('night', seed=8.0); S.w.sun((math.radians(58), 0, math.radians(35)), '#b4c4ff', 2.4)
    rock = mat('rock', '#5d5a92', rough=.85, tex='rough', tex_scale=.35, tex_depth=.8); snow = mat('snow', '#dfe8fa', rough=.85, sheen=.5); line = mat('mline', '#1c1738', rough=.7)
    puff('ground', (90, 90, 2), mat('mground', '#3c3a6c', rough=.9, tex='rough', tex_scale=.5), None, (0, 30, -1.1), sq=.2, sqz=.2, n=12)
    L = []
    for i, (x, y, k) in enumerate([(-1.2, 4, 1.0), (4.6, 9, 1.35), (-6.5, 11, 1.5), (1.0, 17, 1.9)]):
        g = empty('mount', None, (x, y, 0), scale=k); lathe('cone', [(3.2, 0), (2.5, 1.0), (1.55, 2.6), (.75, 3.9), (.2, 4.5), (0, 4.6)], rock, g, n=30); lathe('cap', [(1.06, 3.25), (.80, 3.95), (.25, 4.55), (0, 4.68)], snow, g, n=30)
        for sx in (-1, 1): tube('eye', [(sx * .62 - .34, -1.95, 2.12), (sx * .62, -2.12, 1.86), (sx * .62 + .34, -1.95, 2.12)], [.04, .09, .04], line, g, m=8, up=(0, 1, 0))
        mo = torus('mouth', .20, .07, line, g, (0, -2.42, 1.15), (math.pi / 2, 0, 0), n=24, m=8); S.T.add(g, mo); L.append((g, mo, x, y, k, i))
    z = zs(S, (-.2, 2.0, 4.4), 3, .9); S.portrait((-1.2, 2.0, 2.2), 1, 130, 330, k=2.0); mg, mf = moonface(S, (6.5, 30, 17), 2.4)
    def pose(t, tg):
        yawn_moon(mf, smooth(.3 + t / 2))
        for g, mo, x, y, k, i in L: q = math.sin(t * 2.4 + i * 1.3); g.location = (x, y, -.25 * smooth(t / 2.1) + .06 * q); g.scale = (k * (1 + .012 * q), k, k * (1 - .012 * q)); mo.scale = (.7 + .45 * (q * .5 + .5),) * 3
        z(tg); S.cam.look((.6 - .5 * t, -9.0, 2.0), (0, 8, 3.8), 30, focus=(-1.2, 2.5, 2.0)); S.cam.d.dof.aperture_fstop = 4
    return pose

@F.shot('P7', P7, DR)
def p7(S):
    """The planet itself rolls over onto its pillow."""
    S.w.sky('space', clouds=0); S.w.sun((math.radians(55), 0, math.radians(35)), '#fff0dc', 3.4)
    g = empty('planet'); sea = mat('psea', '#2f7fc4', rough=.45, coat=.3); land = mat('pland', '#63b06a', rough=.8, tex='rough', tex_scale=2, tex_depth=.5); line = mat('mline', '#1c1738', rough=.7); S.T.add(g)
    ball('globe', 2.0, sea, g, n=48); r = random.Random(5)
    for i in range(26):
        v = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized()
        if v.y < -.55 and abs(v.x) < .7: continue
        o = puff('isle', (r.uniform(.6, 1.3), r.uniform(.5, 1.0), .28), land, g, v * 1.93, sq=.9, sqz=.8, n=16); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
    for x in (-1, 1):
        tube('eye', [(x * .68 - .34, -1.90, .30), (x * .68, -2.04, .06), (x * .68 + .34, -1.90, .30)], [.03, .07, .03], line, g, m=8, up=(0, 1, 0))
        puff('blush', (.40, .06, .22), mat('t_blush', '#ef8068', rough=.6, alpha=.42), g, (x * .95, -1.78, -.32), sq=1, n=12)
    mo = torus('mouth', .18, .05, line, g, (0, -2.01, -.55), (math.pi / 2, 0, 0), n=24, m=8); S.T.add(mo)
    pil = puff('pillow', (3.4, 2.4, 1.1), mat('pillow', '#fdf6e6', rough=.9, sheen=.6), None, (-1.3, .2, -2.4), sq=.6, sqz=.8); S.T.add(pil); z = zs(S, (.9, -2.0, 1.6), 3, .7); mg, mf = moonface(S, (2.6, 9, 3.9), .95)
    S.w.lamp((-7, -3, 4), (0, 0, 0), '#ff8ad8', 700, 3); S.w.lamp((7, 2, -2), (0, 0, 0), '#7aa8ff', 600, 3)
    def pose(t, tg):
        k = back((t - .25) / .9, 1.1) if t > .25 else 0.0; q = math.sin(t * 3); g.rotation_euler = (0, -.95 * k, 0); g.location = (-.35 * k, 0, -.45 * k); g.scale = (1 + .01 * q,) * 3; mo.scale = (.8 + .35 * (q * .5 + .5),) * 3; pil.location = (-1.3, .3, -2.4 + .15 * k); pil.scale = (1, 1, 1 - .25 * max(0, ring(t - 1.0, 3, 5)))
        yawn_moon(mf, smooth(.2 + t / 1.6)); z(tg); S.cam.look((0, -12.5 + .5 * t, .6), (0, 0, .1), 45, focus=(0, -2, 0)); S.cam.d.dof.aperture_fstop = 4
    return pose

# ------------------------------------------------------------------ the drop and the night
@F.shot('DR', DR, AF)
def dr(S):
    """THE DROP. The moon takes the night by its edge and pulls it down over the whole town."""
    street(S, 'dusk', seed=1.0); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(.1, 0, -.20); stool(.1, .12); g = place_general(S, -.2, 7.4, 1.9); A = army(S, 4, 9.0, 1.5, 5, 3)
    mg, mf = moonface(S, (0, 15, 15.5), 2.6); sh = starry_sheet(S); Q = mounds(S, 4, 80, 8, 1.0, 17); fl = S.w.lamp((0, -1, 7), (0, 8, 5), '#d8c8ff', 1500, 4); S.T.val(fl.data, 'energy')
    S.portrait((0, 0, 1.7), 1, 90, 300); S.w.lamp((-8, 2, 9), (0, 8, 4), '#ff9ad0', 2600, 5); hit = (HIT - DR) / 24
    def pose(t, tg):
        drop = ease_in(clamp((t - .10) / (hit - .10)), 2.2); b = ring(t - hit, 2.4, 4.5) if t > hit else 0
        a.stand(t, .5); a.pockets(); sit(a); a.face.set(lid=1.0, mouth='rest'); a.neck.rotation_euler = (.10 * smooth((t - hit - .3) / .8), 0, .14 * smooth((t - hit - .3) / .8)); a.cat.pose(tg)
        general_stands(g, t, -.30 * smooth(t / .5) + .5 * smooth((t - hit - .6) / 1)); g.arm('R', .4, 1.9 * smooth(t / .4) * (1 - smooth((t - 2.4) / 1.2)), 0, .5); g.arm('L', .4, 1.9 * smooth(t / .4) * (1 - smooth((t - 2.4) / 1.2)), 0, .5); g.face.set(lid=0, look=(0, .8), brow=1, mouth='o')
        mg.location = (0, 15, lerp(17, 12.6, drop) + .5 * b); mf.set(lid=.97 if t > hit else .55, mouth='smile' if t > hit else 'o', brow=.3)
        sh.location = (0, 16.0, 26); sh.scale = (1, 1, lerp(.16, .76, drop) + .03 * b)
        for o in A: f = smooth((t - hit - o['p'] * .4) / .3); o.location = (o['h'][0], o['h'][1], -.35 * f); o.rotation_euler = (-1.45 * f, 0, 0)
        for o in Q: k = back((t - hit - .05 - (20 - o['h'][1]) * .022) / .45, 1.3) if t > hit + .05 + (20 - o['h'][1]) * .022 else 0.0; o.location = (o['h'][0], o['h'][1], lerp(-1.6, .12, k))
        fl.data.energy = 900 + 6000 * math.exp(-max(0, t - hit) * 5) * (t >= hit)
        w = smooth((t - hit - 1.2) / 2.2); S.cam.look((.15, lerp(-5.0, -8.0, w), lerp(1.3, 4.4, w)), (0, 8, lerp(5.6, 2.6, w)), 23, focus=(0, 1, 1.8), shake=.14 * math.exp(-max(0, t - hit) * 3) * (t > hit), t=tg); S.cam.d.dof.aperture_fstop = 4
    return pose

def night(S, seed=4):
    street(S, 'night', seed=9.0); Q = mounds(S, seed, 75, 7.5, 1.2, 24)
    return Q
def breathe(Q, t):
    for o in Q: o.location = (o['h'][0], o['h'][1], o['h'][2] + .07 * math.sin(t * 2.3 + o['p'] * 6))

@F.shot('AF', AF, AW)
def af(S):
    """Very wide and still: the whole town is a lumpy bed. One pair of eyes is open."""
    Q = night(S); g = place_general(S, .3, 9.0, 1.7); z1 = zs(S, (-2.4, 4, 1.2), 3, .6); z2 = zs(S, (3.0, 9, 1.4), 3, .8); S.w.lamp((-3, 3, 8), (0, 9, 3), '#cfd8ff', 1600, 3); S.w.lamp((6, 14, 7), (0, 9, 3), '#ff9ad0', 1500, 3)
    def pose(t, tg):
        breathe(Q, tg); general_stands(g, t, .05); g.face.set(lids=(blink(t, [.9]), blink(t, [.9])), look=(math.sin(t * 2.4) * .9, 0), brow=.8, mouth='small'); z1(tg); z2(tg + .7)
        S.cam.look((0, -9.5 + .4 * t, 7.2), (0, 9, 2.0), 30, focus=(.3, 9, 3.5)); S.cam.d.dof.aperture_fstop = 5.6
    return pose

@F.shot('AW', AW, PI)
def aw(S):
    """Medium on the General, alone in the dark, looking left and right."""
    Q = night(S, 6); g = place_general(S, 0, 4.5, 1.6); z = zs(S, (2.0, 3.0, 1.1), 3, .5); S.portrait((0, 3.8, 3.2), -1, 130, 280, key_color='#dfe6ff', k=1.7)
    def pose(t, tg):
        breathe(Q, tg); lk = math.sin(t * 2.2) * (1 - smooth((t - 1.15) / .2)); general_stands(g, t, .08); g.neck.rotation_euler = (.08, .05 * lk, .28 * lk); g.arm('R', .5, .4, .7, 1.5); g.arm('L', .5, .4, .7, 1.5)
        g.face.set(lid=blink(t, [.6, 2.3]), look=(lk, 0), brow=1.0, mouth=F.lips('L4', tg, 'uhoh')); z(tg)
        d = lerp(9.6, 8.4, smooth(t / 2.8)); S.cam.look((.4, 4.5 - d, 3.0), (0, 4.5, 3.15), 45, focus=(0, 3.9, 3.2)); S.cam.d.dof.aperture_fstop = 2.8
    return pose

def pillow(S):
    p = empty('pillowroot'); puff('pillow', (1.15, .42, .80), mat('pillow', '#fdf6e6', rough=.9, sheen=.6), p, sq=.55, sqz=.55, n=32)
    for x in (-1, 1):
        for z in (-1, 1): ball('tuft', .06, mat('pillowtie', '#f2a9b8', rough=.8), p, (x * .48, -.08, z * .32))
    S.T.add(p); return p

@F.shot('PI', PI, HG)
def pi_(S):
    """Kind beat. Eyes still shut, Tobi sleepwalks over and holds up a little pillow."""
    Q = night(S, 8); a = cast.tobi().track(S.T); a.cat.track(S.T); g = place_general(S, 1.35, 1.4, 1.05, -.55); p = pillow(S); S.portrait((-.2, .2, 2.0), -1, 170, 340, key_color='#ffe8c8')
    def pose(t, tg):
        breathe(Q, tg); w = smooth(t / 1.4); x = lerp(-2.1, -.75, w); a.at(x, .1, 0, 1.05)
        if w < .98: a.walk(t, speed=.62, stride=.34)
        else: a.stand(t)
        up = smooth((t - 1.2) / .5); a.arm('R', lerp(.9, 1.55, up), .02, .25, .35); a.arm('L', lerp(.9, 1.55, up), .02, .25, .35); a.face.set(lid=1.0, mouth='rest'); a.neck.rotation_euler = (.10, .10, 0); a.cat.pose(tg)
        p.location = (x + .66, -.10, lerp(1.20, 1.62, up)); p.rotation_euler = (0, .06 * math.sin(t * 2), 1.05); p.scale = (.85,) * 3
        general_stands(g, t, .26 * up); g.arm('R', .5, .35, .5, 1.2); g.arm('L', .5, .35, .5, 1.2); g.face.set(lid=max(.1, blink(t, [1.8])), look=(-.8, -.7), brow=.9, mouth='small' if t < 2 else 'o')
        S.cam.look((-.1, -6.0 + .4 * smooth(t / 2.8), 2.1), (.2, .5, 2.0), 42, focus=(-.3, -.1, 1.9)); S.cam.d.dof.aperture_fstop = 2.8
    return pose

@F.shot('HG', HG, UP)
def hg(S):
    """He hugs it and snores. Then his own bells start to ring."""
    Q = night(S, 10); g = place_general(S, 0, 3.5, 1.5); p = pillow(S); z = zs(S, (1.6, 2.4, 4.6), 3, .7); S.portrait((0, 2.8, 2.7), 1, 160, 300, key_color='#ffe8c8', k=1.6); ring_at = 44 / 24
    def pose(t, tg):
        breathe(Q, tg); hug = smooth(t / .5); br = math.sin(t * 3.6); r = smooth((t - ring_at) / .15); general_stands(g, t, .10 * hug); g.arm('R', .85 * hug, .12, .75 * hug, .65 * hug); g.arm('L', .85 * hug, .12, .75 * hug, .65 * hug); g.neck.rotation_euler = (.08, .24 * hug * (1 - r * .5), .03 * br)
        p.location = (0, 3.5 - 1.55, lerp(1.2, 1.95, hug) + .04 * br); p.scale = (1.45, 1.45, 1.45 * (1 - .08 * hug)); ringing(g, t, r * 1.2); g.root.location = (.09 * math.sin(t * 47) * r, 3.5, .06 * abs(math.sin(t * 31)) * r)
        g.face.set(lid=1.0, brow=.3, mouth=('o' if br > 0 else 'small') if t > .5 else 'smile'); z(tg, hug)
        d = lerp(8.6, 7.6, smooth(t / 3.5)); S.cam.look((-.3, 3.5 - d, 2.7), (0, 3.5, 2.75), 42, focus=(0, 2.4, 2.4), shake=.08 * r, t=tg); S.cam.d.dof.aperture_fstop = 2.8
    return pose

@F.shot('UP', UP, LOOP)
def up_(S):
    """Everything jumps awake at once: quilts fly, soldiers leap, Nella pops up shouting."""
    street(S, 'dusk', seed=1.0); Q = mounds(S, 4, 60, 8, 3.0, 20); A = army(S, 4, 4.5, 1.6, 9, 3); g = place_general(S, .3, 11, 2.1); n = cast.nella().track(S.T); n.at(-.15, 0, 0); S.portrait((-.15, 0, 1.6), -1, 150, 330); S.w.lamp((-8, 2, 9), (0, 9, 4), '#ff9ad0', 3000, 5)
    def pose(t, tg):
        for o in Q: f = max(0, t - o['p'] * .25); o.location = (o['h'][0] * (1 + .5 * f), o['h'][1] + 2 * f, o['h'][2] + (9 + 6 * o['p']) * f - 5 * f * f); o.rotation_euler = (4 * f * (o['p'] - .5), 5 * f * o['p'], o['p'] * 3)
        for o in A: f = max(0, t - o['p'] * .2); z = max(0, 7 * f - 9 * f * f); o.location = (o['h'][0], o['h'][1], z if z > 0 else .2 * abs(math.sin(t * 13 + o['p'] * 9))); o.rotation_euler = (-.5 * ring(f, 3, 3), .3 * math.sin(t * 14 + o['p'] * 7), 0)
        general_stands(g, t, -.15); g.arm('R', .3, 2.3, 0, .4); g.arm('L', .3, 2.3, 0, .4); ringing(g, t, 1.3); g.face.set(lid=0, brow=1.0, mouth='shout')
        k = back(t / .3, 1.6); n.stand(t * 2, 1.5); n.root.location = (-.15, 0, lerp(-1.5, 0, k)); s = F.loud('L5', tg); n.arm('R', .4, 2.1, 0, 1.3); n.arm('L', .4, 2.1, 0, 1.3); n.neck.rotation_euler = (-.1 - .1 * s, .06 * math.sin(t * 30), 0); n.face.set(lid=0, brow=1.0, mouth=F.lips('L5', tg, 'uhoh', True))
        S.cam.look((.1, -4.2 + .3 * t, 1.5), (0, 3, 2.5), 28, focus=(-.15, -.2, 1.6), shake=.06 * math.exp(-t * 1.2), t=tg); S.cam.d.dof.aperture_fstop = 3
    return pose

@F.shot('LOOP', LOOP, END)
def loop(S):
    """Back to the first picture. A tiny tax man begs; the next frame is frame one."""
    return opening(S, False)

# ------------------------------------------------------------------ sound: the track is the music; these are the effects and the silences
def yawn_sound(d=1.0, base=250):
    Z = sound; t = Z.T(d); k = t / d; f = base * (1 + .55 * np.sin(np.pi * np.clip(k * 1.5, 0, 1)) - .35 * k); ph = Z.sweep(f); y = sum(np.sin(ph * h) / h ** 1.2 for h in range(1, 12)) + Z.rnd(len(t), 3) * .5
    y = Z.filt(y, [500, 1100], 'bp') + .5 * Z.filt(y, [1100, 1900], 'bp'); return y / (np.abs(y).max() + 1e-9) * np.sin(np.pi * np.clip(k, 0, 1)) ** .8 * .6
def snore(d=1.4, seed=31):
    Z = sound; t = Z.T(d); am = np.maximum(0, np.sin(TAU * 31 * t)) ** 2; return Z.filt(Z.rnd(len(t), seed), [90, 520], 'bp') * (.3 + am) * np.sin(np.pi * t / d) ** 2 * 1.2

@F.sound
def mix(M):
    Z = sound; A = M.add; at = F.at
    M.gate(at(S6) - .02, at(P1), 0, fade=.04)                 # silence, and the one tiny yawn
    M.gate(at(HIT) - .45, at(HIT), 0, fade=.02)               # silence, then the blanket lands
    M.gate(at(AW), at(HG), .30, fade=.15, lp=900)             # night: the music is far away
    M.gate(at(HG), at(HG) + 44 / 24, .45, fade=.1, lp=1400)
    A(Z.stomp(.7), .02, .6, 0, send=.3); A(Z.clank(300, .5), .05, .4)
    for i in range(20): A(Z.ting(2900 + 250 * (i % 2), .25), at(S2) + i * .075, .28, .2 * (-1) ** i)
    for i in range(10): A(Z.step(i), at(S4) + i * .27, .4, .5 * (-1) ** i)
    A(Z.whoosh(.35), at(S5) - .1, .4); A(Z.heart(), at(S6) + .5, .5); A(Z.heart(), at(S6) + 1.3, .5)
    A(yawn_sound(1.1), YAWN, .9, 0, send=.35); A(yawn_sound(.7, 190), at(S7) + 1.3, .5, -.4, send=.3); A(Z.celesta('E5'), at(S7) + 1.4, .5, -.3, send=.4)
    for i, c in enumerate((P1, P2, P3, P4, P5, P6, P7)): A(Z.whoosh(.3, i % 2 == 0), at(c) - .12, .42, .5 * (-1) ** i); A(Z.celesta(['E5', 'D5', 'C5', 'B4', 'A4', 'G4', 'E4'][i]), at(c) + .25, .55, 0, send=.5)
    A(snore(1.2), at(P1) + .3, .7, -.2); A(snore(1.6, 33), at(P2) + .2, 1.0); A(Z.stomp(.6, 3), at(P3) + .9, .7, 0, send=.3); A(Z.debris(1.0, 16), at(P3) + .5, .35); A(Z.wind(2.1), at(P4), .35); A(Z.poof(), at(P4) + .9, .6)
    for i in range(3): A(snore(.9, 40 + i), at(P5) + .15 * i, .5, (i - 1) * .7)
    A(Z.drone('A1', 2.1), at(P6), .7); A(snore(1.9, 50), at(P7) + .1, .9, 0, send=.3)
    A(Z.riser(1.0), at(HIT) - 1.45, .5); A(Z.boom(), at(HIT), 1.0, 0, send=.45); A(Z.stomp(1.0, 5), at(HIT) + .02, .7, send=.4); A(Z.poof(.9), at(HIT) + .1, .8)
    for i, n in enumerate(('A5', 'E5', 'C5', 'A4')): A(Z.celesta(n, 1.6), at(HIT) + .9 + .28 * i, .4, .3 * (-1) ** i, send=.7)
    for k in range(4): A(snore(1.5, 60 + k), at(AF) + .2 + 1.0 * k, .35, .5 * (-1) ** k)
    A(Z.tick(), at(AF) + .9, 1.0); A(Z.wind(2.8), at(AW), .12); A(Z.tick(), at(AW) + .6, .9, -.5); A(Z.tick(), at(AW) + 1.0, .9, .5)
    for i in range(5): A(Z.step(i), at(PI) + .25 * i, .35, -.5 + .1 * i)
    A(Z.poof(), at(PI) + 1.6, .5); A(snore(1.0, 70), at(HG) + .55, .8)
    for i in range(18): A(Z.ting(2600 + 400 * (i % 2), .3), at(HG) + 44 / 24 + i * .10, .25 + .025 * i, .25 * (-1) ** i)
    A(Z.whoosh(.6, True, 200, 3000), at(UP) - .15, .7); A(Z.stomp(.8, 9), at(UP), .8, send=.3); A(Z.debris(1.6, 30), at(UP) + .05, .18)
    for i in range(12): A(Z.ting(2600 + 400 * (i % 2), .3), at(UP) + i * .09, .14, .3 * (-1) ** i)
    A(Z.stomp(.3, 11), at(LOOP), .45); A(Z.tick(), at(LOOP) + .1, .8)

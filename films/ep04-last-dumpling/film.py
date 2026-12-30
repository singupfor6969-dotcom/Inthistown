"""EP 04: THE LAST DUMPLING. 55 seconds, 24 fps, 17 frames to the beat."""
from engine.kit import *
from engine.post import Caption

F = FILM = Film('ep04-last-dumpling', frames=1320)
S1, S2, S3, S4, S5, S6, S7, S8, S9 = 0, 85, 136, 204, 255, 323, 408, 493, 578
DR, P1, P2, P3, P4, SM, HIT, TA, AP, LOOP, END = 646, 731, 767, 803, 839, 875, 977, 1062, 1113, 1215, 1320
THROW = DR + 14                  # the slipper leaves her hand
PAT = S7 + 62
BAM = HIT + 16                   # the slap

# ------------------------------------------------------------------ voices
F.say('L1', .12, [['In', 'this', 'town,'], ['never', 'take'], ['the', '*last', 'one.']], y=.82, until=F.at(S2))
F.say('L2', F.at(S2) + .45, [['*MINE!']], 'shout', y=.82, size=1.25, until=F.at(S3), gain=1.3)
F.say('L3', F.at(S3) + .8, [['Was', 'it'], ['*good?']], y=.82, until=F.at(S4), send=.15)
F.say('L4', F.at(S4) + .5, [['Say', '*yes.']], y=.82, until=F.at(S5))
F.say('L5', F.at(S5) + .35, [['It', 'was'], ['*SMALL!']], 'shout', y=.82, until=F.at(S6), gain=1.2)
F.say('L6', F.at(S6) + 1.9, [['Oh,', '*no.']], y=.82, until=F.at(S7))
F.say('L7', F.at(S8) + 1.0, [['Ha!'], ['*Missed', 'me!']], 'shout', y=.82, until=F.at(S9), gain=1.2)
F.say('L8', F.at(S9) + .45, [['I', "haven't"], ['*started.']], y=.82, until=F.at(DR), send=.15)
F.say('L9', F.at(SM) + .5, [['So', 'where'], ['is', '*it?']], 'shout', y=.82, until=F.at(SM) + 3.2)
F.say('L10', F.at(AP) + 1.7, [['*Sorry.']], 'whisper', y=.82, size=1.2, until=F.at(LOOP), gain=.85, send=.2)
F.say('L11', F.at(END) - (F.V['L11']['dur'] + .1), [['And', "that's"], ['*why...']], y=.82, until=F.dur)

# ------------------------------------------------------------------ picture effects
F.effect('shake', 26, 14, amp=.006)
F.effect('zoom', S2, 14, amp=.10, c=(.5, .42)); F.effect('shake', S2 + 10, 26, amp=.018)
F.effect('shake', S5 + 8, 40, amp=.010)
F.effect('dark', S6, S7 - S6, amp=.08)
F.effect('shake', S8 + 8, 22, amp=.02)
F.effect('ink', THROW, 3, invert=True, thick=1.6); F.effect('ink', THROW + 3, 2, invert=False, thick=1.6); F.effect('ink', THROW + 5, 3, invert=True, fade=1.0, thick=1.3)
F.effect('shake', THROW, 30, amp=.024); F.effect('lines', THROW + 8, 40, amp=.35, c=(.5, .4), color=(1, .95, .85))
for f in (P1, P2, P3, P4): F.effect('lines', f, 30, amp=.22, c=(.5, .5), color=(1, .95, .9))
F.effect('ink', BAM, 3, invert=True, thick=1.6); F.effect('flash', BAM + 3, 7, amp=.5, color=(1, .9, .7)); F.effect('shake', BAM, 34, amp=.03); F.effect('chroma', BAM, 20, amp=.008)

# ------------------------------------------------------------------ props
def slipper_obj():
    slip = mat('m_slip', '#e8577a', rough=.8, sheen=.4); g = empty('flyslipper')
    puff('sole', (.24, .40, .08), slip, g, (0, 0, -.04), sq=.8, sqz=.5); puff('vamp', (.25, .20, .13), slip, g, (0, -.08, .02), sq=.8, sqz=.8); return g

def dumpling(parent=None, loc=(0, 0, 0), k=1.0):
    g = empty('dumpling', parent, loc, scale=k); d = mat('dough', '#fbe8c4', rough=.55, sss=.15, coat=.25, tex='rough', tex_scale=3, tex_depth=.25)
    puff('body', (.30, .24, .18), d, g, (0, 0, .09), sq=.9, sqz=.75, taper=.75, n=32)
    for i in range(7): x = (i - 3) * .032; tube('pleat', [(x * 1.35, -.02, .13), (x, 0, .19 - abs(i - 3) * .006), (x * .9, .025, .14)], [.012, .022, .010], d, g, m=8)
    e = mat('pupil', '#08060a')
    for x in (-1, 1): ball('de', .012, e, g, (x * .045, -.116, .085), n=8)
    tube('dm', [(-.022, -.118, .060), (0, -.121, .048), (.022, -.118, .060)], [.005] * 3, e, g, m=6)
    return g

def stall(S, x=0, y=0, cloth='#d8433a'):
    wd = mat('stoolwood', '#a8683c', rough=.55, tex='rough', tex_scale=2.2, tex_depth=.6); red = mat('awnr', cloth, rough=.85, sheen=.4); white = mat('awnw', '#fdf0d8', rough=.85, sheen=.4)
    g = empty('stall', None, (x, y, 0))
    box('counter', (2.6, .9, .16), wd, g, (0, 0, .86), bevel=.04); box('front', (2.4, .10, .72), wd, g, (0, -.34, .42), bevel=.03)
    for sx in (-1, 1): tube('pole', [(sx * 1.22, .3, 0), (sx * 1.22, .3, 2.75)], [.06, .06], wd, g)
    for i in range(10): puff('awn', (.29, 1.2, .16), red if i % 2 else white, g, ((i - 4.5) * .28, .05, 2.78), rot=(.28, 0, 0), sq=.5, sqz=.6, n=12); puff('scallop', (.28, .10, .24), red if i % 2 else white, g, ((i - 4.5) * .28, -.54, 2.55), sq=.9, sqz=.9, n=12)
    bam = mat('bamboo', '#d9a85a', rough=.6, tex='rough', tex_scale=2)
    for sx in (-1, 1):
        for i in range(2): lathe('steamer', [(0, 0), (.30, 0), (.33, .03), (.33, .15), (.30, .17), (0, .17)], bam, g, (sx * .82, .05, .94 + i * .18), n=28)
    lathe('plate', [(0, 0), (.30, 0), (.36, .045), (.34, .05), (.28, .02), (0, .02)], mat('plate', '#e8f0ff', rough=.2, coat=1), g, (-.15, -.18, .94), n=32)
    S.w.lamp((x + .9, y - .2, 2.35), (x, y, .9), '#ffb648', 45, .6)
    return g

def paper_lantern(S, x, y, z):
    g = empty('lantern', None, (x, y, z)); puff('lamp', (.45, .45, .55), glow('lant', '#ff9a4a', 2.6), g, sq=.9, sqz=.9); box('cap', (.26, .26, .07), mat('beam', '#43263a', rough=.7), g, (0, 0, .29))

def street(S, sky='dusk', seed=0.0, lanterns=True):
    S.w.sky(sky, seed=seed); S.w.cobbles(-5.4, 5.4, -10, 44); H = S.w.street(66, y0=-20, seed=5)
    S.w.sun((math.radians(62), 0, math.radians(150)), '#ffb37a' if sky == 'dusk' else '#8fa4ff', 3.0 if sky == 'dusk' else 1.4)
    if lanterns:
        for i in range(6): paper_lantern(S, (-1) ** i * 3.6, 2 + i * 3.2, 3.6 + .2 * (i % 2))
    return H

def baron_at(S, x=0, y=6, k=1.7, turn=0.0):
    g = cast.baron().track(S.T); g.root.scale = (k,) * 3; g.at(x, y, 0, turn); return g

def stands(g, t, lean=0.0):
    g.stand(t, 1.5); g.arm('R', .15, .35, .2, .4); g.arm('L', .15, .35, .2, .4); g.chest.rotation_euler = (lean * .3, 0, 0); g.neck.rotation_euler = (lean, 0, 0)

def army(S, rows=3, y0=6.0, dy=1.5, seed=3, per=4):
    r = random.Random(seed); m = cast.collector_mesh(); m.location = (0, 0, -60); out = []
    for j in range(rows):
        for sx in (-1, 1):
            for i in range(per):
                o = copy_ob(m, scale=1.0); o['h'] = (sx * (1.7 + i * .95) + r.uniform(-.08, .08), y0 + j * dy, 0); o['p'] = r.random(); o.location = o['h']; out.append(o); S.T.add(o)
    return out

def pinch(S):
    """Two giant iron fingers coming down from the sky."""
    iron = mat('b_iron', '#35506a', rough=.36, metal=.85, tex='rough', tex_scale=1.2, tex_depth=.3); brass = mat('b_brass', '#d59a3a', rough=.26, metal=1); coat = mat('b_coat', '#8c1f3a', rough=.55, sheen=.4)
    g = empty('pinch'); F_ = []
    for sx in (-1, 1):
        f = empty('finger', g, (sx * .2, 0, 0)); F_.append(f)
        tube('seg1', [(sx * .03, 0, .04), (sx * .16, 0, .30)], [.075, .11], iron, f, m=16); ball('tip', .078, iron, f, (sx * .03, 0, .04)); torus('k', .11, .035, brass, f, (sx * .16, 0, .30), (0, sx * .5, 0))
        tube('seg2', [(sx * .16, 0, .30), (sx * .14, .02, .75)], [.115, .15], iron, f, m=16)
    puff('palm', (.85, .55, .55), iron, g, (0, .03, .95), sq=.5, sqz=.5); torus('cuff', .42, .10, brass, g, (0, .04, 1.30)); tube('sleeve', [(0, .05, 1.3), (.5, .6, 4.5)], [.40, .55], coat, g, m=20)
    S.T.add(g, *F_); return g, F_

def shot1(S, first):
    """The first picture and the last: the dumpling, Tobi beside the stall, a very small old lady behind it."""
    D = (END - LOOP) / 24
    street(S); stall(S, 0, 0); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(.72, .25, 0, -.12); m = cast.miso().track(S.T); m.at(-.55, .62, .66)
    d = dumpling(None, (-.15, -.18, .965), 1.15)
    S.portrait((.4, 0, 1.8), 1, 110, 300); S.w.lamp((-1.2, -1.6, 2.0), (-.15, -.18, 1.05), '#fff0d8', 55, .8)
    g, fg = pinch(S); c = cast.collector_mesh(); c.location = (-1.35, -.55, .12); S.T.add(c); ha = empty('grab'); cast.hand(ha, mat('k_skin', '#eab48c', rough=.5), 1.3, thumb=1); S.T.add(ha)
    def pose(t, tg):
        u = t if first else t - D
        a.stand(u, .7); a.pockets(); a.neck.rotation_euler = (-.04, .05, -.06); a.face.set(lid=max(.5, blink(u, [1.7])), look=(-.25, -.35), mouth=F.lips('L1', tg, 'rest') if first else F.lips('L11', tg, 'rest')); a.cat.pose(u)
        m.stand(u, .6); m.arm('R', .5, .1, .3, .9); m.arm('L', .5, .1, .3, .9); m.face.set(lid=max(.35, blink(u, [2.4])), look=(.3, -.3), mouth='flat' if 'flat' in m.face.mouths else 'rest')
        k = smooth(t / 3.5) if first else 1 - smooth(t / D)
        v = smooth((u - 1.7) / 1.6) if first else 0.0; come = 1.0 if first else smooth((t - (D - 1.1)) / 1.0); close = smooth(u / 1.4) if first else 0.0
        d.location = (-.15, -.18, .965); d.scale = (1.15,) * 3
        g.location = (-.15, -.18, 1.02 + 3.5 * (1 - come) + .02 * math.sin(u * 23) * (u > 1.7) * first + .03 * v); g.scale = (.55,) * 3
        for f, sx in zip(fg, (-1, 1)): f.location = (sx * lerp(.30, .20, close), 0, 0)
        r = 0.0 if first else smooth(t / 2.2) * (1 - smooth((t - (D - 1.1)) / .5)); ha.location = (lerp(-.95, -.42, r), lerp(-.45, -.22, r), lerp(.80, 1.08, r)); ha.rotation_euler = (0, -1.25, .2); c.rotation_euler = (0, .2 * r, .7)
        S.cam.look((lerp(-.15, .0, k), lerp(-2.55, -3.1, k), lerp(1.22, 1.45, k)), (lerp(-.05, .05, k), 0, lerp(1.45, 1.58, k)), 28, focus=(-.15, -.28, 1.05)); S.cam.d.dof.aperture_fstop = 2.4
    return pose

@F.shot('S1', S1, S2)
def s1(S):
    """HOOK. Macro: giant fingers close on one tiny dumpling."""
    return shot1(S, True)

@F.shot('S2', S2, S3)
def s2(S):
    """Low angle: the Baron drops it in and swallows."""
    street(S, seed=2.0); g = baron_at(S, 0, 5.5, 1.6); d = dumpling(None, (0, 0, 0), 2.6); S.T.add(d); S.portrait((0, 4.0, 4.6), 1, 130, 300, k=2.0)
    def pose(t, tg):
        up = smooth(t / .4); gulp = t > .40; stands(g, t, -.14 * (1 - smooth((t - .5) / .3))); g.arm('R', 1.5 * (1 - smooth((t - .7) / .4)), .15, .9, 1.9)
        g.face.set(lid=.9 if gulp and t < 1.0 else .05, brow=.6, angry=.4, mouth=F.lips('L2', tg, 'wide' if t < .42 else 'grim', True))
        d.location = (lerp(-.8, 0, up), 3.9, lerp(6.6, 4.35, up)); d.scale = (2.6 * (1 - smooth((t - .3) / .14)) + .001,) * 3; g.chest.scale = (1 + .06 * ring(t - .5, 3, 5),) * 3
        S.cam.look((.3, lerp(-1.6, -.9, smooth(t / 2.1)), 1.6), (0, 5.2, 4.6), 36, focus=(0, 4.2, 4.6), roll=.05, t=tg); S.cam.d.dof.aperture_fstop = 2.8
    return pose

@F.shot('S3', S3, S4)
def s3(S):
    """Close on Auntie Miso. One slow blink."""
    street(S); stall(S, 0, 0); m = cast.miso().track(S.T); m.at(0, .1, .62); S.portrait((0, .1, 1.62), -1, 90, 260, k=.8)
    def pose(t, tg):
        m.stand(t, .5); m.neck.rotation_euler = (-.10 * smooth(t / .6), .06, 0); m.arm('R', .5, .1, .3, .9); m.arm('L', .5, .1, .3, .9)
        m.face.set(lid=max(.3, blink(t, [.45], .55)), look=(0, .35), brow=.3, mouth=F.lips('L3', tg, 'rest'))
        S.cam.look((.1, lerp(-2.6, -2.25, smooth(t / 2.8)), 1.66), (0, .1, 1.60), 55, focus=(0, -.3, 1.6)); S.cam.d.dof.aperture_fstop = 1.8
    return pose

@F.shot('S4', S4, S5)
def s4(S):
    """Close on Tobi, leaning in to help the man out."""
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(0, 0, 0); S.portrait((0, 0, 2.05), 1, 150, 320)
    def pose(t, tg):
        a.stand(t, .7); a.pockets(); k = smooth((t - .2) / .4); a.neck.rotation_euler = (.06 * k, -.08 * k, -.05); a.face.set(lid=.5, look=(.5, .45), brow=.7 * k, mouth=F.lips('L4', tg, 'rest')); a.cat.pose(tg)
        S.cam.look((-.45, -3.2 + .25 * smooth(t / 2.1), 2.0), (0, 0, 2.18), 50, focus=(0, -.3, 2.05)); S.cam.d.dof.aperture_fstop = 1.6
    return pose

@F.shot('S5', S5, S6)
def s5(S):
    """Low and wide: the Baron laughs so hard his hat jumps."""
    street(S); stall(S, 0, 1.2); m = cast.miso().track(S.T); m.at(0, 1.7, .6); g = baron_at(S, .1, 6.5, 1.7); S.portrait((0, 5, 4.4), -1, 130, 300, k=2.0); S.w.lamp((-8, 0, 8), (0, 7, 4), '#ff9ad0', 2600, 5)
    def pose(t, tg):
        lau = smooth(t / .25); b = math.sin(t * 17); stands(g, t, -.22 * lau + .05 * b * lau); g.arm('R', .2, .9, .4, 1.6); g.arm('L', .2, .9, .4, 1.6); g.face.set(lid=.9, brow=.6, mouth=F.lips('L5', tg, 'open', True)); g.hat.location = (0, .02, .965 + .10 * abs(math.sin(t * 8.5)) * lau)
        m.stand(t, .4); m.face.set(lid=.35, look=(0, .7), mouth='rest'); m.neck.rotation_euler = (-.2, 0, 0)
        S.cam.look((-.5 + .3 * t, -4.2, 1.1), (0, 5.0, 3.6), 28, focus=(0, 5, 4.2), shake=.03, t=tg); S.cam.d.dof.aperture_fstop = 4
    return pose

@F.shot('S6', S6, S7)
def s6(S):
    """Silence. Nella lowers her goggles, very slowly."""
    street(S); n = cast.nella().track(S.T); n.at(0, 0, 0); S.portrait((0, 0, 1.45), -1, 140, 340)
    goggles = [o for o in n.head.children if o.name.startswith('gog')]; homes = [tuple(o.location) for o in goggles]; S.T.add(*goggles)
    def pose(t, tg):
        k = smooth((t - .4) / 1.3); n.stand(0, 0); n.arm('R', 1.35 - .35 * k, .25, .75, 1.95); n.arm('L', 1.35 - .35 * k, .25, .75, 1.95)
        for o, h in zip(goggles, homes): o.location = (h[0], h[1] - .02 * k, h[2] - .185 * k); o.rotation_euler = (math.pi / 2 - .15 + .15 * k, 0, 0)
        n.face.set(lid=0, look=(0, .15), brow=1.0 * k, mouth=F.lips('L6', tg, 'uhoh'))
        S.cam.look((.0, lerp(-2.9, -2.3, smooth(t / 3.5)), 1.45), (0, 0, 1.45), 55, focus=(0, -.35, 1.45)); S.cam.d.dof.aperture_fstop = 1.8
    return pose

@F.shot('S7', S7, S8)
def s7(S):
    """Macro: one slipper comes off. One soft pat in her palm."""
    street(S); m = cast.miso().track(S.T); m.at(0, 0, 0); sl = slipper_obj(); S.T.add(sl); S.T.vis(*m.slipper.children); S.T.vis(*sl.children)
    ha = empty('palm'); cast.hand(ha, mat('m_skin', '#f2c9a4', rough=.5), 1.5, thumb=1); S.T.add(ha); S.T.vis(*ha.children_recursive)
    S.portrait((0, -.2, .4), 1, 90, 200, k=.6); S.w.lamp((-1, -1.5, 1.5), (0, -.3, .5), '#fff0d8', 40, .8)
    def pose(t, tg):
        macro = t > 1.45; up = smooth((t - .25) / .7); m.stand(t, .4); m.leg('R', .9 * up * (1 - smooth((t - 1.1) / .3)), 1.2 * up * (1 - smooth((t - 1.1) / .3))); m.face.set(lid=.4, look=(0, -.5), mouth='rest')
        got = t > 1.05
        for o in m.slipper.children: o.hide_render = got
        for o in sl.children: o.hide_render = not got
        for o in ha.children_recursive: o.hide_render = not macro
        if not macro:
            sl.location = (-.45, -.30, .55); sl.rotation_euler = (1.1, 0, .3); S.cam.look((-.8, -2.1, .75), (-.1, -.1, .38), 55, focus=(-.2, -.2, .3))
        else:
            q = (t - 1.45); pat = PAT / 24 - S7 / 24; h = clamp((q - (pat - 1.45)) / -.45) if t < pat else 0; h = smooth((pat - t) / .5) if t < pat else .12 * max(0, ring(t - pat, 3, 7))
            ha.location = (0, -1.0, 1.25); ha.rotation_euler = (-1.5, 0, 0); sl.location = (0, -1.02, 1.30 + .34 * h); sl.rotation_euler = (.25 * h, 0, 1.45)
            S.cam.look((.15, -2.35 + .1 * q, 1.75), (0, -1.0, 1.32), 70, focus=(0, -1.02, 1.3))
        S.cam.d.dof.aperture_fstop = 2
    return pose

def shield():
    st = mat('steel', '#c8d4e4', rough=.25, metal=1); br = mat('b_brass', '#d59a3a', rough=.26, metal=1)
    o = [puff('sh', (.86, .14, 1.05), st, None, (0, 0, .72), sq=.55, sqz=.7, taper=1.15, n=24), torus('boss', .14, .05, br, None, (0, -.09, .75), (math.pi / 2, 0, 0)), ball('knob', .08, br, None, (0, -.09, .75))]
    return join(o, 'shield')

@F.shot('S8', S8, S9)
def s8(S):
    """A wall of tax men and shields slams up. She has not thrown yet."""
    street(S); g = baron_at(S, 0, 9.0, 1.8); sh = shield(); sh.location = (0, 0, -60); m = cast.collector_mesh(); m.location = (0, 0, -60); W = []
    r = random.Random(8)
    for row in range(3):
        for i in range(9):
            x = (i - 4) * .92 + (row % 2) * .4; c = copy_ob(m); s = copy_ob(sh, scale=.72); S.T.add(c, s); W.append((c, s, x, 5.0 - row * .05, row * 1.0, r.random()))
    S.portrait((0, 7, 4.6), 1, 130, 300, k=2.0); S.w.lamp((-7, -1, 7), (0, 5, 2), '#ffe4c4', 2200, 4); S.w.lamp((7, -1, 7), (0, 5, 2), '#ff9ad0', 1800, 4)
    def pose(t, tg):
        for c, s, x, y, z, p in W:
            k = back((t - .1 - abs(x) * .05 - z * .12) / .35, 1.2) if t > .1 + abs(x) * .05 + z * .12 else 0.0
            c.location = (x, y + .2, lerp(-2.2, z + .28, k)); s.location = (x, y - .25, lerp(-2.2, z - .02, k)); s.rotation_euler = (0, .05 * math.sin(tg * 6 + p * 9), 0)
        st_ = smooth((t - .8) / .3); stands(g, t, .18 * st_); g.arm('R', .2, 1.7 * st_, 0, .9); g.arm('L', .2, 1.7 * st_, 0, .9); g.face.set(lid=.1, brow=.8, angry=.5, mouth=F.lips('L7', tg, 'wide', True))
        S.cam.look((0, -5.0 + .5 * smooth(t / 3.5), 2.2), (0, 7, 3.6), 30, focus=(0, 5, 3), shake=.08 * math.exp(-t * 2), t=tg); S.cam.d.dof.aperture_fstop = 4
    return pose

@F.shot('S9', S9, DR)
def s9(S):
    """Macro on her glasses. Slipper in hand."""
    street(S); m = cast.miso().track(S.T); m.at(0, 0, .2); sl = slipper_obj(); S.T.add(sl)
    for o in m.slipper.children: o.hide_render = True
    S.portrait((0, -.2, 1.2), 1, 90, 300, k=.7)
    def pose(t, tg):
        m.stand(t, .3); m.arm('R', .9, .35, .5, 1.6); m.arm('L', .3, .1, .3, .6); m.neck.rotation_euler = (.06, 0, 0); m.face.set(lid=max(.55, blink(t, [2.2])), look=(0, .1), brow=-.4, angry=.5, mouth=F.lips('L8', tg, 'rest'))
        sl.location = (-.55, -.42, 1.04); sl.rotation_euler = (1.25, 0, -.3)
        S.cam.look((.05, lerp(-2.5, -1.9, smooth(t / 2.8)), 1.18), (-.05, 0, 1.18), 58, focus=(0, -.35, 1.2)); S.cam.d.dof.aperture_fstop = 2
    return pose

@F.shot('DR', DR, P1)
def dr(S):
    """THE THROW. One flick, and the slipper goes up through the clouds."""
    street(S); m = cast.miso().track(S.T); m.at(0, 0, 0); sl = slipper_obj(); S.T.add(sl); ring_ = torus('shock', 1.0, .06, glow('shock', '#fff0d0', 4), None, (0, 0, 0), n=64); S.T.add(ring_); S.T.vis(ring_)
    for o in m.slipper.children: o.hide_render = True
    S.portrait((0, 0, .8), 1, 110, 300); th = (THROW - DR) / 24
    def pose(t, tg):
        w = smooth(t / th); f = smooth((t - th) / .12); m.stand(t, .2); m.arm('R', lerp(-.9 * w, 2.6, f), .3, .2, lerp(1.4 * w, .1, f)); m.arm('L', .5 * f, .5, 0, .3); m.chest.rotation_euler = (.2 * f, 0, lerp(-.5 * w, .4, f)); m.face.set(lid=.35, angry=.6, mouth='grim')
        u = max(0, t - th)
        if t < th: sl.location = (-.6, .1 + .3 * w, .75 + .2 * w); sl.scale = (1,) * 3; sl.rotation_euler = (1.0, 0, -.3)
        else: sl.location = (-.45 + .25 * u, -.4 + 7.5 * u, .9 + 4.5 * u + 1.5 * u * u); sl.scale = (3.8,) * 3; sl.rotation_euler = (1.0, u * 2, u * 26)
        ring_.hide_render = not (0 < u < .9); ring_.location = (-.3, .4, 1.1); ring_.rotation_euler = (math.pi / 2 - .4, 0, 0); ring_.scale = (.2 + u * 6,) * 3
        k = smooth((u - .25) / 1.0); S.cam.look((.5, lerp(-3.6, -4.4, k), lerp(.45, .3, k)), (0, lerp(.3, 7, k), lerp(1.0, 7.5, k)), 32, focus=(0, 0, .8) if u < .3 else tuple(sl.location), shake=.12 * math.exp(-u * 3) * (u > 0), t=tg); S.cam.d.dof.aperture_fstop = 4
    return pose

# ------------------------------------------------------------------ round the world, one place per shot
def flyer(S, k):
    sl = slipper_obj(); sl.scale = (k,) * 3; S.T.add(sl); return sl

@F.shot('P1', P1, P2)
def p1(S):
    """It parts the sea."""
    S.w.sky('dusk', seed=4.0); S.w.sun((math.radians(56), 0, math.radians(30)), '#ffd0a0', 2.6)
    water = mat('sea', '#1f6fae', rough=.18, coat=.6); foam = mat('foam', '#e8f6ff', rough=.8, sheen=.6); puff('bed', (60, 90, 1), mat('sand', '#e8c88a', rough=.9, tex='rough', tex_scale=.5), None, (0, 20, -.6), sq=.2, sqz=.2, n=12)
    nx, ny = 30, 80; halves = []
    for sx in (-1, 1):
        g = empty('half'); P = [(sx * (i / nx) * 30, j / ny * 60 - 8, 1.1 * math.exp(-i / 3) + .12 * math.sin(i * .9 + j * .5)) for j in range(ny + 1) for i in range(nx + 1)]
        mesh_ob('water', P, [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)], water, g)
        tube('wall', [(0, j - 8, 1.05) for j in range(0, 62, 3)], [.55] * 21, water, g, m=12); tube('crest', [(sx * .25, j - 8, 1.6 + .15 * math.sin(j)) for j in range(0, 62, 2)], [.17] * 31, foam, g, m=8); S.T.add(g); halves.append((g, sx))
    sl = flyer(S, 7.5); S.portrait((0, 3, 1.5), 1, 150, 300, k=1.5)
    def pose(t, tg):
        y = -3 + 20 * t; sl.location = (.0, y, 1.6); sl.rotation_euler = (0, 0, t * 24)
        k = ease_out((t + .25) / .8)
        for g, sx in halves: g.location = (sx * (.15 + 2.6 * k), 0, 0)
        S.cam.look((1.2 - 1.2 * t, -7.0, 5.0), (0, 8, .5), 30, focus=(0, min(y, 9), 1.5)); S.cam.d.dof.aperture_fstop = 5.6
    return pose

@F.shot('P2', P2, P3)
def p2(S):
    """It shaves the top off a mountain."""
    S.w.sky('dusk', seed=8.0); S.w.sun((math.radians(58), 0, math.radians(35)), '#ffd8b0', 3.0)
    rock = mat('rock', '#7a6aa0', rough=.85, tex='rough', tex_scale=.35, tex_depth=.8); snow = mat('snow', '#dfe8fa', rough=.85, sheen=.5)
    puff('ground', (90, 90, 2), mat('mground', '#5a4a7c', rough=.9, tex='rough', tex_scale=.5), None, (0, 30, -1.1), sq=.2, sqz=.2, n=12)
    lathe('cone', [(3.6, 0), (2.8, 1.2), (1.8, 2.8), (1.05, 3.8), (0, 3.8)], rock, None, (0, 6, 0), n=32)
    for x, y, k in ((-5.5, 14, 1.2), (6, 17, 1.5), (-1, 24, 1.8)): lathe('m2', [(3.2, 0), (1.5, 2.6), (.2, 4.5), (0, 4.6)], rock, None, (x, y, 0), n=24, scale=(k,) * 3)
    top = empty('top', None, (0, 6, 3.8)); lathe('tip', [(1.06, 0), (.75, .55), (.2, 1.15), (0, 1.25)], snow, top, n=32); S.T.add(top)
    sl = flyer(S, 4.8); S.portrait((0, 5, 4.2), -1, 160, 320, k=1.8)
    def pose(t, tg):
        x = -7 + 12 * t; sl.location = (x, 5.2, 3.82); sl.rotation_euler = (.2, 0, t * 26)
        u = max(0, t - .60); top.location = (2.4 * u, 6, 3.8 + .8 * u - .9 * u * u); top.rotation_euler = (0, 1.1 * u, 0)
        S.cam.look((0, -6.0, 3.0), (0, 6, 3.3), 32, focus=(0, 5.5, 3.8), shake=.05 * ring(u, 4, 4), t=tg); S.cam.d.dof.aperture_fstop = 4
    return pose

def penguin():
    k = mat('pg_black', '#20243a', rough=.45, coat=.3); w = mat('pg_white', '#f7f3ea', rough=.7, sheen=.4); o_ = mat('pg_orange', '#f2943a', rough=.5); p = mat('pupil', '#08060a')
    o = [puff('b', (.62, .50, .92), k, None, (0, 0, .52), sq=.85, sqz=.8, taper=1.18, n=16), puff('belly', (.46, .20, .66), w, None, (0, -.20, .44), sq=.9, n=14), puff('beak', (.13, .20, .08), o_, None, (0, -.30, .74), sq=1, n=10)]
    for x in (-1, 1): o += [ball('ew', .065, w, None, (x * .11, -.22, .84), n=10), ball('ep', .030, p, None, (x * .11, -.275, .84), n=8), puff('wing', (.11, .22, .50), k, None, (x * .36, 0, .52), rot=(0, -x * .5, 0), sq=.9, n=10), puff('foot', (.20, .30, .09), o_, None, (x * .14, -.14, .05), sq=.7, n=10)]
    return join(o, 'penguin')

@F.shot('P3', P3, P4)
def p3(S):
    """It scatters the penguins like skittles."""
    S.w.sky('dusk', seed=6.0); S.w.sun((math.radians(50), 0, math.radians(-30)), '#ffe0c0', 3.0)
    puff('snow', (120, 200, 2), mat('snow', '#dfe8fa', rough=.85, sheen=.5, tex='rough', tex_scale=.4, tex_depth=.4), None, (0, 60, -1), sq=.2, sqz=.2, n=12)
    pg = penguin(); pg.location = (0, 0, -60); r = random.Random(12); L = []
    for j in range(9):
        for i in range(11):
            o = copy_ob(pg, scale=r.uniform(.85, 1.1)); h = ((i - 5) * .8 + r.uniform(-.2, .2), j * .9 + r.uniform(-.2, .2), 0); o.location = h; S.T.add(o); L.append((o, h, r.random(), r.random()))
    sl = flyer(S, 5.5); S.portrait((0, 2, 1.0), 1, 150, 300, k=1.4)
    def pose(t, tg):
        y = -4 + 11 * t; sl.location = (.0, y, .8); sl.rotation_euler = (0, 0, t * 26)
        for o, h, p, q in L:
            u = max(0, t - (h[1] + 4) / 11 - abs(h[0]) * .05); sx = 1 if h[0] >= 0 else -1
            o.location = (h[0] + sx * (3 + 3 * p) * u, h[1] + 2 * q * u, max(0, (6 + 4 * q) * u - 7 * u * u)); o.rotation_euler = (7 * u * (p - .5), sx * 9 * u * q, 0)
        S.cam.look((0, -6.5, 3.6), (0, 3.5, .8), 30, focus=(0, min(max(y, 0), 5), .8)); S.cam.d.dof.aperture_fstop = 4
    return pose

def moonface(S, loc, r):
    g = empty('moonroot', None, loc); m = world.moon(r, 5); m.parent = g; S.T.add(g)
    h = empty('moonhead', g, scale=r); sk = mat('moonskin', '#c9c0d6', rough=.9, emit=.10, emit_color='#b8b0ff')
    fc = Face(h, 1.075, sk, eye_z=.20, gap=.34, eye=(.17, .10, .18), iris='#5a6ac0', brow='#4a4270', brow_w=.17, brow_t=.035, brow_h=.27, mouth_z=-.28, mouth=2.6, lipline='#4a3a68'); fc.track(S.T)
    return g, fc

@F.shot('P4', P4, SM)
def p4(S):
    """It loops the moon."""
    S.w.sky('space', clouds=0); S.w.sun((math.radians(55), 0, math.radians(35)), '#fff0dc', 3.4); mg, mf = moonface(S, (0, 0, 0), 2.0); sl = flyer(S, 3.8); S.w.lamp((-7, -3, 4), (0, 0, 0), '#ff8ad8', 700, 3)
    trail = [ball('tr', .10, glow('trail', '#ff9ac0', 3), None, (0, 0, -60), n=8) for _ in range(16)]; S.T.add(*trail)
    def orbit(t):
        a = -2.2 + t * 5.2; return (2.35 * math.cos(a), 2.6 * math.sin(a), 1.2 * math.cos(a) * .6)
    def pose(t, tg):
        p = orbit(t); sl.location = p; sl.rotation_euler = (0, 0, t * 22)
        for i, b in enumerate(trail): q = t - .035 * (i + 1); b.location = orbit(q) if q > 0 else (0, 0, -60); b.scale = (1 - i / 17,) * 3
        mg.rotation_euler = (0, 0, .25 * math.sin(math.atan2(p[0], -p[1]))); mf.set(lid=0, look=(clamp(p[0] / 3, -1, 1), clamp(p[2], -1, 1)), brow=.8, mouth='o')
        S.cam.look((0, -10.5, .5), (0, 0, 0), 36, focus=(0, -2, 0)); S.cam.d.dof.aperture_fstop = 5.6
    return pose

# ------------------------------------------------------------------ it comes home
@F.shot('SM', SM, HIT)
def sm(S):
    """Smug. Tobi points behind him, without looking."""
    street(S); g = baron_at(S, .9, 5.5, 1.45); a = cast.tobi().track(S.T); a.cat.track(S.T); a.at(-.85, .2, 0, .5); S.portrait((.6, 4, 4.0), 1, 130, 300, k=2.0); S.portrait((-.85, .2, 1.8), -1, 80, 220)
    def pose(t, tg):
        pt = back((t - 2.5) / .35, 1.2) if t > 2.5 else 0.0; turn = smooth((t - 3.6) / .5)
        stands(g, t, .10); g.arm('R', .2, .75, .9, 1.7); g.arm('L', .2, .75, .9, 1.7); g.neck.rotation_euler = (-.10 + .2 * smooth((t - 2.8) / .4), .12 * math.sin(t * 2), -.5 * turn); g.face.set(lid=.55 if t < 3.3 else 0, brow=.5 if t < 3.0 else 1, mouth=F.lips('L9', tg, 'smile' if t < 3.0 else 'o', True))
        a.stand(t, .6); a.pockets(); a.arm('L', 2.0 * pt, .25, 0, .15); a.face.set(lid=.55, look=(.6, .3), mouth='rest'); a.cat.pose(tg)
        S.cam.look((-.2, lerp(-4.8, -4.3, smooth(t / 4.2)), 1.5), (.1, 2.5, 2.9), 30, focus=(0, 1.5, 2.2)); S.cam.d.dof.aperture_fstop = 3.5
    return pose

@F.shot('HIT', HIT, TA)
def hit(S):
    """Very wide. From behind. The whole street feels it."""
    street(S, seed=3.0); g = baron_at(S, 0, 6.0, 1.3); A = army(S, 3, 7.5, 1.4, 9, 3); sl = flyer(S, 4.0); ring_ = torus('shock', 1.0, .08, glow('shock', '#fff0d0', 4), None, (0, 6, 4), (math.pi / 2, 0, 0), n=64); S.T.add(ring_); S.T.vis(ring_)
    S.portrait((0, 5, 4), 1, 130, 320, k=2.0); bam = (BAM - HIT) / 24
    def pose(t, tg):
        u = max(0, t - bam); stands(g, t, -.1 if t < bam else .5 * smooth(u / .15))
        if t < bam: k = t / bam; sl.location = (lerp(2.5, 0, k), lerp(26, 6.8, k), lerp(9, 4.6, k)); g.face.set(lid=.5, mouth='smile', brow=.4)
        else: sl.location = (-1.2 * u, 6.8 + 2 * u, 4.6 + 2.0 * u - 3.5 * u * u); g.face.set(lid=0, brow=1.0, mouth='shout')
        sl.rotation_euler = (1.4, 0, t * 25 if t < bam else u * 6)
        g.at(0, 6.0 - 3.2 * ease_out(u / .5), max(0, 4.0 * u - 5.0 * u * u), 0); g.chest.rotation_euler = (.6 * smooth(u / .2), 0, 0); g.hat.location = (0, .02 - .2 * u, .965 + 3.0 * u - 2.2 * u * u)
        g.arm('R', 1.9 * smooth(u / .2), .8, 0, .2); g.arm('L', 1.9 * smooth(u / .2), .8, 0, .2)
        ring_.hide_render = not (0 < u < .8); ring_.scale = (.3 + 9 * u,) * 3
        for o in A: f = max(0, u - o['p'] * .2); o.location = (o['h'][0] * (1 + .5 * f), o['h'][1], max(0, 6 * f - 7 * f * f)); o.rotation_euler = (-1.45 * smooth(f * 3), 0, 0)
        S.cam.look((0, -10.0, 4.2), (0, 6, 3.4), 30, focus=(0, 5, 4), shake=.16 * math.exp(-u * 3) * (t > bam), t=tg); S.cam.d.dof.aperture_fstop = 5.6
    return pose

@F.shot('TA', TA, AP)
def ta(S):
    """Tiny aftermath: his hat spins to a stop. The slipper drifts back into her hand."""
    street(S); m = cast.miso().track(S.T); m.at(0, 0, 0); sl = slipper_obj(); S.T.add(sl); br = mat('b_dark', '#17141f', rough=.5, metal=.3)
    for o in m.slipper.children: o.hide_render = True
    hat = empty('lonehat'); lathe('brim', [(0, 0), (.80, 0), (.86, .035), (.84, .08), (.60, .09)], br, hat); lathe('crown', [(.56, .07), (.53, .30), (.55, .70), (.63, .98), (.60, 1.03), (0, 1.03)], br, hat); lathe('band', [(.57, .10), (.575, .14), (.555, .28), (.54, .28)], mat('b_band', '#f2b632', rough=.5), hat); S.T.add(hat)
    S.portrait((0, 0, .9), 1, 110, 300)
    def pose(t, tg):
        m.stand(t, .4); m.arm('R', 1.0, .25, .4, .9); m.arm('L', .2, .1, .3, .5); got = smooth(t / 1.1); m.face.set(lid=max(.4, blink(t, [1.55], .4)), look=(0, -.1), mouth='smile' if t > 1.3 else 'rest')
        sl.location = (lerp(-2.6, -.56, got), -.40, lerp(2.4, .80, got) + .2 * math.sin(got * 3.1)); sl.rotation_euler = (1.0 * got, 0, (1 - got) * 14)
        w = math.exp(-t * 1.6); hat.location = (1.15, -.1, .02 + .10 * w * abs(math.sin(t * 11))); hat.rotation_euler = (.35 * w * math.sin(t * 13), .35 * w * math.cos(t * 13), t * 5 * w); hat.scale = (.7,) * 3
        S.cam.look((.1, -4.4 + .2 * t, 1.2), (.1, 0, .85), 45, focus=(0, -.3, .9)); S.cam.d.dof.aperture_fstop = 3
    return pose

@F.shot('AP', AP, LOOP)
def ap(S):
    """The Baron, very small now, in a flowery apron, folding dumplings for her."""
    street(S); stall(S, 0, 0, '#4a63b8'); g = baron_at(S, -.25, .95, .62); g.root.location = (-.25, .95, .32); m = cast.miso().track(S.T); m.at(1.05, .5, .62)
    pink = mat('apronp', '#f2a9b8', rough=.85, sheen=.4, tex='knit', tex_scale=2); white = mat('awnw', '#fdf0d8', rough=.85)
    ap_ = empty('apron', g.chest, (0, -.92, .80)); puff('cloth', (1.35, .14, 1.25), pink, ap_, sq=.4, sqz=.5)
    for i in range(7): puff('dot', (.17, .05, .17), white, ap_, (((i * 37) % 9 - 4) * .12, -.085, ((i * 53) % 7 - 3) * .15), sq=1, n=10)
    D_ = [dumpling(None, (-.95 + .27 * i, -.22, .97), .95) for i in range(5)]; S.T.add(*D_); new = dumpling(None, (0, 0, 0), 1.1); S.T.add(new)
    S.portrait((-.2, .5, 2.2), 1, 130, 300); S.w.lamp((-1.5, -2, 2.6), (-.2, .3, 1.6), '#ffe8c8', 90, 1.2)
    def pose(t, tg):
        q = math.sin(t * 7); stands(g, t, .22); g.arm('R', .75 + .06 * q, .05, .9, 1.0); g.arm('L', .75 - .06 * q, .05, .9, 1.0); g.hat.scale = (.8,) * 3; g.face.set(lid=max(.45, blink(t, [1.2])), look=(0, -.6), brow=.9, mouth=F.lips('L10', tg, 'grim'))
        m.stand(t, .4); m.face.set(lid=.4, look=(-.7, 0), mouth='smile'); m.neck.rotation_euler = (0, 0, -.35)
        new.location = (-.22, -.12, 1.30 + .02 * q); new.rotation_euler = (0, .2 * q, 0)
        S.cam.look((.2, -4.3 + .35 * smooth(t / 4.2), 2.15), (-.05, .4, 1.75), 42, focus=(-.2, .2, 1.7)); S.cam.d.dof.aperture_fstop = 3
    return pose

@F.shot('LOOP', LOOP, END)
def loop(S):
    """Back to the first picture: a tax man reaches for the last one."""
    return shot1(S, False)

# ------------------------------------------------------------------ sound: the track is the music; these are the effects and silences
@F.sound
def mix(M):
    Z = sound; A = M.add; at = F.at
    M.gate(at(S6), at(S8), 0, fade=.05)                      # silence for the goggles and the slipper
    M.gate(at(THROW) - .35, at(THROW), 0, fade=.02); M.gate(at(BAM) - .5, at(BAM), 0, fade=.02)
    M.gate(at(AP), at(LOOP), .5, fade=.15, lp=1600)
    A(Z.clank(260, .5), .9, .35); A(Z.tick(), at(S1) + 2.0, .7)
    A(Z.whoosh(.3), at(S2), .5); A(Z.plop(), at(S2) + .42, 1.0)
    A(Z.tick(), at(S3) + .45, .8); A(Z.stomp(.5, 2), at(S5) + .3, .5); A(Z.clank(200, .6), at(S5) + .9, .4)
    A(Z.tick(), at(S6) + .4, .6); A(Z.ting(1800, .5), at(S6) + 1.7, .35)
    A(Z.poof(), at(S7) + 1.0, .4); A(Z.stomp(.35, 7), at(PAT), .75); A(Z.tick(), at(PAT), 1.0)
    for i in range(12): A(Z.clank(240 + 30 * (i % 4), .4), at(S8) + .15 + i * .05, .3, (i % 3 - 1) * .7)
    A(Z.stomp(.9, 4), at(S8) + .2, .7, send=.3)
    A(Z.whoosh(.5, True, 200, 4000), at(THROW) - .05, 1.0); A(Z.boom(), at(THROW), .8, send=.4); A(Z.debris(.9, 16), at(THROW), .35)
    for i, f in enumerate((P1, P2, P3, P4)):
        for j, pan in enumerate((-.9, -.3, .3, .9)): A(Z.whoosh(.45), at(f) + j * .30, .42, pan if i % 2 == 0 else -pan)
    A(Z.wind(1.5), at(P1), .3); A(Z.debris(.7, 12), at(P2) + .6, .6); A(Z.poof(), at(P3) + .45, .7); A(Z.celesta('E5'), at(P4) + .7, .5, send=.5)
    A(Z.whoosh(.6, True, 300, 3500), at(BAM) - .6, .7)
    A(Z.stomp(1.0, 5), at(BAM), 1.0, send=.35); A(Z.tick(), at(BAM), 1.0); A(Z.boom(), at(BAM) + .02, .9, send=.45); A(Z.debris(1.4, 24), at(BAM) + .1, .35)
    for i in range(10): A(Z.clank(500 - 20 * i, .15), at(TA) + i * i * .016, .22 * (1 - i / 12), .5)
    A(Z.celesta('C5', 1.4), at(TA) + 1.1, .6, send=.6)
    for i in range(6): A(Z.tick(), at(AP) + .3 + i * .6, .4, -.2)
    A(Z.stomp(.3, 11), at(LOOP), .4); A(Z.tick(), at(LOOP) + 2.0, .7)

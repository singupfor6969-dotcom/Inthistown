"""Places: the sky, the cobbles, crooked houses, the moon, rubble and dust."""
import math, random
from .core import *

CLOUD = {}          # the live cloud controls of the current sky: CLOUD['cover'].default_value, higher = clearer sky

SKIES = {   # horizon, low, mid, top, cloud light, cloud dark, stars, strength
    'dusk':   ('#ffb070', '#f2708a', '#7d4aa8', '#2a2266', '#ffb9a8', '#8a4f9c', .5, 1.0),
    'night':  ('#6a62b8', '#4a459c', '#2a2a70', '#0e1036', '#7f7bd0', '#2e2c6e', 1.0, .9),
    'dawn':   ('#ffe0a0', '#ffb58c', '#8fa8e0', '#4a6cc0', '#fff0dc', '#c09ac8', 0, 1.1),
    'storm':  ('#8aa0a8', '#5a6c80', '#38465e', '#1c2438', '#93a5b5', '#2c3850', 0, .8),
    'space':  ('#141232', '#0c0b24', '#080818', '#05050f', '#241c4c', '#0a0918', 2.0, .6)}

def sky(kind='dusk', clouds=1.0, seed=0.0, sun=None):
    """A painted sky dome made of shader noise. It also lights the scene, so the mood of the light always matches."""
    hz, lo, mi, tp, cl, cd, st, strength = SKIES[kind]
    w = bpy.data.worlds.new('sky'); bpy.context.scene.world = w; w.use_nodes = True
    N, L = w.node_tree.nodes, w.node_tree.links; bg = N.get('Background') or N.new('ShaderNodeBackground')
    def nd(t, **k):
        n = N.new('ShaderNode' + t)
        for a, b in k.items(): setattr(n, a, b)
        return n
    def math_(op, a, b=None, c=None):
        n = nd('Math', operation=op)
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L.new(v, n.inputs[i])
        return n.outputs[0]
    tc = nd('TexCoord'); sp = nd('SeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0]); x, y, z = sp.outputs
    zz = math_('MAXIMUM', z, 0.0)
    r = nd('ValToRGB'); e = r.color_ramp.elements; e[0].position = 0; e[0].color = hexc(hz); e[1].position = .75; e[1].color = hexc(tp)
    a = e.new(.13); a.color = hexc(lo); a = e.new(.36); a.color = hexc(mi); L.new(zz, r.inputs[0]); col = r.outputs[0]
    if st:
        v = nd('TexVoronoi'); v.inputs['Scale'].default_value = 130; L.new(tc.outputs['Generated'], v.inputs['Vector'])
        s = math_('MULTIPLY', math_('LESS_THAN', v.outputs['Distance'], .10), math_('MULTIPLY', zz if kind != 'space' else 1.0, st * 1.6))
        big = nd('SeparateColor'); L.new(v.outputs['Color'], big.inputs[0]); s = math_('MULTIPLY', s, math_('POWER', big.outputs[0], 3.0))
        m = nd('Mix', data_type='RGBA', blend_type='ADD'); L.new(s, m.inputs[0]); L.new(col, m.inputs[6]); m.inputs[7].default_value = (1.6, 1.6, 2, 1); col = m.outputs[2]
    if clouds:
        dv = math_('ADD', z, .16); cx = math_('DIVIDE', x, dv); cy = math_('DIVIDE', y, dv); cb = nd('CombineXYZ'); L.new(cx, cb.inputs[0]); L.new(cy, cb.inputs[1]); cb.inputs[2].default_value = seed
        n1 = nd('TexNoise'); n1.inputs['Scale'].default_value = 1.15; n1.inputs['Detail'].default_value = 7; n1.inputs['Roughness'].default_value = .56; L.new(cb.outputs[0], n1.inputs['Vector'])
        f = n1.outputs[0]; k = nd('MapRange', interpolation_type='SMOOTHSTEP'); L.new(f, k.inputs[0]); k.inputs[1].default_value = .60 - .10 * clouds; k.inputs[2].default_value = .72 - .06 * clouds
        CLOUD['cover'] = k.inputs[1]; CLOUD['edge'] = k.inputs[2]
        sh = nd('MapRange'); L.new(f, sh.inputs[0]); sh.inputs[1].default_value = .50; sh.inputs[2].default_value = .74
        cm = nd('Mix', data_type='RGBA'); L.new(sh.outputs[0], cm.inputs[0]); cm.inputs[6].default_value = hexc(cl); cm.inputs[7].default_value = hexc(cd)
        kk = math_('MULTIPLY', k.outputs[0], math_('MINIMUM', math_('MULTIPLY', zz, 9), .88))
        m = nd('Mix', data_type='RGBA'); L.new(kk, m.inputs[0]); L.new(col, m.inputs[6]); L.new(cm.outputs[2], m.inputs[7]); col = m.outputs[2]
    L.new(col, bg.inputs[0]); bg.inputs[1].default_value = strength
    # only the camera pays for clouds and stars; light bouncing around the scene sees a plain gradient (same mood, much faster)
    r2 = nd('ValToRGB'); q = r2.color_ramp.elements; q[0].position = 0; q[0].color = hexc(hz); q[1].position = .75; q[1].color = hexc(tp); a = q.new(.13); a.color = hexc(lo); a = q.new(.36); a.color = hexc(mi); L.new(z, r2.inputs[0])
    b2 = N.new('ShaderNodeBackground'); b2.inputs[1].default_value = strength; L.new(r2.outputs[0], b2.inputs[0]); lp = nd('LightPath'); mx = nd('MixShader'); out = N.get('World Output') or N.new('ShaderNodeOutputWorld')
    L.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); L.new(b2.outputs[0], mx.inputs[1]); L.new(bg.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
    w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 256
    return w

def sun(rot, color='#ffd0a0', power=4.0, size=.06):
    l = bpy.data.lights.new('sun', 'SUN'); l.color = hexc(color)[:3]; l.energy = power; l.angle = size
    return link(bpy.data.objects.new('sun', l), rot=rot)

def lamp(loc, target, color='#ffffff', power=200, size=2.0, parent=None):
    """A soft box aimed at a point. Use one behind the hero as a rim light in every shot."""
    l = bpy.data.lights.new('lamp', 'AREA'); l.color = hexc(color)[:3]; l.energy = power; l.size = size
    o = link(bpy.data.objects.new('lamp', l), parent, loc)
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o

# ------------------------------------------------------------------ ground
def cobbles(x0, x1, y0, y1, size=.8, seed=2, color='#a08aa6', hole=None):
    """Hand-laid stone slabs in staggered rows. Real geometry, so they catch the low sun."""
    r = random.Random(seed); V, F, M = [], [], []
    mats = [mat('st%d' % i, c, rough=.62, tex='rough', tex_scale=1.1, tex_depth=.55) for i, c in enumerate([color, '#8d7a99', '#b39aa8', '#7c6c8e'])]
    y = y0
    while y < y1:
        d = size * r.uniform(.78, 1.12); x = x0 - r.random() * size
        while x < x1:
            w = size * r.uniform(.8, 1.7); g = .035 * size / .8; h = r.uniform(-.018, .018); cx, cy = x + w / 2, y + d / 2
            if not (hole and hole(cx, cy)):
                b = len(V); bv = .05 * size / .8; tl = (r.uniform(-.02, .02), r.uniform(-.02, .02))
                for ins, z in ((0, -.22), (0, -bv * .8), (bv * .35, -bv * .2), (bv, 0)):
                    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                        px, py = sx * (w / 2 - g - ins), sy * (d / 2 - g - ins); V.append((cx + px, cy + py, z + h + (px * tl[0] + py * tl[1] if z > -.2 else 0)))
                for k in range(3): F += [(b + k * 4 + i, b + k * 4 + (i + 1) % 4, b + k * 4 + 4 + (i + 1) % 4, b + k * 4 + 4 + i) for i in range(4)]
                F.append((b + 12, b + 13, b + 14, b + 15)); M += [r.randrange(4)] * 13
            x += w
        y += d
    o = mesh_ob('cobbles', V, F, mats=mats, fmat=M, smooth_=False)
    box('dirt', (x1 - x0 + 4, y1 - y0 + 4, .1), mat('dirt', '#2b2233', rough=.95), None, ((x0 + x1) / 2, (y0 + y1) / 2, -.16))
    return o

# ------------------------------------------------------------------ houses
def house(w=4.2, d=4.0, h=4.2, seed=0, lit=.75, wall=None, roof=True):
    """A crooked half-timbered house facing -Y (its front). Returns one joined mesh, so copies are free."""
    r = random.Random(seed); o = []
    wallm = mat('w%s' % (wall or seed % 4), wall or ['#e8c8a4', '#c9a0a8', '#a8b0c8', '#dcb68a'][seed % 4], rough=.9, tex='rough', tex_scale=.9, tex_depth=.5); beam = mat('beam', '#43263a', rough=.7, tex='rough', tex_scale=1.2, tex_depth=.6); stone = mat('hstone', '#7a6a86', rough=.8, tex='rough', tex_scale=.8, tex_depth=.7)
    tile = [mat('tile%d%d' % (seed % 3, i), c, rough=.6, tex='rough', tex_scale=1.5) for i, c in enumerate([('#b2483f', '#9a3a3c', '#c65c48'), ('#3f5d8a', '#355079', '#4c6d9c'), ('#7a4a7a', '#69406c', '#8c588a')][seed % 3])]
    win = [glow('win1', '#ffb648', 3.0), glow('win2', '#ffd98a', 3.6), mat('winoff', '#2a2a4a', rough=.1, coat=1)]
    o.append(box('base', (w + .1, d + .1, .7), stone, None, (0, 0, .35), bevel=.06)); o.append(box('wall', (w, d, h), wallm, None, (0, 0, h / 2), bevel=.03)); up = .28
    h2 = h * .62; o.append(box('wall2', (w + 2 * up, d + 2 * up, h - h2), wallm, None, (0, 0, (h + h2) / 2), bevel=.03))
    def bm(a, b, y, t=.2):
        a, b = Vector((a[0], y, a[1])), Vector((b[0], y, b[1])); dl = b - a; o.append(box('bm', (dl.length, .16, t), beam, None, (a + b) / 2, (0, -math.atan2(dl.z, dl.x), 0), bevel=.025))
    yf = -d / 2 - .03; yu = yf - up; W = w / 2
    bm((-W, .75), (W, .75), yf); bm((-W - up, h2), (W + up, h2), yu, .26); bm((-W - up, h - .1), (W + up, h - .1), yu)
    for x in (-W + .1, W - .1): bm((x, .7), (x, h2), yf)
    for x in (-W - up + .1, 0, W + up - .1): bm((x, h2), (x, h), yu)
    s = 1 if seed % 2 else -1; bm((-W - up + .15, h2 + .1), (-.1, h - .15), yu, .13); bm((.1, h - .15), (W + up - .15, h2 + .1), yu, .13)
    def window(x, z, ww, hh, y):
        g = win[2] if r.random() > lit else win[r.randrange(2)]
        o.append(box('gl', (ww, .05, hh), g, None, (x, y - .02, z))); 
        for dx in (-ww / 2, 0, ww / 2): o.append(box('fr', (.07, .13, hh + .12), beam, None, (x + dx, y - .05, z), bevel=.012))
        for dz in (-hh / 2, 0, hh / 2): o.append(box('fr', (ww + .14, .13, .07), beam, None, (x, y - .05, z + dz), bevel=.012))
        o.append(box('sill', (ww + .3, .24, .08), stone, None, (x, y - .10, z - hh / 2 - .08), bevel=.02))
    window(-W * .52, h2 * .58, .95, 1.0, yf); window(-W * .52, (h + h2) / 2, .8, .95, yu - .05); window(W * .52, (h + h2) / 2, .8, .95, yu - .05)
    dx = W * .45; o.append(box('door', (1.0, .12, 1.75), mat('door%d' % (seed % 3), ['#2f7d78', '#a13d48', '#4a5a9c'][seed % 3], rough=.5, tex='rough', tex_scale=2), None, (dx, yf - .02, .95), bevel=.03)); o.append(box('lint', (1.35, .22, .2), beam, None, (dx, yf - .06, 1.93), bevel=.03)); o.append(ball('knob', .06, mat('n_brass', '#e0b050', rough=.25, metal=1), None, (dx + .33, yf - .12, .95), n=8))
    if roof:
        rh = w * .72; ov = .35; hw, hd = W + up + ov, d / 2 + up + ov; sl = math.hypot(hw, rh); ang = math.atan2(rh, hw)
        V = [(-W - up, yu + .03, h), (W + up, yu + .03, h), (0, yu + .03, h + rh * (W + up) / hw), (-W - up, -yu - .03, h), (W + up, -yu - .03, h), (0, -yu - .03, h + rh * (W + up) / hw)]
        o.append(mesh_ob('gable', V, [(0, 1, 2), (4, 3, 5), (0, 2, 5, 3), (1, 4, 5, 2)], wallm, smooth_=False)); window(0, h + rh * .28, .62, .7, yu)
        rows = 7
        for sx in (-1, 1):
            bm((sx * hw, h - ov * rh / hw + .02), (0, h + rh + .05), -hd - .02, .24)
            for i in range(rows):                       # overlapping shingle rows, each a bit crooked
                k = (i + .5) / rows; cx, cz = sx * hw * (1 - k), h - ov * rh / hw * 0 + rh * k - ov * .55 * (1 - k)
                n = 6
                for j in range(n):
                    yy = -hd + (j + .5) * 2 * hd / n; o.append(box('sh', (sl / rows * 1.32, 2 * hd / n * .97, .10), tile[r.randrange(3)], None, (cx + sx * .04, yy, cz + .07 + r.uniform(-.015, .015)), (0, sx * (ang - .10), 0), bevel=.02))
        o.append(box('ridge', (.26, 2 * hd + .1, .2), beam, None, (0, 0, h + rh + .06), bevel=.05)); o.append(box('chim', (.6, .6, 1.7), stone, None, (W * .5, d * .15, h + rh * .75), bevel=.05)); o.append(box('chc', (.76, .76, .16), beam, None, (W * .5, d * .15, h + rh * .75 + .85), bevel=.03))
    return join(o, 'house%d' % seed)

def lamppost():
    ir = mat('lp', '#2a2540', rough=.4, metal=.6); o = [lathe('p', [(.22, 0), (.2, .18), (.09, .28), (.065, 1.2), (.06, 2.9), (.12, 2.95), (.05, 3.05)], ir, None, n=14), box('c', (.36, .36, .06), ir, None, (0, 0, 3.12)), puff('g', (.28, .28, .42), glow('lpg', '#ffca6a', 9), None, (0, 0, 3.36), sq=.4, n=10), lathe('t', [(.27, 3.56), (.18, 3.68), (.03, 3.86), (0, 3.9)], ir, None, n=8)]
    return join(o, 'lamppost')

def street(length=60, half=5.2, y0=-14, seed=5, lit=.75, posts=True, kinds=5, gap=(None,)):
    """Two rows of houses facing each other over a cobbled street. The hero walks down the middle towards -Y."""
    r = random.Random(seed); protos = [house(w=r.uniform(3.8, 4.8), d=4.2, h=r.uniform(3.9, 5.2), seed=i + seed, lit=lit) for i in range(kinds)]; out = []
    for sx in (-1, 1):
        y = y0; i = 0
        while y < y0 + length:
            p = protos[(i * 2 + (sx > 0)) % kinds]; w = p.dimensions.x if p.dimensions.x > 1 else 5
            ob = copy_ob(p, loc=(sx * (half + 2.1 + r.uniform(0, .5)), y + 2.6, 0), rot=(0, 0, -sx * math.pi / 2 + r.uniform(-.05, .05)), scale=r.uniform(.95, 1.1)); out.append(ob); y += 5.5; i += 1
        if posts:
            if sx < 0: lp = lamppost()
            for j in range(int(length / 11)): out.append(copy_ob(lp, loc=(sx * (half - .5), y0 + 4 + j * 11 + (sx > 0) * 5.5, 0)))
    for p in protos: p.location = (0, 0, -60)
    if posts: lp.location = (0, 0, -60)
    return out

# ------------------------------------------------------------------ rubble, dust, moon
def rubble(n, seed=1, size=(.10, .42), kinds=6):
    """Loose blocks for a blast. Move them with fly()."""
    r = random.Random(seed); ms = [mat('st%d' % i, c, rough=.62, tex='rough', tex_scale=1.1, tex_depth=.55) for i, c in enumerate(['#a08aa6', '#8d7a99', '#b39aa8', '#7c6c8e'])] + [mat('beam', '#43263a', rough=.7), mat('tile00', '#b2483f', rough=.6)]
    pr = [box('rub', (r.uniform(.6, 1), r.uniform(.5, 1), r.uniform(.4, .9)), ms[i % len(ms)], None, (0, 0, -60), bevel=.08) for i in range(kinds)]; out = []
    for i in range(n): o = copy_ob(pr[i % kinds], scale=lerp(*size, r.random() ** 2)); o['s'] = i; out.append(o)
    return out

def fly(o, t, src, vel, spin=6.0, g=9.0, floor=None):
    """Throw an object: src and vel are vectors, t is seconds since the hit."""
    if t < 0: o.location = (0, 0, -80); return
    i = o.get('s', 0); p = Vector(src) + Vector(vel) * t + Vector((0, 0, -.5 * g * t * t))
    if floor is not None and p.z < floor: p.z = floor
    o.location = p; o.rotation_euler = (t * spin * math.sin(i * 1.3), t * spin * math.cos(i * 2.1), t * spin * .5)

def dust(n, color='#cdb4c4', seed=3):
    """Cartoon smoke: lumpy little clouds, not balls. Move and scale them yourself; a tiny scale hides one."""
    m = mat('dust' + color, color, rough=1, sheen=.6); r = random.Random(seed); pr = []; out = []
    for v in range(3):
        o = [ball('d', .30, m, None, (0, 0, 0), n=10)] + [ball('d', r.uniform(.13, .23), m, None, Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, .8))).normalized() * r.uniform(.24, .34), n=9) for _ in range(11)]
        j = join(o, 'dust'); j.location = (0, 0, -60); pr.append(j)
    for i in range(n): o = copy_ob(pr[i % 3], scale=.0001, rot=(r.random() * 6, r.random() * 6, 0)); o['s'] = i; out.append(o)
    return out

def moon(r=6.0, seed=2):
    """A cratered moon made of real bumps."""
    rr = random.Random(seed); n = 90; P, F = [], []; cr = [(Vector((rr.gauss(0, 1), rr.gauss(0, 1), rr.gauss(0, 1))).normalized(), rr.uniform(.10, .36)) for _ in range(34)]
    for j in range(n + 1):
        for i in range(2 * n):
            a, b = math.pi * j / n, math.pi * i / n; d = Vector((math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a))); h = 0
            for c, s in cr:
                q = math.acos(clamp(d.dot(c), -1, 1)) / s
                if q < 1.5: h += s * (-.16 * (1 - smooth(q / .85)) if q < .85 else .05 * math.exp(-((q - 1) / .16) ** 2))
            P.append(d * r * (1 + h))
    F = [(j * 2 * n + i, (j + 1) * 2 * n + i, (j + 1) * 2 * n + (i + 1) % (2 * n), j * 2 * n + (i + 1) % (2 * n)) for j in range(n) for i in range(2 * n)]
    return mesh_ob('moon', P, F, mat('moon', '#b9b0c4', rough=.95, tex='rough', tex_scale=.22, tex_depth=.35, emit=.04, emit_color='#b8b0ff'))

def barrel():
    wd = mat('barrel', '#8a5230', rough=.6, tex='rough', tex_scale=1.6, tex_depth=.7); ir = mat('lp', '#2a2540', rough=.4, metal=.6)
    o = [lathe('b', [(0, 0), (.42, 0), (.50, .25), (.53, .52), (.50, .80), (.42, 1.04), (.37, 1.04), (.36, .95), (0, .95)], wd, None, n=28)] + [lathe('h', [(r, z), (r + .025, z), (r + .025, z + .07), (r, z + .07)], ir, None, n=28) for r, z in ((.455, .14), (.525, .40), (.525, .60), (.46, .88))]
    return join(o, 'barrel')

def letter_z(m):
    """A soft little Z for a sleeping cat."""
    o = [box('z', (.5, .14, .13), m, None, (0, 0, .24), bevel=.04), box('z', (.5, .14, .13), m, None, (0, 0, -.24), bevel=.04), box('z', (.62, .13, .13), m, None, (0, 0, 0), (0, -.78, 0), bevel=.04)]
    return join(o, 'z')

def cracks(n=9, size=1.0, m=None, seed=6, w=.03):
    """A flat star of cracks in the XY plane. Scale it from 0 on the hit frame. Give it a glow material for energy."""
    r = random.Random(seed); m = m or mat('crack', '#0c0814', rough=1); o = []
    for i in range(n):
        a = TAU * i / n + r.uniform(-.2, .2); p = Vector((0, 0, 0)); P = [p.copy()]; L = size * r.uniform(.6, 1.1)
        for k in range(4): a += r.uniform(-.45, .45); p = p + Vector((math.cos(a), math.sin(a), 0)) * L / 4; P.append(p.copy())
        o.append(tube('c', P, [w, w * .8, w * .6, w * .35, w * .05], m, m=6, res=3, flat=.6))
    return join(o, 'cracks')

def bowler():
    """One lost hat."""
    k = mat('k_hat', '#1d1a2a', rough=.45, coat=.3); return join([lathe('brim', [(0, 0), (.36, .0), (.385, .02), (.36, .05), (.25, .05)], k, n=28), puff('cr', (.50, .50, .40), k, None, (0, 0, .09), sq=1, sqz=.75, n=18), lathe('bd', [(.252, .05), (.258, .06), (.256, .11), (.25, .12)], mat('k_tie', '#e0523d', rough=.6), n=28)], 'bowler')

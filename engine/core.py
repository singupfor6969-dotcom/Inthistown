"""Shapes, materials and the bake loop. Everything on screen is made here from numbers: no downloaded models."""
import math, os, random
import bpy
import numpy as np
from mathutils import Vector, Matrix, Euler

TAU = math.tau

# ------------------------------------------------------------------ timing helpers
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def lerp(a, b, k): return a + (b - a) * k
def span(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= a)
def smooth(k): k = clamp(k); return k * k * (3 - 2 * k)
def ease_out(k, p=3): return 1 - (1 - clamp(k)) ** p
def ease_in(k, p=3): return clamp(k) ** p
def ease_io(k, p=3):
    k = clamp(k); return 0.5 * (2 * k) ** p if k < .5 else 1 - 0.5 * (2 - 2 * k) ** p
def back(k, s=1.7): k = clamp(k) - 1; return k * k * ((s + 1) * k + s) + 1
def spring(t, freq=3.0, damp=6.0):
    """0 -> 1 with an overshoot that dies away. t in seconds since the move began."""
    return 0.0 if t <= 0 else 1 - math.exp(-damp * t) * math.cos(TAU * freq * t)
def ring(t, freq=5.0, damp=7.0):
    """A hit that rings out: 0, up, back through 0, settled. Use for shakes and follow-through."""
    return 0.0 if t <= 0 else math.exp(-damp * t) * math.sin(TAU * freq * t)
def noise1(t, seed=0):
    return (math.sin(t * 1.7 + seed * 3.1) + math.sin(t * 2.9 + seed * 7.7) * .6 + math.sin(t * 5.3 + seed * 1.3) * .3) / 1.9

# ------------------------------------------------------------------ scene
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear()
    return bpy.context.scene

def link(ob, parent=None, loc=None, rot=None, scale=None):
    bpy.context.scene.collection.objects.link(ob)
    if parent is not None: ob.parent = parent
    if loc is not None: ob.location = loc
    if rot is not None: ob.rotation_euler = rot
    if scale is not None: ob.scale = (scale,) * 3 if isinstance(scale, (int, float)) else scale
    return ob

def empty(name, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=None):
    ob = bpy.data.objects.new(name, None)
    return link(ob, parent, loc, rot, scale)

def mesh_ob(name, verts, faces, mat=None, parent=None, loc=None, rot=None, scale=None, smooth_=True, mats=None, fmat=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(map(float, v)) for v in verts], [], [tuple(int(i) for i in f) for f in faces])
    if mats:
        for m in mats: me.materials.append(m)
        me.polygons.foreach_set("material_index", np.asarray(fmat, dtype=np.int32))
    elif mat: me.materials.append(mat)
    if smooth_: me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), dtype=bool))
    me.update()
    return link(bpy.data.objects.new(name, me), parent, loc, rot, scale)

def copy_ob(src, parent=None, loc=None, rot=None, scale=None):
    """A linked copy: same mesh in memory, so 300 soldiers cost the same as one."""
    ob = bpy.data.objects.new(src.name + "_i", src.data)
    return link(ob, parent, loc, rot, scale)

def join(obs, name):
    """Bake a group of objects (with their transforms) into one mesh."""
    bpy.context.view_layer.update()
    verts, faces, mats, fmat, sm = [], [], [], [], []
    for ob in obs:
        if ob.type != 'MESH': continue
        mw, base = ob.matrix_world, len(verts)
        verts += [tuple(mw @ v.co) for v in ob.data.vertices]
        idx = []
        for m in ob.data.materials:
            if m not in mats: mats.append(m)
            idx.append(mats.index(m))
        for p in ob.data.polygons:
            faces.append([base + i for i in p.vertices]); fmat.append(idx[p.material_index] if idx else 0); sm.append(p.use_smooth)
    for ob in obs: bpy.data.objects.remove(ob, do_unlink=True)
    out = mesh_ob(name, verts, faces, mats=mats, fmat=fmat, smooth_=False)
    out.data.polygons.foreach_set("use_smooth", np.array(sm, dtype=bool))
    return out

# ------------------------------------------------------------------ shapes
def _spow(v, e): return np.sign(v) * np.abs(v) ** e

def puff(name, size, mat, parent=None, loc=None, rot=None, sq=.35, sqz=None, taper=1.0, top=None, n=28, bend=0.0, scale=None):
    """The basic toy shape: a box with soft, inflated corners (a superellipsoid).
    size = full x,y,z. sq = roundness seen from above (1 = ball, .2 = nearly a box). sqz = the same from the side.
    taper = width of the bottom compared with the top. bend pushes the middle forward."""
    sqz = sq if sqz is None else sqz
    nu, nv = n * 2, n
    u = np.linspace(-math.pi, math.pi, nu, endpoint=False)
    v = np.linspace(-math.pi / 2, math.pi / 2, nv + 1)[1:-1]
    U, V = np.meshgrid(u, v)
    x = _spow(np.cos(V), sqz) * _spow(np.cos(U), sq)
    y = _spow(np.cos(V), sqz) * _spow(np.sin(U), sq)
    z = _spow(np.sin(V), sqz)
    k = lerp(taper, 1.0, (z + 1) / 2)
    x, y = x * k, y * k
    y = y - bend * (1 - z ** 2)
    P = np.stack([x * size[0] / 2, y * size[1] / 2, z * size[2] / 2], -1).reshape(-1, 3).tolist()
    rows = nv - 1
    F = [(r * nu + c, r * nu + (c + 1) % nu, (r + 1) * nu + (c + 1) % nu, (r + 1) * nu + c) for r in range(rows - 1) for c in range(nu)]
    P += [(0, -bend * 0, -size[2] / 2), (0, 0, size[2] / 2)]
    b, tp = len(P) - 2, len(P) - 1
    F += [(b, (c + 1) % nu, c) for c in range(nu)] + [(tp, (rows - 1) * nu + c, (rows - 1) * nu + (c + 1) % nu) for c in range(nu)]
    return mesh_ob(name, P, F, mat, parent, loc, rot, scale)

def ball(name, r, mat, parent=None, loc=None, rot=None, scale=None, n=20):
    return puff(name, (2 * r,) * 3, mat, parent, loc, rot, sq=1, n=n, scale=scale)

def box(name, size, mat, parent=None, loc=None, rot=None, bevel=.0, taper=1.0, scale=None):
    """A hard box with a small real bevel, for houses, metal and stone."""
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        k = taper if v.co.z > 0 else 1
        v.co = Vector((v.co.x * size[0] * k, v.co.y * size[1] * k, v.co.z * size[2]))
    if bevel: bmesh.ops.bevel(bm, geom=bm.edges[:] , offset=bevel, segments=2, affect='EDGES', profile=.6)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if mat: me.materials.append(mat)
    return link(bpy.data.objects.new(name, me), parent, loc, rot, scale)

def lathe(name, profile, mat, parent=None, loc=None, rot=None, n=40, scale=None, smooth_=True):
    """Spin a list of (radius, height) points round Z. Pots, hats, wheels, bells, cannons."""
    P, F = [], []
    for r, z in profile: P += [(r * math.cos(TAU * i / n), r * math.sin(TAU * i / n), z) for i in range(n)]
    for j in range(len(profile) - 1):
        F += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    return mesh_ob(name, P, F, mat, parent, loc, rot, scale, smooth_)

def torus(name, R, r, mat, parent=None, loc=None, rot=None, n=48, m=12, arc=TAU, scale=None):
    closed = arc >= TAU - 1e-6; nn = n if closed else n + 1
    P = [((R + r * math.cos(TAU * j / m)) * math.cos(arc * i / n), (R + r * math.cos(TAU * j / m)) * math.sin(arc * i / n), r * math.sin(TAU * j / m)) for i in range(nn) for j in range(m)]
    F = [(i * m + j, ((i + 1) % nn) * m + j, ((i + 1) % nn) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n) for j in range(m)]
    return mesh_ob(name, P, F, mat, parent, loc, rot, scale)

def tube(name, pts, radii, mat, parent=None, loc=None, rot=None, m=10, flat=1.0, res=14, up=(0, 0, 1), scale=None):
    """A sweep along a smooth path through pts; radii are blended along it. flat < 1 squashes it (hair, tails, cloth)."""
    pts = [Vector(p) for p in pts]; n = len(pts); path, rad = [], []
    for i in range(n - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
        for k in range(res):
            s = k / res
            path.append(0.5 * ((2 * p1) + (p2 - p0) * s + (2 * p0 - 5 * p1 + 4 * p2 - p3) * s * s + (3 * p1 - p0 - 3 * p2 + p3) * s ** 3))
            rad.append(lerp(radii[i], radii[i + 1], smooth(s)))
    path.append(pts[-1]); rad.append(radii[-1])
    P, up = [], Vector(up)
    for i, p in enumerate(path):
        d = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        a = d.cross(up); a = a.normalized() if a.length > 1e-4 else Vector((1, 0, 0)); b = a.cross(d).normalized()
        P += [tuple(p + a * math.cos(TAU * j / m) * rad[i] + b * math.sin(TAU * j / m) * rad[i] * flat) for j in range(m)]
    F = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(len(path) - 1) for j in range(m)]
    F += [tuple(range(m - 1, -1, -1)), tuple((len(path) - 1) * m + j for j in range(m))]
    return mesh_ob(name, P, F, mat, parent, loc, rot, scale)

def plate(name, outline, thick, mat, parent=None, loc=None, rot=None, scale=None, dome=0.0):
    """A flat shape in the XZ plane, facing -Y (towards the lens). For mouths, eyebrows, badges."""
    n = len(outline); cx = sum(p[0] for p in outline) / n; cz = sum(p[1] for p in outline) / n
    P = [(x, 0, z) for x, z in outline] + [(x, -thick, z) for x, z in outline] + [(cx, -thick - dome, cz)]
    F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [(n + i, n + (i + 1) % n, 2 * n) for i in range(n)]
    return mesh_ob(name, P, F, mat, parent, loc, rot, scale, smooth_=False)

# ------------------------------------------------------------------ materials
MATS = {}
def hexc(h, a=1.0):
    if not isinstance(h, str): return (*h[:3], a)
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return (*[x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c], a)

_img = {}
def _height_image(kind, px=512):
    """Tiling bump maps drawn with numpy: knit stitches, brushed metal, plaster."""
    key = kind
    if key in _img and _img[key] in bpy.data.images: return bpy.data.images[_img[key]]
    y, x = np.mgrid[0:px, 0:px] / px
    if kind == 'knit':                       # rows of V-shaped stitches
        cols, rows = 8, 10
        cx = (x * cols) % 1; side = np.abs(cx - .5) * 2
        ph = (y * rows + side * .95) % 1
        strand = np.sin(np.pi * ph) ** .6
        groove = np.clip(np.minimum(side, 1 - side) * 5, 0, 1) ** .6
        fib = np.sin((x * 6 + y * 1.0) * TAU * 30) * .05
        h = strand * groove + fib
    elif kind == 'rib':
        h = np.abs(np.sin(x * TAU * 6)) ** .7 + np.sin(y * TAU * 40) * .08
    elif kind == 'rough':
        rng = np.random.default_rng(3); h = np.zeros((px, px))
        for o in (4, 8, 16, 32, 64):
            g = rng.random((o, o)); g = np.pad(g, ((0, 1), (0, 1)), 'wrap')
            gx, gy = x * o, y * o; ix, iy = gx.astype(int), gy.astype(int); fx, fy = gx - ix, gy - iy
            fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
            h += ((g[iy, ix] * (1 - fx) + g[iy, ix + 1] * fx) * (1 - fy) + (g[iy + 1, ix] * (1 - fx) + g[iy + 1, ix + 1] * fx) * fy) / o ** .6
    h = (h - h.min()) / (h.max() - h.min())
    im = bpy.data.images.new('h_' + kind, px, px, float_buffer=False, is_data=True)
    buf = np.ones((px, px, 4), np.float32); buf[..., :3] = h[..., None]
    im.pixels.foreach_set(buf.ravel()); im.pack(); _img[key] = im.name
    return im

def mat(name, color='#ffffff', rough=.45, metal=0.0, coat=0.0, sss=0.0, sheen=0.0, emit=0.0, emit_color=None,
        tex=None, tex_scale=2.0, tex_depth=.6, vary=0.0, alpha=1.0, grime=0.0):
    """One named material. tex = 'knit' | 'rib' | 'rough' adds real surface relief, projected from all sides."""
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N, L = nt.nodes, nt.links
    b = N.get('Principled BSDF') or N.new('ShaderNodeBsdfPrincipled')
    I = b.inputs; col = hexc(color)
    I['Base Color'].default_value = col; I['Roughness'].default_value = rough; I['Metallic'].default_value = metal
    I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .15
    I['Sheen Weight'].default_value = sheen
    if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (.12, .05, .03); I['Subsurface Scale'].default_value = .3
    if emit: m.cycles.emission_sampling = 'NONE'; I['Emission Color'].default_value = hexc(emit_color or color); I['Emission Strength'].default_value = emit
    if alpha < 1: I['Alpha'].default_value = alpha
    if tex:
        tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); im = N.new('ShaderNodeTexImage'); bp = N.new('ShaderNodeBump')
        mp.inputs['Scale'].default_value = (tex_scale,) * 3
        im.image = _height_image(tex); im.projection = 'BOX'; im.projection_blend = .25
        bp.inputs['Strength'].default_value = tex_depth; bp.inputs['Distance'].default_value = .05 / tex_scale
        L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], im.inputs[0]); L.new(im.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], I['Normal'])
        if tex in ('knit', 'rib', 'rough'):      # darker in the grooves: reads as wool even in flat light
            mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; k = .45 if tex != 'rough' else .65
            mx.inputs[6].default_value = (col[0] * k, col[1] * k, col[2] * k, 1); mx.inputs[7].default_value = col
            L.new(im.outputs[0], mx.inputs[0]); L.new(mx.outputs[2], I['Base Color'])
    if vary:
        oi = N.new('ShaderNodeObjectInfo'); hs = N.new('ShaderNodeHueSaturation'); mr = N.new('ShaderNodeMapRange')
        mr.inputs['To Min'].default_value = 1 - vary; mr.inputs['To Max'].default_value = 1 + vary
        L.new(oi.outputs['Random'], mr.inputs[0]); L.new(mr.outputs[0], hs.inputs['Value']); hs.inputs['Color'].default_value = col
        L.new(hs.outputs[0], I['Base Color'])
    MATS[name] = m
    return m

def glow(name, color, strength):
    """Something that shines. It is seen and reflected but does not light the set (use a lamp for that), which keeps renders quick."""
    m = mat(name, color, emit=strength, rough=1); m.cycles.emission_sampling = 'NONE'; return m

# ------------------------------------------------------------------ bake
class Track:
    """Collects everything that moves. pose(t) sets transforms by hand; bake() turns them into keys,
    so Cycles gets true motion blur and any single frame can be rendered alone."""
    def __init__(self): self.obs, self.show, self.vals = [], [], []
    def add(self, *obs):
        for o in obs:
            if o not in self.obs: self.obs.append(o)
        return obs[0] if len(obs) == 1 else obs
    def vis(self, *obs): self.show += [o for o in obs if o not in self.show]; return obs
    def val(self, holder, path, index=-1): self.vals.append((holder, path, index))

    def bake(self, pose, f0, f1, fps):
        frames = np.arange(f0 - 1, f1 + 2, dtype=float); n = len(frames)
        T = {o: np.zeros((n, 10)) for o in self.obs}; H = {o: np.zeros(n) for o in self.show}; V = [np.zeros(n) for _ in self.vals]
        last = {}
        for i, f in enumerate(frames):
            pose(float(f) / fps)
            for o in self.obs:
                q = o.rotation_euler.to_quaternion() if o.rotation_mode != 'QUATERNION' else o.rotation_quaternion.copy()
                if o in last and q.dot(last[o]) < 0: q.negate()
                last[o] = q; T[o][i] = (*o.location, *q, *o.scale)
            for o in self.show: H[o][i] = o.hide_render
            for j, (h, p, ix) in enumerate(self.vals):
                v = getattr(h, p); V[j][i] = v[ix] if ix >= 0 else v
        def put(idb, path, ix, ys, const=False):
            fc = curve(idb, path, ix); fc.keyframe_points.add(n)
            fc.keyframe_points.foreach_set('co', np.stack([frames, ys], 1).ravel())
            fc.keyframe_points.foreach_set('interpolation', np.full(n, 0 if const else 1, dtype=np.int32)); fc.update()
        for o, a in T.items():
            o.rotation_mode = 'QUATERNION'
            for p, k, off in (('location', 3, 0), ('rotation_quaternion', 4, 3), ('scale', 3, 7)):
                for c in range(k):
                    if np.ptp(a[:, off + c]) > 1e-7: put(o, p, c, a[:, off + c])
                    else: getattr(o, p)[c] = a[0, off + c]
        for o, a in H.items():
            if np.ptp(a) > 0: put(o, 'hide_render', -1, a, True)
            else: o.hide_render = bool(a[0])
        for (h, p, ix), a in zip(self.vals, V):
            if np.ptp(a) > 1e-9: put(h.id_data, h.path_from_id(p), ix, a)

def curve(idb, path, ix):
    ad = idb.animation_data or idb.animation_data_create()
    if ad.action is None: ad.action = bpy.data.actions.new(idb.name)
    fn = getattr(ad.action, 'fcurve_ensure_for_datablock', None)
    if fn: return fn(idb, path, index=max(ix, 0))
    return ad.action.fcurves.new(path, index=max(ix, 0))

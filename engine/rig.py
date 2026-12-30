"""Joints, faces and the walk. Every character is built from the same skeleton, so every move works on everybody.
Characters face -Y (towards the lens). Their left hand is at +X. Limbs hang down -Z:
a NEGATIVE x-rotation swings a limb forward, a POSITIVE one swings it back."""
import math
from .core import *

# ------------------------------------------------------------------ small face parts
def cap(name, r, ang, mat_, parent, n=28, rings=8, axis='-Y', sx=1.0, sz=1.0):
    """A slice of a sphere: irises, pupils, eyelids. sx, sz squeeze it into an oval that still hugs the ball (cat pupils)."""
    P, F = [], []
    for j in range(1, rings + 1):
        a = ang * j / rings
        for i in range(n):
            u, v = a * math.cos(TAU * i / n) * sx, a * math.sin(TAU * i / n) * sz; q = math.hypot(u, v) + 1e-9
            x, y, z = r * math.sin(q) * u / q, r * math.sin(q) * v / q, r * math.cos(q)
            P.append({'-Y': (x, -z, y), 'Z': (x, y, z), '-Z': (x, -y, -z)}[axis])
    P.append({'-Y': (0, -r, 0), 'Z': (0, 0, r), '-Z': (0, 0, -r)}[axis]); c = len(P) - 1
    F += [(c, i, (i + 1) % n) for i in range(n)]
    F += [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(rings - 1) for i in range(n)]
    return mesh_ob(name, P, F, mat_, parent)

class Eye:
    """A real eyeball with real lids, so a half-asleep look is a number: lid 0 = wide open, 1 = shut."""
    def __init__(s, parent, loc, size, skin, iris='#6a4a2a', white='#fbf7ef', glow_=0, slit=False, iris_ang=.62, line='#1c1420', lids=True, pupil=.55):
        w, d, h = size
        s.g = empty('eye', parent, loc, scale=(w, d, h)); s.lids = lids
        wm = mat('eyewhite' + white + str(glow_), white, rough=.08, coat=1, emit=glow_ * .6, emit_color=white) if glow_ else mat('eyewhite' + white, white, rough=.12, coat=1)
        ball('eyeball', 1, wm, s.g)
        s.look = empty('look', s.g)
        im = mat('iris' + iris + str(glow_), iris, rough=.15, coat=1, emit=glow_, emit_color=iris)
        s.iris = cap('iris', 1.012, iris_ang, im, s.look)
        s.pupil = cap('pupil', 1.024, iris_ang * pupil, mat('pupil', '#08060a', rough=.05, coat=1), s.look, sx=.34 if slit else 1, sz=1.2 if slit else 1)
        hl = glow('spark', '#ffffff', 2.2)
        s.hl = cap('hl', 1.04, .15, hl, s.look); s.hl.rotation_euler = (-.36, 0, .30)
        cap('hl2', 1.04, .07, hl, s.look).rotation_euler = (.3, 0, -.3)
        if lids:
            s.up = empty('lidU', s.g); s.lo = empty('lidL', s.g)
            cap('lidU', 1.07, math.pi / 2, skin, s.up, axis='Z', n=36); cap('lidL', 1.055, math.pi / 2, skin, s.lo, axis='-Z', n=36)
            torus('lash', 1.06, .085, mat('lash' + line, line, rough=.6), s.up, rot=(0, 0, math.pi), arc=math.pi)
    def track(s, T):
        T.add(s.look)
        if s.lids: T.add(s.up, s.lo)
    def set(s, lid=.0, look=(0, 0), low=0.0):
        s.look.rotation_euler = (-look[1] * .55, 0, look[0] * .55)
        if s.lids:
            s.up.rotation_euler = (-lerp(1.15, -.42, clamp(lid)), 0, 0)
            s.lo.rotation_euler = (-lerp(-1.9, -.42, clamp(max(low, lid ** 3))), 0, 0)

def _mouth_outline(w, up, dn, n=16, corner=0.0):
    top = [(-w + 2 * w * i / n, up * (1 - (2 * i / n - 1) ** 2) + corner * abs(2 * i / n - 1) ** 2) for i in range(n + 1)]
    bot = [(w - 2 * w * i / n, -dn * (1 - (2 * i / n - 1) ** 2) ** .7 + corner * abs(2 * i / n - 1) ** 2) for i in range(1, n)]
    return top + bot

MOUTHS = {  # width, up, down, corner, teeth, tongue
    'small': (.045, .020, .022, 0, 0, 0), 'mid': (.075, .018, .050, .008, 0, 1), 'open': (.085, .030, .085, .006, 1, 1),
    'wide': (.13, .035, .13, .03, 1, 1), 'shout': (.12, .075, .13, -.05, 1, 1), 'o': (.055, .060, .060, 0, 0, 0), 'uhoh': (.10, .045, .02, -.05, 1, 0)}

def make_mouths(parent, loc, size=1.0, line='#3a1a1c', smirk=.012, w=.055, tongue='#e2606c', inside='#2a0c12'):
    """A set of swap-in mouths, like a puppet with spare lips. Pick one per frame by name."""
    out = {}
    lm = mat('mouthline' + line, line, rough=.6); ins = mat('mouthin' + inside, inside, rough=.7); tm = mat('tongue', tongue, rough=.35, coat=.4); wm = mat('teeth', '#fffaf0', rough=.25, coat=.5)
    g = empty('mouth', parent, loc, scale=size)
    out['rest'] = tube('m_rest', [(-w, 0, smirk * .3), (0, -.004, -smirk), (w, 0, smirk * 1.4)], [.006, .0085, .006], lm, g, m=8)
    out['flat'] = tube('m_flat', [(-w, 0, 0), (0, -.004, .001), (w, 0, 0)], [.006, .0085, .006], lm, g, m=8)
    out['smile'] = tube('m_smile', [(-w * 1.3, 0, .022), (0, -.004, -.018), (w * 1.3, 0, .022)], [.006, .010, .006], lm, g, m=8)
    out['grim'] = tube('m_grim', [(-w * 1.2, 0, -.02), (0, -.004, .014), (w * 1.2, 0, -.02)], [.006, .010, .006], lm, g, m=8)
    bpy.context.view_layer.update()
    for k, (mw, up, dn, co, te, to) in MOUTHS.items():
        parts = [plate('in', _mouth_outline(mw, up, dn, corner=co), .006, ins, g), ]
        rim = _mouth_outline(mw, up, dn, corner=co)
        parts.append(tube('rim', [(x, -.004, z) for x, z in rim] + [(rim[0][0], -.004, rim[0][1])], [.0065] * (len(rim) + 1), lm, g, m=6, res=2, up=(0, 1, 0)))
        if to: parts.append(plate('tong', _mouth_outline(mw * .62, dn * .18, dn * .30), .010, tm, g, loc=(0, 0, -dn * .60)))
        if te: parts.append(plate('teeth', _mouth_outline(mw * .82, up * .75, up * .2 + .012, corner=co * .8), .011, wm, g, loc=(0, 0, .004)))
        bpy.context.view_layer.update(); gm = g.matrix_world.copy()
        j = join(parts, 'm_' + k); j.parent = g; j.matrix_parent_inverse = gm.inverted(); out[k] = j
    return g, out

class Face:
    def __init__(s, head, front, skin, eye_z=.02, gap=.155, eye=(.085, .055, .105), iris='#6a4a2a', brow='#222244', brow_w=.075, brow_t=.016,
                 mouth_z=-.155, mouth=1.0, glow_=0, brow_h=.155, lids=True, white='#fbf7ef', iris_ang=.62, lipline='#3a1a1c', slit=False, pupil=.55):
        s.eyes = [Eye(head, (sx * gap, -front + .026 * eye[1] / .055, eye_z), eye, skin, iris, white, glow_, slit, iris_ang, lids=lids, pupil=pupil) for sx in (-1, 1)]
        bm = mat('brow' + brow, brow, rough=.7); s.brows = []; s.bz = eye_z + brow_h; s.by = -front - .012; s.gap = gap
        for sx in (-1, 1):
            b = empty('brow', head, (sx * gap, s.by, s.bz)); s.brows.append(b)
            tube('brow', [(-brow_w, .012, -.006), (0, -.004, .010), (brow_w, .012, -.006)], [brow_t * .6, brow_t, brow_t * .6], bm, b, m=8, up=(0, 1, 0))
        s.mg, s.mouths = make_mouths(head, (0, -front - .002, mouth_z), mouth, line=lipline)
        s.t_blink = -9
    def track(s, T):
        for e in s.eyes: e.track(T)
        T.add(*s.brows); T.add(s.mg); T.vis(*s.mouths.values())
    def set(s, lid=0.0, look=(0, 0), brow=0.0, angry=0.0, mouth='rest', low=0.0, lids=None, brows=None):
        for i, e in enumerate(s.eyes): e.set(lids[i] if lids else lid, look, low)
        for i, b in enumerate(s.brows):
            sx = (-1, 1)[i]; k = brows[i] if brows else brow
            b.location = (sx * (s.gap - .012 * angry), s.by, s.bz + .05 * k - .022 * angry); b.rotation_euler = (0, -sx * .42 * angry, 0)
        for k, o in s.mouths.items(): o.hide_render = (k != mouth)

def blink(t, times, dur=.16):
    """How shut the eyes are at time t, from a list of blink times."""
    return max([0.0] + [1 - abs((t - b) / (dur / 2)) for b in times if abs(t - b) < dur / 2])

# ------------------------------------------------------------------ skeleton
class Toy:
    """hips > chest > neck > head, two arms (shoulder, elbow, wrist), two legs (hip, knee, ankle)."""
    def __init__(s, name, hip=.82, chest=.12, neck=.80, shoulder=(.42, .66), upper=.36, fore=.34, leg_x=.19, thigh=.40, shin=.40, scale=1.0):
        s.name = name; s.hip_z = hip
        s.root = empty(name, scale=scale); s.move = empty(name + '_move', s.root)
        s.hips = empty('hips', s.move, (0, 0, hip)); s.chest = empty('chest', s.hips, (0, 0, chest)); s.neck = empty('neck', s.chest, (0, 0, neck - chest)); s.head = empty('head', s.neck)
        s.sh, s.el, s.wr, s.hp, s.kn, s.an = {}, {}, {}, {}, {}, {}
        for sd, x in (('R', -1), ('L', 1)):
            s.sh[sd] = empty('sh' + sd, s.chest, (x * shoulder[0], 0, shoulder[1] - chest)); s.el[sd] = empty('el' + sd, s.sh[sd], (0, 0, -upper)); s.wr[sd] = empty('wr' + sd, s.el[sd], (0, 0, -fore))
            s.hp[sd] = empty('hp' + sd, s.hips, (x * leg_x, 0, 0)); s.kn[sd] = empty('kn' + sd, s.hp[sd], (0, 0, -thigh)); s.an[sd] = empty('an' + sd, s.kn[sd], (0, 0, -shin))
        s.face = None; s.extra = []
    def joints(s): return [s.root, s.move, s.hips, s.chest, s.neck, s.head, *s.sh.values(), *s.el.values(), *s.wr.values(), *s.hp.values(), *s.kn.values(), *s.an.values()]
    def track(s, T):
        T.add(*s.joints(), *s.extra)
        if s.face: s.face.track(T)
        return s
    def at(s, x=0, y=0, z=0, turn=0.0): s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, turn); return s
    def arm(s, sd, fwd=0.0, out=0.0, twist=0.0, bend=0.0, wrist=0.0):
        """fwd: swing forward. out: lift away from the body. twist: turn the forearm inwards. bend: elbow."""
        x = 1 if sd == 'L' else -1
        s.sh[sd].rotation_euler = Euler((-fwd, -x * out, -x * twist), 'XYZ'); s.el[sd].rotation_euler = (-bend, 0, 0); s.wr[sd].rotation_euler = (-wrist, 0, 0)
    def leg(s, sd, fwd=0.0, bend=0.0, out=0.0, foot=None):
        x = 1 if sd == 'L' else -1
        s.hp[sd].rotation_euler = (-fwd, -x * out, 0); s.kn[sd].rotation_euler = (bend, 0, 0); s.an[sd].rotation_euler = (fwd - bend if foot is None else foot, 0, 0)
    def pockets(s): 
        for sd in 'RL': s.arm(sd, fwd=.16, out=.34, twist=.98, bend=1.12)
    def stand(s, t=0, breathe=1.0, seed=0):
        for sd in 'RL': s.leg(sd, out=.06)
        b = math.sin(t * 2.1 + seed) * breathe
        s.move.location = (0, 0, 0); s.hips.rotation_euler = (0, 0, 0); s.chest.rotation_euler = (.010 * b, 0, 0); s.chest.scale = (1 + .006 * b, 1 + .012 * b, 1 + .006 * b); s.neck.rotation_euler = (-.008 * b, 0, 0)
    def walk(s, t, speed=1.15, stride=.52, bounce=.045, swagger=.05, heavy=0.0):
        """One full cycle = two steps. Phase 0 is the left foot landing, so t can be tuned to the beat."""
        p = t * speed * TAU
        for sd, o in (('L', 0.0), ('R', math.pi)):
            a = p + o; f = math.cos(a) * stride; lift = max(0, -math.sin(a))
            s.leg(sd, fwd=f, bend=.18 + lift * 1.0 - .10 * math.cos(a), foot=None if lift > .15 else f * .72 - .18)
        dip = abs(math.sin(p)) ** (1.0 - .4 * heavy)
        s.move.location = (0, 0, -bounce * 1.5 + bounce * 1.6 * dip)
        s.hips.rotation_euler = (.03, swagger * .7 * math.sin(p), .10 * math.cos(p)); s.chest.rotation_euler = (.01, -swagger * math.sin(p), -.12 * math.cos(p)); s.chest.scale = (1, 1, 1)
        s.neck.rotation_euler = (-.03, swagger * .35 * math.sin(p - .5), .05 * math.cos(p))
        return p

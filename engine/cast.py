"""The town's people. Each builder returns a rig with a face. All designs are original to this repo: keep them, or change
colours and shapes here to make your own. One silhouette nobody else has, three colours, one habit."""
import math, random
from .core import *
from .rig import *

def _limb(name, L, w0, w1, m, parent, sq=.55, sqz=.45, extra=.10):
    return puff(name, (w0, w0, L + extra), m, parent, (0, 0, -L / 2), sq=sq, sqz=sqz, taper=w1 / w0)

def hand(parent, skin, k=1.0, fist=False, thumb=1):
    """A mitten hand with four soft fingers."""
    g = empty('hand', parent, scale=k)
    puff('palm', (.17, .13, .17), skin, g, (0, 0, -.06), sq=.6, sqz=.6)
    for i in range(4):
        x = -.063 + .042 * i
        if fist: puff('f', (.045, .10, .075), skin, g, (x, -.055, -.115), sq=.7, sqz=.7, n=12)
        else: puff('f', (.044, .052, .13), skin, g, (x, -.018, -.165 + abs(i - 1.4) * .012), rot=(-.35, 0, 0), sq=.8, sqz=.6, n=12)
    puff('th', (.052, .055, .12), skin, g, (-.085 * thumb, -.035, -.075), rot=(-.5, .55 * thumb, 0), sq=.8, sqz=.6, n=12)
    return g

def boot(parent, m, sole, k=1.0, lace=None):
    g = empty('boot', parent, scale=k)
    puff('shaft', (.27, .29, .22), m, g, (0, 0, .05), sq=.6, sqz=.4); puff('cuff', (.31, .33, .085), m, g, (0, 0, .135), sq=.6, sqz=.7)
    puff('toe', (.29, .47, .20), m, g, (0, -.10, -.055), sq=.6, sqz=.55); puff('sole', (.31, .50, .065), sole, g, (0, -.10, -.145), sq=.55, sqz=.5)
    if lace:
        for i in range(3): tube('lace', [(-.08, -.165 - i * .05, .065 - i * .025), (0, -.19 - i * .05, .075 - i * .025), (.08, -.165 - i * .05, .065 - i * .025)], [.011] * 3, lace, g, m=6)
    return g

# ------------------------------------------------------------------ TOBI, the hero
def tobi(cat_=True):
    s = Toy('tobi'); C = s.chest
    skin = mat('t_skin', '#e2a477', rough=.42, sss=.12, coat=.12); knit = mat('t_knit', '#ffbe14', rough=.85, sheen=.4, tex='knit', tex_scale=2.1, tex_depth=.95)
    rib = mat('t_rib', '#f0a010', rough=.9, sheen=.3, tex='rib', tex_scale=3.2, tex_depth=.9); pants = mat('t_pants', '#2f3a6b', rough=.85, tex='rough', tex_scale=5, tex_depth=.4, sheen=.2)
    patch = mat('t_patch', '#d5563f', rough=.9, tex='knit', tex_scale=3.5); bootm = mat('t_boot', '#5c3327', rough=.42, tex='rough', tex_scale=3, tex_depth=.35, coat=.25); sole = mat('t_sole', '#e9d9b8', rough=.7)
    hair = mat('t_hair', '#262b5c', rough=.36, coat=.35, tex='rough', tex_scale=1.4, tex_depth=.25); cream = mat('t_cream', '#fff0d2', rough=.8)
    # hoodie
    puff('torso', (.88, .56, .78), knit, C, (0, 0, .33), sq=.55, sqz=.42, taper=1.06, n=40)
    puff('hem', (.90, .59, .14), rib, C, (0, 0, -.045), sq=.55, sqz=.6)
    puff('pocket', (.60, .54, .46), knit, C, (0, -.235, .12), sq=.55, sqz=.42, taper=1.16)
    puff('pockettop', (.48, .45, .05), rib, C, (0, -.238, .345), sq=.55, sqz=.6)
    puff('patch', (.17, .05, .16), patch, C, (.24, -.268, .50), rot=(0, .12, 0), sq=.3, sqz=.3, n=14)
    tube('hood', [(-.13, -.25, .60), (-.30, -.12, .68), (-.27, .17, .75), (0, .31, .76), (.27, .17, .75), (.30, -.12, .68), (.13, -.25, .60)], [.055, .095, .125, .145, .125, .095, .055], knit, C, m=16)
    for x in (-.085, .085):
        tube('string', [(x, -.29, .62), (x * 1.35, -.345, .52), (x * 1.2, -.355, .43)], [.012] * 3, cream, C, m=8); ball('knob', .021, cream, C, (x * 1.2, -.355, .415), n=10)
    puff('neckskin', (.26, .26, .22), skin, C, (0, 0, .70), sq=.8)
    for sd, x in (('R', -1), ('L', 1)):
        puff('shoulder', (.34, .36, .36), knit, s.sh[sd], (-x * .03, 0, -.02), sq=.7, sqz=.7)
        _limb('upper', .36, .29, .30, knit, s.sh[sd]); puff('elbow', (.29, .29, .27), knit, s.el[sd], sq=.8, sqz=.8); _limb('fore', .32, .29, .27, knit, s.el[sd])
        puff('cuff', (.25, .25, .11), rib, s.el[sd], (0, 0, -.31), sq=.75, sqz=.6); hand(s.wr[sd], skin, .95, thumb=x)
        _limb('thigh', .40, .37, .33, pants, s.hp[sd]); puff('knee', (.33, .34, .30), pants, s.kn[sd], sq=.7, sqz=.7); _limb('shin', .34, .33, .32, pants, s.kn[sd])
        boot(s.an[sd], bootm, sole, 1.0, cream).location = (0, 0, .165)
    puff('kneepatch', (.17, .06, .16), patch, s.kn['R'], (0, -.155, .0), rot=(0, -.1, 0), sq=.35, sqz=.35, n=14)
    # head
    H = s.head; puff('skull', (.66, .58, .60), skin, H, (0, 0, .33), sq=.42, sqz=.36, n=44, taper=.95)
    for x in (-1, 1): puff('ear', (.09, .13, .16), skin, H, (x * .345, .02, .31), sq=.8, sqz=.8, n=14)
    fc = empty('facegrp', H, (0, 0, .33)); s.face = Face(fc, .287, skin, eye_z=.0, gap=.145, eye=(.088, .055, .100), iris='#e8892a', brow='#1f2450', brow_h=.140, mouth_z=-.165, iris_ang=.72)
    puff('nose', (.055, .06, .05), mat('t_nose', '#d68e66', rough=.4, sss=.1), fc, (0, -.30, -.075), sq=.9, sqz=.9, n=12)
    puff('plaster', (.13, .03, .042), mat('t_plaster', '#f7d9b0', rough=.8), fc, (.0, -.318, -.062), rot=(0, -.22, 0), sq=.35, sqz=.4, n=12)
    bl = mat('t_blush', '#ef8068', rough=.6, alpha=.42)
    for x in (-1, 1): puff('blush', (.10, .012, .05), bl, fc, (x * .225, -.284, -.095), sq=1, n=12)
    # hair: a cap plus swept locks
    puff('haircap', (.71, .62, .40), hair, H, (0, .045, .535), sq=.55, sqz=.6, n=32); puff('hairback', (.70, .26, .56), hair, H, (0, .24, .38), sq=.55, sqz=.55, n=28)
    rnd = random.Random(4)
    for i in range(9):                                   # fringe, swept to the side
        k = i / 8; x = lerp(-.33, .33, k); drop = [.24, .10, .17, .07, .13, .05, .14, .09, .20][i]; wd = [.085, .105, .09, .12, .10, .115, .09, .11, .08][i]
        tube('fr', [(x * .75 - .05, -.05, .73), (x - .04, -.29, .66), (x + .05, -.345, .545), (x + .06 + .07 * (i % 3 != 1), -.325, .555 - drop)], [.07, wd, wd * .74, .006], hair, H, flat=.55, m=10, up=(0, -1, .3))
    for i in range(10):                                  # crown tufts
        a = i / 10 * TAU; r = .24
        tube('tuft', [(r * .4 * math.cos(a), r * .4 * math.sin(a) + .05, .66), (r * math.cos(a), r * math.sin(a) + .05, .76), (r * 1.6 * math.cos(a + .3), r * 1.45 * math.sin(a + .3) + .05, .73 + rnd.uniform(-.04, .05))], [.09, .08, .008], hair, H, flat=.6)
    for x in (-1, 1):
        for i in range(3): tube('side', [(x * .30, .0 + .09 * i, .62), (x * .375, -.05 + .10 * i, .47), (x * (.385 + .02 * i), -.07 + .12 * i, .30 - .03 * i)], [.07, .075, .008], hair, H, flat=.6, up=(0, 1, 0))
    for i in range(6):
        x = lerp(-.28, .28, i / 5); tube('nape', [(x, .26, .45), (x * 1.05, .36, .25), (x * 1.12, .37, .08 + .04 * (i % 2))], [.09, .085, .008], hair, H, flat=.6)
    s.mount = empty('catseat', H, (0, .015, .715)); s.extra.append(s.mount)
    s.cat = biscuit(s.mount) if cat_ else None
    return s

# ------------------------------------------------------------------ BISCUIT, the cat nobody wakes
class Cat: pass
def biscuit(parent=None):
    c = Cat(); c.root = empty('biscuit', parent); R = c.root
    fur = mat('c_fur', '#fff1dc', rough=.8, sheen=.7, tex='rough', tex_scale=6, tex_depth=.22); org = mat('c_org', '#f08a3c', rough=.8, sheen=.6, tex='rough', tex_scale=6, tex_depth=.22)
    pink = mat('c_pink', '#f49aa0', rough=.5); dark = mat('c_dark', '#3a2430', rough=.6)
    c.body = empty('loaf', R, (0, .10, .125)); puff('body', (.50, .60, .31), fur, c.body, sq=.75, sqz=.62, n=32); puff('saddle', (.44, .36, .29), org, c.body, (.02, .10, .025), sq=.85, sqz=.8, n=24)
    c.head = empty('chead', R, (0, -.215, .185)); H = c.head
    puff('chead', (.40, .32, .30), fur, H, (0, 0, .03), sq=.62, sqz=.55, n=32); puff('mask', (.225, .19, .20), org, H, (.105, .002, .095), sq=.8, sqz=.75, n=20)
    c.ears = []
    for x in (-1, 1):
        e = empty('ear', H, (x * .125, .02, .15)); c.ears.append(e)
        P = [(-.075, 0, 0), (.075, 0, 0), (.03 * x, .02, .15), (0, .06, 0)]
        tube('ear', [(0, .01, -.03), (.008 * x, .012, .05), (.022 * x, .02, .135)], [.082, .064, .010], org if x > 0 else fur, e, flat=.5, up=(0, 1, 0)); tube('earin', [(0, -.022, -.01), (.006 * x, -.020, .045), (.018 * x, -.006, .10)], [.048, .038, .006], pink, e, flat=.35, up=(0, 1, 0))
    c.eyes = [Eye(H, (x * .088, -.138, .045), (.056, .036, .060), fur if x < 0 else org, iris='#7dffb0', white='#eafff2', glow_=1.1, slit=True, iris_ang=.95, line='#3a2430', pupil=.7) for x in (-1, 1)]
    for x, e in zip((-1, 1), c.eyes): e.sleep = tube('shut', [(x * .088 - .050, -.158, .052), (x * .088, -.172, .026), (x * .088 + .050, -.158, .052)], [.007, .0115, .007], dark, H, m=8, up=(0, 1, 0))
    puff('cnose', (.036, .03, .026), pink, H, (0, -.166, -.005), sq=.8, n=10); 
    c.mouths = {'rest': tube('cm', [(-.036, -.160, -.030), (-.018, -.167, -.040), (0, -.168, -.022), (.018, -.167, -.040), (.036, -.160, -.030)], [.0045] * 5, dark, H, m=6),
                'mew': puff('cmew', (.052, .03, .060), mat('c_mouth', '#7c2233', rough=.5), H, (0, -.156, -.050), sq=1, sqz=.9, n=14)}
    for x in (-1, 1):
        for i in range(2): tube('wh', [(x * .10, -.155, -.015 - .02 * i), (x * .19, -.165, -.008 - .03 * i), (x * .27, -.150, -.012 - .045 * i)], [.0032, .0028, .001], mat('c_wh', '#ffffff', rough=.4), H, m=5)
        puff('paw', (.105, .15, .075), fur, R, (x * .095, -.275, .035), sq=.8, sqz=.7, n=14)
    c.tail = empty('tail', R, (.18, .32, .10)); tube('tail', [(0, 0, 0), (.13, -.06, -.01), (.17, -.24, -.02), (.12, -.42, -.03)], [.062, .064, .060, .042], org, c.tail, m=12)
    def track(T):
        T.add(c.root, c.body, c.head, c.tail, *c.ears); T.vis(*c.mouths.values(), *[e.sleep for e in c.eyes])
        for e in c.eyes: e.track(T)
    def pose(t, awake=0.0, mew=0.0, twitch=0.0, look=(0, 0)):
        """awake 0 = asleep, 1 = eyes wide open. mew 0..1 opens the mouth."""
        b = math.sin(t * 1.9)
        c.body.scale = (1 + .010 * b, 1 + .008 * b, 1 + .045 * b); c.head.location = (0, -.215 - .015 * mew, .175 + .006 * b + .035 * awake + .02 * mew); c.head.rotation_euler = (lerp(.10, -.06, awake) - .16 * mew, .05 * (1 - awake), 0)
        c.ears[0].rotation_euler = (-.2 * mew, -.35 * twitch, 0); c.ears[1].rotation_euler = (-.2 * mew, .5 * twitch * math.cos(t * 40), 0)
        c.tail.rotation_euler = (0, 0, .03 * math.sin(t * 1.3))
        for e in c.eyes: e.set(lid=1 - awake if awake > .02 else .5, look=look); e.sleep.hide_render = awake > .02; e.g.scale = (.056, .036, .060) if awake > .02 else (.001, .001, .001)
        c.mouths['rest'].hide_render = mew > .15; c.mouths['mew'].hide_render = mew <= .15; c.mouths['mew'].scale = (1, 1, max(.2, mew))
    c.track = lambda T: (track(T), T.add(*[e.g for e in c.eyes]), T.add(c.mouths['mew'])); c.pose = pose
    return c

# ------------------------------------------------------------------ BARON BRASK, the giant clockwork tax man
def baron():
    """About 4 units tall at scale 1; use scale=3.4 or more so he blocks out the sky."""
    s = Toy('baron', hip=1.05, chest=.15, neck=1.62, shoulder=(1.02, 1.26), upper=.74, fore=.72, leg_x=.46, thigh=.50, shin=.50); C = s.chest
    brass = mat('b_brass', '#d59a3a', rough=.26, metal=1, tex='rough', tex_scale=1.4, tex_depth=.22); iron = mat('b_iron', '#35506a', rough=.36, metal=.85, tex='rough', tex_scale=1.2, tex_depth=.3)
    coat = mat('b_coat', '#8c1f3a', rough=.55, sheen=.4, coat=.15, tex='rough', tex_scale=2.4, tex_depth=.25); dark = mat('b_dark', '#17141f', rough=.5, metal=.3); fire = glow('b_fire', '#ff5a10', 3.2); cream = mat('b_cream', '#f3e3bd', rough=.6)
    puff('belly', (1.95, 1.5, 1.75), coat, C, (0, 0, .55), sq=.62, sqz=.62, taper=1.0, n=48); puff('shirt', (.86, .5, 1.3), mat('b_vest', '#2b2350', rough=.5, sheen=.3, tex='rough', tex_scale=2, tex_depth=.3), C, (0, -.56, .72), sq=.6, sqz=.6, n=28)
    lathe('belt', [(.93, -.10), (.99, -.08), (1.0, .08), (.94, .10)], brass, C, (0, 0, -.08), scale=(1, .80, 1), n=56)
    d = empty('furnace', C, (0, -.775, .47)); lathe('door', [(0, .0), (.34, .0), (.40, .03), (.41, .08), (.35, .11), (.335, .06), (.0, .05)], brass, d, rot=(math.pi / 2, 0, 0)); lathe('fire', [(0, .062), (.32, .062)], fire, d, rot=(math.pi / 2, 0, 0))
    for i in range(5): box('grille', (.035, .05, .66), dark, d, (-.22 + .11 * i, -.085, 0), bevel=.008)
    for i in range(10): ball('rivet', .028, brass, d, (.385 * math.cos(TAU * i / 10), -.10, .385 * math.sin(TAU * i / 10)), n=8)
    for x in (-1, 1):
        puff('lapel', (.34, .16, .95), coat, C, (x * .50, -.60, 1.02), rot=(.35, x * .28, x * .3), sq=.4, sqz=.4, n=20)
        for i in range(3): lathe('coin', [(0, .04), (.055, .04), (.07, .025), (.07, 0)], brass, C, (x * .63, -.665 + .05 * abs(i - 1), .78 - .33 * i), rot=(math.pi / 2, 0, x * .55), n=20)
        puff('bow', (.36, .16, .24), mat('b_bow', '#f2b632', rough=.5), C, (x * .19, -.62, 1.40), rot=(0, x * .12, 0), sq=.6, sqz=.55, taper=1, n=16)
    ball('knot', .085, mat('b_bow', '#f2b632'), C, (0, -.67, 1.40), n=12)
    chain = [(-.60, -.66, .30), (-.42, -.80, .12), (-.1, -.86, .02), (.25, -.84, .06), (.60, -.66, .30)]
    for i in range(17):
        k = i / 16 * 4; j = min(int(k), 3); f = k - j; p = [lerp(chain[j][q], chain[j + 1][q], f) for q in range(3)]
        torus('link', .045, .014, brass, C, p, (math.pi / 2, (i % 2) * 1.2, .3), n=14, m=6)
    for sd, x in (('R', -1), ('L', 1)):
        puff('pauldron', (.80, .82, .66), brass, s.sh[sd], (x * .02, 0, .02), sq=.8, sqz=.75, n=28); torus('pr', .39, .04, iron, s.sh[sd], (x * .02, 0, -.10))
        _limb('upper', .74, .50, .46, coat, s.sh[sd]); ball('elb', .27, brass, s.el[sd]); _limb('fore', .66, .50, .60, coat, s.el[sd]); puff('cuff', (.68, .68, .24), brass, s.el[sd], (0, 0, -.62), sq=.7, sqz=.5)
        g = empty('fist', s.wr[sd], (0, 0, -.16)); puff('fist', (.60, .54, .52), iron, g, sq=.5, sqz=.5, n=24)
        for i in range(4): puff('kn', (.135, .24, .25), iron, g, (-.21 + .14 * i, -.21, -.10), sq=.55, sqz=.55, n=14); ball('kr', .032, brass, g, (-.21 + .14 * i, -.325, -.02), n=8)
        puff('thb', (.17, .34, .19), iron, g, (-x * .30, -.16, -.02), sq=.6, sqz=.6, n=14)
        _limb('thigh', .50, .66, .60, dark, s.hp[sd], extra=.2); torus('kr', .32, .05, brass, s.kn[sd]); _limb('shin', .44, .60, .66, iron, s.kn[sd], extra=.14)
        b = empty('foot', s.an[sd]); puff('foot', (.80, 1.16, .44), iron, b, (0, -.18, .17), sq=.5, sqz=.5, n=28); puff('toecap', (.76, .46, .38), brass, b, (0, -.58, .15), sq=.6, sqz=.55, n=20); box('sole', (.86, 1.24, .12), dark, b, (0, -.18, -.01), bevel=.04)
    H = s.head; skin = iron
    puff('jaw', (1.06, .92, .98), iron, H, (0, 0, .50), sq=.42, sqz=.36, n=40); puff('collar', (.98, .92, .30), brass, H, (0, 0, .02), sq=.6, sqz=.5)
    fp = mat('b_face', '#c98f55', rough=.38, metal=.55, tex='rough', tex_scale=1.5, tex_depth=.2); puff('faceplate', (.90, .22, .84), fp, H, (0, -.385, .52), sq=.32, sqz=.32, n=28)
    fc = empty('facegrp', H, (0, 0, .52))
    s.face = Face(fc, .488, fp, eye_z=.13, gap=.215, eye=(.145, .10, .150), iris='#ff7a1a', white='#ffe9b0', glow_=1.6, brow='#2a1a14', brow_w=.17, brow_t=.052, brow_h=.215, mouth_z=-.235, mouth=2.0, iris_ang=.55, lipline='#2a1410')
    puff('nose', (.17, .22, .22), brass, fc, (0, -.56, -.0), sq=.7, sqz=.7, n=16)
    s.stache = []
    for x in (-1, 1):                                     # a moustache made of brass pipes
        m = empty('stache', fc, (x * .03, -.60, -.105)); s.stache.append(m)
        for i in range(3): tube('pipe', [(0, .02, .02 - .035 * i), (x * .20, -.05, .015 - .05 * i), (x * (.44 - .05 * i), .0, .02 - .055 * i), (x * (.60 - .07 * i), .06, .17 - .05 * i)], [.05, .058, .050, .040], brass, m, m=12); 
        torus('pcap', .040, .017, iron, m, (x * .60, .06, .18), n=18, m=8)
    for x in (-1, 1): lathe('earbolt', [(0, .14), (.13, .14), (.17, .10), (.17, 0)], brass, H, (x * .50, 0, .52), rot=(0, x * math.pi / 2, 0), n=8, smooth_=False)
    h = empty('hat', H, (0, .02, .965), rot=(-.06, .0, 0)); s.hat = h
    lathe('brim', [(0, 0), (.80, .0), (.86, .035), (.84, .08), (.60, .09)], dark, h); lathe('crown', [(.56, .07), (.53, .30), (.55, .70), (.63, .98), (.60, 1.03), (.47, 1.03), (.45, .80)], dark, h, n=48); lathe('band', [(.57, .10), (.575, .14), (.555, .28), (.54, .28)], mat('b_band', '#f2b632', rough=.5), h, n=48)
    lathe('inside', [(0, .82), (.46, .82)], fire, h); g = empty('cog', h, (0, -.58, .30)); s.cog = g
    lathe('cog', [(0, .05), (.12, .05), (.13, 0)], brass, g, rot=(math.pi / 2, 0, 0), n=24)
    for i in range(8): box('tooth', (.06, .05, .07), brass, g, (.145 * math.cos(TAU * i / 8), -.025, .145 * math.sin(TAU * i / 8)), rot=(0, -TAU * i / 8, 0), bevel=.008)
    s.extra += [h, g, *s.stache]
    return s

# ------------------------------------------------------------------ NELLA, the friend who sees it coming
def nella():
    s = Toy('nella', hip=.74, neck=.70, shoulder=(.36, .56), upper=.32, fore=.30, leg_x=.17, thigh=.36, shin=.36, scale=.92); C = s.chest
    skin = mat('n_skin', '#8a5236', rough=.42, sss=.08, coat=.12); shirt = mat('n_shirt', '#f6ead2', rough=.85, tex='rib', tex_scale=2.6, tex_depth=.6); dung = mat('n_dung', '#1f8a86', rough=.8, tex='rough', tex_scale=5, tex_depth=.4)
    coral = mat('n_coral', '#f2624e', rough=.85, sheen=.4, tex='knit', tex_scale=2.8, tex_depth=.9); hair = mat('n_hair', '#3b1d2e', rough=.4, coat=.3); brass = mat('n_brass', '#e0b050', rough=.25, metal=1); bootm = mat('n_boot', '#7a3f5a', rough=.45, coat=.2)
    puff('torso', (.70, .46, .66), shirt, C, (0, 0, .28), sq=.6, sqz=.45); puff('dung', (.73, .50, .40), dung, C, (0, 0, .06), sq=.6, sqz=.45); puff('bib', (.44, .12, .34), dung, C, (0, -.205, .30), sq=.35, sqz=.35)
    for x in (-1, 1): tube('strap', [(x * .17, -.25, .42), (x * .20, -.17, .60), (x * .17, .15, .60)], [.035] * 3, dung, C, flat=.5); ball('btn', .034, brass, C, (x * .165, -.268, .425), n=10)
    puff('neck', (.22, .22, .2), skin, C, (0, 0, .60), sq=.8)
    for sd, x in (('R', -1), ('L', 1)):
        puff('sh', (.27, .28, .28), shirt, s.sh[sd], sq=.75, sqz=.75); _limb('upper', .32, .23, .23, shirt, s.sh[sd]); ball('el', .115, shirt, s.el[sd]); _limb('fore', .28, .22, .19, shirt, s.el[sd]); hand(s.wr[sd], skin, .85, thumb=x)
        _limb('thigh', .36, .30, .27, dung, s.hp[sd]); ball('kn', .14, dung, s.kn[sd]); _limb('shin', .30, .27, .27, dung, s.kn[sd]); boot(s.an[sd], bootm, brass, .92).location = (0, 0, .15)
    H = s.head; puff('skull', (.62, .56, .58), skin, H, (0, 0, .32), sq=.5, sqz=.42, n=40)
    fc = empty('facegrp', H, (0, 0, .32)); s.face = Face(fc, .277, skin, eye_z=.0, gap=.135, eye=(.098, .06, .115), iris='#3fb8a8', brow='#2a1420', brow_h=.155, mouth_z=-.165, iris_ang=.70, lipline='#3a1414')
    puff('nose', (.05, .05, .045), mat('n_nose', '#75422a', rough=.4), fc, (0, -.285, -.075), sq=.9, n=12)
    puff('hairb', (.66, .50, .5), hair, H, (0, .07, .36), sq=.6, sqz=.6); puff('beanie', (.70, .64, .40), coral, H, (0, .02, .56), sq=.7, sqz=.7, n=32); puff('beanierim', (.73, .67, .14), coral, H, (0, .01, .485), sq=.7, sqz=.6); ball('pom', .10, coral, H, (0, .04, .80), n=14)
    for x in (-1, 1):
        g = empty('gog', H, (x * .135, -.335, .505), rot=(math.pi / 2 - .15, 0, 0)); torus('grim', .095, .024, brass, g); lathe('glass', [(0, .035), (.06, .025), (.09, 0)], mat('n_glass', '#7fe0e8', rough=.04, coat=1), g)
        tube('braid', [(x * .29, .02, .26), (x * .36, -.04, .08), (x * .36, -.09, -.10)], [.075, .075, .05], hair, H, m=12); ball('bob', .05, coral, H, (x * .36, -.09, -.12), n=10)
    return s

# ------------------------------------------------------------------ THE COLLECTORS, a thousand small men with briefcases
def collector_mesh():
    """One soldier of the tax army, baked into a single mesh. Use copy_ob() to make hundreds."""
    suit = mat('k_suit', '#4a4668', rough=.75, tex='rough', tex_scale=4, tex_depth=.3); shirt = mat('k_shirt', '#f1e8da', rough=.7); tie = mat('k_tie', '#e0523d', rough=.6); skin = mat('k_skin', '#eab48c', rough=.5)
    hat = mat('k_hat', '#1d1a2a', rough=.45, coat=.3); case = mat('k_case', '#8a4a26', rough=.5, coat=.2); brass = mat('n_brass', '#e0b050', rough=.25, metal=1); w = mat('eyewhite#fbf7ef', '#fbf7ef', rough=.12, coat=1); k = mat('pupil', '#08060a')
    o = [puff('b', (.62, .42, .58), suit, None, (0, 0, .62), sq=.5, sqz=.4, taper=1.1, n=14), puff('s', (.22, .06, .34), shirt, None, (0, -.20, .70), sq=.5, n=10), puff('t', (.075, .05, .30), tie, None, (0, -.235, .68), sq=.5, taper=1.5, n=8),
         puff('h', (.50, .44, .42), skin, None, (0, 0, 1.13), sq=.45, sqz=.4, n=16), lathe('brim', [(0, 0), (.36, .0), (.385, .02), (.36, .05), (.25, .05)], hat, None, (0, 0, 1.31), n=22), puff('cr', (.50, .50, .40), hat, None, (0, 0, 1.40), sq=1, sqz=.75, n=14),
         tube('mo', [(-.11, -.225, 1.03), (0, -.245, 1.055), (.11, -.225, 1.03)], [.012, .035, .012], hat, None, m=8, res=5)]
    for x in (-1, 1):
        o += [ball('e', .068, w, None, (x * .105, -.195, 1.165), n=10), ball('p', .032, k, None, (x * .100, -.250, 1.165), n=8), puff('leg', (.22, .24, .36), suit, None, (x * .15, 0, .22), sq=.6, n=8), puff('sh', (.23, .36, .13), hat, None, (x * .15, -.06, .07), sq=.6, n=8),
              puff('arm', (.18, .20, .50), suit, None, (x * .37, -.02, .62), rot=(0, -x * .12, 0), sq=.6, sqz=.5, n=10), ball('ha', .085, skin, None, (x * .41, -.03, .35), n=8)]
    o += [box('case', (.10, .42, .30), case, None, (.44, -.05, .17), bevel=.025), box('cl', (.11, .06, .05), brass, None, (.445, -.05, .27), bevel=.01)]
    return join(o, 'collector')

# ------------------------------------------------------------------ AUNTIE MISO, a round bun with glasses who never shouts
def miso():
    """One shape: a steamed bun with glasses. About 1.3 tall."""
    s = Toy('miso', hip=.34, chest=.06, neck=.40, shoulder=(.44, .30), upper=.20, fore=.19, leg_x=.16, thigh=.14, shin=.14); C = s.chest
    skin = mat('m_skin', '#f2c9a4', rough=.5, sss=.1); robe = mat('m_robe', '#7a4a8c', rough=.85, sheen=.4, tex='knit', tex_scale=2.6, tex_depth=.7); apron = mat('m_apron', '#f6ead2', rough=.85, tex='rough', tex_scale=5)
    hair = mat('m_hair', '#e9e6ee', rough=.5, coat=.2); gold = mat('n_brass', '#e0b050', rough=.25, metal=1); slip = mat('m_slip', '#e8577a', rough=.8, sheen=.4); red = mat('m_pin', '#d8433a', rough=.3, coat=.5)
    puff('body', (.95, .80, .72), robe, C, (0, 0, .16), sq=.9, sqz=.7, n=40); puff('apron', (.56, .10, .46), apron, C, (0, -.385, .08), sq=.5, sqz=.5)
    for sd, x in (('R', -1), ('L', 1)):
        _limb('upper', .20, .22, .22, robe, s.sh[sd]); _limb('fore', .17, .21, .19, robe, s.el[sd]); hand(s.wr[sd], skin, .72, thumb=x)
        _limb('thigh', .14, .22, .20, robe, s.hp[sd]); _limb('shin', .12, .20, .18, skin, s.kn[sd])
        g = empty('slipper', s.an[sd], (0, -.07, .0)); puff('sole', (.24, .40, .08), slip, g, (0, 0, -.04), sq=.8, sqz=.5); puff('vamp', (.25, .20, .13), slip, g, (0, -.08, .02), sq=.8, sqz=.8)
        if sd == 'R': s.slipper = g
    H = s.head; puff('skull', (.86, .72, .64), skin, H, (0, 0, .30), sq=.8, sqz=.7, n=44)
    puff('hair', (.90, .76, .40), hair, H, (0, .07, .52), sq=.85, sqz=.8, n=36); puff('bun', (.42, .40, .34), hair, H, (0, .06, .80), sq=1, sqz=.9); tube('pin', [(-.32, .06, .88), (.32, .06, .78)], [.02, .02], red, H); ball('pinknob', .05, red, H, (-.33, .06, .88))
    for i in range(5): tube('crimp', [((i - 2) * .14, -.20, .66), ((i - 2) * .06, -.02, .72)], [.03, .012], hair, H)
    fc = empty('facegrp', H, (0, 0, .29)); s.face = Face(fc, .355, skin, gap=.17, eye=(.075, .05, .085), iris='#4a3a2a', brow='#cfcad6', brow_w=.09, brow_t=.028, brow_h=.15, mouth_z=-.17, mouth=.9)
    for x in (-1, 1):
        torus('glass', .125, .016, gold, fc, (x * .17, -.425, .0), (math.pi / 2, 0, 0), n=32); puff('blush', (.12, .012, .06), mat('t_blush', '#ef8068', rough=.6, alpha=.42), fc, (x * .28, -.33, -.11), sq=1, n=12)
    tube('bridge', [(-.05, -.43, .01), (0, -.44, .035), (.05, -.43, .01)], [.012] * 3, gold, fc, m=6)
    return s

# ------------------------------------------------------------------ GENERAL TOCK, the alarm clock who has never slept
def general():
    """One shape: an alarm clock with bells for ears. About 3.4 tall at scale 1; use 2.4 to fill the sky."""
    s = Toy('tock', hip=1.0, chest=.1, neck=1.1, shoulder=(1.02, .78), upper=.46, fore=.42, leg_x=.42, thigh=.42, shin=.42); C = s.chest
    red = mat('g_red', '#d8433a', rough=.3, metal=.35, coat=.5, tex='rough', tex_scale=1.5, tex_depth=.15); gold = mat('g_gold', '#e8b23c', rough=.24, metal=1); dial = mat('g_dial', '#fff0cf', rough=.55)
    navy = mat('g_navy', '#27315f', rough=.7, tex='rough', tex_scale=4, tex_depth=.3); ink_ = mat('g_ink', '#1b1424', rough=.45); white = mat('g_glove', '#f7f3ea', rough=.6); boots = mat('g_boot', '#1c1a26', rough=.25, coat=.5)
    H = s.head; X90 = (math.pi / 2, 0, 0)
    lathe('case', [(0, -.34), (.86, -.34), (1.0, -.26), (1.04, 0), (1.0, .26), (.86, .34), (0, .34)], red, H, rot=X90, n=56)
    torus('rim', .90, .085, gold, H, (0, -.35, 0), X90, n=64); lathe('dial', [(0, .375), (.86, .375), (.88, .34)], dial, H, rot=X90, n=56)
    for i in range(12):
        a = i / 12 * TAU; box('tick', (.035, .02, .14 if i % 3 == 0 else .08), ink_, H, (.73 * math.sin(a), -.385, .73 * math.cos(a)), (0, a, 0), bevel=.006)
    fc = empty('facegrp', H, (0, 0, 0))
    s.face = Face(fc, .385, dial, eye_z=.20, gap=.27, eye=(.165, .09, .17), iris='#2f8fd8', brow='#1b1424', brow_w=.19, brow_t=.05, brow_h=.25, mouth_z=-.40, mouth=2.1, iris_ang=.55)
    s.stache = []
    for x in (-1, 1):                                     # two clock hands for a moustache
        m = empty('stache', fc, (x * .02, -.43, -.17)); s.stache.append(m); tube('hand', [(0, 0, 0), (x * .26, 0, -.02), (x * .50, 0, .09)], [.050, .036, .006], ink_, m, flat=.5, up=(0, 1, 0))
    ball('pin', .07, gold, fc, (0, -.44, -.16))
    s.bells = []
    for x in (-1, 1):
        g = empty('bell', H, (x * .66, 0, .90), rot=(0, x * .55, 0)); s.bells.append(g)
        lathe('dome', [(.46, 0), (.47, .06), (.40, .28), (.24, .42), (0, .47)], gold, g, n=40); torus('lip', .46, .035, gold, g); ball('knob', .07, gold, g, (0, 0, .50)); tube('stem', [(0, 0, .05), (0, 0, -.24)], [.06, .06], ink_, g)
    s.hammer = empty('hammer', H, (0, 0, 1.0)); tube('arm', [(0, 0, 0), (0, 0, .42)], [.04, .035], ink_, s.hammer); ball('head', .13, ink_, s.hammer, (0, 0, .46))
    puff('waist', (1.05, .60, .34), navy, s.hips, (0, 0, .04), sq=.6, sqz=.6); torus('belt', .50, .06, gold, s.hips, (0, 0, .10), scale=(1.05, .60, 1))
    for sd, x in (('R', -1), ('L', 1)):
        puff('epaulette', (.52, .46, .22), gold, s.sh[sd], (x * .02, 0, .08), sq=.8, sqz=.6)
        for i in range(5): tube('fringe', [(x * .02 + (i - 2) * .09, -.20, .04), (x * .02 + (i - 2) * .095, -.22, -.14)], [.028, .022], gold, s.sh[sd], m=6)
        _limb('upper', .46, .30, .28, navy, s.sh[sd]); _limb('fore', .42, .28, .30, navy, s.el[sd]); hand(s.wr[sd], white, 1.7, thumb=x)
        _limb('thigh', .42, .40, .36, navy, s.hp[sd]); _limb('shin', .40, .36, .34, navy, s.kn[sd]); boot(s.an[sd], boots, gold, 1.5).location = (0, 0, .22)
    for i, c in enumerate(['#e8b23c', '#4fb3a9', '#e8577a']): ball('medal', .07, mat('g_med%d' % i, c, rough=.3, metal=.7), s.hips, (-.30 + .16 * i, -.36, -.06), n=12)
    s.extra += [*s.bells, s.hammer, *s.stache]
    return s

# ------------------------------------------------------------------ TOWNSFOLK
def neighbour(seed=1):
    """A random villager: same skeleton, their own shape, colours and hat."""
    r = random.Random(seed); wide = r.uniform(.8, 1.15)
    s = Toy('folk%d' % seed, scale=r.uniform(.84, 1.06)); C = s.chest
    skin = mat('f_skin%d' % (seed % 5), ['#f0c09a', '#c98a5e', '#8a5236', '#e2a477', '#5f3a28'][seed % 5], rough=.45, sss=.08); top = mat('f_top%d' % (seed % 6), ['#3f8f6b', '#c65a7a', '#5b79c9', '#e07a45', '#8a63b8', '#d9c9a4'][seed % 6], rough=.85, tex='knit', tex_scale=2.4)
    low = mat('f_low%d' % (seed % 3), ['#4a3a52', '#6b4a35', '#34455e'][seed % 3], rough=.85, tex='rough', tex_scale=5); hair = mat('f_hair%d' % (seed % 4), ['#5a2f1c', '#d8a24a', '#2a2028', '#b9b2b8'][seed % 4], rough=.45, coat=.2)
    puff('torso', (.80 * wide, .52, .80), top, C, (0, 0, .30), sq=.55, sqz=.45, taper=1.1)
    for sd, x in (('R', -1), ('L', 1)):
        puff('sh', (.29, .30, .30), top, s.sh[sd], sq=.75); _limb('u', .36, .26, .24, top, s.sh[sd]); _limb('f', .32, .24, .21, top, s.el[sd]); hand(s.wr[sd], skin, .9, thumb=x)
        _limb('t', .40, .32, .30, low, s.hp[sd]); _limb('s', .36, .30, .28, low, s.kn[sd]); boot(s.an[sd], low, low, .95).location = (0, 0, .165)
    H = s.head; puff('skull', (.62, .56, .58), skin, H, (0, 0, .32), sq=.45, sqz=.38, n=32); puff('hr', (.67, .52, .5), hair, H, (0, .07, .42), sq=.6, sqz=.6)
    fc = empty('facegrp', H, (0, 0, .32)); s.face = Face(fc, .277, skin, gap=.135, eye=(.085, .055, .10), iris=['#4a7a5a', '#5a4a3a', '#3a5a8a'][seed % 3], brow='#2a2028')
    k = seed % 3
    if k == 0: lathe('hat', [(0, .0), (.46, .0), (.48, .03), (.30, .06), (.27, .30), (.20, .34), (0, .35)], low, H, (0, .02, .56), n=32)
    elif k == 1: puff('scarfh', (.72, .66, .46), top, H, (0, .05, .46), sq=.7, sqz=.7)
    else: puff('bun', (.30, .28, .26), hair, H, (0, .10, .74), sq=.9)
    return s

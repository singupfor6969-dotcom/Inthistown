"""The character sheet: cast/cast.jpg."""
import os
from .core import *
from . import cast, world, render
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def cast_sheet(quality='preview'):
    from .film import quiet
    from .post import finish, font
    from PIL import Image, ImageDraw
    import cv2, numpy as np
    out = []; tmp = os.path.join(ROOT, 'cast', '_t.jpg')
    def one(name, sub, make):
        with quiet():
            reset(); render.setup(quality, 24, (720, 1080)); world.sky('dusk'); world.cobbles(-7, 7, -8, 9); world.sun((math.radians(60), 0, math.radians(-35)), '#ffd9b8', 2); c = render.Cam(48, 5.6); make(c); render.still(tmp)
        a = cv2.cvtColor(cv2.imread(tmp), cv2.COLOR_BGR2RGB).astype(np.float32) / 255; im = finish(a, 0, [], []).resize((720, 1080), Image.LANCZOS); d = ImageDraw.Draw(im); d.text((360, 985), name, font=font(64), fill='#ffe9b0', anchor='mm', stroke_width=5, stroke_fill='#1a1026'); d.text((360, 1040), sub, font=font(32, True), fill='white', anchor='mm', stroke_width=3, stroke_fill='#1a1026'); out.append(im)
    def L(p, k=1.0): S = type('S', (), {'w': world}); from .film import Stage; Stage.portrait(S, p, 1, 170, 300, k=k)
    def t(c): a = cast.tobi(); a.at(0, 0, 0, .12); a.stand(); a.pockets(); a.face.set(lid=.46); a.cat.pose(0); L((0, 0, 1.7)); c.look((.2, -5.9, 1.5), (0, 0, 1.36))
    def b(c): a = cast.tobi(); a.stand(); a.pockets(); a.face.set(lid=.46, look=(0, .8)); a.cat.pose(0, awake=1); L((0, 0, 2.5), .8); c.look((0, -2.2, 2.5), (0, 0, 2.42), 50)
    def n(c): a = cast.nella(); a.at(0, 0, 0, -.12); a.stand(); a.arm('R', 1.35, .25, .75, 1.75); a.arm('L', .1, .2, 0, .4); a.face.set(lid=0, look=(-.3, .2), mouth='uhoh', brow=.8); L((0, 0, 1.5)); c.look((-.2, -5.2, 1.35), (0, 0, 1.12))
    def k(c): a = cast.baron(); a.at(0, 0, 0, .16); a.stand(); a.arm('R', .5, .45, .3, 1.0); a.arm('L', .25, .5, .2, .7); a.face.set(lid=.15, angry=1, mouth='shout'); a.neck.rotation_euler = (.12, 0, 0); m = cast.collector_mesh(); m.location = (-1.75, -1.5, 0); L((0, 0, 3), 1.9); c.look((.3, -10.4, 1.4), (0, 0, 2.15), 44)
    def m(c):
        g = cast.collector_mesh(); r = random.Random(2)
        for j in range(5):
            for i in range(-3, 4): copy_ob(g, loc=(i * 1.02 + r.uniform(-.08, .08), j * 1.5, 0), rot=(0, 0, r.uniform(-.15, .15)))
        g.location = (0, 0, -50); L((0, 0, 1.3)); c.look((.4, -4.6, 1.75), (0, .6, .95), 40)
    one('TOBI', 'nothing is his problem', t); one('BISCUIT', 'nobody wakes her', b); one('NELLA', 'sees it coming', n); one('BARON BRASK', 'never learns', k); one('THE COLLECTORS', '"Um... sir?"', m)
    os.path.exists(tmp) and os.remove(tmp); o = Image.new('RGB', (3600, 1080)); [o.paste(im, (i * 720, 0)) for i, im in enumerate(out)]; p = os.path.join(ROOT, 'cast', 'cast.jpg'); o.resize((2500, 750), Image.LANCZOS).save(p, quality=90); return p

"""EP ??: TITLE. A small working film: change everything. 408 frames = 17 s, 17 frames to the beat."""
from engine.kit import *

F = FILM = Film('_template', frames=408)
S1, S2, S3, END = 0, 136, 255, 408                       # cuts in frames; the drop is on S3

F.say('L1', .10, [['In', 'this', 'town,'], ['*your', '*rule.*']], y=.80, until=F.at(S2))
F.say('L2', F.at(END) - 1.1, [['And', "that's", 'why...']], y=.80, until=F.dur)
F.effect('ink', S3, 3); F.effect('flash', S3 + 3, 7); F.effect('shake', S3, 24, amp=.03)

def street(S):
    S.w.sky('dusk'); S.w.cobbles(-5.4, 5.4, -16, 44); return S.w.street(74, y0=-30, seed=5)

def walking(S, u0):
    """First and last shot share this, so the loop closes: u is 0 on the first frame and one past the last."""
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); S.portrait((0, 0, 2))
    def pose(t, tg):
        u = t + u0; a.at(0, 0); a.walk(u, .7059, .5); a.pockets(); a.face.set(lid=.46); a.cat.pose(u)
        S.cam.look((.1, -4.75 + .2 * u, .8), (0, 3, 2.7), 25, focus=(0, 0, 1.8))
    return pose

@F.shot('S1', S1, S2)
def s1(S):
    """HOOK: hero walks at us, the problem is already behind him."""
    return walking(S, 0)

@F.shot('S2', S2, S3)
def s2(S):
    """Close-up: the calm answer."""
    street(S); a = cast.tobi().track(S.T); a.cat.track(S.T); S.portrait((0, 0, 2))
    def pose(t, tg): a.stand(t); a.pockets(); a.face.set(lid=max(.46, blink(t, [1.2, 3.4])), look=(0, .3 * smooth(t))); a.cat.pose(tg); S.cam.look((.15, lerp(-3.6, -3.0, t / 5), 2.0), (0, 0, 2.2), 44, focus=(0, -.3, 2)); S.cam.d.dof.aperture_fstop = 1.6
    return pose

@F.shot('S3', S3, END)
def s3(S):
    """THE DROP, then the loop."""
    return walking(S, -(END - S3) / 24)

@F.sound
def mix(M):
    b = 17 / 24
    for i in range(24): M.add(sound.pluck(['D3', 'A3', 'F3', 'A3'][i % 4]), i * b, .8, 0, 'music')
    M.gate(F.at(S3) - 1.4, F.at(S3), 0); M.add(sound.boom(), F.at(S3), 1.2, send=.3)

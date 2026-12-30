"""Music and sound effects. Effects are synthesised here with numpy; the music is assets/background.mp3 if it is there.
Mixer.add(sound, at_seconds, gain, pan). Every maker returns a mono float array at SR."""
import os, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000
TAU = 2 * np.pi
def T(d): return np.arange(int(d * SR)) / SR
def env(t, a=.004, d=.3): return np.minimum(t / a, 1) * np.exp(-np.maximum(t - a, 0) / d)
def filt(x, f, kind='lp', o=2): return sosfilt(butter(o, np.clip(np.asarray(f, float), 20, SR * .45), kind, fs=SR, output='sos'), x)
def rnd(n, s=0): return np.random.default_rng(s).normal(size=n)
def hz(n):
    """'D4' or a midi number to a frequency."""
    if isinstance(n, str):
        k = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}[n[0]] + n.count('#') - n[1:].count('b'); n = k + 12 * (int(n[-1]) + 1)
    return 440 * 2 ** ((n - 69) / 12)
def sweep(f): return TAU * np.cumsum(f) / SR
def sat(x, k=2): return np.tanh(x * k) / np.tanh(k)

# ---------------------------------------------------------------- instruments
def pluck(n, d=.5, bright=.5, seed=0):
    """Pizzicato string: the tiptoe sound."""
    f = hz(n); N = int(SR / f); b = filt(rnd(N, seed), 1500 + 6000 * bright); L = int(d * SR); y = np.zeros(L); buf = b.copy(); dm = .985 - .02 * (f / 800)
    for i in range(0, L, N): m = min(N, L - i); y[i:i + m] = buf[:m]; buf = dm * .5 * (buf + np.roll(buf, 1))
    t = T(d)[:L]; body = np.sin(TAU * f * t) * env(t, .003, .12) * .5; y = y / (np.abs(y).max() + 1e-9) * env(t, .002, d * .35) + body; return y * np.minimum((d - t) / .02, 1) * .6
def celesta(n, d=1.2):
    t = T(d); f = hz(n); return (np.sin(TAU * f * t) * env(t, .002, .45) + .35 * np.sin(TAU * f * 3.0 * t) * env(t, .001, .12) + .15 * np.sin(TAU * f * 6.1 * t) * env(t, .001, .05)) * np.minimum((d - t) / .03, 1) * .35
def sub(n, d=.6, drop=.5, drive=1.8):
    """808: a sine that falls into its note."""
    t = T(d); f = hz(n) * (1 + drop * np.exp(-t * 28)); return sat(np.sin(sweep(f)) * env(t, .003, d * .55), drive) * np.minimum((d - t) / .03, 1) * .8
def brass(n, d=.7, bright=1.0, seed=0):
    t = T(d); f = hz(n); y = 0
    for k, det in enumerate((-.006, 0, .005, .011)): ph = sweep(f * (1 + det) * (1 + .003 * np.sin(TAU * 5.2 * t + k))); y = y + 2 * ((ph / TAU + k * .27) % 1) - 1
    e = np.minimum(t / .035, 1) * np.exp(-t / (d * .9)); lo = filt(y, 500 + 300 * bright); hi = filt(y, 2600 * bright); return sat((lo * (1 - e) + hi * e) * e * .4, 1.6) * np.minimum((d - t) / .06, 1) * .7
def choir(n, d=2.0, seed=0):
    t = T(d); f = hz(n); y = 0
    for k in range(6): r = np.random.default_rng(seed * 10 + k); ph = sweep(f * (1 + r.uniform(-.008, .008)) * (1 + .006 * np.sin(TAU * r.uniform(4.3, 5.8) * t + k))); y = y + 2 * ((ph / TAU + r.random()) % 1) - 1
    y = sum(filt(y, [a * .85, a * 1.18], 'bp') * g for a, g in ((620, 1), (1080, .6), (2600, .25))); return y * np.minimum(t / .12, 1) * np.minimum((d - t) / .25, 1) * .16
def bell(n, d=.35):
    """A hard metallic lead for the drop."""
    t = T(d); f = hz(n); y = np.sign(np.sin(TAU * f * t)) + np.sign(np.sin(TAU * f * 1.482 * t)); return sat(filt(y, [f * .9, 6500], 'bp') * env(t, .001, .10), 1.4) * .38
def kick(d=.45): t = T(d); return sat(np.sin(sweep(46 + 170 * np.exp(-t * 38))) * env(t, .001, .16), 2.4) + filt(rnd(len(t), 1), 2500, 'hp') * env(t, .0005, .006) * .4
def taiko(d=1.0, f=62): t = T(d); return sat(np.sin(sweep(f * (1 + .7 * np.exp(-t * 22)))) * env(t, .002, .30) + filt(rnd(len(t), 2), 900) * env(t, .001, .05) * .9, 1.8)
def clap(d=.3):
    t = T(d); n = filt(rnd(len(t), 3), [900, 7000], 'bp'); return n * sum(env(np.maximum(t - o, 0), .0008, dd) * (t >= o) for o, dd in ((0, .006), (.011, .006), (.022, .085))) * .8
def hat(d=.06, o=0): t = T(d if not o else .28); return filt(rnd(len(t), 4), 7500, 'hp') * env(t, .0005, .016 if not o else .09) * .35
def tick(d=.05): t = T(d); return (np.sin(TAU * 2100 * t) + np.sin(TAU * 3170 * t)) * env(t, .0004, .007) * .25

# ---------------------------------------------------------------- effects
def step(seed=0, heavy=0): t = T(.16); return (filt(rnd(len(t), seed), 900 + 300 * (seed % 3)) * env(t, .001, .022) + np.sin(sweep(150 * np.exp(-t * 30) + 60)) * env(t, .001, .03) * .8) * .5
def stomp(size=1.0, seed=1):
    """A giant's foot. size 1 = shakes the street."""
    t = T(1.5); return sat(np.sin(sweep(34 + 80 * np.exp(-t * 14))) * env(t, .002, .34 * size) * 1.4 + filt(rnd(len(t), seed), 420) * env(t, .001, .14) * 1.6 + filt(rnd(len(t), seed + 1), [1200, 5000], 'bp') * env(np.maximum(t - .04, 0), .01, .22) * .22, 1.6) * .8
def clank(f=520, d=.5, seed=0): t = T(d); return sum(np.sin(TAU * f * r * t + k) * env(t, .001, .16 / (1 + k * .5)) / (1 + k * .4) for k, r in enumerate((1, 1.47, 2.09, 2.56, 3.93, 5.1))) * .16 + filt(rnd(len(t), seed), 3000, 'hp') * env(t, .0005, .01) * .2
def whoosh(d=.6, up=True, f0=300, f1=3800, seed=5):
    t = T(d); k = t / d; k = k if up else 1 - k; n = rnd(len(t), seed); y = np.zeros(len(t)); B = 2048; w = np.hanning(B)
    for i in range(0, len(t) - B, B // 2): fc = f0 * (f1 / f0) ** k[i]; y[i:i + B] += filt(n[i:i + B], [fc * .7, min(fc * 1.5, 20000)], 'bp', 1) * w
    return y * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.3 * .9
def riser(d=1.0): t = T(d); k = t / d; return (np.sin(sweep(200 * 2 ** (k * 2.6))) * .22 + filt(rnd(len(t), 8), 1500, 'hp') * .3) * k ** 2.6
def boom(d=3.2):
    t = T(d); s = np.sin(sweep(26 + 110 * np.exp(-t * 7))) * env(t, .001, .85); c = filt(rnd(len(t), 9), 5200) * env(t, .0006, .07) * 1.5; r = filt(rnd(len(t), 10), 300) * env(t, .01, .8) * 1.6; h = filt(rnd(len(t), 11), [1500, 9000], 'bp') * env(t, .002, .45) * .30
    return sat(s * 1.3 + c + r + h, 1.9)
def debris(d=2.0, n=40, seed=12):
    r = np.random.default_rng(seed); y = np.zeros(int(d * SR))
    for i in range(n):
        o = int(r.uniform(0, .75) ** 1.3 * d * SR); q = T(.12); g = filt(rnd(len(q), 100 + i), [r.uniform(200, 900), r.uniform(1500, 5000)], 'bp') * env(q, .0008, r.uniform(.008, .03)) * r.uniform(.2, 1); y[o:o + len(g)] += g[:len(y) - o]
    return y * .8
def wind(d=2.0, seed=13): t = T(d); return filt(rnd(len(t), seed), [250, 1100], 'bp') * (.6 + .4 * np.sin(TAU * .7 * t)) * np.minimum(t / .3, 1) * np.minimum((d - t) / .5, 1) * .5
def ting(f=2600, d=1.4): t = T(d); return (np.sin(TAU * f * t) + .5 * np.sin(TAU * f * 1.5 * t + 1) + .3 * np.sin(TAU * f * 2.76 * t)) * env(t, .002, .35) * .22
def purr(d=2.0): t = T(d); am = np.maximum(0, np.sin(TAU * 24 * t)) ** 3; br = .6 + .4 * np.sin(TAU * .55 * t - 1); return filt(rnd(len(t), 14), [70, 420], 'bp') * am * br * 1.5
def heart(d=.5): t = T(d); return np.sin(sweep(42 + 40 * np.exp(-t * 30))) * env(t, .003, .07) + np.sin(sweep(40 + 34 * np.exp(-np.maximum(t - .2, 0) * 30))) * env(np.maximum(t - .2, 0), .003, .07) * (t > .2) * .7
def poof(d=.35, seed=15): t = T(d); return filt(rnd(len(t), seed), 1400) * env(t, .006, .07) * .9
def plop(f=300): t = T(.16); return np.sin(sweep(f * (1 + 1.6 * t / .16))) * env(t, .003, .04) * .5
def drone(n='D2', d=4.0): t = T(d); f = hz(n); return (np.sin(TAU * f * t) + .5 * np.sin(TAU * f * 1.004 * t) + .22 * np.sin(TAU * f * 2 * t)) * np.minimum(t / .4, 1) * np.minimum((d - t) / .4, 1) * .22
def mew(d=.42):
    """A very small kitten, sung by a formant filter: m - ee - oo."""
    t = T(d); k = t / d; f = 690 + 330 * np.sin(np.pi * np.clip(k * 1.12, 0, 1)) ** .8 - 150 * k; f = f * (1 + .012 * np.sin(TAU * 27 * t)); ph = sweep(f); y = sum(np.sin(ph * h) / h ** 1.05 for h in range(1, 15)); y = y + rnd(len(t), 16) * .05
    F1 = np.interp(k, [0, .2, .6, 1], [500, 900, 1250, 700]); F2 = np.interp(k, [0, .25, .6, 1], [1400, 2900, 2300, 1300]); out = np.zeros(len(t)); B = 1024; w = np.hanning(B)
    for i in range(0, len(t) - B, B // 2): s = y[i:i + B]; out[i:i + B] += (filt(s, [F1[i] * .7, F1[i] * 1.35], 'bp', 1) + .8 * filt(s, [F2[i] * .85, F2[i] * 1.2], 'bp', 1)) * w
    return out / (np.abs(out).max() + 1e-9) * np.minimum(t / .05, 1) * np.minimum((d - t) / .10, 1) * .7

# ---------------------------------------------------------------- mixer
def verb_ir(d=1.6, bright=4000, seed=20):
    t = T(d); a = filt(rnd(len(t), seed), bright) * np.exp(-t * 5.2 / d); b = filt(rnd(len(t), seed + 1), bright) * np.exp(-t * 5.2 / d); return np.stack([a, b]) / np.sqrt((a ** 2).sum())
# The page's own background track. While this file exists it is the music of every film.
TRACK = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'background.mp3')
TRACK_RMS = .18                                                   # its level in the music bus, before render()'s music gain
def load_track(path=TRACK):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.float32).reshape(-1, 2).T.astype(float)
    y = y[:, :np.nonzero(np.abs(y).max(0) > .01)[0][-1] + 1]       # drop the silent tail
    return y * TRACK_RMS / (np.sqrt((y ** 2).mean()) + 1e-9)
class Mixer:
    def __init__(s, dur, loop=True):
        s.dur, s.loop = dur, loop; s.n = int(round(dur * SR)); s.bus = {k: np.zeros((2, s.n + SR * 6)) for k in ('music', 'sfx', 'voice', 'verb')}
        s.track = os.path.exists(TRACK)
        if s.track:
            y = load_track(); y = np.tile(y, (1, s.n // y.shape[1] + 1))[:, :s.n]; f = int(.02 * SR); r = np.linspace(0, 1, f); y[:, :f] *= r; y[:, -f:] *= r[::-1]; s.bus['music'][:, :s.n] = y
    def add(s, y, at, gain=1.0, pan=0.0, bus='sfx', send=0.0):
        if bus == 'music' and s.track: return                      # synth music is replaced by the track; gate() still cuts and muffles it
        i = int(round(at * SR)); 
        if i < 0: y = y[-i:]; i = 0
        y = y[:s.bus[bus].shape[1] - i]; g = np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)]) * 1.414 * gain
        st = y[None] * g[:, None] if y.ndim == 1 else y * gain; s.bus[bus][:, i:i + st.shape[1]] += st
        if send: s.bus['verb'][:, i:i + st.shape[1]] += st * send
    def gate(s, a, b, level=0.0, bus='music', fade=.03, lp=None):
        """Pull a bus down between a and b seconds. level 0 = the silence before the punchline. lp = also muffle it."""
        i, j, f = int(a * SR), int(b * SR), int(fade * SR); g = np.ones(s.bus[bus].shape[1]); g[i:j] = level; k = np.hanning(2 * f + 1)
        g = np.convolve(np.pad(g, f, 'edge'), k / k.sum(), 'valid')
        if lp: s.bus[bus][:, i:j] = np.stack([filt(c, lp) for c in s.bus[bus][:, i:j]])
        s.bus[bus] *= g
    def render(s, voice=2.0, music=.62, sfx=.62, duck=.45, lufs_rms=.19):
        v = s.bus['voice'] * voice; e = np.abs(v).max(0); w = int(.12 * SR); e = np.convolve(e, np.ones(w) / w, 'same'); d = 1 - duck * np.clip(e / (.10), 0, 1)
        ir = verb_ir(); wet = np.stack([fftconvolve(s.bus['verb'][c], ir[c])[:v.shape[1]] for c in (0, 1)])
        out = v + (s.bus['music'] * music) * d + (s.bus['sfx'] * sfx + wet * .5) * (1 - (1 - d) * .45)
        if s.loop: tail = out[:, s.n:]; m = min(tail.shape[1], s.n); out = out[:, :s.n].copy(); out[:, :m] += tail[:, :m]       # tails wrap round, so the loop has no seam
        else: out = out[:, :s.n]
        out *= lufs_rms / (np.sqrt((out ** 2).mean()) + 1e-9); a = np.abs(out).max(0); w = int(.004 * SR)               # soft peak limiter
        from scipy.ndimage import maximum_filter1d, uniform_filter1d
        g = uniform_filter1d(np.minimum(1, .93 / np.maximum(maximum_filter1d(a, w * 2), 1e-9)), w); return np.clip(out * g, -.97, .97)

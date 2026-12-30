"""What happens after the 3D render: bloom, grade, impact frames, speed lines and captions. numpy + OpenCV + Pillow."""
import math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
def _k(x): return min(1.0, max(0.0, x))

# ---------------------------------------------------------------- picture
def bloom(a, amount=.5, thr=.80):
    h, w = a.shape[:2]; s = cv2.resize(a, (w // 4, h // 4), interpolation=cv2.INTER_AREA); l = s.max(2, keepdims=True); s = s * np.clip((l - thr) / (1 - thr), 0, 1); b = 0
    for r, g in ((3, .5), (9, .35), (26, .3)): b = b + cv2.GaussianBlur(s, (0, 0), r * w / 720) * g
    return 1 - (1 - np.clip(a, 0, 1)) * (1 - np.clip(cv2.resize(b, (w, h)) * amount, 0, 1))
def grade(a, sat=1.04, contrast=1.06, lift=(.012, .004, .030), warm=(1.02, 1.0, .985)):
    a = a * np.array(warm, np.float32); l = (a * [.2126, .7152, .0722]).sum(2, keepdims=True); a = l + (a - l) * sat; a = np.clip(a, 0, 1); a = a + (a * a * (3 - 2 * a) - a) * (contrast - 1) * 3; return a * (1 - np.array(lift, np.float32)) + np.array(lift, np.float32)
_v = {}
def vignette(a, k=.30):
    h, w = a.shape[:2]
    if (h, w) not in _v: y, x = np.mgrid[0:h, 0:w]; r = np.hypot((x / w - .5) * 1.25, (y / h - .5)); _v[(h, w)] = np.clip((r - .32) / .5, 0, 1).astype(np.float32)[..., None] ** 1.6
    return a * (1 - k * _v[(h, w)])
def zoom_blur(a, k, c=(.5, .5), n=9):
    h, w = a.shape[:2]; o = np.zeros_like(a)
    for i in range(n): s = 1 + k * i / n; M = np.float32([[s, 0, c[0] * w * (1 - s)], [0, s, c[1] * h * (1 - s)]]); o += cv2.warpAffine(a, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
    return o / n
def ink(a, invert=True, tint=(.05, .06, .16), line=(1, .96, .86), keep=.0, thick=1):
    """An impact frame: the picture turned into a white-on-black drawing (or black on white) for 1 to 4 frames."""
    g = cv2.cvtColor((np.clip(a, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY); g = cv2.bilateralFilter(g, 7, 40, 7); e = cv2.Canny(g, 40, 110); th = max(1, round(thick * a.shape[1] / 480)); e = cv2.dilate(e, np.ones((th, th), np.uint8)); e = cv2.GaussianBlur(e.astype(np.float32) / 255, (0, 0), .7)[..., None]; e = np.clip(e * 1.5, 0, 1)
    post = (np.floor(g / 255 * 3) / 3)[..., None] * .22; T, L = np.array(tint, np.float32), np.array(line, np.float32)
    o = (T + post * L * .5) * (1 - e) + L * e if invert else (np.array([1., .97, .91]) - (.22 - post) * .45) * (1 - e) + T * .6 * e
    return (o * (1 - keep) + a * keep).astype(np.float32)
def speedlines(a, k, seed=0, c=(.5, .45), color=(1, 1, 1), n=70, inner=.34):
    h, w = a.shape[:2]; m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m); r = np.random.default_rng(seed); R = math.hypot(w, h)
    for _ in range(n):
        t = r.uniform(0, 2 * math.pi); i = R * inner * r.uniform(.85, 1.6); q = r.uniform(.002, .011); x, y = c[0] * w, c[1] * h; d.polygon([(x + i * math.cos(t), y + i * math.sin(t)), (x + R * math.cos(t - q), y + R * math.sin(t - q)), (x + R * math.cos(t + q), y + R * math.sin(t + q))], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(w / 900)), np.float32)[..., None] / 255 * k; return a * (1 - m) + np.array(color, np.float32) * m
def motion_blur(prev, cur, nxt, shutter=.5, n=9, cap=.09):
    """Smear each pixel along the way it is moving, measured from the neighbouring frames (DIS optical flow)."""
    h, w = cur.shape[:2]; q = 360 / w; g = lambda i: cv2.resize(cv2.cvtColor((np.clip(i, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY), None, fx=q, fy=q, interpolation=cv2.INTER_AREA); D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); c = g(cur); F = []
    if nxt is not None: F.append(D.calc(c, g(nxt), None))
    if prev is not None: F.append(-D.calc(c, g(prev), None))
    if not F: return cur
    f = sum(F) / len(F); f = cv2.GaussianBlur(f, (0, 0), 3) / q; m = np.hypot(f[..., 0], f[..., 1])
    if np.percentile(m, 99.5) < 1.2: return cur
    f *= np.minimum(1, cap * w / np.maximum(m, 1e-6))[..., None]; f = cv2.resize(f, (w, h)) * shutter; y, x = np.mgrid[0:h, 0:w].astype(np.float32); o = np.zeros_like(cur)
    for i in range(n): k = i / (n - 1) - .5; o += cv2.remap(cur, x + f[..., 0] * k, y + f[..., 1] * k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return o / n
def shift(a, dx, dy, s=1.0):
    h, w = a.shape[:2]; return cv2.warpAffine(a, np.float32([[s, 0, dx * w + w * (1 - s) / 2], [0, s, dy * h + h * (1 - s) / 2]]), (w, h), borderMode=cv2.BORDER_REFLECT)
def chroma(a, k):
    if k <= 0: return a
    o = a.copy(); w = a.shape[1]; d = max(1, int(k * w)); o[:, d:, 0] = a[:, :-d, 0]; o[:, :-d, 2] = a[:, d:, 2]; return o

# ---------------------------------------------------------------- captions
_f = {}
def font(px, italic=False, weight=800):
    k = (px, italic, weight)
    if k not in _f:
        f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'Alegreya-Italic.ttf' if italic else 'Alegreya.ttf'), px)
        try: f.set_variation_by_axes([weight])
        except Exception: pass
        _f[k] = f
    return _f[k]
GOLD = ((255, 246, 214), (246, 196, 92)); WHITE = ((255, 255, 255), (222, 226, 244))
def _word(txt, px, italic, cols, W):
    """One word with a vertical metal gradient, a dark outline and a soft shadow."""
    f = font(px, italic); st = max(2, round(px * .055)); b = f.getbbox(txt, stroke_width=st); pad = round(px * .35); w, h = b[2] - b[0] + 2 * pad, round(px * 1.35) + 2 * pad; o = (pad - b[0], pad)
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).text(o, txt, font=f, fill=255); s = Image.new('L', (w, h), 0); ImageDraw.Draw(s).text(o, txt, font=f, fill=255, stroke_width=st); sh = Image.new('L', (w, h), 0); sh.paste(s, (0, round(px * .07))); sh = sh.filter(ImageFilter.GaussianBlur(px * .10))
    g = np.linspace(0, 1, h)[:, None, None]; g = np.clip((g * h - pad - px * .30) / (px * .75), 0, 1); c = np.array(cols[0]) * (1 - g) + np.array(cols[1]) * g; fill = Image.fromarray(np.broadcast_to(c, (h, w, 3)).astype(np.uint8)); im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    im.paste((10, 6, 22, 255), (0, 0), sh.point(lambda v: int(v * .75))); base = Image.new('RGBA', (w, h), (0, 0, 0, 0)); base.paste((18, 12, 34, 255), (0, 0), s); im = Image.alpha_composite(im, base); top = Image.new('RGBA', (w, h), (0, 0, 0, 0)); top.paste(fill, (0, 0), m); return Image.alpha_composite(im, top), w - 2 * pad, pad
class Caption:
    """lines = rows of words. *word* = big and gold. style: say (serif), shout (capitals, bigger), whisper (italic).
    Words appear as they are spoken, each with a tiny pop."""
    def __init__(s, words, times, t0, t1, rows, style='say', y=.74, size=1.0): s.words, s.times, s.t0, s.t1, s.rows, s.style, s.y, s.size, s.cache = words, times, t0, t1, rows, style, y, size, {}
    def draw(s, im, t):
        if not s.t0 <= t < s.t1: return im
        W, H = im.size; base = W * {'say': .078, 'shout': .096, 'whisper': .070}[s.style] * s.size; it = s.style == 'whisper'; i = 0; rows = []; tot = 0
        for r in s.rows:
            row = []
            for w in r:
                big = w.startswith('*'); tx = w.strip('*'); tx = tx.upper() if s.style == 'shout' or big and s.style != 'whisper' else tx; px = round(base * (1.38 if big else 1)); k = (tx, px, W)
                if k not in s.cache: s.cache[k] = _word(tx, px, it, GOLD if big or s.style == 'shout' else WHITE, W)
                row.append((s.cache[k], px, s.times[min(i, len(s.times) - 1)])); i += 1
            wd = sum(c[1] for c, _, _ in row) + base * .26 * (len(row) - 1); k = min(1, W * .90 / wd); rows.append((row, wd, k, max(p for _, p, _ in row))); tot += rows[-1][3] * .98
        y = H * s.y - tot / 2
        for row, wd, k, rh in rows:
            x = W / 2 - wd * k / 2
            for (c, w, pad), px, tw in row:
                q = t - tw + (9 if tw <= 0 else 0)          # words timed at 0 are simply there
                if q >= -.001:
                    z = k * (1 + .16 * math.exp(-q * 26)); al = _k(.45 + q * 9) * _k((s.t1 - t) / .06 + .2); g = c if abs(z - 1) < .01 else c.resize((max(1, round(c.width * z)), max(1, round(c.height * z))), Image.LANCZOS)
                    if al < .99: g = g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * al)))
                    cx, cy = x + w * k / 2, y + rh - px * .52; im.paste(g, (round(cx - g.width / 2), round(cy - (pad + px * .56) * z)), g)
                x += w * k + base * .26 * k
            y += rh * .98
        return im

def finish(a, t, fx, caps):
    """a = float RGB 0..1 straight from the renderer. fx = list of (kind, t0, t1, settings) from the film."""
    def on(kind): return [(q, _k((t - x) / max(y - x, 1e-6))) for k, x, y, q in fx if k == kind and x <= t < y]
    for q, k in on('shake'): e = (1 - k) ** 2 * q.get('amp', .02); f = round(t * 24); a = shift(a, e * math.sin(f * 2.4), e * .6 * math.cos(f * 3.1), 1 + e * 1.6)
    for q, k in on('zoom'): a = zoom_blur(a, q.get('amp', .12) * (1 - k), q.get('c', (.5, .5)))
    a = bloom(a.astype(np.float32)); a = grade(a); 
    for q, k in on('lines'): a = speedlines(a, q.get('amp', .8) * (1 - k * .6), round(t * 12), q.get('c', (.5, .45)), q.get('color', (1, 1, 1)))
    for q, k in on('ink'): a = ink(a, q.get('invert', True), keep=q.get('fade', 0) * k, thick=q.get('thick', 1), tint=q.get('tint', (.05, .06, .16)))
    for q, k in on('chroma'): a = chroma(a, q.get('amp', .006) * (1 - k))
    for q, k in on('flash'): c = np.array(q.get('color', (1, 1, 1)), np.float32); a = a * (1 - (1 - k) ** 1.5 * q.get('amp', 1)) + c * (1 - k) ** 1.5 * q.get('amp', 1)
    for q, k in on('dark'): a = a * (1 - q.get('amp', .5) * math.sin(math.pi * k))
    a = vignette(a); im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))
    for c in caps: im = c.draw(im, t)
    return im

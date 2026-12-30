"""Turns a films/<slug>/film.py into frames, sound and an mp4. Every frame is a pure function of time, so any frame can be
rendered alone, a stopped render resumes, and shots can be split between machines."""
import importlib.util, json, math, os, subprocess, sys, time
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class Shot:
    def __init__(s, id_, f0, f1, build, about): s.id, s.f0, s.f1, s.build, s.about = id_, f0, f1, build, about

class Film:
    """frames = total length at fps. Cuts are frame numbers: with 17 frames to the beat, cut on multiples of 17 (or 8.5)."""
    def __init__(s, slug, frames, fps=24, size=(720, 1280)):
        s.slug, s.frames, s.fps, s.size = slug, frames, fps, size; s.dur = frames / fps; s.dir = os.path.join(ROOT, 'films', slug); s.shots, s.fx, s.caps, s.vo, s.sound_fn = [], [], [], {}, None
        p = os.path.join(s.dir, 'voice', 'voice.json'); s.V = json.load(open(p)) if os.path.exists(p) else {}; s._e = {}
    def shot(s, id_, f0, f1):
        def d(fn): s.shots.append(Shot(id_, f0, f1, fn, (fn.__doc__ or '').strip())); return fn
        return d
    def sound(s, fn): s.sound_fn = fn; return fn
    # ---- voice: say() puts a line on the timeline; everything else asks when a word is spoken
    def say(s, line, at, rows=None, style='say', y=.78, size=1.0, hold=.25, until=None, gain=1.0, pan=0.0, send=0.0):
        v = s.V.get(line)
        if not v: raise SystemExit(f'No voice for {line}. Run: python town.py voice {s.slug}')
        s.vo[line] = dict(at=at, dur=v['dur'], gain=gain, pan=pan, send=send, who=v['who'])
        if rows is not False:
            from .post import Caption
            rows = rows or [v['text'].split()]; n = sum(map(len, rows)); w = [at + x[1] for x in v['words']]
            if len(w) != n: w = [at + v['dur'] * i / n for i in range(n)]
            w[0] = min(w[0], at + .02)
            if at < .3: w[:len(rows[0])] = [0] * len(rows[0])        # the hook caption is already there on frame 0
            s.caps.append(Caption([x for r in rows for x in r], w, 0 if at < .3 else w[0], until or at + v['dur'] + hold, rows, style, y, size))
    def word(s, line, k): v = s.V[line]; return s.vo[line]['at'] + v['words'][k][1]
    def end(s, line): return s.vo[line]['at'] + s.vo[line]['dur']
    def loud(s, line, t):
        """0..1: how loud this line is right now."""
        if line not in s._e:
            y, sr = read_wav(os.path.join(s.dir, 'voice', line + '.wav')); h = sr // 48; e = np.array([np.sqrt((y[i:i + h * 2] ** 2).mean()) for i in range(0, len(y), h)]); s._e[line] = e / (np.percentile(e, 95) + 1e-9)
        i = int((t - s.vo[line]['at']) * 48); e = s._e[line]; return float(e[i]) if 0 <= i < len(e) else 0.0
    def lips(s, line, t, rest='rest', loud=False):
        """The mouth shape for time t: pass it to face.set(mouth=...)."""
        a = s.loud(line, t + .02)
        if a < .13: return rest
        k = int(t * 12) % 2
        if loud: return 'mid' if a < .35 else ('open' if a < .6 else ('shout' if k or a > .95 else 'wide'))
        return 'small' if a < .42 else ('mid' if a < .75 or k else 'open')
    def effect(s, kind, f0, n, **q): s.fx.append((kind, f0 / s.fps, (f0 + n) / s.fps, q))
    def at(s, f): return f / s.fps

def read_wav(p):
    import wave
    w = wave.open(p); sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth(); b = w.readframes(w.getnframes())
    if sw != 2: raise SystemExit(p + ' must be a 16-bit wav')
    y = np.frombuffer(b, '<i2').astype(np.float64) / 32768; return (y.reshape(-1, ch).mean(1) if ch > 1 else y), sr

class Stage:
    """What a shot gets to work with: the tracker, the camera and light helpers."""
    def __init__(s, film):
        from . import core, render, world
        s.film, s.T = film, core.Track(); s.cam = render.Cam(); s.cam.track(s.T); s.w = world
    def portrait(s, p, side=1, key=150, rim=260, key_color='#fff3e6', rim_color='#ff8ad8', back='#7aa8ff', front=-1, k=1.0):
        """The house light: soft neutral key from the front, pink rim from behind, cool kicker on the other side.
        p = the face. front -1 when the face looks at -Y, +1 when it looks at +Y. k = size of the character."""
        x, y, z = p; f = front
        s.w.lamp((x + 2.4 * side * k, y + f * 3.4 * k, z + 1.5 * k), p, key_color, key * k * k, 2.2 * k); s.w.lamp((x - 2.4 * side * k, y - f * 2.4 * k, z + 1.8 * k), p, rim_color, rim * k * k, 1.6 * k); s.w.lamp((x + 2.6 * side * k, y - f * 2.0 * k, z + .6 * k), p, back, rim * .55 * k * k, 1.4 * k)

def load(slug):
    slug = os.path.basename(os.path.normpath(slug)); p = os.path.join(ROOT, 'films', slug, 'film.py')
    if not os.path.exists(p): raise SystemExit('No film at ' + p)
    sys.path.insert(0, ROOT); sp = importlib.util.spec_from_file_location('film_' + slug.replace('-', '_'), p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.FILM

def build(F, sh, quality):
    from . import core, render
    core.reset(); sc = render.setup(quality, F.fps, F.size); st = Stage(F); pose = sh.build(st); st.T.bake(lambda t: pose(t - sh.f0 / F.fps, t), sh.f0, sh.f1, F.fps); return sc

def raw_dir(F, q): d = os.path.join(F.dir, 'build', q); os.makedirs(d, exist_ok=True); return d
class quiet:
    """Blender prints a line per sample; keep the log readable."""
    def __enter__(s): sys.stdout.flush(); s.o = os.dup(1); s.e = os.dup(2); n = os.open(os.devnull, os.O_WRONLY); os.dup2(n, 1); os.dup2(n, 2)
    def __exit__(s, *a): os.dup2(s.o, 1); os.dup2(s.e, 2); os.close(s.o); os.close(s.e)

def frames(F, quality='final', want=None, shots=None, force=False, log=True, part=None):
    """Render raw frames (only the missing ones). part=(i, n) renders every n-th frame, so n machines can share a film."""
    from . import render
    d = raw_dir(F, quality); t0 = time.time(); n = 0
    for sh in F.shots:
        if shots and sh.id not in shots: continue
        fs = [f for f in range(sh.f0, sh.f1) if (want is None or f in want) and (part is None or f % part[1] == part[0]) and (force or not os.path.exists(f'{d}/{f:05d}.jpg'))]
        if not fs: continue
        with quiet(): build(F, sh, quality)
        for f in fs:
            tmp = f'{d}/_{os.getpid()}.jpg'
            with quiet(): render.still(tmp, f)
            os.replace(tmp, f'{d}/{f:05d}.jpg'); n += 1
        if log: print(f'{sh.id}: {len(fs)} frames, {time.time() - t0:.0f}s so far', flush=True)
    return d, n

def _raw(F, d, f):
    import cv2
    p = f'{d}/{f:05d}.jpg'; a = cv2.imread(p) if os.path.exists(p) else None
    return None if a is None else cv2.cvtColor(a, cv2.COLOR_BGR2RGB).astype(np.float32) / 255
def finished(F, d, f):
    import cv2
    from .post import finish, motion_blur
    a = _raw(F, d, f)
    if a is None: raise SystemExit(f'Frame {f} is missing in {d}: run render again, it only makes what is missing')
    if not d.endswith('max'): sh = next(x for x in F.shots if x.f0 <= f < x.f1); a = motion_blur(_raw(F, d, f - 1) if f > sh.f0 else None, a, _raw(F, d, f + 1) if f + 1 < sh.f1 else None)
    W, H = F.size
    if a.shape[1] < W and d.endswith('final'): a = cv2.resize(a, (W, H), interpolation=cv2.INTER_LANCZOS4).clip(0, 1)
    return finish(a, f / F.fps, F.fx, F.caps)

def audio(F, out=None):
    from . import sound as Z
    from scipy.signal import resample_poly
    import wave
    M = Z.Mixer(F.dur)
    for l, v in F.vo.items(): y, sr = read_wav(os.path.join(F.dir, 'voice', l + '.wav')); g = math.gcd(sr, Z.SR); M.add(resample_poly(y, Z.SR // g, sr // g), v['at'], v['gain'], v['pan'], 'voice', v['send'])
    y = F.sound_fn(M) if F.sound_fn else None; y = M.render() if y is None else y; out = out or os.path.join(F.dir, 'build', 'sound.wav'); os.makedirs(os.path.dirname(out), exist_ok=True)
    w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(Z.SR); w.writeframes((y.T * 32767).astype('<i2').tobytes()); w.close(); return out

def encode(F, quality='final', out=None):
    d = raw_dir(F, quality); wav = audio(F); out = out or os.path.join(F.dir, F.slug + ('' if quality == 'final' else '-' + quality) + '.mp4'); im = finished(F, d, 0); W, H = im.size; W2, H2 = W // 2 * 2, H // 2 * 2; tmp = out[:-4] + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(F.fps), '-i', '-', '-i', wav, '-vf', f'crop={W2}:{H2}:0:0' + (',scale=1080:1920:flags=lanczos' if quality in ('final', 'max') else ''), '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-t', f'{F.dur:.4f}', tmp], stdin=subprocess.PIPE)
    for f in range(F.frames): p.stdin.write(finished(F, d, f).tobytes())
    p.stdin.close()
    if p.wait(): raise SystemExit('ffmpeg failed')
    os.replace(tmp, out); return out

def sheet(F, quality='preview', per=None, times=None, cols=8):
    """A contact sheet of finished frames: how you check a film before you pay for the full render."""
    from PIL import Image, ImageDraw
    fs = sorted({min(F.frames - 1, int(round(t * F.fps))) for t in times}) if times else sorted({sh.f0 + int((sh.f1 - 1 - sh.f0) * k / ((per or 3) - 1)) for sh in F.shots for k in range(per or 3)})
    d, _ = frames(F, quality, set(fs), log=False); ims = [finished(F, d, f) for f in fs]; w = 270 if len(fs) > 6 else 540; h = int(w * F.size[1] / F.size[0]); c = min(cols, len(fs)); R = math.ceil(len(fs) / c); o = Image.new('RGB', (c * w, R * h))
    for i, (f, im) in enumerate(zip(fs, ims)): im = im.resize((w, h), Image.LANCZOS); ImageDraw.Draw(im).text((6, 6), f'{next(s.id for s in F.shots if s.f0 <= f < s.f1)} {f / F.fps:.2f}s', fill='yellow'); o.paste(im, (i % c * w, i // c * h))
    p = os.path.join(F.dir, 'build', 'sheet.jpg' if not times else 'stills.jpg'); o.save(p, quality=90); return p

def check(F):
    """Rules that can be measured. FIX = must change. LOOK = judge it yourself."""
    bad = []; say = lambda k, m: (bad.append(k), print(k, m)); S = F.shots
    if S[0].f0 != 0 or S[-1].f1 != F.frames or any(a.f1 != b.f0 for a, b in zip(S, S[1:])): say('FIX', 'shots leave a gap or overlap')
    if not 14 <= F.dur <= 62: say('LOOK', f'{F.dur:.1f}s long: the format works from 15 to 60 seconds')
    avg = F.dur / len(S)
    if avg > 2.3: say('LOOK', f'average shot {avg:.1f}s: the references cut every 1.2 to 2.2s')
    for s in S:
        if (s.f1 - s.f0) / F.fps > 4: say('LOOK', f'{s.id} runs {(s.f1 - s.f0) / F.fps:.1f}s without a cut')
    vs = sorted(F.vo.items(), key=lambda x: x[1]['at'])
    if not vs or vs[0][1]['at'] > .4: say('FIX', 'nobody speaks in the first 0.4s: the hook line must start at once')
    for (a, x), (b, y) in zip(vs, vs[1:]):
        if x['at'] + x['dur'] > y['at'] + .08: say('FIX', f'{a} still talking when {b} starts')
    if vs and vs[-1][1]['at'] + vs[-1][1]['dur'] > F.dur + .02: say('FIX', 'the last line runs past the end')
    if vs and F.dur - (vs[-1][1]['at'] + vs[-1][1]['dur']) > .8: say('LOOK', 'more than 0.8s after the last line: the loop will feel like an ending')
    for l, v in F.V.items():
        if l in F.vo and v['heard'] < .8: say('LOOK', f'{l}: the recogniser heard something else, listen to it')
        if l not in F.vo: say('LOOK', f'{l} is recorded but never used')
    if not any(k == 'ink' for k, *_ in F.fx): say('LOOK', 'no impact frame: the big hit usually gets 2 to 8 of them')
    d = raw_dir(F, 'preview'); frames(F, 'preview', {0, F.frames - 1}, log=False); import cv2
    a, b = (cv2.GaussianBlur(cv2.resize(cv2.imread(f'{d}/{f:05d}.jpg'), (45, 80)), (0, 0), 2).astype(float) for f in (0, F.frames - 1)); df = np.abs(a - b).mean(); print(f'loop seam: {df:.1f} (under 14 is invisible)')
    if df > 14: say('LOOK', 'last frame does not match the first: the loop will jump')
    if a.mean() < 45: say('FIX', 'the first frame is too dark for a phone')
    print('ok' if not bad else f'{bad.count("FIX")} to fix, {bad.count("LOOK")} to look at'); return bad.count('FIX')

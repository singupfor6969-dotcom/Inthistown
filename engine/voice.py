"""Voices from open models that run on your own machine. No API key, no cost.

  qwen    Qwen3-TTS (github.com/QwenLM/Qwen3-TTS, Apache-2.0). Each character's voice was designed once from a written
          description; every new line is cloned from that one reference clip, so a character sounds the same in every episode.
  kokoro  Kokoro-82M through kokoro-onnx (Apache-2.0 / MIT). Small and quick, but it reads more than it acts. A fallback.

Every line is made several times, checked by speech recognition (faster-whisper, MIT), and the take that says the right
words with the most life wins. Word times go into voice/voice.json: captions, lips and cuts all hang on them."""
import json, os, re, sys, difflib
import numpy as np, soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAST = os.path.join(ROOT, 'cast', 'voices.json')
KOKORO = {'tobi': ('am_michael', .92), 'baron': ('bm_george', 1.0), 'nella': ('af_bella', 1.08), 'collector': ('bm_lewis', 1.1)}
_m = {}

def _qwen(kind):
    if kind not in _m:
        import torch
        from qwen_tts import Qwen3TTSModel
        _m.clear(); gpu = torch.cuda.is_available()
        _m[kind] = Qwen3TTSModel.from_pretrained(f'Qwen/Qwen3-TTS-12Hz-1.7B-{kind}', device_map='cuda:0' if gpu else 'cpu', dtype=torch.bfloat16)
    return _m[kind]

_w = {}
def hear(path):
    """Words and times, as a listener hears them."""
    from faster_whisper import WhisperModel
    import librosa
    if 'm' not in _w: _w['m'] = WhisperModel('small.en', compute_type='int8')
    y, _ = librosa.load(path, sr=16000); seg, _ = _w['m'].transcribe(y.astype('float32'), word_timestamps=True)
    return [(w.word.strip(), float(w.start), float(w.end)) for s in seg for w in (s.words or [])]

norm = lambda s: re.sub(r'[^a-z ]', '', s.lower().replace('’', "'").replace('-', ' ')).split()
def match(text, words): return difflib.SequenceMatcher(None, norm(text), [n for w in words for n in norm(w[0])]).ratio()

def pitch(y, sr):
    import librosa
    f, ok, _ = librosa.pyin(y.astype('float32'), fmin=55, fmax=600, sr=sr); f = f[ok & ~np.isnan(f)]; return float(np.median(f)) if len(f) else 0.0

def trim(y, sr, db=-38, pad=.04):
    e = np.abs(y); hop = int(.01 * sr); r = np.array([e[i:i + hop].max() for i in range(0, len(e), hop)]); ok = np.where(r > r.max() * 10 ** (db / 20))[0]
    a, b = max(0, int((ok[0] * hop) - pad * sr)), min(len(y), int((ok[-1] + 1) * hop + pad * 2 * sr)); return y[a:b]

def treat(y, sr, fx):
    """Pitch, weight, grit and a little room, so voices sit in the scene."""
    import librosa
    from scipy.signal import butter, sosfilt, fftconvolve
    y = y.astype(np.float64)
    if fx.get('pitch'): y = librosa.effects.pitch_shift(y.astype(np.float32), sr=sr, n_steps=fx['pitch']).astype(np.float64)
    y = sosfilt(butter(2, 65, 'hp', fs=sr, output='sos'), y)
    if fx.get('low'): y = y + sosfilt(butter(2, 220, 'lp', fs=sr, output='sos'), y) * (10 ** (fx['low'] / 20) - 1)
    y = y + sosfilt(butter(2, 3800, 'hp', fs=sr, output='sos'), y) * .25
    y /= np.abs(y).max() + 1e-9
    if fx.get('drive'): y = np.tanh(y * fx['drive']) / np.tanh(fx['drive'])
    if fx.get('room'):
        n = int(.5 * sr); ir = np.random.default_rng(1).normal(size=n) * np.exp(-np.arange(n) / sr * 11); ir[0] = 0
        ir = sosfilt(butter(1, 3200, 'lp', fs=sr, output='sos'), ir); w = fftconvolve(y, ir / np.sqrt((ir ** 2).sum()))[:len(y) + n // 2]; y = np.pad(y, (0, len(w) - len(y))) + w * fx['room']
    act = y[np.abs(y) > .05 * np.abs(y).max()]; y = y * (.17 / (np.sqrt((act ** 2).mean()) + 1e-9)) * fx.get('gain', 1); pk = np.abs(y).max()
    return np.tanh(y / .95) * .95 if pk > .95 else y

def design(names=None, takes=2, force=False):
    """Invent the permanent voice of a character from its description. Done once; the clip is kept in cast/voices/."""
    V = json.load(open(CAST))
    for n, v in V.items():
        out = os.path.join(ROOT, 'cast', 'voices', n + '.wav')
        if (names and n not in names) or (os.path.exists(out) and not force): continue
        best = None
        for k in range(takes):
            w, sr = _qwen('VoiceDesign').generate_voice_design(text=v['ref'], language='English', instruct=v['design']); y = trim(np.asarray(w[0], dtype=np.float32), sr)
            sf.write(out + '.tmp.wav', y, sr); s = match(v['ref'], hear(out + '.tmp.wav')); hz_ = pitch(y, sr); s -= max(0, hz_ - v['max_hz']) / 150 if v.get('max_hz') else 0; print(f'design {n} take {k}: score {s:.2f}, {len(y) / sr:.1f}s, {hz_:.0f} Hz', flush=True)
            if best is None or s > best[0]: best = (s, y, sr)
        os.remove(out + '.tmp.wav'); sf.write(out, best[1], best[2])

def speak(film, engine='qwen', takes=3, only=None):
    d = os.path.join(film, 'voice'); os.makedirs(d, exist_ok=True); V = json.load(open(CAST)); S = json.load(open(os.path.join(film, 'script.json')))
    jp = os.path.join(d, 'voice.json'); J = json.load(open(jp)) if os.path.exists(jp) else {}
    for l in S['lines']:
        i, who, text = l['id'], l['who'], l['text']; f = os.path.join(d, i + '.wav')
        if only and i not in only: continue
        if not only and i in J and J[i]['text'] == text and J[i]['who'] == who and os.path.exists(f): continue
        best = None
        for k in range(takes):
            if engine == 'kokoro':
                y, sr = _kokoro(who, text); 
            else:
                w, sr = _qwen('Base').generate_voice_clone(text=l.get('say', text), language='English', ref_audio=os.path.join(ROOT, 'cast', 'voices', who + '.wav'), ref_text=V[who]['ref'], max_new_tokens=int(12.5 * (2.5 + len(text) * .16))); y = np.asarray(w[0], dtype=np.float32)
            if len(y) < sr * .15: continue
            y = trim(y, sr); sf.write(f + '.tmp.wav', y, sr); W = hear(f + '.tmp.wav'); s = match(text, W); dur = len(y) / sr; want = .25 + .075 * len(text)
            hz_ = pitch(y, sr); score = s * 2 - (max(0, hz_ - V[who]['max_hz']) / 120 if V[who].get('max_hz') else 0) - abs(np.log(dur / want)) * .35 + min(float(np.std(np.abs(y)) / (np.mean(np.abs(y)) + 1e-9)), 2) * .1
            print(f'{i} {who} take {k}: "{" ".join(w[0] for w in W)}" words {s:.2f} {dur:.2f}s {hz_:.0f} Hz', flush=True)
            if best is None or score > best[0]: best = (score, y, sr, s)
            if engine == 'kokoro': break
        fx = {**V[who]['fx'], **l.get('fx', {})}; y = treat(best[1], best[2], fx); sf.write(f, y, best[2]); os.path.exists(f + '.tmp.wav') and os.remove(f + '.tmp.wav')
        dur = round(min(len(y), np.where(np.abs(y) > .05 * np.abs(y).max())[0][-1] + .05 * best[2]) / best[2], 3)      # speech only, not the room tail
        J[i] = {'who': who, 'text': text, 'file': i + '.wav', 'dur': dur, 'words': words_for(text, hear(f), dur, y, best[2]), 'heard': round(best[3], 2), 'engine': engine}
        json.dump(J, open(jp, 'w'), indent=1)
    print('total', sum(v['dur'] for v in J.values()), 's of speech ->', jp)

def words_for(text, W, dur, y, sr):
    """Times for the words we wrote (not the words it thinks it heard)."""
    T = text.split(); e = np.abs(y); on = np.where(e > .08 * e.max())[0]; a, b = on[0] / sr, on[-1] / sr
    if len(W) == len(T): return [[t, round(max(a, w[1]) if k == 0 else w[1], 3), round(w[2], 3)] for k, (t, w) in enumerate(zip(T, W))]
    L = np.cumsum([0] + [len(t) + 1.5 for t in T]); L = a + L / L[-1] * (b - a); return [[t, round(float(L[k]), 3), round(float(L[k + 1]), 3)] for k, t in enumerate(T)]

def _kokoro(who, text):
    from kokoro_onnx import Kokoro
    if 'k' not in _m:
        c = os.path.join(ROOT, '.models'); os.makedirs(c, exist_ok=True)
        for n in ('kokoro-v1.0.onnx', 'voices-v1.0.bin'):
            p = os.path.join(c, n)
            if not os.path.exists(p):
                import urllib.request; print('downloading', n); urllib.request.urlretrieve('https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/' + n, p)
        _m['k'] = Kokoro(os.path.join(c, 'kokoro-v1.0.onnx'), os.path.join(c, 'voices-v1.0.bin'))
    v, s = KOKORO.get(who, ('am_michael', 1.0)); return _m['k'].create(text, voice=v, speed=s, lang='en-gb' if v[0] == 'b' else 'en-us')

if __name__ == '__main__':
    import argparse; p = argparse.ArgumentParser(); p.add_argument('cmd', choices=['design', 'speak']); p.add_argument('target', nargs='?'); p.add_argument('--engine', default='qwen'); p.add_argument('--takes', type=int, default=3); p.add_argument('--only', nargs='*'); p.add_argument('--force', action='store_true'); a = p.parse_args()
    design([a.target] if a.target else None, force=a.force) if a.cmd == 'design' else speak(a.target, a.engine, a.takes, a.only)

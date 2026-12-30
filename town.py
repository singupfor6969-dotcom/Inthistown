#!/usr/bin/env python3
"""In This Town: story in, finished vertical cartoon out. Code only.

  python town.py setup                      install everything (two private environments)
  python town.py new <slug>                 start a film from the template
  python town.py voice <film>               make the voices (always first)
  python town.py check <film>               measure the rules, compare first and last frame
  python town.py sheet <film> [--per 3]     contact sheet: look before you render
  python town.py stills <film> 1.2,3.4      single frames, bigger
  python town.py draft <film>               quick low-res video with sound
  python town.py render <film> [--shots S1 S2] [--frames-only]   the real thing; resumes if stopped
  python town.py audio <film>               only the soundtrack
  python town.py cast                       redraw the character sheet in cast/
"""
import argparse, os, shutil, subprocess, sys, warnings
warnings.filterwarnings('ignore'); R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, R); W = os.name == 'nt'
py = lambda v: os.path.join(R, v, 'Scripts' if W else 'bin', 'python' + ('.exe' if W else ''))
def run(*a): 
    if subprocess.call(list(a)): sys.exit(1)

def setup(novoice):
    if not shutil.which('ffmpeg'): print('! ffmpeg is missing. Install it first: https://ffmpeg.org (apt install ffmpeg / brew install ffmpeg / winget install ffmpeg)')
    if sys.version_info[:2] != (3, 13): sys.exit(f'Blender 5.3 needs Python 3.13 and this is {sys.version.split()[0]}. Run: uv python install 3.13, then start this with that Python.')
    for v, req, skip in (('.venv', 'requirements.txt', False), ('.venv-voice', 'requirements-voice.txt', novoice)):
        if skip: continue
        if not os.path.exists(py(v)): run(sys.executable, '-m', 'venv', os.path.join(R, v))
        run(py(v), '-m', 'pip', 'install', '-q', '-r', os.path.join(R, req))
    print('ready')

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('cmd'); p.add_argument('film', nargs='?'); p.add_argument('arg', nargs='?')
    p.add_argument('--per', type=int, default=3); p.add_argument('--shots', nargs='*'); p.add_argument('--quality'); p.add_argument('--part', help='i/n: only every n-th frame, for sharing a render between machines'); p.add_argument('--frames-only', action='store_true'); p.add_argument('--engine', default='qwen'); p.add_argument('--takes', type=int, default=3); p.add_argument('--only', nargs='*'); p.add_argument('--no-voice', action='store_true'); p.add_argument('--force', action='store_true')
    a = p.parse_args()
    if a.cmd == 'setup': return setup(a.no_voice)
    if a.cmd == 'new':
        d = os.path.join(R, 'films', a.film); shutil.copytree(os.path.join(R, 'films', '_template'), d); f = os.path.join(d, 'film.py'); s = open(f, encoding='utf-8').read().replace('_template', a.film); open(f, 'w', encoding='utf-8').write(s); return print('made', d)
    if a.cmd == 'voice':
        x = py('.venv-voice'); x = x if os.path.exists(x) else sys.executable; c = [x, os.path.join(R, 'engine', 'voice.py')]
        run(*c, 'design'); return run(*c, 'speak', os.path.join(R, 'films', os.path.basename(os.path.normpath(a.film))), '--engine', a.engine, '--takes', str(a.takes), *(['--only', *a.only] if a.only else []))
    v = py('.venv')
    if os.path.exists(v) and os.path.realpath(sys.prefix) != os.path.realpath(os.path.join(R, '.venv')): return run(v, *sys.argv)
    if a.cmd == 'cast':
        from engine.sheets import cast_sheet; return print(cast_sheet(a.quality or 'preview'))
    from engine import film as E
    F = E.load(a.film)
    if a.cmd == 'check': sys.exit(E.check(F))
    elif a.cmd == 'sheet': print(E.sheet(F, a.quality or 'preview', a.per))
    elif a.cmd == 'stills': print(E.sheet(F, a.quality or 'preview', times=[float(x) for x in a.arg.split(',')], cols=6))
    elif a.cmd == 'audio': print(E.audio(F))
    elif a.cmd in ('draft', 'render'):
        q = a.quality or ('draft' if a.cmd == 'draft' else 'final'); E.frames(F, q, shots=a.shots, force=a.force, part=tuple(int(x) for x in a.part.split('/')) if a.part else None)
        if not a.frames_only and not a.shots and not a.part: print(E.encode(F, q))
    else: p.print_help()
if __name__ == '__main__': main()

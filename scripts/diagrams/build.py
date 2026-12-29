"""Build or check the guide diagrams.

  python3 scripts/diagrams/build.py --check          rebuild all to a temp folder and compare with the live files
  python3 scripts/diagrams/build.py floor            build every drawing whose path contains "floor"
  python3 scripts/diagrams/build.py floor --preview  the same, and save a PNG of each at desktop and phone width
"""
import filecmp, os, pathlib, subprocess, sys, tempfile
sys.dont_write_bytecode=True
HERE=pathlib.Path(__file__).resolve().parent; LIVE=HERE.parents[1]/'public/images/guides'
flags={a for a in sys.argv[1:] if a.startswith('--')}; words=[a for a in sys.argv[1:] if not a.startswith('--')]
src=[p for p in sorted(HERE.glob('*/*.py')) if not words or any(w in str(p.relative_to(HERE)) for w in words)]
if not src: sys.exit('No drawing matches.')
if not words and '--check' not in flags: sys.exit(__doc__)
tmp=tempfile.mkdtemp(prefix='diagrams-'); env=dict(os.environ); bad=0
if '--check' in flags: env['DIAGRAM_OUT']=tmp
for p in src:
    r=subprocess.run([sys.executable,'-B',str(p)],env=env,capture_output=True,text=True); print((r.stdout+r.stderr).strip())
    if r.returncode or ' ok ' not in r.stdout or 'TEXT EDGE' in r.stdout: bad+=1
    f=pathlib.Path(p.parent.name)/(p.stem+'.svg')
    if '--check' in flags:
        same=(LIVE/f).exists() and filecmp.cmp(LIVE/f,pathlib.Path(tmp)/f,shallow=False); bad+=not same; print('   same as live' if same else '   DIFFERENT FROM LIVE')
    elif (LIVE/f).exists(): os.chmod(LIVE/f,0o664)
    if '--preview' in flags:
        sys.path.insert(0,str(HERE)); from svgd import shots
        svg=str((pathlib.Path(tmp) if '--check' in flags else LIVE)/f)
        for w in (900,343): shots([svg],f'{tmp}/{p.stem}-{w}.png',w); print(f'   preview {tmp}/{p.stem}-{w}.png')
sys.exit(f'{bad} problem(s)' if bad else 0)

"""Render ONLY the engine4 text/FX layer of a spec (transparent background) as a VP9-alpha .webm.
Usage: python3 make_overlay.py SPEC.json OUT.webm [--stills]
Also writes OUT.webm.sfx.json (SFX events). Used for reels: overlay the result on the real footage
in the ElevenLabs sandbox (decode with -c:v libvpx-vp9 to keep alpha)."""
import sys, json, os, shutil, subprocess, tempfile, base64
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; stills = '--stills' in sys.argv
tmp = tempfile.mkdtemp()
shutil.copy(os.path.join(HERE, 'engine4.html'), os.path.join(tmp, 'engine.html')); shutil.copytree(os.path.join(HERE, 'fonts'), os.path.join(tmp, 'fonts'))
meta = {k: spec.get(k) for k in ('theme', 'scene')}; meta['transparent'] = True
open(os.path.join(tmp, 'scenes.js'), 'w').write('window.META=' + json.dumps(meta) + ';window.SCENES=' + json.dumps(spec['scenes'], ensure_ascii=False) + ';')
D = sum(s['dur'] for s in spec['scenes'])
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto('file://' + tmp + '/engine.html')
    pg.evaluate("Promise.all(['80px Lalezar','600 60px Vazirmatn','80px Jomhuria','80px Nastaliq','700 80px Markazi','80px Messiri','80px Changa'].map(f=>document.fonts.load(f,'سلام')))"); pg.wait_for_timeout(400)
    evs = pg.evaluate('collectEvents()'); json.dump(evs, open(out + '.sfx.json', 'w')); print('events', len(evs))
    fr = os.path.join(tmp, 'f'); os.makedirs(fr)
    ts = [sum(s['dur'] for s in spec['scenes'][:i]) + s['dur'] * .7 for i, s in enumerate(spec['scenes'])] if stills else [i / 30 for i in range(int(D * 30))]
    for i, t in enumerate(ts):
        d = pg.evaluate(f"(render({t}),document.getElementById('c').toDataURL('image/png'))")
        open(os.path.join(fr, f'{i:05d}.png'), 'wb').write(base64.b64decode(d.split(',', 1)[1]))
    b.close()
if stills:
    for i in range(len(ts)): shutil.copy(os.path.join(fr, f'{i:05d}.png'), f'{out}_{i}.png')
else:
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', fr + '/%05d.png', '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p',
                    '-b:v', '5M', '-deadline', 'good', '-cpu-used', '5', '-row-mt', '1', '-auto-alt-ref', '0', out], check=True)
    print('ok', out, D)

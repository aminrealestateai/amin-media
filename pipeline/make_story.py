"""Usage: python3 make_story.py stories/<id>.json OUT.mp4 [--stills] [--silent]
Always writes OUT.mp4.sfx.json (SFX events). --silent = video only (audio is mixed later in the ElevenLabs sandbox with pipeline/mixcmd.py).
Renders a 1080x1920 animated story (Persian text, Dubai night skyline, gold) with synth music."""
import sys, json, os, shutil, subprocess, tempfile
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__))
spec=json.load(open(sys.argv[1])); out=sys.argv[2]; stills='--stills' in sys.argv; silent='--silent' in sys.argv
tmp=tempfile.mkdtemp()
shutil.copy(os.path.join(HERE,(spec.get('engine') or 'engine4.html')),os.path.join(tmp,'engine.html')); shutil.copytree(os.path.join(HERE,'fonts'),os.path.join(tmp,'fonts'))
import base64
for s in spec['scenes']:
    if s.get('img'): s['img']='data:image/jpeg;base64,'+base64.b64encode(open(os.path.join(HERE,'..',s['img']),'rb').read()).decode()
open(os.path.join(tmp,'scenes.js'),'w').write('window.META='+json.dumps({k:spec.get(k) for k in ('theme','scene')})+';window.SCENES='+json.dumps(spec['scenes'],ensure_ascii=False)+';')
D=sum(s['dur'] for s in spec['scenes']); hit=D-spec['scenes'][-1]['dur']
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto('file://'+tmp+'/engine.html'); pg.evaluate("Promise.all([document.fonts.load('80px Lalezar','سلام'),document.fonts.load('600 60px Vazirmatn','سلام'),document.fonts.load('80px Jomhuria','سلام'),document.fonts.load('80px Nastaliq','سلام'),document.fonts.load('700 80px Markazi','سلام'),document.fonts.load('80px Messiri','سلام'),document.fonts.load('80px Changa','سلام')])"); pg.wait_for_timeout(300); assert pg.evaluate("document.fonts.check('80px Lalezar','سلام')"); cv=pg.locator('#c'); pg.evaluate('imgsReady()')
    evs=pg.evaluate('collectEvents()'); json.dump(evs,open(out+'.sfx.json','w')); print('events',len(evs))
    if stills:
        acc=0
        for i,s in enumerate(spec['scenes']):
            pg.evaluate(f'render({acc+s["dur"]*0.6})'); cv.screenshot(path=f'{out}_{i}.jpg',type='jpeg',quality=80); acc+=s['dur']
    else:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-profile:v','high','-level','4.1','-preset','veryfast','-crf','20','-maxrate','8M','-bufsize','16M','-pix_fmt','yuv420p',tmp+'/v.mp4'],stdin=subprocess.PIPE)
        for i in range(int(D*30)):
            pg.evaluate(f'render({i/30})'); ff.stdin.write(cv.screenshot(type='jpeg',quality=92))
        ff.stdin.close(); assert ff.wait()==0
    b.close()
if not stills and silent:
    os.replace(tmp+'/v.mp4',out); print('ok (silent)',out,D)
elif not stills:
    subprocess.run(['python3',os.path.join(HERE,'music.py'),str(D),str(hit),tmp+'/m.wav',spec.get('music','house')],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',tmp+'/v.mp4','-i',tmp+'/m.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','128k','-ar','44100','-ac','2','-shortest','-movflags','+faststart',out+'.part.mp4'],check=True)
    os.replace(out+'.part.mp4',out); print('ok',out,D)

"""Build the creative_execute_sandbox call for a cinematic reel: shots (video clips / still images with
pan+push motion), xfade transitions, alpha caption overlay (make_overlay.py webm), voices, SFX and ducked music.

Usage: python3 reelcmd.py SPEC_SYNCED.json OVERLAY.webm.sfx.json SHOTS.json MUSIC_GENERATION_ID > call.json
SHOTS.json = {"overlay_node": "<node id of attached overlay webm>",
              "extra_sfx": [[t, kind, gain], ...],            # e.g. door impact
              "shots": [{"src": {"node_id"|"generation_id": ...}, "kind": "video"|"image",
                         "dur": secs, "ss": start_in_clip, "speed": 1.0, "move": "L"|"R"|"in"|"out",
                         "xf": "fadewhite"}]}  # xf = transition INTO the next shot (0.3 s)
Shot durations must sum to the spec duration (transitions are compensated automatically).
"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(sys.argv[1])); events = json.load(open(sys.argv[2])); shots = json.load(open(sys.argv[3])); music = sys.argv[4]
lib = json.load(open(os.path.join(HERE, 'sfx_library.json')))
KIND = {'whoosh_scene': ('whoosh', .55), 'whoosh': ('whoosh', .45), 'swipe': ('swipe', .6), 'tick': ('tick', .5),
        'pop': ('pop', .55), 'sparkle': ('sparkle', .5), 'impact': ('impact', .8), 'riser': ('riser', .6), 'cash': ('cash', .6)}
D = sum(s['dur'] for s in spec['scenes'])
XF = 0.3
evs = [[e['t'], KIND[e['kind']][0], round(KIND[e['kind']][1] * e.get('gain', 1), 3)] for e in events if e['kind'] in KIND]
evs += shots.get('extra_sfx', [])
# whoosh on every cut
t = 0
for sh in shots['shots'][:-1]:
    t += sh['dur']; evs.append([round(t - 0.25, 3), 'whoosh', 0.5])
used = sorted({k for _, k, _ in evs})
inputs = [{'node_id': shots['overlay_node'], 'filename': 'ov.webm'}, {'generation_id': music, 'filename': 'music.mp3'}]
inputs += [{'generation_id': v['gen'], 'filename': f'v{i}.mp3'} for i, v in enumerate(spec['voices'])]
inputs += [{'generation_id': lib[k], 'filename': f'sfx_{k}.mp3'} for k in used]
srcs = {}
for sh in shots['shots']:
    key = json.dumps(sh['src'], sort_keys=True)
    if key not in srcs:
        srcs[key] = f"src{len(srcs)}" + ('.mp4' if sh['kind'] == 'video' else '.png')
        inputs.append(dict(sh['src'], filename=srcs[key]))
# per-shot renders
lines = []
n = len(shots['shots'])
for i, sh in enumerate(shots['shots']):
    d = sh['dur'] + (XF if i < n - 1 else 0)
    f = 'in/' + srcs[json.dumps(sh['src'], sort_keys=True)]
    mv = sh.get('move', 'in')
    if sh['kind'] == 'video':
        sp = sh.get('speed', 1.0)
        vf = (f"setpts=(PTS-STARTPTS)/{sp},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
              f"scale=w='2*trunc(1080*(1+0.06*t/{d:.3f})/2)':h=-2:eval=frame,crop=1080:1920,fps=30")
        lines.append(f"ffmpeg -y -v error -ss {sh.get('ss', 0)} -i {f} -t {d:.3f} -an -vf \"{vf}\" -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p s{i}.mp4")
    else:
        z0, z1 = (1.0, 1.12) if mv in ('in', 'L', 'R') else (1.12, 1.0)
        H = 2112  # base height (10% over 1920) for pan room
        xexp = {'L': f"(iw-1080)*(1-t/{d:.3f})", 'R': f"(iw-1080)*t/{d:.3f}"}.get(mv, "(iw-1080)/2")
        vf = (f"scale=-2:{H},scale=w='2*trunc(iw*({z0}+({z1}-{z0})*t/{d:.3f})/2)':h=-2:eval=frame,"
              f"crop=1080:1920:x='{xexp}':y='(ih-1920)/2',eq=saturation=1.12:contrast=1.04,fps=30")
        lines.append(f"ffmpeg -y -v error -loop 1 -framerate 30 -i {f} -t {d:.3f} -vf \"{vf}\" -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p s{i}.mp4")
# xfade chain
ins = ' '.join(f'-i s{i}.mp4' for i in range(n))
fc, prev, off = [], '[0:v]', 0.0
for i in range(1, n):
    off += shots['shots'][i - 1]['dur']
    o = f'[x{i}]'
    fc.append(f"{prev}[{i}:v]xfade=transition={shots['shots'][i-1].get('xf','fade')}:duration={XF}:offset={off:.3f}{o}")
    prev = o
chain = ';'.join(fc)
lines.append(f"ffmpeg -y -v error {ins} -filter_complex \"{chain}\" -map \"{prev}\" -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p bg.mp4")
# overlay captions + light vignette
lines.append(f"ffmpeg -y -v error -i bg.mp4 -c:v libvpx-vp9 -i in/ov.webm -filter_complex \"[0:v]vignette=PI/6[b];[b][1:v]overlay=0:0:shortest=1,format=yuv420p[v]\" -map \"[v]\" -t {D:.3f} -c:v libx264 -preset medium -crf 18 -profile:v high -pix_fmt yuv420p video.mp4")
py = f'''
import numpy as np, librosa, soundfile as sf
SR=48000; D={D:.3f}; N=int(D*SR)+SR
ev={json.dumps(evs)}
cache={{}}
tr=np.zeros((N,2),np.float32)
for t,k,g in ev:
    if k not in cache:
        a,_=librosa.load(f"/workspace/in/sfx_{{k}}.mp3",sr=SR,mono=False); a=np.atleast_2d(a)
        if a.shape[0]==1: a=np.vstack([a,a])
        cache[k]=a.T/ (np.abs(a).max()+1e-9) * 0.7
    a=cache[k]; i=int(max(0,t)*SR); n=min(len(a),N-i)
    if n>0: tr[i:i+n]+=a[:n]*g
sf.write("/workspace/sfx.wav",tr,SR)
'''
nv = len(spec['voices'])
vchains = ''.join(f'[{i+2}:a]atempo=1.1,adelay={v["delay_ms"]}|{v["delay_ms"]},aresample=48000[v{i}];' for i, v in enumerate(spec['voices']))
vlabels = ''.join(f'[v{i}]' for i in range(nv))
vin = ' '.join(f'-i in/v{i}.mp3' for i in range(nv))
afc = (f"{vchains}{vlabels}amix=inputs={nv}:normalize=0,asplit=2[vo][vk];"
       f"[1:a]aresample=48000,volume=0.16,afade=t=in:d=0.3,afade=t=out:st={D-1.2:.2f}:d=1.2[mu];"
       f"[mu][vk]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[mud];"
       f"[{nv+2}:a]volume=0.9[sx];"
       f"[vo][mud][sx]amix=inputs=3:normalize=0,alimiter=limit=0.95,atrim=0:{D:.3f},loudnorm=I=-15:TP=-1.5:LRA=11[a]")
lines.append(f"cat > sfx.py <<'PYEOF'\n{py}\nPYEOF\npython3 sfx.py")
lines.append(f"ffmpeg -y -v error -i video.mp4 -i in/music.mp3 {vin} -i sfx.wav -filter_complex \"{afc}\" -map 0:v -map \"[a]\" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart \"$OUT/reel_final.mp4\"")
lines.append("ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 \"$OUT/reel_final.mp4\"; ffmpeg -i \"$OUT/reel_final.mp4\" -af volumedetect -f null - 2>&1 | grep -E 'mean_volume|max_volume'")
lines.append("ffmpeg -y -v error -i \"$OUT/reel_final.mp4\" -vf \"fps=1/3,scale=216:384,tile=6x2\" -frames:v 1 \"$OUT/reel_contact.jpg\"")
cmd = 'set -e; cd /workspace\n' + '\n'.join(lines)
print(json.dumps({'inputs': inputs, 'command': cmd}, ensure_ascii=False, indent=1))

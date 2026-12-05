"""Build the ElevenLabs creative_execute_sandbox call for a story's final audio mix.

Usage: python3 mixcmd.py SPEC_SYNCED.json BASE.mp4.sfx.json MUSIC_GENERATION_ID > call.json
Prints JSON {"inputs": [...], "command": "..."} to paste into creative_execute_sandbox
(inputs: base video node id must be filled in: replace BASE_NODE_ID).
Mix: voices (atempo 1.1, delayed per spec.voices), SFX placed at engine events, music ducked
under the voice (sidechain) at low volume, alimiter. Output $OUT/final.mp4 (video copied).
"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(sys.argv[1])); events = json.load(open(sys.argv[2])); music = sys.argv[3]
lib = json.load(open(os.path.join(HERE, 'sfx_library.json')))
KIND = {'whoosh_scene': ('whoosh', .55), 'whoosh': ('whoosh', .45), 'swipe': ('swipe', .6), 'tick': ('tick', .5),
        'pop': ('pop', .55), 'sparkle': ('sparkle', .5), 'impact': ('impact', .8), 'riser': ('riser', .6), 'cash': ('cash', .6)}
evs = [[e['t'], KIND[e['kind']][0], round(KIND[e['kind']][1] * e.get('gain', 1), 3)] for e in events if e['kind'] in KIND]
used = sorted({k for _, k, _ in evs})
inputs = [{'node_id': 'BASE_NODE_ID', 'filename': 'base.mp4'}, {'generation_id': music, 'filename': 'music.mp3'}]
inputs += [{'generation_id': v['gen'], 'filename': f'v{i}.mp3'} for i, v in enumerate(spec['voices'])]
inputs += [{'generation_id': lib[k], 'filename': f'sfx_{k}.mp3'} for k in used]
D = sum(s['dur'] for s in spec['scenes'])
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
    a=cache[k]; i=int(t*SR); n=min(len(a),N-i)
    if n>0: tr[i:i+n]+=a[:n]*g
sf.write("/workspace/sfx.wav",tr,SR)
'''
vchains = ''.join(f'[{i+2}:a]atempo=1.1,adelay={v["delay_ms"]}|{v["delay_ms"]},aresample=48000[v{i}];' for i, v in enumerate(spec['voices']))
vlabels = ''.join(f'[v{i}]' for i in range(len(spec['voices'])))
nv = len(spec['voices'])
vin = ' '.join(f'-i /workspace/in/v{i}.mp3' for i in range(nv))
fc = (f"{vchains}{vlabels}amix=inputs={nv}:normalize=0,asplit=2[vo][vk];"
      f"[1:a]aresample=48000,volume=0.16,afade=t=in:d=0.6,afade=t=out:st={D-1.2:.2f}:d=1.2[mu];"
      f"[mu][vk]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[mud];"
      f"[{nv+2}:a]volume=0.9[sx];"
      f"[vo][mud][sx]amix=inputs=3:normalize=0,alimiter=limit=0.95,atrim=0:{D:.3f}[a]")
cmd = (f"cd /workspace && cat > sfx.py <<'PYEOF'\n{py}\nPYEOF\npython3 sfx.py && "
       f"ffmpeg -y -v error -i in/base.mp4 -i in/music.mp3 {vin} -i sfx.wav -filter_complex \"{fc}\" "
       f"-map 0:v -map \"[a]\" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart \"$OUT/final.mp4\" && "
       f"ffprobe -v error -show_entries format=duration -of csv=p=0 \"$OUT/final.mp4\" && "
       f"ffmpeg -i \"$OUT/final.mp4\" -af volumedetect -f null - 2>&1 | grep -E 'mean_volume|max_volume'")
print(json.dumps({'inputs': inputs, 'command': cmd}, ensure_ascii=False, indent=1))

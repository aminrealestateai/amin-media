"""Sync a story spec to its per-scene voiceovers.

Usage: python3 voice_sync.py SPEC.json VOICES.json OUT_SPEC.json
VOICES.json = list (one per scene, in order) of
  {"gen": "<generation_id>", "duration": <secs>, "words": [{"text":..,"start":..,"end":..}, ...]}
  (copy duration_secs and words from creative_get_flow_run_status media[]).

Writes OUT_SPEC with each scene's dur, voice-synced `times` (reveal time of every on-screen
token, scene-local), list `itemAt`, punch `land`, cta `handleAt`, plus top-level `voices`
[{gen, delay_ms}] for the mix. Voice plays at ATEMPO speed starting LEAD s into its scene.
"""
import json, re, sys

ATEMPO, LEAD, TAIL = 1.1, 0.3, 0.55
WA_HOLD = 2.0  # Amin, Dec 8 2026: number visible >= 2 s before the video ends
TOKRE = re.compile(r"~~([^~]+)~~|\*([^*]+)\*|==([^=]+)==|!!([^!]+)!!|_([^_]+)_|(\S+)")
NUM = {'۱': 'یک', '۲': 'دو', '۳': 'سه', '۴': 'چهار', '۵': 'پنج', '۶': 'شش', '۷': 'هفت', '۸': 'هشت', '۹': 'نه', '1': 'یک', '2': 'دو', '3': 'سه', '4': 'چهار', '۵۰': 'پنجاه', '۶۰': 'شصت', '۶۰٪': 'شصت', '۱۸': 'هجده', '۲۳': 'بیستوسه', '۲۴': 'بیست', '۲۰۲۷': 'دو'}


def norm(w):
    w = re.sub(r"[ً-ْ‌‏،؟?!.:;,«»\"'()]", "", w)
    w = w.replace('ي', 'ی').replace('ك', 'ک').replace('أ', 'ا').replace('آ', 'ا')
    return NUM.get(w, w)


def tokens(text):
    out = []
    for line in str(text).split('\n'):
        for m in TOKRE.finditer(line):
            chunk = next(g for g in m.groups() if g)
            out.append(chunk)  # a marked chunk is ONE on-screen token (may hold spaces)
    return out


def scene_texts(s):
    t = s.get('type')
    if t == 'words':
        return [s['text']]
    if t == 'list':
        return [s['title']] + list(s['items'])
    if t == 'number':
        return [s.get('label', ''), s.get('unit', '')] + ([s['note']] if s.get('note') else [])
    parts = [s.get('title', '')]
    if s.get('sub'):
        parts.append(s['sub'])
    if s.get('note'):
        parts.append(s['note'])
    return parts


def align(toks, words):
    """start time (raw voice secs) of each on-screen token, by forward fuzzy matching."""
    ws = [(norm(w['text']), w['start']) for w in words if w.get('type', 'word') == 'word']
    res, j = [], 0
    for tk in toks:
        first = norm(tk.split()[0]) if tk.split() else ''
        hit = None
        for k in range(j, min(j + 5, len(ws))):
            if ws[k][0] == first or (first and (ws[k][0].startswith(first) or first.startswith(ws[k][0]))):
                hit = k
                break
        if hit is not None:
            res.append(ws[hit][1])
            j = hit + len(tk.split())
        else:
            res.append(None)
    # fill gaps by interpolation
    for i, v in enumerate(res):
        if v is None:
            prev = next((res[k] for k in range(i - 1, -1, -1) if res[k] is not None), 0.0)
            res[i] = prev + 0.18
    return res


def main():
    spec = json.load(open(sys.argv[1]))
    voices = json.load(open(sys.argv[2]))
    assert len(voices) == len(spec['scenes']), 'one voice per scene'
    t0, vout = 0.0, []
    for s, v in zip(spec['scenes'], voices):
        lead = 0.12 if s.get('type') == 'punch' else LEAD
        texts = scene_texts(s)
        toks = [tk for tx in texts for tk in tokens(tx)]
        st = [lead + x / ATEMPO for x in align(toks, v['words'])]
        s['times'] = [round(x, 3) for x in st]
        if s.get('type') == 'list':
            nt = len(tokens(s['title']))
            idx, it = nt, []
            for item in s['items']:
                it.append(round(max(0.2, st[idx] - 0.35), 3))
                idx += len(tokens(item))
            s['itemAt'] = it
        if s.get('type') == 'punch':
            s['land'] = round(st[0] + 0.05, 3)
        if s.get('type') == 'cta':
            s['handleAt'] = round(st[-1] + 0.35, 3)
        need = lead + v['duration'] / ATEMPO + TAIL
        if s.get('type') == 'cta' and s.get('wa'):
            # WhatsApp card appears 0.3 s after the last spoken token (engine4) and must stay >= WA_HOLD s on screen
            need = max(need, st[-1] + 0.3 + WA_HOLD)
        s['dur'] = round(max(s.get('min', 0), need), 2)
        vout.append({'gen': v['gen'], 'delay_ms': int(round((t0 + lead) * 1000))})
        t0 += s['dur']
    spec['voices'] = vout
    json.dump(spec, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
    print('total', round(t0, 2), [s['dur'] for s in spec['scenes']])


if __name__ == '__main__':
    main()

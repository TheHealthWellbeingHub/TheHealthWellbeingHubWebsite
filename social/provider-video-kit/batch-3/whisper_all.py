import json, os, sys
from faster_whisper import WhisperModel
M = WhisperModel('base.en', device='cpu', compute_type='int8')
for d in sorted(os.listdir('.')):
    if not d.startswith('v') or not os.path.exists(f'{d}/vo.mp3') or os.path.exists(f'{d}/words.json'): continue
    segs, _ = M.transcribe(f'{d}/vo.mp3', word_timestamps=True)
    w = [{'w': x.word.strip(), 's': round(x.start, 2), 'e': round(x.end, 2)} for s in segs for x in s.words]
    json.dump(w, open(f'{d}/words.json', 'w')); print(d, ' '.join(x['w'] for x in w)[:110], flush=True)

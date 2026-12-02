# Build one batch-3 video:  python build.py 05 [cards]
import json, os, subprocess, sys
K = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/..'); sys.path.insert(0, K)
from kit import *
import kit, specs
from cover import cover
n = sys.argv[1]; D = os.environ.get('WORK', os.getcwd()) + f'/v{n}'
words = json.load(open(f'{D}/words.json'))
def refix(words, wrong, right):
    """Replace a misheard run of words (as whisper wrote them) with what was said; keeps the timing."""
    a, b = wrong.split(), right.split()
    for i in range(len(words) - len(a) + 1):
        if [x['w'] for x in words[i:i + len(a)]] == a:
            seg = words[i:i + len(a)]; out = [dict(seg[k], w=b[k]) for k in range(len(b) - 1)]
            out.append(dict(seg[len(b) - 1], w=b[-1], e=seg[-1]['e'])); return words[:i] + out + words[i + len(a):]
    raise KeyError(f'not in transcript: {wrong!r}')
for wrong, right in specs.WFIX.get(n, []): words = refix(words, wrong, right)
# the phone numbers come back from whisper as "1 -800 -800 -110." : rejoin them as spoken
fixed, i = [], 0
while i < len(words):
    w = words[i]['w']
    if w == '1' and i + 3 < len(words) and words[i + 1]['w'].startswith('-'):
        a, b, c = words[i + 1]['w'][1:], words[i + 2]['w'][1:], words[i + 3]['w'][1:]
        fixed += [dict(words[i], w='1' + a, e=words[i + 1]['e']), dict(words[i + 2], w=b), dict(words[i + 3], w=c)]; i += 4; continue
    if w.startswith('-') and fixed:   # "agency -managed" -> "agency-managed", "0433 -604 -507" -> "0433 604 507"
        sep = ' ' if w[1:2].isdigit() else '-'
        fixed[-1] = dict(fixed[-1], w=fixed[-1]['w'] + sep + w[1:], e=words[i]['e']); i += 1; continue
    fixed.append(words[i]); i += 1
words = fixed; T = finder(words)
def end_fit(png, src, out, top=520, bottom=640):
    """Keep the end note on clean paper: fade the top of the end clip into the drawing's own blank top
    (Seedance sometimes grows trees into that space)."""
    paper = png.replace('.png', '_top.png')
    kit._run(['-i', png, '-vf', f"scale=1080:1920,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*clip(({bottom}-Y)/({bottom}-{top}),0,1)'", paper])
    kit._run(['-i', src, '-loop', '1', '-i', paper, '-filter_complex', '[0:v]scale=1080:1920:flags=lanczos[v];[v][1:v]overlay=0:0:shortest=1,format=yuv420p',
              '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', out])
v = Video(D); plan = specs.BUILD[n](v, T)
vo = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{D}/vo.mp3']))
END = round(vo + 0.45, 2)
seg = []
for k, p in enumerate(plan):
    kind, src, start = p[0], p[1], p[2]; end = plan[k + 1][2] if k + 1 < len(plan) else END
    if kind == 'anim':
        clip = f'a{src}c.mp4'
        if 'cards' not in sys.argv and not os.path.exists(f'{D}/{clip}'): crop_clip(f'{D}/a{src}.mp4', json.load(open(f'{D}/d{src}.crop.json')), f'{D}/{clip}')
        seg.append(('anim', clip, start, end, None))
    elif kind == 'card': seg.append(('card', src, start, end, p[3]))
    else:
        s0 = start + 0.05; s1 = max(s0 + 0.5, T('save this'))
        if 'cards' not in sys.argv and not os.path.exists(f'{D}/a4e.mp4'): end_fit(f'{D}/d4.png', f'{D}/a4.mp4', f'{D}/a4e.mp4')
        seg.append(('end', 'a4e.mp4', start, end, [s0, s1, s1 + 0.6, s1 + 1.2]))
v.captions(words, fix=specs.FIX)
json.dump([list(s) for s in seg], open(f'{D}/seg.json', 'w'), indent=0)
v.render()
if 'cards' in sys.argv: sys.exit()
m = specs.META[n]; cv = f'{D}/cover.jpg'; cover(f'{D}/{m["drawing"]}.png', *m['cover'], cv)
out = f'{D}/ig-{n}-{m["slug"]}.mp4'
print('done', n, compose(v, seg, out, K + '/music-bed.mp3', end=END, cover=cv))
story(out, f'{D}/story-{n}-{m["slug"]}.mp4')

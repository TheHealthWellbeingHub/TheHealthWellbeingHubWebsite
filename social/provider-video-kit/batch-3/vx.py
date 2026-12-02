# vx.py 01 02 ...  -> seedance requests for those videos (drawing job ids from the ledger)
import json, sys, plan
led = {l.split()[0]: l.split()[2] for l in open('ledger.txt') if l.strip()}
out = []
for n in sys.argv[1:]:
    for k in (1, 2, 3, 4):
        out.append({'index': int(n) * 10 + k, 'params': {'model': 'seedance_2_0', 'mode': 'fast', 'duration': 5, 'resolution': '720p', 'generate_audio': False, 'aspect_ratio': '9:16',
                    'medias': [{'value': led[f'v{n}/d{k}.png'], 'role': 'start_image'}], 'prompt': plan.ANIM.format(plan.V[n]['anim'][k - 1])}})
print(json.dumps(out))

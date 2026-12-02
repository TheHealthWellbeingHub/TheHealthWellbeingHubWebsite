# Crop scene drawings (d1-d3) to the drawn area at 9:16 -> dNc.png (720x1280). The end drawing d4 keeps its blank top.
import sys, numpy as np
from PIL import Image
for p in sys.argv[1:]:
    im = Image.open(p).convert('RGB'); W, H = im.size; a = np.asarray(im.convert('L')).astype(int)
    rows = np.where((a < 110).sum(axis=1) > W * 0.02)[0]; top = max(0, rows[0] - 30)
    h = H - top; w = round(h * 9 / 16)
    ink = (a[top:] < 110).sum(axis=0).astype(float); cols = np.arange(W)
    lo, hi = np.where(ink > ink.max() * 0.05)[0][[0, -1]]; cx = (lo + hi) / 2   # middle of the drawn width, not the dark brush edge
    x0 = int(max(0, min(W - w, cx - w / 2)))
    im.crop((x0, top, x0 + w, H)).resize((720, 1280), Image.LANCZOS).save(p.replace('.png', 'c.png'))
    import json; json.dump({'x': int(x0), 'y': int(top), 'w': int(w), 'h': int(h), 'W': int(W), 'H': int(H)}, open(p.replace('.png', '.crop.json'), 'w'))

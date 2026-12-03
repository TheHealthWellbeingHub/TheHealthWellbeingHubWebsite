# Provider explainer video kit: the agreed look (docs/provider-video-style.md) as reusable code.
#   cards:    staged graphic cards on paper textures, rendered HTML -> PNG with Playwright
#   captions: one phrase at a time in a dark pill, the spoken word in lavender
#   compose:  drawings + cards in narration time, 0.7 s fades with a small drift, no zooms,
#             captions at y 1370, narration + music bed, -14 LUFS
# A video folder holds: vo.mp3, words.json (faster-whisper), a1..aN.mp4 (Seedance), music.mp3, and a
# build.py that imports this file, describes its cards and segments, and calls render() + compose().
import html, json, os, subprocess
KIT = os.path.dirname(os.path.abspath(__file__)); TEX = KIT + '/tex'

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Caveat+Brush&family=Patrick+Hand'
         '&family=Noto+Sans+Arabic:wght@600&family=Noto+Sans+Ethiopic:wght@600&display=swap" rel="stylesheet">')
INK, DARK, PURPLE, LAV, LILAC, CREAM = '#3a302c', '#2B2523', '#7A2A8C', '#CDB8DD', '#D9B8F0', '#F2EADC'
BGS = {'lav': f'{TEX}/lav.jpg', 'dark': f'{TEX}/dark.jpg', 'beige': f'{TEX}/beige.jpg'}
CSS = """<style>html,body{margin:0;width:__W__px;height:__H__px;overflow:hidden;background:__BG__}
.h{font-family:'Caveat Brush';color:#2B2523;line-height:1.08}.p{color:#7A2A8C}.l{color:#D9B8F0}
.s{font-family:'Patrick Hand'}
.paper{border:3px solid #3a302c;box-shadow:4px 6px 0 rgba(0,0,0,.12)}
.tape{position:absolute;width:110px;height:34px;background:url(TAPE) 0 0/1080px 1920px;opacity:.8;top:-16px;left:50%;margin-left:-55px;transform:rotate(-3deg)}
[data-h]{visibility:hidden}</style>"""

_n = [0]
def TX(col='#E8DFCF'):
    """Paper texture for a small card, matched to its old flat colour; each card gets its own patch."""
    t = {LAV: 'card_lav', LILAC: 'card_lav', CREAM: 'card_light'}.get(col, 'card_cream'); _n[0] += 1
    return f"background:url({TEX}/{t}.jpg) {-(_n[0] * 137) % 700}px {-(_n[0] * 311) % 1500}px / 1080px 1920px"

class Video:
    def __init__(self, folder):
        self.D = folder; self.R = folder + '/r'; os.makedirs(self.R, exist_ok=True)
        self.items = []; self.states = {}
    def page(self, name, body, bg=None, w=1080, h=1920):
        b = f'url({BGS[bg]}) center/cover' if bg else 'transparent'
        css = CSS.replace('__W__', str(w)).replace('__H__', str(h)).replace('__BG__', b).replace('TAPE', f'{TEX}/card_light.jpg')
        hp = f'{self.R}/{name}.html'
        open(hp, 'w').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}{css}</head><body>{body}</body></html>')
        return hp
    def staged(self, name, bg, elems):
        """A card that builds up: state k shows elements 0..k (hidden ones keep their place)."""
        out = []
        for k in range(len(elems)):
            body = ''.join(f'<div{"" if i <= k else " data-h=1"}>{e}</div>' for i, e in enumerate(elems))
            png = f'{self.R}/{name}_{k}.png'; self.items.append((self.page(f'{name}_{k}', body, bg), png, 1080, 1920, bg is None)); out.append(png)
        self.states[name] = out
    def captions(self, words, fix=None):
        """Phrases from whisper words: break after , . ? or at 5 words. fix maps a word to its on-screen form."""
        ws = []
        for x in words:
            t = (fix or {}).get(x['w'], x['w'])
            if ws and t.startswith('&'): ws[-1]['w'] += t; ws[-1]['e'] = x['e']; continue
            ws.append({'w': t, 's': x['s'], 'e': x['e']})
        chunks, cur = [], []
        for x in ws:
            cur.append(x)
            if x['w'][-1] in ',.?!' or len(cur) == 5: chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        st = []
        for ci, ch in enumerate(chunks):
            end = chunks[ci + 1][0]['s'] if ci + 1 < len(chunks) and chunks[ci + 1][0]['s'] - ch[-1]['e'] < 0.6 else ch[-1]['e'] + 0.3
            for k, x in enumerate(ch):
                t0 = x['s'] if k else ch[0]['s']; t1 = ch[k + 1]['s'] if k + 1 < len(ch) else end
                body = ' '.join(f'<span style="color:{LILAC if i == k else CREAM}">{html.escape(y["w"])}</span>' for i, y in enumerate(ch))
                name = f'cap_{ci:02d}_{k}'; png = f'{self.R}/{name}.png'
                hp = self.page(name, '<div style="position:absolute;left:0;right:0;top:40px;text-align:center"><span class="s" style="display:inline-block;'
                               f'background:rgba(36,29,27,.93);border-radius:40px;padding:10px 34px;font-size:46px">{body}</span></div>', None, 1080, 160)
                self.items.append((hp, png, 1080, 160, True)); st.append((png, round(t0, 3), round(t1, 3)))
        self.caps = st
    def render(self):
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();const L=%s;"
              "for(const [h,o,w,hh,t] of L){await p.setViewportSize({width:w,height:hh});await p.goto('file://'+h);"
              "await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({path:o,omitBackground:t});}await b.close();})()") % json.dumps(self.items)
        subprocess.run(['node', '-e', js], check=True)

# ---------- card building blocks (all centred on the 1080 px width) ----------
def H(y, txt, size=130, color=DARK):
    return f'<div class="h" style="position:absolute;left:0;top:{y}px;width:1080px;text-align:center;font-size:{size}px;color:{color}">{txt}</div>'
def S(y, txt, size=50, color=INK):
    return f'<div class="s" style="position:absolute;left:0;top:{y}px;width:1080px;text-align:center;font-size:{size}px;color:{color}">{txt}</div>'
def paper(x, y, w, h, inner, rot=0, col='#E8DFCF', tape=True):
    return (f'<div class="paper" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);{TX(col)};'
            'display:flex;flex-direction:column;align-items:center;justify-content:center">' + ('<div class="tape"></div>' if tape else '') + inner + '</div>')
def tag(x, y, icon, label, rot=0, w=360, h=300, size=58):
    """Paper tag: icon over a short label."""
    return paper(x, y, w, h, icon + f'<div class="h" style="font-size:{size}px;margin-top:10px">{label}</div>', rot)
def rows(top, items, left=72, text=CREAM, gap=290, sub=LILAC, line=LILAC):
    """Approved step list: icon in a paper circle + one short line, joined by a dashed line. Returns one element per row."""
    out = []
    subc = sub
    for i, (icon, txt, sub) in enumerate(items):
        y = top + i * gap
        e = (f'<div class="paper" style="position:absolute;left:{left}px;top:{y}px;width:180px;height:180px;border-radius:50%;display:flex;align-items:center;justify-content:center;{TX()}">{icon}</div>'
             f'<div class="h" style="position:absolute;left:{left + 230}px;top:{y + (8 if sub else 42)}px;width:760px;font-size:92px;color:{text}">{txt}</div>'
             + (f'<div class="s" style="position:absolute;left:{left + 234}px;top:{y + 112}px;font-size:46px;color:{subc}">{sub}</div>' if sub else ''))
        if i: e = (f'<svg style="position:absolute;left:{left + 80}px;top:{y - 104}px" width="20" height="100"><path d="M10 6 V94" stroke="{LILAC}" '
                   'stroke-width="7" stroke-dasharray="14 12" stroke-linecap="round"/></svg>').replace(LILAC, line, 1) + e
        out.append(e)
    return out
def sticker(y, txt, size=70):
    return (f'<div class="h" style="position:absolute;left:150px;right:150px;top:{y}px;padding:22px 0;{TX(LAV)};border:3px solid {INK};'
            f'text-align:center;transform:rotate(-2deg)"><span class="p" style="font-size:{size}px">{txt}</span></div>')
def phone(y=1030):
    return H(y, '0433 604 507', 150) + f'<div style="position:absolute;left:170px;right:170px;top:{y + 175}px;height:8px;background:{PURPLE};border-radius:4px;transform:rotate(-1deg)"></div>'
LANGS = [('English', 'Hello', "'Patrick Hand'"), ('Arabic', 'مرحبا', "'Noto Sans Arabic'"), ('Somali', 'Salaan', "'Patrick Hand'"),
         ('Dari', 'سلام', "'Noto Sans Arabic'"), ('Amharic', 'ሰላም', "'Noto Sans Ethiopic'")]
def greetings():
    """The five language cards, one element each."""
    pos = [(70, 580, -3), (400, 550, 2), (730, 590, -2), (230, 800, 2), (570, 815, -3)]
    return [paper(x, y, 280, 190, f'<div style="font-family:{f};font-size:60px;color:{DARK}">{g}</div><div class="s p" style="font-size:42px">{l}</div>', r)
            for (l, g, f), (x, y, r) in zip(LANGS, pos)]
def end_note(line1, line2, share):
    """End note over the end drawing (transparent page), built up in 4 steps."""
    note = (f'<div style="position:absolute;left:60px;right:60px;top:40px;height:270px;{TX()};clip-path:polygon(0 4%,6% 0,14% 3%,22% 0,31% 4%,40% 1%,49% 4%,58% 0,67% 3%,76% 0,85% 4%,93% 1%,100% 3%,100% 96%,92% 100%,83% 96%,74% 100%,65% 97%,56% 100%,47% 96%,38% 100%,29% 97%,20% 100%,11% 96%,0 99%);display:flex;flex-direction:column;align-items:center;justify-content:center">'
            f'<div class="h" style="font-size:84px">{line1}</div><div class="h" style="font-size:84px">{line2}</div></div>')
    return [note,
            H(335, 'Save this.', 110, PURPLE) + f'<div style="position:absolute;left:340px;right:340px;top:460px;height:8px;background:{PURPLE};border-radius:4px;transform:rotate(-1deg)"></div>',
            f'<div class="s" style="position:absolute;left:120px;right:120px;top:490px;text-align:center;font-size:46px;color:{INK}">{share}</div>',
            f'<div class="s" style="position:absolute;left:0;right:0;top:560px;text-align:center;font-size:40px;color:{INK}"><img src="{KIT}/avatar_s.png" style="width:52px;height:52px;border-radius:50%;vertical-align:middle;margin-right:12px">thehealthwellbeinghub.com</div>']

# ---------- icons: purple fill, ink outline ----------
def _svg(w, h, vb, body): return f'<svg width="{w}" height="{h}" viewBox="{vb}">{body}</svg>'
_st = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
ICON = {
    'briefcase': _svg(110, 100, '0 0 70 64', f'<path d="M24 16 V10 Q24 6 28 6 H42 Q46 6 46 10 V16" fill="none" stroke="{INK}" stroke-width="4"/><rect x="6" y="16" width="58" height="42" rx="6" fill="{PURPLE}" {_st}/><path d="M6 32 H64" stroke="{INK}" stroke-width="3"/>'),
    'book': _svg(110, 96, '0 0 70 60', f'<path d="M35 12 Q22 4 6 8 V52 Q22 48 35 56 Q48 48 64 52 V8 Q48 4 35 12 Z" fill="{PURPLE}" {_st}/><path d="M35 12 V56" stroke="{INK}" stroke-width="3"/>'),
    'heart': _svg(104, 96, '0 0 64 60', f'<path d="M32 56 C10 40 4 30 4 20 C4 10 12 4 20 4 C26 4 30 8 32 12 C34 8 38 4 44 4 C52 4 60 10 60 20 C60 30 54 40 32 56 Z" fill="{PURPLE}" {_st}/>'),
    'plane': _svg(110, 110, '0 0 64 64', f'<path d="M30 6 Q34 2 36 6 L38 26 L60 38 V44 L38 38 L36 52 L44 58 V62 L32 59 L20 62 V58 L28 52 L26 38 L4 44 V38 L26 26 Z" fill="{PURPLE}" {_st}/>'),
    'bed': _svg(120, 90, '0 0 80 56', f'<rect x="4" y="22" width="72" height="22" rx="4" fill="{PURPLE}" {_st}/><rect x="10" y="12" width="20" height="12" rx="4" fill="{CREAM}" {_st}/><path d="M4 10 V54 M76 30 V54" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'),
    'ticket': _svg(120, 80, '0 0 80 52', f'<path d="M4 8 H76 V20 Q68 26 76 32 V44 H4 V32 Q12 26 4 20 Z" fill="{PURPLE}" {_st}/><path d="M52 10 V42" stroke="{CREAM}" stroke-width="3" stroke-dasharray="5 4"/>'),
    'globe': _svg(104, 104, '0 0 64 64', f'<circle cx="32" cy="32" r="27" fill="{PURPLE}" {_st}/><path d="M5 32 H59 M32 5 C18 18 18 46 32 59 C46 46 46 18 32 5" fill="none" stroke="{CREAM}" stroke-width="3"/>'),
    'mobile': _svg(80, 110, '0 0 44 64', f'<rect x="4" y="2" width="36" height="60" rx="6" fill="{PURPLE}" {_st}/><rect x="9" y="9" width="26" height="40" rx="2" fill="{CREAM}"/><circle cx="22" cy="55" r="3" fill="{CREAM}"/>'),
    'lock': _svg(90, 104, '0 0 52 62', f'<path d="M14 26 V18 Q14 6 26 6 Q38 6 38 18 V26" fill="none" stroke="{INK}" stroke-width="5"/><rect x="5" y="26" width="42" height="32" rx="6" fill="{PURPLE}" {_st}/><circle cx="26" cy="40" r="4" fill="{CREAM}"/>'),
    'eye': _svg(120, 80, '0 0 80 50', f'<path d="M4 25 Q40 -8 76 25 Q40 58 4 25 Z" fill="{CREAM}" {_st}/><circle cx="40" cy="25" r="12" fill="{PURPLE}"/><circle cx="40" cy="25" r="4" fill="{INK}"/>'),
    'check': _svg(100, 100, '0 0 60 60', f'<circle cx="30" cy="30" r="26" fill="{PURPLE}" {_st}/><path d="M17 31 L26 40 L44 21" fill="none" stroke="{CREAM}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'),
    'cross': _svg(100, 100, '0 0 60 60', f'<circle cx="30" cy="30" r="26" fill="{INK}" {_st}/><path d="M20 20 L40 40 M40 20 L20 40" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/>'),
    'home': _svg(110, 104, '0 0 64 60', f'<path d="M6 28 L32 6 L58 28" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M12 26 V56 H52 V26" fill="{PURPLE}" {_st}/><rect x="26" y="38" width="12" height="18" fill="{CREAM}"/>'),
    'rail': _svg(120, 90, '0 0 80 56', f'<path d="M8 40 H72" stroke="{PURPLE}" stroke-width="9" stroke-linecap="round"/><path d="M14 40 V52 M66 40 V52" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M4 52 H76" stroke="{INK}" stroke-width="3"/>'),
    'ramp': _svg(120, 90, '0 0 80 56', f'<path d="M4 52 L60 22 H76 V52 Z" fill="{PURPLE}" {_st}/><path d="M10 40 L60 12 H76" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'),
    'walker': _svg(100, 110, '0 0 56 64', f'<path d="M12 10 H44 M12 10 L8 60 M44 10 L48 60 M10 36 H46" fill="none" stroke="{PURPLE}" stroke-width="6" stroke-linecap="round"/><circle cx="8" cy="60" r="3.5" fill="{INK}"/><circle cx="48" cy="60" r="3.5" fill="{INK}"/>'),
    'coins': _svg(110, 100, '0 0 66 60', f'<ellipse cx="26" cy="44" rx="20" ry="8" fill="{PURPLE}" {_st}/><ellipse cx="26" cy="34" rx="20" ry="8" fill="{PURPLE}" {_st}/><ellipse cx="42" cy="22" rx="20" ry="8" fill="{LAV}" {_st}/>'),
    'note': _svg(90, 104, '0 0 52 62', f'<path d="M6 4 H36 L46 14 V58 H6 Z" fill="{CREAM}" {_st}/><path d="M14 24 H38 M14 34 H38 M14 44 H30" stroke="{PURPLE}" stroke-width="4" stroke-linecap="round"/>'),
    'handset': _svg(96, 96, '0 0 64 64', f'<path d="M17 6 C11 6 6 12 6 19 C6 40 24 58 45 58 C52 58 58 53 58 47 L56 41 L44 37 L38 43 C30 39 25 34 21 26 L27 20 L23 8 Z" fill="{PURPLE}" {_st}/>'),
    'talk': _svg(104, 96, '0 0 70 64', f'<path d="M6 8 H64 V44 H28 L14 58 V44 H6 Z" fill="{PURPLE}" {_st}/><circle cx="22" cy="26" r="4.5" fill="{CREAM}"/><circle cx="35" cy="26" r="4.5" fill="{CREAM}"/><circle cx="48" cy="26" r="4.5" fill="{CREAM}"/>'),
    'headset': _svg(104, 104, '0 0 100 100', f'<path d="M18 58 V48 a32 32 0 0 1 64 0 V58" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><rect x="10" y="52" width="18" height="28" rx="6" fill="{PURPLE}" {_st}/><rect x="72" y="52" width="18" height="28" rx="6" fill="{PURPLE}" {_st}/>'),
    'pot': _svg(120, 110, '0 0 80 72', f'<path d="M30 14 Q34 6 30 2 M42 14 Q46 6 42 2 M54 14 Q58 6 54 2" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><rect x="10" y="26" width="60" height="8" rx="4" fill="{PURPLE}" {_st}/><path d="M14 34 H66 V58 Q66 66 58 66 H22 Q14 66 14 58 Z" fill="{PURPLE}" {_st}/><path d="M14 40 H4 M66 40 H76" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'),
    'spray': _svg(110, 120, '0 0 64 72', f'<path d="M22 22 H40 V14 H24 Z" fill="{INK}"/><path d="M40 16 H52 V22 H40" fill="{INK}"/><path d="M20 30 Q20 22 28 22 H36 Q44 22 44 30 V64 Q44 68 40 68 H24 Q20 68 20 64 Z" fill="{PURPLE}" {_st}/><path d="M56 12 L62 8 M57 19 H63 M56 26 L62 30" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'),
    'shower': _svg(110, 120, '0 0 64 72', f'<path d="M10 70 V16 Q10 6 20 6 H34 Q42 6 42 14 V18" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M30 18 H54 L50 28 H34 Z" fill="{PURPLE}" {_st}/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{PURPLE}"/>' for x, y in ((36, 36), (42, 38), (48, 36), (38, 46), (46, 46), (42, 56)))),
    'shirt': _svg(120, 110, '0 0 80 72', f'<path d="M28 6 L8 16 L2 34 L16 38 V66 H64 V38 L78 34 L72 16 L52 6 Q40 18 28 6 Z" fill="{PURPLE}" {_st}/>'),
    'bag': _svg(96, 104, '0 0 64 70', f'<path d="M22 22 V16 Q22 6 32 6 Q42 6 42 16 V22" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M8 22 H56 L52 64 H12 Z" fill="{PURPLE}" {_st}/>'),
    'calendar': _svg(96, 96, '0 0 64 64', f'<rect x="6" y="12" width="52" height="46" rx="6" fill="{CREAM}" {_st}/><path d="M6 18 Q6 12 12 12 H52 Q58 12 58 18 V26 H6 Z" fill="{PURPLE}" {_st}/><path d="M20 6 V16 M44 6 V16" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><path d="M22 40 L29 47 L43 33" fill="none" stroke="{PURPLE}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'),
    'group': _svg(110, 96, '0 0 74 64', f'<circle cx="18" cy="22" r="8" fill="{PURPLE}"/><circle cx="56" cy="22" r="8" fill="{PURPLE}"/><path d="M4 54 C4 38 32 38 32 54 Z M42 54 C42 38 70 38 70 54 Z" fill="{PURPLE}"/><circle cx="37" cy="16" r="10" fill="{PURPLE}" {_st}/><path d="M20 60 C20 38 54 38 54 60 Z" fill="{PURPLE}" {_st}/>'),
    'bus': _svg(110, 110, '0 0 64 64', f'<rect x="8" y="6" width="48" height="46" rx="8" fill="{PURPLE}" {_st}/><rect x="14" y="13" width="36" height="16" rx="3" fill="{CREAM}"/><circle cx="18" cy="42" r="4" fill="{CREAM}"/><circle cx="46" cy="42" r="4" fill="{CREAM}"/><path d="M16 52 V60 M48 52 V60" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'),
    'person_f': _svg(110, 120, '0 0 60 66', f'<path d="M30 4 C18 4 16 14 16 22 C16 30 14 34 12 36 H48 C46 34 44 30 44 22 C44 14 42 4 30 4 Z" fill="{INK}"/><circle cx="30" cy="21" r="10" fill="{PURPLE}"/><path d="M8 64 C10 44 50 44 52 64 Z" fill="{PURPLE}" {_st}/>'),
    'person_m': _svg(110, 120, '0 0 60 66', f'<path d="M19 18 Q20 6 30 6 Q40 6 41 18 Q36 12 30 13 Q24 12 19 18 Z" fill="{INK}"/><circle cx="30" cy="21" r="10" fill="{PURPLE}"/><path d="M8 64 C10 44 50 44 52 64 Z" fill="{PURPLE}" {_st}/>'),
}

# ---------- compose ----------
def _run(a): subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y'] + a, check=True)
def _dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def fade_drift(d, s=0.05):
    """The approved transition: eased 0.7 s crossfade while both pictures drift ~5% (d = way the picture moves)."""
    q = '(1-P)'; E = f'if(lt({q},0.5),4*pow({q},3),1-pow(2-2*{q},3)/2)'
    dx, dy = {'down': (0, 1), 'up': (0, -1), 'right': (1, 0), 'left': (-1, 0), 'none': (0, 0)}[d]
    cx = lambda x: f'clip({x},0,W-1)'; cy = lambda y: f'clip({y},0,H-1)'
    pk = lambda f, x, y: f'if(eq(PLANE,0),{f}0({x},{y}),if(eq(PLANE,1),{f}1({x},{y}),{f}2({x},{y})))'
    A = pk('a', cx(f'X-{dx*s}*ld(1)*W'), cy(f'Y-{dy*s}*ld(1)*H')); B = pk('b', cx(f'X+{dx*s}*(1-ld(1))*W'), cy(f'Y+{dy*s}*(1-ld(1))*H'))
    return f"custom:expr='0*st(1,{E})+{A}*(1-ld(1))+{B}*ld(1)'"

def compose(v, seg, out, music, drift=None, end=None, LEAD=0.3, X=0.7, FPS=30, cover=None):
    """seg: [(kind, src, start, end, state_times)] in narration seconds. kind 'anim' (src = mp4), 'card' (src = card name),
    'end' (src = mp4, overlays the transparent card 'end'). Drawings are slowed only if too short; never zoomed."""
    D = v.D; os.chdir(D)
    END = end or seg[-1][3]; drift = drift or ['down', 'right', 'down', 'left', 'down', 'right', 'down', 'left', 'down']
    bounds = [0] + [s[3] + LEAD for s in seg[:-1]] + [END + LEAD]; clips = []
    for i, (kind, src, a, b, times) in enumerate(seg):
        d = bounds[i + 1] - bounds[i] + (X if i < len(seg) - 1 else 0); o = f'k{i}.mp4'; t0 = bounds[i]
        if kind in ('anim', 'end'):
            sp = min(1.0, _dur(src) / d)
            vf = f"setpts={1/sp:.4f}*PTS,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps={FPS},tpad=stop_mode=clone:stop_duration=3"
            if kind == 'end':
                ins = ['-i', src]; fc = f"[0:v]{vf}[b]"; prev = '[b]'
                for k, (p, t) in enumerate(zip(v.states['end'], times)):
                    ins += ['-loop', '1', '-i', p]
                    fc += f";[{k+1}:v]format=rgba,fade=in:st={t + LEAD - t0:.2f}:d=0.35:alpha=1[n{k}];{prev}[n{k}]overlay=shortest=1[o{k}]"; prev = f'[o{k}]'
                _run(ins + ['-filter_complex', fc + f";{prev}format=yuv420p[v]", '-map', '[v]', '-t', f'{d:.3f}', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', o])
            else:
                _run(['-i', src, '-vf', vf + ',format=yuv420p', '-t', f'{d:.3f}', '-an', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', o])
        else:
            pngs = v.states[src]; ins = []; fc = ''
            for k, p in enumerate(pngs):
                ins += ['-loop', '1', '-t', f'{d:.3f}', '-i', p]; fc += f"[{k}:v]fps={FPS},format=yuv420p[s{k}];"
            prev = '[s0]'
            for k in range(1, len(pngs)):
                fc += f"{prev}[s{k}]xfade=transition=fade:duration=0.25:offset={times[k] + LEAD - t0:.3f}[c{k}];"; prev = f'[c{k}]'
            fc += f"{prev}tpad=stop_mode=clone:stop_duration=30,trim=0:{d:.3f},setpts=PTS-STARTPTS,format=yuv420p[v]"
            _run(ins + ['-filter_complex', fc, '-map', '[v]', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', o])
        clips.append(o)
    fc = ''; prev = '[0:v]'
    for i in range(1, len(clips)):
        fc += f"{prev}[{i}:v]xfade=duration={X}:offset={bounds[i]:.3f}:transition={fade_drift(drift[i-1])}[x{i}];"; prev = f'[x{i}]'
    open('xf.fc', 'w').write(fc.rstrip(';')); args = []
    for c in clips: args += ['-i', c]
    _run(args + ['-filter_complex_script', 'xf.fc', '-map', prev, '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', 'body.mp4'])
    # captions track
    blank = f'{v.R}/blank.png'; _run(['-f', 'lavfi', '-i', 'color=c=black@0:s=1080x160,format=rgba', '-frames:v', '1', blank])
    lines, t = [], 0.0
    for p, a, b in v.caps:
        a += LEAD; b += LEAD
        if a > t + 0.01: lines += [f"file '{blank}'", f'duration {a - t:.3f}']
        lines += [f"file '{p}'", f'duration {b - max(a, t):.3f}']; t = b
    lines += [f"file '{blank}'", f'duration {END + LEAD - t:.3f}', f"file '{blank}'"]
    open('caps.txt', 'w').write('\n'.join(lines))
    _run(['-f', 'concat', '-safe', '0', '-i', 'caps.txt', '-vf', f'fps={FPS},format=rgba', '-c:v', 'qtrle', 'caps.mov'])
    total = END + LEAD; body = 'final_nocover.mp4'
    _run(['-i', 'body.mp4', '-i', 'caps.mov', '-i', 'vo.mp3', '-stream_loop', '-1', '-i', music, '-filter_complex',
          f"[0:v][1:v]overlay=0:1370:shortest=0,format=yuv420p,trim=0:{total:.3f}[v];"
          f"[2:a]adelay={int(LEAD*1000)}|{int(LEAD*1000)},aresample=48000,apad[vo];"
          f"[3:a]aresample=48000,atrim=0:{total:.3f},volume=0.13,afade=in:d=0.5,afade=out:st={total-1.5:.2f}:d=1.5[mu];"
          f"[vo][mu]amix=inputs=2:duration=first:normalize=0,atrim=0:{total:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[a]",
          '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', body])
    if cover:   # hold the grid cover for 0.5 s so Buffer can pick it (thumbnailOffset 250)
        _run(['-loop', '1', '-t', '0.5', '-i', cover, '-i', body, '-filter_complex',
              f'[0:v]fps={FPS},scale=1080:1920,setsar=1,format=yuv420p[c];[1:v]fps={FPS},setsar=1,format=yuv420p[m];[c][m]concat=n=2:v=1:a=0[v];'
              'anullsrc=r=48000:cl=stereo,atrim=0:0.5[s];[1:a]aresample=48000[a1];[s][a1]concat=n=2:v=0:a=1[a]',
              '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out])
    else: os.replace(body, out)
    return total

def story(video, out):
    """IG Story version (posted at +5 min, no caption): the finished video at 842x1498 with a feathered edge,
    over a blurred paper background taken from the top of its own first frame.
    setsar=1 matters: stretching the 160px strip to 1920 marks pixels 12x wide, and Instagram shows that as a thin band."""
    d = _dur(video); paper = os.path.splitext(out)[0] + '_paper.png'
    _run(['-ss', '0', '-i', video, '-frames:v', '1', '-vf', 'crop=1080:160:0:20,scale=1080:1920,setsar=1,gblur=sigma=25', paper])
    _run(['-i', video, '-loop', '1', '-t', f'{d}', '-i', KIT + '/story-mask.png', '-loop', '1', '-t', f'{d}', '-i', paper, '-filter_complex',
          '[0:v]scale=842:1498,format=rgba[v];[1:v]format=gray[m];[v][m]alphamerge[vm];[2:v]format=yuv420p[bg];[bg][vm]overlay=119:226:shortest=1,format=yuv420p,setsar=1[o]',
          '-map', '[o]', '-map', '0:a', '-t', f'{d}', '-c:v', 'libx264', '-crf', '19', '-preset', 'fast', '-c:a', 'copy', '-movflags', '+faststart', out])
    os.remove(paper)


# ---------- timing from the narration ----------
def _norm(w): return ''.join(c for c in w.lower() if c.isalnum())
def finder(words):
    """T('phrase', n=1): start time of the n-th place the phrase is spoken (matching ignores punctuation and case)."""
    toks = [_norm(x['w']) for x in words]
    def T(phrase, n=1):
        p = [_norm(x) for x in phrase.split()]; hits = [i for i in range(len(toks) - len(p) + 1) if toks[i:i + len(p)] == p]
        if len(hits) < n: raise KeyError(f'phrase not found: {phrase!r}')
        return words[hits[n - 1]]['s']
    return T

def crop_clip(src, box, out):
    """Crop an animation to the drawn area (box from the 768x1376 drawing) and fill 1080x1920, keeping it sharp."""
    k = 720 / box['W']
    x, y, w, h = [round(box[q] * k) for q in ('x', 'y', 'w', 'h')]; h = min(h, 1280 - y)
    _run(['-i', src, '-vf', f'crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,unsharp=5:5:0.5', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', out])

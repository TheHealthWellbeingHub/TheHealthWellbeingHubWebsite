# Grid-style cover (docs/provider-video-style.md, "Cover and posting"): logo at top, two-line Caveat title,
# line 2 purple with a hand-drawn underline, the drawing below on its own paper colour.
# The paper fades in behind the title, so a full-bleed drawing never sits under the words.
#   python cover.py <drawing.png> "Line one" "Line two" <out.jpg>
import html, os, subprocess, sys
KIT = os.path.dirname(os.path.abspath(__file__))
TPL = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@700&display=swap" rel="stylesheet">
<style>html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:PAPER url(BGIMG) 0 110px/1080px 1920px no-repeat}
.fade{position:absolute;left:0;right:0;top:0;height:820px;background:linear-gradient(PAPER 0,PAPER 600px,transparent 820px)}
.logo{position:absolute;left:510px;top:262px;width:60px;height:60px;border-radius:50%;background:url(LOGO) center/cover;opacity:.9}
.t{position:absolute;left:60px;right:60px;top:330px;text-align:center;font:700 112px/1.12 Caveat;white-space:nowrap}
.a{color:#2B2523}.b{color:#7A2A8C;display:inline-block;position:relative}
.b svg{position:absolute;left:8%;width:84%;bottom:-30px;height:26px}
</style></head><body><div class="fade"></div><div class="logo"></div><div class="t" id="t"><div class="a">L1</div><div class="b">L2<svg viewBox="0 0 100 10" preserveAspectRatio="none"><path d="M2 6 C30 2,70 3,98 5" stroke="#7A2A8C" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg></div></div>
<script>const t=document.getElementById('t');let s=112;while(t.scrollWidth>t.clientWidth&&s>70){s-=4;t.style.fontSize=s+'px';}</script></body></html>"""
def cover(drawing, l1, l2, out):
    bg = os.path.splitext(out)[0] + '_bg.png'
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', drawing, '-vf', 'scale=1080:1920:flags=lanczos', bg], check=True)
    rgb = subprocess.check_output(['ffmpeg', '-nostdin', '-loglevel', 'error', '-i', bg, '-vf', 'crop=1080:40:0:0,scale=1:1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    hp = os.path.splitext(out)[0] + '.html'
    open(hp, 'w').write(TPL.replace('BGIMG', bg).replace('LOGO', KIT + '/avatar_s.png').replace('PAPER', '#%02X%02X%02X' % tuple(rgb))
                        .replace('L1', html.escape(l1)).replace('L2', html.escape(l2)))
    png = os.path.splitext(out)[0] + '_raw.png'
    subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
await p.goto('file://{hp}');await p.waitForTimeout(1200);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({{path:'{png}'}});await b.close();}})()"""], check=True)
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', png, '-q:v', '2', out], check=True)
    for f in (png, hp, bg): os.remove(f)
if __name__ == '__main__': cover(*sys.argv[1:5])

"""shot707.py OUTDIR: the pictures for v707 (the card "About <icon>" of the right panel: USM colours consistent, no old names in "It can link").
   For each card: the card as published today (v704; the card is the same in v705 and v706) beside the card of the test copy v707, enlarged
   twice, black background (Jacques's), then the same on the white background. Cards: Value Code (the one he was looking at), Value Process,
   Data threat, Security Asset, Verifier. Also one whole window, 1440 x 900, of each build with the Value Code selected."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
from PIL import Image, ImageDraw, ImageFont
CARDS = [('VC', 'Value_Code'), ('VPr', 'Value_Process'), ('DTV', 'Data_threat'), ('SA', 'Security_Asset'), ('VER', 'Verifier')]
def run(p, ver, theme):
    _s.NAV = '/home/claude/site/index_v%s.html' % ver; R = Room(p)
    cx = R.b.new_context(viewport={'width': 1440, 'height': 1500}, device_scale_factor=2); pg = R.seat('trainer', owner=True, uid='u_owner', cx=cx)
    pg.evaluate("(t)=>{localStorage.setItem('usm-pae-explorer-theme',t); localStorage.setItem('usm-lang','en'); localStorage.setItem('usm-iss','0'); localStorage.removeItem('usm-build')}", theme); R.reload(pg)
    pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1400)
    codes = pg.evaluate("[...document.querySelectorAll('[data-bd-add]')].map(b=>b.getAttribute('data-bd-add'))"); files = {}
    for c, name in CARDS:
        pg.evaluate("i=>document.querySelectorAll('[data-bd-add]')[i].click()", codes.index(c)); pg.wait_for_timeout(1100)
        el = pg.query_selector('.bd-side .bd-about'); el.scroll_into_view_if_needed(); pg.mouse.move(700, 1480); pg.wait_for_timeout(300)
        f = f'{OUT}/_card_{name}_v{ver}_{theme}.png'; el.screenshot(path=f); files[c] = f
    if theme == 'dark':
        pg.set_viewport_size({'width': 1440, 'height': 900}); pg.evaluate("i=>document.querySelectorAll('[data-bd-add]')[i].click()", codes.index('VC')); pg.wait_for_timeout(1100)
        pg.evaluate("(()=>{const a=document.querySelector('.bd-side .bd-about'); if(a) a.scrollIntoView({block:'center'})})()"); pg.mouse.move(700, 880); pg.wait_for_timeout(500)
        pg.screenshot(path=f'{OUT}/window_Build_Value_Code_selected_v{ver}_black.png')
    print(ver, theme, 'page errors', pg.errs[:2], flush=True); R.close(); return files
def font(sz, bold=False):
    for f in (('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'), '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'):
        if os.path.exists(f): return ImageFont.truetype(f, sz)
    return ImageFont.load_default()
def pair(fa, fb, title, out, theme):
    a, b = Image.open(fa).convert('RGB'), Image.open(fb).convert('RGB'); bg = (0, 0, 0) if theme == 'dark' else (255, 255, 255); fg = (255, 255, 255) if theme == 'dark' else (17, 17, 17)
    pad, gap, head = 40, 80, 150; W = pad * 2 + a.width + gap + b.width; H = head + max(a.height, b.height) + pad
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    def fit(txt, x, y, room, sz, bold=True):
        while sz > 12 and d.textlength(txt, font=font(sz, bold)) > room: sz -= 1
        d.text((x, y), txt, fill=fg, font=font(sz, bold))
    fit(title, pad, 22, W - 2 * pad, 34)
    fit('TODAY · v704, published', pad, 94, a.width, 26); fit('TEST COPY · v707, not published', pad + a.width + gap, 94, b.width, 26)
    im.paste(a, (pad, head)); im.paste(b, (pad + a.width + gap, head)); d.line([(pad + a.width + gap // 2, head - 60), (pad + a.width + gap // 2, H - pad)], fill=(120, 120, 120), width=2)
    im.save(out); return im.size
COMPOSE = os.environ.get('COMPOSE_ONLY') == '1'
with sync_playwright() as p:
    for theme in ('dark', 'light'):
        A, B = ({c: f'{OUT}/_card_{name}_v{v}_{theme}.png' for c, name in CARDS} for v in ('704', '707')) if COMPOSE else (run(p, '704', theme), run(p, '707', theme)); tn = 'black' if theme == 'dark' else 'white'
        for c, name in CARDS:
            o = f'{OUT}/About_{name}_today_and_test_copy_v707_{tn}_background.png'
            print(o, pair(A[c], B[c], 'About %s · right panel of the canvas · %s background' % (name.replace('_', ' '), tn), o, theme), flush=True)

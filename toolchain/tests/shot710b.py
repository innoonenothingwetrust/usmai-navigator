"""shot708.py OUTDIR [cards|arrows|all]: the pictures for v708 (the rule of 7 Dec 2026, 12:11, on the card About and on the arrows of the canvas; blue codes white).
   cards : for each card, today's published v704 beside the test copy v708, enlarged twice, black then white background.
   arrows: the Build example with the four families on black, the same part of the canvas in v704 (today), v706 and v708, one under the other."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; WHAT = sys.argv[2] if len(sys.argv) > 2 else 'all'; os.makedirs(OUT, exist_ok=True)
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
from PIL import Image, ImageDraw, ImageFont
CARDS = [('VC', 'Value_Code'), ('VPr', 'Value_Process'), ('DTV', 'Data_threat'), ('SA', 'Security_Asset'), ('AP', 'Assurance_Program')]
NEW = '710'
def font(sz, bold=False):
    for f in (('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'), '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'):
        if os.path.exists(f): return ImageFont.truetype(f, sz)
    return ImageFont.load_default()
def cards(p, ver, theme):
    _s.NAV = '/home/claude/site/index_v%s.html' % ver; R = Room(p)
    cx = R.b.new_context(viewport={'width': 1440, 'height': 1500}, device_scale_factor=2); pg = R.seat('trainer', owner=True, uid='u_owner', cx=cx)
    pg.evaluate("(t)=>{localStorage.setItem('usm-pae-explorer-theme',t); localStorage.setItem('usm-lang','en'); localStorage.setItem('usm-iss','0'); localStorage.removeItem('usm-build')}", theme); R.reload(pg)
    pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1400)
    codes = pg.evaluate("[...document.querySelectorAll('[data-bd-add]')].map(b=>b.getAttribute('data-bd-add'))"); files = {}
    for c, name in CARDS:
        pg.evaluate("i=>document.querySelectorAll('[data-bd-add]')[i].click()", codes.index(c)); pg.wait_for_timeout(1100)
        el = pg.query_selector('.bd-side .bd-about'); el.scroll_into_view_if_needed(); pg.mouse.move(700, 1480); pg.wait_for_timeout(300)
        f = f'{OUT}/_card_{name}_v{ver}_{theme}.png'; el.screenshot(path=f); files[c] = f
    print(ver, theme, 'cards · page errors', pg.errs[:2], flush=True); R.close(); return files
def pair(fa, fb, title, out, theme):
    a, b = Image.open(fa).convert('RGB'), Image.open(fb).convert('RGB'); bg = (0, 0, 0) if theme == 'dark' else (255, 255, 255); fg = (255, 255, 255) if theme == 'dark' else (17, 17, 17)
    pad, gap, head = 40, 80, 150; W = pad * 2 + a.width + gap + b.width; H = head + max(a.height, b.height) + pad
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    def fit(txt, x, y, room, sz, bold=True):
        while sz > 12 and d.textlength(txt, font=font(sz, bold)) > room: sz -= 1
        d.text((x, y), txt, fill=fg, font=font(sz, bold))
    fit(title, pad, 22, W - 2 * pad, 34)
    fit('TODAY · v704, published', pad, 94, a.width, 26); fit('TEST COPY · v%s, not published' % NEW, pad + a.width + gap, 94, b.width, 26)
    im.paste(a, (pad, head)); im.paste(b, (pad + a.width + gap, head)); d.line([(pad + a.width + gap // 2, head - 60), (pad + a.width + gap // 2, H - pad)], fill=(120, 120, 120), width=2)
    im.save(out); return im.size
def canvas(p, ver):
    _s.NAV = '/home/claude/site/index_v%s.html' % ver; R = Room(p)
    cx = R.b.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=2); pg = R.seat('trainer', owner=True, uid='u_owner', cx=cx)
    pg.evaluate("()=>{localStorage.setItem('usm-pae-explorer-theme','dark'); localStorage.setItem('usm-lang','en'); localStorage.setItem('usm-iss','0'); localStorage.setItem('usm-bd-left','closed'); localStorage.removeItem('usm-build')}"); R.reload(pg)
    pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
    if pg.query_selector('[data-bd-act="ex-pick"]'): pg.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); pg.wait_for_timeout(500)
    pg.select_option('#bd-ex', 'l3-data'); pg.wait_for_timeout(1700)
    pg.evaluate("document.querySelector('[data-fs=\"#bd-fsbox\"]')?.click()"); pg.wait_for_timeout(900); pg.evaluate("document.querySelector('[data-bd-grow=\"all\"]')?.click()"); pg.wait_for_timeout(1100)
    pg.mouse.move(720, 890); pg.wait_for_timeout(500)
    box = pg.evaluate("(()=>{const g=[...document.querySelectorAll('#bdsvg g.bd-n, #bdsvg .bd-e')]; let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9; g.forEach(e=>{const r=e.getBoundingClientRect(); if(!r.width) return; x0=Math.min(x0,r.left); y0=Math.min(y0,r.top); x1=Math.max(x1,r.right); y1=Math.max(y1,r.bottom)}); return [x0,y0,x1,y1]})()")
    f = f'{OUT}/_canvas_v{ver}_black.png'; x0, y0, x1, y1 = box; clip = {'x': max(0, x0 - 24), 'y': max(0, y0 - 24), 'width': min(1440, x1 + 24) - max(0, x0 - 24), 'height': min(900, y1 + 24) - max(0, y0 - 24)}
    pg.screenshot(path=f, clip=clip); print(ver, 'canvas', [round(v) for v in box], 'page errors', pg.errs[:2], flush=True); R.close(); return f
def stack(files, labels, title, out):
    ims = [Image.open(f).convert('RGB') for f in files]; pad, head, lab = 40, 110, 64; W = max(i.width for i in ims) + 2 * pad; H = head + sum(i.height + lab + 30 for i in ims) + pad
    im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im); d.text((pad, 26), title, fill=(255, 255, 255), font=font(38, True)); y = head
    for i, l in zip(ims, labels):
        d.text((pad, y + 10), l, fill=(255, 255, 255), font=font(30, True)); y += lab; im.paste(i, (pad, y)); d.rectangle([pad - 1, y - 1, pad + i.width, y + i.height], outline=(90, 90, 90)); y += i.height + 30
    im.save(out); return im.size
with sync_playwright() as p:
    if WHAT in ('cards', 'all'):
        for theme in ('dark', 'light'):
            A, B = cards(p, '704', theme), cards(p, NEW, theme); tn = 'black' if theme == 'dark' else 'white'
            for c, name in CARDS:
                o = f'{OUT}/About_{name}_today_and_test_copy_v{NEW}_{tn}_background.png'
                print(o, pair(A[c], B[c], 'About %s · right panel of the canvas · %s background' % (name.replace('_', ' '), tn), o, theme), flush=True)
    if WHAT in ('arrows', 'all'):
        F = [canvas(p, v) for v in ('704', '706', NEW)]
        o = f'{OUT}/Arrows_on_black_today_v706_and_test_copy_v{NEW}.png'
        print(o, stack(F, ['TODAY · v704, published: arrows in their colours', 'v706 (the pictures of 11:14): line, action and number white', 'TEST COPY · v%s: line and action white, the number in its USM colour' % NEW], 'The arrows of the canvas · black background · the example of Build', o), flush=True)

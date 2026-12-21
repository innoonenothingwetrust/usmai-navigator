"""shot710c.py OUTDIR: the three views of shot709.py taken again with v710 (the Build view is the same picture as the one of shot710.py). The pictures for v709 (black background: red everywhere, action terms white, the connectors of the PAE view white).
   Three views on black, each as published today (v704) and in the test copy v709, one under the other:
   1. Build, the example with the four families: the canvas and the checks at the right;
   2. Threat Registry, a threat class opened: the list of its threats (the word "Threat" before each);
   3. Expressions, a PAE: its tags and its PAE view, enlarged twice."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); OLD, NEW = '704', '710'
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
from PIL import Image, ImageDraw, ImageFont
def font(sz, bold=False):
    f = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    return ImageFont.truetype(f, sz) if os.path.exists(f) else ImageFont.load_default()
VIEWS = [('1_Build_example_canvas_and_checks', 'Build · the example with the four families · black background'),
         ('3_Threat_Registry_the_threats_of_a_class', 'Threat Registry · the threats of a class · black background'),
         ('4_Expressions_a_PAE_tags_and_PAE_view', 'Expressions · a PAE: its tags and its PAE view · black background')]
def run(p, ver):
    _s.NAV = '/home/claude/site/index_v%s.html' % ver; R = Room(p); F = {}
    cx = R.b.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=2); pg = R.seat('trainer', owner=True, uid='u_owner', cx=cx)
    pg.evaluate("()=>{localStorage.setItem('usm-pae-explorer-theme','dark'); localStorage.setItem('usm-lang','en'); localStorage.setItem('usm-iss','0'); localStorage.setItem('usm-chk-open','1'); localStorage.setItem('usm-bd-left','closed'); localStorage.removeItem('usm-build')}"); R.reload(pg)
    def shot(name, clip=None): pg.mouse.move(2, 2); pg.wait_for_timeout(900); F[name] = f'{OUT}/_{name}_v{ver}.png'; pg.screenshot(path=F[name], clip=clip) if clip else pg.screenshot(path=F[name])
    pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
    if pg.query_selector('[data-bd-act="ex-pick"]'): pg.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); pg.wait_for_timeout(500)
    pg.select_option('#bd-ex', 'l3-data'); pg.wait_for_timeout(1700); shot(VIEWS[0][0], {'x': 80, 'y': 310, 'width': 1330, 'height': 590})
    pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(1300)
    pg.evaluate("(()=>{const e=document.querySelector('#t-threats tbody tr button, #t-threats tbody tr, .map button.vt, [data-tq]'); if(e) e.click()})()"); pg.wait_for_timeout(1500)
    pg.evaluate("(()=>{const k=document.querySelectorAll('.th .k.kr')[2]||document.querySelector('.k.kr'); if(k) k.scrollIntoView({block:'center'})})()"); pg.wait_for_timeout(700)
    box = pg.evaluate("(()=>{const k=[...document.querySelectorAll('button.th')].filter(e=>{const r=e.getBoundingClientRect(); return r.top>60&&r.bottom<880}); if(!k.length) return null; const a=k[0].getBoundingClientRect(), b=k[Math.min(k.length-1,5)].getBoundingClientRect(); return [a.left, a.top, a.right, b.bottom]})()")
    shot(VIEWS[1][0], {'x': max(0, box[0] - 12), 'y': max(0, box[1] - 12), 'width': min(1440, box[2] + 12) - max(0, box[0] - 12), 'height': box[3] - box[1] + 24} if box else None)
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(1500); pg.evaluate("window.scrollTo(0,0); document.querySelectorAll('main, #detail').forEach(e=>e.scrollTop=0)"); shot(VIEWS[2][0], {'x': 440, 'y': 210, 'width': 960, 'height': 290})
    print(ver, 'page errors', pg.errs[:2], flush=True); R.close(); return F
def stack(fa, fb, title, out):
    a, b = Image.open(fa).convert('RGB'), Image.open(fb).convert('RGB'); pad, head, lab = 30, 86, 60; W = max(a.width, b.width) + 2 * pad; H = head + a.height + b.height + 2 * lab + 30 + pad
    im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    def fit(txt, x, y, room, sz):
        while sz > 14 and d.textlength(txt, font=font(sz, True)) > room: sz -= 1
        d.text((x, y), txt, fill=(255, 255, 255), font=font(sz, True))
    fit(title, pad, 22, W - 2 * pad, 38); y = head
    for i, l in ((a, 'TODAY · v%s, published' % OLD), (b, 'TEST COPY · v%s, not published' % NEW)):
        fit(l, pad, y + 12, W - 2 * pad, 30); y += lab; im.paste(i, (pad, y)); d.rectangle([pad - 1, y - 1, pad + i.width, y + i.height], outline=(90, 90, 90)); y += i.height + 30
    im.save(out); return im.size
with sync_playwright() as p:
    A, B = run(p, OLD), run(p, NEW)
    for n, t in VIEWS:
        o = f'{OUT}/Black_{n}_today_and_test_copy_v{NEW}.png'; print(o, stack(A[n], B[n], t, o), flush=True)

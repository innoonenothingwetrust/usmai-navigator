"""shot710.py OUTDIR: the pictures for v710 (black background: the blue numbers white; the lines white while building and in the answer picture of a game).
   Two views on black, each as published today (v704) and in the test copy v710, one under the other:
   1. Build, the example with the four families: the canvas and the checks at the right;
   2. Games, "Choose the Protection" after the freeze, with the scenario of the deck slide: the answer picture (a PAE drawn as a model)."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); OLD, NEW = '704', '710'
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
from PIL import Image, ImageDraw, ImageFont
def font(sz, bold=False):
    f = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    return ImageFont.truetype(f, sz) if os.path.exists(f) else ImageFont.load_default()
VIEWS = [('1_Build_example_canvas_and_checks', 'Build · the example with the four families · black background'),
         ('2_Game_answer_picture', 'Games · "Choose the Protection" · the answer picture · black background')]
def run(p, ver):
    _s.NAV = '/home/claude/site/index_v%s.html' % ver; R = Room(p); F = {}
    cx = R.b.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=2); pg = R.seat('trainer', owner=True, uid='u_owner', cx=cx)
    pg.evaluate("()=>{localStorage.setItem('usm-pae-explorer-theme','dark'); localStorage.setItem('usm-lang','en'); localStorage.setItem('usm-iss','0'); localStorage.setItem('usm-chk-open','1'); localStorage.setItem('usm-bd-left','closed'); localStorage.removeItem('usm-build')}"); R.reload(pg)
    def shot(name, clip=None): pg.mouse.move(2, 2); pg.wait_for_timeout(900); F[name] = f'{OUT}/_{name}_v{ver}.png'; pg.screenshot(path=F[name], clip=clip) if clip else pg.screenshot(path=F[name])
    pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
    if pg.query_selector('[data-bd-act="ex-pick"]'): pg.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); pg.wait_for_timeout(500)
    pg.select_option('#bd-ex', 'l3-data'); pg.wait_for_timeout(1700); shot(VIEWS[0][0], {'x': 80, 'y': 310, 'width': 1330, 'height': 590})
    pg.evaluate("document.getElementById('m-games').click()"); pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelector('[data-gm-pick=\"E8\"]').click()"); pg.wait_for_timeout(900)
    if pg.evaluate("document.querySelector('[data-gm-act=\"freeze\"]').getAttribute('aria-pressed')") != 'true': pg.evaluate("document.querySelector('[data-gm-act=\"freeze\"]').click()"); pg.wait_for_timeout(700)
    if not pg.query_selector('#gm-answer'): pg.evaluate("document.querySelector('[data-gm-act=\"answer\"]').click()"); pg.wait_for_timeout(1300)
    if pg.query_selector('#gm-answer [data-gm-act="preset"]'): pg.evaluate("document.querySelector('#gm-answer [data-gm-act=\"preset\"]').click()"); pg.wait_for_timeout(1500)      # the scenario of the deck slide: the same PAE in both builds (the game draws its scenario at random otherwise)
    print(ver, 'answer drawn for', pg.evaluate("(document.querySelector('#gm-answer h4')||{}).textContent"), '|', pg.evaluate("(document.querySelector('#gm-answer .gm-anslinks')||{textContent:''}).textContent.slice(0,90)"), flush=True)
    pg.evaluate("document.querySelector('#gm-answer .gm-anspic').scrollIntoView({block:'center'})"); pg.wait_for_timeout(700)
    b = pg.evaluate("(()=>{const r=document.querySelector('#gm-answer .gm-anspic').getBoundingClientRect(); return [r.left,r.top,r.width,r.height]})()")
    x0 = max(0, b[0]); shot(VIEWS[1][0], {'x': x0, 'y': max(0, b[1]), 'width': min(1440 - x0, b[2]), 'height': min(900 - max(0, b[1]), b[3])})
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

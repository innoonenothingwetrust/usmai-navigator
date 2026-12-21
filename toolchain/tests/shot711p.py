"""shot711p.py OUTDIR: the pictures of v711 AS PUBLISHED (7 Dec 2026, 18:07), with the labels of a published build; made from shot711.py.
   shot711.py OUTDIR: the pictures for the test copy v711 (black background: the lines in their USM colour again; Jacques, 7 Dec 2026, 16:29).
   Three views on black, one build under the other:
   1. Build, the example with the four families: this morning (v704), today (v710, published), the test copy (v711);
   2. Games, "Choose the Protection" after the freeze, the scenario of the deck slide: the answer picture: v710 and v711;
   3. Expressions, a PAE: its PAE view: v710 and v711."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
from PIL import Image, ImageDraw, ImageFont
def font(sz, bold=False):
    f = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    return ImageFont.truetype(f, sz) if os.path.exists(f) else ImageFont.load_default()
LAB = {'704': 'v704, published 7 Dec 07:47: lines, words and numbers in colour', '710': 'v710, published 7 Dec 15:16: lines white', '711': 'v711, published 7 Dec 18:07: lines in colour, action words white'}
VIEWS = [('1_Build_example_canvas', 'Build · the example with the four families · black background', ('704', '710', '711')),
         ('2_Game_answer_picture', 'Games · "Choose the Protection" · the answer picture · black background', ('710', '711')),
         ('3_Expressions_PAE_view', 'Expressions · a PAE · its PAE view · black background', ('710', '711'))]
def run(p, ver, full):
    _s.NAV = '/home/claude/site/index_v%s.html' % ver; R = Room(p); F = {}
    cx = R.b.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=2); pg = R.seat('trainer', owner=True, uid='u_owner', cx=cx)
    pg.evaluate("()=>{localStorage.setItem('usm-pae-explorer-theme','dark'); localStorage.setItem('usm-lang','en'); localStorage.setItem('usm-iss','0'); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-bd-left','closed'); localStorage.removeItem('usm-build')}"); R.reload(pg)
    def shot(name, clip=None): pg.mouse.move(2, 2); pg.wait_for_timeout(900); F[name] = f'{OUT}/_{name}_v{ver}.png'; pg.screenshot(path=F[name], clip=clip) if clip else pg.screenshot(path=F[name])
    pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
    if pg.query_selector('[data-bd-act="ex-pick"]'): pg.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); pg.wait_for_timeout(500)
    pg.select_option('#bd-ex', 'l3-data'); pg.wait_for_timeout(1700)
    b = pg.evaluate("(()=>{const r=document.getElementById('bdsvg').getBoundingClientRect(); return [r.left,r.top,r.width,r.height]})()"); print(ver, 'canvas box', [round(x) for x in b], flush=True)
    shot(VIEWS[0][0], {'x': max(0, b[0]), 'y': max(0, b[1]), 'width': min(1440 - max(0, b[0]), b[2]), 'height': min(900 - max(0, b[1]), b[3])})
    if full:
        pg.evaluate("document.getElementById('m-games').click()"); pg.wait_for_timeout(1200)
        pg.evaluate("document.querySelector('[data-gm-pick=\"E8\"]').click()"); pg.wait_for_timeout(900)
        if pg.evaluate("document.querySelector('[data-gm-act=\"freeze\"]').getAttribute('aria-pressed')") != 'true': pg.evaluate("document.querySelector('[data-gm-act=\"freeze\"]').click()"); pg.wait_for_timeout(700)
        if not pg.query_selector('#gm-answer'): pg.evaluate("document.querySelector('[data-gm-act=\"answer\"]').click()"); pg.wait_for_timeout(1300)
        if pg.query_selector('#gm-answer [data-gm-act="preset"]'): pg.evaluate("document.querySelector('#gm-answer [data-gm-act=\"preset\"]').click()"); pg.wait_for_timeout(1500)
        print(ver, 'answer drawn for', pg.evaluate("(document.querySelector('#gm-answer h4')||{}).textContent"), flush=True)
        pg.evaluate("document.querySelector('#gm-answer .gm-anspic').scrollIntoView({block:'center'})"); pg.wait_for_timeout(700)
        b = pg.evaluate("(()=>{const r=document.querySelector('#gm-answer .gm-anspic').getBoundingClientRect(); return [r.left,r.top,r.width,r.height]})()")
        x0 = max(0, b[0]); shot(VIEWS[1][0], {'x': x0, 'y': max(0, b[1]), 'width': min(1440 - x0, b[2]), 'height': min(900 - max(0, b[1]), b[3])})
        pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(1500); pg.evaluate("window.scrollTo(0,0); document.querySelectorAll('main, #detail').forEach(e=>e.scrollTop=0)"); pg.wait_for_timeout(400)
        b = pg.evaluate("(()=>{const e=document.querySelector('svg.pv'); if(!e) return null; e.scrollIntoView({block:'center'}); const r=e.getBoundingClientRect(); return [r.left,r.top,r.width,r.height]})()"); pg.wait_for_timeout(500)
        b = pg.evaluate("(()=>{const e=document.querySelector('svg.pv'); const r=e.getBoundingClientRect(); return [r.left,r.top,r.width,r.height]})()"); print(ver, 'PAE view box', [round(x) for x in b], flush=True)
        shot(VIEWS[2][0], {'x': max(0, b[0] - 10), 'y': max(0, b[1] - 10), 'width': min(1440 - max(0, b[0] - 10), b[2] + 20), 'height': min(900 - max(0, b[1] - 10), b[3] + 20)})
    print(ver, 'page errors', pg.errs[:2], flush=True); R.close(); return F
def stack(files, labs, title, out):
    ims = [Image.open(f).convert('RGB') for f in files]; pad, head, lab = 30, 86, 60; W = max(i.width for i in ims) + 2 * pad; H = head + sum(i.height for i in ims) + len(ims) * (lab + 30) + pad
    im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    def fit(txt, x, y, room, sz):
        while sz > 14 and d.textlength(txt, font=font(sz, True)) > room: sz -= 1
        d.text((x, y), txt, fill=(255, 255, 255), font=font(sz, True))
    fit(title, pad, 22, W - 2 * pad, 38); y = head
    for i, l in zip(ims, labs):
        fit(l, pad, y + 12, W - 2 * pad, 30); y += lab; im.paste(i, (pad, y)); d.rectangle([pad - 1, y - 1, pad + i.width, y + i.height], outline=(90, 90, 90)); y += i.height + 30
    im.save(out); return im.size
with sync_playwright() as p:
    F = {'704': run(p, '704', False), '710': run(p, '710', True), '711': run(p, '711', True)}
    for n, t, vs in VIEWS:
        o = f'{OUT}/Published_{n}_v711.png'; print(o, stack([F[v][n] for v in vs], [LAB[v] for v in vs], t, o), flush=True)

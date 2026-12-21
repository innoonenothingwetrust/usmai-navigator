"""shot711b.py OUTDIR: one picture for his question of 7 Dec 2026, 16:39 ("Would a slightly thicker line also help"): the PAE view of a PAE
   (Expressions) on the black background, in the test copy v711, with its thin lines drawn five ways. The variants are styles put on the
   test copy for the picture only: no build holds them yet."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
from PIL import Image, ImageDraw, ImageFont
def font(sz, bold=False):
    f = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    return ImageFont.truetype(f, sz) if os.path.exists(f) else ImageFont.load_default()
D = ':root[data-theme="dark"] svg.pv '
VAR = [('A', 'A · the test copy as built: USM colours, thin, part strength (blue 45%)', ''),
       ('B', 'B · slightly thicker, same strength', D + '.pv-eb,' + D + '.pv-eo{stroke-width:2px}' + D + '.pv-er{stroke-width:2.6px}'),
       ('C', 'C · full strength, same thickness', D + '.pv-e{stroke-opacity:1}'),
       ('D', 'D · slightly thicker and full strength', D + '.pv-eb,' + D + '.pv-eo{stroke-width:2px}' + D + '.pv-er{stroke-width:2.6px}' + D + '.pv-e{stroke-opacity:1}'),
       ('E', 'E · white, as published today (v710)', D + '.pv-e{stroke:#FFFFFF}')]
with sync_playwright() as p:
    _s.NAV = '/home/claude/site/index_v711.html'; R = Room(p)
    cx = R.b.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=2); pg = R.seat('trainer', owner=True, uid='u_owner', cx=cx)
    pg.evaluate("()=>{localStorage.setItem('usm-pae-explorer-theme','dark'); localStorage.setItem('usm-lang','en'); localStorage.removeItem('usm-build')}"); R.reload(pg)
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(1500); pg.evaluate("document.querySelector('svg.pv').scrollIntoView({block:'center'})"); pg.wait_for_timeout(600)
    b = pg.evaluate("(()=>{const r=document.querySelector('svg.pv').getBoundingClientRect(); return [r.left,r.top,r.width,r.height]})()"); clip = {'x': max(0, b[0] - 10), 'y': max(0, b[1] - 10), 'width': b[2] + 20, 'height': b[3] + 20}
    pg.evaluate("(()=>{const s=document.createElement('style'); s.id='var711'; document.head.appendChild(s)})()"); files = []; meas = {}
    for k, lab, css in VAR:
        pg.evaluate("(c)=>{document.getElementById('var711').textContent=c}", css); pg.mouse.move(2, 2); pg.wait_for_timeout(500)
        meas[k] = pg.evaluate("[...document.querySelectorAll('svg.pv .pv-e')].map(e=>{const cs=getComputedStyle(e); return [(e.getAttribute('class')||'').replace('pv-e ',''), cs.stroke, cs.strokeWidth, cs.strokeOpacity]})")
        f = f'{OUT}/_pv_{k}.png'; pg.screenshot(path=f, clip=clip); files.append((f, lab)); print(k, meas[k], flush=True)
    print('page errors', pg.errs[:2]); R.close()
ims = [Image.open(f).convert('RGB') for f, _ in files]; pad, head, lab = 30, 130, 56; W = ims[0].width + 2 * pad; H = head + sum(i.height for i in ims) + len(ims) * (lab + 22) + pad
im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
def fit(txt, x, y, room, sz, bold=True):
    while sz > 14 and d.textlength(txt, font=font(sz, bold)) > room: sz -= 1
    d.text((x, y), txt, fill=(255, 255, 255), font=font(sz, bold))
fit('Expressions · the PAE view of a PAE · black background · the thin lines drawn five ways', pad, 20, W - 2 * pad, 36)
fit('Look at the curve from the blue triangle to the blue circle. A to D are in USM colours. Only A and E exist in a build.', pad, 76, W - 2 * pad, 26, False); y = head
for i, (_, l) in zip(ims, files):
    fit(l, pad, y + 10, W - 2 * pad, 28); y += lab; im.paste(i, (pad, y)); d.rectangle([pad - 1, y - 1, pad + i.width, y + i.height], outline=(90, 90, 90)); y += i.height + 22
o = f'{OUT}/Black_4_PAE_view_thin_lines_five_ways_test_copy_v711.png'; im.save(o); print(o, im.size)

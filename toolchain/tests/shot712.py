"""shot712.py OUTDIR [LABEL712]: the pictures for v712 (Jacques, 7 Dec 2026, 19:14: the impact of the BIA moves to the Value Process).
   Step A2 of the BIA, the bank example, the Value Process T1 (two sub-processes, three threat lines), laptop width 1440 px:
   1. black, English: v711 (published) · v712 · v712 with three categories left at "–"
   2. v712, black, Japanese          3. v712, white, English          4. v712, the left panel of A2 (what to do), black, English and Japanese"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); L712 = sys.argv[2] if len(sys.argv) > 2 else 'v712, the test copy'
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
from PIL import Image, ImageDraw, ImageFont
def font(sz, bold=False):
    f = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    return ImageFont.truetype(f, sz) if os.path.exists(f) else ImageFont.load_default()
def run(p, ver, theme, lang, variants):
    _s.NAV = '/home/claude/site/index_v%s.html' % ver; R = Room(p); F = {}
    cx = R.b.new_context(viewport={'width': 1440, 'height': 1250}, device_scale_factor=2); pg = R.seat('trainer', owner=True, uid='u_owner', cx=cx)
    pg.evaluate("([t,l])=>{localStorage.setItem('usm-pae-explorer-theme',t); localStorage.setItem('usm-lang',l)}", [theme, lang]); R.reload(pg)
    work(pg); pg.wait_for_timeout(400)
    if not pg.query_selector('[data-wkx="pick"]'): work(pg)
    pg.select_option('[data-wkx="pick"]', 'bank|3'); pg.wait_for_timeout(2200)
    pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelector('[data-bia-step=\"a2\"]').click()"); pg.wait_for_timeout(700)
    def t1(): pg.evaluate("()=>{const tr=[...document.querySelectorAll('#detail table.bia-t tbody tr')].find(r=>((r.querySelector('.bia-tid')||{}).innerText||'').trim()==='T1'); const b=tr&&tr.querySelector('[data-bia-act=\"focus\"]'); if(b) b.click()}"); pg.wait_for_timeout(700)
    def fold(): pg.evaluate("()=>{document.querySelectorAll('#detail details').forEach(d=>{ if(d.open && d.querySelector('svg')) d.open=false })}"); pg.wait_for_timeout(400)
    def table(name):
        fold(); pg.mouse.move(2, 2); pg.evaluate("()=>{const T=document.querySelector('#detail table.bia-t'); T.scrollIntoView({block:'start'}); document.getElementById('detail').scrollTop-=70}"); pg.wait_for_timeout(700)
        b = pg.evaluate("()=>{const T=document.querySelector('#detail table.bia-t').getBoundingClientRect(), n=[...document.querySelectorAll('#detail p.gm-muted')].slice(-1)[0].getBoundingClientRect(), l=document.querySelector('#detail p.lede').getBoundingClientRect(); return [Math.min(T.left,l.left)-8, Math.max(0,l.top-8), Math.max(T.right,n.right)+8, n.bottom+8]}")
        F[name] = f'{OUT}/_{name}_v{ver}_{theme}_{lang}.png'; pg.screenshot(path=F[name], clip={'x': max(0, b[0]), 'y': b[1], 'width': min(1440, b[2]) - max(0, b[0]), 'height': min(1250, b[3]) - b[1]})
    t1(); table('a2')
    if 'cats' in variants:
        for k in ('g', 'r', 'l'): pg.select_option('tr.bia-imp select[data-bia-k="%s"]' % k, ''); pg.wait_for_timeout(700)
        table('a2cats')
    if 'side' in variants:
        pg.evaluate("()=>{const s=document.getElementById('bia-side'); s.scrollTop=0; if(s.parentElement) s.parentElement.scrollTop=0}"); pg.wait_for_timeout(400)
        b = pg.evaluate("()=>{const d=document.getElementById('bia-gd').getBoundingClientRect(); return [d.left-10, d.top-10, d.right+10, d.bottom+10]}")
        F['side'] = f'{OUT}/_side_v{ver}_{theme}_{lang}.png'; pg.screenshot(path=F['side'], clip={'x': max(0, b[0]), 'y': max(0, b[1]), 'width': b[2] - max(0, b[0]), 'height': min(1250, b[3]) - max(0, b[1])})
    print(ver, theme, lang, 'page errors', pg.errs[:2], flush=True); R.close(); return F
def stack(files, labs, title, out, bg=(0, 0, 0), ink=(255, 255, 255), side=False):
    ims = [Image.open(f).convert('RGB') for f in files]; pad, head, lab = 30, 86, 60
    if side:
        W = sum(i.width for i in ims) + (len(ims) + 1) * pad; H = head + lab + max(i.height for i in ims) + pad
    else:
        W = max(i.width for i in ims) + 2 * pad; H = head + sum(i.height for i in ims) + len(ims) * (lab + 30) + pad
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    def fit(txt, x, y, room, sz):
        while sz > 14 and d.textlength(txt, font=font(sz, True)) > room: sz -= 1
        d.text((x, y), txt, fill=ink, font=font(sz, True))
    fit(title, pad, 22, W - 2 * pad, 38); y = head; x = pad
    for i, l in zip(ims, labs):
        if side:
            fit(l, x, y + 12, i.width, 28); im.paste(i, (x, y + lab)); d.rectangle([x - 1, y + lab - 1, x + i.width, y + lab + i.height], outline=(110, 110, 110)); x += i.width + pad
        else:
            fit(l, pad, y + 12, W - 2 * pad, 30); y += lab; im.paste(i, (pad, y)); d.rectangle([pad - 1, y - 1, pad + i.width, y + i.height], outline=(110, 110, 110)); y += i.height + 30
    im.save(out); return im.size
with sync_playwright() as p:
    A = run(p, '711', 'dark', 'en', ()); B = run(p, '712', 'dark', 'en', ('cats', 'side')); J = run(p, '712', 'dark', 'ja', ('side',)); W = run(p, '712', 'light', 'en', ())
    T = 'BIA · step A2 · the bank example, Value Process T1 · black background'
    print(stack([A['a2'], B['a2'], B['a2cats']], ['v711, published 7 Dec 18:07: five categories on every threat line', L712 + ': the five categories once, on the Value Process; a threat line has its likelihood only', L712 + ': Geographic, Reputational, Legal & regulatory left at "–": II = (4 + 5) / 2 = 4.5 → 5'], T, f'{OUT}/v712_1_A2_black_v711_and_v712.png'))
    print(stack([J['a2']], [L712 + ', Japanese'], 'BIA · step A2 · the bank example, Value Process T1 · Japanese', f'{OUT}/v712_2_A2_black_Japanese.png'))
    print(stack([W['a2']], [L712 + ', white background'], 'BIA · step A2 · the bank example, Value Process T1 · white background', f'{OUT}/v712_3_A2_white.png', bg=(255, 255, 255), ink=(0, 0, 0)))
    print(stack([B['side'], J['side']], ['English', 'Japanese'], L712 + ' · the left panel of A2: what to do', f'{OUT}/v712_4_A2_left_panel.png', side=True))

"""shot706.py OUTDIR: the pictures for v706 (on the black background the arrows of the canvas and their number and action are white),
   on v705 (the arrows in the colour of their family, as published in v704) and on v706, 1440 x 900.
   1. the project, the example "bank" through Day 3 (value, threat and security arrows), the canvas in full screen so that it is large;
   2. Build, an example picture with the four families (value, threat, security, assurance);
   3. the same two on the white background (v706: unchanged);
   4. a USM level figure of Theory on black.
   Prints, for each picture, the colours the browser really uses (stroke of the arrows, fill of their words and heads, fill of the icons)."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
import seats
src = open('/home/claude/tests/t_k705.py').read(); sys.argv = sys.argv[:1]
exec(src[:src.index("STATE = ")])            # the head of the test: the harness
COL = """(()=>{const S=(e,p)=>getComputedStyle(e)[p]; const svg=[...document.querySelectorAll('svg')].filter(s=>s.querySelector('.bd-e')); const o={};
  svg.forEach(s=>{ s.querySelectorAll('.bd-e').forEach(g=>{const p=g.querySelector('path:not(.bd-eh)'), t=g.querySelector('.bd-lt:not(.bd-ev)'); if(!p) return; const lab=(t&&t.textContent||'').trim(), fam=(lab.match(/^(\\d)/)||[0,'-'])[1];
      const k=fam+' line '+S(p,'stroke'); o[k]=(o[k]||0)+1; if(t){const k2=fam+' words '+S(t,'fill'); o[k2]=(o[k2]||0)+1; const u=t.querySelector('.usm-k'); if(u){const k3=fam+' number '+S(u,'fill'); o[k3]=(o[k3]||0)+1}} });
    s.querySelectorAll('marker[id^="bdm-"] path').forEach(m=>{const k='head '+m.parentNode.id+' '+S(m,'fill'); o[k]=(o[k]||0)+1}) });
  const ic={}; document.querySelectorAll('svg g.bd-n').forEach(g=>{const sh=g.querySelector('polygon,circle,rect,path'); if(!sh) return; const k=S(sh,'fill')+' / '+S(sh,'stroke'); ic[k]=(ic[k]||0)+1});
  return {arrows:o, icons:ic}})()"""
def run(p, ver):
    seats.NAV = '/home/claude/site/index_v%s.html' % ver; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900); rec = {}
    def theme(t):
        pg.evaluate("(t)=>{localStorage.setItem('usm-pae-explorer-theme',t); localStorage.setItem('usm-lang','en'); localStorage.setItem('usm-iss','0'); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-bd-left','closed')}", t); R.reload(pg)
    def shot(name, t):
        pg.mouse.move(720, 890); pg.wait_for_timeout(900); f = f'{OUT}/{name}_v{ver}_{"white" if t == "light" else "black"}.png'; pg.screenshot(path=f); rec[os.path.basename(f)] = pg.evaluate(COL)
    for t in ('dark', 'light'):
        theme(t)
        # 1. the project: the example bank through Day 3
        work(pg); pg.wait_for_timeout(500)
        if not pg.query_selector('[data-wkx="pick"]'): work(pg)
        opts = pg.evaluate("[...document.querySelector('[data-wkx=\"pick\"]').options].map(o=>o.value)")
        pg.select_option('[data-wkx="pick"]', 'bank|3'); pg.wait_for_timeout(2500)
        pg.evaluate("document.querySelector('[data-fs=\"#bd-fsbox\"]')?.click()"); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('[data-bd-grow=\"all\"]')?.click()"); pg.wait_for_timeout(900)
        shot('1_project_example_bank_day3_canvas_full_screen', t)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
        if pg.evaluate("!!(document.getElementById('bd-fsbox')&&document.getElementById('bd-fsbox').classList.contains('fs-on'))"): pg.evaluate("document.querySelector('[data-fs=\"#bd-fsbox\"]')?.click()"); pg.wait_for_timeout(500)
        shot('2_project_example_bank_day3_as_the_page_shows_it', t)
        pg.evaluate("document.querySelector('[data-wkx=\"leave\"]')?.click()"); pg.wait_for_timeout(1200)
        # 2. Build: an example picture
        pg.evaluate("localStorage.removeItem('usm-build')"); R.reload(pg); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
        if pg.query_selector('[data-bd-act="ex-pick"]'): pg.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); pg.wait_for_timeout(500)
        ex = pg.evaluate("document.getElementById('bd-ex') ? [...document.getElementById('bd-ex').options].map(o=>[o.value,o.textContent.trim()]) : []")
        pick = next((v for v, n in ex if re.search(r'assur|l3|L3|full|pae', v + ' ' + n, re.I)), ex[-1][0] if ex else None)
        if t == 'dark' and ver == '705': print('example projects:', opts, '| Build examples:', ex, '| picked', pick, flush=True)
        if pick: pg.select_option('#bd-ex', pick); pg.wait_for_timeout(1600)
        pg.evaluate("document.querySelector('[data-fs=\"#bd-fsbox\"]')?.click()"); pg.wait_for_timeout(900); pg.evaluate("document.querySelector('[data-bd-grow=\"all\"]')?.click()"); pg.wait_for_timeout(900)
        shot('3_build_example_the_four_families_full_screen', t)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
        if pg.evaluate("!!(document.getElementById('bd-fsbox')&&document.getElementById('bd-fsbox').classList.contains('fs-on'))"): pg.evaluate("document.querySelector('[data-fs=\"#bd-fsbox\"]')?.click()"); pg.wait_for_timeout(500)
    # 4. Theory: a USM level figure, on black
    theme('dark'); pg.evaluate("document.getElementById('m-theory').click()"); pg.wait_for_timeout(1500)
    has = pg.evaluate("(()=>{const s=document.querySelector('svg.usm-lvl'); if(!s) return false; s.scrollIntoView({block:'center'}); return true})()"); pg.wait_for_timeout(700)
    if has: shot('4_theory_a_usm_level_figure', 'dark')
    else: print(ver, 'no USM level figure found on the first Theory page')
    print(ver, 'done · page errors', pg.errs[:3]); R.close(); return rec
with sync_playwright() as p:
    out = {v: run(p, v) for v in ('705', '706')}
json.dump(out, open(OUT + '/colours_used.json', 'w'), indent=1)
for v in out:
    for f, d in out[v].items(): print(f, '\n   arrows', json.dumps(d['arrows']), '\n   icons', json.dumps(d['icons'])[:400])

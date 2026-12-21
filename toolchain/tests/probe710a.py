"""probe710a.py VER OUTDIR: on black, the answer picture of a game (a PAE drawn as a model) and the level figures of Theory: what colour are the lines?"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
VER, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
JS_SVG = """(sel)=>{const s=document.querySelector(sel); if(!s) return null; const cs=e=>getComputedStyle(e);
  const cnt=a=>{const m={}; a.forEach(x=>m[x]=(m[x]||0)+1); return m};
  return {cls:s.getAttribute('class'), box:(()=>{const r=s.getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]})(),
    edges:s.querySelectorAll('.bd-e').length,
    line:cnt([...s.querySelectorAll('.bd-e > path:not(.bd-eh)')].map(e=>cs(e).stroke)),
    head:cnt([...s.querySelectorAll('marker path')].map(e=>cs(e).fill)),
    lab:[...s.querySelectorAll('.bd-e .bd-lt')].map(e=>[e.textContent, cs(e).fill, [...e.querySelectorAll('.usm-k')].map(k=>[k.textContent, k.getAttribute('class'), cs(k).fill])]),
    poly:cnt([...s.querySelectorAll('polyline, line')].map(e=>cs(e).stroke)),
    wpm:cnt([...s.querySelectorAll('marker[id^="wpm-"] path')].map(e=>cs(e).fill)),
    bg:cs(s).backgroundColor, pbg:cs(s.parentElement).backgroundColor}}"""
with sync_playwright() as p:
    _s.NAV = '/home/claude/site/index_v%s.html' % VER; R = Room(p)
    cx = R.b.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=2); pg = R.seat('trainer', owner=True, uid='u_owner', cx=cx)
    pg.evaluate("()=>{localStorage.setItem('usm-pae-explorer-theme','dark'); localStorage.setItem('usm-lang','en')}"); R.reload(pg)
    print('theme', pg.evaluate("document.documentElement.getAttribute('data-theme')"), 'build', pg.evaluate("(document.documentElement.outerHTML.match(/<!-- build (v\\d+) -->/)||[])[1]"), flush=True)
    pg.evaluate("document.getElementById('m-games').click()"); pg.wait_for_timeout(1200)
    print('games', pg.evaluate("[...document.querySelectorAll('[data-gm-pick]')].map(b=>b.dataset.gmPick).join(' ')"), flush=True)
    for gid in ('E8', 'E5', 'E10'):
        pg.evaluate("(id)=>{const b=document.querySelector('[data-gm-pick=\"'+id+'\"]'); if(b) b.click()}", gid); pg.wait_for_timeout(900)
        st = pg.evaluate("(()=>{const f=document.querySelector('[data-gm-act=\"freeze\"]'), a=document.querySelector('[data-gm-act=\"answer\"]'); return [!!f, f&&f.getAttribute('aria-pressed'), !!a, a&&a.disabled]})()"); print(gid, 'freeze/answer buttons', st, flush=True)
        if st[0] and st[1] != 'true': pg.evaluate("document.querySelector('[data-gm-act=\"freeze\"]').click()"); pg.wait_for_timeout(700)
        if pg.query_selector('[data-gm-act="answer"]') and not pg.query_selector('#gm-answer'): pg.evaluate("document.querySelector('[data-gm-act=\"answer\"]').click()"); pg.wait_for_timeout(1200)
        info = pg.evaluate(JS_SVG, '#gm-answer .gm-anspic svg'); print(gid, json.dumps(info, ensure_ascii=False)[:1800], flush=True)
        if info:
            pg.evaluate("document.querySelector('#gm-answer .gm-anspic').scrollIntoView({block:'center'})"); pg.wait_for_timeout(900); pg.mouse.move(2, 2)
            b = pg.evaluate("(()=>{const r=document.querySelector('#gm-answer .gm-anspic').getBoundingClientRect(); return [r.left,r.top,r.width,r.height]})()")
            pg.screenshot(path=f'{OUT}/game_{gid}_answer_v{VER}.png', clip={'x': max(0, b[0] - 8), 'y': max(0, b[1] - 8), 'width': min(1440 - max(0, b[0] - 8), b[2] + 16), 'height': min(900 - max(0, b[1] - 8), b[3] + 16)})
    # Theory: the readings with a level figure
    pg.evaluate("document.getElementById('m-theory') && document.getElementById('m-theory').click()"); pg.wait_for_timeout(1500)
    print('theory items', pg.evaluate("[...document.querySelectorAll('#t-theory .th-i, .th-side .th-i')].slice(0,40).map(b=>b.textContent.trim().slice(0,40)).join(' | ')"), flush=True)
    print('rd-lv now', pg.evaluate("document.querySelectorAll('.rd-lv').length"), 'wp-fig now', pg.evaluate("document.querySelectorAll('svg.wp-fig').length"), flush=True)
    print('page errors', pg.errs[:3], flush=True); R.close()

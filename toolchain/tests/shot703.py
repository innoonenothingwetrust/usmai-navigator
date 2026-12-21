"""shot703.py OUTDIR [narrow]: the pictures of v703 (Post to Workbench for a list narrowed only with the box of the left panel).
   Without "narrow": 1440 x 900, white and black. With "narrow": windows of 1366, 1280 and 1100 px wide, white, with measures
   (nothing wider than its pane, nothing on top of something else); when the page has the Graph's results page (v704) it is measured too.
   usage: [NAV_HTML=/path/page.html] python3 shot703.py OUTDIR [narrow]"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; NARROW = len(sys.argv) > 2 and sys.argv[2] == 'narrow'; sys.argv = sys.argv[:1]; os.makedirs(OUT, exist_ok=True)
from seats import *
TX = "(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\s+/g,' ').trim():null}"
# what is measured in a narrow window: the element is inside the window and inside its pane, and no sibling lies over it
MEAS = """(sel)=>{const e=document.querySelector(sel); if(!e) return null; const r=e.getBoundingClientRect(), W=document.documentElement.clientWidth;
  const kids=[...e.querySelectorAll('button,a,span.tqc,b')].filter(k=>k.offsetParent!==null).map(k=>k.getBoundingClientRect());
  const out=kids.filter(k=>k.right>W+0.5||k.left<-0.5).length; let over=0; for(let i=0;i<kids.length;i++)for(let j=i+1;j<kids.length;j++){const a=kids[i],b=kids[j]; if(a.width&&b.width&&!(a.right<=b.left+0.5||b.right<=a.left+0.5||a.bottom<=b.top+0.5||b.bottom<=a.top+0.5)&&!(a.left<=b.left&&a.right>=b.right&&a.top<=b.top&&a.bottom>=b.bottom)&&!(b.left<=a.left&&b.right>=a.right&&b.top<=a.top&&b.bottom>=a.bottom)) over++}
  return {w:Math.round(r.width), h:Math.round(r.height), left:Math.round(r.left), right:Math.round(r.right), win:W, outside:out, overlaps:over, text:e.innerText.replace(/\\s+/g,' ').trim().slice(0,140)}}"""
def run(p, theme, w, tag):
    R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=w, h=900)
    pg.evaluate("(t)=>{localStorage.setItem('usm-pae-explorer-theme',t)}", theme); R.reload(pg)
    build = pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]")
    T = lambda n: f'{OUT}/{n}_{tag}.png'; Tq = lambda sel: pg.evaluate(TX, sel)
    mode = lambda mm: (pg.evaluate("(b)=>document.getElementById(b).click()", {'x': 'm-chains', 't': 'm-threats', 'w': 'm-work', 'g': 'm-graph'}[mm]), pg.wait_for_timeout(800))
    def box(word): pg.click('#vq-in'); pg.fill('#vq-in', ''); pg.keyboard.type(word, delay=12); pg.wait_for_timeout(1500)
    rows = lambda: pg.evaluate("[...document.querySelectorAll('#list .row[data-p]')].map(r=>r.dataset.p)")
    out = {'build': build, 'w': w}
    # ---- Expressions: a security domain open, the box of the left panel narrows the list
    mode('x'); dom = pg.evaluate("(()=>{const b=document.querySelector('#chains [data-c]'); b.click(); return b.querySelector('.t').innerText.trim()})()"); pg.wait_for_timeout(800); n0 = len(rows())
    for WD in ('policy', 'board', 'report', 'risk'):
        box(WD); Lb = rows()
        if 0 < len(Lb) < n0: break
    pg.evaluate("(()=>{const e=document.getElementById('plact'); if(!e) return; let a=e.parentElement; while(a && a!==document.body){ const o=getComputedStyle(a).overflowY; if((o==='auto'||o==='scroll') && a.scrollHeight>a.clientHeight+2) break; a=a.parentElement } if(a && a!==document.body){ a.scrollTop += e.getBoundingClientRect().top - a.getBoundingClientRect().top - 300 } window.scrollTo(0,0); document.documentElement.scrollTop=0; document.body.scrollTop=0 })()"); pg.mouse.move(w - 60, 700); pg.wait_for_timeout(400)
    out['x'] = {'domain': dom, 'word': WD, 'rows': len(Lb), 'of': n0, 'plact': pg.evaluate(MEAS, '#plact'), 'plact_top': pg.evaluate("Math.round(document.getElementById('plact').getBoundingClientRect().top)"), 'count': Tq('#pcount'), 'vqn': Tq('#vq-n')}
    pg.screenshot(path=T('1_expressions_list_narrowed_with_the_box_of_the_left_panel_has_its_post_line'))
    if not NARROW:
        pg.evaluate("document.querySelector('#plact [data-vpost]').click()"); pg.wait_for_timeout(450); pg.screenshot(path=T('2_expressions_its_post_menu'))
        pg.evaluate("document.querySelector('#vpmenu [data-vp=\"new\"]').click()"); pg.wait_for_timeout(700); pg.evaluate("document.querySelectorAll('.vp-toast').forEach(e=>e.remove())")
    pg.evaluate("(()=>{const e=document.getElementById('vq-in'); if(!e) return; let a=e.parentElement; while(a && a!==document.body){ const o=getComputedStyle(a).overflowY; if((o==='auto'||o==='scroll') && a.scrollHeight>a.clientHeight+2) break; a=a.parentElement } if(a && a!==document.body){ a.scrollTop += e.getBoundingClientRect().top - a.getBoundingClientRect().top - 120 } window.scrollTo(0,0); document.documentElement.scrollTop=0; document.body.scrollTop=0 })()"); pg.wait_for_timeout(300); pg.click('#vq-in'); pg.fill('#vq-in', ''); pg.wait_for_timeout(900)
    # ---- Threat Registry: only the box of the left panel
    mode('t'); box('backup'); pg.mouse.move(w - 60, 700); pg.wait_for_timeout(300)
    out['t'] = {'tqsel': pg.evaluate(MEAS, '#detail .tqsel'), 'vqn': Tq('#vq-n')}
    pg.evaluate("document.getElementById('detail').scrollTop = 0"); pg.wait_for_timeout(200); pg.screenshot(path=T('3_threat_registry_narrowed_with_the_box_of_the_left_panel_line_refined_to_find'))
    pg.evaluate("document.querySelector('#detail [data-tqlist]').click()"); pg.wait_for_timeout(900); pg.screenshot(path=T('4_threat_registry_its_list_under_the_map'))
    out['t']['reg'] = pg.evaluate("(()=>{const d=document.getElementById('detail'), r=d.querySelector('section.reg'); return r?{head:r.querySelector('#rg-h').innerText.trim(), wider:d.scrollWidth>d.clientWidth+1}:null})()")
    if not NARROW:
        pg.evaluate("document.getElementById('detail').scrollTop = 0"); pg.wait_for_timeout(200)
        pg.evaluate("document.querySelector('#detail .tqsel [data-vpost]').click()"); pg.wait_for_timeout(450); pg.screenshot(path=T('5_threat_registry_its_post_menu'))
        pg.evaluate("document.querySelector('#vpmenu [data-vp=\"new\"]').click()"); pg.wait_for_timeout(700); pg.evaluate("document.querySelectorAll('.vp-toast').forEach(e=>e.remove())")
        mode('w'); pg.wait_for_timeout(600)
        pg.evaluate("(()=>{const f=document.querySelector('[data-wb-fold=\"nb\"]'); if(f && f.getAttribute('aria-expanded')==='false') f.click()})()"); pg.wait_for_timeout(500)
        out['w'] = pg.evaluate("(()=>{try{return (JSON.parse(localStorage.getItem('usm-wb')||'{}').books||[]).map(b=>[b.title,(b.blocks||[]).map(x=>[x.k,x.title,((x.q||{}).ids||[]).length])])}catch(e){return null}})()")
        pg.mouse.move(w - 60, 700); pg.screenshot(path=T('6_workbench_the_two_lists_posted_each_in_its_notebook'))
    pg.evaluate("(()=>{const x=document.querySelector('#detail .tqsel [data-clear]'); if(x) x.click()})()"); pg.wait_for_timeout(600)
    # ---- the Graph's results page, when the page has it (v704)
    if NARROW and pg.evaluate("typeof renderFind==='function' || /renderFind/.test(document.documentElement.innerHTML.slice(5000000))"):
        mode('g'); pg.wait_for_timeout(700); pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type('encryption', delay=12); pg.wait_for_timeout(700)
        out['g_sug'] = pg.evaluate("(()=>{const s=document.getElementById('sug'), r=s.getBoundingClientRect(), W=document.documentElement.clientWidth; return {left:Math.round(r.left), right:Math.round(r.right), win:W, first:[...s.querySelectorAll('button')].slice(0,1).map(b=>b.innerText.replace(/\\s+/g,' ').trim())}})()")
        pg.screenshot(path=T('g1_graph_search_box'))
        pg.keyboard.press('Enter'); pg.wait_for_timeout(1400); pg.mouse.move(w - 60, 700)
        out['g'] = pg.evaluate("""(()=>{const d=document.getElementById('detail'), W=document.documentElement.clientWidth, h=d.querySelector('.gfh'), r=d.querySelector('.gfr'), cs=getComputedStyle(r).gridTemplateColumns.split(' ').length;
          const clipped=[...d.querySelectorAll('.gfr > span:not(.gf-via)')].filter(x=>x.scrollWidth>x.clientWidth+1).length, post=d.querySelector('[data-vpost]').getBoundingClientRect();
          return {main:Math.round(document.querySelector('main').getBoundingClientRect().width), head_shown:h&&getComputedStyle(h).display!=='none', columns:cs, wider:d.scrollWidth>d.clientWidth+1, clipped, post_inside:post.right<=W&&post.left>=0, rows:d.querySelectorAll('.gfr').length}})()""")
        pg.screenshot(path=T('g2_graph_results_page'))
        pg.evaluate("(()=>{const d=document.getElementById('detail'), g=d.querySelector('.ggs'); d.scrollTop += g.getBoundingClientRect().top - 150 })()"); pg.wait_for_timeout(500); pg.screenshot(path=T('g4_graph_results_groups'))
    print(json.dumps(out, ensure_ascii=False), '· page errors', pg.errs[:3], flush=True); R.close()
with sync_playwright() as p:
    if NARROW:
        for w in (1366, 1280, 1100): run(p, 'light', w, 'narrow_%d' % w)
    else:
        for theme in ('light', 'dark'): run(p, theme, 1440, 'white' if theme == 'light' else 'black')

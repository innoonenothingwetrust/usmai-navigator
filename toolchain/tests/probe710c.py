"""probe710c.py VER: on black, a relationship number of the blue family inside a selected (light) item: the Graph start list, the trail, the network."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
VER = sys.argv[1]
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
Q = """()=>{const out=[]; document.querySelectorAll('.usm-k.k-b').forEach(k=>{ if(!/^[1-4]\\.\\d(\\.\\d)?$/.test(k.textContent.trim())) return; const r=k.getBoundingClientRect(); if(!r.width) return;
   let a=k, bg='', who=''; while(a&&a!==document.documentElement){ const c=getComputedStyle(a).backgroundColor; const m=(c.match(/[\\d.]+/g)||[]).map(Number); if(m.length>=3&&(m[3]===undefined||m[3]>0.5)){ bg=c; who=a.tagName.toLowerCase()+'.'+(a.getAttribute('class')||'').trim().split(/\\s+/).join('.'); break } a=a.parentElement }
   const svg=k instanceof SVGElement; const m=(bg.match(/[\\d.]+/g)||[]).map(Number); const light=m.length>=3&&(m[0]+m[1]+m[2])/3>128;
   if(light) out.push([k.textContent, svg?getComputedStyle(k).fill:getComputedStyle(k).color, bg, who.slice(0,80), (k.closest('[aria-pressed]')||{getAttribute:()=>null}).getAttribute('aria-pressed'), !!k.closest('.cur'), !!k.closest('.sc')]) }); return out}"""
with sync_playwright() as p:
    _s.NAV = '/home/claude/site/index_v%s.html' % VER; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    pg.evaluate("()=>{localStorage.setItem('usm-pae-explorer-theme','dark'); localStorage.setItem('usm-lang','en')}"); R.reload(pg)
    pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1500)
    n = pg.evaluate("document.querySelectorAll('#gstart [data-gk^=\"RN\"]').length"); print('RN items in the start list', n, flush=True)
    its = pg.evaluate("[...document.querySelectorAll('#gstart [data-gk^=\"RN\"]')].map(b=>[b.dataset.gk, b.textContent.trim().slice(0,30), b.getAttribute('aria-pressed'), b.className])"); print(its[:30], flush=True)
    for gk in [x[0] for x in its if re.search(r'3\.\d', x[1])][:3]:
        pg.evaluate("(k)=>{const b=document.querySelector('#gstart [data-gk=\"'+k+'\"]'); b.scrollIntoView({block:'center'}); b.click()}", gk); pg.wait_for_timeout(1500)
        print(gk, 'cur item:', pg.evaluate("(()=>{const b=document.querySelector('#gstart .gsi.cur'); if(!b) return null; const k=b.querySelector('.usm-k'); return [b.textContent.trim().slice(0,30), b.getAttribute('aria-pressed'), getComputedStyle(b).backgroundColor, getComputedStyle(b).color, k?[k.textContent,k.className,getComputedStyle(k).color]:null]})()"), flush=True)
        print('   on a light background:', pg.evaluate(Q), flush=True)
        pg.screenshot(path='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/c710/probe_c_graph_%s_v%s.png' % (gk.replace(':', '_').replace('.', '_'), VER))
    # the network with a relationship number selected
    pg.evaluate("(()=>{const e=[...document.querySelectorAll('button')].find(e=>e.getBoundingClientRect().width>0&&(e.textContent||'').trim()==='Network'); if(e) e.click()})()"); pg.wait_for_timeout(1800)
    print('network: on a light background:', pg.evaluate(Q), flush=True)
    # all views quickly: any tagged blue number on a light background
    for m in ('m-chains', 'm-threats', 'm-build', 'm-work', 'm-bia', 'm-games', 'm-cases'):
        pg.evaluate("i=>{const e=document.getElementById(i); if(e) e.click()}", m); pg.wait_for_timeout(1300); print(m, pg.evaluate(Q), flush=True)
    print('errors', pg.errs[:3]); R.close()

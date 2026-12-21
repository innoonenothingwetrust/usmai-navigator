import sys,os; sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
with sync_playwright() as p:
    b,pg,errs=C.fresh(p)
    print('mode els', pg.evaluate("[...document.querySelectorAll('[id^=m-]')].map(e=>e.id+':'+[...e.attributes].map(a=>a.name+'='+a.value.slice(0,12)).join(',')).slice(0,3)"))
    for h in ['#threats-INF.PD-DX','#threats--MW','#threats-INF.PD']:
        del errs[:]; pg.goto('about:blank'); pg.goto('file://'+NAV+h, wait_until='commit'); pg.wait_for_timeout(3000)
        print(h, '| errors', errs[:1], '| title', (pg.inner_text('h3.req') if pg.query_selector('h3.req') else None), '| plan button', pg.query_selector('[data-pg-thr]') is not None)
    # reload while on a threat class page (no link)
    del errs[:]; pg.goto('about:blank'); pg.goto('file://'+NAV, wait_until='commit'); pg.wait_for_timeout(2500); pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(700); pg.click('#classes [data-thr="MW"]'); pg.wait_for_timeout(900)
    print('hash now', pg.evaluate('location.hash')); pg.reload(wait_until='commit'); pg.wait_for_timeout(3000)
    print('reload on class page | errors', errs[:1], '| title', (pg.inner_text('h3.req') if pg.query_selector('h3.req') else None), '| body chars', len(pg.inner_text('#detail')))
    b.close()

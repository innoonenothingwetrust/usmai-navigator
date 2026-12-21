import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
hud="(document.querySelector('#tmhud,.tm-hud,[data-tm-hud],#tm-hud')||{}).textContent"
with sync_playwright() as p:
    for w in (1440,900):
        b,pg,errs=C.fresh(p,owner=True,w=w); pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx=\"pick\"]','bank|3'); pg.wait_for_timeout(900)
        st=[x for x in ('#tmhud','.tm-hud','[data-tm-hud]','#tm-hud') if pg.query_selector(x)][0]; pg.click(st); pg.wait_for_timeout(600)
        pg.evaluate("document.querySelector('[data-tm-view=\"T1\"]').click()"); pg.wait_for_timeout(1200); a=pg.evaluate(hud); t1=pg.evaluate("document.body.innerText.includes('Viewing Team 1')")
        ex=pg.evaluate("!!document.querySelector('[data-tm-view=\"\"]')")
        if not ex: pg.click(st); pg.wait_for_timeout(500)
        r=pg.evaluate("(()=>{const e=document.querySelector('[data-tm-view=\"\"]'); if(!e) return 'no back button'; e.click(); return 'clicked'})()"); pg.wait_for_timeout(1500)
        print(w,'| after tile:',a,'| viewing shown:',t1,'| back:',r,'| after back:',pg.evaluate(hud),'| still viewing:',pg.evaluate("document.body.innerText.includes('Viewing Team 1')"),'| main:',pg.evaluate("document.querySelector('main').innerText.slice(0,70)").replace('\n',' '),errs[:2]); b.close()

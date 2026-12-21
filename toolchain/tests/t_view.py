"""t_view.py: as the trainer, view a team from the Team panel and come back, in several modes (v634)."""
import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
R=[]
with sync_playwright() as p:
    for mode in ['m-work','m-chains','m-build','bia']:
        b,pg,errs=C.fresh(p,owner=True)
        if mode=='bia': pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx=\"pick\"]','bank|3'); pg.wait_for_timeout(900)
        else: pg.evaluate("i=>document.getElementById(i).click()",mode); pg.wait_for_timeout(900)
        st=[x for x in ('#tmhud','.tm-hud','[data-tm-hud]','#tm-hud') if pg.query_selector(x)][0]; pg.click(st); pg.wait_for_timeout(600)
        pg.click('[data-tm-view="T1"]'); pg.wait_for_timeout(1200); a='Viewing Team 1' in pg.evaluate("document.body.innerText")
        if not pg.query_selector('[data-tm-view=""]'): pg.click(st); pg.wait_for_timeout(500)
        pg.click('[data-tm-view=""]'); pg.wait_for_timeout(1200); t=pg.evaluate("document.body.innerText"); bk='Viewing Team 1' not in t
        R.append(a and bk and not errs); print('PASS' if R[-1] else 'FAIL',mode,'| entered view:',a,'| back to own, panel says so:',bk,errs[:1]); b.close()
print('SUMMARY',sum(R),'of',len(R))

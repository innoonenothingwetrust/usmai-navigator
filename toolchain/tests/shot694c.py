import sys; sys.path.insert(0,'/home/claude/tests')
from seats import *
OUT='/mnt/user-data/outputs/v694/'
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000)
    pg.evaluate("document.documentElement.setAttribute('data-theme','dark')")
    pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(900); pg.screenshot(path=OUT+'v694_all_threat_registry.png')
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(900)
    pg.evaluate("(()=>{const c=document.querySelector('#chains .chip'); c&&c.click()})()"); pg.wait_for_timeout(900); pg.screenshot(path=OUT+'v694_all_expressions.png')
    pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(900)
    pg.evaluate("(()=>{const b=[...document.querySelectorAll('[data-gk]')].find(x=>/^RN:3\\.6/.test(x.dataset.gk)); b&&b.click()})()"); pg.wait_for_timeout(1200); pg.screenshot(path=OUT+'v694_all_graph.png')
    pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(1200); pg.screenshot(path=OUT+'v694_all_bia.png')
    print('errs',pg.errs[:3]); R.close()

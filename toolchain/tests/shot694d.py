import sys; sys.path.insert(0,'/home/claude/tests')
from seats import *
OUT='/mnt/user-data/outputs/v694/'
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000)
    pg.evaluate("document.documentElement.setAttribute('data-theme','dark')"); pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelectorAll('#gstart .layer-h[aria-expanded=\"false\"]').forEach(b=>b.click())"); pg.wait_for_timeout(300)
    k=pg.evaluate("(()=>{const b=[...document.querySelectorAll('#gstart [data-gk]')].find(x=>/^TF:/.test(x.dataset.gk))||[...document.querySelectorAll('#gstart [data-gk]')].find(x=>/^TC:/.test(x.dataset.gk)); b.click(); return b.dataset.gk})()"); pg.wait_for_timeout(1000)
    pg.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()=='Network'); b&&b.click()})()"); pg.wait_for_timeout(2500)
    print(pg.evaluate("[...new Set([...document.querySelectorAll('svg g')].flatMap(g=>Object.keys(g.dataset)))]"))
    box=pg.evaluate("(()=>{const g=[...document.querySelectorAll('svg g')].find(g=>Object.values(g.dataset).some(v=>/^TF:/.test(v))); if(!g) return null; const r=g.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2,JSON.stringify(g.dataset)]})()"); print(box)
    if box: pg.mouse.click(box[0],box[1]); pg.wait_for_timeout(900)
    pg.evaluate("(()=>{const c=document.querySelector('.nwc-k'); c&&c.scrollIntoView({block:'start'}); window.scrollBy(0,-90)})()"); pg.wait_for_timeout(500)
    print(k, pg.evaluate("[document.querySelectorAll('.nwc-r').length, document.querySelectorAll('.nwc-r .gly').length, !!document.querySelector('.nwc-k .gly')]"))
    pg.screenshot(path=OUT+'v694_network_card.png'); print('errs',pg.errs[:3]); R.close()

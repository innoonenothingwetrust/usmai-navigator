import sys,os
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
with sync_playwright() as p:
    b=p.chromium.launch()
    for W in (1280,1366,1440,1536,1680,1728,1920):
        pg=b.new_page(viewport={'width':W,'height':900}); pg.add_init_script(MOCK); pg.add_init_script(C.OWNER); pg.route("**fonts.g**", lambda r: r.abort())
        pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3000); pg.evaluate("location.hash='#PAE-CA-0105'"); pg.wait_for_timeout(1500)
        print(W, pg.evaluate("(()=>{const m=document.querySelector('main'), cs=getComputedStyle(m); const cw=m.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight); const f=document.querySelector('#detail .flow'), x=document.getElementById('xcard'); return {main_content:Math.round(cw), main_client:m.clientWidth, pad:cs.paddingLeft+' '+cs.paddingRight, flow:Math.round(f.getBoundingClientRect().width), cols:getComputedStyle(f).gridTemplateColumns.split(' ').length, panel:x?Math.round(x.getBoundingClientRect().width):null, panel_x:x?Math.round(x.getBoundingClientRect().x):null, flow_x:Math.round(f.getBoundingClientRect().x)}})()"))
        pg.close()
    b.close()

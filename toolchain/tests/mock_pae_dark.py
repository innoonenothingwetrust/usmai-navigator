"""mock_pae_dark.py OUTDIR (3 Dec 2026, Jacques 15:29: on the black background the four cards of a PAE 'no shading in box, transparent, and USM color
border. The text could certainly be the USM color ... The word threat could certainly be red, security could be blue'): a MOCK-UP on the test copy.
Nothing is built: the page is photographed as it is, then again with a few style rules added in the browser only."""
import sys,os
OUT=sys.argv[1]
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
IDEA = """
:root[data-theme="dark"] .flow > .el{background:transparent!important;outline:2px solid var(--c);outline-offset:-2px}
:root[data-theme="dark"] .flow > .el.g{--c:#FFC000}:root[data-theme="dark"] .flow > .el.r{--c:#C00000}:root[data-theme="dark"] .flow > .el.b{--c:#0000FF}:root[data-theme="dark"] .flow > .el.o{--c:#FF9900}
:root[data-theme="dark"] .flow > .el .val,:root[data-theme="dark"] .flow > .el .lab{color:var(--c)}
:root[data-theme="dark"] .mr-row.r .mr-el{color:#C00000}:root[data-theme="dark"] .mr-row.b .mr-el{color:#0000FF}
"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1900,'height':1100}, device_scale_factor=1.5)
    pg.add_init_script(MOCK); pg.add_init_script(C.OWNER); pg.route("**fonts.g**", lambda r: r.abort())
    pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500)
    pg.evaluate("try{localStorage.clear(); localStorage.setItem('usm-pae-explorer-theme','dark')}catch(e){}"); pg.reload(wait_until='commit'); pg.wait_for_timeout(3500)
    assert pg.evaluate("document.documentElement.dataset.theme")=='dark'
    pg.evaluate("location.hash='#PAE-CA-0105'"); pg.wait_for_timeout(1500)
    print('title:', pg.evaluate("(document.querySelector('#detail h2, #detail h1')||{}).innerText"))
    r=pg.evaluate("(()=>{const f=document.querySelector('#detail .flow'), m=document.querySelector('#detail .mr'); f.scrollIntoView({block:'center'}); const a=f.getBoundingClientRect(), z=m?m.getBoundingClientRect():a; return [a.x, a.y, a.width, (z.bottom-a.y)]})()")
    pg.wait_for_timeout(400)
    r=pg.evaluate("(()=>{const f=document.querySelector('#detail .flow'), m=document.querySelector('#detail .mr'); const a=f.getBoundingClientRect(), z=m?m.getBoundingClientRect():a; return [a.x, a.y, a.width, (z.bottom-a.y)]})()")
    clip={'x':max(0,r[0]-16),'y':max(0,r[1]-16),'width':r[2]+32,'height':min(r[3]+32, 1100-max(0,r[1]-16))}
    pg.mouse.move(5,1095); pg.screenshot(path=os.path.join(OUT,'pae_dark_today.png'),clip=clip)
    pg.add_style_tag(content=IDEA); pg.wait_for_timeout(300); pg.screenshot(path=os.path.join(OUT,'pae_dark_idea.png'),clip=clip)
    print(pg.evaluate("[...document.querySelectorAll('#detail .flow > .el')].map(e=>[e.className, getComputedStyle(e).backgroundColor, getComputedStyle(e.querySelector('.val')).color, getComputedStyle(e.querySelector('.val')).fontSize, getComputedStyle(e.querySelector('.val')).fontWeight])"))
    b.close()

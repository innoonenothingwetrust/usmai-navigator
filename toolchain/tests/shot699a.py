"""shot699a.py PREFIX: single-machine pictures of v699 (run once with NAV_HTML = the v698 page for 'before', once on the test copy):
the four cards of a PAE on black and on white, the BIA map, the Graph's Network picture and the ATT&CK coverage view in Japanese."""
import sys,os
PRE=sys.argv[1]
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
def lang(pg,l):
    if pg.evaluate("document.documentElement.lang")!=l: pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1100)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1900,'height':1500}, device_scale_factor=1.5)
    pg.add_init_script(MOCK); pg.add_init_script(C.OWNER); pg.route("**fonts.g**", lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
    pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500); pg.evaluate("try{localStorage.clear()}catch(e){}")
    def theme(t):
        pg.evaluate("(t)=>{try{localStorage.setItem('usm-pae-explorer-theme',t)}catch(e){}}",t); pg.reload(wait_until='commit'); pg.wait_for_timeout(3300); assert pg.evaluate("document.documentElement.dataset.theme")==t
    def cards(name):
        pg.evaluate("location.hash='#PAE-CA-0105'"); pg.wait_for_timeout(1500)
        pg.evaluate("scrollTo(0,0); document.querySelectorAll('main, #detail').forEach(e=>e.scrollTop=0)"); pg.wait_for_timeout(300)
        r=pg.evaluate("(()=>{const t=(document.querySelector('#detail svg.pv')||document.querySelector('#detail .flow')).getBoundingClientRect(), f=document.querySelector('#detail .flow').getBoundingClientRect(), m=document.querySelector('#detail .mr'); const z=m?m.getBoundingClientRect():f; return [f.x, Math.max(0,t.y), f.width, z.bottom-Math.max(0,t.y)]})()")
        pg.mouse.move(5,1495); pg.screenshot(path=PRE+name,clip={'x':max(0,r[0]-16),'y':max(0,r[1]-16),'width':r[2]+32,'height':min(r[3]+32,1500-max(0,r[1]-16))})
    theme('dark'); cards('_1_pae_cards_black.png')
    theme('light'); cards('_2_pae_cards_white.png')
    # BIA map: the example project of the retail bank, step B
    pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(600); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(900); pg.select_option('.bd-exf select','bank|3'); pg.wait_for_timeout(1500)
    pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(1200); pg.evaluate("(()=>{const e=[...document.querySelectorAll('[data-bia-step]')].find(x=>x.dataset.biaStep==='b'); e.click()})()"); pg.wait_for_timeout(1000)
    try: pg.locator('svg.bia-map').first.screenshot(path=PRE+'_3_bia_map_white.png')
    except Exception as e: print('no map', str(e)[:80])
    # the Graph in Japanese
    pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1500); pg.evaluate("document.querySelector('.gsi[data-gk=\"C:CA\"]').click()"); pg.wait_for_timeout(1800)
    pg.evaluate("document.querySelector('[data-gview=\"net\"]').click()"); pg.wait_for_timeout(2800); lang(pg,'ja'); pg.mouse.move(5,1495)
    X=lambda: pg.evaluate("Math.max(0, document.querySelector('#detail').getBoundingClientRect().x - 12)")   # from the left edge of the view (a fixed 560 px cut the first letters)
    x=X(); pg.screenshot(path=PRE+'_4_graph_network_japanese.png',clip={'x':x,'y':90,'width':1900-x,'height':1010}); lang(pg,'en')
    pg.evaluate("document.querySelector('.gsi[data-gk=\"V:attack\"]').click()"); pg.wait_for_timeout(1800); lang(pg,'ja'); pg.mouse.move(5,1495)
    x=X(); pg.screenshot(path=PRE+'_5_attack_coverage_japanese.png',clip={'x':x,'y':90,'width':1900-x,'height':640}); lang(pg,'en')
    print('errors:',errs[:3]); b.close()

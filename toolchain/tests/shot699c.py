"""shot699c.py PREFIX [light]: the three other places where the four cards of a PAE are shown, on black (or on white):
the Graph's page of a PAE, the Step card of a route, the Details panel of the Network picture; and the ATT&CK coverage
view in Japanese with its whole heading. Prints the computed look of the cards in each place.
Run once with NAV_HTML = the v698 page for 'before', once on the test copy."""
import sys,os,json
PRE=sys.argv[1]; TH='light' if len(sys.argv)>2 and sys.argv[2]=='light' else 'dark'
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
LOOK="""(sel)=>[...document.querySelectorAll(sel)].map(e=>{const c=getComputedStyle(e), v=e.querySelector('.val'), l=e.querySelector('.lab'); const cv=getComputedStyle(v), cl=getComputedStyle(l); const r=e.getBoundingClientRect();
  return {k:e.className, bg:c.backgroundColor, bw:c.borderTopWidth, bc:c.borderTopColor, pad:c.padding, val:cv.fontSize+' '+cv.color, lab:cl.fontSize+' '+cl.color, w:Math.round(r.width), h:Math.round(r.height), cut:(v.scrollWidth>v.clientWidth+1)||(e.scrollWidth>e.clientWidth+1)}})"""
# the box of an element down to the bottom of its four cards (+ a margin), inside the window
BOX="""([sel,extra])=>{const d=document.querySelector(sel).getBoundingClientRect(), f=document.querySelector(sel+' .flow').getBoundingClientRect(); const x=Math.max(0,d.x), y=Math.max(0,d.y); return [x, y, Math.min(d.right,innerWidth)-x, Math.min(f.bottom+extra, d.bottom, innerHeight)-y]}"""
def show(tag,rows):
    print(tag, len(rows))
    for r in rows: print('   ',json.dumps(r,ensure_ascii=False))
def lang(pg,l):
    if pg.evaluate("document.documentElement.lang")!=l: pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1100)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1900,'height':1500}, device_scale_factor=1.5)
    pg.add_init_script(MOCK); pg.add_init_script(C.OWNER); pg.route("**fonts.g**", lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
    pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500); pg.evaluate("try{localStorage.clear()}catch(e){}")
    pg.evaluate("(t)=>{try{localStorage.setItem('usm-pae-explorer-theme',t)}catch(e){}}",TH); pg.reload(wait_until='commit'); pg.wait_for_timeout(3300); assert pg.evaluate("document.documentElement.dataset.theme")==TH
    print('build', pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"), TH)
    def shot(name,sel,extra):
        r=pg.evaluate(BOX,[sel,extra]); pg.mouse.move(5,1495); pg.wait_for_timeout(150)
        pg.screenshot(path=PRE+name,clip={'x':r[0],'y':r[1],'width':r[2],'height':r[3]})
    # 1. the Graph's page of a PAE
    pg.evaluate("location.hash='#PAE-CA-0105'"); pg.wait_for_timeout(1500)
    print('ggo', pg.evaluate("(()=>{const e=document.querySelector('#detail [data-ggo]'); e.click(); return e.dataset.ggo})()")); pg.wait_for_timeout(1800)
    pg.evaluate("scrollTo(0,0); document.querySelectorAll('main, #detail').forEach(e=>e.scrollTop=0)"); pg.wait_for_timeout(300)
    show('GRAPH PAGE', pg.evaluate(LOOK,'#detail .flow > .el')); shot('_9_graph_page_black.png','#detail',24)
    # 2. the Step card of a route: connect this PAE to another node
    pg.fill('#gto','payment'); pg.wait_for_timeout(700)
    pg.evaluate("document.querySelector('#gsug [data-gi]').dispatchEvent(new MouseEvent('mousedown',{bubbles:true,cancelable:true}))"); pg.wait_for_timeout(1800)
    print('route view:', pg.evaluate("(document.querySelector('#detail .crumbs')||{}).innerText.replace(/\\n/g,' ')"), '| steps', pg.evaluate("[...document.querySelectorAll('.rnode')].map(e=>e.dataset.rtk)"))
    pk=pg.evaluate("(()=>{const e=[...document.querySelectorAll('.rnode')].find(e=>e.dataset.rtk.startsWith('P:')); if(e) e.click(); return e&&e.dataset.rtk})()"); pg.wait_for_timeout(900); print('step chosen',pk)
    show('ROUTE STEP CARD', pg.evaluate(LOOK,'#rtcard .flow > .el'))
    pg.evaluate("document.querySelector('.rtwrap').scrollIntoView({block:'start'})"); pg.wait_for_timeout(500); pg.evaluate("document.getElementById('rtcard').scrollTop=0"); pg.wait_for_timeout(200)
    shot('_10_route_step_card_black.png','#rtcard',20)
    # 3. the Details panel of the Network picture
    pg.evaluate("scrollTo(0,0)"); print('back to the node', pg.evaluate("(()=>{const e=document.querySelector('#detail .gacts [data-gk^=\"P:\"]'); e.click(); return e.dataset.gk})()")); pg.wait_for_timeout(1800)
    pg.evaluate("document.querySelector('[data-gview=\"net\"]').click()"); pg.wait_for_timeout(2800)
    pg.evaluate("(document.querySelector('#nwsvg g.nwn.ctr')||document.querySelector('#nwsvg g.nwn')).focus()"); pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('[data-nwa=\"peek\"]').click()"); pg.wait_for_timeout(900)
    show('DETAILS PANEL', pg.evaluate(LOOK,'#peek .flow > .el')); shot('_11_details_panel_black.png','#peek',20)
    pg.evaluate("document.querySelector('[data-peek=\"close\"]').click()"); pg.wait_for_timeout(300); pg.evaluate("document.querySelector('[data-gview=\"map\"]').click()"); pg.wait_for_timeout(1200)
    # 4. the ATT&CK coverage view in Japanese, on white, from the left edge of the view
    pg.evaluate("(t)=>{try{localStorage.setItem('usm-pae-explorer-theme',t)}catch(e){}}",'light'); pg.reload(wait_until='commit'); pg.wait_for_timeout(3300)
    pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1500); pg.evaluate("document.querySelector('.gsi[data-gk=\"V:attack\"]').click()"); pg.wait_for_timeout(1800); lang(pg,'ja')
    pg.evaluate("scrollTo(0,0); document.querySelectorAll('main, #detail').forEach(e=>e.scrollTop=0)"); pg.wait_for_timeout(300); pg.mouse.move(5,1495)
    x=pg.evaluate("Math.max(0, document.querySelector('#detail').getBoundingClientRect().x - 12)"); y=pg.evaluate("Math.max(0, document.querySelector('#detail').getBoundingClientRect().y - 8)")
    pg.screenshot(path=PRE+'_5_attack_coverage_japanese.png',clip={'x':x,'y':y,'width':1900-x,'height':640}); lang(pg,'en')
    print('page errors', errs)
    b.close()

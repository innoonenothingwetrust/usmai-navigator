"""probe_xcard.py PREFIX [light]: the reading panel beside a PAE page with another PAE read in it: the look of the four cards."""
import sys,os,json
PRE=sys.argv[1]; TH='light' if len(sys.argv)>2 and sys.argv[2]=='light' else 'dark'
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
LOOK="""(sel)=>[...document.querySelectorAll(sel)].map(e=>{const c=getComputedStyle(e), v=e.querySelector('.val'), l=e.querySelector('.lab'); const cv=getComputedStyle(v), cl=getComputedStyle(l); const r=e.getBoundingClientRect();
  return {k:e.className, bg:c.backgroundColor, bw:c.borderTopWidth, pad:c.padding, val:cv.fontSize+' '+cv.color, lab:cl.fontSize+' '+cl.color, w:Math.round(r.width), h:Math.round(r.height)}})"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1900,'height':1500}, device_scale_factor=1.5)
    pg.add_init_script(MOCK); pg.add_init_script(C.OWNER); pg.route("**fonts.g**", lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
    pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_timeout(3500); pg.evaluate("try{localStorage.clear()}catch(e){}")
    pg.evaluate("(t)=>{try{localStorage.setItem('usm-pae-explorer-theme',t)}catch(e){}}",TH); pg.reload(wait_until='commit'); pg.wait_for_timeout(3300)
    print('build', pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"), TH)
    pg.evaluate("location.hash='#PAE-CA-0105'"); pg.wait_for_timeout(1800)
    print('xcard:', pg.evaluate("(()=>{const x=document.getElementById('xcard'); if(!x) return null; const r=x.getBoundingClientRect(); return [Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height), x.innerText.slice(0,120)]})()"))
    ks=pg.evaluate("[...document.querySelectorAll('#xcard [data-gk]')].map(e=>e.dataset.gk).filter(k=>k.startsWith('P:')).slice(0,5)"); print('PAE items in the panel:', ks)
    if ks:
        pg.evaluate("(k)=>document.querySelector('#xcard [data-gk=\"'+k+'\"]').click()", ks[0]); pg.wait_for_timeout(1200)
        rows=pg.evaluate(LOOK,'#xcard .flow > .el'); print('XCARD cards', len(rows))
        for r in rows: print('   ',json.dumps(r,ensure_ascii=False))
        print('flow columns:', pg.evaluate("getComputedStyle(document.querySelector('#xcard .flow')).gridTemplateColumns"))
        pg.evaluate("document.getElementById('xcard').scrollTop=0"); pg.mouse.move(5,1495)
        try: pg.locator('#xcard').screenshot(path=PRE+'_xcard.png')
        except Exception as e: print('no picture', str(e)[:100])
    print('page errors', errs); b.close()

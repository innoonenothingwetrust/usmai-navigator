import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
from seats import *
OUT = sys.argv[1] if len(sys.argv) > 1 else None
with sync_playwright() as p:
    R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(800)
    RECT = """(()=>{const r=(e)=>{ if(!e) return null; const b=e.getBoundingClientRect(); return [Math.round(b.top), Math.round(b.bottom), getComputedStyle(e).display, getComputedStyle(e).position] };
      const h=document.getElementById('pcount').closest('h2'); const sc=[]; let e=document.getElementById('list'); while(e){ if(e.scrollTop) sc.push([e.id||e.className, e.scrollTop]); e=e.parentElement }
      return {h2:r(h), h2text:h.innerText.replace(/\\s+/g,' '), plact:r(document.getElementById('plact')), vq:r(document.getElementById('vq-in')), row0:r(document.querySelector('#list .row')), selbar:r(document.querySelector('.selbar')), scrolled:sc, win:window.scrollY} })()"""
    def show(tag): print(tag, json.dumps(pg.evaluate(RECT)))
    pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type('security', delay=12); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(1000); show('domain open, search:')
    pg.evaluate("(()=>{const x=document.querySelector('[data-selrm=\"all\"]'); if(x) x.click()})()"); pg.wait_for_timeout(700); show('selection cleared, search still on:')
    pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type('security', delay=12); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(1000); show('no selection, search again:')
    if OUT: pg.screenshot(path=OUT)

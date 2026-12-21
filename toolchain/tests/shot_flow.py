import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    for w,name in ((1600,'wide'),(1280,'mid'),(1000,'narrow')):
        b,pg,errs=C.fresh(p,owner=True,w=w,h=900); pg.evaluate("document.documentElement.dataset.theme='light'")
        pg.evaluate("location.hash='#g-V.flow'"); pg.wait_for_timeout(1800)
        pg.evaluate("document.querySelectorAll('.ann,.ann-layer,[data-ann]').forEach(e=>e.remove())")
        # click the security domain 12
        ok=pg.evaluate('''(()=>{const e=document.querySelector('#skw .sk-n[data-c="CK"]'); if(!e) return 'none'; e.scrollIntoView({block:'center'}); e.dispatchEvent(new MouseEvent('click',{bubbles:true})); return 'clicked'})()'''); pg.wait_for_timeout(700)
        info=pg.evaluate("(()=>{const p=document.getElementById('skp').getBoundingClientRect(), k=document.getElementById('skw').getBoundingClientRect(); return {panel:[Math.round(p.left),Math.round(p.top),Math.round(p.width),Math.round(p.height)], chart:[Math.round(k.left),Math.round(k.top),Math.round(k.width)], inView:p.top<window.innerHeight&&p.bottom>0, title:(document.querySelector('#skp h4')||{}).textContent, rows:document.querySelectorAll('#skp .gi').length, cw:document.getElementById('detail').clientWidth}})()")
        print(w,ok,info,errs[:1]); pg.screenshot(path=S+f'flow_{name}.png'); b.close()

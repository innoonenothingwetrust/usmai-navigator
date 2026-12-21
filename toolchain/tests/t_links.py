"""t_links.py: (A) a shared link opens its view whatever mode the browser was left in; (B) a reload reopens where it was left, also when the address still shows an earlier PAE; (C) a state saved before v628 (no h) behaves as before."""
import sys,os,json; sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
LINKS=[('#PAE-IA-0008','h3.req'),('#g-V.attack','.mxw'),('#game-E8','#gm-time'),('#build','#bdsvg'),('#case-uc3','.uc-page'),('#threats-INF.PD-DX','#classes')]
MODES=['work','chains','threats','graph','build','theory','manual','cases','games']
cur="(()=>{const e=[...document.querySelectorAll('[id^=m-]')].find(e=>e.getAttribute('aria-pressed')==='true');return e?e.id.slice(2):''})()"
A=[];B=[];Cc=[]; n=[0,0,0]
with sync_playwright() as p:
    b,pg,errs=C.fresh(p)
    def load(h='',w=2600): pg.goto('about:blank'); pg.goto('file://'+NAV+h, wait_until='commit'); pg.wait_for_timeout(w)
    def go(m): pg.evaluate("(m)=>document.getElementById('m-'+m).click()",m); pg.wait_for_timeout(700)
    load(); print('mode probe', pg.evaluate(cur))
    for m in MODES:
        for h,sel in LINKS:
            load(); go(m); load(h,3000); n[0]+=1
            if pg.query_selector(sel) is None or (h.startswith('#PAE') and 'Risk-based' not in pg.inner_text('body')): A.append((m,h))
    for m in MODES:
        load('#PAE-IA-0008'); go(m); want=pg.evaluate(cur); hsh=pg.evaluate("location.hash"); pg.reload(wait_until='commit'); pg.wait_for_timeout(3000); n[1]+=1
        got=pg.evaluate(cur)
        if got!=want: B.append((m,want,got,hsh))
    for m in ['work','games','theory']:
        load('#PAE-IA-0008'); go(m); want=pg.evaluate(cur)
        pg.evaluate("(()=>{const o=JSON.parse(localStorage.getItem('usm-pae-explorer'));delete o.h;localStorage.setItem('usm-pae-explorer',JSON.stringify(o))})()")
        pg.goto('about:blank'); pg.goto('file://'+NAV+'#PAE-IA-0008', wait_until='commit'); pg.wait_for_timeout(3000); n[2]+=1
        if pg.evaluate(cur)!=want: Cc.append((m,want,pg.evaluate(cur)))
    b.close()
print('A links',n[0]-len(A),'of',n[0],A); print('B reload',n[1]-len(B),'of',n[1],B); print('C old state',n[2]-len(Cc),'of',n[2],Cc); print('errors',errs[:3])
print('SUMMARY',sum(n)-len(A)-len(B)-len(Cc),'of',sum(n))

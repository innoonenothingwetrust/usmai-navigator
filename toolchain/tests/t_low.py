"""t_low.py (v671): people and assets attach to the lowest process. On a decomposed process the link is refused; an arrow already there is listed in Check and Issues, with its fixes."""
import sys,os,re,json; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:600]); sys.stdout.flush()
edges=lambda pg,key='usm-build': pg.evaluate("(k)=>(JSON.parse(localStorage.getItem(k)||'{}').edges||[]).map(e=>[e.f,e.t,e.n])",key)
nodes=lambda pg,key='usm-build': pg.evaluate("(k)=>(JSON.parse(localStorage.getItem(k)||'{}').nodes||[]).map(n=>[n.id,n.t])",key)
SHOT=os.environ.get('SHOT','')
with sync_playwright() as p:
    b,pg,errs=C.fresh(p); C.open_build_model(pg)
    e0=edges(pg); ok('the seeded model has a person operating two decomposed processes (arrows from before the rule)', [9,2,'1.2'] in e0 and [9,3,'1.2'] in e0, e0)
    # Issues list them
    pg.evaluate("document.getElementById('bd-isspill')?.click()"); pg.wait_for_timeout(700)
    it=pg.evaluate("document.body.innerText")
    n_op=len(re.findall(r'cannot operate it here',it)); ok('Issues lists the two arrows: "is decomposed, so VPe (Operations team) cannot operate it here"', n_op==2 and 'Operations team' in it, (n_op,it[:300]))
    pg.evaluate("document.getElementById('bd-chkpill').click()"); pg.wait_for_timeout(500); ct=pg.evaluate("document.querySelector('#bd-grid .bd-side').innerText")
    ok('Check has a line for each: "operates …, which is decomposed: link the person to the lowest sub-process"', len(re.findall(r'operates .*which is decomposed: link the person to the lowest sub-process',ct))==2, ct[:500])
    pg.evaluate("document.getElementById('bd-chkpill').click()"); pg.wait_for_timeout(300)
    # fix: move down on process 2 (two lowest sub-processes 4 and 5)
    pg.evaluate("(()=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>/Transactions/.test(e.textContent)&&/cannot operate it here/.test(e.textContent)); if(e) e.click()})()"); pg.wait_for_timeout(600); has=pg.evaluate("!!document.querySelector('[data-bd-issdo^=\"lowdown|2|\"]')")
    ok('clicking the issue offers "Move it to the lowest sub-processes" and "Only remove the arrow"', has and pg.evaluate("!!document.querySelector('[data-bd-issdo^=\"lowoff|2|\"]')"), '')
    if SHOT: pg.screenshot(path=SHOT+'_issue.png')
    if has: pg.evaluate("document.querySelector('[data-bd-issdo^=\"lowdown|2|\"]').click()"); pg.wait_for_timeout(700)
    e1=edges(pg); toast=pg.inner_text('#bd-toast')
    ok('Move down: the person now operates the two lowest sub-processes and the arrow to the parent is gone', [9,4,'1.2'] in e1 and [9,5,'1.2'] in e1 and [9,2,'1.2'] not in e1 and [9,3,'1.2'] in e1, e1)
    ok('the message says so', 'now operates 2 lowest sub-processes of Transactions' in toast, toast)
    pg.keyboard.press('Control+z'); pg.wait_for_timeout(600); e2=edges(pg); ok('Ctrl+Z takes the whole move back in one step', sorted(map(str,e2))==sorted(map(str,e0)), e2)
    # only remove, on process 3
    pg.evaluate("(()=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>/Onboarding/.test(e.textContent)&&/cannot operate it here/.test(e.textContent)); if(e) e.click()})()"); pg.wait_for_timeout(600)
    if pg.evaluate("!!document.querySelector('[data-bd-issdo^=\"lowoff|3|\"]')"): pg.evaluate("document.querySelector('[data-bd-issdo^=\"lowoff|3|\"]').click()"); pg.wait_for_timeout(600)
    e3=edges(pg); ok('Only remove the arrow: that arrow goes, nothing is added', [9,3,'1.2'] not in e3 and len(e3)==len(e0)-1, e3)
    # refusal of a new link: a person dropped on a decomposed process
    pg.evaluate("document.getElementById('bd-isspill')?.click()"); pg.wait_for_timeout(600)
    if not pg.evaluate("(()=>{const e=document.querySelector('[data-bd-add=\"VPe\"]'); return !!e && e.offsetParent!==null})()"): pg.evaluate("localStorage.setItem('usm-bd-ltab','icons'); localStorage.setItem('usm-iss','0')"); C.reload(pg); pg.click('#m-build'); pg.wait_for_timeout(900)
    n0=len(nodes(pg)); t=drop(pg,'VPe',330,250); e4=edges(pg); new=[n for n in nodes(pg) if n[0] not in [1,2,3,4,5,6,7,8,9,10,11]]
    ok('a new person dropped on the decomposed process Transactions is refused, with the reason', 'is decomposed: a person operates its lowest sub-processes (1.2)' in t and sum(1 for e in e4 if e[2]=='1.2' and e[1]==2)==sum(1 for e in e3 if e[2]=='1.2' and e[1]==2), (t,e4[-3:]))
    if SHOT: pg.screenshot(path=SHOT+'_refused.png')
    t=drop(pg,'VA',800,250); e5=edges(pg)
    ok('an asset dropped on the decomposed process Onboarding is refused, with the reason', 'is decomposed: an asset enables its lowest sub-processes (1.1)' in t and not any(e[2]=='1.1' and e[1]==3 for e in e5), (t,e5[-3:]))
    t=drop(pg,'VPe',200,420); e6=edges(pg)
    ok('a person dropped on a lowest sub-process is linked as before (1.2)', any(e[2]=='1.2' and e[1]==4 for e in e6), (t,e6[-3:]))
    t=drop(pg,'VA',800,430); e7=edges(pg)
    ok('an asset dropped on a lowest sub-process is linked as before (1.1)', sum(1 for e in e7 if e[2]=='1.1' and e[1]==6)>=2, (t,e7[-3:]))
    ok('no page error', not errs, errs[:2]); b.close()
    # the three example projects and the built-in examples are clean under the new rule
    b,pg,errs=C.fresh(p,owner=True); pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(900); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(1200)
    for ex in ('bank|3','hospital|3','plant|3'):
        opts=pg.evaluate("[...document.querySelectorAll('[data-wkx=\"pick\"] option')].map(o=>o.value)")
        if ex not in opts: ok('example '+ex+' offered', False, opts); continue
        pg.select_option('[data-wkx="pick"]',ex); pg.wait_for_timeout(1400); t=pg.evaluate("document.querySelector('main').innerText")
        m=re.search(r'Issues(?: · (\d+))?',t); d=re.search(r'Day 3[^\n]*?\n?\s*(\d+)/(\d+)',t)
        tabs=pg.evaluate("[...document.querySelectorAll('.wk-day .wk-prog')].map(e=>e.textContent)")
        ok('example '+ex+': no issue under the new rule, and its days are still complete', (m and m.group(1) in (None,'0')) and tabs[:3]==['8/8','7/7','9/9'], (m.group(0) if m else None,tabs))
    ok('examples: no page error', not errs, errs[:2]); b.close()
print(sum(OKS),'of',len(OKS),'pass')

"""audit698_extra.py OUT.json [SHOTDIR] (3 Dec 2026): the views of the trainer's walk that audit698.py could not reach (its way in was out of date):
Graph, Network picture · Workbench, a question asked · Compliance, one statement opened · the icon key (the legend) · the white-paper figure
behind the icon key. Each on the white and on the black background, in English and in Japanese, scanned with audit_js.AUDIT."""
import sys,os,json,re
sys.path.insert(0,'/home/claude/tests')
from audit_js import AUDIT
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); OUT=sys.argv[1]; SHOT=sys.argv[2] if len(sys.argv)>2 else ''; sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
RES={}; ERR={}; SK=[]
def ADD(pg,v,theme,errs):
    k0=len(errs)
    try: pg.mouse.move(1438,858); pg.wait_for_timeout(150)
    except Exception: pass
    RES.setdefault(v,{})[theme+'/en']=pg.evaluate(AUDIT)
    if SHOT: pg.screenshot(path=os.path.join(SHOT,re.sub(r'[^A-Za-z0-9]+','_',v)+'_'+theme+'_en.png'))
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1100)
    assert pg.evaluate("document.documentElement.lang")=='ja'
    RES[v][theme+'/ja']=pg.evaluate(AUDIT)
    if SHOT: pg.screenshot(path=os.path.join(SHOT,re.sub(r'[^A-Za-z0-9]+','_',v)+'_'+theme+'_ja.png'))
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(800)
    assert pg.evaluate("document.documentElement.lang")=='en'
    if len(errs)>k0: ERR[theme+' '+v]=errs[k0:k0+2]
def run(theme):
    with sync_playwright() as p:
        b,pg,errs=C.fresh(p,owner=True)
        pg.evaluate("(t)=>localStorage.setItem('usm-pae-explorer-theme',t)",theme); pg.reload(wait_until='commit'); pg.wait_for_timeout(3500)
        assert pg.evaluate("document.documentElement.dataset.theme")==theme
        def step(v,fn,w=900):
            try: fn(); pg.wait_for_timeout(w); ADD(pg,v,theme,errs); print(theme,'scanned',v); sys.stdout.flush()
            except Exception as e: SK.append(theme+' '+v); print(theme,'SKIP',v,str(e).split('\n')[0][:140]); sys.stdout.flush()
        H=lambda h:(lambda: pg.evaluate("(h)=>{location.hash=h}",h))
        JS=lambda s:(lambda: pg.evaluate(s))
        # ---- Graph: the Network picture (the switch is shown on a node that has groups of neighbours)
        def node():
            pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1500)
            pg.evaluate("document.querySelector('.gsi[data-gk=\"C:CA\"]').click()")
        step('graph node, connections map',node,1800)
        step('graph network',JS("document.querySelector('[data-gview=\"net\"]').click()"),2600)
        step('graph network, one node chosen',JS("(()=>{const n=document.querySelector('#nwsvg g.nwn:not(.ctr)'); if(!n) throw new Error('no node'); n.dispatchEvent(new MouseEvent('click',{bubbles:true}))})()"),900)
        # ---- Workbench: a question asked
        def ask():
            pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(1200)
            pg.evaluate("document.querySelector('[data-wb-act=\"new\"]').click()"); pg.wait_for_timeout(900)
            pg.fill('#wb-ask','which threats for payment data',timeout=5000); pg.press('#wb-ask','Enter')
        step('workbench ask',ask,1800)
        pg.keyboard.press('Escape')
        # ---- Compliance: one statement opened
        def comp():
            pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(900); pg.select_option('.bd-exf select','bank|3'); pg.wait_for_timeout(1500)
            pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(1200)
            pg.evaluate("document.querySelector('[data-wk-comp]').click()"); pg.wait_for_timeout(1500)
            pg.evaluate("(()=>{const m=document.querySelector('[data-comp-act=\"map\"]'); if(m) m.click()})()"); pg.wait_for_timeout(1800)
            if not pg.evaluate("!!document.querySelector('[data-comp-row]')"): pg.evaluate("document.querySelector('[data-comp-g]').click()"); pg.wait_for_timeout(600)
            print(theme,'rows',pg.evaluate("[...new Set([...document.querySelectorAll('[data-comp-row]')].map(r=>r.getAttribute('class')))]"))
            pg.evaluate("(()=>{const r=document.querySelector('tr.comp-ev[data-comp-row], tr.comp-cl[data-comp-row]')||document.querySelector('[data-comp-row]'); r.scrollIntoView({block:'center'}); r.click()})()")
        step('compliance statement open',comp,1000)
        step('compliance statement open, a gap',JS("(()=>{const r=document.querySelector('tr.comp-gap[data-comp-row]'); if(!r) throw new Error('no gap row'); r.scrollIntoView({block:'center'}); r.click()})()"),900)
        # ---- the icon key: the legend, and the white-paper figure behind a level
        step('icon key legend',JS("(()=>{scrollTo(0,0); document.getElementById('uk-legend').click()})()"),900)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        pg.evaluate("(()=>{const o=document.getElementById('lbx'); if(o&&!o.hidden) document.getElementById('uk-legend').click()})()")
        step('icon key, figure of Level 2',JS("(()=>{const g=document.querySelectorAll('.top .ukg')[1]; if(!g) throw new Error('no level group'); g.querySelector('.uk').click()})()"),1800)
        print(theme,'errors',errs[:3]); b.close()
run('light'); run('dark')
json.dump({'res':RES,'err':ERR,'skipped':SK},open(OUT,'w')); print('views',len(RES),'| skipped',SK,'| page errors during the scans',ERR)

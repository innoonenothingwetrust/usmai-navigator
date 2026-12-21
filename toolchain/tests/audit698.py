"""audit698.py (3 Dec 2026, Jacques: 'a full review, top to bottom, left, right'): the trainer's walk through every view (the walk of
scan_usm_dark.py), on the white and on the black background, each view scanned in English and in Japanese with audit_js.AUDIT.
usage: audit698.py OUT.json"""
import sys,os,json,re
sys.path.insert(0,'/home/claude/tests')
from audit_js import AUDIT
sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); OUT=sys.argv[1]; sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
ERR={}
def ADD(pg,v,theme,errs):
    k0=len(errs)
    RES.setdefault(v,{})[theme+'/en']=pg.evaluate(AUDIT)
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1100)
    assert pg.evaluate("document.documentElement.lang")=='ja'
    RES[v][theme+'/ja']=pg.evaluate(AUDIT)
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(800)
    assert pg.evaluate("document.documentElement.lang")=='en'
    if len(errs)>k0: ERR[theme+' '+v]=errs[k0:k0+2]
RES={}
def run(theme):
    with sync_playwright() as p:
        b,pg,errs=C.fresh(p,owner=True)
        pg.evaluate("(t)=>localStorage.setItem('usm-pae-explorer-theme',t)",theme); pg.reload(wait_until='commit'); pg.wait_for_timeout(3500)
        assert pg.evaluate("document.documentElement.dataset.theme")==theme
        def add(v):
            try: ADD(pg,v,theme,errs)
            except Exception as e: print('scan fail',v,str(e)[:80])
        def step(v,fn,w=900):
            try: fn(); pg.wait_for_timeout(w); add(v)
            except Exception as e: print(theme,'SKIP',v,str(e).split('\n')[0][:110])
        H=lambda h:(lambda: pg.evaluate("(h)=>{location.hash=h}",h))
        JS=lambda s:(lambda: pg.evaluate(s))
        for i in ['PAE-IA-0008','PAE-RC-0012','PAE-CK-0001','PAE-NP-0006','PAE-CA-0001','PAE-IA-0002']: step('pae '+i,H('#'+i),700)
        step('expressions landing',JS("document.getElementById('m-chains').click()"))
        step('expressions domain',JS("document.querySelector('[data-c=\"IA\"]').click()"))
        step('matrix',JS("document.querySelector('[data-xv=\"matrix\"]').click()"),1500)
        step('matrix stage',JS("document.querySelector('.mx-r[data-mxc=\"RC\"] [data-mxs-pick]').click()"),1000)
        step('matrix pae',JS("document.querySelector('.mx-zi')&&document.querySelector('.mx-zi').click()"),900)
        step('threat map',JS("document.querySelector('[data-xv=\"pae\"]')&&document.querySelector('[data-xv=\"pae\"]').click(); document.getElementById('m-threats').click()"),1300)
        step('threat target',JS("document.querySelector('#t-tgt [data-tgt], #targets [data-tgt]').click()"),1200)
        step('threat target x class',JS("document.querySelector('#classes [data-thr=\"MW\"]').click()"),1200)
        step('threat class',JS("document.querySelector('#selbar .sc [data-x], #selbar .sc .x, #selbar .sc button')&&0; location.hash='#threats--MW'"),1300)
        step('graph att&ck',H('#g-V.attack'),1600)
        step('graph pae node',H('#g-P:PAE-IA-0008'),1500)
        step('graph network',JS("[...document.querySelectorAll('button,[role=tab],.seg button')].find(b=>b.textContent.trim()==='Network').click()"),2200)
        step('graph relationship node',H('#g-R:3.6'),1500)
        step('graph target node',JS("document.getElementById('m-graph').click()"),1300)
        step('build example',JS("location.hash='#build'"),1500)
        def ex():
            o=pg.evaluate("[...document.querySelectorAll('#bd-ex option')].map(o=>o.value).filter(Boolean)")
            pg.select_option('#bd-ex',o[min(6,len(o)-1)])
        step('build example readout',ex,1500)
        step('build check view',JS("document.getElementById('bd-chkpill').click()"),800)
        step('build readout again',JS("document.getElementById('bd-chkpill').click()"),600)
        step('build arrow selected',JS("document.querySelector('#bdsvg .bd-lt').dispatchEvent(new MouseEvent('click',{bubbles:true}))"),700)
        step('build icon selected',JS("(()=>{const g=document.querySelector('#bdsvg .bd-n');const r=g.getBoundingClientRect();['mousedown','mouseup','click'].forEach(t=>g.dispatchEvent(new MouseEvent(t,{bubbles:true,clientX:r.x+r.width/2,clientY:r.y+10})))})()"),700)
        step('build palette choices',JS("document.querySelector('[data-bd-more]').click()"),700)
        pg.keyboard.press('Escape')
        step('workbench',JS("document.getElementById('m-work').click()"),1200)
        for src in ['tgt','thr','ctl','fw','chain']:
            step('workbench tab '+src,JS("document.querySelector('[data-wb-src=\"%s\"]').click()"%src),600)
            step('workbench reading '+src,JS("document.querySelector('#wb-src .wb-row').click()"),800)
        step('workbench ask',lambda:(pg.fill('#wb-ask','which threats for payment data'),pg.press('#wb-ask','Enter')),1600)
        pg.keyboard.press('Escape')
        def proj():
            pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(900); pg.select_option('.bd-exf select','bank|3')
        step('project example canvas',proj,1800)
        step('project check view',JS("document.getElementById('bd-chkpill').click()"),800)
        step('project issues',JS("document.getElementById('bd-isspill').click()"),800)
        step('project set panel',JS("(()=>{const l=[...document.querySelectorAll('.bd-el [data-bd-seltype], .bd-el button, .bd-elrow')][0]; if(l) l.click()})()"),800)
        step('bia A1',JS("document.getElementById('m-bia').click()"),1200)
        for st in ['A2','A3','B','C','P']:
            step('bia '+st,JS("(()=>{const e=[...document.querySelectorAll('[data-bia-step]')].find(x=>x.dataset.biaStep==='%s'||x.textContent.trim().startsWith('%s'));e.click()})()"%(st,st)),900)
        for k in range(2,6): step('bia P pass %d'%k,JS("(()=>{const e=document.querySelectorAll('[data-bia-pass]')[%d]; if(e) e.click(); else throw new Error('no pass')})()"%(k-1)),700)
        step('compliance',JS("(()=>{const e=[...document.querySelectorAll('button,[role=button]')].find(b=>/Compliance/.test(b.title||b.getAttribute('aria-label')||b.textContent)); e.click()})()"),1500)
        step('compliance mapped',JS("(()=>{const m=document.querySelector('[data-comp-act=\"map\"]'); if(m) m.click()})()"),1800)
        step('compliance statement',JS("(()=>{const e=document.querySelector('.comp-st, [data-comp-st]'); if(e) e.click(); else throw new Error('no st')})()"),800)
        for g in ['E1','E4','E8','E11','D4-P','X4']: step('game '+g,H('#game-'+g),900)
        step('training how',JS("document.getElementById('m-games').click()"),1000)
        step('team canvas',JS("(()=>{const e=[...document.querySelectorAll('button')].find(b=>/Team canvas/.test(b.textContent)); e.click()})()"),1500)
        step('judge board',JS("document.querySelector('[data-bd-view=\"board\"]').click()"),1200)
        step('scoreboard',JS("(()=>{document.getElementById('m-games').click(); const e=[...document.querySelectorAll('button,a,.row')].find(b=>/^Scoreboard/.test(b.textContent.trim())); e.click()})()"),1400)
        for u in ['uc1','uc5','uc8']: step('use case '+u,H('#case-'+u),1000)
        step('theory',JS("document.getElementById('m-theory').click()"),1500)
        step('manual',JS("document.getElementById('m-manual').click()"),1500)
        step('team window',JS("document.getElementById('tmhud').click()"),800)
        step('icon key',JS("(()=>{document.querySelector('[data-tmpop-x]')&&document.querySelector('[data-tmpop-x]').click(); const k=document.getElementById('usmkey')||document.querySelector('.usmkey,[data-usmkey]'); if(k) k.click(); else throw new Error('no key')})()"),900)
        print(theme,'errors',errs[:3]); b.close()
run('light'); run('dark')
json.dump({'res':RES,'err':ERR},open(OUT,'w')); print('views',len(RES),'| page errors during the scans',ERR)

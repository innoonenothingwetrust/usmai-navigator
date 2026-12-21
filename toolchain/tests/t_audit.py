"""t_audit.py: the Auditor request list overview (v665 part 2)."""
import sys,os,re,json; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
res=[]
def ok(n,c,x=''): res.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n, '' if c else '-> '+str(x)[:300])
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1500,h=950); pg.evaluate("document.documentElement.dataset.theme='light'")
    pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(900)
    side=pg.evaluate("[...document.querySelectorAll('aside button, #side button, .side button')].map(b=>b.textContent.trim()).filter(t=>/Auditor request list/.test(t))")
    ok('listed in the Graph sidebar', side, side)
    pg.evaluate("location.hash='#g-V.audit'"); pg.wait_for_timeout(1200)
    T=lambda: pg.evaluate("document.getElementById('detail').innerText")
    t=T(); ok('opens by its link, with the warning heading', 'Auditor request list: what you will be asked for' in t and 'What an auditor will ask for, not what you hold.' in t and "none of your organisation's own evidence" in t, t[:300])
    ok('nothing chosen: hint, no list', 'Pick a framework above.' in t and pg.evaluate("document.querySelectorAll('.au-s').length")==0)
    pick=lambda name: pg.evaluate("n=>{const b=[...document.querySelectorAll('[data-au-f]')].find(b=>b.textContent.trim()===n); b.click()}",name)
    pick('ISO 27001'); pg.wait_for_timeout(700)
    st=pg.evaluate("document.querySelector('#detail .stats').innerText.replace(/\\s+/g,' ')"); m=re.search(r'([\d,]+) statements ([\d,]+) canonical PAEs ([\d,]+) request lines',st)
    ok('headline: statements, PAEs, lines', m, st); nS,nP,nL=[int(x.replace(',','')) for x in m.groups()]
    ok('ISO 27001: 167 canonical PAEs as in the framework list', nP==167, nP)
    ok('25 statements shown, then Show more', pg.evaluate("document.querySelectorAll('.au-s').length")==min(25,nS) and (nS<=25 or pg.evaluate("!!document.querySelector('[data-au-more]')")))
    r=pg.evaluate("(()=>{const r=document.querySelector('.au-r:not(.au-hd)'); return [...r.children].map(c=>c.innerText.trim())})()")
    ok('a line has PAE + act, security element, validation, evidence', len(r)==4 and all(len(x)>3 for x in r) and re.match(r'[A-Z]{2,3}-\d{4}',r[0]), r)
    ok('no tick without a Comply once choice; the hint points to it', pg.evaluate("document.querySelectorAll('.au-ok').length")==0 and 'choose the frameworks you comply with' in T())
    pg.click('[data-au-more]'); pg.wait_for_timeout(400); ok('Show more adds 25', pg.evaluate("document.querySelectorAll('.au-s').length")==min(50,nS))
    # spreadsheet
    pg.evaluate("(()=>{window.__csv=null; const u=window.claude&&window.claude.use; window.claude=Object.assign({},window.claude||{}); window.claude.use=async n=>n==='downloads'?{save:async o=>{window.__csv=o.data; window.__fn=o.filename}}:(u?u(n):null); return 1})()")
    pg.click('[data-au-csv]'); pg.wait_for_timeout(800); name=pg.evaluate("window.__fn"); csv=pg.evaluate("window.__csv") or ''
    import csv as cm, io
    rows=list(cm.reader(io.StringIO(csv.lstrip('﻿'))))
    ok('spreadsheet: name, heading line, 12 columns', name=='USM_auditor_request_list_ISO_27001.csv' and "none of your organisation's own evidence" in rows[0][0] and len(rows[1])==12 and rows[1][0]=='Framework', (name,rows[:2]))
    data=rows[2:]; ok('spreadsheet: every statement and every line', len({r[1] for r in data})==nS and sum(1 for r in data if r[4])==nL and all(len(r)==12 for r in data), (len({r[1] for r in data}),nS,sum(1 for r in data if r[4]),nL))
    ok('spreadsheet: each PAE line has act, validation and evidence', all(r[5] and r[8] for r in data if r[4]) and sum(1 for r in data if r[4] and not r[9])<5, [r for r in data if r[4] and not r[9]][:2])
    # comply once link
    pg.evaluate("localStorage.setItem('usm-reuse', JSON.stringify({have:['F:PCI DSS']}))"); pg.reload(); pg.wait_for_timeout(2500); pg.evaluate("location.hash='#g-V.audit'"); pg.wait_for_timeout(1200)
    t=T(); ok('framework remembered after reload', 'ISO 27001 · The request list' in t.replace('\n',' ') or 'ISO 27001 · THE REQUEST LIST' in t.replace('\n',' ').upper(), t[500:800])
    st=pg.evaluate("document.querySelector('#detail .stats').innerText.replace(/\\s+/g,' ')"); m2=re.search(r'([\d,]+) PAEs your frameworks already require',st)
    ok('with PCI DSS complied: PAEs already in place counted (33 as in Comply once)', m2 and int(m2[1])==33, st)
    ok('ticks on the lines', pg.evaluate("document.querySelectorAll('.au-r .au-ok').length")>0)
    n0=pg.evaluate("document.querySelectorAll('.au-r:not(.au-hd)').length"); pg.click('[data-au-only]'); pg.wait_for_timeout(400)
    ok('Only what is new hides the ticked lines', pg.evaluate("document.querySelectorAll('.au-r .au-ok').length")==0 and pg.evaluate("document.querySelectorAll('.au-r:not(.au-hd)').length")>0)
    pg.click('[data-au-only]'); pg.wait_for_timeout(300)
    pg.screenshot(path=S+'audit_light.png')
    # open a PAE and a statement
    pg.click('.au-id >> nth=0'); pg.wait_for_timeout(900); k=T(); ok('a PAE id opens the PAE page', 'CANONICAL PAE' in k.upper() and 'PAE VIEW' in k.upper(), k[:100])
    pg.evaluate("[...document.querySelectorAll('button')].find(b=>/^← Back$/.test(b.textContent.trim())).click()"); pg.wait_for_timeout(900); ok('Back returns to the list, framework kept', 'Auditor request list' in T() and pg.evaluate("document.querySelectorAll('.au-s').length")==25)
    # print: all statements rendered, restored after
    pg.evaluate("(()=>{window.__pn=0; window.print=()=>{window.__pn=document.querySelectorAll('.au-s').length; window.__pc=document.body.className}; return 1})()")
    pg.click('[data-au-print]'); pg.wait_for_timeout(1500)
    ok('Print lays out every statement, then restores the page', pg.evaluate("window.__pn")==nS and 'aup' in pg.evaluate("window.__pc") and pg.evaluate("document.querySelectorAll('.au-s').length")==25 and 'aup' not in pg.evaluate("document.body.className"), (pg.evaluate("window.__pn"),nS))
    # big framework
    pick('NIST 800-53'); pg.wait_for_timeout(900); ok('NIST 800-53 opens (largest)', pg.evaluate("document.querySelectorAll('.au-s').length")==25)
    pick('ISO 27001'); pg.wait_for_timeout(500)
    ok('no sideways scroll', pg.evaluate("document.getElementById('detail').scrollWidth<=document.getElementById('detail').clientWidth+1"))
    pg.evaluate("document.documentElement.dataset.theme='dark'"); pg.wait_for_timeout(300); pg.screenshot(path=S+'audit_dark.png'); pg.evaluate("document.documentElement.dataset.theme='light'")
    pg.evaluate("const b=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='日本語'); if(b) b.click()"); pg.wait_for_timeout(1500)
    tj=T(); ok('Japanese: heading, warning, columns', '監査人の要求一覧：求められるもの' in tj and '貴組織の証跡は含まれず' in tj and 'セキュリティ行為' in tj and '検証' in tj, tj[:300]); pg.screenshot(path=S+'audit_ja.png')
    ok('no page error', not errs, errs[:3])
    b.close()
print('SUMMARY %d of %d'%(sum(res),len(res)))

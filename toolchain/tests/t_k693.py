"""t_k693.py (v693): an icon on every list row, names in ink; restore that stops partway."""

import sys,re,json,os; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=['Make lead'")])
OUT='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/bk692'; os.makedirs(OUT,exist_ok=True)
def bopen(tr): pop(tr); tr.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); tr.wait_for_timeout(400)
bmsg=lambda tr: tr.evaluate("(()=>{const m=document.querySelector('#tmpop .tm-bkm'); return m?m.textContent:''})()")
def backup(R,tr,name):
    bopen(tr); w0=len(R.writes)
    tr.evaluate("window.__DL=null; document.querySelector('#tmpop [data-tm-bkall]').click()"); tr.wait_for_timeout(1500)
    dl=tr.evaluate("window.__DL"); f=os.path.join(OUT,name); open(f,'w',encoding='utf8').write((dl or {}).get('data') or '{}'); return f, (dl or {}).get('filename') or '', R.writes[w0:]
def restore(R,tr,f,team,clicks=2):
    bopen(tr); tr.set_input_files('#bk-file',f); tr.wait_for_timeout(700); bopen(tr)
    opts=tr.evaluate("[...document.querySelectorAll('#bk-team option')].map(o=>o.value+'|'+o.textContent)")
    if team: tr.select_option('#bk-team',team); tr.wait_for_timeout(500)
    for _ in range(clicks if team else 0): tr.evaluate("(()=>{const b=document.querySelector('#tmpop [data-tm-bkgo]'); b&&b.click()})()"); tr.wait_for_timeout(450)
    tr.wait_for_timeout(900); R.sync(1200); R.sync(1500); return opts

ink=lambda pg,sel: pg.evaluate("(s)=>{const e=document.querySelector(s); if(!e) return 'none'; const c=getComputedStyle(e).color, k=getComputedStyle(document.body).color; return c===k?'ink':c}",sel)
cnt=lambda pg,rows,ic: pg.evaluate("(a)=>{const r=[...document.querySelectorAll(a[0])]; return [r.length, r.filter(x=>x.querySelector(a[1])).length]}",[rows,ic])
with sync_playwright() as p:
    R,tr,a,m=room(p); S=R.store
    for th in ('dark','light'):
        tr.evaluate("(t)=>document.documentElement.setAttribute('data-theme',t)",th)
        tr.evaluate("document.getElementById('m-graph').click()"); tr.wait_for_timeout(900)
        tr.evaluate("(()=>{const b=[...document.querySelectorAll('[data-gk]')].find(x=>/^RN:3\\.6/.test(x.dataset.gk)); b&&b.click()})()"); tr.wait_for_timeout(1200)
        g=tr.evaluate("[...document.querySelectorAll('.ggh')].map(h=>[h.innerText.replace(/\\s+/g,' '),h.parentElement.querySelectorAll('.gi .gl .gly').length,h.parentElement.querySelectorAll('.gi').length])")
        g3=[x for x in g if not x[0].startswith('PAES')]
        ok(f'{th}: Graph lists: every row of the security, target and threat lists has an icon', len(g3)>=3 and all(x[1]==x[2]>0 for x in g3), g)
        ok(f'{th}: Graph lists: the names are in the text colour', ink(tr,'.gi .gl.gl-u')=='ink', ink(tr,'.gi .gl.gl-u'))
        n=cnt(tr,'#gstart .gsi .gl.gl-u','.gly'); ok(f'{th}: Graph Start-from: every family row has an icon, name in the text colour', n[0]>20 and n[0]==n[1] and ink(tr,'#gstart .gsi:not(.cur) .gl.gl-u')=='ink', n)
        tr.evaluate("document.getElementById('m-threats').click()"); tr.wait_for_timeout(900)
        n=cnt(tr,'#classes .stage:not([data-thr=""])','.nm .gly'); ok(f'{th}: Threat Registry: every class row has the diamond, name in the text colour, code red', n[0]>=19 and n[0]==n[1] and ink(tr,'#classes .stage:not([data-thr=""]):not([aria-pressed="true"]) .nm')=='ink' and ink(tr,'#classes .stage:not([data-thr=""]):not([aria-pressed="true"]) .code')=='rgb(192, 0, 0)', (n,ink(tr,'#classes .stage:not([data-thr=""]) .code')))
        n=cnt(tr,'#targets .chip:not(.all)','.t .gly'); ok(f'{th}: Threat Registry: every target row of the left panel has an icon', n[0]>=30 and n[0]==n[1], n)
        n=cnt(tr,'.map tbody tr:not(.gh) th.rowh','.gly'); c=cnt(tr,'.map th.colh:not(.tot)','.gly'); ok(f'{th}: matrix: every row and every column heading has an icon; row names in the text colour', n[0]>=30 and n[0]==n[1] and c[0]>=19 and c[0]==c[1] and ink(tr,'.map tbody .lnk')=='ink', (n,c))
        ok(f'{th}: matrix: security elements carry the blue circle', tr.evaluate("(()=>{const r=document.querySelector('.map tbody tr.sec:not(.gh) .gly'); return !!r && !!r.querySelector('circle')})()"))
        tr.evaluate("document.getElementById('m-chains').click()"); tr.wait_for_timeout(900)
        n=cnt(tr,'#chains .chip','.t .gly'); ok(f'{th}: Expressions: every security domain has an icon', n[0]>=22 and n[0]==n[1], n)
        tr.evaluate("document.getElementById('m-work').click()"); tr.wait_for_timeout(900); w={}
        for src in ('tgt','thr','ctl','fw','chain'):
            tr.evaluate("(s)=>document.querySelector('[data-wb-src=\"'+s+'\"]').click()",src); tr.wait_for_timeout(500); w[src]=cnt(tr,'.wb-rb','.gly')
        ok(f'{th}: Workbench: every row of the five tabs has an icon', all(v[0]>0 and v[0]==v[1] for v in w.values()), w)
    tr.evaluate("document.documentElement.setAttribute('data-theme','dark')")
    # ---- restore that stops partway
    f,name,wr=backup(R,tr,'k1.json'); w1=json.dumps(S.get('work/T1'),sort_keys=True)
    tr.evaluate("window.__FAILSET=/^builds\\/T1$/"); restore(R,tr,f,'T1'); msg=bmsg(tr)
    ok('restore stopped at the game canvas: the message says the project was replaced, the rest not, and to restore again', 'stopped before the end' in msg and 'the project was replaced' in msg and 'restore again' in msg and 'notebooks' not in msg, msg)
    tr.evaluate("window.__FAILSET=/^work\\/T1$/"); restore(R,tr,f,'T1'); msg=bmsg(tr)
    ok('restore stopped at the first record: "nothing was replaced"', 'nothing was replaced' in msg, msg)
    tr.evaluate("window.__FAILSET=null"); restore(R,tr,f,'T1'); msg=bmsg(tr)
    ok('restore again without the fault: complete', 'restored from the backup' in msg and bool((S.get('wb/T1') or {}).get('restored')), msg)
    print('errs',[e for s_ in R.seats for e in s_.errs][:3]); ok('no page error', not [e for s_ in R.seats for e in s_.errs]); R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)

"""probe_left700.py: in the project, what the Issues tab and the Day 1 check read when something is NOT on the canvas (cases left as they are by v700)."""
import sys,json,re; sys.path.insert(0,'/home/claude/tests'); sys.argv=sys.argv[:1]
src=open('/home/claude/tests/t_k700.py',encoding='utf8').read(); exec(src[src.index('src=open('):src.index('with sync_playwright() as p:')])
def M(nodes,edges,ext=()):
    m=mk(nodes,edges)
    for n in m['nodes']:
        if n['id'] in ext: n['ext']=True
    return m
CASES=[('no Digital System on the canvas',M([n for n in FN if n[0]!=1],[e for e in FE if 1 not in e[:2]])),
       ('two Digital Systems',M(FN+[(30,'DS','Second system',1000,60)],FE)),
       ('two Digital Systems, one process in each',M(FN+[(30,'DS','Second system',1000,60)],[e for e in FE if e!=(1,3,'⊂')]+[(30,3,'⊂')])),
       ('every process enabled by an External Digital System only',M([n for n in FN if n[0] not in (6,7,21,22,23,24,25,26,14,15)]+[(40,'DS','Cloud provider',600,470),(41,'VPe','Contract owner',900,470)],[e for e in FE if not ({6,7,21,22,23,24,25,26,14,15}&set(e[:2]))]+[(40,4,'1.1'),(40,5,'1.1'),(40,3,'1.1'),(41,40,'1.3')],ext=(40,))),
       ('an empty canvas',M([],[])),
       ('a Digital System and nothing else',M(FN[:1],[]))]
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    for name,m in CASES:
        tr.evaluate("(m)=>{localStorage.setItem('usm-work',JSON.stringify(m)); localStorage.removeItem('usm-work-ex'); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang','en')}",m)
        R.reload(tr); work(tr); tr.wait_for_timeout(500)
        if not tr.query_selector('#bdsvg'): work(tr)
        r=tr.evaluate(READ); print(name,'|',r['tab'],'|',r['prog'][:1],'|',[c for c in r['chk'] if c.startswith('✗')],'|',r['lines'][:3])
    print('errors',[x for s in R.seats for x in s.errs][:2]); R.close()

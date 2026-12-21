"""probe_gaps701.py: in the project (Workbench › Work period), states where the Day 1 check is not 8 of 8: does the Issues list name something?
   Reads Day 1 progress, the red Day 1 lines, the Issues tab and its lines. NAV_HTML=/path/page.html for another page."""
import sys,json,re; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_k701.py',encoding='utf8').read(); exec(src[src.index('src=open('):src.index('with sync_playwright() as p:')])
A=[(1,'DS','System',600,60),(2,'VPr','Process A',300,190),(3,'VPr','Process B',900,190)]
CASES=[
 ('empty canvas',[],[],()),
 ('only a Digital System',A[:1],[],()),
 ('a Digital System and two Value Processes, nothing else',A,[(1,2,'⊂'),(1,3,'⊂')],()),
 ('only people and assets, no process',[n for n in FN if n[1] in ('VA','VC','VD','VH','VPe')],[e for e in FE if e[2]=='1.3' or (e[2]=='1.1' and e[1] in (6,7))],()),
 ('every process enabled by an External Digital System, no Value Asset',A+[(31,'DS','Cloud provider',600,330),(11,'VPe','Alice',60,250),(12,'VPe','Dan',1100,190),(15,'VPe','Carol',900,470)],[(1,2,'⊂'),(1,3,'⊂'),(31,2,'1.1'),(31,3,'1.1'),(11,2,'1.2'),(12,3,'1.2'),(15,31,'1.3')],(31,)),
 ('one Value Process only, in a Digital System, complete below',[n for n in FN if n[0] not in (3,7,24,25,26,12,15)],[e for e in FE if not ({e[0],e[1]}&{3,7,24,25,26,12,15})],()),
 ('sub-processes with no Value Process above them',[n for n in FN if n[0] not in (2,)],[e for e in FE if 2 not in e[:2]],()),
]
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    def load(pg,m):
        pg.evaluate("(m)=>{const o=JSON.parse(localStorage.getItem('usm-work')||'{}'); localStorage.setItem('usm-work',JSON.stringify(Object.assign(o,m))); localStorage.removeItem('usm-work-ex'); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang','en')}",m)
        R.reload(pg); work(pg); pg.wait_for_timeout(500)
        if not pg.query_selector('#bdsvg'): work(pg)
        return pg.evaluate(READ)
    for name,N_,E_,ext in CASES:
        r=load(tr,mk(N_,E_,ext)); red=[c for c in r['chk'] if c.startswith('✗')]
        print(f"\n== {name}\n   Day 1 {r['prog'][:1]} · tab {r['tab']!r}\n   red: "+' | '.join(x[:70] for x in red)+"\n   lines: "+' | '.join(x[:90] for x in r['lines'])+("\n   note: "+r['note'][0][:60] if r['note'] else ''))
    print('errors',[x for s in R.seats for x in s.errs][:3]); R.close()

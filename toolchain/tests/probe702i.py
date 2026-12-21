"""probe702i.py: does a member's own notebook survive a reload? The test harness delivers the first snapshot of a document even after
   the page has unsubscribed from it; a real database client does not. Here the harness is made strict (no delivery after unsubscribe),
   and the two orders are tried: the lead document first (as subscribed), and the team's notebooks first (the lead document late)."""
import sys, json, re; sys.path.insert(0, '/home/claude/tests')
MODE = sys.argv[1] if len(sys.argv) > 1 else 'strict'
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
OLD = "onSnapshot:f=>{(D[p]=D[p]||[]).push(f);setTimeout(()=>f({exists:!!S[p],data:()=>S[p]}),0);return()=>{D[p]=(D[p]||[]).filter(x=>x!==f)}}"
assert _s.JS.count(OLD) == 1
if MODE == 'strict':     NEW = "onSnapshot:f=>{(D[p]=D[p]||[]).push(f);let on=true;setTimeout(()=>{if(on)f({exists:!!S[p],data:()=>S[p]})},0);return()=>{on=false;D[p]=(D[p]||[]).filter(x=>x!==f)}}"
elif MODE == 'leadlate': NEW = "onSnapshot:f=>{(D[p]=D[p]||[]).push(f);let on=true;setTimeout(()=>{if(on)f({exists:!!S[p],data:()=>S[p]})},p.startsWith('lead/')?400:0);return()=>{on=false;D[p]=(D[p]||[]).filter(x=>x!==f)}}"
else: NEW = OLD
_s.JS = _s.JS.replace(OLD, NEW)
def wb(pg): return [b.get('title') for b in pg.evaluate("(()=>{try{return JSON.parse(localStorage.getItem('usm-wb')||'{}').books||[]}catch(e){return []}})()")]
def st(R): return {k: [b.get('title') for b in (v.get('books') or [])] for k, v in R.store.items() if k.startswith('wb/T1')}
with sync_playwright() as p:
    R, tr, a, m = room(p)
    print(MODE, '| after room(): member', wb(m), '| store', st(R))
    book(R, m, 'MINE-2'); m.wait_for_timeout(1500); R.sync(900); R.sync(900)
    print(MODE, '| member made MINE-2:', wb(m))
    # a plain reload of the browser page, nothing pushed by the harness afterwards
    m.evaluate("(j)=>{window.name='S0:'+j}", json.dumps(R.store)); m.reload(wait_until='commit'); m.wait_for_timeout(4000)
    print(MODE, '| member reloaded (plain reload):', wb(m), '|', m.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')"))
    R.close()

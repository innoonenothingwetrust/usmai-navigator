import sys, json, re; sys.path.insert(0, '/home/claude/tests')
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
LS = "(()=>{const w=JSON.parse(localStorage.getItem('usm-wb')||'{}'); return {lens:w.lens, bctx:localStorage.getItem('usm-pae-explorer-bctx'), books:(w.books||[]).map(b=>b.title)}})()"
with sync_playwright() as p:
    R, tr, a, m = room(p)
    print('store wb/T1 ctx:', repr(R.store['wb/T1'].get('ctx')), '| member', m.evaluate(LS), '| lead', a.evaluate(LS))
    R.store['wb/T1'] = dict(R.store['wb/T1'], ctx='hospital')
    m.evaluate("(j)=>{window.name='S0:'+j}", json.dumps(R.store)); m.reload(wait_until='commit'); m.wait_for_timeout(4500)
    print('after: store ctx', repr(R.store['wb/T1'].get('ctx')), '| member', m.evaluate(LS), '|', m.evaluate("JSON.stringify((window.__S||{})['wb/T1'].ctx)"))
    R.close()

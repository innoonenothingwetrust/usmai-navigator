"""probe_build700.py OUT.json: free Build (the Build menu). The Issues tab, the list and its sentences for every example of Build and for three models,
to compare one version of the page with another (NAV_HTML=/path/page.html): the rule of 28 Nov is for the project, free Build must read the same."""
import sys,json,re; sys.path.insert(0,'/home/claude/tests')
OUT=sys.argv[1]; sys.argv=sys.argv[:1]
src=open('/home/claude/tests/t_k700.py',encoding='utf8').read(); exec(src[src.index('src=open('):src.index('with sync_playwright() as p:')])
res={}
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    RD="(()=>{const t=(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\s+/g,' ').trim():''}; return {tab:t('[data-bd-ltab=\"issues\"]'), pill:t('#bd-isspill'), panel:t('#bdissl'), legend:t('#bd-legend')}})()"
    def build(m):
        tr.evaluate("(m)=>{if(m) localStorage.setItem('usm-build',JSON.stringify(m)); else localStorage.removeItem('usm-build'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang','en')}",m)
        R.reload(tr); tr.evaluate("document.getElementById('m-build').click()"); tr.wait_for_timeout(1300)
    for name,m in (('his case',HIS),('nobody',NOBODY),('complete',mk(FN,FE)),('partial',mk([x for x in FN if x[0]!=23],[e for e in FE if 23 not in e[:2]]))):
        build(m); res['model: '+name]=tr.evaluate(RD)
    build(None)
    if tr.query_selector('[data-bd-act="ex-pick"]'): tr.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); tr.wait_for_timeout(500)
    ids=tr.evaluate("[...document.querySelectorAll('#bd-ex option')].map(o=>o.value).filter(Boolean)")
    for i in ids:
        if not tr.query_selector('#bd-ex'):
            tr.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]')?.click()"); tr.wait_for_timeout(500)
        tr.select_option('#bd-ex',i); tr.wait_for_timeout(1300); res['example: '+i]=tr.evaluate(RD)
    res['errors']=[x for s in R.seats for x in s.errs]; R.close()
json.dump(res,open(OUT,'w'),ensure_ascii=False,indent=1); print(len(res)-1,'states', 'errors', res['errors'][:2])

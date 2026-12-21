"""t_reuse.py: the Comply once overview (v665)."""
import sys,os,re; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
res=[]
def ok(n,c,x=''): res.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n, '' if c else '-> '+str(x)[:300])
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1500,h=950); pg.evaluate("document.documentElement.dataset.theme='light'")
    pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(900)
    side=pg.evaluate("[...document.querySelectorAll('aside button, #side button, .side button')].map(b=>b.textContent.trim()).filter(t=>/Comply once/.test(t))")
    ok('the overview is listed in the Graph sidebar', side, side)
    pg.evaluate("location.hash='#g-V.reuse'"); pg.wait_for_timeout(1200)
    T=lambda: pg.evaluate("document.getElementById('detail').innerText")
    t=T(); ok('the page opens by its link', 'Comply once: what you already cover' in t or 'COMPLY ONCE' in t.upper(), t[:200])
    n=pg.evaluate("document.querySelectorAll('.ru-chip').length"); ok('one chip per framework, ATT&CK left out', n>=20 and not pg.evaluate("[...document.querySelectorAll('.ru-chip')].some(b=>/ATT&CK/.test(b.textContent))"), n)
    ok('nothing chosen: a hint, no bars', 'Pick at least one framework above.' in t and pg.evaluate("document.querySelectorAll('.ru-row').length")==0)
    pick=lambda name: pg.evaluate("n=>{const b=[...document.querySelectorAll('.ru-chip')].find(b=>b.textContent.trim().startsWith(n)); b.click(); return b.textContent}",name)
    pick('PCI DSS'); pg.wait_for_timeout(300); pick('ISO 27001'); pg.wait_for_timeout(400)
    rows=pg.evaluate("[...document.querySelectorAll('.ru-row')].map(r=>r.innerText.replace(/\\s+/g,' '))"); print('   rows:', rows[:5])
    ok('bars for every other framework', len(rows)==n-2, len(rows))
    nums=[re.search(r'(\d+)% (\d+) of (\d+) PAEs already covered · (\d+) new',r) for r in rows]
    ok('each bar: percent, covered of total, new; the numbers add up', all(m and int(m[2])+int(m[4])==int(m[3]) and int(m[1])==round(100*int(m[2])/int(m[3])) for m in nums), [r for r,m in zip(rows,nums) if not m][:2])
    ok('sorted by share covered', [int(m[1]) for m in nums]==sorted([int(m[1]) for m in nums],reverse=True))
    st=pg.evaluate("document.querySelector('#detail .stats').innerText.replace(/\\s+/g,' ')"); ok('headline: 2 complied with, distinct PAEs', re.search(r'2 already complied with [\d,]+ distinct canonical PAEs they require',st), st)
    pg.click('.ru-row >> nth=0'); pg.wait_for_timeout(500)
    d=pg.evaluate("document.querySelector('.ru-det').innerText"); m0=nums[0]
    ok('a bar opens the New list by security domain', re.search(r'New · %s'%m0[4], d) and pg.evaluate("document.querySelectorAll('.ru-det .gi').length")==min(40,int(m0[4])), d[:200])
    pg.click('[data-ru-tab="cov"]'); pg.wait_for_timeout(400)
    ok('Already covered lists the shared PAEs', pg.evaluate("document.querySelectorAll('.ru-det .gi').length")==min(40,int(m0[2])))
    pg.screenshot(path=S+'reuse_light.png')
    pg.evaluate("document.documentElement.dataset.theme='dark'"); pg.wait_for_timeout(300); pg.screenshot(path=S+'reuse_dark.png'); pg.evaluate("document.documentElement.dataset.theme='light'")
    pg.reload(wait_until='commit'); pg.wait_for_timeout(3500); pg.evaluate("location.hash='#g-V.reuse'"); pg.wait_for_timeout(1000)
    ok('the choice is remembered after a reload', pg.evaluate("[...document.querySelectorAll('.ru-chip[aria-pressed=\"true\"]')].length")==2)
    pg.evaluate("document.querySelector('[data-ru-post]').click()"); pg.wait_for_timeout(600); pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(1000)
    w=pg.evaluate("[...document.querySelectorAll('textarea.wb-note')].map(x=>x.value).join('\\n')"); ok('Post to Workbench puts the result in a notebook', 'Frameworks already complied with: ' in w and '% already covered (' in w, w[:200])
    pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(700); pg.evaluate("location.hash='#g-V.reuse'"); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('[data-ru-clear]').click()"); pg.wait_for_timeout(400); ok('Clear the choice empties it', pg.evaluate("document.querySelectorAll('.ru-row').length")==0)
    pick('PCI DSS'); pg.wait_for_timeout(300); pg.evaluate("document.documentElement.lang='ja'; const b=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='日本語'); if(b) b.click()"); pg.wait_for_timeout(1200)
    tj=T(); ok('Japanese: heading and a bar line are translated', '一度の対応で済ませる' in tj and '件が対応済み' in tj, tj[:300]); pg.screenshot(path=S+'reuse_ja.png')
    ok('no page error', not errs, errs[:2]); b.close()
print('SUMMARY',sum(res),'of',len(res))

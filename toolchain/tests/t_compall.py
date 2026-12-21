"""t_compall.py: Compliance, "Which regulations does this project touch?" (v635)."""
import sys,re; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
R=[]
def ok(n,c,i=''): R.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else str(i)[:400])
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True); pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx="pick"]','bank|3'); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('.bia-wkv [data-wk-comp]').click()"); pg.wait_for_timeout(900)
    rows=pg.evaluate("[...document.querySelectorAll('.comp-ar')].map(r=>[r.getAttribute('data-comp-pick'),...[...r.querySelectorAll('td')].slice(1).map(td=>+td.textContent)])"); print('  ',rows[:6])
    ok('overview: twenty regulations, sorted by statements addressed', len(rows)==20 and [r[1] for r in rows]==sorted([r[1] for r in rows],reverse=True), rows[:4])
    ok('overview: the finished bank example touches several regulations', sum(1 for r in rows if r[1]>0)>=3 and rows[0][1]>0, [r[:2] for r in rows])
    ok('overview: evidenced never above addressed, addressed + next never above the statements', all(r[2]<=r[1] and r[1]+r[3]<=r[4] for r in rows), rows[:4])
    top=rows[0]; pg.click('.comp-ar >> nth=0'); pg.wait_for_timeout(900); t=pg.evaluate("document.querySelector('main').innerText").replace('\n',' ')
    m=re.search(r'(\d+)\s*statements? of this regulation addressed by the project, of\s*([\d,]+)',t); sel=pg.evaluate("document.getElementById('comp-fw').value")
    ok('a click on a row chooses the regulation and maps it; the result agrees with the row', sel==top[0] and m and int(m.group(1))==top[1] and int(m.group(2).replace(',',''))==top[4], (sel,top,m and m.groups()))
    ok('the picked row is marked, the overview stays', pg.evaluate("document.querySelector('.comp-ar.on')?.getAttribute('data-comp-pick')")==top[0])
    pg.evaluate("document.querySelector('[data-wkx-day=\"1\"]').click()"); pg.wait_for_timeout(1000); r1=pg.evaluate("[...document.querySelectorAll('.comp-ar')].map(r=>+r.querySelectorAll('td')[1].textContent)"); t=pg.evaluate("document.querySelector('main').innerText")
    ok('as of Day 1: nothing addressed anywhere, and the page says why', len(r1)==20 and sum(r1)==0 and 'has no security yet' in t, (r1[:5],))
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1500); t=pg.evaluate("document.querySelector('main').innerText")
    ok('Japanese: the overview is in Japanese', 'このプロジェクトはどの規制に触れているか' in t and 'Which regulations' not in t and '件の規制' in t, t[:300])
    ok('no page error', not errs, errs[:2]); b.close()
print('SUMMARY',sum(R),'of',len(R))

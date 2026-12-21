"""t_day3.py: Compliance (all 20 regulations on the Retail bank example), the ten use cases with every walk-through step, Day 4 as the trainer (order, performing team, clock, end, lock). 18 Nov 2026.
usage: t_day3.py [comp] [uc] [d4]"""
import sys, re; WHAT=sys.argv[1:] or ['comp','uc','d4']
sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
R=[]
def ok(n,c,info=''):
    R.append((n,bool(c))); print('PASS' if c else 'FAIL',n,'' if c else info); sys.stdout.flush()
txt=lambda pg: pg.evaluate("document.querySelector('main').innerText")
with sync_playwright() as p:
    if 'comp' in WHAT:
        b,pg,errs=C.fresh(p,owner=True)
        pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx="pick"]','bank|3'); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('.bia-wkv [data-wk-comp]').click()"); pg.wait_for_timeout(700)
        fws=pg.evaluate("[...document.querySelectorAll('#comp-fw option')].map(o=>o.value).filter(Boolean)"); ok('Compliance: twenty regulations offered', len(fws)==20, len(fws))
        bad=[]; tot=0
        for fw in fws:
            pg.select_option('#comp-fw',fw); pg.evaluate("document.querySelector('[data-comp-act=\"map\"]').click()"); pg.wait_for_timeout(450); t=txt(pg)
            m=re.search(r'(\d+)\s*statements? of this regulation addressed by the project, of\s*([\d,]+)',t.replace('\n',' '))
            if not m: bad.append(fw)
            else: tot+=int(m.group(1))
        ok('Compliance: every regulation maps and states "n statements addressed, of N"', not bad, bad); ok('Compliance: the bank example addresses statements somewhere', tot>=10, tot)
        pg.select_option('#comp-fw',fws[0]); pg.evaluate("document.querySelector('[data-comp-act=\"map\"]').click()"); pg.wait_for_timeout(500)
        ok('Compliance: Whole regulation view', pg.evaluate("(()=>{const b=[...document.querySelectorAll('main button')].find(b=>/^Whole regulation/.test(b.textContent.trim())); if(!b) return false; b.click(); return true})()")); pg.wait_for_timeout(600)
        t=txt(pg); ok('Compliance: Collapse all / Expand all in the whole view', 'Collapse all' in t and 'Expand all' in t)
        ok('Compliance: Download for the auditor, Copy as text, Post to Workbench', all(k in t for k in ('Download for the auditor','Copy as text','Post to Workbench')))
        ok('Compliance: no page error', not errs, errs[:2]); b.close()
    if 'uc' in WHAT:
        b,pg,errs=C.fresh(p,owner=False); n=0; bad=[]
        for u in range(1,11):
            pg.goto('file://'+C.NAV+'#case-uc%d'%u); pg.reload(); pg.wait_for_timeout(2600)
            steps=pg.evaluate("[...document.querySelectorAll('main button')].filter(b=>b.textContent.trim()==='Show').length")
            if steps<3: bad.append(('uc%d'%u,'steps',steps)); continue
            for k in range(1,steps+1):
                pg.goto('file://'+C.NAV+'#case-uc%d-%d'%(u,k)); pg.reload(); pg.wait_for_timeout(2300); n+=1
                bar=pg.evaluate("(()=>{const e=[...document.querySelectorAll('body *')].find(e=>e.children.length<12&&/◀/.test(e.textContent)&&/▶|Done/.test(e.textContent)&&getComputedStyle(e).position==='fixed'); return e?e.innerText.replace(/\\s+/g,' ').slice(0,60):''})()")
                if not bar or errs: bad.append(('uc%d-%d'%(u,k),bar[:20],errs[:1])); errs.clear()
        ok('Use cases: ten pages, every walk-through step opens with its bar and no error (%d steps)'%n, not bad and n>=50, bad[:6]); b.close()
    if 'd4' in WHAT:
        b,pg,errs=C.fresh(p,owner=True); pg.on('dialog',lambda d:d.accept())
        pg.goto('file://'+C.NAV+'#game-D4-P'); pg.reload(); pg.wait_for_timeout(3500); t=txt(pg)
        ok('Day 4 page: the passes and the button to the presentation', all(k in t for k in ('Value','Threat','Security','Validation','Close','Open the presentation of our project')))
        pg.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); pg.wait_for_timeout(1200); pg.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); pg.wait_for_timeout(1200)
        t0=txt(pg); pg.evaluate("document.querySelector('[data-bd-rv=\"draw\"]').click()"); pg.wait_for_timeout(900); t1=txt(pg)
        ok('Day 4 Scores: Draw the order changes the page and offers Draw again', t1!=t0 and 'Draw again' in t1, t1[:300].replace('\n',' | '))
        pg.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); pg.wait_for_timeout(1200); t2=txt(pg)
        ok('Day 4 Scores: a team named performing; the clock is on the Value pass', re.search(r'performing',t2,re.I) and 'Value' in t2, t2[:400].replace('\n',' | '))
        seen=[]
        for i in range(6):
            pg.evaluate("document.querySelector('[data-bd-rv=\"clk\"][data-c=\"next\"]').click()"); pg.wait_for_timeout(500); tt=txt(pg); m=re.search(r'CLOCK\s+(\w+)',tt); seen.append(m.group(1) if m else '?')
        ok('Day 4 clock: Next stage walks the stages', seen[:5]==['Red','Blue','Orange','The','Questions'], seen)   # v656: 'Red is up · Threat'
        pg.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); pg.wait_for_timeout(1000); t3=txt(pg)
        ok('Day 4 Scores: ending the team marks it ✓', '✓' in t3 and not re.search(r'Team 1[^\\n]*performing',t3), '')
        pg.evaluate("document.querySelector('[data-bd-rv=\"lock\"]').click()"); pg.wait_for_timeout(900); t4=txt(pg)
        ok('Day 4 Scores: Lock the round', 'Unlock the round' in t4 and 'Changeover' in t4, t4[:300].replace('\n',' | '))
        ok('Day 4: no page error', not errs, errs[:2]); b.close()
print('SUMMARY',sum(c for _,c in R),'of',len(R),'| failed:',[n for n,c in R if not c])

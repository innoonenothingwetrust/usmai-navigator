"""t_brief.py (v670): in the project, the checks listed in the brief and the n/n counters on the Day tabs follow the canvas, like the Check pill."""
import sys,os,re; sys.path.insert(0,'/home/claude/guide/capture'); A=sys.argv[1:]; sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:500]); sys.stdout.flush()
ST="(()=>{const ul=document.getElementById('wk-checks'); const pill=document.getElementById('bd-chkpill'); return {ok: ul?[...ul.children].filter(li=>li.className==='ok').length:-1, n: ul?ul.children.length:-1, two:(ul?[...ul.children].map(li=>li.textContent).find(t=>/Two or more/.test(t)):'')||'', pill: pill?pill.textContent.trim():'', tab:(document.querySelector('.wk-day[aria-selected=\"true\"] .wk-prog')||{}).textContent||''}})()"
def same(s):
    m=re.search(r'(\d+) of (\d+)',s['pill']); return bool(m) and int(m.group(1))==s['ok'] and int(m.group(2))==s['n'] and s['tab']=='%d/%d'%(s['ok'],s['n'])
with sync_playwright() as p:
    for who in (False,True):
        b,pg,errs=C.fresh(p,owner=who); w='trainer' if who else 'member'
        pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(1200); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(1500)
        s0=pg.evaluate(ST); ok(w+': empty canvas: brief, Day tab and pill agree (0 of 7)', same(s0) and s0['ok']==0, s0)
        add=lambda k: (pg.evaluate("(k)=>document.querySelector('[data-bd-add=\"'+k+'\"]').click()",k), pg.wait_for_timeout(600))
        add('DS'); add('VPr'); s1=pg.evaluate(ST); ok(w+': one Value Process: the brief says "1 on the canvas"', '(1 on the canvas)' in s1['two'] and same(s1), s1)
        add('VPr'); add('VPr'); s2=pg.evaluate(ST); ok(w+': three Value Processes: "Two or more" ticks in the brief at once, and brief = Day tab = pill', '(3 on the canvas)' in s2['two'] and s2['ok']>=1 and same(s2), s2)
        pg.evaluate("document.querySelector('[data-bd-act=\"undo\"]').click()"); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-bd-act=\"undo\"]').click()"); pg.wait_for_timeout(600)
        s3=pg.evaluate(ST); ok(w+': Undo twice: the brief goes back to "1 on the canvas" and loses the tick', '(1 on the canvas)' in s3['two'] and same(s3) and s3['ok']<s2['ok'], s3)
        pg.evaluate("document.querySelector('[data-bd-act=\"redo\"]').click()"); pg.wait_for_timeout(600); s4=pg.evaluate(ST); ok(w+': Redo: the brief follows', '(2 on the canvas)' in s4['two'] and same(s4), s4)
        pg.keyboard.press('Delete'); pg.wait_for_timeout(600); s5=pg.evaluate(ST); ok(w+': after deleting the selected icon the three still agree', same(s5), s5)
        ok(w+': no page error', not errs, errs[:2]); b.close()
print(sum(OKS),'of',len(OKS),'pass')

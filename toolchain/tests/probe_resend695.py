"""t_seats_d4.py (19 Nov 2026): Day 4 with a trainer and four seats on one shared store: the presenting team's PROJECT reaches the evaluating teams, sheets are scored and sent, the trainer sees them, the round is locked, the presenting team reads its feedback."""
import sys,re; sys.path.insert(0,'/home/claude/tests')
from seats import *
import json as _j, re as _r
_src=open('/home/claude/guide/capture/c_1109.py',encoding='utf8').read(); _i=_src.index('MODEL = '); _ns={}; exec(_src[_i:_src.index('def seed_model')],_ns)
class C: MODEL=_ns['MODEL']
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:700]); sys.stdout.flush()
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(200)
main=lambda pg: pg.evaluate("document.querySelector('main').innerText")
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True); a=R.seat('A'); c=R.seat('C'); d=R.seat('D'); e=R.seat('E')
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    pick(a,'T1'); pick(c,'T2'); pick(d,'T3'); pick(e,'T2')
    a.evaluate("m=>localStorage.setItem('usm-work',JSON.stringify(m))",C.MODEL); R.reload(a)
    a.evaluate("document.getElementById('m-work').click()"); a.wait_for_timeout(700); a.evaluate("document.querySelector('[data-wb-act=\"project\"]')?.click()"); a.wait_for_timeout(1500)
    a.evaluate("document.querySelectorAll('[data-bd-add]')[0]?.click()"); a.wait_for_timeout(2200); R.sync(); R.sync(); NP=len(R.store.get('work/T1',{}).get('nodes',[])); print('   Team 1 project icons in the store:',NP)
    ok('Team 1 has a project in the shared store and no Team canvas of the games', NP>=11 and 'builds/T1' not in R.store, sorted(R.store.keys()))
    tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1200)
    tr.evaluate("document.querySelector('[data-bd-rv=\"draw\"]').click()"); tr.wait_for_timeout(700); tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    _ord=[v['order'] for k,v in R.store.items() if isinstance(v,dict) and isinstance(v.get('order'),list)]; _led=sorted(k.split('/')[1] for k,v in R.store.items() if k.startswith('lead/') and isinstance(v,dict) and v.get('dev'))
    ok('v663: the draw holds only the teams that have a lead machine', _ord and sorted(_ord[-1])==_led and 0<len(_led)<8, [_ord,_led])
    def review(s):
        s.evaluate("location.hash='#game-D4-P'"); s.wait_for_timeout(1500); s.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); s.wait_for_timeout(1300); s.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); s.wait_for_timeout(1200); R.sync(); s.wait_for_timeout(400)
    for s in (c,d,e): review(s)
    ti=c.evaluate("(()=>{const t=document.querySelector('[data-bd-team=\"T1\"]'); return t?[t.disabled,t.querySelectorAll('svg g').length,t.innerText.replace(/\\n/g,' | ').slice(0,80)]:null})()")
    ok('an evaluating team sees the presenting team with its project, and can open it', ti and not ti[0] and ti[1]>=11, ti)
    def sheet(s,vals):
        s.evaluate("document.querySelector('[data-bd-team=\"T1\"]').click()"); s.wait_for_timeout(1200); s.evaluate("document.querySelector('[data-rv-present]').click()"); s.wait_for_timeout(1600)
        t0=main(s); seen=[]
        for ps in range(5):
            s.evaluate("p=>document.querySelector('[data-bia-act=\"pass\"][data-bia-pass=\"'+p+'\"]').click()",ps); s.wait_for_timeout(600)
            for i in range(ps*3,ps*3+3): s.evaluate("([i,v])=>document.querySelector('[data-bia-act=\"rvsc\"][data-i=\"'+i+'\"][data-v=\"'+v+'\"]')?.click()",[i,vals[ps]]); s.wait_for_timeout(200)
            w=s.query_selector('[data-bia-why]'); 
            if w: w.fill('pass %d: reasons from %s'%(ps+1,s.name)); s.evaluate("document.querySelector('[data-bia-why]').dispatchEvent(new Event('change',{bubbles:true}))"); s.wait_for_timeout(200)
            seen.append(re.search(r'OUR SHEET[^\n]*',main(s)).group(0) if re.search(r'OUR SHEET[^\n]*',main(s)) else '?')
        return t0,seen
    t0,seen=sheet(c,[5,4,3,4,5]); print('   Team 2 sheet line per pass:',seen)
    ok('v663: an untouched sheet starts empty (0 of 15 scored)', re.search(r'\b0 of 15 scored', t0, re.I), re.findall(r'[^\n]*of 15 scored[^\n]*', t0, re.I)[:2])
    ok('the evaluator follows "their project and their BIA", read-only', 'You are following' in t0 and 'Team 1' in t0 and 'Read-only' in t0, t0[:200])
    print('   controls on the Close pass:',c.evaluate("[...document.querySelectorAll('main button')].map(b=>b.textContent.trim().slice(0,30)+'|'+[...b.attributes].filter(x=>x.name.startsWith('data-')).map(x=>x.name+'='+x.value).join(' ')).filter(x=>/send|sheet|rvsend|Send/i.test(x))"))
    def send(s): r=s.evaluate("(()=>{const b=[...document.querySelectorAll('main button')].find(b=>/Send (our|the) sheet|Update our sheet|Send our/i.test(b.textContent)); if(!b) return 'no button'; if(b.disabled) return 'disabled'; b.click(); return 'sent'})()"); s.wait_for_timeout(1200); R.sync(); R.sync(); return r
    r1=send(c); revs=[k for k in R.store if k.startswith('reviews/')]; print('   send:',r1,'| reviews in store:',revs, [ (R.store[k].get('total'),R.store[k].get('max')) for k in revs])
    ok('Team 2 sends its sheet on the Close pass: 63 of 75 in the shared store', r1=='sent' and len(revs)==1 and R.store[revs[0]].get('total')==63 and R.store[revs[0]].get('max')==75, (r1,[R.store[k] for k in revs][:1]))
    # ---- probe (2 Dec 2026): what happens to a rejected sheet when its team sends it again
    K=revs[0]; print('   sheet',K,'ok =',R.store[K].get('ok'),'total',R.store[K].get('total'))
    tr.wait_for_timeout(500); R.sync()
    tr.evaluate("(()=>{const b=document.querySelector('[data-bd-rv=\"open\"][data-team=\"T1\"]'); b&&b.click()})()"); tr.wait_for_timeout(700)
    print('   trainer buttons in the opened block:',tr.evaluate("[...document.querySelectorAll('.rv-sheets button')].map(b=>b.textContent.trim())"))
    tr.evaluate("document.querySelector('.rv-sheets [data-bd-rv=\"ok\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    print('   after Reject: ok =',R.store[K].get('ok'),'| trainer line:',tr.evaluate("(document.querySelector('.rv-tab tbody tr')||{}).innerText").replace('\n',' | ')[:160])
    ok('probe: the trainer rejects the sheet: ok is false in the shared store', R.store[K].get('ok') is False, R.store[K])
    seen_c=c.evaluate("(RV0=>JSON.stringify((window.__S||{})['"+K+"']))()"); print('   the team machine holds:',seen_c[:200])
    # the team changes one score and sends again
    c.evaluate("document.querySelector('[data-bia-act=\"pass\"][data-bia-pass=\"0\"]').click()"); c.wait_for_timeout(600)
    c.evaluate("document.querySelector('[data-bia-act=\"rvsc\"][data-i=\"0\"][data-v=\"2\"]')?.click()"); c.wait_for_timeout(300)
    c.evaluate("document.querySelector('[data-bia-act=\"pass\"][data-bia-pass=\"4\"]').click()"); c.wait_for_timeout(600)
    r3=send(c); print('   send again:',r3,'| total',R.store[K].get('total'),'| ok =',R.store[K].get('ok'))
    toast=c.evaluate("(document.querySelector('.bd-toast,.toast,[role=status]')||{}).innerText||''"); print('   message on the team machine:',toast[:200])
    mc=main(c); print('   team machine lines about the sheet:',[l for l in mc.split('\n') if re.search(r'reject|not counted|sent|OUR SHEET',l,re.I)][:6])
    ok('probe: the sheet sent again has the new total', R.store[K].get('total')==60, R.store[K].get('total'))
    print('RESULT: after the team sends again, ok =',R.store[K].get('ok'),'=> the sheet', 'STAYS REJECTED' if R.store[K].get('ok') is False else 'COUNTS AGAIN')
    tr.wait_for_timeout(600); R.sync(); print('   trainer line now:',tr.evaluate("(document.querySelector('.rv-tab tbody tr')||{}).innerText").replace('\n',' | ')[:160]); print('   trainer block:',tr.evaluate("[...document.querySelectorAll('.rv-sheets tr.rv-s')].map(r=>r.innerText.replace(/\\s+/g,' ').trim())"))
    tr.evaluate("document.querySelector('.rv-sheets [data-bd-rv=\"ok\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    print('   after Count it again: ok =',R.store[K].get('ok'),'| trainer line:',tr.evaluate("(document.querySelector('.rv-tab tbody tr')||{}).innerText").replace('\n',' | ')[:160])
    ok('probe: Count it again clears the mark', R.store[K].get('ok') is None, R.store[K].get('ok'))
    print('errs',[s.errs[:2] for s in R.seats]); R.close()

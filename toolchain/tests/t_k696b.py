"""t_k696b.py (v696; built on t_seats_d4.py): a rehearsal sheet is removed by the trainer, the team machine starts from an empty sheet, the real sheet counts. Day 4 with a trainer and four seats on one shared store: the presenting team's PROJECT reaches the evaluating teams, sheets are scored and sent, the trainer sees them, the round is locked, the presenting team reads its feedback."""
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
    # ---- v696: the trainer removes the Day 4 rehearsal from the Scoreboard
    K=revs[0]; before=dict(R.store[K]); RD=dict(R.store['wb/_round'])
    def to_board(): tr.evaluate("document.getElementById('m-games').click()"); tr.wait_for_timeout(600); tr.evaluate("document.querySelector('[data-gm-pick=BOARD]').click()"); tr.wait_for_timeout(900)
    def to_dash(): tr.evaluate("document.getElementById('m-games').click()"); tr.wait_for_timeout(500); tr.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); tr.wait_for_timeout(900); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1100); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1000)
    def rsc(k,a,ms=700): tr.evaluate("([k,a])=>{const b=document.querySelector('[data-rs=\"'+k+'\"][data-rs-act=\"'+a+'\"]'); b&&b.click()}",[k,a]); tr.wait_for_timeout(ms); R.sync(); R.sync()
    row=lambda k: tr.evaluate("(k)=>{const r=document.querySelector('tr[data-rs-row=\"'+k+'\"]'); return r?[...r.children].map(c=>c.innerText.replace(/\\s+/g,' ').trim()):null}",k)
    to_board(); rsc('x','open'); r0=row('d4'); print('   line before:',r0)
    ok('v696: the Scoreboard line for Day 4 shows the rehearsal: 1 sheet, the round has started', r0 and r0[1]=='1 sheet · the round has started' and r0[2]=='Remove them', r0)
    line0=[l for l in main(c).split('\n') if 'OUR SHEET' in l][:1]; print('   team machine before:',line0,[l for l in main(c).split('\n') if re.search(r'Sent \d',l)][:1])
    rsc('d4','remove',300); rsc('d4','remove',1000); r1=row('d4'); print('   line after:',r1)
    ok('v696: removed: the sheet is marked, the round is empty, the line offers "Put them back"', R.store[K].get('gone') and R.store[K].get('total')==63 and R.store['wb/_round']=={'game':'D4-P','perf':[],'locked':False} and r1[2]=='Put them back', (R.store[K].get('gone'),R.store['wb/_round'],r1))
    c.wait_for_timeout(700); mc=main(c); l1=[l for l in mc.split('\n') if 'OUR SHEET' in l][:1]; print('   team machine after:',l1,[l for l in mc.split('\n') if re.search(r'Sent \d|not named|has not',l)][:2])
    ok('v696: on the team machine the sheet is no longer "sent" and its 63 points are gone from the screen', not re.search(r'Sent \d', mc) and '63 / 75' not in mc, [l for l in mc.split('\n') if re.search(r'Sent|63|OUR SHEET',l)][:4])
    # the real day: the trainer names Team 1 again; Team 2 scores and sends
    to_dash(); tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    def review2(s):
        s.evaluate("document.getElementById('m-games').click()"); s.wait_for_timeout(600); s.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); s.wait_for_timeout(900)
        s.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); s.wait_for_timeout(1300); s.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); s.wait_for_timeout(1200); R.sync(); s.wait_for_timeout(400)
    review2(c); t0,seen=sheet(c,[2,2,2,2,2]); print('   real sheet, line per pass:',seen)
    ok('v696: the new sheet starts from nothing (0 of 15 scored), not from the rehearsal scores', re.search(r'\b0 of 15 scored', t0, re.I) and seen[0].startswith('OUR SHEET · VALUE · 3 OF 15 SCORED · 6 / 75'), (re.findall(r'[^\n]*of 15 scored[^\n]*', t0, re.I)[:2],seen[:1]))
    r3=send(c); d=R.store[K]; print('   send:',r3,'| total',d.get('total'),'| gone' ,d.get('gone'),'| ok',d.get('ok'))
    ok('v696: the real sheet is a live record again: 30 of 75, not marked removed', r3=='sent' and d.get('total')==30 and 'gone' not in d and d.get('ok') is None, d)
    tr.wait_for_timeout(600); R.sync(); td=main(tr); ok('v696: the trainer\'s Scores show Team 1 with that one sheet: 30.0', re.search(r'\b30\.0\b', td) and '1 from 1 team' in td.replace('\n',' '), td[td.find('TEAM REVIEWED'):td.find('TEAM REVIEWED')+300])
    to_board(); r4=row('d4') or (rsc('x','open'),row('d4'))[1]; ok('v696: with the real round running the rehearsal can no longer be put back', r4[1]=='1 sheet · the round has started' and r4[2]=='Remove them', r4)
    print('errs',[s.errs[:2] for s in R.seats]); ok('no page error', not any(s.errs for s in R.seats), [s.errs[:2] for s in R.seats]); R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)

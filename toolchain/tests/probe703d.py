"""probe703d.py (7 Dec 2026): the member fix and the PROTECTION PLANS (t_k703.py checks the notebooks; this checks the plans, apart from the full runs).
   A member's own protection plan is not replaced or removed by the team's when its page starts; it still receives a plan of the team it
   does not hold; the lead's machine holds the team's plans only. In the THREE orders of arrival of t_k703.py.
   usage: [NAV_HTML=/path/page.html] python3 probe703d.py      (on v702 the checks marked NEW fail)"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
src = open('/home/claude/tests/t_k703.py').read(); sys.argv = sys.argv[:1]; PART703 = 'none'
exec(src[src.index("src = open('/home/claude/tests/t_lead690.py')"):src.index("with sync_playwright() as p:")].replace("PART703 = sys.argv[1] if len(sys.argv) > 1 else ''", ""))
def addplan(R, pg):
    """through the page: Expressions, the first PAE of the first security domain, 'Add to plan', 'New plan'"""
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(700)
    pg.evaluate("(()=>{const b=document.querySelector('#chains [data-c]'); if(b) b.click()})()"); pg.wait_for_timeout(700)
    pg.evaluate("(()=>{const r=document.querySelector('#list .row[data-p]'); if(r) r.click()})()"); pg.wait_for_timeout(700)
    b = pg.evaluate("(()=>{const b=[...document.querySelectorAll('#detail button')].find(x=>/^Add to plan/.test(x.innerText.trim())); if(b){b.click(); return true} return false})()"); pg.wait_for_timeout(450)
    n = pg.evaluate("(()=>{const m=document.querySelector('[data-pgm=\"__new\"]'); if(m){m.click(); return true} return false})()"); pg.wait_for_timeout(1900); R.sync(800); R.sync(800); return b, n
splans = lambda R, k: [x.get('n') for x in (sdoc(R, k).get('pl') or [])]
with sync_playwright() as p:
    for order, NEWJS in ORDERS.items():
        _s.JS = JS0.replace(OLD, NEWJS); T = '[%s] ' % order
        R, tr, a, m = room(p); errs = {'lead': [], 'member': []}
        a.on('pageerror', lambda e: errs['lead'].append(str(e)[:200])); m.on('pageerror', lambda e: errs['member'].append(str(e)[:200]))
        if order == 'as the test harness delivers': print('build', tr.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"), flush=True)
        p0m, p0a = plans(m), plans(a)
        ba = addplan(R, a); pa1 = plans(a); team1 = splans(R, 'wb/T1')
        ok(T + 'the lead makes a protection plan through the page (Add to plan, New plan): it is in the team\'s document', all(ba) and len(pa1) == len(p0a) + 1 and team1 == pa1, (ba, p0a, pa1, team1))
        LEADPLAN = [x for x in pa1 if x not in p0a][0] if len(pa1) > len(p0a) else '?'
        bm = addplan(R, m); pm1 = plans(m); mine = [x for x in pm1 if x not in p0m]
        ok(T + 'the member makes a protection plan through the page: it is in its Workbench and in its own stored document, not in the team\'s', all(bm) and len(mine) == 1 and splans(R, mkey(R)) == pm1 and splans(R, 'wb/T1') == team1, (bm, p0m, pm1, splans(R, mkey(R)), splans(R, 'wb/T1')))
        ids_m = m.evaluate("(()=>{try{return (JSON.parse(localStorage.getItem('usm-prog2')||'{}').list||[]).map(x=>x.id)}catch(e){return []}})()")
        n_before = len(R.writes); reload_plain(R, m); pm2 = plans(m); ids_m2 = m.evaluate("(()=>{try{return (JSON.parse(localStorage.getItem('usm-prog2')||'{}').list||[]).map(x=>x.id)}catch(e){return []}})()")
        ids_team = [x.get('id') for x in (sdoc(R, 'wb/T1').get('pl') or [])]
        ok(T + 'NEW · THE BUG, for plans: the member reloads the page: its own plan is still there', all(i in ids_m2 for i in ids_m), (pm1, pm2))
        ok(T + 'NEW · … and it has received the plan of the team it did not hold (%d plan(s) in the team\'s document)' % len(ids_team), all(i in ids_m2 for i in ids_team) and len(ids_m2) == len(set(ids_m) | set(ids_team)), (pm2, ids_team))
        wr = [w for w in R.writes[n_before:] if w[0] == 'M' and not w[1].startswith('seat/')]
        ok(T + '… the reload wrote nothing to the shared storage from the member machine (only its seat line)', not wr, wr[:4])
        reload_plain(R, m); pm3 = m.evaluate("(()=>{try{return (JSON.parse(localStorage.getItem('usm-prog2')||'{}').list||[]).map(x=>x.id)}catch(e){return []}})()")
        ok(T + 'a second reload changes nothing: the same plans, none twice', sorted(pm3) == sorted(ids_m2) and len(pm3) == len(set(pm3)), (pm3, ids_m2))
        reload_plain(R, a); R.sync(700); pa2 = a.evaluate("(()=>{try{return (JSON.parse(localStorage.getItem('usm-prog2')||'{}').list||[]).map(x=>x.id)}catch(e){return []}})()")
        ok(T + 'the lead reloads: it holds the team\'s plans, none of the member\'s', sorted(pa2) == sorted(ids_team) and 'lead' in hudt(a), (pa2, ids_team, hudt(a)))
        ok(T + '… and the team\'s document still holds the team\'s plans only', [x.get('id') for x in (sdoc(R, 'wb/T1').get('pl') or [])] == ids_team, splans(R, 'wb/T1'))
        for k in errs: ok(T + 'no page error on the %s machine' % k, not errs[k], errs[k][:2])
        R.close()
    _s.JS = JS0
bad = [n for n, c in res if not c]
print('%d of %d passed' % (len(res) - len(bad), len(res)) + (' · FAILED: ' + ' | '.join(x[:90] for x in bad) if bad else ''))
sys.exit(1 if bad else 0)

"""probe711a.py: the colours of the arrows of the Build example (four families) and of the connectors of a PAE view, on black and on white,
   in v704 (this morning), v710 (published) and the test copy v711. What v711 must give: on black, line and head as v704, words and number
   as v710; on white, everything as v710."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
ARROWS = """(root)=>{const S=(e,p)=>getComputedStyle(e)[p]; const out=[]; document.querySelectorAll(root).forEach(s=>{const heads={}; s.querySelectorAll('marker[id^="bdm-"] path').forEach(m=>{heads[m.parentNode.id]=S(m,'fill')});
  s.querySelectorAll('.bd-e').forEach(g=>{const p=g.querySelector(':scope > path:not(.bd-eh)'), t=g.querySelector('.bd-lt:not(.bd-ev)'), u=t&&t.querySelector('.usm-k'); out.push({lab:(t&&t.textContent||'').trim(), line:p?S(p,'stroke'):'', words:t?S(t,'fill'):'', num:u?S(u,'fill'):'', n:u?u.textContent.trim():'', head:heads[((p&&p.getAttribute('marker-end'))||'').replace(/^url\\(["']?#|["']?\\)$/g,'')]||''})})}); return out}"""
PV = """()=>[...document.querySelectorAll('svg.pv .pv-e')].map(e=>[(e.getAttribute('class')||'').replace('pv-e','').trim(), getComputedStyle(e).stroke, getComputedStyle(e).strokeOpacity])"""
NAME = {'rgb(255, 192, 0)': 'gold', 'rgb(192, 0, 0)': 'red', 'rgb(0, 0, 255)': 'blue', 'rgb(255, 153, 0)': 'orange', 'rgb(255, 255, 255)': 'white'}
nm = lambda c: NAME.get(c, c)
D = {}
with sync_playwright() as p:
    for ver in ('704', '710', '711'):
        for th in ('dark', 'light'):
            _s.NAV = '/home/claude/site/index_v%s.html' % ver; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner')
            pg.evaluate("(t)=>{localStorage.setItem('usm-pae-explorer-theme',t); localStorage.setItem('usm-lang','en'); localStorage.removeItem('usm-build')}", th); R.reload(pg)
            pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
            if pg.query_selector('[data-bd-act="ex-pick"]'): pg.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); pg.wait_for_timeout(500)
            pg.select_option('#bd-ex', 'l3-data'); pg.wait_for_timeout(1700); ar = pg.evaluate(ARROWS, '#bdsvg')
            pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(1500); pv = pg.evaluate(PV)
            D[(ver, th)] = (ar, pv); fam = {}
            for a in ar:
                k = (a['n'][:1] + '.x') if a['n'] else 'no number (' + a['lab'][:18] + ')'; fam.setdefault(k, set()).add((nm(a['line']), nm(a['head']), nm(a['words']), nm(a['num']) if a['num'] else '-'))
            print('v%s %-5s Build example: %d arrows' % (ver, 'black' if th == 'dark' else 'white', len(ar)))
            for k in sorted(fam): print('      %-28s line, head, action word, number: %s' % (k, sorted(fam[k])))
            print('      PAE view connectors:', sorted(set((c, nm(s), o) for c, s, o in pv)), '| page errors', pg.errs[:1], flush=True)
            R.close()
key = lambda ar, f: [(a['lab'], *[a[x] for x in f]) for a in ar]
ok1 = key(D[('711', 'dark')][0], ('line', 'head')) == key(D[('704', 'dark')][0], ('line', 'head')); ok2 = key(D[('711', 'dark')][0], ('words', 'num')) == key(D[('710', 'dark')][0], ('words', 'num'))
ok3 = D[('711', 'dark')][1] == D[('704', 'dark')][1]; ok4 = D[('711', 'light')] == D[('710', 'light')]; ok5 = D[('710', 'light')] == D[('704', 'light')]
print('black · v711 line and head of every arrow = v704:', ok1); print('black · v711 action word and number of every arrow = v710:', ok2); print('black · v711 PAE view connectors = v704:', ok3)
print('white · v711 = v710, arrows and connectors:', ok4, '| white · v710 = v704:', ok5); print('exit', 0 if all((ok1, ok2, ok3, ok4)) else 1)

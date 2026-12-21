"""t_flow.py: Compliance overview, line diagram PAEs -> regulations (v636)."""
import sys,re; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
R=[]
def ok(n,c,i=''): R.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else str(i)[:500])
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True); pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx="pick"]','bank|3'); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('.bia-wkv [data-wk-comp]').click()"); pg.wait_for_timeout(1200)
    d=pg.evaluate("""(()=>{const s=document.querySelector('svg.cf'); if(!s) return null; const P=[...s.querySelectorAll('.cf-l')].map(p=>[p.getAttribute('data-l'),p.getAttribute('data-r'),+p.querySelector('title').textContent.split(': ').pop()]);
      return {P, L:[...s.querySelectorAll('[data-cf-l]')].map(g=>[g.getAttribute('data-cf-l'),g.textContent.trim(),g.classList.contains('hit')]), Rr:[...s.querySelectorAll('[data-cf-r]')].map(g=>[g.getAttribute('data-cf-r'),+g.querySelector('tspan').textContent,g.classList.contains('hit')]), w:s.getBoundingClientRect().width, stroke:getComputedStyle(s.querySelector('.cf-l')).stroke}})()""")
    rows=dict(pg.evaluate("[...document.querySelectorAll('.comp-ar')].map(r=>[r.getAttribute('data-comp-pick'),+r.querySelectorAll('td')[1].textContent])"))
    ok('the diagram is drawn: PAEs left, twenty regulations right, lines between', d and len(d['Rr'])==20 and len(d['L'])>=2 and len(d['P'])>=5, d and (len(d['L']),len(d['Rr']),len(d['P'])))
    print('  PAEs',len(d['L']),'lines',len(d['P']),'width',d['w'],d['stroke']); [print('   ',x) for x in d['L'][:40]]
    ok('lines are the USM red', d['stroke'] in ('rgb(192, 0, 0)',), d['stroke'])
    ok('regulation counts in the diagram equal the table', all(rows[k]==n for k,n,_ in d['Rr']), [(k,n,rows[k]) for k,n,_ in d['Rr'] if rows[k]!=n])
    ok('a regulation has lines exactly when it is touched', all((any(pp[1]==k for pp in d['P']))==(n>0)==h for k,n,h in d['Rr']), d['Rr'])
    ok('every line ends on a PAE and a regulation of the diagram; no pair twice', all(pp[0] in [l[0] for l in d['L']] and pp[1] in rows for pp in d['P']) and len({(pp[0],pp[1]) for pp in d['P']})==len(d['P']))
    ok('no regulation has more statements on one line than it has addressed', all(pp[2]<=rows[pp[1]] for pp in d['P']), [pp for pp in d['P'] if pp[2]>rows[pp[1]]])
    top=d['Rr'][0][0]; pg.hover(f'svg.cf [data-cf-r="{top}"] text'); pg.wait_for_timeout(300)
    h=pg.evaluate("(()=>{const s=document.querySelector('svg.cf'); return [s.classList.contains('hl'), [...s.querySelectorAll('.cf-l.on')].map(p=>p.getAttribute('data-r')), s.querySelectorAll('.cf-l').length]})()")
    ok('pointing at a regulation shows only its lines', h[0] and h[1] and all(x==top for x in h[1]) and len(h[1])<h[2], h)
    pg.screenshot(path='/tmp/flow_en.png', full_page=False)
    ok('the championship rule is stated under the diagram', 'For the championship: defend the regulation your project addresses most and one of your choice, both on evidenced statements.' in pg.evaluate("document.querySelector('.comp-rule').innerText"))
    pg.evaluate("document.querySelector('details.comp-all').open=false"); pg.wait_for_timeout(200); pg.evaluate("document.querySelector('[data-comp-act=\"map\"]').click()"); pg.wait_for_timeout(700); ok('folded, the overview stays folded after Map', pg.evaluate("document.querySelector('details.comp-all').open")==False); pg.evaluate("document.querySelector('details.comp-all').open=true"); pg.wait_for_timeout(300)
    pg.mouse.move(5,5); pg.wait_for_timeout(200); ok('moving away restores all lines', not pg.evaluate("document.querySelector('svg.cf').classList.contains('hl')"))
    pg.click(f'svg.cf [data-cf-r="{top}"] text'); pg.wait_for_timeout(1000); t=pg.evaluate("document.querySelector('main').innerText").replace('\n',' ')
    m=re.search(r'(\d+)\s*statements? of this regulation addressed by the project',t)
    ok('a click on a regulation in the diagram chooses and maps it', pg.evaluate("document.getElementById('comp-fw').value")==top and m and int(m.group(1))==rows[top], (top,m and m.groups()))
    ok('the diagram stays after the click', pg.evaluate("!!document.querySelector('svg.cf')"))
    pg.evaluate("document.querySelector('[data-wkx-day=\"1\"]').click()"); pg.wait_for_timeout(1000)
    ok('as of Day 1: no diagram (nothing is secured)', pg.evaluate("!document.querySelector('svg.cf')"))
    pg.evaluate("document.querySelector('[data-wkx-day=\"3\"]')?.click()"); pg.wait_for_timeout(1000); pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1800)
    t=pg.evaluate("document.querySelector('.comp-all').textContent")
    ok('Japanese: axis titles and the explanation are in Japanese', 'このプロジェクトでセキュリティが確保されたPAE' in t and '赤い線は' in t and 'チャンピオンシップでは' in t and 'For the championship' not in t and 'A red line' not in t and 'Regulations' not in t, t[:400])
    pg.evaluate("document.querySelector('svg.cf').scrollIntoView({block:'start'})"); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/flow_ja.png')
    ok('no page error', not errs, errs[:2]); b.close()
print('SUMMARY',sum(R),'of',len(R))

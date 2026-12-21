"""t_g683.py (v683): the IDs before the names in the Graph list, in the colour of their family on both backgrounds; and white as the standard background.
Needs guide/capture/c_1109.py and base.py.   Run: python3 t_g683.py"""
import sys, os, re
sys.path.insert(0, '/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv = sys.argv[:1] + ['__none__']
import c_1109 as C
from base import *
OKS = []
def ok(n, c, i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL', n, '' if c else '-> ' + str(i)[:400]); sys.stdout.flush()
ROWS = "(()=>{document.querySelectorAll('#gstart .layer-h').forEach(h=>{if(h.getAttribute('aria-expanded')==='false')h.click()}); const o={};document.querySelectorAll('#gstart .gsi').forEach(b=>{const g=b.querySelector('.gk'),l=b.querySelector('.gl'); o[b.dataset.gk]=[g?g.textContent:'',g?getComputedStyle(g).color:'',g?getComputedStyle(g).backgroundColor:'',[...l.childNodes].filter(n=>n.nodeType===3).map(n=>n.nodeValue).join('').trim(),getComputedStyle(l).color]});return o})()"
COL = dict(gold='rgb(255, 192, 0)', red='rgb(192, 0, 0)', blue='rgb(0, 0, 255)', orange='rgb(255, 153, 0)'); W = 'rgb(255, 255, 255)'; T0 = 'rgba(0, 0, 0, 0)'
with sync_playwright() as p:
    # a new visitor whose computer asks for dark still opens on white
    b = p.chromium.launch(); cx = b.new_context(color_scheme='dark', viewport=dict(width=1440, height=900)); pg = cx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + os.environ.get('NAV_HTML', '/home/claude/site/index_cap.html')); pg.wait_for_timeout(3500)
    ok('a first visit on a computer set to dark opens on the white background', pg.evaluate("[document.documentElement.dataset.theme, getComputedStyle(document.body).backgroundColor]") == ['light', 'rgb(255, 255, 255)'], pg.evaluate("[document.documentElement.dataset.theme, getComputedStyle(document.body).backgroundColor]"))
    pg.evaluate("document.getElementById('themebtn').click()"); pg.wait_for_timeout(400)
    ok('the theme button still switches to black', pg.evaluate("document.documentElement.dataset.theme") == 'dark' and pg.evaluate("localStorage.getItem('usm-pae-explorer-theme')") == 'dark')
    pg.reload(); pg.wait_for_timeout(3000)
    ok('… and the choice of black is kept on the next load', pg.evaluate("document.documentElement.dataset.theme") == 'dark')
    ok('no page error', not errs, errs[:2]); b.close()
    for th in ('dark', 'light'):
        b, pg, errs = C.fresh(p, owner=True)
        pg.evaluate("(t)=>localStorage.setItem('usm-pae-explorer-theme',t)", th); pg.reload(wait_until='commit'); pg.wait_for_timeout(3500)
        pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1300); R = pg.evaluate(ROWS)
        exp = {'T:GOV.GS': ('GOV.GS', 'blue', 'Governance, strategy & program'), 'T:INF.PD': ('INF.PD', 'gold', 'Personal & customer data'), 'TC:PE': ('TC-PE', 'red', 'Privilege misuse & escalation'), 'TC:DS': ('TC-DS', 'red', 'Denial of service'),
               'C:RG': ('01 · RG', 'blue', 'Cyber Risk Governance'), 'C:SA': ('15 · SA', 'blue', 'Situational Awareness'), 'BC:SPo': ('SPo', 'blue', 'Security policy'), 'BC:AP': ('AP', 'orange', 'Assurance program'), 'EN:SA': ('SA', 'blue', 'Security asset'), 'M:M1013': ('M1013', 'blue', 'Application Developer Guidance')}
        bad = {k: R.get(k) for k, (c, f, n) in exp.items() if not R.get(k) or R[k][0] != c or R[k][1] != COL[f] or R[k][2] != T0 or R[k][3] != n}
        ok(f'{th}: the ID stands before the name in the true colour of its family, with no box (10 kinds of row checked)', not bad, bad)
        n_code = sum(1 for k, v in R.items() if v[0]); allk = [k for k in R if re.match(r'(T|TC|C|BC|EN|M):', k)]
        ok(f'{th}: every target, security element, threat class, domain, element type and mitigation has its ID ({len(allk)} rows)', all(R[k][0] for k in allk) and n_code == len(allk), (n_code, len(allk)))
        ok(f'{th}: rows without an ID are unchanged (frameworks, tactics, levels, relationships, facets)', all(not R[k][0] for k in R if not re.match(r'(T|TC|C|BC|EN|M):', k)))
        if th == 'dark': ok('dark: the name beside a blue or red ID is white (v693: the text colour of the page, as every other name)', R['T:GOV.GS'][4] == 'rgb(237, 237, 237)' and R['TC:PE'][4] == 'rgb(237, 237, 237)', (R['T:GOV.GS'], R['TC:PE']))
        else: ok('light: the name is black (v693, ruling of 1 Dec: black text on white too); the ID keeps its colour', R['T:GOV.GS'][4] == 'rgb(17, 17, 17)' and R['TC:PE'][4] == 'rgb(17, 17, 17)' and R['T:GOV.GS'][1] == COL['blue'] and R['TC:PE'][1] == COL['red'], (R['T:GOV.GS'], R['TC:PE']))
        pg.evaluate("document.querySelector('#gstart .gsi[data-gk=\"TC:PE\"]').click()"); pg.wait_for_timeout(1500)
        ok(f'{th}: a row with an ID still opens its node (Privilege misuse & escalation)', 'Privilege misuse & escalation' in pg.inner_text('#detail')[:400], pg.inner_text('#detail')[:200])
        cur = pg.evaluate("(()=>{const b=document.querySelector('#gstart .gsi.cur'); const g=b&&b.querySelector('.gk'); return b?[getComputedStyle(g).color,getComputedStyle(b).color]:null})()")
        ok(f'{th}: on the selected row the ID takes the row\'s own ink', cur and cur[0] == cur[1], cur)
        ok(f'{th}: no page error', not errs, errs[:2]); b.close()
    b, pg, errs = C.fresh(p, owner=True); pg.evaluate("localStorage.setItem('usm-lang','ja')"); C.reload(pg); pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1500); pg.evaluate(ROWS); pg.wait_for_timeout(2500); R = pg.evaluate(ROWS.replace("document.querySelectorAll('#gstart .layer-h').forEach(h=>{if(h.getAttribute('aria-expanded')==='false')h.click()});", ''))   # open the sections, let the translator run, then read without touching the list
    ok('Japanese: the ID is unchanged and the name is translated', R['T:GOV.GS'][0] == 'GOV.GS' and R['T:GOV.GS'][3] == 'ガバナンス・戦略・プログラム' and R['C:RG'][0] == '01 · RG' and R['C:RG'][3] == 'サイバーリスクガバナンス' and R['TC:PE'][3] == '権限の誤用とエスカレーション', (R['T:GOV.GS'], R['C:RG'], R['TC:PE']))
    b.close()
print(f' {sum(OKS)}/{len(OKS)}'); sys.exit(0 if all(OKS) else 1)

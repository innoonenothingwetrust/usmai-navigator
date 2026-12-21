"""explore701d.py OUTDIR: the Day 4 feedback of a team after the lock, the showdown on the trainer's Scores view, the Judge board of a game and a team opened from it,
   and a team that follows another team's presentation with its sheet: plain pictures and the class names, to write the Manual picture script."""
import sys, os, json, time, random; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; sys.argv = sys.argv[:1]; os.makedirs(OUT, exist_ok=True)
from win_lib import *
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(700)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(250)
def click_text(pg, sel, rx): r = pg.evaluate("([s,rx])=>{const e=[...document.querySelectorAll(s)].find(e=>new RegExp(rx).test(e.textContent.trim())); if(e){e.click(); return true} return false}", [sel, rx]); pg.wait_for_timeout(500); return r
SK = "(sel)=>{const e=document.querySelector(sel); if(!e) return 'NONE '+sel; const w=(n,d)=>{if(d>4) return ''; let s='  '.repeat(d)+n.tagName.toLowerCase()+(n.id?'#'+n.id:'')+(n.className&&typeof n.className==='string'?'.'+n.className.trim().split(/\\s+/).join('.'):'')+[...n.attributes].filter(a=>/^data-/.test(a.name)).map(a=>'['+a.name+(a.value?'='+a.value.slice(0,20):'')+']').join('')+' «'+(n.childElementCount?'':n.textContent.trim().slice(0,40))+'»\\n'; [...n.children].slice(0,7).forEach(c=>s+=w(c,d+1)); return s}; return w(e,0)}"
def sheet(fr, to, sc_, why=None, finding='Their operator also controls an asset.'):
    i = 'D4-P__%s__%s' % (fr, to); return ('reviews/' + i, {'id': i, 'game': 'D4-P', 'from': fr, 'to': to, 'by': 'lead', 'scores': sc_, 'total': sum(sc_), 'max': 75, 'finding': finding, 'why': why or ['Every element of the process is on the canvas.', 'Two threats are missing.', 'The detection is named.', '', 'A decision on every line.'], 't': '2026-12-17T04:00:00Z', 'ok': None})
BANK = json.load(open('/home/claude/tests/snap_bank3.json')); EXB = json.load(open('/home/claude/tests/snap_build_example.json'))
clean = lambda m: {k: m[k] for k in ('nodes', 'edges', 'seq', 'title', 'frozen', 'vb') if k in m}
with sync_playwright() as p:
    R = Room(p); tr = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=1000); S_ = {}
    for nm, uid, team, who in (('A', 'u_t1', 'T1', 'Ben'), ('B', 'u_t2', 'T2', 'Chen'), ('C', 'u_t3', 'T3', 'Emi')):
        pg = R.seat(nm, uid=uid, who=who); pop(pg); pg.select_option('#wb-team', team); pg.wait_for_timeout(800); R.sync(); R.sync(); unpop(pg); S_[nm] = pg
    a, b, c = S_['A'], S_['B'], S_['C']
    # T1's project = the bank example with its BIA; T1's game canvas = an end-to-end PAE, frozen; T2: the same without assurance; T3: two icons
    a.evaluate("([w,m,g])=>{localStorage.setItem('usm-work',JSON.stringify(w)); localStorage.setItem('usm-work-meta',JSON.stringify(m)); localStorage.setItem('usm-build',JSON.stringify(g))}", [clean(BANK['work']), BANK['meta'], clean(EXB)]); R.reload(a)
    a.evaluate("document.getElementById('m-work').click()"); a.wait_for_timeout(700); a.evaluate("document.querySelector('[data-wb-act=\"project\"]')?.click()"); a.wait_for_timeout(1800); R.sync(1200); R.sync()
    print('store work/T1:', 'work/T1' in R.store, list((R.store.get('work/T1') or {}).keys())[:14], 'notes' in (R.store.get('work/T1') or {}))
    g2 = clean(EXB); g2['nodes'] = g2['nodes'][:3]; ids = {n['id'] for n in g2['nodes']}; g2['edges'] = [e for e in g2['edges'] if e['f'] in ids and e['t'] in ids]
    b.evaluate("(g)=>localStorage.setItem('usm-build',JSON.stringify(g))", g2); R.reload(b)
    for pg in (a, b, c): pg.evaluate("location.hash='#game-E8'"); pg.wait_for_timeout(1200); pg.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); pg.wait_for_timeout(1300); R.sync()
    print('freeze A:', click_text(a, 'button', r'^Freeze our model')); R.sync(1200); R.sync()
    # the Judge board of the game, on the trainer's page
    tr.evaluate("location.hash='#game-E8'"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"board\"]').click()"); tr.wait_for_timeout(1200); R.sync(); tr.wait_for_timeout(600)
    tr.screenshot(path=OUT + '/J1_judge_board.png'); print('cards:', tr.evaluate("[...document.querySelectorAll('[data-bd-team]')].map(e=>e.dataset.bdTeam+':'+e.innerText.replace(/\\s+/g,' ').slice(0,70))"))
    print(tr.evaluate(SK, '[data-bd-team="T1"]'))
    tr.evaluate("document.querySelector('[data-bd-team=\"T1\"]').click()"); tr.wait_for_timeout(1000); tr.screenshot(path=OUT + '/J2_team_view.png')
    # Day 4: the trainer draws the order and names T1; T2 follows T1's presentation
    tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1000)
    tr.evaluate("document.querySelector('[data-bd-rv=\"draw\"]').click()"); tr.wait_for_timeout(700); tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    b.evaluate("location.hash='#game-D4-P'"); b.wait_for_timeout(1500); b.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); b.wait_for_timeout(1300); b.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); b.wait_for_timeout(1200); R.sync(); b.wait_for_timeout(400)
    b.screenshot(path=OUT + '/R0_review_before.png')
    b.evaluate("document.querySelector('[data-bd-team=\"T1\"]').click()"); b.wait_for_timeout(1200); b.evaluate("document.querySelector('[data-rv-present]').click()"); b.wait_for_timeout(1800)
    print('rvs:', b.evaluate("document.querySelectorAll('.rvs').length"), '| can score:', b.evaluate("!!document.querySelector('.rvs [data-i]') && !document.querySelector('.rvs [data-i]').disabled"))
    sc_ = [4, 4, 3, 4, 3, 4, 5, 4, 4, 3, 4, 4, 4, 4, 3]
    for k in range(5):
        if k: b.evaluate("(k)=>document.querySelector('.bia-ppass [data-bia-pass=\"'+k+'\"]')?.click()", k); b.wait_for_timeout(400)
        for j in range(3): b.evaluate("([i,v])=>document.querySelector('.rvs [data-i=\"'+i+'\"][data-v=\"'+v+'\"]')?.click()", [k * 3 + j, sc_[k * 3 + j]]); b.wait_for_timeout(150)
    b.evaluate("document.querySelector('.bia-ppass [data-bia-pass=\"2\"]')?.click()"); b.wait_for_timeout(600); b.screenshot(path=OUT + '/R1_following_sheet.png', full_page=True)
    print('sheet text:', b.evaluate("(document.querySelector('.rvs')||{innerText:''}).innerText.replace(/\\s+/g,' ').slice(0,260)"))
    print(b.evaluate(SK, '.rvs'))
    # the feedback after the lock (T1 reads), and the showdown (two teams equal first)
    docs = {}
    for fr, tot in (('T2', 4), ('T3', 3), ('T4', 4), ('T5', 5), ('T6', 3), ('T7', 4), ('T8', 4)): x, y = sheet(fr, 'T1', [tot] * 15); docs[x] = y
    for fr in ('T1', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8'): x, y = sheet(fr, 'T2', [4, 4, 3, 4, 4, 4, 4, 4, 4, 4, 3, 4, 4, 4, 4][:15]); docs[x] = y
    tot1 = sum(sum([t] * 15) for t in (4, 3, 4, 5, 3, 4, 4)) / 7; print('T1 avg', tot1, 'T2 avg', sum([4, 4, 3, 4, 4, 4, 4, 4, 4, 4, 3, 4, 4, 4, 4]))
    docs['wb/_round'] = {'id': '_round', 'game': 'D4-P', 'perf': [], 'order': ['T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8'], 'done': ['T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8'], 'locked': True, 'clock': None}
    put(R, tr, docs); R.sync(); a.evaluate("location.hash='#game-D4-P'"); a.wait_for_timeout(1500); a.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); a.wait_for_timeout(1300); a.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); a.wait_for_timeout(1500)
    a.screenshot(path=OUT + '/F1_feedback.png', full_page=True); print('feedback:', a.evaluate("document.getElementById('detail').innerText.replace(/\\s+/g,' ').slice(0,500)"))
    print(a.evaluate("(()=>{const e=[...document.querySelectorAll('#detail *')].find(e=>/sheets?\\b/.test(e.textContent)&&/average|out of 75/.test(e.textContent)&&e.children.length<12&&e.children.length>1); return e?e.tagName+'.'+e.className+' parent '+e.parentElement.className:'none'})()"))
    tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(900); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]')?.click()"); tr.wait_for_timeout(1200)
    tr.screenshot(path=OUT + '/S1_tie.png'); print('tie text:', tr.evaluate("document.getElementById('detail').innerText.replace(/\\s+/g,' ')").split('ORDER')[0][-400:])
    print('showdown start:', click_text(tr, 'button', r'^Start the showdown')); R.sync(); tr.wait_for_timeout(800); tr.screenshot(path=OUT + '/S2_showdown.png')
    print(tr.evaluate("(()=>{const e=[...document.querySelectorAll('#detail *')].find(e=>/^Showdown/i.test(e.textContent.trim())&&e.children.length>1); return e?e.tagName+'.'+e.className+' :: '+e.innerText.replace(/\\s+/g,' ').slice(0,300):'none'})()"))
    print('errors', [e for s_ in R.seats for e in s_.errs][:3]); R.close()

"""t_k712.py (v712, Jacques 7 Dec 2026 19:14 to 19:23: the five impact categories of the BIA are scored once, on the Value Process;
   a category left at "–" is not part of the BIA; a threat line has its likelihood only).
   A  step A2 on the screen: one row of impact under each open Value Process, five choices; a threat line has one choice (IL)
   B  the figures of the three example projects are those of v711 (step B, as text, finished and as of Day 2)
   C  the calculation, by choosing: the average of the categories scored, a category left out, all left out
   D  what is stored: the Value Process holds its five values; its lines mirror them; the other lines are not touched
   E  a BIA made before v712 whose lines differ: the Value Process shows the rounded average; nothing is written on opening; one choice makes it its own
   F  the way back: what v712 stored, read by the page of v711, gives the same figures
   G  Japanese: the new texts of A2
   H  "Copy as text", the presentation (pass "Threat"), "Clear the scores" & "Bring back our BIA"
   usage: [NAV_HTML=/home/claude/site/index_v712.html] python3 t_k712.py      (on v711 the checks of A, C, D, E, G fail: that is the control)"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
_argv = sys.argv; src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")]); sys.argv = _argv
import seats as _s
from playwright.sync_api import sync_playwright
NEW = os.environ.get('NAV_HTML', '/home/claude/site/index_v712.html'); OLD = '/home/claude/site/index_v711.html'
res = []
def ok(name, cond, info=''):
    res.append(bool(cond)); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:1100]), flush=True)
ROWS = """()=>{const T=document.querySelector('#detail table.bia-t'); if(!T) return null;
  return {head:[...T.querySelectorAll('thead th')].map(t=>t.innerText.trim()), rows:[...T.querySelectorAll('tbody tr')].map(tr=>({cls:tr.className, id:(tr.querySelector('.bia-tid')||{}).innerText||'',
    txt:[...tr.children].map(td=>td.querySelector('select')?'':(td.innerText||'').replace(/\\s+/g,' ').trim()), title:[...tr.children].map(td=>td.getAttribute('title')||''), span:[...tr.children].map(td=>td.colSpan),
    sel:[...tr.querySelectorAll('select')].map(s=>({k:s.dataset.biaK, p:s.dataset.biaP||'', pt:s.dataset.biaPt||'', v:s.value, opts:[...s.options].map(o=>o.value).join(',')}))}))}}"""
BTXT = """()=>[...document.querySelectorAll('#detail .bia-subl li, #detail table.bia-t tbody tr')].map(e=>(e.innerText||'').replace(/\\s+/g,' ').trim()).filter(Boolean).concat([...document.querySelectorAll('#bia-side .bia-cnt')].map(e=>(e.innerText||'').replace(/\\s+/g,' ').trim()))"""
META = "()=>JSON.parse(localStorage.getItem('usm-work-meta')||'null')"
CATS = 'ofgrl'
def step(pg, k): pg.evaluate("k=>{const e=document.querySelector('[data-bia-step=\"'+k+'\"]'); if(e) e.click()}", k); pg.wait_for_timeout(650)
def bia(pg): pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(1100)
def example(pg, ex):
    work(pg); pg.wait_for_timeout(400)
    if not pg.query_selector('[data-wkx="pick"]'): work(pg)
    pg.select_option('[data-wkx="pick"]', ex + '|3'); pg.wait_for_timeout(2200)
def seat(p, page, lang='en'):
    _s.NAV = page; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    pg.evaluate("l=>{localStorage.setItem('usm-pae-explorer-theme','dark'); localStorage.setItem('usm-lang',l)}", lang); R.reload(pg); return R, pg
def ours(R, pg, model, meta):
    """the model and the notes given become "our project" of this machine"""
    pg.evaluate("([m,n])=>{localStorage.setItem('usm-work',m); localStorage.setItem('usm-work-meta',n); ['usm-work-ex','usm-work-ex-ctx','usm-work-own','usm-work-meta-own'].forEach(k=>localStorage.removeItem(k))}", [model, meta])
    R.reload(pg); work(pg); pg.wait_for_timeout(500)
    if not pg.query_selector('#bdsvg'): work(pg)
    bia(pg)
def focus(pg, tid):
    """open the Value Process T<n> in the step in hand"""
    pg.evaluate("t=>{const tr=[...document.querySelectorAll('#detail table.bia-t tbody tr')].find(r=>((r.querySelector('.bia-tid')||{}).innerText||'').trim()===t); const b=tr&&tr.querySelector('[data-bia-act=\"focus\"]'); if(b) b.click()}", tid); pg.wait_for_timeout(700)
def choose(pg, sel, v): pg.select_option(sel, v); pg.wait_for_timeout(750)
def proc_row(D, tid): return next((r for r in D['rows'] if r['id'].strip() == tid), None)
def after(D, tid):
    """the rows that follow the row of T<n>, up to the next process row of the same or a higher level"""
    i = next(k for k, r in enumerate(D['rows']) if r['id'].strip() == tid); out = []
    for r in D['rows'][i + 1:]:
        if r['id'].strip() and not r['id'].strip().startswith(tid + '.'): break
        out.append(r)
    return out
with sync_playwright() as p:
    # ------------------------------------------------------------------ A  the screen of A2, on the bank example
    R, pg = seat(p, NEW); VER = pg.evaluate("document.getElementById('usm-ver').textContent").strip(); print('page', VER, NEW)
    example(pg, 'bank'); bia(pg); step(pg, 'a2'); D = pg.evaluate(ROWS)
    BANK_MODEL = pg.evaluate("localStorage.getItem('usm-work')"); BANK_META = pg.evaluate("localStorage.getItem('usm-work-meta')")
    ok('A0 the header of A2 has its ten columns, as before', D and [h.lower() for h in D['head']] == ['id', 'target · threat on its element', 'il', 'operational', 'financial', 'geographic', 'reputational', 'legal & regulatory', 'ii', 'ir'], D and D['head'])
    openp = [r for r in D['rows'] if r['id'].strip() and 'bia-dimrow' not in r['cls']]; imp = [r for r in D['rows'] if 'bia-imp' in r['cls']]
    t3 = openp[0]['id'].strip() if openp else ''
    ok('A1 one Value Process is open (the one in focus), and it has one row of impact, right under its row', len(openp) == 1 and len(imp) == 1 and after(D, t3)[:1] == imp, (len(openp), len(imp)))
    ok('A2 that row reads "Impact of this Value Process on the business" and has five choices, one per category, on the Value Process', len(imp) == 1 and imp[0]['txt'][1] == 'Impact of this Value Process on the business' and [s['k'] for s in imp[0]['sel']] == list(CATS) and all(s['p'] and not s['pt'] for s in imp[0]['sel']), imp[:1])
    ok('A3 each choice offers –, 5, 4, 3, 2, 1', len(imp) == 1 and all(s['opts'] == ',5,4,3,2,1' for s in imp[0]['sel']), imp[:1])
    lines = [r for r in D['rows'] if any(s['pt'] for s in r['sel'])]
    ok('A4 a threat line has one choice, its likelihood; no category is asked on a line', len(lines) >= 1 and all([s['k'] for s in r['sel']] == ['il'] for r in lines), [[s['k'] for s in r['sel']] for r in lines])
    ok('A5 the line shows the II of its Value Process (the cell says so) and its IR = IL × II', all(r['title'][-2] == 'The impact of its Value Process' and r['txt'][-2] == proc_row(D, t3)['txt'][-2] and r['txt'][-1].split()[0] == str(int(r['sel'][0]['v']) * int(r['txt'][-2])) for r in lines), [(r['txt'][-2:], r['title'][-2]) for r in lines])
    ok('A6 the row of the Value Process shows its II, with the average in its title', proc_row(D, t3)['txt'][-2] == '3' and proc_row(D, t3)['title'][-2] == 'average 3.0' and [s['v'] for s in imp[0]['sel']] == ['4', '3', '2', '3', '3'], (proc_row(D, t3), imp[:1]))
    focus(pg, 'T1'); D1 = pg.evaluate(ROWS); a1 = after(D1, 'T1'); sub = [r for r in a1 if r['id'].strip().startswith('T1.')]; l1 = [r for r in a1 if any(s['pt'] for s in r['sel'])]
    ok('A7 a Value Process with sub-processes (T1, two sub-processes, three lines of which one is counted in both): one row of impact, under T1; none under its sub-processes; its lines take the II of T1', len([r for r in a1 if 'bia-imp' in r['cls']]) == 1 and 'bia-imp' in a1[0]['cls'] and len(sub) == 2 and len(l1) == 3 and all(r['txt'][-2] == proc_row(D1, 'T1')['txt'][-2] == '4' for r in l1) and all(r['txt'][-2] == '–' for r in sub), [(r['cls'], r['id'], r['txt'][-2:]) for r in a1])
    ok('A8 no page error', not pg.errs, pg.errs[:3])
    # ------------------------------------------------------------------ B  the figures of the examples: v712 against v711
    def figures(page):
        Rf, f = seat(p, page); out = {}
        for ex in ('bank', 'hospital', 'plant'):
            example(f, ex); bia(f); step(f, 'b'); out[ex + ' finished'] = f.evaluate(BTXT)
            work(f); f.wait_for_timeout(400)
            f.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(b=>b.getBoundingClientRect().width>0&&(b.textContent||'').trim()==='as of Day 2'); if(b) b.click()}"); f.wait_for_timeout(1500)
            bia(f); step(f, 'b'); out[ex + ' day 2'] = f.evaluate(BTXT)
        e = f.errs[:3]; Rf.close(); return out, e
    Fn, en = figures(NEW); Fo, eo = figures(OLD)
    for k in Fo: ok('B  %s: step B reads the same as on v711 (%d pieces)' % (k, len(Fo[k])), len(Fo[k]) > 5 and Fn[k] == Fo[k], [(a, b) for a, b in zip(Fo[k], Fn[k]) if a != b][:2])
    ok('B  the finished and the Day 2 view are not the same thing (the Day 2 view was really opened)', Fo['bank finished'] != Fo['bank day 2'])
    ok('B  no page error', not en and not eo, (en, eo))
    # ------------------------------------------------------------------ C, D  our project (the bank model): choosing, and what is stored
    ours(R, pg, BANK_MODEL, BANK_META); step(pg, 'a2')
    ok('C0 the bank model is now "our project" (no "Back to our project"), and A2 opens on the same Value Process', not pg.query_selector('[data-wkx="leave"]') and proc_row(pg.evaluate(ROWS), t3) is not None)
    S0 = pg.evaluate(META)['notes']['bia']
    def read(): D = pg.evaluate(ROWS); r = proc_row(D, t3); return r['txt'][-2], r['txt'][-1].split()[0], [x['txt'][-2:] for x in after(D, t3) if any(s['pt'] for s in x['sel'])], r['title'][-2]
    I = 'tr.bia-imp select[data-bia-k="%s"]'
    ok('C1 opening A2 writes nothing', pg.evaluate(META)['notes']['bia'] == S0)
    choose(pg, I % 'o', '5'); ok('C2 Operational 5: (5+3+2+3+3)/5 = 3.2, II stays 3, IR 15', read()[:2] == ('3', '15') and read()[3] == 'average 3.2', read())
    choose(pg, I % 'f', '5'); ok('C3 Financial 5: 3.6, II 4; the line (IL 5) and the process read 20', read()[:2] == ('4', '20') and read()[2][0][0] == '4' and read()[2][0][1].split()[0] == '20', read())
    choose(pg, I % 'g', ''); ok('C4 Geographic left at –: it is out of the average, (5+5+3+3)/4 = 4.0, II 4', read()[:2] == ('4', '20') and read()[3] == 'average 4.0', read())
    choose(pg, I % 'r', ''); choose(pg, I % 'l', ''); ok('C5 two more left at –: (5+5)/2 = 5, II 5, IR 25', read()[:2] == ('5', '25'), read())
    B1 = json.loads(pg.evaluate(META)['notes']['bia']); rid = pg.evaluate("document.querySelector('tr.bia-imp select').dataset.biaP"); B0 = json.loads(S0)
    under = [k for k, v in B1['pt'].items() if {c: v.get(c) for c in CATS if v.get(c)} == {'o': 5, 'f': 5}]
    ok('D1 stored: the Value Process holds its values (o 5, f 5, the three others empty)', {c: B1['proc'][rid].get(c) for c in CATS if B1['proc'][rid].get(c)} == {'o': 5, 'f': 5}, B1['proc'].get(rid))
    ok('D2 stored: its line mirrors them (the way back to v711), and keeps its own likelihood', len(under) == 1 and B1['pt'][under[0]]['il'] == B0['pt'][under[0]]['il'], under)
    ok('D3 stored: the lines of the other Value Processes are not touched, and no other process got a category', all(B1['pt'][k] == B0['pt'][k] for k in B0['pt'] if k not in under) and [k for k, v in B1['proc'].items() if any(v.get(c) for c in CATS)] == [rid])
    ok('D4 stored: the document has the same parts as before (v, proc, pt, el, ord)', set(B1) <= {'v', 'proc', 'pt', 'el', 'ord'} and set(B0) <= set(B1) | {'ord'}, sorted(B1))
    choose(pg, I % 'o', ''); choose(pg, I % 'f', ''); r = read()
    ok('C6 all five left at –: no II, no IR, on the line and on the process', r[0] == '–' and r[1] == '–' and r[2][0] == ['–', '–'], r)
    R.reload(pg); work(pg); pg.wait_for_timeout(500); bia(pg); step(pg, 'a2'); r = read()
    ok('C7 after a reload they are still empty: what the lines held before does not come back', r[0] == '–' and [s['v'] for s in [x for x in pg.evaluate(ROWS)['rows'] if 'bia-imp' in x['cls']][0]['sel']] == [''] * 5, r)
    choose(pg, I % 'o', '4'); ok('C8 one category scored is enough: II 4, IR 20', read()[:2] == ('4', '20'), read())
    # ------------------------------------------------------------------ H  clear and bring back, copy as text, the presentation
    pg.evaluate("()=>{try{Object.defineProperty(navigator,'clipboard',{value:{writeText:(t)=>{window.__clip=t; return Promise.resolve()}},configurable:true})}catch(e){window.__cliperr=String(e)}}")
    pg.evaluate("()=>{const b=[...document.querySelectorAll('#detail button')].find(b=>(b.textContent||'').trim()==='Copy as text'); if(b) b.click()}"); pg.wait_for_timeout(500); clip = pg.evaluate("window.__clip||''")
    tl = [l for l in clip.split('\n') if 'impact II' in l or re.search(r'IL \d × II \d', l)]
    ok('H1 "Copy as text": the impact is on the line of the Value Process ("impact II 4 (O4)"), a threat line reads "IL n × II n = inherent risk n" with no categories', any(l.strip() == 'impact II 4 (O4)' for l in tl) and any(re.fullmatch(r'\s*IL 5 × II 4 = inherent risk 20', l) for l in tl) and not any(re.search(r'\(O\d F\d', l) and 'IL' in l for l in tl), (tl[:6], pg.evaluate("window.__cliperr||''")))
    step(pg, 'p'); pg.evaluate("document.querySelector('[data-bia-act=\"pass\"][data-bia-pass=\"1\"]')?.click()"); pg.wait_for_timeout(700)
    pt = pg.evaluate("()=>[...document.querySelectorAll('#detail table.bia-pt')].map(T=>[...T.querySelectorAll('tbody tr')].map(tr=>[...tr.children].map(td=>(td.innerText||'').replace(/\\s+/g,' ').trim())))")
    ok('H2 the presentation, pass "Threat": each line shows IL, the II of its Value Process and IR', len(pt) >= 1 and len(pt[0]) >= 1 and all(re.match(r'\d', r[-3]) and r[-2] == '4' and r[-1].split()[0] == str(int(r[-3][0]) * 4) for r in pt[0]), pt[:1])
    step(pg, 'a2'); pg.evaluate("document.querySelector('[data-bia-act=\"clear\"]')?.click()"); pg.wait_for_timeout(900); Bc = pg.evaluate(META)['notes'].get('bia') or ''
    ok('H3 "Clear the scores" empties the BIA', Bc == '' or (json.loads(Bc)['pt'] == {} and not any(v for v in json.loads(Bc)['proc'].values())), Bc[:200])
    pg.evaluate("document.querySelector('[data-bia-act=\"undo\"]')?.click()"); pg.wait_for_timeout(900); step(pg, 'a2'); focus(pg, t3); r = read()
    ok('H4 "Bring back our BIA" brings the scores back, the impact of the Value Process with them', r[:2] == ('4', '20'), r)
    ok('H5 no page error', not pg.errs, pg.errs[:3])
    # ------------------------------------------------------------------ E  a BIA made before v712, with lines that differ
    Bo = json.loads(json.loads(BANK_META)['notes']['bia']); ks = ['24>4', '25>18']
    ok('E0 the two lines of T1 hold 4 5 3 4 4 each in the example', all([Bo['pt'][k][c] for c in CATS] == [4, 5, 3, 4, 4] for k in ks), [Bo['pt'].get(k) for k in ks])
    for c in CATS: Bo['pt'][ks[0]][c] = 5
    Bo['pt'][ks[0]]['il'] = 2; M2 = json.loads(BANK_META); M2['notes']['bia'] = json.dumps(Bo, ensure_ascii=False, separators=(',', ':')); M2s = json.dumps(M2, ensure_ascii=False)
    ours(R, pg, BANK_MODEL, M2s); step(pg, 'a2'); focus(pg, 'T1'); D = pg.evaluate(ROWS); a = after(D, 'T1'); im = a[0]; ln = [r for r in a if any(s['pt'] for s in r['sel'])]
    ok('E1 the Value Process shows, per category, the rounded average of its lines: (5,4)→5 (5,5)→5 (5,3)→4 (5,4)→5 (5,4)→5; II = 4.8 → 5', [s['v'] for s in im['sel']] == ['5', '5', '4', '5', '5'] and proc_row(D, 'T1')['txt'][-2] == '5' and proc_row(D, 'T1')['title'][-2] == 'average 4.8', (im['sel'], proc_row(D, 'T1')))
    subs = [proc_row(D, t)['txt'][-1].split()[0] for t in ('T1.1', 'T1.2')]
    ok('E2 its lines: IL 2 and IL 4 (the second counted in both sub-processes), II 5 for each, IR 10, 20, 20; T1.1 reads 20, T1.2 (10 & 20) 15, T1 the average of the two, 17.5 → 18', sorted(r['txt'][-1].split()[0] for r in ln) == ['10', '20', '20'] and all(r['txt'][-2] == '5' for r in ln) and sorted(subs) == ['15', '20'] and proc_row(D, 'T1')['txt'][-1].split()[0] == '18', ([(r['txt'][-2:]) for r in ln], subs, proc_row(D, 'T1')['txt'][-2:]))
    step(pg, 'b'); step(pg, 'a3'); step(pg, 'a2')
    ok('E3 opening and moving between the steps wrote nothing: the stored BIA is the one given, character for character', pg.evaluate(META)['notes']['bia'] == M2['notes']['bia'])
    focus(pg, 'T1'); rid1 = pg.evaluate("document.querySelector('tr.bia-imp select').dataset.biaP"); choose(pg, I % 'g', '3'); B2 = json.loads(pg.evaluate(META)['notes']['bia'])
    ok('E4 one choice (Geographic 3): the five values become those of the Value Process (5 5 3 5 5), and its two lines mirror them', [B2['proc'][rid1].get(c) for c in CATS] == [5, 5, 3, 5, 5] and all([B2['pt'][k].get(c) for c in CATS] == [5, 5, 3, 5, 5] for k in ks) and [B2['pt'][k]['il'] for k in ks] == [2, 4], (B2['proc'].get(rid1), [B2['pt'][k] for k in ks]))
    step(pg, 'b'); NEWB = pg.evaluate(BTXT); NEWMETA = pg.evaluate("localStorage.getItem('usm-work-meta')")
    ok('E5 no page error', not pg.errs, pg.errs[:3]); R.close()
    # ------------------------------------------------------------------ F  the way back: the page of v711 reads what v712 stored
    Ro, po = seat(p, OLD); ours(Ro, po, BANK_MODEL, NEWMETA); step(po, 'b'); OLDB = po.evaluate(BTXT)
    ok('F1 the page of v711, given what v712 stored (T1 scored on v712 with five categories), reads step B the same: %d pieces' % len(NEWB), len(NEWB) > 5 and OLDB == NEWB, [(a, b) for a, b in zip(NEWB, OLDB) if a != b][:2])
    step(po, 'a2'); focus(po, 'T1'); Do = po.evaluate(ROWS); lo = [r for r in after(Do, 'T1') if any(s['pt'] for s in r['sel'])]
    ok('F2 on v711 the lines of T1 show the five values of the Value Process (5 5 3 5 5)', len(lo) == 3 and all([s['v'] for s in r['sel']][1:] == ['5', '5', '3', '5', '5'] for r in lo), [[s['v'] for s in r['sel']] for r in lo])
    ok('F3 no page error on v711', not po.errs, po.errs[:3]); Ro.close()
    # ------------------------------------------------------------------ G  Japanese
    sys.path.insert(0, '/home/claude/nav'); import dict_tool; J, P = dict_tool.load(NEW.replace('/site/index_v', '/proj/v') if '/site/index_v' in NEW else NEW)
    EN = ['A2 scores the inherent risk, before any protection: the impact of each Value Process, in the categories that apply, and the likelihood of each threat on the canvas. The tool multiplies, and averages up into the process.',
          'Impact of this Value Process on the business', 'The impact is scored once, on the Value Process: II is the average of its categories, rounded to a whole score. A category left at – is not part of the BIA. High risk: 13 or more. A threat on an asset shared by two processes is one line, counted in both.',
          'Inherent means with no protection. The impact is scored once, on the Value Process; every threat attached in the project is one line, scored for its likelihood.',
          'Score the impact (II) on the Value Process: what the business loses if this process fails.', 'Use the categories that apply: a category left at – is not part of the BIA.',
          'The tool multiplies each likelihood by the impact of its Value Process, then averages the lines up into the process.']
    Rj, pj = seat(p, NEW, 'ja'); example(pj, 'bank'); bia(pj); step(pj, 'a2'); pj.wait_for_timeout(600)
    vis = pj.evaluate("()=>{const out=[]; const w=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; while((n=w.nextNode())){const t=n.nodeValue.replace(/\\s+/g,' ').trim(); if(!t) continue; const e=n.parentElement; if(!e||e.closest('script,style,template')) continue; const b=e.getBoundingClientRect(); if(b.width>0&&b.height>0) out.push(t)} return out}")
    alltxt = pj.evaluate("()=>document.getElementById('detail').innerText+'\\n'+document.getElementById('bia-side').innerText").replace('\u00a0', ' ')
    ok('G1 the seven new texts of A2 are in the dictionary', all(k in J for k in EN) and 'The impact of its Value Process' in J, [k[:40] for k in EN if k not in J])
    ok('G2 on the Japanese screen each of them is shown in Japanese', all(J.get(k, '§') in vis or re.sub(r'\s+', '', J.get(k, '§')) in re.sub(r'\s+', '', alltxt) for k in EN), [k[:50] for k in EN if not (J.get(k, '§') in vis or re.sub(r'\s+', '', J.get(k, '§')) in re.sub(r'\s+', '', alltxt))])
    ok('G3 and none of them is left in English', not any(k in vis for k in EN), [k[:50] for k in EN if k in vis])
    tj = pj.evaluate("()=>[...document.querySelectorAll('#detail table.bia-t tbody tr')].filter(tr=>tr.querySelector('select[data-bia-pt]')).map(tr=>tr.children[tr.children.length-2].getAttribute('title'))")
    ok('G4 the title of the II of a line is in Japanese', len(tj) >= 1 and all(t == J['The impact of its Value Process'] for t in tj), tj[:2])
    ok('G5 no page error', not pj.errs, pj.errs[:3]); Rj.close()
print('%d checks, %d failed' % (len(res), res.count(False)))

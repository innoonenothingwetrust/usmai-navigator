"""t_k706.py (v706, Jacques 7 Dec 2026 10:57, on the black background: "What about making the number and the action control enable all those
   things to be white? Even the arrows between gold things could be white. And that could go across all phases ... Stick with the icons
   exactly where they are. Arrows are white across the board. Actions are white across the board.")
   On the black background every arrow drawn between USM icons is white: its line, its head, its number and its action. The icons keep
   their colours. The white background is unchanged.
   A. black: Build (an example with the four families), the project (the bank example through Day 3), a selected arrow, Japanese;
   B. black: another drawing made with the canvas's code: the picture of a team's model;
   C. the icons, and everything on the white background, are painted exactly as in v705 (compared with the v705 page, shape by shape);
   D. no theme chosen in the page: the page is white whatever the system says, and unchanged;
   E. what is not an arrow keeps its colour on black: the numbers and codes of the lists at the right, the codes under the icons.
   usage: [NAV_HTML=/path/page.html] python3 t_k706.py      (on v705 the checks marked NEW fail)"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
res = []
def ok(name, cond, info=''):
    res.append(bool(cond)); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:900]), flush=True)
W = 'rgb(255, 255, 255)'; FAM = {'1': 'rgb(255, 192, 0)', '2': 'rgb(192, 0, 0)', '3': 'rgb(0, 0, 255)', '4': 'rgb(255, 153, 0)'}
ARR = """(sel)=>{const S=(e,p)=>getComputedStyle(e)[p]; const out=[]; document.querySelectorAll(sel||'svg').forEach(s=>{ if(!s.querySelector('.bd-e')) return; const heads={}; s.querySelectorAll('marker[id^="bdm-"] path').forEach(m=>{heads[m.parentNode.id]=S(m,'fill')});
    s.querySelectorAll('.bd-e').forEach(g=>{const p=g.querySelector(':scope > path:not(.bd-eh)'), t=g.querySelector('.bd-lt:not(.bd-ev)'), u=t&&t.querySelector('.usm-k'); if(!p) return; const lab=(t&&t.textContent||'').trim();
      out.push({cls:s.getAttribute('class')||s.id||'', lab, fam:(lab.match(/^(\\d)\\./)||[0,'-'])[1], line:S(p,'stroke'), w:S(p,'strokeWidth'), dash:S(p,'strokeDasharray'), words:t?S(t,'fill'):'', num:u?S(u,'fill'):'', head:heads[(p.getAttribute('marker-end')||'').replace(/^url\\(["']?#|["']?\\)$/g,'')]||'', sel:g.classList.contains('sel')})}) }); return out}"""
ICONS = """()=>{const S=(e,p)=>getComputedStyle(e)[p]; return [...document.querySelectorAll('svg g.bd-n')].map(g=>[...g.querySelectorAll('*')].filter(e=>e instanceof SVGGraphicsElement && !(e instanceof SVGGElement)).map(e=>e.tagName+':'+S(e,'fill')+':'+S(e,'stroke')+':'+(e.tagName==='text'?e.textContent.trim():'')).join('|'))}"""
LISTS = """()=>[...document.querySelectorAll('.bd-side .usm-k')].filter(e=>e.getBoundingClientRect().width>0).map(e=>[e.textContent.trim(),[...e.classList].find(x=>/^k-/.test(x)).slice(2),getComputedStyle(e).color])"""
KC = {'g': FAM['1'], 'r': FAM['2'], 'b': FAM['3'], 'o': FAM['4']}
def visit(p, nav, scheme=None):
    """the views of the test on one page file: returns what the browser paints"""
    _s.NAV = nav; R = Room(p); out = {}
    cx = R.b.new_context(viewport={'width': 1440, 'height': 900}, color_scheme=scheme) if scheme else None
    pg = R.seat('trainer', owner=True, uid='u_owner', cx=cx)
    out['ver'] = pg.evaluate("document.getElementById('usm-ver').textContent")
    def theme(t):
        pg.evaluate("(t)=>{if(t) localStorage.setItem('usm-pae-explorer-theme',t); else localStorage.removeItem('usm-pae-explorer-theme'); localStorage.setItem('usm-lang','en'); localStorage.setItem('usm-iss','0'); localStorage.setItem('usm-chk-open','0')}", t); R.reload(pg)
    def build_example():
        pg.evaluate("localStorage.removeItem('usm-build')"); R.reload(pg); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
        if pg.query_selector('[data-bd-act="ex-pick"]'): pg.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); pg.wait_for_timeout(500)
        ex = pg.evaluate("document.getElementById('bd-ex') ? [...document.getElementById('bd-ex').options].map(o=>[o.value,o.textContent.trim()]) : []")
        pick = next((v for v, n in ex if re.search(r'assur|l3|L3|full|pae', v + ' ' + n, re.I)), ex[-1][0] if ex else None)
        if pick: pg.select_option('#bd-ex', pick); pg.wait_for_timeout(1700)
        return pick
    def project_example():
        work(pg); pg.wait_for_timeout(500)
        if not pg.query_selector('[data-wkx="pick"]'): work(pg)
        pg.select_option('[data-wkx="pick"]', 'bank|3'); pg.wait_for_timeout(2600)
    if scheme:          # D. no theme chosen in the page: the system's
        theme(None); out['sys_bg'] = pg.evaluate("getComputedStyle(document.body).backgroundColor"); out['sys_pick'] = build_example(); out['sys_build'] = pg.evaluate(ARR, '#bdsvg'); out['sys_icons'] = pg.evaluate(ICONS)
        out['errs'] = pg.errs[:3]; R.close(); return out
    for t in ('dark', 'light'):
        theme(t); out[t + '_bg'] = pg.evaluate("getComputedStyle(document.body).backgroundColor")
        out[t + '_pick'] = build_example(); out[t + '_build'] = pg.evaluate(ARR, '#bdsvg'); out[t + '_build_icons'] = pg.evaluate(ICONS); out[t + '_lists'] = pg.evaluate(LISTS)
        if t == 'dark':
            # a selected arrow
            pt = pg.evaluate("(()=>{const g=[...document.querySelectorAll('#bdsvg .bd-e')].find(g=>/^3\\.6/.test((g.querySelector('.bd-lt')||{}).textContent||'')); if(!g) return null; const p=g.querySelector('.bd-eh'), L=p.getTotalLength(), q=p.getPointAtLength(L/2), m=p.getScreenCTM(); return [q.x*m.a+q.y*m.c+m.e, q.x*m.b+q.y*m.d+m.f]})()")
            if pt: pg.mouse.click(pt[0], pt[1]); pg.wait_for_timeout(700)
            out['dark_sel'] = [a for a in pg.evaluate(ARR, '#bdsvg') if a['sel']]
            pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
            # Japanese
            pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(2300); out['dark_ja'] = pg.evaluate(ARR, '#bdsvg'); pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(2000)
        project_example(); out[t + '_project'] = pg.evaluate(ARR, '#bdsvg'); out[t + '_project_icons'] = pg.evaluate(ICONS)
        pg.evaluate("document.querySelector('[data-wkx=\"leave\"]')?.click()"); pg.wait_for_timeout(1000)
    # B. the picture of a team's model, as the trainer sees every team's project side by side (black)
    theme('dark')
    def pick(q, t): pop(q); q.select_option('#wb-team', t); q.wait_for_timeout(900); R.sync(); R.sync(); unpop(q)
    a = R.seat('A', uid='u_t1', who='Ben'); pick(a, 'T1'); a.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}", M1); R.reload(a); work(a); a.wait_for_timeout(1500); R.sync(1200); R.sync(900)
    work(pg); pg.wait_for_timeout(600); pg.evaluate("document.querySelector('[data-bd-view=\"board\"]')?.click()"); pg.wait_for_timeout(1500); R.sync(900)
    out['dark_mini'] = pg.evaluate(ARR, 'svg.bd-mini'); out['dark_mini_n'] = pg.evaluate("document.querySelectorAll('svg.bd-mini').length")
    out['errs'] = [e for s in R.seats for e in s.errs][:3]; R.close(); return out
NUMW = [True]     # v706, v707: the number of an arrow is white on black. From v708 (Jacques, 7 Dec 2026, 12:11: 'the acronyms and the numbers should always be USM colors, and any arrow or action term white') it is in the colour of its family; the line, the head and the action stay white
NUMB = [False]    # v710 (Jacques, 7 Dec 2026, 13:47: 'blue numbers white', on black): from v710 a number of the blue family (3.x) is white on black; 1.x, 2.x, 4.x keep their colour
NUMRX = re.compile(r'^[1-4]\.\d')
LINEC = [False]   # v711 (Jacques, 7 Dec 2026, 16:29: 'I can't even tell which ones are threat lines and protection lines, so I think we have to go back to USM colored lines'): from v711 the line and the head of an arrow are in the colour of its family on black again (an arrow of structure grey, as before v706); the action stays white
numok = lambda a: a['num'] == '' or a['num'] == (W if (NUMW[0] or (NUMB[0] and a['fam'] == '3')) else FAM.get(a['fam'], W))
lineok = lambda a: (((a['line'] == a['head'] == FAM[a['fam']]) if a['fam'] in FAM else (a['line'] == a['head'] and a['line'] != W and a['line'] not in FAM.values())) if LINEC[0] else (a['line'] == W and a['head'] == W))
one = lambda a: lineok(a) and a['words'] in (W, '') and numok(a)
allw = lambda L: L and all(one(a) for a in L)
bad = lambda L: [(a['lab'], a['line'], a['words'], a['num'], a['head']) for a in (L or []) if not one(a)][:5]
with sync_playwright() as p:
    N = visit(p, os.environ.get('NAV_HTML', '/home/claude/site/index.html')); print('build', N['ver'], '· black', N['dark_bg'], '· white', N['light_bg'], '· Build example', N['dark_pick'], flush=True)
    NUMW[0] = int(re.sub(r'\D', '', N['ver']) or 0) < 708; NUMB[0] = int(re.sub(r'\D', '', N['ver']) or 0) >= 710; NUMT = 'and its number' if NUMW[0] else '; its number in the colour of its family (from v708)' + (', white for the blue family (from v710)' if NUMB[0] else ''); print('   the number of an arrow on black:', 'white' if NUMW[0] else 'in the colour of its family' + (', the blue family white' if NUMB[0] else ''), flush=True)
    LINEC[0] = int(re.sub(r'\D', '', N['ver']) or 0) >= 711; print('   the line and the head of an arrow on black:', 'in the colour of its family (from v711)' if LINEC[0] else 'white', flush=True)
    kc = lambda k: W if (NUMB[0] and k[1] == 'b' and NUMRX.match(k[0])) else KC[k[1]]
    B, P = N['dark_build'], N['dark_project']; fams = lambda L: sorted(set(a['fam'] for a in L))
    ok('the Build example holds arrows of the four families (1.x value, 2.x threat, 3.x security, 4.x assurance), the bank example too, with its dashed "Decomposes into" arrows', fams(B) == ['1', '2', '3', '4'] and fams(P) == ['-', '1', '2', '3', '4'] and len(P) > 60, (fams(B), fams(P), len(B), len(P)))
    ok(('black, Build, from v711: the line and the head of every arrow are in the colour of its family again, its action is white ' if LINEC[0] else 'NEW · black, Build: every arrow is white: its line, its head, its action ') + NUMT + ' (%d arrows)' % len(B), allw(B) and (NUMW[0] or sorted(set(a['num'] for a in B if a['num'])) == sorted(W if (NUMB[0] and f == '3') else c for f, c in FAM.items())), (bad(B), sorted(set(a['num'] for a in B))))
    ok(('black, the project (the bank example through Day 3), from v711: every arrow in the colour of its family, the dashed ones grey, the actions white (%d arrows)' if LINEC[0] else 'NEW · black, the project (the bank example through Day 3): every arrow is white, the dashed ones too (%d arrows)') % len(P), allw(P), bad(P))
    ok('the arrows keep their form: 2.5 px wide, the "Decomposes into" and "Composed of" arrows dashed, the others plain', all(a['w'] == '2.5px' for a in P) and all((a['dash'] != 'none') == (a['fam'] == '-') for a in P), [(a['lab'], a['w'], a['dash']) for a in P if a['w'] != '2.5px' or (a['dash'] != 'none') != (a['fam'] == '-')][:5])
    ok(('black, from v711: a selected arrow is in the colour of its family too, and thicker as before (5 px)' if LINEC[0] else 'NEW · black: a selected arrow is white too, and thicker as before (5 px)'), len(N.get('dark_sel', [])) == 1 and N['dark_sel'][0]['line'] == (FAM.get(N['dark_sel'][0]['fam'], W) if LINEC[0] else W) and N['dark_sel'][0]['w'] == '5px', N.get('dark_sel'))
    ja = N.get('dark_ja', [])
    ok(('black, Japanese, from v711: the arrows in the colour of their family, their words white and translated ("3.6 セキュリティを確保する")' if LINEC[0] else 'NEW · black, Japanese: the arrows are white, their words translated ("3.6 セキュリティを確保する")'), allw(ja) and any('3.6 セキュリティを確保する' in a['lab'] for a in ja) and not any(re.search(r'[A-Za-z]{4,}', a['lab']) for a in ja), (bad(ja), [a['lab'] for a in ja][:5]))
    ok(('black, from v711: the picture of a team\'s model (every team\'s project side by side) has its arrows in the colour of their family (%d arrows)' if LINEC[0] else 'NEW · black: the picture of a team\'s model (every team\'s project side by side) has white arrows (%d arrows)') % len(N.get('dark_mini', [])), N.get('dark_mini_n', 0) > 0 and allw(N['dark_mini']), (N.get('dark_mini_n'), bad(N.get('dark_mini'))))
    # E. what is not an arrow keeps its colour on black
    L = N['dark_lists']
    ok('black: the numbers and codes of the lists at the right keep their USM colour (they are not arrows): 1.x gold, 2.x red, 3.x ' + ('white (from v710)' if NUMB[0] else 'blue') + ', 4.x orange', len(L) >= 8 and all(k[2] == kc(k) for k in L) and {'g', 'r', 'b', 'o'} <= set(k[1] for k in L) and (not NUMB[0] or any(k[2] == W and k[1] == 'b' for k in L)), [k for k in L if k[2] != kc(k)][:5])
    codes = [x for g in N['dark_build_icons'] for x in g.split('|') if x.startswith('text:') or x.startswith('tspan:')]
    ok('black: under the icons the codes keep their colour (a red code, a blue code, a gold code are there)', any(FAM['2'] in x for x in codes) and any(FAM['3'] in x for x in codes) and any(FAM['1'] in x for x in codes), codes[:8])
    # the white background: the arrows in the colour of their family, as before
    Bw, Pw = N['light_build'], N['light_project']
    okw = lambda L: all((a['line'] == FAM[a['fam']] and a['head'] == FAM[a['fam']] and a['words'] == FAM[a['fam']]) if a['fam'] in FAM else (a['line'] != W) for a in L)
    ok('the white background is unchanged: every arrow, its head and its words in the colour of its family (gold, red, blue, orange); the dashed ones grey', okw(Bw) and okw(Pw), [(a['lab'], a['line'], a['words'], a['head']) for a in Bw + Pw if a['fam'] in FAM and not (a['line'] == FAM[a['fam']] and a['head'] == FAM[a['fam']] and a['words'] == FAM[a['fam']])][:5])
    # C. against the v705 page, shape by shape
    OLD = '/home/claude/site/index_v705.html'
    if os.path.exists(OLD) and N['ver'] != 'v705':
        O = visit(p, OLD); print('compared with', O['ver'], flush=True)
        # v709 (Jacques, 7 Dec 2026, 12:14: 'red everywhere': yes): on black the name under a threat icon is red (it was white); nothing else of an icon changes
        V709 = int(re.sub(r'\D', '', N['ver']) or 0) >= 709; RED_, WH_ = 'text:rgb(192, 0, 0):none:', 'text:rgb(255, 255, 255):none:'; nred = [0]
        def same_icon(x, y):
            a, b = x.split('|'), y.split('|')
            if len(a) != len(b): return False
            for u, v in zip(a, b):
                if u == v: continue
                if V709 and u.startswith(RED_) and v.startswith(WH_) and u[len(RED_):] == v[len(WH_):] and any(q.startswith('polygon:') and 'rgb(192, 0, 0)' in q for q in a): nred[0] += 1; continue
                return False
            return True
        same_all = lambda A, B: len(A) == len(B) and all(same_icon(x, y) for x, y in zip(A, B))
        ok('NEW · the icons are painted exactly as in v705 on black (every shape and every text of every icon: fill, outline, words), in Build and in the project (%d and %d icons)' % (len(N['dark_build_icons']), len(N['dark_project_icons'])) + ('; from v709 the name under a threat icon is red' if V709 else ''), same_all(N['dark_build_icons'], O['dark_build_icons']) and same_all(N['dark_project_icons'], O['dark_project_icons']) and len(N['dark_project_icons']) > 50 and (nred[0] >= 5 if V709 else nred[0] == 0), ([x for x, y in zip(N['dark_project_icons'], O['dark_project_icons']) if not same_icon(x, y)][:2], nred[0]))
        ok('the white background is exactly as in v705: every arrow (line, head, words, number, width) and every icon, in Build and in the project', N['light_build'] == O['light_build'] and N['light_project'] == O['light_project'] and N['light_build_icons'] == O['light_build_icons'] and N['light_project_icons'] == O['light_project_icons'], '')
        ok('the lists at the right are exactly as in v705 on black' + ('; from v710 their 3.x numbers are white' if NUMB[0] else ''), [[k[0], k[1], KC['b'] if (NUMB[0] and k[1] == 'b' and NUMRX.match(k[0]) and k[2] == W) else k[2]] for k in N['dark_lists']] == [list(k) for k in O['dark_lists']], [x for x in zip(N['dark_lists'], O['dark_lists']) if list(x[0]) != list(x[1])][:3])
        ok('on black, against v705: the same arrows with the same words at the same widths; only their colour differs', [(a['lab'], a['w'], a['dash']) for a in P] == [(a['lab'], a['w'], a['dash']) for a in O['dark_project']] and not all(a['line'] == W for a in O['dark_project']), '')
    else: print('   (no v705 page to compare with, or this is v705: the comparison is not made)', flush=True)
    # D. no theme chosen in the page: the page is white whatever the system says (white is the standard background since 29 Nov 2026), so the arrows are in their colours
    D = visit(p, os.environ.get('NAV_HTML', '/home/claude/site/index.html'), scheme='dark'); Lg = visit(p, os.environ.get('NAV_HTML', '/home/claude/site/index.html'), scheme='light')
    wh = lambda o: sum(int(v) for v in re.findall(r'\d+', o['sys_bg'])[:3]) > 600
    ok('no theme chosen in the page: the page is white and the arrows are in their colours, on a system set to dark and on a system set to light', wh(D) and wh(Lg) and okw(D['sys_build']) and okw(Lg['sys_build']) and D['sys_build'] == Lg['sys_build'], (D['sys_bg'], Lg['sys_bg'], D['sys_build'][:2]))
    errs = N['errs'] + D['errs'] + Lg['errs']; ok('no page error', not errs, errs)
print('\n%d of %d passed' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)

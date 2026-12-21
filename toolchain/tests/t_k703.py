"""t_k703.py (v703, Jacques 6 Dec 2026 21:32 "do it", on settling the member question; the lockdown moved to Monday 07:00).
   A. THE MEMBER FIX. A member's own notebooks and protection plans are never replaced or removed by the team's when its page starts;
      it still receives what it does not hold yet, and the team's industry; the lead's machine is as before.
      The page asks for two documents when it starts (who is the lead; the team's notebooks) and cannot choose which arrives first.
      Every check is run in THREE orders of arrival:
        'as the test harness delivers'  the team's notebooks reach the page even after it has unsubscribed (what the course copy shows);
        'the lead document first'       a strict database: nothing is delivered after an unsubscribe;
        'the team notebooks first'      strict, and the lead document 400 ms late.
   B. "Post to Workbench" for a list narrowed only with the box of the left panel: Expressions and the Threat Registry.
   usage: [NAV_HTML=/path/page.html] python3 t_k703.py [A|B]     (on v702 the checks marked NEW fail)"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
PART703 = sys.argv[1] if len(sys.argv) > 1 else ''
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
JS0 = _s.JS
OLD = "onSnapshot:f=>{(D[p]=D[p]||[]).push(f);setTimeout(()=>f({exists:!!S[p],data:()=>S[p]}),0);return()=>{D[p]=(D[p]||[]).filter(x=>x!==f)}}"
assert JS0.count(OLD) == 1
ORDERS = {'as the test harness delivers': OLD,
          'the lead document first': "onSnapshot:f=>{(D[p]=D[p]||[]).push(f);let on=true;setTimeout(()=>{if(on)f({exists:!!S[p],data:()=>S[p]})},0);return()=>{on=false;D[p]=(D[p]||[]).filter(x=>x!==f)}}",
          'the team notebooks first': "onSnapshot:f=>{(D[p]=D[p]||[]).push(f);let on=true;setTimeout(()=>{if(on)f({exists:!!S[p],data:()=>S[p]})},p.startsWith('lead/')?400:0);return()=>{on=false;D[p]=(D[p]||[]).filter(x=>x!==f)}}"}
res = []
def ok(name, cond, info=''):
    res.append((name, bool(cond))); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:700]), flush=True)
def wbs(pg): return pg.evaluate("(()=>{try{return JSON.parse(localStorage.getItem('usm-wb')||'{}').books||[]}catch(e){return []}})()")
def titles(pg): return [b.get('title') for b in wbs(pg)]
def plans(pg): return [p.get('n') for p in (pg.evaluate("(()=>{try{return (JSON.parse(localStorage.getItem('usm-prog2')||'{}').list)||[]}catch(e){return []}})()") or [])]
def ctx(pg): return pg.evaluate("(()=>{try{return (JSON.parse(localStorage.getItem('usm-wb')||'{}').lens||{}).ctx||''}catch(e){return ''}})()")
def sdoc(R, k): return R.store.get(k) or {}
def stitles(R, k): return [b.get('title') for b in (sdoc(R, k).get('books') or [])]
def mkey(R): ks = [k for k in R.store if k.startswith('wb/T1__')]; return ks[0] if ks else None
def workm(pg): pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(600)
def openbook(pg, title):
    workm(pg); pg.evaluate("(()=>{const f=document.querySelector('[data-wb-fold=\"nb\"]'); if(f && f.getAttribute('aria-expanded')!=='true') f.click()})()"); pg.wait_for_timeout(350)
    return pg.evaluate("(t)=>{const e=[...document.querySelectorAll('[data-wb-open]')].find(x=>x.innerText.trim().startsWith(t)); if(e){e.click(); return true} return false}", title)
def addnote(R, pg, title, text):
    o = openbook(pg, title); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"add-note\"]').click()"); pg.wait_for_timeout(700)
    pg.evaluate("(t)=>{const a=[...document.querySelectorAll('textarea.wb-note[data-wb-text]')].pop(); a.value=t; a.dispatchEvent(new Event('input',{bubbles:true}))}", text); pg.wait_for_timeout(1900); R.sync(700); R.sync(700); return o
def delbook(R, pg, title):
    o = openbook(pg, title); pg.wait_for_timeout(500)
    for _ in range(2): pg.evaluate("document.querySelector('[data-wb-act=\"delete\"]').click()"); pg.wait_for_timeout(400)
    pg.wait_for_timeout(1700); R.sync(700); return o
def notes(pg, title): return [x.get('text') for b in wbs(pg) if b.get('title') == title for x in b.get('blocks', []) if x.get('k') == 'note']
def newplan(R, pg, name):
    workm(pg); pg.evaluate("document.querySelector('[data-wb-act=\"pg-new\"]').click()"); pg.wait_for_timeout(700)
    done = pg.evaluate("(n)=>{const i=document.querySelector('#pg-name, [data-pg-name], input.pg-name, #wb-title'); if(!i) return false; i.focus(); i.value=n; i.dispatchEvent(new Event('input',{bubbles:true})); i.dispatchEvent(new Event('change',{bubbles:true})); i.blur(); return i.id||i.className}", name); pg.wait_for_timeout(1900); R.sync(700); R.sync(700); return done
def reload_plain(R, pg):
    """a reload as a browser does it: the page starts again and reads the storage as it is now; the harness pushes nothing afterwards"""
    pg.evaluate("(j)=>{window.name='S0:'+j}", json.dumps(R.store)); pg.reload(wait_until='commit'); pg.wait_for_timeout(4200)
hudt = lambda pg: pg.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')")

with sync_playwright() as p:
  if PART703 in ('', 'A'):
    for order, NEWJS in ORDERS.items():
        _s.JS = JS0.replace(OLD, NEWJS); T = '[%s] ' % order
        R, tr, a, m = room(p); errs = {'lead': [], 'member': []}
        a.on('pageerror', lambda e: errs['lead'].append(str(e)[:200])); m.on('pageerror', lambda e: errs['member'].append(str(e)[:200]))
        if order == 'as the test harness delivers': print('build', tr.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"), flush=True)
        print('  ', T, 'lead', titles(a), '| member', titles(m), '| stored', {k: stitles(R, k) for k in R.store if k.startswith('wb/T1')}, '|', hudt(m)[:40], flush=True)
        t0 = titles(m)
        ok(T + 'NEW · the member machine, after joining, making a notebook and reloading: it holds its own notebook (MINE-BOOK) AND the team\'s (TEAM-BOOK)', sorted(t0) == ['MINE-BOOK', 'TEAM-BOOK'] and 'member' in hudt(m), (t0, hudt(m)))
        ok(T + 'the lead machine holds the team\'s notebook only', titles(a) == ['TEAM-BOOK'], titles(a))
        # the bug: a notebook made by a member, then a reload
        book(R, m, 'MINE-2'); m.wait_for_timeout(1500); R.sync(900); R.sync(900); n_before = len(R.writes)
        reload_plain(R, m); t1 = titles(m); wr = [w for w in R.writes[n_before:] if w[0] == 'M' and not w[1].startswith('seat/')]
        ok(T + 'NEW · THE BUG: a member makes a notebook (MINE-2) and reloads the page: MINE-2 is still in its Workbench, with MINE-BOOK and TEAM-BOOK', sorted(t1) == ['MINE-2', 'MINE-BOOK', 'TEAM-BOOK'], t1)
        ok(T + '… the reload wrote no notebook and no project to the shared storage from the member machine (only its seat line, as at every start)', not wr, wr[:4])
        ok(T + '… and the member\'s stored document holds the three notebooks', sorted(stitles(R, mkey(R))) == ['MINE-2', 'MINE-BOOK', 'TEAM-BOOK'], stitles(R, mkey(R)))
        # the lead adds a notebook: the member receives it at its next start, and keeps its own
        book(R, a, 'LEAD-2'); a.wait_for_timeout(1500); R.sync(900); R.sync(900)
        ok(T + 'the lead makes a notebook (LEAD-2): it is in the team\'s document; the member machine, not reloaded, is untouched', 'LEAD-2' in stitles(R, 'wb/T1') and 'LEAD-2' not in titles(m), (stitles(R, 'wb/T1'), titles(m)))
        reload_plain(R, m); t2 = titles(m)
        ok(T + 'NEW · the member reloads: it receives LEAD-2 (a notebook of the team it did not hold) and keeps its own', sorted(t2) == ['LEAD-2', 'MINE-2', 'MINE-BOOK', 'TEAM-BOOK'], t2)
        # a notebook the member already holds stays as the member has it
        addnote(R, m, 'TEAM-BOOK', 'the member wrote this'); addnote(R, a, 'TEAM-BOOK', 'the lead wrote this')
        reload_plain(R, m); nm = notes(m, 'TEAM-BOOK'); nl = notes(a, 'TEAM-BOOK')
        ok(T + 'NEW · both write a note in TEAM-BOOK, the member reloads: its copy keeps its own note and does not take the lead\'s (rule 3); the lead\'s copy holds the lead\'s note only', nm == ['the member wrote this'] and nl == ['the lead wrote this'], (nm, nl))
        ok(T + '… nothing of the member reached the team\'s document', sorted(stitles(R, 'wb/T1')) == ['LEAD-2', 'TEAM-BOOK'] and [x.get('text') for b in sdoc(R, 'wb/T1')['books'] if b['title'] == 'TEAM-BOOK' for x in b['blocks'] if x.get('k') == 'note'] == ['the lead wrote this'], stitles(R, 'wb/T1'))
        # the member deletes its copy: the team's current one comes back at the next start
        delbook(R, m, 'TEAM-BOOK'); t3 = titles(m)
        reload_plain(R, m); t4 = titles(m); nm2 = notes(m, 'TEAM-BOOK')
        ok(T + 'NEW · the member deletes its copy of TEAM-BOOK and reloads: the team\'s current TEAM-BOOK comes back (with the lead\'s note); its own notebooks are kept', 'TEAM-BOOK' not in t3 and sorted(t4) == ['LEAD-2', 'MINE-2', 'MINE-BOOK', 'TEAM-BOOK'] and nm2 == ['the lead wrote this'], (t3, t4, nm2))
        # the team's industry still reaches the member at its start
        def lens(pg):
            workm(pg); return pg.evaluate("(()=>{const e=document.querySelector('[data-wb-fold=\"lens\"] b, .wb-lensbox b'); return {ui:(document.querySelector('#wb-side')||document.body).innerText.replace(/\\s+/g,' ').match(/Industry ([^›>]{0,60})/i)?.[1]?.trim()||'', bctx:localStorage.getItem('usm-pae-explorer-bctx')||''}})()")
        R.store['wb/T1'] = dict(R.store['wb/T1'], ctx='bank'); reload_plain(R, m); l1 = lens(m)
        ok(T + 'the team\'s industry is set in the team\'s document (Retail bank): the member has it after a reload, as before', l1['bctx'] == 'bank' and 'Retail bank' in l1['ui'], l1)
        R.store['wb/T1'] = dict(R.store['wb/T1'], ctx='hospital'); reload_plain(R, m); l2 = lens(m)
        ok(T + 'the trainer changes the team\'s industry (Hospital): the member has it after a reload, and its notebooks are all there', l2['bctx'] == 'hospital' and 'Hospital' in l2['ui'] and ctx(m) == 'hospital' and sorted(titles(m)) == ['LEAD-2', 'MINE-2', 'MINE-BOOK', 'TEAM-BOOK'], (l2, ctx(m), titles(m)))
        # the lead: a reload loads the team's notebooks, as before
        reload_plain(R, a); R.sync(700); tl = titles(a)
        ok(T + 'the lead reloads: it holds the team\'s notebooks (LEAD-2, TEAM-BOOK), none of the member\'s', sorted(tl) == ['LEAD-2', 'TEAM-BOOK'] and 'lead' in hudt(a), (tl, hudt(a)))
        # a member that becomes the lead takes the team's notebooks (the rule of 30 Nov, v690), as before
        hand(R, a, dev(m)); m.wait_for_timeout(1500); R.sync(900); th = titles(m); ta_ = titles(a)
        st_ = stitles(R, 'wb/T1')
        ok(T + 'the lead hands the lead over to the member machine: that machine now holds the team\'s notebooks, the same as the team\'s document (rule of 30 Nov), "lead" in its status', 'lead' in hudt(m) and sorted(th) == sorted(st_) and {'LEAD-2', 'TEAM-BOOK'} <= set(th) and 'MINE-2' not in th, (hudt(m), th, st_))
        ok(T + '… the machine that was the lead is a member now: it keeps what it held (the team\'s notebooks), nothing lost', 'member' in hudt(a) and {'LEAD-2', 'TEAM-BOOK'} <= set(ta_) and set(ta_) <= set(st_), (hudt(a), ta_, st_))
        # no lead: a machine of the team reloads and keeps its notebooks
        book(R, a, 'EX-LEAD-OWN'); a.wait_for_timeout(1500); R.sync(900); R.sync(900)
        release(R, tr); a.wait_for_timeout(800); h_open = hudt(a)
        reload_plain(R, a); to = titles(a)
        ok(T + 'NEW · the trainer releases the lead ("no lead"): a machine of the team that reloads keeps its own notebook (EX-LEAD-OWN) with the team\'s', 'EX-LEAD-OWN' in to and 'TEAM-BOOK' in to and 'LEAD-2' in to, (h_open, hudt(a), to))
        for k in errs: ok(T + 'no page error on the %s machine' % k, not errs[k], errs[k][:2])
        R.close()
    _s.JS = JS0

  if PART703 in ('', 'B'):
    # ================= B. the box of the left panel =================
    _s.JS = JS0; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    TX = "(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\s+/g,' ').trim():null}"
    Tq = lambda sel: pg.evaluate(TX, sel)
    mode = lambda mm: (pg.evaluate("(b)=>document.getElementById(b).click()", {'x': 'm-chains', 't': 'm-threats', 'w': 'm-work'}[mm]), pg.wait_for_timeout(700))
    books = lambda: wbs(pg); rows = lambda: pg.evaluate("[...document.querySelectorAll('#list .row[data-p]')].map(r=>r.dataset.p)")
    plact = lambda: pg.evaluate("(()=>{const e=document.getElementById('plact'); return e?{hidden:e.hidden, n:e.querySelectorAll('[data-vpost=\"xlist\"]').length}:null})()")
    def box(word): pg.click('#vq-in'); pg.fill('#vq-in', ''); pg.keyboard.type(word, delay=12); pg.wait_for_timeout(1500)
    def post(sel):
        pg.evaluate("document.querySelectorAll('.vp-toast,.wb-toast').forEach(e=>e.remove())"); pg.evaluate("(s)=>document.querySelector(s).click()", sel); pg.wait_for_timeout(350)
        head = Tq('#vpmenu .vp-h'); pg.evaluate("document.querySelector('#vpmenu [data-vp=\"new\"]').click()"); pg.wait_for_timeout(500); t = Tq('.vp-toast'); pg.evaluate("document.querySelectorAll('.vp-toast').forEach(e=>e.remove())"); return head, t
    st = lambda: pg.evaluate("(()=>{const d=document.getElementById('detail'), s=d.querySelector('.tqsel'), r=d.querySelector('section.reg'); return {sel:s?s.innerText.replace(/\\s+/g,' ').trim():null, chips:s?[...s.querySelectorAll('.tqc')].map(c=>c.innerText.replace(/\\s+/g,' ').trim()):[], list:d.querySelectorAll('[data-tqlist]').length, post:[...d.querySelectorAll('[data-vpost]')].map(b=>b.dataset.vpost), reg:!!r, head:r?r.querySelector('#rg-h').innerText.trim():null, sum:r?[...r.querySelectorAll('.rg .cnt')].reduce((a,e)=>a+(+e.innerText),0):0, map:!!d.querySelector('table.map')}})()")
    # Expressions: a security domain open, the box narrows its list
    mode('x'); dom = pg.evaluate("(()=>{const b=document.querySelector('#chains [data-c]'); b.click(); return b.querySelector('.t').innerText.trim()})()"); pg.wait_for_timeout(800)
    n0 = len(rows()); a0 = plact()
    ok('Expressions, a security domain open (%s, %d PAEs), nothing searched: no Post line (as before)' % (dom, n0), n0 > 0 and (a0 is None or a0['hidden']), (n0, a0))
    for WD in ('board', 'policy', 'report', 'risk'):
        box(WD); Lb = rows()
        if 0 < len(Lb) < n0: break
    a1 = plact(); vn = Tq('#vq-n')
    ok('the box of the left panel ("%s") narrows the list of the domain: %d of %d' % (WD, len(Lb), n0), 0 < len(Lb) < n0 and (vn or '').startswith('%d of' % len(Lb)), (len(Lb), vn))
    ok('NEW · that list has its "Post to Workbench"', a1 and not a1['hidden'] and a1['n'] == 1, a1)
    head, toast = post('#plact [data-vpost]'); B = books(); blk = B[0]['blocks'][0] if B else {}
    ok('NEW · it posts ONE List block titled "%s · “%s”" with exactly the PAEs of the list; the new notebook is named "%s · %s"' % (dom, WD, dom, WD), head == 'Post this list to the Workbench' and blk.get('k') == 'list' and blk.get('title') == '%s · “%s”' % (dom, WD) and sorted(blk['q']['ids']) == sorted(Lb) and B[0]['title'] == '%s · %s' % (dom, WD) and (toast or '').startswith('Posted to'), (head, json.dumps(blk)[:200], B[0]['title'] if B else None))
    box('zzqqxx'); a2 = plact()
    ok('the box with a word that matches nothing: an empty list, no Post line', len(rows()) == 0 and (a2 is None or a2['hidden']), (len(rows()), a2))
    pg.click('#vq-in'); pg.fill('#vq-in', ''); pg.wait_for_timeout(900); a3 = plact()
    ok('the box emptied: the whole list of the domain again, no Post line', len(rows()) == n0 and (a3 is None or a3['hidden']), (len(rows()), a3))
    # Threat Registry: only the box
    mode('t'); s0 = st()
    ok('Threat Registry, nothing refined: no line, no list (as before)', s0['sel'] is None and not s0['reg'] and s0['map'], s0)
    box('backup'); s1 = st(); mm = re.search(r'refined to (\d+)', s1['sel'] or '', re.I); nb = int(mm.group(1)) if mm else -1; vn = Tq('#vq-n')
    ok('NEW · the box of the left panel ("backup") alone: the line reads "Refined to %d · Find backup × · Clear all · See the list ↓ · Post to Workbench"' % nb, nb > 0 and [c.lower() for c in s1['chips']] == ['find backup ×'] and (s1['sel'] or '').endswith('Clear all See the list ↓ Post to Workbench') and (vn or '').startswith('%d of' % nb), (s1['sel'], s1['chips'], vn))
    ok('NEW · … and the %d threats are listed under the map, by target' % nb, s1['reg'] and (s1['head'] or '').lower() == 'threat registry · grouped by target' and s1['sum'] == nb, (s1['head'], s1['sum']))
    head, toast = post('#detail .tqsel [data-vpost]'); B = books(); blk = B[0]['blocks'][0]
    ok('NEW · its Post gives a List block titled “backup” with those %d PAEs' % nb, blk.get('title') == '“backup”' and len(blk['q']['ids']) == nb and B[0]['title'] == 'backup', (blk.get('title'), len(blk['q']['ids']), B[0]['title']))
    pg.evaluate("document.querySelector('#detail .tqsel [data-rm=\"vq\"]').click()"); pg.wait_for_timeout(1000); s2 = st(); v2 = pg.evaluate("document.getElementById('vq-in').value")
    ok('NEW · the × of "Find backup" empties the box: no line, no list, the plain map', s2['sel'] is None and not s2['reg'] and v2 == '', (s2['sel'], v2))
    # with another refinement: Clear all empties the box too
    src = pg.evaluate("(()=>{const b=[...document.querySelectorAll('#detail [data-src]')].find(x=>/^Adversarial/.test(x.innerText.trim())); b.click(); return true})()"); pg.wait_for_timeout(900); box('backup'); s3 = st()
    ok('a source and the box together: two refinements on the line ("Source Adversarial ×", "Find backup ×")', [c.lower() for c in s3['chips']] == ['source adversarial ×', 'find backup ×'] and s3['reg'], s3['chips'])
    head, toast = post('#detail .tqsel [data-vpost]'); blk = books()[0]['blocks'][0]
    ok('… posted as "Adversarial · “backup”"', blk.get('title') == 'Adversarial · “backup”', blk.get('title'))
    pg.evaluate("document.querySelector('#detail .tqsel [data-clear]').click()"); pg.wait_for_timeout(1000); s4 = st(); v4 = pg.evaluate("document.getElementById('vq-in').value")
    ok('NEW · "Clear all" removes both: the box is empty, the plain map', s4['sel'] is None and not s4['reg'] and v4 == '', (s4['sel'], v4))
    # a target page with the box: the line names the box; the page keeps its own Post and list
    pg.evaluate("(()=>{const b=[...document.querySelectorAll('#targets [data-tgt]')].find(x=>x.dataset.tgt && !x.classList.contains('zero')); b.click()})()"); pg.wait_for_timeout(1000); box('data'); s5 = st()
    ok('a target page with the box: the line names it ("Find data ×") with no new link; the page keeps its one Post for the target and its list by threat class', [c.lower() for c in s5['chips']] == ['find data ×'] and s5['list'] == 0 and len(s5['post']) == 1 and s5['post'][0].startswith('tgt|') and (s5['head'] or '').lower() == 'threat registry · grouped by threat class', (s5['sel'], s5['post'], s5['head']))
    pg.evaluate("document.querySelector('#detail .tqsel [data-rm=\"vq\"]').click()"); pg.wait_for_timeout(900)
    # Japanese
    pg.evaluate("(()=>{const b=document.querySelector('#detail [data-go=\"map\"]'); if(b) b.click()})()"); pg.wait_for_timeout(700)
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(2200); mode('t'); box('backup'); s6 = st()
    ok('NEW · Japanese · the line names the box 検索 backup, with リストを見る ↓ and ワークベンチに投稿', s6['chips'] and s6['chips'][0].startswith('検索') and 'backup' in s6['chips'][0] and 'リストを見る ↓' in (s6['sel'] or '') and 'ワークベンチに投稿' in (s6['sel'] or ''), (s6['sel'], s6['chips']))
    ok('no page error in section B', not pg.errs, pg.errs[:3])
    R.close()
bad = [n for n, c in res if not c]
print('%d of %d passed' % (len(res) - len(bad), len(res)) + (' · FAILED: ' + ' | '.join(x[:90] for x in bad) if bad else ''))
sys.exit(1 if bad else 0)

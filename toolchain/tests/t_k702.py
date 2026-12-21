"""t_k702.py (v702, Jacques, Sunday 6 Dec 2026 19:14 to 19:27: "I'd like to post the 50 result" · "if I put the word encryption, I'd want to see all
   targets and threats that use that word, and then post that" · choice "A": Expressions and the Threat Registry now, the Graph after the course).
   1. Expressions: the list of a search or of a filter carries "Post to Workbench"; it posts one List block with exactly the PAEs of the list.
   2. Threat Registry, the map: with a refinement, the threats are listed under the map by target, the line "Refined to N" carries "See the list"
      and "Post to Workbench"; without a refinement, and on a target page, a threat class page or a cell page, the page is as in v701.
   3. The correction: where the registry's list is grouped by target, the target names take their USM colour (gold; blue for a security element).
   4. Japanese: the two new texts. 5. The other places that post (a PAE, a target, a cell, a graph node, a paper) answer as before.
   usage: [NAV_HTML=/path/page.html] python3 t_k702.py      (on v701 the checks marked NEW fail)"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
from seats import *
W = 'encryption'; res = []
def ok(name, cond, info=''):
    res.append((name, bool(cond))); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:600]))
TX = "(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\s+/g,' ').trim():null}"
with sync_playwright() as p:
    R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    T = lambda sel: pg.evaluate(TX, sel)
    mode = lambda m: (pg.evaluate("(b)=>document.getElementById(b).click()", {'x': 'm-chains', 't': 'm-threats', 'g': 'm-graph', 'w': 'm-work', 'th': 'm-theory'}[m]), pg.wait_for_timeout(700))
    def search(word, enter=True):
        pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type(word, delay=12); pg.wait_for_timeout(450)
        if enter: pg.keyboard.press('Enter'); pg.wait_for_timeout(900)
    books = lambda: pg.evaluate("(()=>{try{return JSON.parse(localStorage.getItem('usm-wb')||'{}').books||[]}catch(e){return []}})()")
    rows = lambda: pg.evaluate("[...document.querySelectorAll('#list .row[data-p]')].map(r=>r.dataset.p)")
    plact = lambda: pg.evaluate("(()=>{const e=document.getElementById('plact'); return e?{hidden:e.hidden, vis:e.offsetParent!==null, n:e.querySelectorAll('[data-vpost=\"xlist\"]').length, text:e.innerText.trim()}:null})()")
    untoast = lambda: pg.evaluate("document.querySelectorAll('.vp-toast,.wb-toast').forEach(e=>e.remove())")
    def post(sel, to='new'):
        pg.evaluate("(s)=>document.querySelector(s).click()", sel); pg.wait_for_timeout(350)
        head = T('#vpmenu .vp-h'); opts = pg.evaluate("[...document.querySelectorAll('#vpmenu [data-vp]')].map(b=>[b.dataset.vp,b.innerText.replace(/\\s+/g,' ').trim()])")
        if to is None: pg.keyboard.press('Escape'); pg.wait_for_timeout(200); return head, opts, None
        pg.evaluate("(v)=>{const b=[...document.querySelectorAll('#vpmenu [data-vp]')].find(x=>v==='new'?x.dataset.vp==='new':x.dataset.vp!=='new'); b.click()}", to); pg.wait_for_timeout(500)
        toast = T('.vp-toast'); untoast(); return head, opts, toast
    build = pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"); print('build', build)

    # ================= 1. Expressions =================
    mode('x')
    a = plact(); ok('Expressions, nothing searched: no Post line under the count', a is None or (a['hidden'] and not a['vis']), a)
    dom = pg.evaluate("(()=>{const b=document.querySelector('#chains [data-c]'); b.click(); return b.dataset.c})()"); pg.wait_for_timeout(700)
    a = plact(); ok('Expressions, a security domain open (no search, no filter): no Post line, as before', (a is None or a['hidden']) and len(rows()) > 0, (a, len(rows())))
    search(W); L50 = rows(); a = plact()
    ok('the search "%s" lists 50 PAEs ("50 matches · all words")' % W, len(L50) == 50 and (T('#pcount') or '').lower().startswith('50 matches'), (len(L50), T('#pcount')))
    ok('NEW · under the count, one "Post to Workbench"', a and not a['hidden'] and a['vis'] and a['n'] == 1 and a['text'] == 'Post to Workbench', a)
    n0 = len(books()); head, opts, toast = post('#plact [data-vpost]')
    ok('NEW · its menu reads "Post this list to the Workbench" and offers a new notebook named with the word', head == 'Post this list to the Workbench' and opts and opts[0][0] == 'new' and W in opts[0][1], (head, opts))
    B = books(); b0 = B[0] if B else {}
    ok('NEW · a new notebook "%s" holds ONE List block titled “%s” with exactly the 50 PAEs of the list' % (W, W), len(B) == n0 + 1 and b0.get('title') == W and len(b0.get('blocks', [])) == 1 and b0['blocks'][0]['k'] == 'list' and b0['blocks'][0].get('title') == '“%s”' % W and sorted(b0['blocks'][0]['q'].get('ids', [])) == sorted(L50) and list(b0['blocks'][0]['q'].keys()) == ['ids'], json.dumps(b0)[:300])
    ok('NEW · the message reads: Posted to “%s”, with "Open the Workbench"' % W, toast and toast.startswith('Posted to “%s”' % W) and 'Open the Workbench' in toast, toast)
    ok('the list on screen is untouched by the post (50 rows, the same PAE open)', rows() == L50)
    # narrowed by the find box
    pg.click('#vq-in'); pg.keyboard.type('key', delay=12); pg.keyboard.press('Enter'); pg.wait_for_timeout(900); Lk = rows()
    ok('"Find, or ask in these results" with "key" narrows the list', 0 < len(Lk) < 50 and set(Lk) <= set(L50), len(Lk))
    head, opts, toast = post('#plact [data-vpost]', to='old'); B = books(); blk = B[0]['blocks'][-1] if B else {}
    ok('NEW · posted into the same notebook: a second List block “%s” · “key” with the narrowed PAEs only' % W, len(B) == n0 + 1 and len(B[0]['blocks']) == 2 and blk.get('title') == '“%s” · “key”' % W and sorted(blk['q']['ids']) == sorted(Lk), (len(B), json.dumps(blk)[:200]))
    pg.fill('#vq-in', ''); pg.keyboard.press('Enter'); pg.wait_for_timeout(600)
    # a filter picked in the search box
    def pick(typed, group):
        pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type(typed, delay=12); pg.wait_for_timeout(500)
        lab = pg.evaluate("(g)=>{let on=false; for(const e of document.getElementById('sug').children){ if(e.tagName==='H5') on=e.textContent.trim()===g; else if(on && e.matches('.opt')){ const t=e.innerText.replace(/\\s+/g,' ').trim(); e.dispatchEvent(new MouseEvent('mousedown',{bubbles:true,cancelable:true})); return t } } return null}", group); pg.wait_for_timeout(900); return lab
    chain = pg.evaluate("(()=>{const e=document.querySelector('#chains [data-c][aria-current=\"true\"], #chains [data-c].on, #chains [data-c][aria-pressed=\"true\"]'); return e?e.innerText.replace(/\\s+/g,' ').trim():null})()")
    lab = pick('CP-9', 'Statement IDs'); Lf = rows(); chip = T('#fchip'); a = plact(); pc = T('#pcount')
    ok('a statement picked in the search box while a security domain is open is read inside that domain (the count line says "n of m · the domain")', lab and chip and re.search(r'^\d+ of \d+ · ', pc or '', re.I), (lab, chip, pc))
    ok('… when it leaves nothing in that domain, the list is empty and has no Post line', len(Lf) > 0 or (a is None or a['hidden']), (len(Lf), a))
    pg.evaluate("(()=>{const x=document.querySelector('#fchip [data-frm]'); if(x) x.click()})()"); pg.wait_for_timeout(500)
    lab = pick('NIST 800-53', 'Frameworks'); Lf = rows(); chip = T('#fchip'); a = plact(); pc = T('#pcount'); dn = (re.search(r'^\d+ of \d+ · (.+)$', pc or '', re.I) or [None, None])[1]
    ok('a framework picked while a security domain is open: %s PAEs of that domain' % len(Lf), lab and chip and len(Lf) > 0 and dn, (lab, chip, pc))
    ok('NEW · the filtered list has its "Post to Workbench" too', a and not a['hidden'] and a['n'] == 1, a)
    head, opts, toast = post('#plact [data-vpost]'); B = books(); blk = B[0]['blocks'][0] if B else {}; dn0 = pg.evaluate("(()=>{try{const t=document.querySelector('#fchip .fl').innerText.trim(); return t}catch(e){return null}})()")
    ok('NEW · it posts a List block titled "Framework: … · the security domain" holding exactly the PAEs of the list', blk.get('k') == 'list' and str(blk.get('title', '')).startswith('Framework: ') and ' · ' in blk['title'] and blk['title'].lower().endswith((dn or '?').lower()) and sorted(blk['q']['ids']) == sorted(Lf) and B[0]['title'] == blk['title'], (json.dumps(blk)[:200], dn))
    pg.evaluate("(()=>{const x=document.querySelector('#fchip [data-frm]'); if(x) x.click()})()"); pg.wait_for_timeout(500)
    pg.evaluate("(()=>{const x=document.querySelector('[data-selrm=\"all\"]'); if(x) x.click()})()"); pg.wait_for_timeout(700)
    lab = pick('CP-9', 'Statement IDs'); Lf = rows(); a = plact(); pc = T('#pcount')
    ok('with no security domain open, the statement CP-9 lists its PAEs in every domain ("n of 3092 PAEs")', lab and len(Lf) > 0 and re.search(r'of 3,?092 PAEs', pc or '', re.I), (lab, len(Lf), pc))
    head, opts, toast = post('#plact [data-vpost]'); B = books(); blk = B[0]['blocks'][0] if B else {}
    ok('NEW · posted: a List block titled "Statement: …" (no domain in the title) with exactly those PAEs', blk.get('k') == 'list' and str(blk.get('title', '')).startswith('Statement: ') and 'CP-9' in blk['title'] and sorted(blk['q']['ids']) == sorted(Lf) and B[0]['title'] == blk['title'], json.dumps(blk)[:200])
    pg.evaluate("(()=>{const x=document.querySelector('#fchip [data-frm]'); if(x) x.click()})()"); pg.wait_for_timeout(500)
    # a result longer than the list shows (the list shows its first 400)
    search('security'); Ls = rows(); pc = T('#pcount') or ''; nall = int((re.search(r'^(\d+) match', pc, re.I) or [0, 0])[1]); tail = T('#list .empty') or ''
    ok('a long result ("security", no security domain open): %d matches, the list shows its first 400 and says so' % nall, nall > 400 and len(Ls) == 400 and tail == 'Showing first 400 of %d. Refine the search.' % nall, (pc, len(Ls), tail))
    head, opts, toast = post('#plact [data-vpost]'); B = books(); blk = B[0]['blocks'][0] if B else {}
    ok('NEW · its Post holds every match (%d PAEs), not only the 400 on screen; the first 400 are the ones on screen' % nall, blk.get('title') == '“security”' and len(blk['q']['ids']) == nall and len(set(blk['q']['ids'])) == nall and blk['q']['ids'][:400] == Ls and B[0]['title'] == 'security', (blk.get('title'), len(blk.get('q', {}).get('ids', []))))
    # no match
    search('zzqqxx'); a = plact()
    ok('a search with no match: no Post line', len(rows()) == 0 and (a is None or a['hidden']), (len(rows()), a))
    pg.fill('#q', ''); pg.dispatch_event('#q', 'input'); pg.wait_for_timeout(500)

    # ================= 2. Threat Registry =================
    mode('t')
    st = lambda: pg.evaluate("(()=>{const d=document.getElementById('detail'), s=d.querySelector('.tqsel'), r=d.querySelector('section.reg'); return {sel:s?s.innerText.replace(/\\s+/g,' ').trim():null, list:d.querySelectorAll('[data-tqlist]').length, post:[...d.querySelectorAll('[data-vpost]')].map(b=>b.dataset.vpost), reg:!!r, head:r?r.querySelector('#rg-h').innerText.trim():null, groups:r?[...r.querySelectorAll('.rg')].map(g=>[g.querySelector('h5').innerText.trim(), +g.querySelector('.cnt').innerText, g.querySelectorAll('.th').length, g.querySelector('h5').className, getComputedStyle(g.querySelector('h5')).color, (g.querySelector('.fam')||{innerText:''}).innerText.trim(), g.querySelector('.fam')?getComputedStyle(g.querySelector('.fam')).color:'', !!g.querySelector('.more')]):[], map:!!d.querySelector('table.map'), crumbs:!!d.querySelector('nav.crumbs'), h:d.querySelector('h3.req')?d.querySelector('h3.req').innerText.trim():null}})()")
    col = lambda c: pg.evaluate("(c)=>{const s=document.createElement('span'); s.className=c; document.body.appendChild(s); const v=getComputedStyle(s).color; s.remove(); return v}", c)
    GOLD, BLUE, RED = col('c-gold'), col('c-blue'), col('c-red')
    s0 = st()
    ok('Threat Registry, no refinement: the map, no "Refined to" line, no list under the map, no Post: as before', s0['map'] and s0['sel'] is None and not s0['reg'] and s0['list'] == 0 and s0['post'] == [], s0)
    search(W); s1 = st()
    ok('the word in the search box refines the map: "Refined to 50 · Words %s"' % W, s1['sel'] and s1['sel'].lower().startswith('refined to 50') and W in s1['sel'] and s1['map'], s1['sel'])
    ok('NEW · the line carries "See the list ↓" and "Post to Workbench" after "Clear all"', s1['list'] == 1 and s1['post'] == ['tqset'] and re.search(r'Clear all\s*See the list ↓\s*Post to Workbench$', s1['sel'] or ''), (s1['sel'], s1['post']))
    G = s1['groups']
    ok('NEW · under the map: "Threat Registry · grouped by target", the 50 threats in %d targets (the counts add up to 50)' % len(G), s1['reg'] and (s1['head'] or '').lower() == 'threat registry · grouped by target' and len(G) == 17 and sum(g[1] for g in G) == 50, (s1['head'], len(G), sum(g[1] for g in G)))
    ok('NEW · a group of 6 or fewer shows all its threats, a longer one its first 5 and "Show all N"', all((g[2] == g[1] and not g[7]) if g[1] <= 6 else (g[2] == 5 and g[7]) for g in G), [(g[0], g[1], g[2], g[7]) for g in G][:6])
    ok('NEW · every target name is in its USM colour: gold, or blue for a security element; the group name at the right in the same colour', all(g[4] in (GOLD, BLUE) and g[3] in ('c-gold', 'c-blue') and g[6] == g[4] for g in G) and any(g[4] == GOLD for g in G), [(g[0], g[3], g[4], g[6]) for g in G][:4])
    y0 = pg.evaluate("document.getElementById('rg-h').getBoundingClientRect().top"); pg.click('#detail [data-tqlist]'); pg.wait_for_timeout(500)
    y1 = pg.evaluate("document.getElementById('rg-h').getBoundingClientRect().top"); hb = pg.evaluate("(()=>{const h=document.querySelector('#detail .phead'); return h?h.getBoundingClientRect().bottom:0})()")
    ok('NEW · "See the list ↓" brings the list into view, its title just under the head of the page', y0 > 900 and hb <= y1 < 300, (y0, y1, hb))
    more = pg.evaluate("(()=>{const b=document.querySelector('#detail .reg .more'); if(!b) return null; const g=b.closest('.rg'), n=+g.querySelector('.cnt').innerText, k=b.dataset.more; b.click(); return [k,n]})()"); pg.wait_for_timeout(600)
    g1 = [g for g in st()['groups'] if g[1] == more[1]] if more else []
    ok('NEW · "Show all N" opens the whole group', more and any(g[2] == g[1] and not g[7] for g in g1), (more, g1[:2]))
    first = pg.evaluate("(()=>{const r=document.querySelector('#detail .reg .th[data-open]'); const id=r.dataset.open; r.click(); return id})()"); pg.wait_for_timeout(900)
    pae = pg.evaluate("(()=>{const d=document.getElementById('detail'); return {back:(d.querySelector('[data-go=\"back\"]')||{innerText:''}).innerText.trim(), pid:(d.querySelector('.pid')||{innerText:''}).innerText.replace(/\\s+/g,''), nav:(d.querySelector('.hnav .hpos')||{innerText:''}).innerText.replace(/\\s+/g,' ').trim(), prev:!!d.querySelector('.hnav [title=\"Previous threat\"]'), next:!!d.querySelector('.hnav [title=\"Next threat\"]')}})()")
    ok('NEW · a row of the list opens its PAE, with "← Back to threat Registry" and the pager "1 / 50" (Previous threat, Next threat)', first and first.replace('PAE-', '') in pae['pid'] and pae['back'] == '← Back to threat Registry' and pae['nav'] == '1 / 50' and pae['prev'] and pae['next'], (first, pae))
    nxt = pg.evaluate("(()=>{const b=document.querySelector('#detail .hnav [title=\"Next threat\"]'); if(b){b.click(); return true} return false})()"); pg.wait_for_timeout(700); pos2 = T('#detail .hnav .hpos')
    pid2 = pg.evaluate("(document.querySelector('#detail .pid')||{innerText:''}).innerText.replace(/\\s+/g,'')")
    pg.evaluate("(()=>{const b=document.querySelector('#detail [data-go=\"back\"]'); if(b) b.click()})()"); pg.wait_for_timeout(800); s2 = st()
    order = pg.evaluate("[...document.querySelectorAll('#detail .reg .th[data-open]')].map(r=>r.dataset.open)")
    ok('NEW · "Next threat" on the PAE page goes to the second threat of the list, "2 / 50" (the arrows follow the list)', nxt and len(order) > 1 and order[1].replace('PAE-', '') in pid2 and pos2 == '2 / 50', (pid2, pos2, order[:3]))
    ok('"Back" returns to the refined map with its list', s2['map'] and s2['reg'] and (s2['sel'] or '').lower().startswith('refined to 50'), s2['sel'])
    n0 = len(books()); pg.evaluate("document.getElementById('detail').scrollTop=0"); head, opts, toast = post('#detail .tqsel [data-vpost]'); B = books(); blk = B[0]['blocks'][0] if B else {}
    ok('NEW · "Post to Workbench" on the line posts ONE List block “%s” with the same 50 PAEs as the search of Expressions' % W, head == 'Post this list to the Workbench' and len(B) == n0 + 1 and B[0]['title'] == W and len(B[0]['blocks']) == 1 and blk['k'] == 'list' and blk.get('title') == '“%s”' % W and sorted(blk['q']['ids']) == sorted(L50), (head, json.dumps(blk)[:200]))
    # a second refinement on top of the word
    src = pg.evaluate("(()=>{const b=[...document.querySelectorAll('#detail [data-src]')].find(x=>/^Adversarial/.test(x.innerText.trim())); const n=+(b.innerText.match(/(\\d+)\\s*$/)||[])[1]; b.click(); return n})()"); pg.wait_for_timeout(800); s3 = st()
    ok('with the source "Adversarial" added: "Refined to %s", the list adds up to %s' % (src, src), s3['sel'] and ('refined to %d' % src) in s3['sel'].lower() and s3['reg'] and sum(g[1] for g in s3['groups']) == src, (s3['sel'], sum(g[1] for g in s3['groups'])))
    head, opts, toast = post('#detail .tqsel [data-vpost]'); B = books(); blk = B[0]['blocks'][0]
    ok('NEW · posting it gives a List block titled "Adversarial · “%s”" with %s PAEs, all among the 50' % (W, src), blk.get('title') == 'Adversarial · “%s”' % W and len(blk['q']['ids']) == src and set(blk['q']['ids']) <= set(L50) and B[0]['title'] == 'Adversarial · %s' % W, json.dumps(blk)[:200])
    # a target page keeps its own Post and gets nothing new
    tg = pg.evaluate("(()=>{const b=[...document.querySelectorAll('#targets [data-tgt]')].find(x=>x.dataset.tgt && !x.classList.contains('zero')); b.click(); return b.dataset.tgt})()"); pg.wait_for_timeout(900); s4 = st()
    ok('a target picked while refined: the page is as before (its path with ONE Post for the target, "Refined to N" with no new link, the list by threat class)', s4['crumbs'] and s4['list'] == 0 and s4['post'] == ['tgt|' + tg] and s4['reg'] and (s4['head'] or '').lower() == 'threat registry · grouped by threat class' and not re.search(r'See the list', s4['sel'] or ''), (s4['sel'], s4['post'], s4['head']))
    ok('… the threat class names of that list stay red', s4['groups'] and all(g[4] == RED and g[3] == '' for g in s4['groups']), [(g[0], g[3], g[4]) for g in s4['groups']][:3])
    head, opts, _ = post('#detail nav.crumbs [data-vpost]', to=None)
    ok('… and its Post still reads "Post this target to the Workbench"', head == 'Post this target to the Workbench', head)
    pg.evaluate("(()=>{const b=document.querySelector('#detail [data-go=\"map\"]'); if(b) b.click()})()"); pg.wait_for_timeout(700)
    pg.evaluate("(()=>{const b=document.querySelector('#detail [data-clear]'); if(b) b.click()})()"); pg.wait_for_timeout(800); s5 = st()
    ok('"Clear all": the plain map again, no line, no list, no Post', s5['map'] and s5['sel'] is None and not s5['reg'] and s5['post'] == [] and s5['list'] == 0, s5['sel'])
    # a refinement with no word: the same line and list
    src = pg.evaluate("(()=>{const b=[...document.querySelectorAll('#detail [data-src]')].find(x=>/^Accidental/.test(x.innerText.trim())); const n=+(b.innerText.match(/(\\d+)\\s*$/)||[])[1]; b.click(); return n})()"); pg.wait_for_timeout(900); s6 = st()
    ok('NEW · a refinement without a word (source "Accidental", %s threats): the same line with the two links, and the list by target adding up to %s' % (src, src), s6['list'] == 1 and s6['post'] == ['tqset'] and s6['reg'] and sum(g[1] for g in s6['groups']) == src and all(g[2] <= max(6, 5) for g in s6['groups']), (s6['sel'], sum(g[1] for g in s6['groups'])))
    head, opts, toast = post('#detail .tqsel [data-vpost]'); B = books(); blk = B[0]['blocks'][0]
    ok('NEW · it posts a List block "Accidental" with %s PAEs' % src, blk.get('title') == 'Accidental' and len(blk['q']['ids']) == src and B[0]['title'] == 'Accidental', json.dumps(blk)[:160])
    # the box of the left panel narrows the refined set too: the title of the posted list names its words
    pg.click('#vq-in'); pg.fill('#vq-in', ''); pg.keyboard.type('backup', delay=12); pg.keyboard.press('Enter'); pg.wait_for_timeout(1800); s6b = st()
    mm = re.search(r'refined to (\d+)', s6b['sel'] or '', re.I); nbk = int(mm.group(1)) if mm else -1
    head, opts, toast = post('#detail .tqsel [data-vpost]') if s6b['post'] == ['tqset'] else (None, None, None); B = books(); blk = B[0]['blocks'][0]
    ok('NEW · narrowed further by the box of the left panel ("backup"): "Refined to %d", the list adds up to %d, and it posts a List block titled "Accidental · “backup”" with those PAEs' % (nbk, nbk), 0 < nbk < src and sum(g[1] for g in s6b['groups']) == nbk and blk.get('title') == 'Accidental · “backup”' and len(blk['q']['ids']) == nbk and B[0]['title'] == 'Accidental · backup', (s6b['sel'], blk.get('title'), len(blk['q']['ids']), B[0]['title']))
    pg.click('#vq-in'); pg.fill('#vq-in', ''); pg.keyboard.press('Enter'); pg.wait_for_timeout(1200); s6c = st()
    ok('… the box emptied: "Refined to %s" again' % src, (s6c['sel'] or '').lower().startswith('refined to %s ' % src), s6c['sel'])
    # a threat class page: the correction of the colour
    pg.evaluate("(()=>{const b=document.querySelector('#detail [data-clear]'); if(b) b.click()})()"); pg.wait_for_timeout(700)
    pg.evaluate("(()=>{const b=document.querySelector('#classes [data-thr]:not([data-thr=\"\"])'); b.click()})()"); pg.wait_for_timeout(1000); s7 = st()
    ok('NEW (the correction) · a threat class page: its list "grouped by target" writes the target names in gold or blue (they were red)', s7['reg'] and (s7['head'] or '').lower() == 'threat registry · grouped by target' and s7['groups'] and all(g[4] in (GOLD, BLUE) for g in s7['groups']) and s7['list'] == 0 and len(s7['post']) == 1 and s7['post'][0].startswith('thr|'), [(g[0], g[4]) for g in s7['groups']][:3])
    cell = pg.evaluate("(()=>{const b=document.querySelector('#detail [data-pick-tgt]'); if(b){b.click(); return b.dataset.pickTgt} return null})()"); pg.wait_for_timeout(1000); s8 = st()
    ok('a cell page (a target and a threat class): as before, the list "grouped by Gold value", one Post for the cell', cell and (s8['head'] or '').lower() == 'threat registry · grouped by gold value' and len(s8['post']) == 1 and s8['post'][0].startswith('cell|') and s8['list'] == 0 and all(g[3] == '' for g in s8['groups']), (s8['head'], s8['post']))
    pg.evaluate("(()=>{const b=document.querySelector('#detail [data-go=\"map\"]'); if(b) b.click()})()"); pg.wait_for_timeout(700)

    # ================= the notebook: what the posted list looks like and exports =================
    mode('w'); pg.wait_for_timeout(600)
    B = books(); nb = [b for b in B if b['title'] == W and len(b['blocks']) == 1 and b['blocks'][0].get('title') == '“%s”' % W and len(b['blocks'][0]['q']['ids']) == 50]
    ok('the notebooks made by the posts are in the Workbench store (%d notebooks; the one of the Threat Registry is named "%s" with one List block)' % (len(B), W), len(nb) >= 1, [(b['title'], len(b['blocks'])) for b in B])
    fold = pg.evaluate("(()=>{const f=document.querySelector('[data-wb-fold=\"nb\"]'); if(!f) return null; if(f.getAttribute('aria-expanded')!=='true') f.click(); return true})()"); pg.wait_for_timeout(500)
    opened = pg.evaluate("(id)=>{const e=document.querySelector('[data-wb-open=\"'+id+'\"]'); if(e){e.click(); return e.innerText.replace(/\\s+/g,' ').trim()} return null}", nb[0]['id'] if nb else ''); pg.wait_for_timeout(900)
    hd = T('#detail .wb-bht'); cr = T('#detail .crumbs')
    ok('the box "Notebooks" lists them; the notebook "%s" opens ("%s", 1 block, the date)' % (W, W), fold and opened and opened.startswith(W) and '1 block' in opened, (fold, opened))
    ok('NEW · in the Workbench the block reads: List “%s” 50 PAEs · every industry' % W, hd and hd.lower().startswith('list “%s” 50 paes · every industry' % W), hd)
    RD = "[...document.querySelectorAll('#detail .wb-list .wb-pr[data-wb-read]')].map(e=>e.dataset.wbRead.replace('pae|',''))"
    listed = pg.evaluate(RD); more = pg.evaluate("(()=>{const b=document.querySelector('#detail .wb-list [data-wb-more]'); if(b){const t=b.innerText.trim(); b.click(); return t} return null})()"); pg.wait_for_timeout(600); allr = pg.evaluate(RD)
    ok('… it shows its first 8 PAEs and the link "all 50"; the link shows the 50, the same PAEs as the list of the Threat Registry', len(listed) == 8 and more == 'all 50' and len(allr) == 50 and sorted(allr) == sorted(nb[0]['blocks'][0]['q']['ids']) if nb else False, (len(listed), more, len(allr)))
    ex = pg.evaluate("(()=>{window.__DL=null; const b=document.querySelector('[data-wb-act=\"export\"]'); if(b){b.click(); return true} return false})()"); pg.wait_for_timeout(700)
    dl = pg.evaluate("window.__DL?{f:window.__DL.filename, n:new Set(window.__DL.data.match(/PAE-[A-Z]{2}-\\d{4}/g)||[]).size, h:(window.__DL.data.match(/^### .*$/m)||[''])[0]}:null")
    ok('NEW · Export gives the notebook as Markdown with the heading "### “%s” (50 PAEs)" and the 50 PAEs' % W, ex and dl and dl['n'] == 50 and dl['h'] == '### “%s” (50 PAEs)' % W, dl)

    # ================= 5. the other places that post =================
    mode('x'); search(W)
    head, opts, _ = post('#detail [data-vpost^=\"pae|\"]', to=None); ok('a PAE page: "Post this PAE to the Workbench", as before', head == 'Post this PAE to the Workbench', head)
    mode('g'); pg.wait_for_timeout(800)
    pg.evaluate("(()=>{const b=document.querySelector('[data-gk^=\"C:\"]'); if(b) b.click()})()"); pg.wait_for_timeout(1500)
    gp = pg.evaluate("[...document.querySelectorAll('#detail [data-vpost]')].filter(e=>e.offsetParent).map(b=>b.dataset.vpost)")
    if gp: head, opts, _ = post('#detail [data-vpost]', to=None)
    ok('a Graph node (a security domain): its Post reads "Post this security domain to the Workbench", as before', gp and gp[0].startswith('chain|') and head == 'Post this security domain to the Workbench', (gp, head))
    mode('th'); pg.wait_for_timeout(900)
    pg.evaluate("(()=>{const b=document.querySelector('#th-tree [data-th]'); if(b) b.click()})()"); pg.wait_for_timeout(1500)
    tp = pg.evaluate("[...document.querySelectorAll('[data-vpost]')].filter(e=>e.offsetParent).map(b=>b.dataset.vpost)")
    if tp: head, opts, _ = post("[data-vpost='']", to=None)
    ok('a white paper: its Post reads "Post this passage to the Workbench", as before', tp == [''] and head == 'Post this passage to the Workbench', (tp, head))
    ok('no page error in the English run', not pg.errs, pg.errs[:3])

    # ================= 4. Japanese =================
    pg.evaluate("localStorage.setItem('usm-lang','ja')"); R.reload(pg); mode('x'); search(W)
    a = plact(); ok('Japanese · Expressions: the Post line reads ワークベンチに投稿', a and a['text'] == 'ワークベンチに投稿', a)
    head, opts, _ = post('#plact [data-vpost]', to=None); ok('NEW · Japanese · its menu reads このリストをワークベンチに投稿', head == 'このリストをワークベンチに投稿', head)
    mode('t'); search(W); s9 = st()
    ok('NEW · Japanese · Threat Registry: the line ends リストを見る ↓ ワークベンチに投稿, the list is 脅威レジストリ · 対象別', re.search(r'リストを見る ↓\s*ワークベンチに投稿$', s9['sel'] or '') and (s9['head'] or '') == '脅威レジストリ · 対象別' and sum(g[1] for g in s9['groups']) == 50, (s9['sel'], s9['head']))
    en_left = pg.evaluate("[...document.querySelectorAll('#detail .tqsel button, #plact button')].map(b=>b.innerText.trim()).filter(t=>/[A-Za-z]{4,}/.test(t) && !/encryption/.test(t))")
    ok('Japanese · no English left on the two new links', not en_left, en_left)
    pg.evaluate("localStorage.setItem('usm-lang','en')")
    ok('no page error in the Japanese run', not pg.errs, pg.errs[:3])
    R.close()
bad = [n for n, c in res if not c]
print('%d of %d passed' % (len(res) - len(bad), len(res)) + (' · FAILED: ' + ' | '.join(b[:70] for b in bad) if bad else ''))
sys.exit(1 if bad else 0)

"""t_k702b.py (v702): the two new posts on the seats of a team, and the one protection that comes with them.
   A. the lead of Team 1 posts the refined list of the Threat Registry: the notebook reaches the team's document in the shared storage (wb/T1);
   B. a member of Team 1 posts the result of a search in Expressions: it reaches that member's own document (wb/T1__device);
   C. the protection: the notebooks of a seat in a team are saved together in ONE stored document (256 KiB at most). With notebooks filled
      to 195,000 bytes, a list of 800 PAEs is NOT posted and the menu says why; a list of 50 PAEs still fits and is posted; the stored
      document stays under 256 KiB; the same menu in Japanese;
   D. the trainer (in no team) with the same notebooks: no limit, the long list is posted.
   usage: [NAV_HTML=/path/page.html] python3 t_k702b.py      (on v701 every check marked NEW fails)"""
import sys, json, re; sys.path.insert(0, '/home/claude/tests')
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
W = 'encryption'; res = []
def ok(name, cond, info=''):
    res.append((name, bool(cond))); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:700]), flush=True)
TX = "(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\s+/g,' ').trim():null}"
def T(pg, sel): return pg.evaluate(TX, sel)
def mode(pg, m): pg.evaluate("(b)=>document.getElementById(b).click()", {'x': 'm-chains', 't': 'm-threats', 'w': 'm-work'}[m]); pg.wait_for_timeout(800)
def search(pg, word): pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type(word, delay=12); pg.wait_for_timeout(450); pg.keyboard.press('Enter'); pg.wait_for_timeout(1000)
def wb(pg): return pg.evaluate("(()=>{try{return JSON.parse(localStorage.getItem('usm-wb')||'{}').books||[]}catch(e){return []}})()")
def rows(pg): return pg.evaluate("[...document.querySelectorAll('#list .row[data-p]')].map(r=>r.dataset.p)")
def menu(pg, sel):
    """open the Post menu of the button sel; return its title, its note, its choices"""
    pg.evaluate("document.querySelectorAll('.vp-toast,.wb-toast').forEach(e=>e.remove())")
    pg.evaluate("(s)=>document.querySelector(s).click()", sel); pg.wait_for_timeout(400)
    return T(pg, '#vpmenu .vp-h'), T(pg, '#vpmenu .vp-n'), pg.evaluate("[...document.querySelectorAll('#vpmenu [data-vp]')].map(b=>b.dataset.vp)")
def choose_new(pg): pg.evaluate("document.querySelector('#vpmenu [data-vp=\"new\"]').click()"); pg.wait_for_timeout(600); t = T(pg, '.vp-toast'); pg.evaluate("document.querySelectorAll('.vp-toast').forEach(e=>e.remove())"); return t
def close_menu(pg): pg.keyboard.press('Escape'); pg.wait_for_timeout(200); pg.evaluate("(()=>{const m=document.getElementById('vpmenu'); if(m&&!m.hidden) document.body.click()})()"); pg.wait_for_timeout(200)
def nosel(pg): pg.evaluate("(()=>{const x=document.querySelector('[data-selrm=\"all\"]'); if(x) x.click()})()"); pg.wait_for_timeout(600)
def listof(doc, title): return [b for b in ((doc or {}).get('books') or []) if b.get('title') == title and b.get('blocks') and b['blocks'][0].get('k') == 'list']
FILL = """(n)=>{ const s=JSON.parse(localStorage.getItem('usm-wb')||'{"books":[]}'); const sz=o=>new Blob([JSON.stringify(o)]).size;
  s.books=(s.books||[]).filter(b=>b.id!=='fill1'); const nb={id:'fill1',title:'FILL',blocks:[{id:'f1',k:'note',text:''}]}; s.books.push(nb);
  nb.blocks[0].text='x'.repeat(Math.max(0, n-sz(s.books))); localStorage.setItem('usm-wb', JSON.stringify(s)); return sz(s.books) }"""
SZ = "(()=>new Blob([JSON.stringify((JSON.parse(localStorage.getItem('usm-wb')||'{}').books)||[])]).size)()"
FULL_H = 'This list does not fit in your notebooks'
FULL_N = 'The notebooks of a team are saved together, and yours are nearly full. In the Workbench, delete a list or a notebook you no longer need, or narrow this list. Then post again.'
with sync_playwright() as p:
    R, tr, a, m = room(p)
    build = tr.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"); print('build', build, flush=True)
    errs = {}
    for name, pg in (('trainer', tr), ('lead', a), ('member', m)):
        errs[name] = []; pg.on('pageerror', lambda e, n=name: errs[n].append(str(e)[:200]))
    role = lambda pg: pg.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')")
    print('   lead:', role(a)[:90], '| member:', role(m)[:90], flush=True)

    # ---------------- A. the lead: Threat Registry ----------------
    mode(a, 't'); search(a, W); sel = T(a, '#detail .tqsel') or ''
    ok('lead of Team 1 · Threat Registry refined by "%s": the line reads "Refined to 50 … See the list ↓ Post to Workbench"' % W, sel.lower().startswith('refined to 50') and sel.endswith('See the list ↓ Post to Workbench'), sel)
    h, n, opts = menu(a, '#detail .tqsel [data-vpost]'); n0 = len(wb(a))
    ok('NEW · lead · the menu reads "Post this list to the Workbench" and offers a new notebook', h == 'Post this list to the Workbench' and 'new' in opts, (h, opts))
    toast = choose_new(a); a.wait_for_timeout(1800); R.sync(900); R.sync(900)
    d = R.store.get('wb/T1') or {}; L = listof(d, W)
    ok('NEW · lead · posted: "Posted to “%s”", one more notebook in this browser' % W, (toast or '').startswith('Posted to “%s”' % W) and len(wb(a)) == n0 + 1, (toast, n0, len(wb(a))))
    ok('NEW · lead · the notebook is in the team\'s document of the shared storage (wb/T1): a List block “%s” with 50 PAEs' % W, len(L) == 1 and L[0]['blocks'][0].get('title') == '“%s”' % W and len(L[0]['blocks'][0]['q']['ids']) == 50, ([b.get('title') for b in d.get('books', [])], sorted(R.store)[:12]))
    ids_lead = sorted(L[0]['blocks'][0]['q']['ids']) if L else []

    # ---------------- B. a member: Expressions ----------------
    mode(m, 'x'); nosel(m); search(m, W); Lm = rows(m)
    ok('member of Team 1 · Expressions, the search "%s" lists 50 PAEs with "Post to Workbench" under the count' % W, len(Lm) == 50 and m.evaluate("(()=>{const e=document.getElementById('plact'); return !!e && !e.hidden && e.querySelectorAll('[data-vpost=\"xlist\"]').length===1})()"), len(Lm))
    h, n, opts = menu(m, '#plact [data-vpost]'); toast = choose_new(m); m.wait_for_timeout(1800); R.sync(900); R.sync(900)
    mk = [k for k in R.store if k.startswith('wb/T1__')]; dm = R.store.get(mk[0]) if mk else {}; L = listof(dm, W)
    ok('NEW · member · posted, and the notebook is in the member\'s own document of the shared storage (wb/T1__device): a List block with the same 50 PAEs as the lead\'s', (toast or '').startswith('Posted to “%s”' % W) and len(mk) == 1 and len(L) == 1 and sorted(L[0]['blocks'][0]['q']['ids']) == ids_lead == sorted(Lm), (toast, mk, [b.get('title') for b in (dm or {}).get('books', [])]))
    ok('… the team\'s document (wb/T1) is not touched by the member\'s post', len(listof(R.store.get('wb/T1'), W)) == 1, [b.get('title') for b in (R.store.get('wb/T1') or {}).get('books', [])])

    # ---------------- C. the protection (member) ----------------
    def fill(pg, n=195000):
        """fill the notebooks of this seat to n bytes through the page itself: a new notebook "FILL", one note, a long text"""
        mode(pg, 'w'); pg.evaluate("document.querySelector('[data-wb-act=\"new\"]').click()"); pg.wait_for_timeout(500)
        pg.fill('#wb-title', 'FILL'); pg.keyboard.press('Tab'); pg.wait_for_timeout(700)
        pg.evaluate("document.querySelector('[data-wb-act=\"add-note\"]').click()"); pg.wait_for_timeout(900); size0 = pg.evaluate(SZ)
        pg.evaluate("(k)=>{const t=[...document.querySelectorAll('textarea.wb-note[data-wb-text]')].pop(); t.value='x'.repeat(k); t.dispatchEvent(new Event('input',{bubbles:true}))}", n - size0); pg.wait_for_timeout(1500); R.sync(900); R.sync(900)
        return size0, pg.evaluate(SZ), any(b.get('title') == 'FILL' for b in wb(pg))
    size0, size1, kept = fill(m); dm = R.store.get(mk[0]) if mk else {}; st0 = len(json.dumps(dm, ensure_ascii=False, separators=(',', ':')).encode('utf8'))
    ok('member · notebooks filled to 195,000 bytes for the test, through the page (a notebook "FILL" with one long note); the member\'s stored document follows (%d bytes)' % st0, size1 == 195000 and kept and 195000 < st0 < 262144 and any(b.get('title') == 'FILL' for b in (dm or {}).get('books', [])), (size0, size1, kept, st0))
    mode(m, 'x'); nosel(m); search(m, 'security'); pc = T(m, '#pcount') or ''; nall = int((re.search(r'^(\d+) match', pc, re.I) or [0, 0])[1]); before = json.dumps(wb(m), sort_keys=True)
    h, n, opts = menu(m, '#plact [data-vpost]'); toast = T(m, '.vp-toast')
    ok('NEW · member · the list "security" (%d PAEs, about %d KB) would take the notebooks past 200,000 bytes: the menu reads "%s"' % (nall, round(nall * 14 / 1024), FULL_H), nall > 700 and h == FULL_H, (pc, h))
    ok('NEW · … and says what to do: "%s"' % FULL_N, n == FULL_N, n)
    ok('NEW · … it offers no notebook to post into, posts nothing and shows no "Posted" message; the notebooks are as they were', opts == [] and not toast and json.dumps(wb(m), sort_keys=True) == before, (opts, toast))
    close_menu(m); hid = m.evaluate("document.getElementById('vpmenu').hidden")
    ok('… the menu closes like any other', hid, hid)
    # Japanese
    m.evaluate("document.getElementById('langbtn').click()"); m.wait_for_timeout(2200); mode(m, 'x'); nosel(m); search(m, 'security')
    h, n, opts = menu(m, '#plact [data-vpost]')
    ok('NEW · member · Japanese: the same menu reads このリストはノートブックに入りきりません, with no English left in its note', h == 'このリストはノートブックに入りきりません' and n and not re.search(r'[A-Za-z]{3,}', n) and opts == [], (h, n))
    close_menu(m); m.evaluate("document.getElementById('langbtn').click()"); m.wait_for_timeout(2200); mode(m, 'x'); nosel(m)
    # a short list still fits
    search(m, W); h, n, opts = menu(m, '#plact [data-vpost]')
    ok('NEW · member · a list of 50 PAEs still fits: the menu is the usual one ("Post this list to the Workbench")', h == 'Post this list to the Workbench' and 'new' in opts, (h, opts))
    toast = choose_new(m); m.wait_for_timeout(1800); R.sync(900); R.sync(900); dm = R.store.get(mk[0]) if mk else {}; size2 = m.evaluate(SZ); stored = len(json.dumps(dm, ensure_ascii=False, separators=(',', ':')).encode('utf8'))
    ok('NEW · … it is posted; the member\'s notebooks are %d bytes and the document in the shared storage %d bytes, under the 262,144 of the platform' % (size2, stored), (toast or '').startswith('Posted to') and 195000 < size2 <= 200000 and len(listof(dm, W)) == 2 and stored < 262144, (toast, size2, stored, [b.get('title') for b in (dm or {}).get('books', [])]))
    # the registry's Post is protected the same way
    mode(m, 't'); search(m, 'security'); sel = T(m, '#detail .tqsel') or ''; nref = int((re.search(r'refined to (\d+)', sel, re.I) or [0, 0])[1])
    h, n, opts = menu(m, '#detail .tqsel [data-vpost]')
    ok('NEW · member · Threat Registry refined by "security" (%d threats): its Post answers the same way' % nref, nref > 700 and h == FULL_H and n == FULL_N and opts == [], (sel[:80], h))
    close_menu(m)
    # the posts that existed before v702 are not concerned
    first = m.evaluate("(()=>{const r=document.querySelector('#detail .reg .th[data-open]'); const id=r.dataset.open; r.click(); return id})()"); m.wait_for_timeout(900)
    h, n, opts = menu(m, '#detail [data-vpost^=\"pae|\"]')
    ok('member · a PAE page posts as before, full notebooks or not ("Post this PAE to the Workbench")', h == 'Post this PAE to the Workbench' and 'new' in opts, (first, h, opts))
    close_menu(m)

    # ---------------- C2. the protection (lead) ----------------
    size0, size1, kept = fill(a)
    print('   lead after the fill:', size0, size1, kept, '|', role(a)[:80], flush=True)
    if True:
        mode(a, 'x'); nosel(a); search(a, 'security'); h, n, opts = menu(a, '#plact [data-vpost]')
        ok('NEW · lead · with notebooks filled the same way (%d bytes), the list "security" is not posted and the menu says why' % size1, size1 == 195000 and kept and h == FULL_H and n == FULL_N and opts == [], (size1, h, opts))
        close_menu(a)

    # ---------------- D. the trainer: no team, no limit ----------------
    size0, size1, kept = fill(tr)
    mode(tr, 'x'); nosel(tr); search(tr, 'security'); h, n, opts = menu(tr, '#plact [data-vpost]')
    ok('trainer (in no team) · the same filled notebooks (%d bytes): the menu is the usual one' % size1, size1 == 195000 and h == 'Post this list to the Workbench' and 'new' in opts, (size1, h, opts))
    toast = choose_new(tr); B = wb(tr); nb = [b for b in B if b.get('title') == 'security']
    ok('NEW · trainer · the long list is posted (%d PAEs): no limit for a seat that saves no team document' % (len(nb[0]['blocks'][0]['q']['ids']) if nb else 0), (toast or '').startswith('Posted to “security”') and nb and len(nb[0]['blocks'][0]['q']['ids']) == nall, (toast, [b.get('title') for b in B]))
    wr = [w for w in R.writes if w[0] == 'trainer' and w[1].startswith('wb/')]
    ok('trainer · nothing of the trainer\'s notebooks is written to the shared storage (as before)', not wr, wr[:4])
    for name in errs: ok('no page error on the page of the %s' % name, not errs[name], errs[name][:2])
    R.close()
bad = [n for n, c in res if not c]
print('%d of %d passed' % (len(res) - len(bad), len(res)) + (' · FAILED: ' + ' | '.join(x[:80] for x in bad) if bad else ''))
sys.exit(1 if bad else 0)

"""probe703e.py (7 Dec 2026): the box of the left panel also takes a QUESTION ("Find, or ask"). When a question narrows the list, v703's Post
   line comes too: what does it post, and how is it titled? Expressions and the Threat Registry. The trainer.
   usage: [NAV_HTML=/path/page.html] python3 probe703e.py"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
from seats import *
res = []
def ok(name, cond, info=''):
    res.append((name, bool(cond))); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:600]), flush=True)
TX = "(s)=>{const e=document.querySelector(s); return e?e.innerText.replace(/\\s+/g,' ').trim():null}"
QS = ['how many security acts for ransomware', 'which threats for personal data', 'how many threats', 'what assets']
with sync_playwright() as p:
    R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900); Tq = lambda sel: pg.evaluate(TX, sel)
    print('build', pg.evaluate("(document.documentElement.innerHTML.match(/build (v\\d+)/)||[])[1]"), flush=True)
    books = lambda: pg.evaluate("(()=>{try{return JSON.parse(localStorage.getItem('usm-wb')||'{}').books||[]}catch(e){return []}})()")
    rows = lambda: pg.evaluate("[...document.querySelectorAll('#list .row[data-p]')].map(r=>r.dataset.p)")
    def box(word): pg.click('#vq-in'); pg.fill('#vq-in', ''); pg.keyboard.type(word, delay=6); pg.wait_for_timeout(1600)
    def post(sel):
        pg.evaluate("document.querySelectorAll('.vp-toast,.wb-toast').forEach(e=>e.remove())"); pg.evaluate("(s)=>document.querySelector(s).click()", sel); pg.wait_for_timeout(350)
        head = Tq('#vpmenu .vp-h'); pg.evaluate("document.querySelector('#vpmenu [data-vp=\"new\"]').click()"); pg.wait_for_timeout(500); pg.evaluate("document.querySelectorAll('.vp-toast').forEach(e=>e.remove())"); return head
    # Expressions
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(700)
    dom = pg.evaluate("(()=>{const b=document.querySelector('#chains [data-c]'); b.click(); return b.querySelector('.t').innerText.trim()})()"); pg.wait_for_timeout(800); n0 = len(rows())
    Q = None
    for q in QS:
        box(q); vn = Tq('#vq-n') or ''; L = rows()
        print('   Expressions · %r -> count "%s", %d rows of %d, answer panel: %s' % (q, vn, len(L), n0, (Tq('#vq-ans') or '')[:90]), flush=True)
        if re.match(r'\d+ PAEs?$', vn) and 0 < len(L) < n0: Q = q; break
    ok('Expressions: a question in the box of the left panel ("%s") narrows the list of the domain (%d of %d) and the list has its "Post to Workbench"' % (Q, len(L), n0), Q and pg.evaluate("(()=>{const e=document.getElementById('plact'); return !!e && !e.hidden && e.querySelectorAll('[data-vpost]').length===1})()"), (Q, vn))
    if Q:
        head = post('#plact [data-vpost]'); B = books(); blk = B[0]['blocks'][0] if B else {}
        ok('… it posts ONE List block with exactly the PAEs of the list, titled with the security domain and the question: "%s"' % blk.get('title'), head == 'Post this list to the Workbench' and blk.get('k') == 'list' and sorted(blk['q']['ids']) == sorted(L) and blk.get('title') == '%s · “%s”' % (dom, Q), (head, blk.get('title'), len(blk.get('q', {}).get('ids', [])), len(L)))
    pg.click('#vq-in'); pg.fill('#vq-in', ''); pg.wait_for_timeout(900)
    # Threat Registry
    pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(900); Q2 = None
    for q in QS:
        box(q); vn = Tq('#vq-n') or ''; sel = Tq('#detail .tqsel') or ''
        print('   Threat Registry · %r -> count "%s", line: %s' % (q, vn, sel[:120]), flush=True)
        if re.match(r'\d+ PAEs?$', vn) and sel.lower().startswith('refined to'): Q2 = q; break
    m = re.search(r'refined to (\d+)', (Tq('#detail .tqsel') or ''), re.I); nb = int(m.group(1)) if m else -1
    chips = pg.evaluate("[...document.querySelectorAll('#detail .tqsel .tqc')].map(c=>c.innerText.replace(/\\s+/g,' ').trim())")
    ok('Threat Registry: a question in the box ("%s"): the line reads "Refined to %d · Find <the question> ×" with "See the list ↓" and "Post to Workbench"' % (Q2, nb), Q2 and nb > 0 and len(chips) == 1 and chips[0].lower() == ('find ' + Q2 + ' ×').lower() and (Tq('#detail .tqsel') or '').endswith('Clear all See the list ↓ Post to Workbench'), (chips, Tq('#detail .tqsel')))
    if Q2:
        n1 = len(books()); head = post('#detail .tqsel [data-vpost]'); B = books(); blk = B[0]['blocks'][0]
        ok('… its Post gives a List block with those %d PAEs, titled “%s”' % (nb, Q2), len(B) == n1 + 1 and len(blk['q']['ids']) == nb and blk.get('title') == '“%s”' % Q2, (blk.get('title'), len(blk['q']['ids'])))
        pg.evaluate("document.querySelector('#detail .tqsel [data-rm=\"vq\"]').click()"); pg.wait_for_timeout(900)
        ok('… the × empties the box: the plain map again', Tq('#detail .tqsel') is None and pg.evaluate("document.getElementById('vq-in').value") == '', Tq('#detail .tqsel'))
    ok('no page error', not pg.errs, pg.errs[:3]); R.close()
bad = [n for n, c in res if not c]
print('%d of %d passed' % (len(res) - len(bad), len(res)) + (' · FAILED: ' + ' | '.join(x[:90] for x in bad) if bad else ''))
sys.exit(1 if bad else 0)

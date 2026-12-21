"""census709.py: a census of the colour of every visible piece of text of the main views of the page, to compare two builds piece by piece.
   take(p, page, theme)  -> {view: [[element, text, colour, zone], ...]}   26 views: the nine modes and the BIA, a PAE in Expressions and its
                            matrix, the network of the Graph, a threat class of the Threat Registry, the tabs of Theory, a use case, a game,
                            Build empty, with its example, with the threat selected (its card About), the project (the bank example through
                            Day 3), its board, the BIA of that project.
   diff(A, B)            -> (pieces compared, [(element, colour in A, colour in B, view, text)], stretches whose texts differ)
   The colour is the fill for a text of a drawing, the colour otherwise. The words beside a tagged number (span or tspan usm-kw, which has
   no box of its own) are read through their text.  usage as a script: census709.py PAGE OUT.json [dark|light]"""
import sys, json, re, os, difflib; sys.path.insert(0, '/home/claude/tests')
_argv = sys.argv; src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")]); sys.argv = _argv
import seats as _s
GRAB = """()=>{const out=[]; const visT=(n)=>{const r=document.createRange(); r.selectNodeContents(n); const b=r.getBoundingClientRect(); return b.width>0&&b.height>0};
  const w=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while((n=w.nextNode())){ const t=n.nodeValue.replace(/\\s+/g,' ').trim(); if(!t) continue; const e=n.parentElement; if(!e) continue; if(e.closest('script,style,template')) continue; if(!visT(n)) continue;
    const cs=getComputedStyle(e); if(cs.visibility==='hidden') continue; const svg=e instanceof SVGElement; const par=e.classList.contains('usm-kw')&&e.parentElement?e.parentElement:null;
    const cls=(x)=>x.tagName.toLowerCase()+'.'+((x.getAttribute('class')||'').trim().split(/\\s+/).filter(c=>!/^usm-k$|^k-[grbo]$|^k-num$|^usm-act$|^usm-cb$/.test(c)).join('.'));
    out.push([((par?cls(par)+' > ':'')+cls(e)).slice(0,70), t.slice(0,60), svg?cs.fill:cs.color, (e.closest('[id]')||{}).id||'', !!e.closest('h1,h2,h3,h4,h5,h6,.layer-h,.fam-h,.ggh,.rg-h,.wb-gh-r,.wb-gh-b,.bia-t th,.map thead .fam,.map tr.gh')]) }
  return out}"""
def take(p, page, theme='dark', lang='en', log=None):
    _s.NAV = page; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900); D = {}
    pg.evaluate("([t,l])=>{localStorage.setItem('usm-pae-explorer-theme',t); localStorage.setItem('usm-lang',l); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-chk-open','1'); localStorage.removeItem('usm-build')}", [theme, lang]); R.reload(pg)
    D['_ver'] = pg.evaluate("document.getElementById('usm-ver').textContent").strip()
    def snap(name):
        pg.mouse.move(2, 2); pg.wait_for_timeout(900); D[name] = pg.evaluate(GRAB)
        if log: log('   %s %d' % (name, len(D[name])))
    click = lambda sel: pg.evaluate("(s)=>{const e=document.querySelector(s); if(e){e.click(); return true} return false}", sel)
    byText = lambda scope, txt: pg.evaluate("([s,t])=>{const e=[...document.querySelectorAll(s)].find(e=>e.getBoundingClientRect().width>0&&(e.textContent||'').trim()===t); if(e){e.click(); return true} return false}", [scope, txt])
    mode = lambda m: (pg.evaluate("i=>{const e=document.getElementById(i); if(e) e.click()}", m), pg.wait_for_timeout(1300))
    for m in ('m-chains', 'm-threats', 'm-graph', 'm-theory', 'm-manual', 'm-cases', 'm-games', 'm-bia'): mode(m); snap(m)
    pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(1200); snap('m-work · home')
    mode('m-chains')
    if byText('button', 'Matrix'): snap('m-chains · matrix'); byText('button', 'PAE page'); pg.wait_for_timeout(500)
    mode('m-graph')
    if byText('button', 'Network'): pg.wait_for_timeout(1200); snap('m-graph · network'); byText('button', 'Connections map'); pg.wait_for_timeout(500)
    mode('m-theory')
    for i in range(min(8, pg.evaluate("document.querySelectorAll('#t-theory .th-tabs button').length"))):
        pg.evaluate("i=>document.querySelectorAll('#t-theory .th-tabs button')[i].click()", i); snap('m-theory · tab %d' % i)
    mode('m-cases')
    if click('#t-cases button, #t-cases .card, #t-cases a'): snap('m-cases · first opened')
    mode('m-chains')
    if click('#list .pae, #list [data-pae], .plist button, [data-ggo^="P:"]'): snap('m-chains · a PAE open')
    mode('m-threats')
    if click('#t-threats tbody tr button, #t-threats tbody tr, .map button.vt, [data-tq]'): snap('m-threats · first threat')
    mode('m-games')
    if click('#gmlist button, [data-gm], .gm-card button, .gm-card'): snap('m-games · a game open')
    mode('m-build'); snap('m-build · empty')
    if pg.query_selector('[data-bd-act="ex-pick"]'): click('[data-bd-act="ex-pick"]'); pg.wait_for_timeout(500)
    pg.select_option('#bd-ex', 'l3-data'); pg.wait_for_timeout(1700); snap('m-build · example')
    pt = pg.evaluate("(l)=>{const g=[...document.querySelectorAll('#bdsvg g.bd-n')].find(g=>g.textContent.includes(l)); if(!g) return null; const r=g.getBoundingClientRect(); return [r.x+r.width/2, r.y+r.height/2-8]}", 'Data theft')
    if pt: pg.mouse.click(pt[0], pt[1]); snap('m-build · the threat selected')
    work(pg); pg.wait_for_timeout(500)
    if not pg.query_selector('[data-wkx="pick"]'): work(pg)
    pg.select_option('[data-wkx="pick"]', 'bank|3'); pg.wait_for_timeout(2600); snap('m-work · bank example day 3')
    click('[data-bd-view="board"]'); snap('m-work · board')
    mode('m-bia'); pg.wait_for_timeout(300); snap('m-bia · with the bank example')
    D['_errs'] = pg.errs[:3]; R.close(); return D
def diff(A, B):
    """the pieces are aligned view by view (the version number set aside; the games draw their content at random: what does not align is set aside and counted)"""
    norm = lambda L: [[x[0], re.sub(r'^v7\d\d$', 'vNNN', x[1])] + list(x[2:]) for x in L]; n = 0; ch = []; un = []
    for v in A:
        if v.startswith('_'): continue
        a, b = norm(A[v]), norm(B.get(v) or []); ka, kb = [x[0] + '|' + x[1] for x in a], [x[0] + '|' + x[1] for x in b]
        if ka == kb: pairs = list(zip(a, b))
        else:
            pairs = []
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes():
                if tag == 'equal': pairs += list(zip(a[i1:i2], b[j1:j2]))
                else: un.append((v, [x[1] for x in a[i1:i2]][:3], [x[1] for x in b[j1:j2]][:3]))
        for x, y in pairs:
            n += 1
            if x[2] != y[2]: ch.append((x[0], x[2], y[2], v, x[1], bool(len(x) > 4 and x[4])))
    return n, ch, un
if __name__ == '__main__':
    with sync_playwright() as p:
        D = take(p, sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else 'dark', log=lambda t: print(t, flush=True)); print(D['_ver'], 'views', len(D) - 2, 'page errors', D['_errs'])
    json.dump(D, open(sys.argv[2], 'w'), ensure_ascii=False)

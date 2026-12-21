"""probe710d.py VER: on black, places outside the census: the list "Your PAE, read in order" of the canvas (and with an icon or an arrow selected: its lines highlighted),
   the project (bank example) with an arrow selected. Every tagged number of the blue family: its colour and whether the background behind it is light."""
import sys, json, re, os, collections; sys.path.insert(0, '/home/claude/tests')
VER = sys.argv[1]
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
SCAN = """()=>{const out=[]; const light=(e)=>{let a=e; while(a&&a.nodeType===1){const m=(getComputedStyle(a).backgroundColor.match(/[\\d.]+/g)||[]).map(Number); if(m.length>=3&&(m[3]===undefined||m[3]>0.5)) return (m[0]+m[1]+m[2])/3>128; a=a.parentElement} return false};
  document.querySelectorAll('.usm-k').forEach(k=>{const t=(k.textContent||'').trim(); if(!/^3\\.\\d(\\.\\d)?$/.test(t)) return; const r=k.getBoundingClientRect(); if(!r.width) return; const svg=k instanceof SVGElement;
    const anc=[]; let a=k; for(let i=0;i<3&&a&&a!==document.body;i++,a=a.parentElement) anc.push(a.tagName.toLowerCase()+'.'+((a.getAttribute('class')||'').trim().split(/\\s+/).filter(c=>!/^usm-k$|^k-/.test(c)).join('.')));
    out.push([anc.join(' < ').slice(0,90), svg?getComputedStyle(k).fill:getComputedStyle(k).color, light(k), k.classList.contains('k-num'), !!k.closest('[aria-pressed="true"],[aria-selected="true"],.sc,.cur,.on')]) }); return out}"""
def show(tag, L):
    c = collections.Counter((x[0], x[1], 'LIGHT bg' if x[2] else 'dark bg', 'k-num' if x[3] else 'no k-num', 'in a selected item' if x[4] else '') for x in L)
    bad = [k for k in c if (k[1] == 'rgb(255, 255, 255)' and k[2] == 'LIGHT bg') or (k[1] == 'rgb(0, 0, 255)' and k[2] == 'dark bg')]
    print('==', tag, '· blue-family numbers', len(L), '· kinds', len(c), '· WRONG', len(bad), flush=True)
    for k, n in c.most_common(): print('   ', n, k, '  <<<<<< WRONG' if k in bad else '')
    return bad
with sync_playwright() as p:
    _s.NAV = '/home/claude/site/index_v%s.html' % VER; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900); allbad = []
    pg.evaluate("()=>{localStorage.setItem('usm-pae-explorer-theme','dark'); localStorage.setItem('usm-lang','en'); localStorage.setItem('usm-iss','0'); localStorage.setItem('usm-chk-open','1'); localStorage.removeItem('usm-build')}"); R.reload(pg)
    pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
    if pg.query_selector('[data-bd-act="ex-pick"]'): pg.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); pg.wait_for_timeout(500)
    pg.select_option('#bd-ex', 'l3-data'); pg.wait_for_timeout(1700)
    st = pg.evaluate("()=>[...document.querySelectorAll('#bd-story li[data-e]')].map(li=>{const n=li.querySelector('.bd-num'); return [li.textContent.trim().slice(0,40), n?n.getAttribute('class'):'', n?getComputedStyle(n).color:'', li.getBoundingClientRect().width>0]})")
    print('story lines', len(st), st[:12], flush=True)
    allbad += show('Build example', pg.evaluate(SCAN))
    pt = pg.evaluate("(l)=>{const g=[...document.querySelectorAll('#bdsvg g.bd-n')].find(g=>g.textContent.includes(l)); if(!g) return null; const r=g.getBoundingClientRect(); return [r.x+r.width/2, r.y+r.height/2-8]}", 'Encryption at rest'); pg.mouse.click(pt[0], pt[1]); pg.wait_for_timeout(1000)
    print('story lines highlighted (bd-on):', pg.evaluate("()=>[...document.querySelectorAll('#bd-story li.bd-on')].map(li=>{const n=li.querySelector('.bd-num'); return [li.textContent.trim().slice(0,28), n?getComputedStyle(n).color:'', getComputedStyle(li).backgroundColor]})"), flush=True)
    allbad += show('Build example, the Security Process selected', pg.evaluate(SCAN))
    # an arrow selected: click the label of the first 3.x arrow
    lb = pg.evaluate("()=>{const t=[...document.querySelectorAll('#bdsvg .bd-e .bd-lt')].find(t=>/^3\\.6/.test(t.textContent.trim())); if(!t) return null; const r=t.getBoundingClientRect(); return [r.x+r.width/2, r.y+r.height/2]}")
    if lb: pg.mouse.click(lb[0], lb[1]); pg.wait_for_timeout(1000)
    print('selected arrow:', pg.evaluate("()=>[...document.querySelectorAll('#bdsvg .bd-e.sel')].map(g=>{const t=g.querySelector('.bd-lt'), u=t&&t.querySelector('.usm-k'); return [t&&t.textContent.trim(), u&&getComputedStyle(u).fill, getComputedStyle(g.querySelector(':scope > path:not(.bd-eh)')).stroke]})"), flush=True)
    allbad += show('Build example, the arrow 3.6 selected', pg.evaluate(SCAN))
    # the issues list tab, and the icons palette
    pg.evaluate("()=>{const b=[...document.querySelectorAll('.bd-ltab button')].find(b=>/Issues/.test(b.textContent)); if(b) b.click()}"); pg.wait_for_timeout(900)
    allbad += show('Build example, the Issues tab', pg.evaluate(SCAN))
    # the project with its story, an icon selected
    work(pg); pg.wait_for_timeout(500)
    if not pg.query_selector('[data-wkx="pick"]'): work(pg)
    pg.select_option('[data-wkx="pick"]', 'bank|3'); pg.wait_for_timeout(2600)
    allbad += show('the project, bank example Day 3', pg.evaluate(SCAN))
    pg.evaluate("()=>{const li=document.querySelector('#bd-story li[data-e]'); if(li) li.click()}"); pg.wait_for_timeout(900)
    allbad += show('the project, a line of the story clicked', pg.evaluate(SCAN))
    # the games: the answer picture, and the Coverage race
    pg.evaluate("document.getElementById('m-games').click()"); pg.wait_for_timeout(1200)
    for gid in ('E8', 'E1', 'X3'):
        pg.evaluate("(id)=>{const b=document.querySelector('[data-gm-pick=\"'+id+'\"]'); if(b) b.click()}", gid); pg.wait_for_timeout(1000)
        if gid == 'E8':
            if pg.evaluate("document.querySelector('[data-gm-act=\"freeze\"]').getAttribute('aria-pressed')") != 'true': pg.evaluate("document.querySelector('[data-gm-act=\"freeze\"]').click()"); pg.wait_for_timeout(700)
            if not pg.query_selector('#gm-answer'): pg.evaluate("document.querySelector('[data-gm-act=\"answer\"]').click()"); pg.wait_for_timeout(1300)
        allbad += show('Games ' + gid, pg.evaluate(SCAN))
    for m in ('m-cases', 'm-manual', 'm-threats', 'm-bia'):
        pg.evaluate("i=>{const e=document.getElementById(i); if(e) e.click()}", m); pg.wait_for_timeout(1500); allbad += show(m, pg.evaluate(SCAN))
    print('TOTAL WRONG', len(allbad), '· page errors', pg.errs[:3]); R.close()

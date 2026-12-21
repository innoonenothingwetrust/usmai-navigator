"""t_k710.py (v710, Jacques 7 Dec 2026, 13:47, on '"blue numbers white" on black, or not: the blue numbers on the arrows (3.1, 3.6) are hard
   to read.': "yes"; and 13:50, on the answer picture of a game: "will it use white lines in building?")
   On black a relationship number of the blue family (3.1 ... 3.9.2) is white wherever the page writes it. Nothing else changes.
   A. black, the places themselves: the arrows of the canvas, the checks at its right, the card About (its list and its sentence), the PAE
      view and the relationship lines of a PAE, the lists of the Graph, the answer picture of a game, the project (the small pictures of
      the team models, drawn with the same code, are read by t_k706.py);
   B. black, the census of every visible piece of text of 26 views against v709: the only pieces whose colour changes are blue numbers;
   C. white, the same census against v709: no piece changes colour;
   D. black: no white number sits on a light item (the selected item of the Graph keeps its blue number);
   E. the tags (a number carries k-num, a code does not), Japanese, and the language changed and changed back.
   usage: [NAV_HTML=/path/page.html] python3 t_k710.py      (on v709 the checks marked NEW fail)"""
import sys, json, re, os, collections; sys.path.insert(0, '/home/claude/tests')
import census709 as C
from census709 import *          # the harness (Room, work, sync_playwright) and take, diff
res = []
def ok(name, cond, info=''):
    res.append(bool(cond)); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:1100]), flush=True)
G, RD, B, O, WH = 'rgb(255, 192, 0)', 'rgb(192, 0, 0)', 'rgb(0, 0, 255)', 'rgb(255, 153, 0)', 'rgb(255, 255, 255)'
NUM = re.compile(r'^[1-4]\.\d(?:\.\d)?$'); FAM = {'1': G, '2': RD, '3': WH, '4': O}          # on black, from v710: the blue family is written in white
NAV = os.environ.get('NAV_HTML', '/home/claude/site/index.html'); OLDP = '/home/claude/site/index_v709.html'
# the census, with two more things for each piece that is a relationship number: is the background behind it light, and its tags
C.GRAB = """()=>{const out=[]; const visT=(n)=>{const r=document.createRange(); r.selectNodeContents(n); const b=r.getBoundingClientRect(); return b.width>0&&b.height>0};
  const light=(e)=>{let a=e; while(a&&a.nodeType===1){const m=(getComputedStyle(a).backgroundColor.match(/[\\d.]+/g)||[]).map(Number); if(m.length>=3&&(m[3]===undefined||m[3]>0.5)) return (m[0]+m[1]+m[2])/3>128; a=a.parentElement} return false};
  const w=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while((n=w.nextNode())){ const t=n.nodeValue.replace(/\\s+/g,' ').trim(); if(!t) continue; const e=n.parentElement; if(!e) continue; if(e.closest('script,style,template')) continue; if(!visT(n)) continue;
    const cs=getComputedStyle(e); if(cs.visibility==='hidden') continue; const svg=e instanceof SVGElement; const par=e.classList.contains('usm-kw')&&e.parentElement?e.parentElement:null;
    const cls=(x)=>x.tagName.toLowerCase()+'.'+((x.getAttribute('class')||'').trim().split(/\\s+/).filter(c=>!/^usm-k$|^k-[grbo]$|^k-num$|^usm-act$|^usm-cb$/.test(c)).join('.'));
    const isn=/^[1-4]\\.\\d(\\.\\d)?$/.test(t);
    out.push([((par?cls(par)+' > ':'')+cls(e)).slice(0,70), t.slice(0,60), svg?cs.fill:cs.color, (e.closest('[id]')||{}).id||'', !!e.closest('h1,h2,h3,h4,h5,h6,.layer-h,.fam-h,.ggh,.rg-h,.wb-gh-r,.wb-gh-b,.bia-t th,.map thead .fam,.map tr.gh'), isn?[light(e), e.classList.contains('usm-k'), e.classList.contains('k-num'), e.classList.contains('k-b')]:null]) }
  return out}"""
KS = """(sel)=>[...document.querySelectorAll(sel)].filter(e=>{const r=e.getBoundingClientRect(); return r.width>0&&r.height>0}).map(e=>[(e.textContent||'').trim(), e.getAttribute('class')||'', (e instanceof SVGElement)?getComputedStyle(e).fill:getComputedStyle(e).color])"""
ARROWS = """(root)=>{const S=(e,p)=>getComputedStyle(e)[p]; const out=[]; document.querySelectorAll(root).forEach(s=>{const heads={}; s.querySelectorAll('marker[id^="bdm-"] path').forEach(m=>{heads[m.parentNode.id]=S(m,'fill')});
  s.querySelectorAll('.bd-e').forEach(g=>{const p=g.querySelector(':scope > path:not(.bd-eh)'), t=g.querySelector('.bd-lt:not(.bd-ev)'), u=t&&t.querySelector('.usm-k'); out.push({lab:(t&&t.textContent||'').trim(), line:p?S(p,'stroke'):'', words:t?S(t,'fill'):'', num:u?S(u,'fill'):'', n:u?u.textContent.trim():'', kc:u?u.getAttribute('class'):'', head:heads[((p&&p.getAttribute('marker-end'))||'').replace(/^url\\(["']?#|["']?\\)$/g,'')]||''})})}); return out}"""
CARDL = """()=>{const a=document.querySelector('.bd-side .bd-about'); if(!a) return null; const C=e=>getComputedStyle(e).color;
  return {head:(a.querySelector('summary')||{}).textContent.trim(), lines:[...a.querySelectorAll('.bd-can li')].map(li=>{const b=li.querySelector(':scope > b'); return [li.textContent.replace(/\\s+/g,' ').trim(), b?b.textContent.trim():'', b?C(b):'', b?b.getAttribute('class')||'':'', [...li.querySelectorAll('.usm-kw .usm-k')].map(k=>[k.textContent, C(k)])]}),
          sent:[...a.querySelectorAll('.bd-def .usm-k')].map(k=>[k.textContent.trim(), C(k), k.getAttribute('class')||''])}}"""
def numwant(t, white3=True): return (WH if white3 else B) if t[0] == '3' else {'1': G, '2': RD, '4': O}[t[0]]
with sync_playwright() as p:
    N = C.take(p, NAV, 'dark'); ver = N['_ver']; VER = int(re.sub(r'\D', '', ver) or 0); is709 = VER < 710; V711 = VER >= 711
    print('page', ver, '· views', len(N) - 2, '· pieces', sum(len(v) for k, v in N.items() if not k.startswith('_')), flush=True)
    nums = [(v, x) for v, L in N.items() if not v.startswith('_') for x in L if NUM.match(x[1])]; n3 = [(v, x) for v, x in nums if x[1][0] == '3']
    # ---- A. black: the places themselves ----------------------------------------------------------------------------------------------
    C._s.NAV = NAV; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    def theme(t, lang='en'): pg.evaluate("([t,l])=>{localStorage.setItem('usm-pae-explorer-theme',t); localStorage.setItem('usm-lang',l); localStorage.setItem('usm-iss','0'); localStorage.setItem('usm-chk-open','1'); localStorage.removeItem('usm-build')}", [t, lang]); R.reload(pg)
    def example():
        pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
        if pg.query_selector('[data-bd-act="ex-pick"]'): pg.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); pg.wait_for_timeout(500)
        pg.select_option('#bd-ex', 'l3-data'); pg.wait_for_timeout(1700)
    theme('dark'); example(); ar = pg.evaluate(ARROWS, '#bdsvg'); numbered = [a for a in ar if a['n']]
    ok('A1 NEW black, Build, the example: on every arrow the number of the blue family is white (3.1 Protect, 3.2 Resource, 3.3 Enable, 3.6 Secure); 1.x is gold, 2.x red, 4.x orange (%d arrows)' % len(numbered),
       len(numbered) > 8 and all(a['num'] == numwant(a['n']) for a in numbered) and {a['n'][0] for a in numbered} == {'1', '2', '3', '4'} and {'3.1', '3.2', '3.3', '3.6'} <= {a['n'] for a in numbered}, [(a['lab'], a['num']) for a in numbered if a['num'] != numwant(a['n'])][:5])
    L711 = {'1': 'rgb(255, 192, 0)', '2': 'rgb(192, 0, 0)', '3': 'rgb(0, 0, 255)', '4': 'rgb(255, 153, 0)'}      # v711 (Jacques, 7 Dec 2026, 16:29: 'we have to go back to USM colored lines'): from v711 the line and the head of an arrow are in the colour of its family on black again; its action stays white
    ok(('A2 black, Build, from v711: every line and every arrow head is in the colour of its family, every action term of an arrow white (%d arrows)' if V711 else 'A2 black, Build: every line, every arrow head and every action term of an arrow is white, as since v706 (%d arrows)') % len(ar), len(ar) > 8 and all((a['line'] == a['head'] == L711.get(a['lab'][:1]) if V711 else (a['line'] == WH and a['head'] == WH)) and a['words'] == WH for a in ar), [a for a in ar if not ((a['line'] == a['head'] == L711.get(a['lab'][:1]) if V711 else (a['line'] == WH and a['head'] == WH)) and a['words'] == WH)][:3])
    chk = pg.evaluate(KS, '.bd-cl .usm-k'); cn = [k for k in chk if NUM.match(k[0])]
    ok('A3 NEW black, the checks at the right of the canvas: the blue numbers are white (3.6, 3.8.1, 3.9.1, 3.1); 2.1, 2.2 red, 4.1, 4.2 orange (%d numbers)' % len(cn), len(cn) >= 8 and all(k[2] == numwant(k[0]) for k in cn) and {'3.6', '3.8.1', '3.9.1', '3.1', '2.1', '4.1'} <= {k[0] for k in cn}, [k for k in cn if k[2] != numwant(k[0])][:5])
    under = pg.evaluate(KS, '#bdsvg .bd-nt.usm-k'); ub = [k for k in under if 'k-b' in k[1]]
    ok('A4 black, Build: the blue codes under the icons (SH, SD ...) stay blue, as today; no code carries the mark of a number', len(ub) >= 2 and all(k[2] == B and 'k-num' not in k[1] for k in ub) and not [k for k in under if 'k-num' in k[1]], under[:6])
    pt = pg.evaluate("(l)=>{const g=[...document.querySelectorAll('#bdsvg g.bd-n')].find(g=>g.textContent.includes(l)); if(!g) return null; const r=g.getBoundingClientRect(); return [r.x+r.width/2, r.y+r.height/2-8]}", 'Data theft'); pg.mouse.click(pt[0], pt[1]); pg.wait_for_timeout(1000)
    cd = pg.evaluate(CARDL); l3 = [l for l in (cd or {'lines': []})['lines'] if l[1].startswith('3.')]; lo = [l for l in (cd or {'lines': []})['lines'] if NUM.match(l[1]) and not l[1].startswith('3.')]
    ok('A5 NEW black, the card About of the threat selected on the canvas, "It can link": the number of a 3.x line is white (3.8.1, 3.8.2), its codes white (v708); the number of a 2.x line is red', cd and cd['head'].startswith('About') and len(l3) >= 2 and all(l[2] == WH and 'k-num' in l[3] for l in l3) and all(c == WH for l in l3 for t, c in l[4]) and lo and all(l[2] == numwant(l[1]) for l in lo), (cd and cd['head'], l3[:2], lo[:2]))
    # the card of four icons of the palette: every number of every line and of every sentence
    theme('dark'); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
    codes = pg.evaluate("[...document.querySelectorAll('[data-bd-add]')].map(b=>b.getAttribute('data-bd-add'))"); cards = {}
    for c in ('VC', 'SPr', 'SA', 'SPo'):
        if c in codes: pg.evaluate("i=>document.querySelectorAll('[data-bd-add]')[i].click()", codes.index(c)); pg.wait_for_timeout(800); cards[c] = pg.evaluate(CARDL)
    ln = [(c, l) for c in cards for l in cards[c]['lines'] if NUM.match(l[1])]; sn = [(c, k) for c in cards for k in cards[c]['sent'] if NUM.match(k[0])]
    ok('A6 NEW black, the cards About Value Code, Security Process, Security Asset and Security Policy: in "It can link" every 3.x number is white (%d lines of %d), the others in their colour' % (len([1 for c, l in ln if l[1][0] == '3']), len(ln)), len(cards) == 4 and len([1 for c, l in ln if l[1][0] == '3']) >= 12 and all(l[2] == numwant(l[1]) for c, l in ln), [(c, l[:3]) for c, l in ln if l[2] != numwant(l[1])][:4])
    ok('A7 NEW black, the same cards: in the sentence every 3.x number is white (%d of %d numbers), 1.x gold, 2.x red' % (len([1 for c, k in sn if k[0][0] == '3']), len(sn)), len([1 for c, k in sn if k[0][0] == '3']) >= 4 and all(k[1] == numwant(k[0]) for c, k in sn), [(c, k) for c, k in sn if k[1] != numwant(k[0])][:4])
    # Expressions: the PAE view and the relationship lines of a PAE
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(1700)
    pv = pg.evaluate(KS, 'svg.pv .usm-k'); pvn = [k for k in pv if NUM.match(k[0])]; pvc = [k for k in pv if not NUM.match(k[0]) and 'k-b' in k[1]]
    ok('A8 NEW black, Expressions, the PAE view: the numbers of the blue family are white (%d), 2.x red, 4.x orange; the blue codes of the view (SPr ...) stay blue (%d)' % (len([k for k in pvn if k[0][0] == '3']), len(pvc)), len([k for k in pvn if k[0][0] == '3']) >= 1 and all(k[2] == numwant(k[0]) for k in pvn) and {k[0][0] for k in pvn} >= {'2', '3', '4'} and pvc and all(k[2] == B for k in pvc), (pvn[:6], pvc[:3]))
    rl = pg.evaluate(KS, '.mr-rel .usm-k, .el .rel .usm-k, .ggn .usm-k'); rln = [k for k in rl if NUM.match(k[0])]
    ok('A9 NEW black, Expressions, a PAE: in its relationship lines (the four boxes, the rows under them, the groups of the page) the 3.x numbers are white (%d of %d numbers)' % (len([k for k in rln if k[0][0] == '3']), len(rln)), len([k for k in rln if k[0][0] == '3']) >= 3 and all(k[2] == numwant(k[0]) for k in rln), [k for k in rln if k[2] != numwant(k[0])][:5])
    # the Graph: the lists, and the selected item (a light chip in the dark theme)
    pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1500)
    gl = pg.evaluate(KS, '#gstart [data-gk^="RN"] .usm-k'); gln = [k for k in gl if NUM.match(k[0])]
    ok('A10 NEW black, the Graph, the list of relationships: 3.1 to 3.9.2 are white (%d), 1.3 gold, 2.x red, 4.x orange' % len([k for k in gln if k[0][0] == '3']), len([k for k in gln if k[0][0] == '3']) >= 10 and all(k[2] == numwant(k[0]) for k in gln) and {k[0][0] for k in gln} == {'1', '2', '3', '4'}, [k for k in gln if k[2] != numwant(k[0])][:5])
    pg.evaluate("(()=>{const b=document.querySelector('#gstart [data-gk=\"RN:3.6\"]'); b.scrollIntoView({block:'center'}); b.click()})()"); pg.wait_for_timeout(1600)
    cur = pg.evaluate("()=>[...document.querySelectorAll('.gsi.cur, .gtr.cur')].filter(b=>b.getBoundingClientRect().width>0).map(b=>{const k=b.querySelector('.usm-k'); return [b.className, getComputedStyle(b).backgroundColor, k?k.textContent:'', k?getComputedStyle(k).color:'']})")
    rest = [k for k in pg.evaluate(KS, '#gstart [data-gk^="RN"]:not(.cur) .usm-k') if NUM.match(k[0]) and k[0][0] == '3']
    ok('A11 black, the Graph, "3.6 secures" selected: on the selected item (a light chip) the number stays blue, as today: it is not on black there (%d items); the other 3.x numbers of the list are white' % len(cur) + ('' if is709 else ''), len(cur) >= 1 and all(c[1] == 'rgb(237, 237, 237)' and c[2] == '3.6' and c[3] == B for c in cur) and len(rest) >= 9 and all(k[2] == (B if is709 else WH) for k in rest), (cur, rest[:3]))
    # the answer picture of a game
    pg.evaluate("document.getElementById('m-games').click()"); pg.wait_for_timeout(1200); pg.evaluate("document.querySelector('[data-gm-pick=\"E8\"]').click()"); pg.wait_for_timeout(900)
    if pg.evaluate("document.querySelector('[data-gm-act=\"freeze\"]').getAttribute('aria-pressed')") != 'true': pg.evaluate("document.querySelector('[data-gm-act=\"freeze\"]').click()"); pg.wait_for_timeout(700)
    if not pg.query_selector('#gm-answer'): pg.evaluate("document.querySelector('[data-gm-act=\"answer\"]').click()"); pg.wait_for_timeout(1300)
    if pg.query_selector('#gm-answer [data-gm-act="preset"]'): pg.evaluate("document.querySelector('#gm-answer [data-gm-act=\"preset\"]').click()"); pg.wait_for_timeout(1500)
    ga = pg.evaluate(ARROWS, '#gm-answer .gm-anspic svg'); gn = [a for a in ga if a['n']]
    ok('A12 black, Games, "Choose the Protection" frozen, its answer picture (a PAE drawn as a model, the scenario of the deck slide): every line, arrow head and action term is white (%d arrows)' % len(ga) + (' · from v711: line and head in the colour of the family, action white' if V711 else ''), len(ga) >= 6 and all((a['line'] == a['head'] == L711.get(a['lab'][:1]) if V711 else (a['line'] == WH and a['head'] == WH)) and a['words'] == WH for a in ga), [a for a in ga if not ((a['line'] == a['head'] == L711.get(a['lab'][:1]) if V711 else (a['line'] == WH and a['head'] == WH)) and a['words'] == WH)][:3])
    ok('A13 NEW black, the same answer picture: 3.1, 3.2, 3.3, 3.5, 3.6 are white; 1.2 gold, 2.1 red, 4.1, 4.2 orange', len(gn) >= 6 and all(a['num'] == numwant(a['n']) for a in gn) and {'3.1', '3.6', '2.1', '4.1', '4.2'} <= {a['n'] for a in gn}, [(a['lab'], a['num']) for a in gn if a['num'] != numwant(a['n'])][:5])
    # the project (the bank example through Day 3)
    work(pg); pg.wait_for_timeout(500)
    if not pg.query_selector('[data-wkx="pick"]'): work(pg)
    pg.select_option('[data-wkx="pick"]', 'bank|3'); pg.wait_for_timeout(2600); pa = pg.evaluate(ARROWS, '#bdsvg'); pn = [a for a in pa if a['n']]
    ok('A14 NEW black, the project (the bank example, Day 3): on its %d arrows the line, the head and the action are white and every 3.x number is white (%d), the others in their colour' % (len(pa), len([a for a in pn if a['n'][0] == '3'])), len(pa) > 60 and all((a['line'] == a['head'] == L711.get(a['lab'][:1]) if V711 else (a['line'] == WH and a['head'] == WH)) for a in pa if re.match(r'\d', a['lab'])) and all(a['words'] == WH for a in pa if a['lab']) and len([a for a in pn if a['n'][0] == '3']) >= 15 and all(a['num'] == numwant(a['n']) for a in pn), [(a['lab'], a['line'], a['num']) for a in pn if a['num'] != numwant(a['n'])][:5])
    # ---- E. the tags, Japanese, the language changed and changed back -------------------------------------------------------------------
    theme('dark'); example(); tg = pg.evaluate("()=>[...document.querySelectorAll('.usm-k')].map(e=>[(e.textContent||'').trim(), e.getAttribute('class')||''])")
    isnum = [t for t in tg if NUM.match(t[0])]; notnum = [t for t in tg if not NUM.match(t[0])]
    ok('E1 NEW the tags: every tagged relationship number carries k-num (%d), and no tagged code does (%d codes)' % (len(isnum), len(notnum)), len(isnum) >= 20 and all('k-num' in t[1].split() for t in isnum) and len(notnum) >= 8 and not [t for t in notnum if 'k-num' in t[1].split()], ([t for t in isnum if 'k-num' not in t[1].split()][:3], [t for t in notnum if 'k-num' in t[1].split()][:3]))
    en = pg.evaluate(ARROWS, '#bdsvg'); pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(2300); ja = pg.evaluate(ARROWS, '#bdsvg'); jn = [a for a in ja if a['n']]
    ok('E2 NEW Japanese, black, the arrows of the canvas: the labels are in Japanese ("3.6 セキュリティを確保する") and the 3.x numbers are white, the others in their colour (%d arrows)' % len(jn), len(jn) > 8 and any('3.6 セキュリティを確保する' in a['lab'] for a in ja) and not any(re.search(r'[A-Za-z]{4,}', a['lab']) for a in ja) and all(a['num'] == numwant(a['n']) for a in jn) and all((a['line'] == L711.get(a['lab'][:1]) if V711 else a['line'] == WH) and a['words'] == WH for a in ja), [(a['lab'], a['num']) for a in jn if a['num'] != numwant(a['n'])][:4])
    pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(2300); en2 = pg.evaluate(ARROWS, '#bdsvg')
    ok('E3 the language changed to Japanese and back: the arrows are as before, words, colours and tags', en2 == en and len(en) > 8, [x for x in zip(en, en2) if x[0] != x[1]][:2])
    theme('light'); example(); lw = pg.evaluate(ARROWS, '#bdsvg'); lwn = [a for a in lw if a['n']]; LF = {'1': G, '2': RD, '3': B, '4': O}
    ok('E4 the white background: an arrow, its head and its words keep the colour of the family, the blue ones blue (%d arrows); its number has no colour of its own' % len(lw), len(lwn) > 8 and all(a['line'] == LF[a['n'][0]] and a['head'] == LF[a['n'][0]] and a['words'] == LF[a['n'][0]] and a['num'] == LF[a['n'][0]] for a in lwn), [(a['lab'], a['line'], a['words'], a['num']) for a in lwn if not (a['line'] == LF[a['n'][0]] and a['num'] == LF[a['n'][0]])][:4])
    errs = N['_errs'] + pg.errs[:3]; R.close()
    # ---- D. black: no white number on a light item ----------------------------------------------------------------------------------------
    onlight = [(v, x[:3]) for v, x in nums if x[5] and x[5][0]]; unt = [(v, x[:3]) for v, x in nums if x[5] and not x[5][1]]; nok = [(v, x[:3]) for v, x in nums if x[5] and x[5][1] and not x[5][2]]
    ok('D1 black, the census of %d views: every relationship number shown is tagged, and as a number (%d numbers: %d of the blue family)' % (len(N) - 2, len(nums), len(n3)), len(nums) >= 300 and len(n3) >= 120 and not unt and (is709 or not nok), (unt[:3], nok[:3]))
    wrong = [(v, x[:3]) for v, x in nums if x[2] != (B if (x[1][0] == '3' and (is709 or (x[5] and x[5][0]))) else numwant(x[1]))]
    ok('D2 NEW black, the same census: every number of the blue family on the black background is white (%d), none is white on a light item (%d numbers on a light item), and every other number is in its colour' % (len([1 for v, x in n3 if x[2] == WH]), len(onlight)), not wrong and (is709 or len([1 for v, x in n3 if x[2] == WH]) >= 120) and not [1 for v, x in onlight if x[2] == WH], wrong[:5])
    # ---- B, C. the census against v709 ----------------------------------------------------------------------------------------------------
    if os.path.exists(OLDP) and not is709:
        P = C.take(p, OLDP, 'dark'); assert P['_ver'] == 'v709', P['_ver']; n, ch, un = C.diff(P, N)
        bn = [c for c in ch if c[1] == B and c[2] == WH and NUM.match(c[4]) and c[4][0] == '3']; other = [c for c in ch if c not in bn]; by = collections.Counter(c[0] for c in bn)
        oldblue = [x for v, L in P.items() if not v.startswith('_') for x in L if NUM.match(x[1]) and x[1][0] == '3' and x[2] == B]
        print('   census, black: pieces compared %d · changed %d · blue numbers to white %d · other %d · stretches set aside (the games draw at random) %d' % (n, len(ch), len(bn), len(other), len(un)), flush=True)
        print('   blue numbers by element:', dict(by.most_common()), '· by number:', dict(sorted(collections.Counter(c[4] for c in bn).items())), flush=True)
        ok('B1 NEW black, the census against v709 (%d pieces of text in %d views): the only pieces whose colour changes are numbers of the blue family, blue to white (%d)' % (n, len(N) - 2, len(bn)), n > 9000 and len(bn) >= 120 and not other and len(un) <= 6 and all(u[0].startswith('m-games') for u in un), (other[:5], un[:3]))
        ok('B2 black: v709 showed %d blue numbers of that family in these views; none is left blue on the black background' % len(oldblue), len(oldblue) >= 120 and not [1 for v, x in n3 if x[2] == B and not (x[5] and x[5][0])], [(v, x[:3]) for v, x in n3 if x[2] == B][:4])
        Nl = C.take(p, NAV, 'light'); Pl = C.take(p, OLDP, 'light'); n2, ch2, un2 = C.diff(Pl, Nl)
        ok('C1 white, the census against v709 (%d pieces): no piece of text changes colour' % n2, n2 > 9000 and not ch2 and len(un2) <= 6, ch2[:5]); errs += Nl['_errs']
    else: print('   (no v709 page to compare with, or this is v709: the census comparisons B1, B2, C1 are not made)', flush=True)
    ok('G no page error', not errs, errs)
print('\n%d of %d passed' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)

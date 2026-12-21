"""t_k708.py (v708). The card "About <icon>" of the right panel and the arrows of the canvas under the rule Jacques gave on 7 Dec 2026:
   11:26 (the card About Value Code, black): "the coloring is very inconsistent. Code data hardware should be gold. Threat should be red.
          And where it says it can link, 1.1 is gold, enabled is white, VA is white. It should be gold. All those things, VPE, VOP,
          what is VOP and VTL?"
   12:11  "against a white background, all action terms can be color. And even the acronyms, because we have no contrast issue. On a
          black background, the acronyms and the numbers should always be USM colors, and any arrow or action term white."
   12:14  "blue codes white": yes.
   It replaces t_k707.py (the test of the build v707, kept as t_k707.py: v707 had the action terms in colour on black).
   A. black, the card About Value Code;   B. black, the card of every icon of the palette, and against v706 (the card as published);
   C. black, outside the card: the arrows of the canvas (number in its colour, line, head and action white), the rest as in v706;
   D. the white background: the sentence, and the list in colour;   E. Japanese, and the language changed and changed back.
   usage: [NAV_HTML=/path/page.html] python3 t_k708.py      (on v706 the checks marked NEW fail; on v707 those marked 12:11 or 12:14)"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
import seats as _s
res = []
def ok(name, cond, info=''):
    res.append(bool(cond)); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:1100]), flush=True)
G, RD, B, O = 'rgb(255, 192, 0)', 'rgb(192, 0, 0)', 'rgb(0, 0, 255)', 'rgb(255, 153, 0)'; WH = 'rgb(255, 255, 255)'
INK = {'dark': 'rgb(237, 237, 237)', 'light': 'rgb(17, 17, 17)'}
CARD = """()=>{const C=e=>getComputedStyle(e).color; const a=document.querySelector('.bd-side .bd-about'); if(!a) return null;
  const walk=(el)=>{const o=[]; el.childNodes.forEach(n=>{ if(n.nodeType===3){ if(n.nodeValue.trim()) o.push([n.nodeValue.trim(), C(el), '']) } else if(n.nodeType===1){ if([...n.childNodes].some(c=>c.nodeType===1)) o.push(...walk(n)); else if(n.textContent.trim()) o.push([n.textContent.trim(), C(n), (n.getAttribute('class')||'')]) } }); return o};
  return {head:(a.querySelector('summary')||{}).textContent.trim(), def:walk(a.querySelector('.bd-def')), deftext:a.querySelector('.bd-def').textContent, can:[...a.querySelectorAll('.bd-can li')].map(li=>({t:li.textContent.replace(/\\s+/g,' ').trim(), p:walk(li)}))}}"""
OUTSIDE = """()=>{const S=(e,p)=>getComputedStyle(e)[p]; const vis=e=>{const r=e.getBoundingClientRect(); return r.width>0&&r.height>0};
  const words=[...document.querySelectorAll('.c-red,.c-blue,.c-gold,.c-orange,.usm-k')].filter(e=>!e.closest('.bd-about')&&!e.closest('.bd-e')&&vis(e)).map(e=>[(e.textContent||'').trim().slice(0,40), e instanceof SVGElement?S(e,'fill'):S(e,'color')]);
  const heads={}; document.querySelectorAll('#bdsvg marker[id^="bdm-"] path').forEach(m=>{heads[m.parentNode.id]=S(m,'fill')});
  const arrows=[...document.querySelectorAll('#bdsvg .bd-e')].map(g=>{const p=g.querySelector(':scope > path:not(.bd-eh)'), t=g.querySelector('.bd-lt:not(.bd-ev)'), u=t&&t.querySelector('.usm-k'); return {lab:(t&&t.textContent||'').trim(), line:p?S(p,'stroke'):'', words:t?S(t,'fill'):'', num:u?S(u,'fill'):'', n:u?u.textContent.trim():'', head:heads[((p&&p.getAttribute('marker-end'))||'').replace(/^url\\(["']?#|["']?\\)$/g,'')]||''}});
  const icons=[...document.querySelectorAll('#bdsvg g.bd-n')].map(g=>[...g.querySelectorAll('*')].filter(e=>e instanceof SVGGraphicsElement && !(e instanceof SVGGElement)).map(e=>e.tagName+':'+S(e,'fill')+':'+S(e,'stroke')).join('|'));
  return {words, arrows, icons}}"""
CODE = r'(?:DS|SS|AP|AV|AR|CTV|DTV|HTV|TV|SPo|SPe|SPr|SA|SC|SD|SH|VPe|VPr|VA|VC|VD|VH)(?:\.\d){0,2}'
OLD = re.compile(r'(?<![A-Za-z])(VOp|VCtl|SOp|SCtl|VER|REP|VAL)(?![A-Za-z])')
ACT = re.compile(r'^(threatens|threatened|protects|protected|resources|resourced|secures|secured|detects|detected|corrects|corrected|validates|reports|creates value|enables|enabled|enable|operates|operated|controls|controlled|verifies|asserts)$', re.I)
def fam_code(c):
    k = c.split('.')[0]; return RD if k.endswith('TV') else O if k in ('AP', 'AV', 'AR') else B if k.startswith('S') else G
def black_code(c): f = fam_code(c); return WH if f == B else f          # 12:14: on black the blue codes are white
def fam_num(n): return {'1': G, '2': RD, '3': B, '4': O}.get(n[0])
def visit(p, nav, theme, lang, which=None, scene=False, flip=False):
    """Build on one page file: the card About of each icon of the palette (which = the codes wanted, None = all)"""
    _s.NAV = nav; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900); out = {'cards': {}, 'order': []}
    pg.evaluate("([t,l])=>{localStorage.setItem('usm-pae-explorer-theme',t); localStorage.setItem('usm-lang',l); localStorage.setItem('usm-iss','0'); localStorage.removeItem('usm-build')}", [theme, lang]); R.reload(pg)
    out['ver'] = pg.evaluate("document.getElementById('usm-ver').textContent"); wait = 750 if lang == 'en' else 1150
    pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
    codes = pg.evaluate("[...document.querySelectorAll('[data-bd-add]')].map(b=>b.getAttribute('data-bd-add'))"); out['palette'] = codes
    for i, c in enumerate(codes):
        if c in out['cards'] or (which and c not in which): continue
        pg.evaluate("i=>document.querySelectorAll('[data-bd-add]')[i].click()", i); pg.wait_for_timeout(wait); out['cards'][c] = pg.evaluate(CARD); out['order'].append(c)
        if flip and c == 'VC':                                   # the language changed and changed back with the card open
            before = out['cards'][c]; pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1500); mid = pg.evaluate(CARD)
            pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1300); out['flip'] = (before, mid, pg.evaluate(CARD))
    if scene:                                                    # a drawing with the four families and one icon selected: what is painted outside the card
        pg.evaluate("localStorage.removeItem('usm-build')"); R.reload(pg); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
        if pg.query_selector('[data-bd-act="ex-pick"]'): pg.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); pg.wait_for_timeout(500)
        pg.select_option('#bd-ex', 'l3-data'); pg.wait_for_timeout(1700)
        pt = pg.evaluate("(l)=>{const g=[...document.querySelectorAll('#bdsvg g.bd-n')].find(g=>g.textContent.includes(l)); if(!g) return null; const r=g.getBoundingClientRect(); return [r.x+r.width/2, r.y+r.height/2-8]}", 'Card numbers')
        pg.mouse.click(pt[0], pt[1]); pg.wait_for_timeout(1000); out['scene'] = pg.evaluate(OUTSIDE); out['scene_card'] = pg.evaluate(CARD)
    out['errs'] = pg.errs[:3]; R.close(); return out
def find(card, text): return [c for t, c, k in card['def'] if t == text]
def norm706(card):
    """the list with the old names set aside: {relationship: (action, to, from)}"""
    o = {}
    for li in card['can']:
        m = re.match(r'^(\S+) ([a-z ]+?)(?: → ([^←·]+?))?(?: ·)?(?: ← (.+))?$', li['t']); assert m, li['t']
        fix = lambda s: tuple(sorted({'VER': 'AV', 'REP': 'AR'}.get(x, x) for x in (s or '').replace(' ', '').split(',') if x and x not in ('VOp', 'VCtl', 'SOp', 'SCtl', 'VAL')))
        o[m.group(1)] = (m.group(2), fix(m.group(3)), fix(m.group(4)))
    return o
def line_parts(li):
    """a line of the list: (number, its colour, [(text, colour) of what is not a code], [(code, colour)])"""
    n, cn = li['p'][0][0], li['p'][0][1]; rest = li['p'][1:]
    return n, cn, [(t, cl) for t, cl, k in rest if not re.fullmatch(CODE, t)], [(t, cl) for t, cl, k in rest if re.fullmatch(CODE, t)]
with sync_playwright() as p:
    NAV = os.environ.get('NAV_HTML', '/home/claude/site/index.html'); OLDP = '/home/claude/site/index_v706.html'
    N = visit(p, NAV, 'dark', 'en', scene=True, flip=True); print('page', N['ver'], '· palette', len(N['palette']), 'buttons,', len(N['cards']), 'different icons', flush=True)
    is706 = N['ver'].strip() == 'v706'; V711 = int(''.join(c for c in N['ver'] if c.isdigit()) or 0) >= 711; K = N['cards']; ink = INK['dark']
    V710 = int(re.sub(r'\D', '', N['ver']) or 0) >= 710; NB = WH if V710 else B; NBT = 'white (from v710)' if V710 else 'blue'; fam_num_black = lambda n: NB if n[0] == '3' else fam_num(n)   # v710 (Jacques, 7 Dec 2026, 13:47: 'blue numbers white', on black): a number of the blue family is white on black
    # ---- A. black: the card About Value Code ----------------------------------------------------------------------------------------
    vc = K['VC']; d = vc['def']
    ok('A1 NEW black, About Value Code: "Value Code" is one gold piece, and Code, Data, Hardware are gold', find(vc, 'Value Code') == [G] and find(vc, 'Code') == [G] and find(vc, 'Data') == [G] and find(vc, 'Hardware') == [G], [x for x in d if re.search('Code|Data|Hardware|Value', x[0])])
    ok('A2 NEW black, About Value Code: the name "code threat" is red', find(vc, 'code threat') == [RD], [x for x in d if 'threat' in x[0]])
    ok('A3 12:11 black, About Value Code: the action terms "enables", "threatened", "controlled" are white', find(vc, 'enables') == [WH] and find(vc, 'threatened') == [WH] and find(vc, 'controlled') == [WH], [x for x in d if re.search('enable|control|threatened', x[0])])
    col = [(t, c) for t, c, k in d if c != ink]
    ok('A4 black, About Value Code: the codes VC, VA and the numbers 1.1, 1.3 are gold, 2.1 is red; nothing else has a colour', find(vc, 'VC') == [G, G] and find(vc, 'VA') == [G] and find(vc, '1.1') == [G] and find(vc, '1.3') == [G] and find(vc, '2.1') == [RD] and all(c in (G, RD, WH) for t, c in col) and all(ACT.match(t) for t, c in col if c == WH) and vc['deftext'].startswith('Value Code (VC): one of the exactly three Asset Components'), col)
    L = {li['t'].split(' ')[0]: li for li in vc['can']}
    ok('A5 NEW black, the list of Value Code: "1.1 enable → VA": the number gold, the action and the arrow white, the code gold', L['1.1']['t'] == '1.1 enable → VA' and [c for t, c, k in L['1.1']['p']] == [G, ink, G], L['1.1'])
    ok('A6 NEW black, the list of Value Code: "1.3 control ← VPe": gold, white, gold; no VOp or VCtl', L['1.3']['t'] == '1.3 control ← VPe' and [c for t, c, k in L['1.3']['p']] == [G, ink, G], L['1.3'])
    n, cn, act, cod = line_parts(L['2.1'])
    ok('A7 NEW black, the list of Value Code: "2.1 threaten ← TV, TV.1, TV.1.1, CTV": the number red, the action white, the four codes red', L['2.1']['t'] == '2.1 threaten ← TV, TV.1, TV.1.1, CTV' and cn == RD and all(c == ink for t, c in act) and [c for t, c in cod] == [RD] * 4, L['2.1'])
    b3 = [line_parts(L[k]) for k in ('3.1', '3.6', '3.9.1')]
    ok('A8 12:14 black, the list of Value Code: on a 3.x line the number is ' + NBT + ', the action white, and the blue codes are white', all(cn == NB and all(c == ink for t, c in act) and cod and all(c == WH for t, c in cod) for n, cn, act, cod in b3), b3)
    # ---- B. black: the card of every icon of the palette ------------------------------------------------------------------------------
    ok('B0 the palette offers 33 buttons and 30 different icons, and each has its card', len(N['palette']) == 33 and len(K) == 30 and all(K[c] and K[c]['def'] and K[c]['can'] for c in K), (len(N['palette']), len(K)))
    old = {c: [li['t'] for li in K[c]['can'] if OLD.search(li['t'])] for c in K}; old = {c: v for c, v in old.items() if v}
    ok('B1 NEW black: no list names VOp, VCtl, SOp, SCtl, VER, REP or VAL', not old, list(old.items())[:3])
    pal = {{'VER': 'AV', 'REP': 'AR'}.get(c, c) for c in K}; bad = []; ncode = 0; nblue = 0
    for c in K:
        for li in K[c]['can']:
            for t, cl, k in li['p'][1:]:
                for tok in re.findall(r'[A-Z][A-Za-z]*(?:\.\d)*', t):
                    ncode += 1; nblue += fam_code(tok) == B
                    if tok not in pal or not re.fullmatch(CODE, t) or cl != black_code(tok): bad.append((c, li['t'], t, cl))
    ok('B2 NEW black: every code of every list is an icon of the palette, a piece of its own, in its USM colour, the blue ones white (%d codes, %d of them blue)' % (ncode, nblue), not bad and ncode > 500 and nblue > 200, bad[:4])
    bad = []
    for c in K:
        for li in K[c]['can']:
            n, cn, act, cod = line_parts(li); f = fam_num_black(n) if re.match(r'[1-4]', n) else None
            if cn != (f or ink) or any(cl != ink for t, cl in act) or not act: bad.append((c, li['t'], cn, act[:2]))
    ok('B3 12:11 black: on every line the number is in its USM colour (the "1" of "1 creates value" too; ⊂ ⊃ white) and the action and the arrow are white', not bad, bad[:4])
    cut = [(c, t) for c in K for t, cl, k in K[c]['def'] if cl == ink and (re.match(r'^\.\d', t) or re.search(r'(?<![\w.])' + CODE + r'(?![\w*])', t))]
    ok('B5 NEW black: in no sentence is a code left as plain text or cut in two (VPr.1, SPr.1.1, SPe, AV, AR)', not cut, cut[:5])
    names = [(c, t, cl) for c in K for t, cl, k in K[c]['def'] if re.fullmatch(r'(Value|Security) (Code|Data|Hardware|Sub-Process|Sub-Sub-Process)', t)]
    part = [(c, t) for c in K for i, (t, cl, k) in enumerate(K[c]['def']) if t in ('Value', 'Security') and i + 1 < len(K[c]['def']) and re.match(r'^(Code|Data|Hardware|Sub-)', K[c]['def'][i + 1][0])]
    ok('B6 NEW black: Value Code / Data / Hardware / Sub-Process / Sub-Sub-Process are one gold piece each, the Security ones one piece each (white on black)', len(names) >= 14 and not part and all(cl == (G if t.startswith('Value') else WH) for c, t, cl in names), (len(names), part[:3], [x for x in names if x[2] not in (G, WH)][:3]))
    RN = re.compile(r'^(risk|threats?|threat vector|(code|data|hardware) threat|exploit|code, data (or|and) hardware threat vectors)$', re.I)
    reds = [(c, t, cl) for c in K for t, cl, k in K[c]['def'] if RN.match(t)]
    left = [(c, t) for c in K for t, cl, k in K[c]['def'] if cl != RD and not ACT.match(t) and re.search(r'(?<![A-Za-z])(threat\w*|risk\w*|exploit)(?![A-Za-z])', t, re.I)]
    ok('B7 NEW black: every red name of every sentence is red (%d: threat, threats, risk, Threat Vector, code threat, exploit ...), and none is left in white' % len(reds), len(reds) >= 30 and all(cl == RD for c, t, cl in reds) and not left, ([x for x in reds if x[2] != RD][:4], left[:4]))
    acts = [(c, t, cl, k) for c in K for t, cl, k in K[c]['def'] if ACT.match(t)]
    ok('B12 12:11 black: every action term of every sentence is white (%d: threatens, threatened, protects, secures, detects, corrects, resources, validates, reports, creates value, enables, operates, controls, verifies, asserts)' % len(acts), len(acts) >= 50 and all(cl == WH for c, t, cl, k in acts) and {t.lower() for c, t, cl, k in acts} >= {'threatens', 'threatened', 'protects', 'secures', 'detects', 'corrects', 'resources', 'validates', 'reports', 'creates value', 'enables', 'controlled', 'operates', 'verifies', 'asserts'}, ([x for x in acts if x[2] != WH][:4], sorted({t.lower() for c, t, cl, k in acts})))
    apw = [(c, t, cl) for c in ('AP',) for t, cl, k in K[c]['def'] if t in ('Verifier', 'Reporter', 'Assurance Program', 'AP', '4.1', '4.2', 'Assurance')]
    ok('B11 black, About Assurance Program: the names Assurance Program, Verifier, Reporter, the code AP and the numbers 4.1, 4.2 are orange', len(apw) >= 7 and all(cl == O for c, t, cl in apw), apw)
    bluew = [(c, t, cl) for c in K for t, cl, k in K[c]['def'] if 'c-blue' in k and not re.fullmatch(CODE + r'|S\*|[1-4](\.\d)+', t)]
    bluec = [(c, t, cl) for c in K for t, cl, k in K[c]['def'] if re.fullmatch(r'S[A-Za-z]{1,2}(\.\d)*|S\*', t)]
    bluen = [(c, t, cl) for c in K for t, cl, k in K[c]['def'] if re.fullmatch(r'3(\.\d)+', t)]
    ok('B8 black: the blue names stay white (%d words); 12:14 the blue codes of the sentences are white (%d); the blue numbers are ' % (len(bluew), len(bluec)) + NBT + ' (%d)' % len(bluen), len(bluew) > 60 and all(cl == WH for c, t, cl in bluew) and len(bluec) >= 30 and all(cl == WH for c, t, cl in bluec) and len(bluen) >= 25 and all(cl == NB for c, t, cl in bluen), ([x for x in bluew if x[2] != WH][:3], [x for x in bluec if x[2] != WH][:3], [x for x in bluen if x[2] != NB][:3]))
    others = [(c, t, cl) for c in K for t, cl, k in K[c]['def'] if re.fullmatch(r'(?:DS|V[A-Za-z]{1,2}|V\*|AP|AV|AR|[CDH]?TV)(\.\d)*|[124](\.\d)+', t)]
    ok('B13 black: every other code and number of the sentences is in its USM colour (%d: gold, red, orange)' % len(others), len(others) >= 80 and all(cl == (fam_num(t) if t[0].isdigit() else G if t == 'V*' else fam_code(t)) for c, t, cl in others), [x for x in others if x[2] != (fam_num(x[1]) if x[1][0].isdigit() else G if x[1] == 'V*' else fam_code(x[1]))][:4])
    one = [(c, [x for x in K[c]['def'] if x[0] == '1']) for c in ('DS', 'VPr')]; l1 = [li for c in ('DS', 'VPr', 'VPr.1', 'VPr.1.1') for li in K[c]['can'] if li['t'].startswith('1 ')]
    ok('B9 NEW black: the relationship 1 has its number gold: "(1)" in the sentences of the Digital System and the Value Process, and the line "1 creates value" (its action white)', all(v and v[0][1] == G for c, v in one) and len(l1) == 4 and all(li['t'] == '1 creates value' and [cl for t, cl, k in li['p']] == [G, ink] for li in l1), (one, l1[:1]))
    P = None
    if os.path.exists(OLDP) and not is706:
        P = visit(p, OLDP, 'dark', 'en', scene=True); assert P['ver'].strip() == 'v706', P['ver']
        same = {c: (norm706(K[c]), norm706(P['cards'][c])) for c in K}; diff = {c: v for c, v in same.items() if v[0] != v[1]}
        ok('B4 against v706: for every icon the same relationships with the same actions and the same icons at their ends (the old names set aside): only what is shown changed', not diff and sum(len(v[0]) for v in same.values()) > 150, list(diff.items())[:2])
        ok('B10 against v706: the words of every sentence are the same, letter for letter', all(K[c]['deftext'] == P['cards'][c]['deftext'] and K[c]['head'] == P['cards'][c]['head'] for c in K), [c for c in K if K[c]['deftext'] != P['cards'][c]['deftext']][:3])
    else: print('   (no v706 page to compare with, or this is v706: the comparisons B4, B10, C1, C4 are not made)', flush=True)
    # ---- C. black, outside the card ---------------------------------------------------------------------------------------------------
    a = N['scene']; A = a['arrows']; numbered = [x for x in A if x['n']]
    L711 = {'1': 'rgb(255, 192, 0)', '2': 'rgb(192, 0, 0)', '3': 'rgb(0, 0, 255)', '4': 'rgb(255, 153, 0)'}      # v711 (Jacques, 7 Dec 2026, 16:29: 'we have to go back to USM colored lines'): from v711 the line and the head of an arrow are in the colour of its family on black again; its action stays white
    lk = lambda x: (x['line'] == x['head'] == L711.get(x['lab'][:1])) if V711 else (x['line'] == WH and x['head'] == WH)
    ok(('C2 black, the arrows of the canvas (%d), from v711: the line and the head in the colour of the family, the action white' if V711 else 'C2 black, the arrows of the canvas (%d): the line, the head and the action are white') % len(A), len(A) > 5 and all(lk(x) and x['words'] == WH for x in A), [x for x in A if not (lk(x) and x['words'] == WH)][:3])
    ok('C5 12:11 black, the arrows of the canvas: the number of every arrow is in its USM colour (%d arrows; gold, red, ' % len(numbered) + NBT + ' and orange are there)', len(numbered) > 5 and all(x['num'] == fam_num_black(x['n']) for x in numbered) and {x['num'] for x in numbered} == {G, RD, NB, O}, [(x['lab'], x['num']) for x in numbered if x['num'] != fam_num_black(x['n'])][:4])
    if P:
        b = P['scene']
        # v709 (Jacques, 7 Dec 2026, 12:14: 'red everywhere': yes): outside the card too a red name is red on black and the action terms of a sentence are white; the name under a threat icon is red
        V709 = int(re.sub(r'\D', '', N['ver']) or 0) >= 709
        okw = lambda x, y: x == y or (V709 and x[0] == y[0] and ((x[1] == RD and y[1] == WH and not ACT.match(x[0])) or (x[1] == WH and y[1] in (G, O, RD) and ACT.match(x[0])))) or (V710 and x[0] == y[0] and re.fullmatch(r'3(\.\d)+', x[0]) and x[1] == WH and y[1] == B)
        dw = [(x, y) for x, y in zip(a['words'], b['words']) if x != y]
        ok('C1 black, outside the card and the arrows: every coloured USM word, number and code is painted as in v706 (%d pieces)' % len(a['words']) + ('; from v709 the red names are red and the action terms white' + (', from v710 the blue numbers white' if V710 else '') + ' (%d pieces)' % len(dw) if V709 else ''), len(a['words']) == len(b['words']) and all(okw(x, y) for x, y in zip(a['words'], b['words'])) and len(a['words']) > 30 and (bool(dw) == V709), [p for p in dw if not okw(*p)][:4])
        nm = lambda L: [re.sub(r'text:rgb\(192, 0, 0\):none', 'text:rgb(255, 255, 255):none', i) if V709 else i for i in L]
        ok('C4 black: the icons (%d) are painted as in v706' % len(a['icons']) + (' (from v709 the name under a threat icon is red)' if V709 else '') + ', and the arrows have the same words', nm(a['icons']) == nm(b['icons']) and [x['lab'] for x in A] == [x['lab'] for x in b['arrows']], '')
    sc = N['scene_card']
    ok('C3 NEW black, an icon selected on a drawing (the Value Data "Card numbers" of the example): its card About Value Data has the same colours', sc and sc['head'] == 'About Value Data' and [c for t, c, k in sc['def'] if t in ('Value Data', 'Code', 'Data', 'Hardware', 'threatened', 'data threat')] == [G, G, G, G, WH, RD], sc and sc['def'][:12])
    # ---- E (first part). the language changed and changed back with the card open ----------------------------------------------------
    f0, f1, f2 = N['flip']
    ok('E4 the language changed to Japanese and back with the card open: the card is as before, words and colours', f2 == f0 and re.search(r'[぀-ヿ一-鿿]', f1['can'][0]['t']), [x for x in zip(f0['can'], f2['can']) if x[0] != x[1]][:2])
    # ---- D. the white background ------------------------------------------------------------------------------------------------------
    Lt = visit(p, NAV, 'light', 'en'); kl = Lt['cards']; iw = INK['light']
    ok('D1 NEW white: About Value Code: "Value Code" one gold piece, Code, Data, Hardware gold, the action terms in colour (enables, controlled gold; threatened red), "code threat" red', find(kl['VC'], 'Value Code') == [G] and find(kl['VC'], 'Code') == [G] and find(kl['VC'], 'Hardware') == [G] and find(kl['VC'], 'enables') == [G] and find(kl['VC'], 'controlled') == [G] and find(kl['VC'], 'threatened') == [RD] and find(kl['VC'], 'code threat') == [RD], kl['VC']['def'][:14])
    ok('D2 white: the blue names, action terms and codes are blue (Security Asset, enables, controlled, SA, SPr on the card of the Security Asset)', find(kl['SA'], 'Security Asset') == [B] and all(c == B for t, c, k in kl['SA']['def'] if t in ('enables', 'enabled', 'controlled', 'SA', 'SPr', '3.3')) and len([1 for t, c, k in kl['SA']['def'] if t in ('enables', 'enabled', 'controlled', 'SA', 'SPr', '3.3')]) >= 6, kl['SA']['def'][:10])
    actw = [(c, t, cl, k) for c in kl for t, cl, k in kl[c]['def'] if ACT.match(t)]
    ok('D5 12:11 white: every action term of every sentence is in a USM colour (%d), none in ink' % len(actw), len(actw) >= 50 and all(cl in (G, RD, B, O) for c, t, cl, k in actw), [x for x in actw if x[2] not in (G, RD, B, O)][:4])
    bad = []; nl = 0
    for c in kl:
        for li in kl[c]['can']:
            n, cn, act, cod = line_parts(li); f = fam_num(n) if re.match(r'[1-4]', n) else None; nl += 1
            if cn != (f or iw) or any(cl != (f or iw) for t, cl in act) or not act or any(cl != fam_code(t) for t, cl in cod): bad.append((c, li['t'], cn, act[:2], [x for x in cod if x[1] != fam_code(x[0])][:2]))
    ok('D3 12:11 white: the list "It can link" is in colour (%d lines): a line has the colour of its relationship, number, action and arrow (gold, red, blue, orange; ⊂ ⊃ in ink), and every code its own USM colour, the blue ones blue' % nl, not bad and nl > 180, bad[:4])
    ok('D4 white: the list has the same lines as on black', all([li['t'] for li in kl[c]['can']] == [li['t'] for li in K[c]['can']] for c in kl) and len(kl) == 30, '')
    # ---- E. Japanese ---------------------------------------------------------------------------------------------------------------------
    sub = ['VC', 'VPr', 'SPr', 'DTV', 'VER', 'SPe', 'SA']
    J = visit(p, NAV, 'dark', 'ja', which=sub); kj = J['cards']; JP = re.compile(r'[぀-ヿ一-鿿]')
    eng = [(c, li['t']) for c in kj for li in kj[c]['can'] if re.search(r'[a-z]{3,}', li['t']) or not JP.search(li['t'])]
    ok('E1 Japanese: every line of the list is in Japanese (%d lines), and the title and the sentence of the card too' % sum(len(kj[c]['can']) for c in kj), not eng and all(JP.search(kj[c]['head']) and JP.search(kj[c]['deftext']) for c in kj), eng[:3])
    bad = [(c, li['t'], t, cl) for c in kj for li in kj[c]['can'] for t, cl, k in li['p'][1:] for tok in re.findall(r'[A-Z][A-Za-z]*(?:\.\d)*', t) if not re.fullmatch(CODE, t) or cl != black_code(tok)]
    j11 = [li for li in kj['VC']['can'] if li['t'].startswith('1.1 ')]; j1 = [li for li in kj['VPr']['can'] if li['t'].startswith('1 ')]
    ok('E2 NEW Japanese, black: the codes of the list in their USM colour, the blue ones white; "1.1 支える → VA": gold, white, gold; "1 価値を創出する": the number gold, without VAL', not bad and j11 and j11[0]['t'] == '1.1 支える → VA' and [cl for t, cl, k in j11[0]['p']] == [G, ink, G] and j1 and j1[0]['t'] == '1 価値を創出する' and [cl for t, cl, k in j1[0]['p']] == [G, ink], (bad[:2], j11, j1))
    ok('E3 Japanese: the sentence is one whole piece, as before (the dictionary translates the whole sentence; no colour inside it)', all(len(kj[c]['def']) == 1 for c in kj), [(c, len(kj[c]['def'])) for c in kj])
    errs = N['errs'] + Lt['errs'] + J['errs']; ok('G no page error', not errs, errs)
print('\n%d of %d passed' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)

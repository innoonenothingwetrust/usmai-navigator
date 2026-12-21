"""t_k707.py (v707, Jacques 7 Dec 2026 11:26, on the card "About Value Code" of the right panel, black background: "the coloring is very
   inconsistent. Code data hardware should be gold. Threat should be red. And where it says it can link, 1.1 is gold, enabled is white,
   VA is white. It should be gold. All those things, VPE, VOP, what is VOP and VTL? Controllers and operators?")
   The card "About <icon>" of the right panel of the canvas: its sentence and its list "It can link".
   A. black, the card About Value Code: the names, the three components, the red words, the actions, the list;
   B. black, the card of every icon of the palette: no old name (VOp, VCtl, SOp, SCtl, VER, REP, VAL), every code in the colour of its
      family, every line in the colour of its relationship, no name or code cut in two, the red words red, the blue words white;
      and the relationships and the icons they join are those of v706 (only what is shown changed);
   C. black, outside the card: every USM word, number, arrow and icon is painted as in v706;
   D. the white background: the sentence gets the same corrections, the list stays in ink;
   E. Japanese: the list is in Japanese with its colours, the sentence is whole as before; back to English the card is as it was.
   usage: [NAV_HTML=/path/page.html] python3 t_k707.py      (on v706 the checks marked NEW fail)"""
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
  const words=[...document.querySelectorAll('.c-red,.c-blue,.c-gold,.c-orange,.usm-k')].filter(e=>!e.closest('.bd-about')&&vis(e)).map(e=>[(e.textContent||'').trim().slice(0,40), e instanceof SVGElement?S(e,'fill'):S(e,'color')]);
  const arrows=[...document.querySelectorAll('#bdsvg .bd-e')].map(g=>{const p=g.querySelector(':scope > path:not(.bd-eh)'), t=g.querySelector('.bd-lt:not(.bd-ev)'); return [(t&&t.textContent||'').trim(), p?S(p,'stroke'):'', t?S(t,'fill'):'']});
  const icons=[...document.querySelectorAll('#bdsvg g.bd-n')].map(g=>[...g.querySelectorAll('*')].filter(e=>e instanceof SVGGraphicsElement && !(e instanceof SVGGElement)).map(e=>e.tagName+':'+S(e,'fill')+':'+S(e,'stroke')).join('|'));
  return {words, arrows, icons}}"""
CODE = r'(?:DS|SS|AP|AV|AR|CTV|DTV|HTV|TV|SPo|SPe|SPr|SA|SC|SD|SH|VPe|VPr|VA|VC|VD|VH)(?:\.\d){0,2}'
OLD = re.compile(r'(?<![A-Za-z])(VOp|VCtl|SOp|SCtl|VER|REP|VAL)(?![A-Za-z])')
def fam_code(c):
    k = c.split('.')[0]; return RD if k.endswith('TV') else O if k in ('AP', 'AV', 'AR') else B if k.startswith('S') else G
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
def pieces(card, part='def'): return card[part] if part == 'def' else [x for li in card['can'] for x in li['p']]
def find(card, text): return [c for t, c, k in card['def'] if t == text]
def norm706(card):
    """the list of v706 with the old names set aside: {relationship: (to, from)}"""
    o = {}
    for li in card['can']:
        m = re.match(r'^(\S+) ([a-z ]+?)(?: → ([^←·]+?))?(?: ·)?(?: ← (.+))?$', li['t']); assert m, li['t']
        fix = lambda s: tuple(sorted({'VER': 'AV', 'REP': 'AR'}.get(x, x) for x in (s or '').replace(' ', '').split(',') if x and x not in ('VOp', 'VCtl', 'SOp', 'SCtl', 'VAL')))
        o[m.group(1)] = (m.group(2), fix(m.group(3)), fix(m.group(4)))
    return o
with sync_playwright() as p:
    NAV = os.environ.get('NAV_HTML', '/home/claude/site/index.html'); OLDP = '/home/claude/site/index_v706.html'
    N = visit(p, NAV, 'dark', 'en', scene=True, flip=True); print('page', N['ver'], '· palette', len(N['palette']), 'buttons,', len(N['cards']), 'different icons', flush=True)
    is706 = N['ver'].strip() == 'v706'; K = N['cards']; ink = INK['dark']
    # ---- A. black: the card About Value Code ----------------------------------------------------------------------------------------
    vc = K['VC']; d = vc['def']
    ok('A1 NEW black, About Value Code: "Value Code" is one gold piece, and Code, Data, Hardware are gold', find(vc, 'Value Code') == [G] and find(vc, 'Code') == [G] and find(vc, 'Data') == [G] and find(vc, 'Hardware') == [G], [x for x in d if re.search('Code|Data|Hardware|Value', x[0])])
    ok('A2 NEW black, About Value Code: "threatened" and "code threat" are red', find(vc, 'threatened') == [RD] and find(vc, 'code threat') == [RD], [x for x in d if 'threat' in x[0]])
    ok('A3 NEW black, About Value Code: the actions of the value side, "enables" and "controlled", are gold', find(vc, 'enables') == [G] and find(vc, 'controlled') == [G], [x for x in d if re.search('enable|control', x[0])])
    col = [(t, c) for t, c, k in d if c != ink]
    ok('A4 black, About Value Code: the codes VC, VA and the numbers 1.1, 1.3 are gold, 2.1 is red, and the rest of the sentence is white', find(vc, 'VC') == [G, G] and find(vc, 'VA') == [G] and find(vc, '1.1') == [G] and find(vc, '1.3') == [G] and find(vc, '2.1') == [RD] and all(c in (G, RD) for t, c in col) and vc['deftext'].startswith('Value Code (VC): one of the exactly three Asset Components'), col)
    L = {li['t'].split(' ')[0]: li for li in vc['can']}
    ok('A5 NEW black, the list of Value Code: "1.1 enable → VA" is gold: number, action and code', L['1.1']['t'] == '1.1 enable → VA' and [c for t, c, k in L['1.1']['p']] == [G, G, G], L['1.1'])
    ok('A6 NEW black, the list of Value Code: "1.3 control ← VPe", gold, and no VOp or VCtl', L['1.3']['t'] == '1.3 control ← VPe' and all(c == G for t, c, k in L['1.3']['p']), L['1.3'])
    ok('A7 NEW black, the list of Value Code: "2.1 threaten ← TV, TV.1, TV.1.1, CTV" is red', L['2.1']['t'] == '2.1 threaten ← TV, TV.1, TV.1.1, CTV' and all(c == RD for t, c, k in L['2.1']['p']), L['2.1'])
    b3 = [L[k] for k in ('3.1', '3.6', '3.9.1')]
    ok('A8 NEW black, the list of Value Code: on a 3.x line the number is blue, the action white, the codes blue', all(li['p'][0][1] == B and li['p'][1][1] == ink and all((c == B) == bool(re.fullmatch(CODE, t)) for t, c, k in li['p'][1:]) and any(c == B for t, c, k in li['p'][1:]) for li in b3), b3)
    # ---- B. black: the card of every icon of the palette ------------------------------------------------------------------------------
    ok('B0 the palette offers 33 buttons and 30 different icons, and each has its card', len(N['palette']) == 33 and len(K) == 30 and all(K[c] and K[c]['def'] and K[c]['can'] for c in K), (len(N['palette']), len(K)))
    old = {c: [li['t'] for li in K[c]['can'] if OLD.search(li['t'])] for c in K}; old = {c: v for c, v in old.items() if v}
    ok('B1 NEW black: no list names VOp, VCtl, SOp, SCtl, VER, REP or VAL', not old, list(old.items())[:3])
    pal = {{'VER': 'AV', 'REP': 'AR'}.get(c, c) for c in K}; bad = []; ncode = 0
    for c in K:
        for li in K[c]['can']:
            for t, cl, k in li['p'][1:]:
                for tok in re.findall(r'[A-Z][A-Za-z]*(?:\.\d)*', t):
                    ncode += 1
                    if tok not in pal or not re.fullmatch(CODE, t) or cl != fam_code(tok): bad.append((c, li['t'], t, cl))
    ok('B2 NEW black: every code of every list is an icon of the palette, a piece of its own, in the colour of its family (%d codes)' % ncode, not bad and ncode > 500, bad[:4])
    bad = []
    for c in K:
        for li in K[c]['can']:
            n, cn = li['p'][0][0], li['p'][0][1]; act = [(t, cl) for t, cl, k in li['p'][1:] if not re.fullmatch(CODE, t)]; f = fam_num(n) if re.match(r'[1-4]', n) else None
            want_n = f or ink; want_a = ink if f in (None, B) else f
            if cn != want_n or any(cl != want_a for t, cl in act) or not act: bad.append((c, li['t'], cn, act[:2]))
    ok('B3 NEW black: a line has the colour of its relationship, number and action (1 and 1.x gold, 2.x red, 4.x orange; 3.x the number blue and the action white; ⊂ ⊃ white)', not bad, bad[:4])
    cut = [(c, t) for c in K for t, cl, k in K[c]['def'] if cl == ink and (re.match(r'^\.\d', t) or re.search(r'(?<![\w.])' + CODE + r'(?![\w*])', t))]
    ok('B5 NEW black: in no sentence is a code left white or cut in two (VPr.1, SPr.1.1, SPe, AV, AR)', not cut, cut[:5])
    names = [(c, t, cl) for c in K for t, cl, k in K[c]['def'] if re.fullmatch(r'(Value|Security) (Code|Data|Hardware|Sub-Process|Sub-Sub-Process)', t)]
    part = [(c, t) for c in K for i, (t, cl, k) in enumerate(K[c]['def']) if t in ('Value', 'Security') and i + 1 < len(K[c]['def']) and re.match(r'^(Code|Data|Hardware|Sub-)', K[c]['def'][i + 1][0])]
    ok('B6 NEW black: Value Code / Data / Hardware / Sub-Process / Sub-Sub-Process are one gold piece each, the Security ones one piece each (white on black)', len(names) >= 14 and not part and all(cl == (G if t.startswith('Value') else WH) for c, t, cl in names), (len(names), part[:3], [x for x in names if x[2] not in (G, WH)][:3]))
    RW = re.compile(r'^(risk|threats?|threatens|threatened|threat vector|(code|data|hardware) threat|exploit|code, data (or|and) hardware threat vectors)$', re.I)
    reds = [(c, t, cl) for c in K for t, cl, k in K[c]['def'] if RW.match(t)]
    left = [(c, t) for c in K for t, cl, k in K[c]['def'] if cl != RD and re.search(r'(?<![A-Za-z])(threat\w*|risk\w*|exploit)(?![A-Za-z])', t, re.I)]
    ok('B7 NEW black: every red USM word of every sentence is red (%d words: threat, threats, threatens, threatened, risk, Threat Vector, code threat, exploit ...), and none is left in white' % len(reds), len(reds) >= 30 and all(cl == RD for c, t, cl in reds) and not left, ([x for x in reds if x[2] != RD][:4], left[:4]))
    apw = [(c, t, cl) for c in ('AP',) for t, cl, k in K[c]['def'] if t in ('verifies', 'asserts', 'Verifier', 'Reporter', 'Assurance Program', 'AP', '4.1', '4.2')]
    ok('B11 NEW black, About Assurance Program: its two actions "verifies" and "asserts" are orange, like Verifier, Reporter, AP, 4.1 and 4.2', len(apw) >= 8 and all(cl == O for c, t, cl in apw) and {'verifies', 'asserts'} <= {t for c, t, cl in apw}, apw)
    blues = [(c, t, cl) for c in K for t, cl, k in K[c]['def'] if 'c-blue' in k and not re.fullmatch(CODE + r'|S\*|[1-4](\.\d)+', t)]
    ok('B8 black: the blue USM words stay white (%d words), their codes and numbers blue' % len(blues), len(blues) > 60 and all(cl == WH for c, t, cl in blues) and all(cl == B for c in K for t, cl, k in K[c]['def'] if re.fullmatch(r'S[A-Za-z]{1,2}(\.\d)*|3(\.\d)+', t)), [x for x in blues if x[2] != WH][:4])
    one = [(c, [x for x in K[c]['def'] if x[0] == '1']) for c in ('DS', 'VPr')]; l1 = [li for c in ('DS', 'VPr', 'VPr.1', 'VPr.1.1') for li in K[c]['can'] if li['t'].startswith('1 ')]
    ok('B9 NEW black: the relationship 1 is gold: "(1)" in the sentences of the Digital System and the Value Process, and the line "1 creates value"', all(v and v[0][1] == G for c, v in one) and len(l1) == 4 and all(li['t'] == '1 creates value' and all(cl == G for t, cl, k in li['p']) for li in l1), (one, l1[:1]))
    if os.path.exists(OLDP) and not is706:
        P = visit(p, OLDP, 'dark', 'en', scene=True); assert P['ver'].strip() == 'v706', P['ver']
        same = {c: (norm706(K[c]), norm706(P['cards'][c])) for c in K}; diff = {c: v for c, v in same.items() if v[0] != v[1]}
        ok('B4 against v706: for every icon the same relationships with the same actions and the same icons at their ends (the old names set aside): only what is shown changed', not diff and sum(len(v[0]) for v in same.values()) > 150, list(diff.items())[:2])
        ok('B10 against v706: the words of every sentence are the same, letter for letter', all(K[c]['deftext'] == P['cards'][c]['deftext'] and K[c]['head'] == P['cards'][c]['head'] for c in K), [c for c in K if K[c]['deftext'] != P['cards'][c]['deftext']][:3])
        # ---- C. black, outside the card ---------------------------------------------------------------------------------------------
        a, b = N['scene'], P['scene']
        ok('C1 black, outside the card: every coloured USM word, number and code is painted as in v706 (%d pieces)' % len(a['words']), a['words'] == b['words'] and len(a['words']) > 30, [x for x in zip(a['words'], b['words']) if x[0] != x[1]][:4])
        ok('C2 black: the arrows of the canvas (%d, white since v706) and the icons (%d) are painted as in v706' % (len(a['arrows']), len(a['icons'])), a['arrows'] == b['arrows'] and a['icons'] == b['icons'] and len(a['arrows']) > 5 and all(x[1] == WH for x in a['arrows']), '')
        redout = [x for x in a['words'] if re.fullmatch(r'[A-Za-z ]+', x[0]) and RW.match(x[0])]
        print('   red USM words outside the card in this view:', redout[:6], flush=True)
    else: print('   (no v706 page to compare with, or this is v706: the comparisons B4, B10, C1, C2 are not made)', flush=True)
    sc = N['scene_card']
    ok('C3 NEW black, an icon selected on a drawing (the Value Data "Card numbers" of the example): its card About Value Data has the same colours', sc and sc['head'] == 'About Value Data' and [c for t, c, k in sc['def'] if t in ('Value Data', 'Code', 'Data', 'Hardware', 'threatened', 'data threat')] == [G, G, G, G, RD, RD], sc and sc['def'][:12])
    # ---- E (first part). the language changed and changed back with the card open ----------------------------------------------------
    f0, f1, f2 = N['flip']
    ok('E4 the language changed to Japanese and back with the card open: the card is as before, words and colours', f2 == f0 and re.search(r'[぀-ヿ一-鿿]', f1['can'][0]['t']), [x for x in zip(f0['can'], f2['can']) if x[0] != x[1]][:2])
    # ---- D. the white background ------------------------------------------------------------------------------------------------------
    sub = ['VC', 'VPr', 'SPr', 'DTV', 'VER', 'SPe', 'SA']
    Lt = visit(p, NAV, 'light', 'en', which=sub); kl = Lt['cards']; iw = INK['light']
    ok('D1 NEW white: About Value Code: "Value Code" one gold piece, Code, Data, Hardware and the actions gold, the red words red', find(kl['VC'], 'Value Code') == [G] and find(kl['VC'], 'Code') == [G] and find(kl['VC'], 'Hardware') == [G] and find(kl['VC'], 'enables') == [G] and find(kl['VC'], 'threatened') == [RD] and find(kl['VC'], 'code threat') == [RD], kl['VC']['def'][:14])
    ok('D2 white: the blue USM words are blue (Security Asset, enables, controlled on the card of the Security Asset)', find(kl['SA'], 'Security Asset') == [B] and all(c == B for t, c, k in kl['SA']['def'] if t in ('enables', 'enabled', 'controlled', 'SA', 'SPr', '3.3')), kl['SA']['def'][:10])
    notink = [(c, li['t'], x) for c in kl for li in kl[c]['can'] for x in li['p'] if x[1] != iw]
    ok('D3 white: the list "It can link" is all in ink, as before (no colour there on white)', not notink and sum(len(kl[c]['can']) for c in kl) > 40, notink[:3])
    ok('D4 white: the list has the same lines as on black', all([li['t'] for li in kl[c]['can']] == [li['t'] for li in K[c]['can']] for c in kl), '')
    # ---- E. Japanese ---------------------------------------------------------------------------------------------------------------------
    J = visit(p, NAV, 'dark', 'ja', which=sub); kj = J['cards']; JP = re.compile(r'[぀-ヿ一-鿿]')
    eng = [(c, li['t']) for c in kj for li in kj[c]['can'] if re.search(r'[a-z]{3,}', li['t']) or not JP.search(li['t'])]
    ok('E1 Japanese: every line of the list is in Japanese (%d lines), and the title and the sentence of the card too' % sum(len(kj[c]['can']) for c in kj), not eng and all(JP.search(kj[c]['head']) and JP.search(kj[c]['deftext']) for c in kj), eng[:3])
    bad = [(c, li['t'], t, cl) for c in kj for li in kj[c]['can'] for t, cl, k in li['p'][1:] for tok in re.findall(r'[A-Z][A-Za-z]*(?:\.\d)*', t) if not re.fullmatch(CODE, t) or cl != fam_code(tok)]
    j11 = [li for li in kj['VC']['can'] if li['t'].startswith('1.1 ')]; j1 = [li for li in kj['VPr']['can'] if li['t'].startswith('1 ')]
    ok('E2 NEW Japanese, black: the codes of the list in the colour of their family; "1.1 支える → VA" gold; "1 価値を創出する" gold, without VAL', not bad and j11 and j11[0]['t'] == '1.1 支える → VA' and all(cl == G for t, cl, k in j11[0]['p']) and j1 and j1[0]['t'] == '1 価値を創出する' and all(cl == G for t, cl, k in j1[0]['p']), (bad[:2], j11, j1))
    ok('E3 Japanese: the sentence is one whole piece, as before (the dictionary translates the whole sentence; no colour inside it)', all(len(kj[c]['def']) == 1 for c in kj), [(c, len(kj[c]['def'])) for c in kj])
    errs = N['errs'] + Lt['errs'] + J['errs']; ok('G no page error', not errs, errs)
print('\n%d of %d passed' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)

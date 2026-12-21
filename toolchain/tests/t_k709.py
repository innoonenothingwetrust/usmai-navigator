"""t_k709.py (v709, Jacques 7 Dec 2026, 12:14, on "Red words are red in this card only. In the other panels they stay white on black, as
   today. Say 'red everywhere' if you want it": "yes"; with his rule of 12:11: "On a black background, the acronyms and the numbers
   should always be USM colors, and any arrow or action term white.")
   On black, in the other panels: a red USM name is red; the action terms of a sentence are white; the connectors of the PAE view are white.
   A. black, the places themselves: the name under a threat icon, the zone THREAT, the checks, the Threat Registry, the PAE view, and what
      stays white (the two red tags of a PAE, the Delete button);
   B. black, the census of every visible piece of text of 26 views against v708: the only pieces whose colour changes are red names
      (white to red) and action terms (their colour to white);
   C. white, the same census against v708: no piece changes colour;
   D. Japanese, black: the red names are red there too.
   usage: [NAV_HTML=/path/page.html] python3 t_k709.py      (on v708 the checks marked NEW fail)"""
import sys, json, re, os, collections; sys.path.insert(0, '/home/claude/tests')
import census709 as C
from census709 import *          # the harness (Room, work, sync_playwright) and take, diff
res = []
def ok(name, cond, info=''):
    res.append(bool(cond)); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:1100]), flush=True)
G, RD, B, O, WH = 'rgb(255, 192, 0)', 'rgb(192, 0, 0)', 'rgb(0, 0, 255)', 'rgb(255, 153, 0)', 'rgb(255, 255, 255)'
ACT = re.compile(r'^(threatens|threatened|protects|protected|resources|resourced|secures|secured|detects|detected|corrects|corrected|validates|reports|creates value)$', re.I)
NAV = os.environ.get('NAV_HTML', '/home/claude/site/index.html'); OLDP = '/home/claude/site/index_v708.html'
def pieces(D, view, pred): return [x for x in D.get(view, []) if pred(x)]
with sync_playwright() as p:
    N = C.take(p, NAV, 'dark'); ver = N['_ver']; print('page', ver, '· views', len(N) - 2, '· pieces', sum(len(v) for k, v in N.items() if not k.startswith('_')), flush=True)
    is708 = ver == 'v708'; V711 = int(''.join(c for c in ver if c.isdigit()) or 0) >= 711
    L711 = {'1': 'rgb(255, 192, 0)', '2': 'rgb(192, 0, 0)', '3': 'rgb(0, 0, 255)', '4': 'rgb(255, 153, 0)'}      # v711 (Jacques, 7 Dec 2026, 16:29: 'we have to go back to USM colored lines'): from v711 the line and the head of an arrow are in the colour of its family on black again; its action stays white
    V710 = int(re.sub(r'\D', '', ver) or 0) >= 710; NB = WH if V710 else B   # v710 (Jacques, 7 Dec 2026, 13:47: 'blue numbers white', on black): from v710 a number of the blue family is white on black
    # ---- A. black: the places themselves --------------------------------------------------------------------------------------------
    bx = N['m-build · example']
    nm = {x[1]: x[2] for x in bx if x[0] == 'text.bd-nl'}
    ok('A1 NEW black, Build, the example: the name under the threat icon ("Data theft") is red; the names under the gold and orange icons keep their colour, under the blue icons they are white', nm.get('Data theft') == RD and nm.get('Payment processing') == G and nm.get('Compliance report') == O and nm.get('Encryption at rest') == WH and nm.get('Crypto service') == WH, nm)
    zones = {x[1]: x[2] for x in bx if x[0].startswith('text.') and x[3] == 'bdsvg' and x[1] in ('THREAT', 'VALUE', 'SECURITY', 'ASSURANCE')}
    ok('A2 NEW black, Build: the label THREAT of the zone is red; VALUE gold, ASSURANCE orange, SECURITY white, as before', zones.get('THREAT') == RD and zones.get('VALUE') == G and zones.get('ASSURANCE') == O and zones.get('SECURITY') == WH, zones)
    sent = [x for v in ('m-build · example', 'm-work · bank example day 3') for x in N[v] if x[0].startswith('span.c-')]
    rn = [x for x in sent if x[0] == 'span.c-red' and not ACT.match(x[1])]; acts = [x for x in sent if ACT.match(x[1])]
    ok('A3 NEW black, the checks of Build and of the project: the red names of the sentences are red (%d: threat, threats, risk ...)' % len(rn), len(rn) >= 12 and all(x[2] == RD for x in rn) and {'threat'} <= {x[1] for x in rn}, [x[:3] for x in rn if x[2] != RD][:4])
    ok('A4 NEW black, the same sentences: every action term is white (%d: threatens, threatened, protects, secures, detects, validates, reports ...)' % len(acts), len(acts) >= 40 and all(x[2] == WH for x in acts) and {'threatens', 'threatened', 'validates', 'reports', 'protects'} <= {x[1].lower() for x in acts}, ([x[:3] for x in acts if x[2] != WH][:4], sorted({x[1].lower() for x in acts})))
    kk = [x for x in N['m-threats · first threat'] if x[0] == 'span.k.kr']
    ok('A5 NEW black, Threat Registry, a threat class opened: the word "Threat" before each threat is red (%d)' % len(kk), len(kk) >= 50 and all(x[2] == RD and x[1] == 'Threat' for x in kk), [x[:3] for x in kk if x[2] != RD][:3])
    tags = [x for x in N['m-chains'] if x[0] in ('button.tag.tq-r', 'span.tag.tq-s') or (x[0] == 'span.tk' and x[1] in ('Threat', 'Source'))]
    ok('A6 black, Expressions, a PAE: its two red tags (Threat ..., Source ...) stay white on their dark red chip', len(tags) >= 4 and all(x[2] == WH for x in tags), [x[:3] for x in tags])
    inh = [x for x in N['m-bia · with the bank example'] if x[1] == 'Inherent risk' and x[0] == 'tspan.bia-cr']
    ok('A8 NEW black, the BIA: "Inherent risk" is red', inh and all(x[2] == RD for x in inh), [x[:3] for x in inh])
    # the lines of the PAE view, the Delete button, the ✗ of the BIA, the arrows of the canvas: read on the page
    C._s.NAV = NAV; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    def theme(t, lang='en'): pg.evaluate("([t,l])=>{localStorage.setItem('usm-pae-explorer-theme',t); localStorage.setItem('usm-lang',l); localStorage.setItem('usm-iss','0'); localStorage.removeItem('usm-build')}", [t, lang]); R.reload(pg)
    PV = "()=>[...document.querySelectorAll('svg.pv .pv-e')].filter(e=>e.getBoundingClientRect().width>0).map(e=>[e.getAttribute('class'), getComputedStyle(e).stroke])"
    theme('dark'); pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(1600); ld = pg.evaluate(PV)
    PV711 = {'pv-er': L711['2'], 'pv-eb': L711['3'], 'pv-eo': L711['4']}
    ok(('A9 black, the PAE view, from v711: its three connectors are in their USM colour again (2.x red, 3.x blue, 4.x orange)' if V711 else 'A9 NEW black, the PAE view: its three connectors (2.x, 3.x, 4.x) are white'), len(ld) == 3 and all(c == (PV711.get(k.split()[-1]) if V711 else WH) for k, c in ld), ld)
    pv = pg.evaluate("(()=>{const t=document.querySelector('svg.pv .pv-rel'); return [t.textContent.trim(), getComputedStyle(t).fill, [...t.querySelectorAll('.usm-k')].map(k=>[k.textContent, getComputedStyle(k).fill])]})()")
    ok('A7 black, the PAE view: in "2.2 threatens SPr" the number is red, the action white, the code blue', pv == ['2.2 threatens SPr', WH, [['2.2', RD], ['SPr', B]]], pv)
    pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300)
    if pg.query_selector('[data-bd-act="ex-pick"]'): pg.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); pg.wait_for_timeout(500)
    pg.select_option('#bd-ex', 'l3-data'); pg.wait_for_timeout(1700)
    pt = pg.evaluate("(l)=>{const g=[...document.querySelectorAll('#bdsvg g.bd-n')].find(g=>g.textContent.includes(l)); if(!g) return null; const r=g.getBoundingClientRect(); return [r.x+r.width/2, r.y+r.height/2-8]}", 'Data theft'); pg.mouse.click(pt[0], pt[1]); pg.wait_for_timeout(900)
    dl = pg.evaluate("(()=>{const b=document.querySelector('.bd-fit.bd-delset'); return b?[b.textContent.trim(), getComputedStyle(b).color]:null})()")
    ok('A10 black, the canvas: the Delete button is white, as before (not a USM word)', dl and dl[0].startswith('Delete') and dl[1] == WH, dl)
    ar = pg.evaluate("()=>[...document.querySelectorAll('#bdsvg .bd-e')].map(g=>{const p=g.querySelector(':scope > path:not(.bd-eh)'), t=g.querySelector('.bd-lt:not(.bd-ev)'), u=t&&t.querySelector('.usm-k'); return [(t&&t.textContent||'').trim(), getComputedStyle(p).stroke, t?getComputedStyle(t).fill:'', u?getComputedStyle(u).fill:'']})")
    fam = {'1': G, '2': RD, '3': NB, '4': O}
    ok(('A11 black, the arrows of the canvas, from v711: line in the colour of its family, action white, number in its USM colour (%d arrows)' if V711 else 'A11 black, the arrows of the canvas are as in v708: line and action white, number in its USM colour (%d arrows)') % len(ar) + ('; from v710 the blue numbers are white' if V710 else ''), len(ar) > 5 and all(a[1] == (L711[a[0][0]] if V711 else WH) and a[2] == WH and a[3] == fam[a[0][0]] for a in ar), ar[:3])
    theme('light'); pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(1600); ll = pg.evaluate(PV)
    ok('A13 white, the PAE view: its connectors keep their colours (blue, orange, red)', sorted(c for k, c in ll) == sorted([B, O, RD]), ll)
    # ---- D. Japanese, black ---------------------------------------------------------------------------------------------------------------
    theme('dark', 'ja'); pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(1500)
    pg.evaluate("(()=>{const e=document.querySelector('#t-threats tbody tr button, #t-threats tbody tr, .map button.vt, [data-tq]'); if(e) e.click()})()"); pg.wait_for_timeout(1800)
    jk = pg.evaluate("()=>[...document.querySelectorAll('.k.kr')].filter(e=>e.getBoundingClientRect().width>0).slice(0,40).map(e=>[e.textContent.trim(), getComputedStyle(e).color])")
    ok('D1 NEW Japanese, black, Threat Registry: the word before each threat ("脅威") is red', len(jk) >= 20 and all(c == RD and re.search(r'[぀-ヿ一-鿿]', t) for t, c in jk), jk[:3])
    errs = N['_errs'] + pg.errs[:3]; R.close()
    # ---- B, C. the census against v708 --------------------------------------------------------------------------------------------------
    if os.path.exists(OLDP) and not is708:
        P = C.take(p, OLDP, 'dark'); assert P['_ver'] == 'v708', P['_ver']; n, ch, un = C.diff(P, N)
        rednames = [c for c in ch if c[1] == WH and c[2] == RD and not ACT.match(c[4])]; actw = [c for c in ch if c[2] == WH and c[1] in (G, RD, O, B) and ACT.match(c[4])]; bluenum = [c for c in ch if V710 and c[1] == B and c[2] == WH and re.fullmatch(r'3\.\d(?:\.\d)?', c[4])]; other = [c for c in ch if c not in rednames and c not in actw and c not in bluenum]
        by = collections.Counter(c[0] for c in rednames)
        print('   census, black: pieces compared %d · changed %d · red names to red %d · action terms to white %d · other %d · stretches set aside (the games draw at random) %d' % (n, len(ch), len(rednames), len(actw), len(other), len(un)) + (' · blue numbers to white (from v710) %d' % len(bluenum) if V710 else ''), flush=True)
        print('   red names by element:', dict(by.most_common()), '· action terms:', dict(collections.Counter(c[4] for c in actw)), flush=True)
        ok('B1 NEW black, the census against v708 (%d pieces of text in %d views): the only pieces whose colour changes are red names, white to red (%d), and action terms, to white (%d)' % (n, len(N) - 2, len(rednames), len(actw)) + ('; and, from v710, the blue numbers, to white (%d)' % len(bluenum) if V710 else ''), n > 9000 and len(rednames) >= 100 and len(actw) >= 8 and not other and (not V710 or len(bluenum) >= 120) and len(un) <= 6 and all(u[0].startswith('m-games') for u in un), (other[:5], un[:3]))
        ok('B2 black: no action term turned red, and none is in colour outside a title', not [c for c in ch if c[2] == RD and ACT.match(c[4])] and not [x for v, L in N.items() if not v.startswith('_') for x in L if ACT.match(x[1]) and x[0].startswith('span.c-') and x[2] != WH and not x[4]], [x[:3] for v, L in N.items() if not v.startswith('_') for x in L if ACT.match(x[1]) and x[0].startswith('span.c-') and x[2] != WH and not x[4]][:5])
        Nl = C.take(p, NAV, 'light'); Pl = C.take(p, OLDP, 'light'); n2, ch2, un2 = C.diff(Pl, Nl)
        ok('C1 white, the census against v708 (%d pieces): no piece of text changes colour' % n2, n2 > 9000 and not ch2 and len(un2) <= 6, ch2[:5]); errs += Nl['_errs']
    else: print('   (no v708 page to compare with, or this is v708: the census comparisons B1, B2, C1 are not made)', flush=True)
    ok('G no page error', not errs, errs)
print('\n%d of %d passed' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)

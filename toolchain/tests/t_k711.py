"""t_k711.py (7 Dec 2026): v711, on the black background the lines are in their USM colour again.
   Jacques, 16:29: "What if I say I think the white lines across the board is a bad idea? Because then I just get a huge amount of white lines.
   I can't even tell which ones are threat lines and protection lines, so I think we have to go back to USM colored lines."
   16:39: "Would a slightly thicker line also help" (the thin lines of the PAE view; shown five ways, A to E); 16:42: "d".
   What is read, in the 26 views of the census (census709.take), on black and on white:
     every arrow drawn with the canvas's code (line, head, action word, number, width, dashes),
     every connector of a PAE view (colour, width, strength),
     every other shape of every drawing (stroke, fill, width, strength), counted by kind,
     every piece of text (colour).
   A. black: the line and the head of an arrow in the colour of its family, as in v704 arrow by arrow; the action word and the number as in v710.
   B. black: the connectors of the PAE view in their colour, at full strength, slightly thicker.
   C. black: nothing else moves against v710: every other shape, every piece of text.
   D. white: nothing moves against v710: arrows, connectors, shapes, text.
   usage: [NAV_HTML=/path/page.html] python3 t_k711.py      (on v710 the checks of A and B fail: its lines are white)"""
import sys, json, re, os, collections; sys.path.insert(0, '/home/claude/tests')
import census709 as C
from census709 import *          # the harness (Room, work, sync_playwright) and take, diff
res = []
def ok(name, cond, info=''):
    res.append(bool(cond)); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:1100]), flush=True)
G, RD, B, O, WH = 'rgb(255, 192, 0)', 'rgb(192, 0, 0)', 'rgb(0, 0, 255)', 'rgb(255, 153, 0)', 'rgb(255, 255, 255)'
FAMC = {'1': G, '2': RD, '3': B, '4': O}; NAME = {G: 'gold', RD: 'red', B: 'blue', O: 'orange', WH: 'white'}
NAV = os.environ.get('NAV_HTML', '/home/claude/site/index.html'); P704 = '/home/claude/site/index_v704.html'; P710 = '/home/claude/site/index_v710.html'
TEXT = C.GRAB
C.GRAB = "()=>{const T=(" + TEXT + ")();" + r""" const S=(e,p)=>getComputedStyle(e)[p]; const a=[], pv=[], o={};
  const head=(p)=>{const id=((p&&p.getAttribute('marker-end'))||'').replace(/^url\(["']?#|["']?\)$/g,''); const m=id&&document.getElementById(id); const q=m&&m.querySelector('path'); return q?S(q,'fill'):''};
  document.querySelectorAll('svg').forEach(s=>{const r=s.getBoundingClientRect(); if(!(r.width>0&&r.height>0)) return;
    s.querySelectorAll('.bd-e').forEach(g=>{const p=g.querySelector(':scope > path:not(.bd-eh)'), t=g.querySelector('.bd-lt:not(.bd-ev)'), u=t&&t.querySelector('.usm-k');
      a.push([(t&&t.textContent||'').replace(/\s+/g,' ').trim(), p?S(p,'stroke'):'', head(p), t?S(t,'fill'):'', u?S(u,'fill'):'', p?S(p,'strokeWidth'):'', p?S(p,'strokeDasharray'):'', u?(u.textContent||'').trim():''])});
    s.querySelectorAll('.pv-e').forEach(e=>{pv.push([(e.getAttribute('class')||'').replace('pv-e','').trim(), S(e,'stroke'), S(e,'strokeWidth'), S(e,'strokeOpacity')])});
    s.querySelectorAll('path,line,polyline,polygon,rect,circle,ellipse').forEach(e=>{ if(e.closest('.bd-e')||e.closest('marker')||e.classList.contains('pv-e')) return;
      const k=e.tagName+'|'+(e.getAttribute('class')||'')+'|'+S(e,'stroke')+'|'+S(e,'fill')+'|'+S(e,'strokeWidth')+'|'+S(e,'strokeOpacity')+'|'+S(e,'opacity'); o[k]=(o[k]||0)+1})});
  return {t:T, a:a, pv:pv, o:o}}"""
views = lambda D: [v for v in D if not v.startswith('_')]
part = lambda D, k: {v: D[v][k] for v in views(D)}
def pairs(A, Bx, k):
    """view by view: the lists of two builds side by side when they hold the same things in the same order; a view that does not align is set aside"""
    out, aside = [], []
    for v in views(A):
        x, y = A[v][k], (Bx.get(v) or {}).get(k, [])
        if [i[0] for i in x] == [i[0] for i in y]: out += [(v, i, j) for i, j in zip(x, y)]
        else: aside.append(v)
    return out, aside
with sync_playwright() as p:
    N = C.take(p, NAV, 'dark'); ver = N['_ver']; print('page', ver, '· views', len(views(N)), flush=True)
    R704 = C.take(p, P704, 'dark'); R710 = C.take(p, P710, 'dark'); assert R704['_ver'] == 'v704' and R710['_ver'] == 'v710', (R704['_ver'], R710['_ver'])
    errs = list(N['_errs'])
    # ---- A. black: the arrows ------------------------------------------------------------------------------------------------------------
    arr = [(v, x) for v in views(N) for x in N[v]['a']]; num = [(v, x) for v, x in arr if x[7][:1] in FAMC]; struct = [(v, x) for v, x in arr if x[7][:1] not in FAMC]
    where = collections.Counter(v for v, x in arr); byfam = collections.Counter(x[7][0] for v, x in num)
    print('   arrows on black: %d in %d views %s · by family %s · of structure %d' % (len(arr), len(where), dict(where), dict(sorted(byfam.items())), len(struct)), flush=True)
    bad = [(v, x[0], NAME.get(x[1], x[1]), NAME.get(x[2], x[2])) for v, x in num if not (x[1] == x[2] == FAMC[x[7][0]])]
    ok('A1 NEW black, the %d views of the census: every arrow with a number has its line and its head in the colour of its family (%d arrows: 1.x gold %d, 2.x red %d, 3.x blue %d, 4.x orange %d)' % (len(views(N)), len(num), byfam['1'], byfam['2'], byfam['3'], byfam['4']), len(num) >= 100 and all(byfam[f] >= 5 for f in '1234') and not bad, bad[:5])
    bad = [(v, x[0], x[1], x[2], x[6]) for v, x in struct if not (x[1] == x[2] and x[1] != WH and x[1] not in FAMC.values() and x[6] != 'none')]
    ok('A2 NEW black: an arrow of structure ("Decomposes into", "Composed of": no number) is grey and dashed, line and head (%d arrows)' % len(struct), len(struct) >= 10 and not bad, bad[:5])
    pr, aside = pairs(N, R704, 'a'); bad = [(v, x[0], x[1:3], y[1:3]) for v, x, y in pr if (x[1], x[2], x[5], x[6]) != (y[1], y[2], y[5], y[6])]
    ok('A3 NEW black: arrow by arrow, the line, the head, the width and the dashes are those of v704, this morning (%d arrows compared)' % len(pr), len(pr) >= 100 and not bad and all(v.startswith('m-games') for v in aside), (bad[:4], aside))
    pr, aside = pairs(N, R710, 'a'); bad = [(v, x[0], x[3:5], y[3:5]) for v, x, y in pr if (x[3], x[4]) != (y[3], y[4])]
    bw = [(v, x[0], x[3]) for v, x in arr if x[0] and x[3] != WH]; bn = [(v, x[0], x[4]) for v, x in num if x[4] != (WH if x[7][0] == '3' else FAMC[x[7][0]])]
    ok('A4 black: arrow by arrow, the action word and the number are those of v710 (%d arrows compared): the action white, the number in its colour, the blue numbers white' % len(pr), len(pr) >= 100 and not bad and not bw and not bn and all(v.startswith('m-games') for v in aside), (bad[:3], bw[:3], bn[:3], aside))
    old = [(v, x) for v in views(R710) for x in R710[v]['a']]
    ok('A5 the reference: in v710 the same arrows were white, line and head (%d arrows)' % len(old), len(old) >= 100 and all(x[1] == WH and x[2] == WH for v, x in old), [(v, x[0], x[1]) for v, x in old if x[1] != WH][:3])
    # ---- B. black: the connectors of the PAE view ---------------------------------------------------------------------------------------
    pv = [(v, x) for v in views(N) for x in N[v]['pv']]; pw = collections.Counter(v for v, x in pv); WANT = {'pv-er': (RD, '2.6px', '1'), 'pv-eb': (B, '2px', '1'), 'pv-eo': (O, '2px', '1')}
    print('   connectors of a PAE view on black: %d in %s' % (len(pv), dict(pw)), flush=True)
    bad = [(v, x) for v, x in pv if tuple(x[1:4]) != WANT.get(x[0])]
    ok('B1 NEW black, the PAE view: its connectors are in their USM colour (2.x red, 3.x blue, 4.x orange), at full strength, blue and orange 2 px wide, red 2.6 px (%d connectors in %d views)' % (len(pv), len(pw)), len(pv) >= 6 and {x[0] for v, x in pv} == set(WANT) and not bad, bad[:4])
    opv = [(v, x) for v in views(R710) for x in R710[v]['pv']]; OLDW = {'pv-er': (WH, '2px', '0.7'), 'pv-eb': (WH, '1.4px', '0.45'), 'pv-eo': (WH, '1.4px', '0.55')}
    ok('B2 the reference: in v710 they were white, at 45%, 55% and 70% of strength, 1.4 and 2 px wide', len(opv) == len(pv) and all(tuple(x[1:4]) == OLDW.get(x[0]) for v, x in opv), [(v, x) for v, x in opv if tuple(x[1:4]) != OLDW.get(x[0])][:3])
    # ---- C. black: nothing else moves against v710 --------------------------------------------------------------------------------------
    tot = sum(sum(N[v]['o'].values()) for v in views(N)); dif = [v for v in views(N) if N[v]['o'] != R710[v]['o']]; hard = [v for v in dif if not v.startswith('m-games')]
    det = [(v, [(k, N[v]['o'].get(k), R710[v]['o'].get(k)) for k in set(N[v]['o']) | set(R710[v]['o']) if N[v]['o'].get(k) != R710[v]['o'].get(k)][:3]) for v in hard][:3]
    ok('C1 NEW black: every other shape of every drawing is drawn as in v710, by stroke, fill, width and strength (%d shapes in %d views; set aside, a game that draws at random: %s)' % (tot, len(views(N)), dif or 'none'), tot >= 3000 and not hard, det)
    n, ch, un = C.diff(part(R710, 't'), part(N, 't'))
    ok('C2 NEW black, the census of the text against v710 (%d pieces): no piece of text changes colour' % n, n > 9000 and not ch and len(un) <= 6 and all(u[0].startswith('m-games') for u in un), (ch[:5], un[:3]))
    # ---- D. white: nothing moves against v710 -------------------------------------------------------------------------------------------
    Nl = C.take(p, NAV, 'light'); Rl = C.take(p, P710, 'light'); errs += Nl['_errs']
    la = [(v, x) for v in views(Nl) for x in Nl[v]['a']]; pr, aside = pairs(Nl, Rl, 'a'); bad = [(v, x, y) for v, x, y in pr if x != y]
    badc = [(v, x[0], x[1], x[2], x[3]) for v, x in la if x[7][:1] in FAMC and not (x[1] == x[2] == x[3] == FAMC[x[7][0]])]
    ok('D1 white: every arrow is as in v710, and in the colour of its family, line, head and words (%d arrows)' % len(pr), len(pr) >= 100 and not bad and not badc and all(v.startswith('m-games') for v in aside), (bad[:3], badc[:3], aside))
    lpv = [(v, x) for v in views(Nl) for x in Nl[v]['pv']]; LW = {'pv-er': (RD, '2px', '0.7'), 'pv-eb': (B, '1.4px', '0.45'), 'pv-eo': (O, '1.4px', '0.55')}
    ok('D2 white: the connectors of the PAE view are unchanged: their colour, 1.4 and 2 px, at 45%%, 55%% and 70%% of strength (%d connectors)' % len(lpv), len(lpv) >= 6 and all(tuple(x[1:4]) == LW.get(x[0]) for v, x in lpv) and [x for v in views(Rl) for x in Rl[v]['pv']] == [x for v, x in lpv], [(v, x) for v, x in lpv if tuple(x[1:4]) != LW.get(x[0])][:3])
    tot = sum(sum(Nl[v]['o'].values()) for v in views(Nl)); dif = [v for v in views(Nl) if Nl[v]['o'] != Rl[v]['o']]; hard = [v for v in dif if not v.startswith('m-games')]
    ok('D3 white: every other shape of every drawing is drawn as in v710 (%d shapes; set aside: %s)' % (tot, dif or 'none'), tot >= 3000 and not hard, hard[:3])
    n2, ch2, un2 = C.diff(part(Rl, 't'), part(Nl, 't'))
    ok('D4 white, the census of the text against v710 (%d pieces): no piece of text changes colour' % n2, n2 > 9000 and not ch2 and len(un2) <= 6, (ch2[:5], un2[:3]))
    ok('G no page error', not errs, errs)
print('%d checks, %d failed' % (len(res), res.count(False)))
print('exit', 0 if all(res) else 1)
sys.exit(0 if all(res) else 1)

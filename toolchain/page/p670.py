#!/usr/bin/env python3
"""p670.py: v669 -> v670 (25 Nov 2026). Quiet update, page only, date lines not moved.
Fault reported by Jacques, 16:53, on the course copy: he built a Digital System with Value Processes and sub-processes and
"the build on the canvas below still has a bunch of X's. I would assume that I would have had green ticks for the first two."
Cause: after a change on the canvas the Check pill was refreshed but the brief above the canvas was not: the list
"4 · Build on the canvas below" and the n/n counters on the Day tabs kept the state of the last full redraw
(the list said "0 on the canvas" while the pill said "3 of 7"). The fault is old: it is in v665 too.
Fix: one function, wkBriefSync, refreshes the list and the Day counters; it runs wherever the pill is refreshed, and after the notes.
usage: python3 nav/p670.py proj/v669.html proj/v670.html"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:100]); s = s.replace(a, b)
FN = """  function wkBriefSync(){ if (!bWork || typeof WK_DAYS === 'undefined') return; try { const D = WK_DAYS.find(x => x.d === WK.day) || WK_DAYS[0], ul = $('wk-checks'); if (D && ul) { const h = wkChecks(D).map(([ok, t]) => `<li class="${ok ? 'ok' : 'no'}">${ok ? '<i class="ck">✓</i>' : '<i class="nx">✗</i>'} ${usmColor(t)}</li>`).join(''); if (ul.innerHTML !== h) ul.innerHTML = h; } const prog = wkProgress(); document.querySelectorAll('#wk .wk-day').forEach((b, i) => { const sp = b.querySelector('.wk-prog'); if (sp && prog[i]) { const t = prog[i][0] + '/' + prog[i][1], c = 'wk-prog' + (prog[i][0] === prog[i][1] ? ' ok' : ''); if (sp.textContent !== t) sp.textContent = t; if (sp.className !== c) sp.className = c; } }); } catch(e) {} }
"""
rep("  function bChkPill(){ const c = bChecks(); let txt = '', done = false, col = '';", FN + "  function bChkPill(){ const c = bChecks(); let txt = '', done = false, col = '';")
rep("if (lb0) lb0.remove(); pill.outerHTML = bChkPill(); } }", "if (lb0) lb0.remove(); pill.outerHTML = bChkPill(); } wkBriefSync(); }")
assert s.count('<!-- build v669 -->') == 1; s = s.replace('<!-- build v669 -->', '<!-- build v670 -->')
open(dst, 'w', encoding='utf8').write(s); print('written', dst)

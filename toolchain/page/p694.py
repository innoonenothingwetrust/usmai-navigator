#!/usr/bin/env python3
"""v694 (Jacques, 1 Dec 2026 19:50-19:59): the titles show the USM colour of what they name on the black background too.
   Since v663 red and blue text was white on black. 'Adopt the USM colors, no exception on the titles as you show them. Across the board. All':
   in every title (headings h1-h6, section and group headings of the panels, table and matrix headings) red is red and blue is blue on
   black, as on white. Done by giving the two text-colour variables their USM value inside a title. Names in the lists keep the rule of
   v693 (icon in colour, name in the text colour). Appearance only.
   usage: p694.py v693.html v694.html [version]"""
import sys
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v694'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)
CSS = """
/* v694 (1 Dec 2026, 'Adopt the USM colors, no exception on the titles ... Across the board. All'): every title keeps its USM colour on the black background too */
:is(h1,h2,h3,h4,h5,h6,.layer-h,.fam-h,.ggh,.rg-h,.wb-gh-r,.wb-gh-b,.bia-t th,.map thead .fam,.map tr.gh){--red-t:var(--red);--blue-t:var(--blue)}
.nwc-l .nwc-ro{color:var(--ink)}
#gstart .layer[style*="--blue-t"] .layer-h{color:var(--blue)}#gstart .layer[style*="--red-t"] .layer-h{color:var(--red)}
"""
# ---- 20:05: the card beside the Network view of the Graph: USM icon in its heading and on every row
rep("""<p class="nwc-k"><i class="${NWRING.has(n.t) ? 'ring' : ''}" style="${NWRING.has(n.t) ? 'border-color' : 'background'}:${GT[n.t].c}"></i>${esc(GT[n.t].n)}</p>""", """<p class="nwc-k">${GLYN(n, 'li')}${esc(GT[n.t].n)}</p>""")
rep("""<span class="nwc-ro ${titleCls(on)}">${on && on.t === 'P' ? pid4(on.label) + esc(' · ' + on.title) : esc(nwLab(o))}</span>""", """<span class="nwc-ro ${titleCls(on)}">${on ? GLYN(on, 'li') : ''}${on && on.t === 'P' ? pid4(on.label) + esc(' · ' + on.title) : esc(nwLab(o))}</span>""")
i = s.index('</style>'); s = s[:i] + CSS + s[i:]
rep('>v693</span>', '>' + V + '</span>'); rep('<!-- build v693 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))

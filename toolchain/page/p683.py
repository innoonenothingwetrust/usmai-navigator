#!/usr/bin/env python3
"""v683 (Jacques, 29 Nov 2026): the Graph list 'should use the USM colors' and show the IDs.
   Every row of the Graph list that has a code shows it before its name, in the true colour of its family, on both backgrounds: targets and security
   elements (INF.PD, GOV.GS), threat classes with the prefix TC- (TC-DS, so that DS, SC, PE are not read as USM acronyms), Security Domains as
   number · code (15 · SA), element types (SPo, SA...; AP in orange), mitigations (M1013). Display only: no ID changes.
   On black the name stays white and only the number or the ID is coloured, as since v679. Tried and refused the same morning: white on a solid box
   ('I don't like the pill approach whatsoever'), names in blue, underlines. 'Keep the USM color, no lighter versions.'
   Also: white is the standard background. The page opens on white whatever the computer's setting; the theme button still switches to black and the choice is remembered.
   usage: p683.py v682.html v683.html"""
import sys
src, dst = sys.argv[1:3]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)

# ---- (2) the code before the name, in the Graph list
rep("""<span class="gl" style="color:${tcol(NC(GN.get(it.k)))}">${esc(GN.get(it.k).label)}</span><span class="gn">${it.n}</span></button>`""",
    """<span class="gl" style="color:${tcol(NC(GN.get(it.k)))}">${gkHtml(it.k, GN.get(it.k))}</span><span class="gn">${it.n}</span></button>`""")
rep("  function renderGraph(){ tip.hidden = true; renderGSide();",
    "  /* v683: the code of a row, shown before its name in the colour of its family. Display only. A threat class takes the prefix TC- and a Security Domain its number, so that DS, SC, SA or SD here are not read as USM acronyms. */\n"
    "  function gkCode(k, lab){ const p = k.split(':')[0], c = k.slice(p.length + 1); let m;\n"
    "    if (p === 'T' || p === 'BC' || p === 'EN') return [c, lab]; if (p === 'TC') return ['TC-' + c, lab];\n"
    "    if (p === 'C') return (m = /^(\\d\\d) (.*)$/.exec(lab)) ? [m[1] + ' · ' + c, m[2]] : [c, lab];\n"
    "    if (p === 'M') return (m = /^(M\\d{4}) (.*)$/.exec(lab)) ? [m[1], m[2]] : ['', lab]; return ['', lab]; }\n"
    "  function gkHtml(k, n){ const [c, lab] = gkCode(k, n.label), f = k === 'BC:AP' ? 'orange' : (/^var\\(--(gold|red|blue|orange)\\)$/.exec(NC(n)) || [0, ''])[1]; return (c && f ? `<b class=\"gk gk-${f}\">${esc(c)}</b>` : '') + esc(c && f ? lab : n.label); }\n"
    "  function renderGraph(){ tip.hidden = true; renderGSide();")

# ---- CSS
END = '.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
assert s.count(END) == 1
css = ("/* v683: the code before a name in the Graph list, in the true colour of its family on both backgrounds; the name beside it is white on black (Jacques, 29 Nov 08:08: 'just coloring the number or the ID when it's blue on black and have the text white. Throughout'). No box, no underline, no lighter tint. */\n"
       ".gk{font-weight:700;margin-right:8px;white-space:nowrap}\n.gk-gold{color:var(--gold)}\n.gk-red{color:var(--red)}\n.gk-blue{color:var(--blue)}\n.gk-orange{color:var(--orange)}\n"
       ".gsi.cur .gk{color:inherit!important}\n")
s = s.replace(END, END + css)
# ---- white is the standard background (Jacques, 29 Nov 08:23 'agree'): the page opens on white whatever the computer's setting; a person who chose black keeps black
rep('<script>try{const t=localStorage.getItem("usm-pae-explorer-theme");if(t)document.documentElement.dataset.theme=t;}catch(e){}</script>',
    '<script>/* v683: white unless this person chose black with the theme button */try{const t=localStorage.getItem("usm-pae-explorer-theme");document.documentElement.dataset.theme=(t==="dark"||t==="light")?t:"light";}catch(e){document.documentElement.dataset.theme="light";}</script>')
rep('<!-- build v682 -->', '<!-- build v683 -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))

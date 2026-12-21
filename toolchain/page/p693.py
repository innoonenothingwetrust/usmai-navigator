#!/usr/bin/env python3
"""v693 (Jacques, 1 Dec 2026 15:05, choice 'A'): one rule for the lists of the Graph and of the Threat Registry.
   - Graph lists (gRow): every row of a USM family (gold, red, blue, orange) starts with its icon; before, only blue rows did.
   - Black background: the name of such a row is white (rule of 28 Nov: words white, colour carried by the icon or the acronym);
     gold names were gold before. White background: the names keep their colour.
   - Threat Registry, left panel: the class codes (UA, PE, MW ...) are red on black too (acronyms take the USM colour).
   - A name that wraps continues beside the icon, not under it; the small line under the name starts at the same place.
   - Threat Registry: an icon on every row: targets (left panel and matrix rows) carry their own USM icon, security elements a blue
     circle, threat classes, families and matrix columns the red diamond. On black these names are white.
   - 17:54 'black text on white too': on the white background these names are black, as they are white on black.
   - 17:55 'complete': the same in the Security Registry panels (security domains, stages), the Start-from list of the Graph and the
     Workbench source lists (which had icons already: names now black / white). Security-element targets: blue circle in the Graph too.
   - Restore (trainer): when a restore stops partway, the message says which records were replaced and to restore again.
   Lists: appearance only: no new button, no database operation, no new text.
   usage: p693.py v692.html v693.html [version]"""
import sys
src, dst = sys.argv[1:3]; V = sys.argv[3] if len(sys.argv) > 3 else 'v693'
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, f'{c} != {n} :: {a[:100]}'; s = s.replace(a, b)
rep("""<span class="gl"${n.t === 'P' || col === 'var(--ink)' || col === 'var(--muted)' ? '' : ` style="color:${tcol(col)}"`}>${col === 'var(--blue)' ? GLYK(nodeKind(n)) : ''}""",
    """<span class="gl${n.t === 'P' || col === 'var(--ink)' || col === 'var(--muted)' ? '' : ' gl-u'}"${n.t === 'P' || col === 'var(--ink)' || col === 'var(--muted)' ? '' : ` style="color:${tcol(col)}"`}>${n.t !== 'P' && /--(blue|gold|red|orange)\\)/.test(col) ? GLYK(nodeKind(n)) : ''}""")
CSS = """
/* v693: lists on black: the icon carries the USM colour, the name is white; class codes of the Threat Registry are red */
.gi .gl.gl-u{color:var(--ink)!important}
#classes .stage:not([data-thr=""]):not([aria-pressed="true"]) .code{color:var(--red);opacity:1}
.gly.li{width:11px;height:11px;margin-right:6px;vertical-align:-1px;display:inline-block;overflow:visible}.gly.lir{transform:rotate(45deg);margin-right:4px}
.li-t{display:block;padding-left:17px;text-indent:-17px}.li-t .gly{text-indent:0}
#targets .chip:not([aria-pressed="true"]) .t.li-t,.map .lnk,.map tr.sec .lnk,.map th.colh .vt,#classes .stage:not([aria-pressed="true"]) .nm.li-t{color:var(--ink)}
#chains .chip:not([aria-pressed="true"]) .t.li-t,#stages .stage:not([aria-pressed="true"]) .nm.li-t,.gsi:not(.cur) .gl.gl-u{color:var(--ink)!important}
.wb-rb.wb-c-g>span,.wb-rb.wb-c-r>span,.wb-rb.wb-c-b>span{color:var(--ink)}
.gi .gl.gl-u{display:block;padding-left:17px;text-indent:-17px}.gi .gl.gl-u .gly{text-indent:0}.gi .gl.gl-u + .gs{display:block;padding-left:17px}
"""
# ---- Threat Registry: an icon on every row (15:50: "Add the icon everywhere"; "the text everywhere could just be white")
rep("  function renderClasses(){", "  const tgtKind = (code) => /^(GOV|SOC)\\./.test(code) ? 'SPo' : (KV[TLEVEL[code]] || 'V1'); // security elements: blue circle\n  function renderClasses(){")
rep('<span class="t">${esc(t.name)}</span>', '<span class="t li-t">${GLYK(tgtKind(t.code), \'li\')}${esc(t.name)}</span>')
rep('<span class="nm">${esc(c.name)}</span>', '<span class="nm li-t">${GLYK(\'T1\', \'li\')}${esc(c.name)}</span>')
rep('title="${esc(tg.desc)}">${esc(tg.name)}</button>', 'title="${esc(tg.desc)}"><span class="li-t">${GLYK(tgtKind(tg.code), \'li\')}${esc(tg.name)}</span></button>', 2)
rep('scope="colgroup">${esc(f.name)}</th>', 'scope="colgroup">${GLYK(\'T1\', \'li\')}${esc(f.name)}</th>', 2)
rep('>${esc(TC[k].short)}</button></th>', '>${GLYK(\'T1\', \'li lir\')}${esc(TC[k].short)}</button></th>', 2)
# ---- 17:55 "complete": Security Registry panels, the Start-from list of the Graph, and the blue circle for security-element targets in the Graph
rep("if (n.t === 'T') return /^(GOV|SOC)\\./.test(n.id) ? 'SPr' : (KV[TLEVEL[n.id]] || 'V1');", "if (n.t === 'T') return /^(GOV|SOC)\\./.test(n.id) ? 'SPo' : (KV[TLEVEL[n.id]] || 'V1');")
rep('<span class="n">${c.num}</span><span class="t">${esc(c.name)}</span>', '<span class="n">${c.num}</span><span class="t li-t">${GLYN(GN.get(\'C:\' + c.code) || null, \'li\')}${esc(c.name)}</span>')
rep('<span class="code">${s.code}</span><span class="nm">${esc(s.name)}</span>', '<span class="code">${s.code}</span><span class="nm li-t">${GLYK(\'SPr\', \'li\')}${esc(s.name)}</span>')
rep('<span class="gl" style="color:${tcol(NC(GN.get(it.k)))}">${gkHtml(it.k, GN.get(it.k))}</span>', '<span class="gl${/--(gold|red|blue|orange)\\)/.test(NC(GN.get(it.k))) ? \' gl-u li-t\' : \'\'}" style="color:${tcol(NC(GN.get(it.k)))}">${/--(gold|red|blue|orange)\\)/.test(NC(GN.get(it.k))) ? GLYN(GN.get(it.k), \'li\') : \'\'}${gkHtml(it.k, GN.get(it.k))}</span>')
# ---- 18:08 "yes": Workbench tabs Security Domains (blue circle) and Obligations (orange pentagon)
rep('data-wb-read="chain|${ch.code}"><span><b class="wb-cc">', 'data-wb-read="chain|${ch.code}"><span>${GLYI(\'circ\', \'var(--blue)\')}<b class="wb-cc">')
rep('data-wb-read="fw|${esc(x.fw + \'|\' + x.sid)}"><span><b>${esc(x.fw)}</b>', 'data-wb-read="fw|${esc(x.fw + \'|\' + x.sid)}"><span>${GLYI(\'pent\', \'var(--orange)\')}<b>${esc(x.fw)}</b>')
# ---- restore that stops partway: say which records were replaced (remark of the one@ reviewer, 1 Dec)
rep("TM.bkBusy = true; const now = new Date().toISOString(); let n = 0;", "TM.bkBusy = true; const now = new Date().toISOString(), done = []; let n = 0;")
rep("{ updated:now, restored:F.saved || '' })); n++; }", "{ updated:now, restored:F.saved || '' })); n++; done.push(({ work:'the project', builds:'the game canvas', wb:'the notebooks' })[c]); }")
rep("catch(e) { TM.bkMsg = `Could not restore ${tmName(t)}: nothing more was written`; }", "catch(e) { TM.bkMsg = `The restore of ${tmName(t)} stopped before the end: ${done.length ? done.join(' and ') + (done.length > 1 ? ' were' : ' was') + ' replaced by the backup, the rest was not' : 'nothing was replaced'}. Choose the team and restore again to complete it.`; }")
i = s.index('</style>'); s = s[:i] + CSS + s[i:]
rep('>v692</span>', '>' + V + '</span>'); rep('<!-- build v692 -->', '<!-- build ' + V + ' -->')
open(dst, 'w', encoding='utf8').write(s); print('ok', len(s))

#!/usr/bin/env python3
"""p671.py: v670 -> v671 (25 Nov 2026). Quiet update, page only, date lines not moved.
Rule made firm (Jacques, 17:27): "If you connect people and assets to the lowest value process, then why is it allowing me
to attach people at a higher level? I thought I would be denied that relationship."
- A person cannot be linked as operator (1.2; 3.4 on the security side) to a process that is decomposed, and an asset cannot
  be linked as enabling it (1.1; 3.3): the link is refused, with the guidance to link at the lowest sub-processes.
  Same shape as the ruling of 12 Nov 2026 for a person on a decomposed asset. There is no inheritance.
- An arrow that is already there (an older project, or a process decomposed after the person was placed) is not removed:
  it is listed in Check and in Issues, with two fixes: move it down to the lowest sub-processes, or only remove it.
usage: python3 nav/p671.py proj/v670.html proj/v671.html"""
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)

# 1. refuse the link
rep("  const bCtlBlocked = (x) => /^(1\\.3|3\\.5)$/.test(x.n) && bDecomp(bNode(x.t));",
    "  const bCtlBlocked = (x) => /^(1\\.3|3\\.5)$/.test(x.n) && bDecomp(bNode(x.t));\n"
    "  /* v671 (Jacques, 25 Nov 2026): people and assets attach to the lowest process; on a decomposed process the link is refused */\n"
    "  const bProcDecomp = (p) => !!p && !!BT[p.t] && BT[p.t].c === 'proc' && BD.edges.some(e => e.n === '⊃' && e.f === p.id && bNode(e.t) && BT[bNode(e.t).t] && BT[bNode(e.t).t].c === 'proc');\n"
    "  const bOpBlocked = (x) => /^(1\\.1|1\\.2|3\\.3|3\\.4)$/.test(x.n) && bProcDecomp(bNode(x.t)) && !(bNode(x.f) || {}).ext;")
rep(".concat(bCands(b, a).map(n => ({ f:b.id, t:a.id, n }))).filter(x => !bCtlBlocked(x)); }",
    ".concat(bCands(b, a).map(n => ({ f:b.id, t:a.id, n }))).filter(x => !bCtlBlocked(x) && !bOpBlocked(x)); }")
rep("return `${A.label || BT[A.t].n} has its code, data and hardware: link the person to those components (${A.t === 'VA' ? '1.3' : '3.5'}), not to the asset.`; }",
    "return `${A.label || BT[A.t].n} has its code, data and hardware: link the person to those components (${A.t === 'VA' ? '1.3' : '3.5'}), not to the asset.`; }"
    " { const Pr = [a, b].find(n => bProcDecomp(n)), O = Pr && (Pr === a ? b : a), o = O && BT[O.t]; if (Pr && o && o.side === BT[Pr.t].side && (o.c === 'per' || o.c === 'asset')) { const sec = BT[Pr.t].side === 'S', pn = Pr.label || BT[Pr.t].n; return o.c === 'per' ? `${pn} is decomposed: a person operates its lowest sub-processes (${sec ? '3.4' : '1.2'}), not the process above them. Link ${O.label || 'the person'} to each sub-process it operates.` : `${pn} is decomposed: an asset enables its lowest sub-processes (${sec ? '3.3' : '1.1'}), not the process above them. Link ${O.label || 'the asset'} to each sub-process it enables.`; } }")

# 2. Check: an operate arrow that sits on a decomposed process (the enable arrow already has its line)
rep("if (deeper) out.push([false, `${nm(e.f)} enables ${nm(p.id)}, which is decomposed: link it to the lowest sub-process`, [e.f, p.id]]); } });",
    "if (deeper) out.push([false, `${nm(e.f)} enables ${nm(p.id)}, which is decomposed: link it to the lowest sub-process`, [e.f, p.id]]); } });\n"
    "    E.filter(e => e.n === '1.2' || e.n === '3.4').forEach(e => { const p = bNode(e.t, M); if (p && BT[p.t].c === 'proc' && E.some(x => x.n === '⊃' && x.f === p.id)) out.push([false, `${nm(e.f)} operates ${nm(p.id)}, which is decomposed: link the person to the lowest sub-process`, [e.f, p.id]]); });")

# 3. Issues: such an arrow is listed, with its fixes
rep("      if (!k.length && !S.operated(p.id)) add('op', p, [p.id], 'is a lowest process with no person operating it'); });",
    "      if (!k.length && !S.operated(p.id)) add('op', p, [p.id], 'is a lowest process with no person operating it');\n"
    "      if (k.length) { E.filter(e => e.n === '1.2' && e.t === p.id).forEach(e => { const q = bNode(e.f, S.M); if (!q) return; add('op', p, [p.id, q.id], `is decomposed, so ${q.t}${q.label ? ' (' + q.label + ')' : ''} cannot operate it here: a person operates the lowest sub-processes`); I[I.length - 1].over = { e:e.id, p:q }; });\n"
    "        E.filter(e => e.n === '1.1' && e.t === p.id).forEach(e => { const q = bNode(e.f, S.M); if (!q || q.ext) return; add('va', p, [p.id, q.id], `is decomposed, so ${q.t}${q.label ? ' (' + q.label + ')' : ''} cannot enable it here: an asset enables the lowest sub-processes`); I[I.length - 1].over = { e:e.id, p:q }; }); } });")
rep("    else if (x.k === 'va') act = `<p class=\"bd-issdo\"><b>Do:</b> pick the Value Asset this process works with",
    "    else if ((x.k === 'va' || x.k === 'op') && x.over) act = `<p class=\"bd-issdo\"><b>Do:</b> move the link down: ${nm(x.over.p)} then ${x.k === 'op' ? 'operates' : 'enables'} each lowest sub-process under it that has no ${x.k === 'op' ? 'operator' : 'asset'} yet, and the arrow to this process is removed. Change one afterwards if it is ${x.k === 'op' ? 'someone' : 'something'} else.</p><span class=\"bd-alts\"><button class=\"bd-alt\" type=\"button\" data-bd-issdo=\"lowdown|${x.n.id}|${x.over.e}\">Move it to the lowest sub-processes</button><button class=\"bd-alt\" type=\"button\" data-bd-issdo=\"lowoff|${x.n.id}|${x.over.e}\">Only remove the arrow</button></span>`;\n"
    "    else if (x.k === 'va') act = `<p class=\"bd-issdo\"><b>Do:</b> pick the Value Asset this process works with")
rep("    if ((what === 'ctldown' || what === 'ctloff') && p) {",
    "    if ((what === 'lowdown' || what === 'lowoff') && p) { const ed = BD.edges.find(e => e.id === +cid && /^(1\\.1|1\\.2)$/.test(e.n) && e.t === p.id); if (!ed) return; const who = bNode(ed.f), S0 = bShape(); let made = 0; const low = []; (function walk(id){ const K = S0.kids(id); if (!K.length) { if (id !== p.id) low.push(id); return; } K.forEach(c => walk(c.id)); })(p.id);\n"
    "      if (what === 'lowdown' && who) low.forEach(id => { if (!BD.edges.some(e => e.n === ed.n && e.t === id)) { BD.edges.push({ id:BD.seq++, f:who.id, t:id, n:ed.n }); made++; } });\n"
    "      BD.edges = BD.edges.filter(e => e !== ed); BD.hl = null; BD.sel = 'n' + p.id; bRedraw(true); bSidePanels(); bFind([p.id]); bToast(what === 'lowdown' ? `${who ? (who.label || who.t) : 'It'} now ${ed.n === '1.2' ? 'operates' : 'enables'} ${made} lowest sub-process${made === 1 ? '' : 'es'} of ${p.label || p.t}; the arrow to the process is removed · Ctrl+Z undoes.` : `Arrow to ${p.label || p.t} removed · Ctrl+Z undoes.`); return; }\n"
    "    if ((what === 'ctldown' || what === 'ctloff') && p) {")
# the two rule sentences say it
rep("va:'Each lowest process is enabled by at least one Value Asset (1.1): what the work is done with. One asset may enable many processes.'",
    "va:'Each lowest process is enabled by at least one Value Asset (1.1): what the work is done with. One asset may enable many processes. On a process that is decomposed, the asset is linked to its lowest sub-processes, not to the process.'")
rep("op:'Each lowest process is operated by a person (1.2). One person may operate many.'",
    "op:'Each lowest process is operated by a person (1.2). One person may operate many. On a process that is decomposed, the person is linked to its lowest sub-processes, not to the process: there is no inheritance.'")

# 4. Japanese
ls = s.split('\n'); jl = [n for n, l in enumerate(ls) if l.startswith('  const J = {')][0]; J = json.loads(ls[jl][len('  const J = '):-1])
OLD_VA = 'Each lowest process is enabled by at least one Value Asset (1.1): what the work is done with. One asset may enable many processes.'
OLD_OP = 'Each lowest process is operated by a person (1.2). One person may operate many.'
NEW_VA = OLD_VA + ' On a process that is decomposed, the asset is linked to its lowest sub-processes, not to the process.'
NEW_OP = OLD_OP + ' On a process that is decomposed, the person is linked to its lowest sub-processes, not to the process: there is no inheritance.'
for old, new, add in ((OLD_VA, NEW_VA, '分離されたプロセスでは、資産はそのプロセスではなく、最下層のサブプロセスにリンクします。'), (OLD_OP, NEW_OP, '分離されたプロセスでは、人間はそのプロセスではなく、最下層のサブプロセスにリンクします。継承はありません。')):
    base = J.get(old) or J.get(new)
    if base and new not in J: J[new] = base + add
    elif base: J[new] = (J.get(old) or base) + ('' if base.endswith(add) else add)
for k, v in {"Move it to the lowest sub-processes": "最下層のサブプロセスに移す"}.items():
    if k not in J: J[k] = v
ls[jl] = '  const J = ' + json.dumps(J, ensure_ascii=False) + ';'
pl = [n for n, l in enumerate(ls) if l.startswith('  const P = [')][0]; tail = '].map(([r, t]) => [new RegExp(r), t]);'
PAT = [["^(.+) operates (.+), which is decomposed: link the person to the lowest sub-process$", "$1 が $2 を運用していますが、それは分離されています：人間を最下層のサブプロセスにリンクしてください"],
       ["^(.+) is decomposed: a person operates its lowest sub-processes \\((1\\.2|3\\.4)\\), not the process above them\\. Link (.+) to each sub-process it operates\\.$", "$1 は分離されています：人間が運用するのは最下層のサブプロセス（$2）で、その上のプロセスではありません。$3 を、運用する各サブプロセスにリンクしてください。"],
       ["^(.+) is decomposed: an asset enables its lowest sub-processes \\((1\\.1|3\\.3)\\), not the process above them\\. Link (.+) to each sub-process it enables\\.$", "$1 は分離されています：資産が支えるのは最下層のサブプロセス（$2）で、その上のプロセスではありません。$3 を、支える各サブプロセスにリンクしてください。"],
       ["^is decomposed, so (.+) cannot operate it here: a person operates the lowest sub-processes$", "は分離されているため、$1 はここでは運用できません：人間が運用するのは最下層のサブプロセスです"],
       ["^is decomposed, so (.+) cannot enable it here: an asset enables the lowest sub-processes$", "は分離されているため、$1 はここでは支えられません：資産が支えるのは最下層のサブプロセスです"],
       ["^(.+) now (operates|enables) (\\d+) lowest sub-process(?:es)? of (.+); the arrow to the process is removed · Ctrl\\+Z undoes\\.$", "$1 を $4 の最下層のサブプロセス $3 個にリンクしました。プロセスへの矢印は削除しました · Ctrl+Z で元に戻せます。"],
       ["^Arrow to (.+) removed · Ctrl\\+Z undoes\\.$", "$1 への矢印を削除しました · Ctrl+Z で元に戻せます。"]]
ls[pl] = ls[pl][:-len(tail)] + ',' + ','.join(json.dumps(x, ensure_ascii=False) for x in PAT) + tail
s = '\n'.join(ls)

assert s.count('<!-- build v670 -->') == 1; s = s.replace('<!-- build v670 -->', '<!-- build v671 -->')
open(dst, 'w', encoding='utf8').write(s); print('written', dst)

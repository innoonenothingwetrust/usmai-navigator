#!/usr/bin/env python3
"""v673 (Jacques, 25 Nov 2026): every icon carries its own number.
   VPr 1, VPr 2 ... VPr 1.1, VPr 1.2 ... VPr 1.2.1 (the tree is read from the "decomposes into" arrows);
   VA 1, VA 2 ...; a component takes its asset's number (VC 2, VD 2, VH 2); people, threats, verifiers, reporters count 1, 2, 3;
   DS / SS / AP / VAL are numbered only when there is more than one.
   The number is computed from the drawing (nothing new is saved): delete an icon and the later ones close the gap, Undo brings the numbers back.
   usage: p673.py v672.html v673.html"""
import sys, re
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, f'{c} != {n} :: {a[:90]}'
    s = s.replace(a, b)

# ---- 1. the numbering itself -------------------------------------------------
ANCH = "  const bTc = (t) => `<b style=\"color:${bTxc(BTcol(t))}\">${esc(t)}</b>`;"
JS = r"""
  /* v673 (Jacques, 25 Nov 2026): a number on every icon, computed from the drawing — "VPr 1", "VPr 1.2", "VA 3", "VC 3" (the component of VA 3), "VPe 2". Nothing is stored: deleting closes the gap and Undo restores it. */
  const bBase = (t) => t === 'VER' ? 'AV' : t === 'REP' ? 'AR' : t;
  let bIdxC = { M:null, sig:'', m:null };
  function bIdx(M){ M = M && M.nodes ? M : BD; const N = M.nodes || [], E = M.edges || [];
    const sig = N.map(n => n.id + ':' + n.t).join(',') + '|' + E.filter(e => /^(⊃|⊂|1\.1|3\.3)$/.test(e.n)).map(e => e.f + e.n + e.t).join(',');
    if (bIdxC.M === M && bIdxC.sig === sig) return bIdxC.m;
    const m = new Map(), by = (a, b) => a.id - b.id, ty = (n) => (typeof BALIAS !== 'undefined' && BALIAS[n.t]) || n.t, get = (id) => N.find(n => n.id === id);
    /* trees: process, policy, threat vector */
    const fam = (n) => BT[ty(n)] && BT[ty(n)].d !== undefined ? ty(n).split('.')[0] : '';
    const T = N.filter(fam), par = new Map();
    E.forEach(e => { if (e.n !== '⊃') return; const p = get(e.f), c = get(e.t); if (p && c && fam(p) && fam(p) === fam(c) && !par.has(c.id) && p.id !== c.id) par.set(c.id, p.id); });
    const seen = new Set(), walk = (n, code) => { if (seen.has(n.id)) return; seen.add(n.id); m.set(n.id, code); T.filter(c => par.get(c.id) === n.id).sort(by).forEach((c, i) => walk(c, code + '.' + (i + 1))); };
    [...new Set(T.map(fam))].forEach(f => { T.filter(n => fam(n) === f && !par.has(n.id) && BT[ty(n)].d === 0).sort(by).forEach((n, i) => walk(n, f + ' ' + (i + 1))); });
    /* assets, and the components that take their asset's number */
    ['VA', 'SA'].forEach(a => { N.filter(n => ty(n) === a).sort(by).forEach((n, i) => m.set(n.id, a + ' ' + (i + 1))); });
    const comps = N.filter(n => BT[ty(n)] && BT[ty(n)].c === 'comp'), grp = new Map();
    comps.sort(by).forEach(c => { const want = ty(c)[0] + 'A'; const e = E.find(x => /^(⊃|⊂|1\.1|3\.3)$/.test(x.n) && (x.f === c.id || x.t === c.id) && get(x.f === c.id ? x.t : x.f) && ty(get(x.f === c.id ? x.t : x.f)) === want); if (!e) return; const a = get(e.f === c.id ? e.t : e.f), k = ty(c) + ' ' + m.get(a.id).split(' ')[1]; if (!grp.has(k)) grp.set(k, []); grp.get(k).push(c); });
    grp.forEach((L, k) => L.forEach((c, i) => m.set(c.id, L.length > 1 ? k + 'abcdefghijklmnopqrstuvwxyz'[i % 26] : k)));
    /* counted 1, 2, 3 */
    ['VPe', 'SPe', 'CTV', 'DTV', 'HTV', 'VER', 'REP'].forEach(t => { N.filter(n => ty(n) === t).sort(by).forEach((n, i) => m.set(n.id, bBase(t) + ' ' + (i + 1))); });
    ['DS', 'SS', 'AP', 'VAL'].forEach(t => { const L = N.filter(n => ty(n) === t).sort(by); if (L.length > 1) L.forEach((n, i) => m.set(n.id, t + ' ' + (i + 1))); });
    bIdxC = { M, sig, m }; return m; }
  const bCode = (n, M) => n ? (bIdx(M).get(n.id) || bBase(n.t)) : '';
  const bTn = (n, M) => n ? `<b style="color:${bTxc(BTcol(n.t))}">${esc(bCode(n, M))}</b>` : '';
  /* the name used where a sentence needs one: the given name, else the kind with its number ("Value Code 3") */
  const bNm = (n) => { if (!n) return ''; if (n.label) return n.label; const o = BT[n.t] ? BT[n.t].n : n.t, b = BD.nodes.find(x => x.id === n.id && x.t === n.t), c = b ? bIdx(BD).get(b.id) : ''; return c ? o + ' ' + c.split(' ').slice(1).join(' ') : o; };"""
rep(ANCH, ANCH + JS)

# ---- 2. the canvas ------------------------------------------------------------
rep("iss = (!M || M === BD) && BD._iss && BD._iss.has(n.id);\n    return `<g class=\"bd-n${sel ? ' sel' : ''}${hl ? ' bd-hl' : ''}\" data-bd-n=\"${n.id}\" transform=",
    "iss = (!M || M === BD) && BD._iss && BD._iss.has(n.id), code = bCode(n, M);\n    return `<g class=\"bd-n${sel ? ' sel' : ''}${hl ? ' bd-hl' : ''}\" data-bd-n=\"${n.id}\" data-bt=\"${esc(bBase(n.t))}\" data-bx=\"${esc(code)}\" transform=")
rep("class=\"bd-nt bd-in\" style=\"fill:${bInCol(n.t)}\">${esc(n.t)}</text>",
    "class=\"bd-nt bd-in${code.length > 5 ? ' bd-in6' : ''}\" style=\"fill:${bInCol(n.t)}\">${esc(code)}</text>")
rep("class=\"bd-nt\" style=\"fill:${tcol(col)}\">${esc(n.t)}${tlv ? `<tspan class=\"bd-tw\"> · ${thrWord(tlv)}</tspan>` : ''}</text>",
    "class=\"bd-nt\" style=\"fill:${tcol(col)}\">${esc(code)}${tlv ? `<tspan class=\"bd-tw\"> · ${thrWord(tlv)}</tspan>` : ''}</text>")
rep("<title>${esc((n.label || BT[n.t].n) + (n.note ? ' — ' + n.note : ''))}</title><circle r=\"${BR + 10}\" class=\"bd-hit\"/>",
    "<title>${esc(code + ' · ' + (n.label || BT[n.t].n) + (n.note ? ' — ' + n.note : ''))}</title><circle r=\"${BR + 10}\" class=\"bd-hit\"/>")

# ---- 3. every sentence that names an icon -------------------------------------
rep("return n ? (n.label ? `${n.t} (${n.label})` : n.t) : id; };", "return n ? (n.label ? `${bCode(n, M)} (${n.label})` : bCode(n, M)) : id; };")
rep("const nm = (id) => { const n = bNode(id, M); return n ? `<b style=\"color:${tcol(BTcol(n.t))}\">${esc(n.t)}</b>",
    "const nm = (id) => { const n = bNode(id, M); return n ? `<b style=\"color:${tcol(BTcol(n.t))}\">${esc(bCode(n, M))}</b>")
rep("nm = (n) => `<b style=\"color:${tcol(BTcol(n.t))}\">${esc(n.t)}</b>${n.label ? ` <span class=\"bd-lbl\">",
    "nm = (n) => `<b style=\"color:${tcol(BTcol(n.t))}\">${esc(bCode(n, typeof M !== 'undefined' ? M : BD))}</b>${n.label ? ` <span class=\"bd-lbl\">")
for a, b in [("bTc(bNode(ex.f).t)", "bTn(bNode(ex.f))"), ("bTc(bNode(ex.t).t)", "bTn(bNode(ex.t))"), ("bTc(bNode(x.f).t)", "bTn(bNode(x.f))"), ("bTc(bNode(x.t).t)", "bTn(bNode(x.t))"),
             ("${bTc(a.t)}${a.label", "${bTn(a)}${a.label"), ("${bTc(b.t)}${b.label", "${bTn(b)}${b.label"),
             ("${bTc(n.t)} ${esc(BT[n.t].n)}</span>", "${bTn(n)} ${esc(BT[n.t].n)}</span>"),
             ("between ${bTc(n.t)} and every one of them", "between ${bTn(n)} and every one of them"),
             ("nm = (n) => `${bTc(n.t)}${n.label ? ' (' + esc(n.label) + ')' : ''}`, C = bIssCands", "nm = (n) => `${bTn(n)}${n.label ? ' (' + esc(n.label) + ')' : ''}`, C = bIssCands"),
             ("const nmT = (n) => `${n.t}${n.label ? ' · ' + n.label : ''}`", "const nmT = (n) => `${bCode(n)}${n.label ? ' · ' + n.label : ''}`"),
             ("nm = (n) => n ? `${bTc(n.t)}${n.label ? ' (' + esc(n.label) + ')' : ''}` : '';", "nm = (n) => n ? `${bTn(n, M)}${n.label ? ' (' + esc(n.label) + ')' : ''}` : '';"),
             ("const nm = (n) => `<b style=\"color:${bTxc(BTcol(n.t))}\">${esc(n.t)}</b>${n.label ? ` (${esc(n.label)})` : ''}`, cur = BD.hl", "const nm = (n) => `${bTn(n)}${n.label ? ` (${esc(n.label)})` : ''}`, cur = BD.hl"),
             ("return n ? n.t + (n.label ? ' (' + n.label + ')' : '') : ''; };", "return n ? bCode(n) + (n.label ? ' (' + n.label + ')' : '') : ''; };"),
             ("map(n => `${n.t}${n.label ? ' (' + n.label + ')' : ''}: ${n.note.trim()}`)", "map(n => `${bCode(n)}${n.label ? ' (' + n.label + ')' : ''}: ${n.note.trim()}`)"),
             ("so ${p.t}${p.label ? ' (' + p.label + ')' : ''} cannot control it at the asset", "so ${bCode(p, S.M)}${p.label ? ' (' + p.label + ')' : ''} cannot control it at the asset")]:
    rep(a, b)
rep("so ${q.t}${q.label ? ' (' + q.label + ')' : ''} cannot", "so ${bCode(q, S.M)}${q.label ? ' (' + q.label + ')' : ''} cannot", 2)
rep("${bTc(pick.t)}", "${bTn(pick)}", 2)

# ---- 4. the impact analysis and the refusal messages: an unnamed icon is "Value Code 3", not just "Value Code"
pat = re.compile(r"([A-Za-z_]\w*(?:\.\w+)*)\.label \|\| BT\[\1\.t\]\.n")
def fn_of(p):
    j = s.rfind('\n  function ', 0, p); return s[j + 12:j + 60].split('(')[0]
out, last, k = [], 0, 0
for m in pat.finditer(s):
    f = fn_of(m.start())
    if f.startswith('bia') or f == 'bWhyNot':
        out.append(s[last:m.start()]); out.append(f"bNm({m.group(1)})"); last = m.end(); k += 1
out.append(s[last:]); s = ''.join(out)
assert k == 14, k

# ---- 5. style and build mark ---------------------------------------------------
END = '.gi .gl .gly{width:11px;height:11px;margin-right:6px;vertical-align:-1px}\n'
rep(END, END + "/* v673: a longer code inside a shape is set a little smaller so it stays inside */\n.bd-nt.bd-in.bd-in6{font-size:10.5px;letter-spacing:-.4px}\n")
rep('<!-- build v672 -->', '<!-- build v673 -->')
open(dst, 'w', encoding='utf8').write(s)
print('ok', len(s))
